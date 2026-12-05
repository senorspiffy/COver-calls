"""Run mutant rows on a fresh detached worktree of one committed sha, against one test selection (item 124).

    python3 scripts/mutants.py --ref <sha> --rows <rows.json> --paths <p> [<p> ...] [-k <expr>]
        [--deselect <nodeid>]... [--scratch <dir>] [--timeout 600] [--repo <root>]

rows.json is a JSON list of {"id", "file", "anchor", "replacement"}: each row replaces the one exact
occurrence of `anchor` in `file` (repo-relative) with `replacement`.

Exit codes: 0 every row KILLED or SURVIVED; 1 any row ERROR, ANCHOR MISSING or IDS CHANGED; 2 setup
(a `SETUP:` line), STALE, NOT IN COMMIT, DIRTY, ENV ERROR before BASE, BASE ERROR, NOT RESTORED. A run
that exits 2 is not evidence.

One selection per run: BASE runs the unmutated worktree once on the selection (no flake re-run), and every
row runs that same selection. BASE is not a row. A row's id set must equal BASE's, else IDS CHANGED. A kill
is a failed id that passed in BASE. Results come from the exit code and junit only (RI-012), never from
pytest's text output. Before BASE every probed file (each row file, every file under each --paths entry,
tracked conftest.py and pyproject.toml) must hash equal to its blob at the sha, and `git status --porcelain
--untracked-files=all` must print 0 lines; the same is re-checked after each restore (items 120, 122).

The repo's working files are never opened for writing: the worktree, the junit files and every `pyc-`
prefix dir live in a TemporaryDirectory under --scratch (or the system temp dir), never in the repo, removed
in `finally` (RI-009). Each pytest run gets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and
the child's own `sys` line must print `True <prefix>` (RI-015). Known limit: BASE runs once, so a flaky id
can still give a false kill or a false IDS CHANGED.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path, PurePosixPath

_spec = importlib.util.spec_from_file_location("probe_guardrails",
                                               Path(__file__).resolve().parent / "probe_guardrails.py")
_pg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pg)
junit_key, read_junit, JunitError = _pg.junit_key, _pg.read_junit, _pg.JunitError

# Words a runner line can start with; no row id may be one of them (BASE and ROWS lines stay unique).
RESERVED = ("BASE", "ROWS", "ENV", "FILE", "REF", "SELECT", "CLEAN", "STALE", "DIRTY", "SETUP", "STOPPED",
            "RESTORED")
ROW_ID = re.compile(r"[A-Za-z][A-Za-z0-9_.-]*")          # .fullmatch only
KEYS = ("id", "file", "anchor", "replacement")
STALE_HINT = "(check core.autocrlf and filter config)"


def _git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def _relative_problem(p):
    """`SETUP:` text when p is not a repo-relative path (absolute, a `..` part, `./` start, empty), else None."""
    if (not p or PurePosixPath(p).is_absolute() or os.path.isabs(p) or ".." in PurePosixPath(p).parts
            or p.startswith("./")):
        return f"path {p} is not repo-relative"
    return None


def _load_rows(path):
    """(rows, None) for a good rows.json, else (None, setup error text)."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as e:
        return None, f"rows file {path} unreadable ({e})"
    if not isinstance(data, list):
        return None, f"rows file {path} is not a JSON list"
    seen = set()
    for n, row in enumerate(data, 1):
        if not isinstance(row, dict):
            return None, f"row {n} is not a JSON object"
        lacks = [k for k in KEYS if k not in row]
        if lacks:
            return None, f"row {n} lacks {', '.join(lacks)}"
        bad = [k for k in KEYS if not isinstance(row[k], str)]
        if bad:
            return None, f"row {n} key {', '.join(bad)} is not a string"
        rid = row["id"]
        if not ROW_ID.fullmatch(rid):
            return None, f"row id '{rid}' is not [A-Za-z][A-Za-z0-9_.-]*"
        if rid in RESERVED:
            return None, f"row id '{rid}' is reserved"
        if rid in seen:
            return None, f"row id '{rid}' is used twice"
        seen.add(rid)
        why = _relative_problem(row["file"])
        if why:
            return None, why
    return data, None


def _probed_files(repo, sha, rows, paths):
    """(sorted repo-relative paths, None), else (None, setup error text). The probed files are every row
    file, every file `git ls-tree` lists under each --paths entry, and tracked conftest.py/pyproject.toml."""
    sha12 = sha[:12]
    files = set()
    for row in rows:
        t = _git(repo, "cat-file", "-t", f"{sha}:{row['file']}")
        if t.returncode != 0 or t.stdout.strip() != "blob":
            return None, f"row {row['id']} file {row['file']} not in {sha12}"
        files.add(row["file"])
    for p in paths:
        why = _relative_problem(p)
        if why:
            return None, why
        ls = _git(repo, "ls-tree", "-r", "--name-only", sha, "--", p)
        listed = [ln for ln in ls.stdout.splitlines() if ln]
        if ls.returncode != 0 or not listed:
            return None, f"path {p} not in {sha12}"
        files.update(listed)
    ls = _git(repo, "ls-tree", "-r", "--name-only", sha)
    if ls.returncode != 0:
        return None, f"git ls-tree failed ({ls.returncode})"
    files.update(ln for ln in ls.stdout.splitlines() if PurePosixPath(ln).name in ("conftest.py", "pyproject.toml"))
    return sorted(files), None


def _blob(repo, sha, path):
    """The raw blob bytes of `path` at `sha` (no filter, G6), or None when git cannot read it."""
    r = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", f"{sha}:{path}"], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def _git_status(wt):
    """(returncode, output lines) of `git status --porcelain --untracked-files=all` in wt."""
    r = _git(wt, "status", "--porcelain", "--untracked-files=all")
    return r.returncode, [ln for ln in r.stdout.splitlines() if ln]


def _child_env(prefix):
    env = {k: v for k, v in os.environ.items() if k != "PYTEST_ADDOPTS"}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONPYCACHEPREFIX"] = str(prefix)
    return env


def _env_line(env, wt, timeout):
    """The child's stripped `sys.dont_write_bytecode sys.pycache_prefix` line (RI-015), or an error text."""
    try:
        r = subprocess.run([sys.executable, "-c", "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"],
                           cwd=wt, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        return f"timeout {timeout} s"
    return r.stdout.strip()


def pytest_cmd(wt, junit, paths, k, deselects):
    """The exact pytest command (R6); never with `-I` (it would drop PYTHON* and the cwd from sys.path)."""
    return [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rfE", f"--rootdir={wt}",
            f"--junit-xml={junit}", *paths, *(["-k", k] if k else []), *[f"--deselect={d}" for d in deselects]]


def _run(cmd, wt, env, timeout):
    """(returncode or None, timed out, seconds)."""
    t0 = time.monotonic()
    try:
        r = subprocess.run(cmd, cwd=wt, env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, True, time.monotonic() - t0
    return r.returncode, False, time.monotonic() - t0


def _module_name(wt, file):
    """The dotted module of a `.py` row file when every directory from the worktree root down to the file's
    directory (at least one) has an `__init__.py` in wt, else None (no module check, C4)."""
    p = PurePosixPath(file)
    if p.suffix != ".py" or len(p.parts) < 2:
        return None
    dirs = p.parts[:-1]
    for i in range(1, len(dirs) + 1):
        if not (Path(wt).joinpath(*dirs[:i]) / "__init__.py").is_file():
            return None
    names = list(dirs) if p.name == "__init__.py" else [*dirs, p.stem]
    return ".".join(names)


def _module_file(wt, module, env, timeout):
    """(True, resolved __file__) when `module` imports in wt with env, else (False, error text)."""
    code = "import importlib, sys\nprint(importlib.import_module(sys.argv[1]).__file__)\n"
    try:
        r = subprocess.run([sys.executable, "-c", code, module], cwd=wt, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return False, f"import timeout {timeout} s"
    lines = r.stdout.strip().splitlines()
    if r.returncode != 0 or not lines:
        err = r.stderr.strip().splitlines()
        return False, err[-1] if err else f"import exit {r.returncode}"
    return True, str(Path(lines[-1]).resolve())


def _ids(results, status=None):
    return sorted(f"{c}::{n}" for (c, n), s in results.items() if status is None or s == status)


def _counts(results):
    n = {s: sum(1 for v in results.values() if v == s) for s in ("failed", "passed", "error", "skipped")}
    return n


def _bad_lines(results):
    return [f"    {'FAILED' if s == 'failed' else 'ERROR'} {c}::{n}"
            for (c, n), s in sorted((results or {}).items()) if s in ("failed", "error")]


def _base_verdict(rc, timed_out, results, timeout):
    """(ok, why) for BASE (R7): ok only if not timed out, exit 0, junit read, 0 failed, 0 errors, >= 1 passed."""
    if timed_out:
        return False, f"timeout {timeout} s"
    if rc not in (0, 1):
        return False, f"pytest exit {rc}"
    if results is None:
        return False, "no junit result"
    n = _counts(results)
    if rc != 0 or n["failed"] != 0 or n["error"] != 0:
        return False, f"exit {rc}, {n['failed']} failed, {n['passed']} passed, {n['error']} errors, {n['skipped']} skipped"
    if n["passed"] < 1:
        return False, "0 passed"
    return True, None


def _row_verdict(rc, timed_out, results, base, timeout):
    """(verdict, K, missing, extra) for one row run (R9, first match wins). K = ids passed in BASE and failed
    in the row (sorted); missing/extra = ids only in BASE / only in the row (IDS CHANGED)."""
    if timed_out:
        return f"ERROR (timeout {timeout} s)", [], [], []
    if rc not in (0, 1):
        return f"ERROR (pytest exit {rc})", [], [], []
    if results is None:
        return "ERROR (no junit result)", [], [], []
    errors = _counts(results)["error"]
    if errors:
        return f"ERROR ({errors} errors)", [], [], []
    if set(results) != set(base):
        missing = sorted(f"{c}::{n}" for c, n in set(base) - set(results))
        extra = sorted(f"{c}::{n}" for c, n in set(results) - set(base))
        return f"IDS CHANGED (-{len(missing)} +{len(extra)})", [], missing, extra
    failed = _ids(results, "failed")
    k = sorted(f"{c}::{n}" for (c, n), s in results.items() if s == "failed" and base[(c, n)] == "passed")
    if rc == 1 and k:
        return "KILLED", k, [], []
    if rc == 1 and failed:
        return f"ERROR (failed only ids not passed in BASE: {', '.join(failed)})", [], [], []
    if rc == 1:
        return "ERROR (exit 1 with 0 failed)", [], [], []
    if not failed:
        return "SURVIVED", [], [], []
    return f"ERROR (exit 0 with {len(failed)} failed)", [], [], []


def _restore(path, original):
    Path(path).write_bytes(original)


def _restore_check(wt, repo, sha, file):
    """None when `file` in wt hashes equal to its blob again and git status prints 0 lines (R10), else the why."""
    blob = _blob(repo, sha, file)
    path = Path(wt) / file
    wt_hex = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    blob_hex = hashlib.sha256(blob).hexdigest() if blob is not None else None
    if wt_hex is None or blob_hex is None or wt_hex != blob_hex:
        return f"sha256 {wt_hex[:12] if wt_hex else 'none'} != blob {blob_hex[:12] if blob_hex else 'none'}"
    rc, lines = _git_status(wt)
    if rc != 0:
        return f"git status failed ({rc})"
    if lines:
        return f"git status: {lines[0]}"
    return None


def _say(text):
    print(text, flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ref", required=True)
    ap.add_argument("--rows", required=True)
    ap.add_argument("--paths", nargs="+", default=None)
    ap.add_argument("-k", dest="k", default=None)
    ap.add_argument("--deselect", action="append", default=[])
    ap.add_argument("--scratch", default=None)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
    args = ap.parse_args(argv)
    repo = Path(args.repo).resolve()

    if shutil.which("git") is None:
        _say("SETUP: git not found")
        return 2
    if not args.paths:
        _say("SETUP: no --paths")
        return 2
    rows, why = _load_rows(args.rows)
    if why:
        _say(f"SETUP: {why}")
        return 2
    scratch = None
    if args.scratch is not None:
        scratch = Path(args.scratch).resolve()
        if not scratch.is_dir():
            _say(f"SETUP: scratch {args.scratch} is not a directory")
            return 2
        if scratch == repo or repo in scratch.parents:
            _say(f"SETUP: scratch {scratch} is inside the repo")
            return 2
    _git(repo, "worktree", "prune")
    rev = _git(repo, "rev-parse", "--verify", "-q", args.ref + "^{commit}")
    if rev.returncode != 0 or not rev.stdout.strip():
        _say(f"SETUP: ref {args.ref} not found")
        return 2
    sha = rev.stdout.strip()
    files, why = _probed_files(repo, sha, rows, args.paths)
    if why:
        _say(f"SETUP: {why}")
        return 2

    with tempfile.TemporaryDirectory(dir=scratch) as tmp_name:
        tmp = Path(tmp_name).resolve()
        if tmp == repo or repo in tmp.parents:
            _say(f"SETUP: scratch {tmp} is inside the repo")
            return 2
        wt = tmp / "wt"
        add = _git(repo, "worktree", "add", "--detach", "-q", str(wt), sha)
        if add.returncode != 0:
            _say(f"SETUP: worktree add failed: {add.stderr.strip()}")
            _git(repo, "worktree", "prune")
            return 2
        try:
            return _run_all(args, repo, sha, files, rows, tmp, wt)
        finally:
            _git(repo, "worktree", "remove", "--force", str(wt))
            _git(repo, "worktree", "prune")


def _run_all(args, repo, sha, files, rows, tmp, wt):
    sha12 = sha[:12]
    _say(f"REF {args.ref} = {sha}")
    bad = False
    for f in files:                                         # R3: before anything runs
        blob = _blob(repo, sha, f)
        if blob is None:
            _say(f"NOT IN COMMIT: {f}")
            bad = True
            continue
        path = wt / f
        wt_hex = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        blob_hex = hashlib.sha256(blob).hexdigest()
        if wt_hex == blob_hex:
            _say(f"FILE {f} sha256 {wt_hex} == {sha12}:{f}")
        else:
            _say(f"STALE: {f} sha256 {wt_hex[:12] if wt_hex else 'none'} != {sha12}:{f} {blob_hex[:12]} {STALE_HINT}")
            bad = True
    if bad:
        return 2
    rc, lines = _git_status(wt)                             # R4
    if rc != 0:
        _say(f"SETUP: git status failed ({rc})")
        return 2
    if lines:
        for ln in lines:
            _say(f"DIRTY: {ln}")
        return 2
    _say("CLEAN 0 lines")
    select = [*args.paths, *(["-k", args.k] if args.k else []), *[f"--deselect={d}" for d in args.deselect]]
    _say(f"SELECT {' '.join(select)}")

    prefix = tempfile.mkdtemp(prefix="pyc-base-", dir=tmp)  # R5, C6: beside wt, never inside it
    env = _child_env(prefix)
    got = _env_line(env, wt, args.timeout)
    if got != f"True {prefix}":
        _say(f"ENV ERROR (got '{got}')")
        return 2
    _say(f"ENV True {prefix}")
    junit = tmp / "base.xml"
    rc, timed_out, _secs = _run(pytest_cmd(wt, junit, args.paths, args.k, args.deselect), wt, env, args.timeout)
    base = None
    if not timed_out and rc in (0, 1):
        try:
            base = read_junit(junit)
        except JunitError:
            base = None
    ok, why = _base_verdict(rc, timed_out, base, args.timeout)
    if not ok:
        _say(f"BASE ERROR ({why})")
        for ln in _bad_lines(base):
            _say(ln)
        return 2
    n = _counts(base)
    _say(f"BASE exit 0 | {len(base)} ids | {sha12} | {n['passed']} passed, {n['skipped']} skipped")

    all_good = True
    modules = {}
    for i, row in enumerate(rows):
        rid, file = row["id"], row["file"]
        path = wt / file
        original = path.read_bytes()
        verdict = None
        try:
            text = original.decode("utf-8")
        except UnicodeDecodeError:
            verdict = "ERROR (file is not UTF-8 text)"
        if verdict is None:
            count = text.count(row["anchor"])
            if count != 1:
                verdict = f"ANCHOR MISSING (count {count})"
        if verdict is None:
            mutated = text.replace(row["anchor"], row["replacement"], 1)
            if mutated == text:
                verdict = "ERROR (mutation does not change the file)"
            elif file.endswith(".py"):
                try:
                    compile(mutated, str(path), "exec")
                except SyntaxError as e:
                    verdict = f"ERROR (mutation does not compile: {e.msg}, line {e.lineno})"
        if verdict is None:
            module = _module_name(wt, file)
            if module is not None:
                if file not in modules:                     # once per file, unmutated, before the first write
                    menv = _child_env(tempfile.mkdtemp(prefix=f"pyc-mod-{i}-", dir=tmp))
                    modules[file] = _module_file(wt, module, menv, args.timeout)
                mok, where = modules[file]
                if not mok or Path(where) != path.resolve():
                    verdict = f"ERROR (code under test is {where})"
        prefix = None
        if verdict is None:
            prefix = tempfile.mkdtemp(prefix=f"pyc-{i}-", dir=tmp)
            env = _child_env(prefix)
            got = _env_line(env, wt, args.timeout)
            if got != f"True {prefix}":
                verdict = f"ERROR (ENV ERROR (got '{got}'))"
        if verdict is not None:                             # nothing was written, pytest not run
            _say(f"{rid} {verdict} | pytest not run")
            all_good = False
            continue
        junit = tmp / f"row-{i}.xml"
        try:
            path.write_bytes(mutated.encode("utf-8"))
            rc, timed_out, _secs = _run(pytest_cmd(wt, junit, args.paths, args.k, args.deselect), wt, env,
                                        args.timeout)
        finally:
            _restore(path, original)
        results = None
        if not timed_out and rc in (0, 1):
            try:
                results = read_junit(junit)
            except JunitError:
                results = None
        verdict, killed, missing, extra = _row_verdict(rc, timed_out, results, base, args.timeout)
        counts = (f"{_counts(results)['failed']} failed of {len(results)} ids" if results is not None
                  else "counts n/a")
        _say(f"{rid} {verdict} | {counts} | ENV True {prefix}")
        for k in killed:
            _say(f"    FAILED {k}")
        for m in missing:
            _say(f"MISSING {m}")
        for x in extra:
            _say(f"EXTRA {x}")
        if verdict not in ("KILLED", "SURVIVED"):
            all_good = False
        why = _restore_check(wt, repo, sha, file)           # R10
        if why:
            _say(f"NOT RESTORED: {file} ({why})")
            _say(f"STOPPED: {len(rows) - i - 1} rows not run")
            return 2
        _say(f"RESTORED {file} sha256 {hashlib.sha256(path.read_bytes()).hexdigest()[:12]}")
    _say(f"ROWS {len(rows)}")
    return 0 if all_good else 1


if __name__ == "__main__":
    sys.exit(main())
