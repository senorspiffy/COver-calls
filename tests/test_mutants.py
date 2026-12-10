"""scripts/mutants.py (item 124; RI-016, RI-012, RI-015, RI-009).

Every runner case runs main() in process on a small committed fixture repo (the test_probe_guardrails
pattern: no pyproject (except case d2, which adds one through monkeypatch.setitem), no .gitignore, on purpose).
Each case asserts its exact lines and the exit code.
Runner ids are junit keys `<classname>::<name>` (04 C2)."""
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from conftest import REPO

_spec = importlib.util.spec_from_file_location("mutants", REPO / "scripts" / "mutants.py")
mutants = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mutants)
_cspec = importlib.util.spec_from_file_location("check_pipeline_124", REPO / "scripts" / "check_pipeline.py")
cp = importlib.util.module_from_spec(_cspec)
_cspec.loader.exec_module(cp)

NO_GIT = pytest.mark.skipif(shutil.which("git") is None, reason="git not on PATH")


@pytest.fixture(autouse=True)
def _no_inherited_record(monkeypatch):
    """Item 140 round 2 (R2-C2): in step 8 this file runs inside a runner child whose MUTANTS_RECORD names the
    outer row's record; an inner runner must never inherit it (C3), so every test starts with it unset."""
    monkeypatch.delenv("MUTANTS_RECORD", raising=False)

FILES = {
    "pkg/__init__.py": "",
    "pkg/mod.py": "def f():\n    return 1\n\n\nG = 1\nFLAG = False\nTABLE = (1, 2)\n\n\ndef h():\n    return 3\n"
                  "# marker\n# dup\n# dup\n",
    "tests/test_mod.py": "import pytest\n\nfrom pkg import mod\n\n\n@pytest.fixture\ndef fx():\n"
                         "    assert mod.h() == 3\n    return 3\n\n\ndef test_f():\n    assert mod.f() == 1\n\n\n"
                         "def test_g():\n    assert mod.G == 1\n\n\n"
                         "@pytest.mark.skipif(not mod.FLAG, reason=\"FLAG off\")\ndef test_flag():\n"
                         "    assert False\n\n\ndef test_fx(fx):\n    assert fx == 3\n",
    "tests/test_tab.py": "import pytest\n\nfrom pkg import mod\n\n\n@pytest.mark.parametrize(\"v\", mod.TABLE)\n"
                         "def test_t(v):\n    assert v in (1, 2)\n",
    "tests/test_red.py": "def test_ok():\n    assert True\n\n\ndef test_bad():\n    assert False\n",
    "tests/test_slow.py": "import time\n\n\ndef test_sleep():\n    time.sleep(3)\n",
}
PATHS = ("tests/test_mod.py", "tests/test_tab.py")
HEX = "[0-9a-f]"
P = r"(\S+)"                                                # a pyc prefix dir


def _git(root, *args):
    return subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t",
                           "-c", "commit.gpgsign=false", *args],
                          capture_output=True, text=True, encoding="utf-8")


def _fixture(tmp_path):
    root = tmp_path / "repo"
    for name, body in FILES.items():
        f = root / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(body.encode("utf-8"))
    assert _git(root, "init", "-q").returncode == 0
    assert _git(root, "add", ".").returncode == 0
    assert _git(root, "commit", "-q", "-m", "fixture").returncode == 0
    return root


def _sha(root):
    return _git(root, "rev-parse", "HEAD").stdout.strip()


def _isolate(tmp_path, monkeypatch):
    """04 Extra research 3: no global or system git config (core.hooksPath, status.showUntrackedFiles)."""
    empty = tmp_path / "empty.gitconfig"
    empty.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")


def _hook(root, body):
    h = root / ".git" / "hooks" / "post-checkout"
    h.parent.mkdir(parents=True, exist_ok=True)
    h.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    h.chmod(0o755)


def _row(rid, anchor, replacement, file="pkg/mod.py"):
    return {"id": rid, "file": file, "anchor": anchor, "replacement": replacement}


def _hashes(root):
    return {str(f.relative_to(root)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(root.rglob("*")) if f.is_file() and ".git" not in f.relative_to(root).parts}


def _worktrees(root):
    out = _git(root, "worktree", "list", "--porcelain").stdout
    return sum(1 for ln in out.splitlines() if ln.startswith("worktree "))


def _main(root, tmp_path, capsys, rows, *extra, paths=PATHS, ref=None):
    rf = tmp_path / "rows.json"
    rf.write_text(json.dumps(rows), encoding="utf-8")
    argv = ["--repo", str(root), "--ref", ref or _sha(root), "--rows", str(rf)]
    if paths:
        argv += ["--paths", *paths]
    code = mutants.main([*argv, *extra])
    return code, capsys.readouterr().out.splitlines()


def _head(root, files=("pkg/mod.py", "tests/test_mod.py", "tests/test_tab.py")):
    sha = _sha(root)
    s = sha[:12]
    return ([re.escape(f"REF {sha} = {sha}")]
            + [f"FILE {re.escape(f)} sha256 {HEX}{{64}} == {s}:{re.escape(f)}" for f in files]
            + ["CLEAN 0 lines"])


def _expect(lines, patterns):
    assert len(lines) == len(patterns), "\n".join(lines)
    for ln, pat in zip(lines, patterns):
        assert re.fullmatch(pat, ln), (pat, ln, "\n".join(lines))


def _base(root, n=6, passed=5, skipped=1):
    return [f"ENV True {P}", re.escape(f"BASE exit 0 | {n} ids | {_sha(root)[:12]} | {passed} passed, "
                                       f"{skipped} skipped")]


SELECT = re.escape("SELECT tests/test_mod.py tests/test_tab.py")
RESTORED = f"RESTORED pkg/mod.py sha256 {HEX}{{12}}"


@NO_GIT
def test_a_killed_and_survived_exit_0(tmp_path, capsys):
    root = _fixture(tmp_path)
    before = _hashes(root)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2"),
                                                 _row("s1", "# marker", "# changed")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, rf"s1 SURVIVED \| 0 failed of 6 ids \| ENV True {P}", RESTORED, "ROWS 2"])
    assert code == 0
    assert _hashes(root) == before
    assert _git(root, "status", "--porcelain").stdout == ""
    assert _worktrees(root) == 1


@NO_GIT
def test_b_red_base_stops_before_rows(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")],
                        paths=(*PATHS, "tests/test_red.py"))
    _expect(lines, _head(root, ("pkg/mod.py", "tests/test_mod.py", "tests/test_red.py", "tests/test_tab.py"))
            + [re.escape("SELECT tests/test_mod.py tests/test_tab.py tests/test_red.py"), f"ENV True {P}",
               re.escape("BASE ERROR (exit 1, 1 failed, 6 passed, 0 errors, 1 skipped)"),
               re.escape("    FAILED tests.test_red::test_bad")])
    assert code == 2


EXIT_TEST = ("import pytest\n\n\ndef test_ok():\n    assert True\n\n\n"
             "def test_zz():\n    pytest.exit(\"stop\", returncode=1)\n\n\ndef test_zzz():\n    assert True\n")
EXIT_HOOK = "def pytest_sessionfinish(session, exitstatus):\n    session.exitstatus = 1\n"


@NO_GIT
@pytest.mark.parametrize("shape", ["exit", "hook"])
def test_b2_base_exit_1_with_0_failed_stops(tmp_path, capsys, monkeypatch, shape):
    """Round 2 (06 F-3, RI-016 122 shape): pytest exits 1 with no failed and no error id (pytest.exit with
    returncode=1, which also stops the pass early; or a sessionfinish hook). BASE is an error, never exit 0.
    [hook] is that shape; [exit] stops at the nameless testcase, item 131."""
    if shape == "exit":
        monkeypatch.setitem(FILES, "tests/test_exit.py", EXIT_TEST)
        paths, files = ("tests/test_exit.py",), ("pkg/mod.py", "tests/test_exit.py")
        # Measured (pytest 9.1.1): the junit holds test_ok and a nameless `<testcase time="0.000" />` for the
        # aborted test_zz; read_junit refuses it (item 131), so BASE has no junit result.
        select, why = "SELECT tests/test_exit.py", "no junit result"
    else:
        monkeypatch.setitem(FILES, "tests/conftest.py", EXIT_HOOK)
        paths, files = PATHS, ("pkg/mod.py", "tests/conftest.py", "tests/test_mod.py", "tests/test_tab.py")
        select, why = "SELECT tests/test_mod.py tests/test_tab.py", "exit 1, 0 failed, 5 passed, 0 errors, 1 skipped"
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")], paths=paths)
    _expect(lines, _head(root, files) + [re.escape(select), f"ENV True {P}", re.escape(f"BASE ERROR ({why})")])
    assert code == 2
    assert not any(ln.startswith("BASE exit 0") for ln in lines), lines


@NO_GIT
def test_b3_base_exit_0_aborted_stops(tmp_path, capsys, monkeypatch):
    """R2-a (item 131): pytest.exit(returncode=0) aborts the pass with exit 0; the nameless testcase is
    refused, never a passed id."""
    monkeypatch.setitem(FILES, "tests/test_exit.py", EXIT_TEST.replace("returncode=1", "returncode=0"))
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")], paths=("tests/test_exit.py",))
    _expect(lines, _head(root, ("pkg/mod.py", "tests/test_exit.py")) + [
        re.escape("SELECT tests/test_exit.py"), f"ENV True {P}", re.escape("BASE ERROR (no junit result)")])
    assert code == 2
    assert not any(ln.startswith("BASE exit 0") for ln in lines), lines


@NO_GIT
def test_b3r_row_exit_0_aborted_is_error(tmp_path, capsys):
    """R2-a (item 131): a row whose run aborts with pytest.exit(returncode=0) leaves a nameless testcase; the
    row is ERROR (no junit result), never SURVIVED."""
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys,
                        [_row("k1", "return 1", "return __import__(\"pytest\").exit(\"stop\", returncode=0)")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape("k1 ERROR (no junit result) | counts n/a | ENV True ") + P, RESTORED, "ROWS 1"])
    assert code == 1


@NO_GIT
def test_b2r_row_exit_1_with_0_failed_is_error(tmp_path, capsys, monkeypatch):
    """Round 2 (R9 "exit 1 and 0 failed"): a row whose run exits 1 with the same ids and no failed id is a row
    ERROR, never SURVIVED."""
    monkeypatch.setitem(FILES, "tests/conftest.py", "def pytest_sessionfinish(session, exitstatus):\n"
                                                    "    pass  # hook-124\n")
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys,
                        [_row("b2r", "    pass  # hook-124", "    session.exitstatus = 1", file="tests/conftest.py")])
    _expect(lines, _head(root, ("tests/conftest.py", "tests/test_mod.py", "tests/test_tab.py"))   # no row on pkg/mod.py
            + [SELECT] + _base(root) + [
                rf"b2r ERROR \(exit 1 with 0 failed\) \| 0 failed of 6 ids \| ENV True {P}",
                f"RESTORED tests/conftest\\.py sha256 {HEX}{{12}}", "ROWS 1"])
    assert code == 1


@NO_GIT
@pytest.mark.parametrize("k, why", [("nosuch", "pytest exit 5"), ("test_flag", "0 passed")], ids=["c", "c2"])
def test_c_base_selects_nothing_passing(tmp_path, capsys, k, why):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")], "-k", k)
    _expect(lines, _head(root) + [re.escape(f"SELECT tests/test_mod.py tests/test_tab.py -k {k}"),
                                  f"ENV True {P}", re.escape(f"BASE ERROR ({why})")])
    assert code == 2


@NO_GIT
def test_d_stale_test_file_stops_before_base(tmp_path, capsys, monkeypatch):
    """The 120 shape: a file the rows do not mutate differs from the commit."""
    _isolate(tmp_path, monkeypatch)
    root = _fixture(tmp_path)
    _hook(root, 'echo "# stale" >> tests/test_mod.py\n')
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    s = _sha(root)[:12]
    head = _head(root)
    head[2] = (rf"STALE: tests/test_mod\.py sha256 {HEX}{{12}} != {s}:tests/test_mod\.py {HEX}{{12}} "
               r"\(check core\.autocrlf and filter config\)")
    _expect(lines, head[:-1])
    assert code == 2


@NO_GIT
def test_d2_stale_pyproject_stops_before_base(tmp_path, capsys, monkeypatch):
    """a tracked pyproject.toml (probed by name, mutants.py L120) made stale by a post-checkout hook stops before
    BASE (A1 row a5, item 132)"""
    monkeypatch.setitem(FILES, "pyproject.toml", '[project]\nname = "fx132"\n')
    _isolate(tmp_path, monkeypatch)
    root = _fixture(tmp_path)
    _hook(root, 'echo "# stale" >> pyproject.toml\n')
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    s = _sha(root)[:12]
    head = _head(root, ("pkg/mod.py", "pyproject.toml", "tests/test_mod.py", "tests/test_tab.py"))
    head[2] = (rf"STALE: pyproject\.toml sha256 {HEX}{{12}} != {s}:pyproject\.toml {HEX}{{12}} "
               r"\(check core\.autocrlf and filter config\)")
    _expect(lines, head[:-1])
    assert code == 2
    assert sum(ln.startswith("STALE: pyproject.toml ") for ln in lines) == 1, lines
    assert not any(ln.startswith(("DIRTY", "BASE", "CLEAN")) for ln in lines), lines


@NO_GIT
@pytest.mark.skipif(shutil.which("sed") is None, reason="sed not on PATH")
def test_e_smudge_filter_is_stale(tmp_path, capsys, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    root = _fixture(tmp_path)
    assert _git(root, "config", "filter.x.smudge", "sed s/marker/smudged/").returncode == 0
    (root / ".git" / "info").mkdir(exist_ok=True)
    (root / ".git" / "info" / "attributes").write_text("pkg/mod.py filter=x\n", encoding="utf-8")
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    s = _sha(root)[:12]
    head = _head(root)
    head[1] = (rf"STALE: pkg/mod\.py sha256 {HEX}{{12}} != {s}:pkg/mod\.py {HEX}{{12}} "
               r"\(check core\.autocrlf and filter config\)")
    _expect(lines, head[:-1])
    assert code == 2


@NO_GIT
def test_f_untracked_file_is_dirty(tmp_path, capsys, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    root = _fixture(tmp_path)
    assert _git(root, "config", "status.showUntrackedFiles", "no").returncode == 0
    _hook(root, 'echo "x = 1" > tests/test_extra.py\n')
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root)[:-1] + [re.escape("DIRTY: ?? tests/test_extra.py")])
    assert code == 2


@NO_GIT
def test_f2_git_status_failure_is_never_clean(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    monkeypatch.setattr(mutants, "_git_status", lambda wt: (128, []))
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root)[:-1] + [re.escape("SETUP: git status failed (128)")])
    assert code == 2


@NO_GIT
def test_g_changed_id_set_is_never_killed(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("g", "TABLE = (1, 2)", "TABLE = (1,)")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"g IDS CHANGED \(-1 \+0\) \| 0 failed of 5 ids \| ENV True {P}",
        re.escape("MISSING tests.test_tab::test_t[2]"), RESTORED, "ROWS 1"])
    assert code == 1


@NO_GIT
def test_g2_same_count_other_ids_is_ids_changed(tmp_path, capsys):
    """same count, other ids: the set compare, not the count, gives IDS CHANGED (A1 row a1, item 132)"""
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("g2", "def test_g():", "def test_g2():",
                                                      file="tests/test_mod.py")])
    _expect(lines, _head(root, ("tests/test_mod.py", "tests/test_tab.py")) + [SELECT] + _base(root) + [
        rf"g2 IDS CHANGED \(-1 \+1\) \| 0 failed of 6 ids \| ENV True {P}",
        re.escape("MISSING tests.test_mod::test_g"), re.escape("EXTRA tests.test_mod::test_g2"),
        f"RESTORED tests/test_mod\\.py sha256 {HEX}{{12}}", "ROWS 1"])
    assert code == 1


@NO_GIT
@pytest.mark.parametrize("rid, body, failed", [("g3", "assert True", 0), ("g3f", "assert False", 1)],
                         ids=["g3", "g3f"])
def test_g3_row_only_adds_ids_is_ids_changed(tmp_path, capsys, rid, body, failed):
    """item 140 step 1 (132 A1 F1, a1m): a row that only adds an id is IDS CHANGED (-0 +1), never SURVIVED (g3)
    and never a crash on the BASE lookup (g3f)."""
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row(rid, "def test_g():", f"def test_g3():\n    {body}\n\n\n"
                                                      "def test_g():", file="tests/test_mod.py")])
    _expect(lines, _head(root, ("tests/test_mod.py", "tests/test_tab.py")) + [SELECT] + _base(root) + [
        rf"{rid} IDS CHANGED \(-0 \+1\) \| {failed} failed of 7 ids \| ENV True {P}",
        re.escape("EXTRA tests.test_mod::test_g3"), f"RESTORED tests/test_mod\\.py sha256 {HEX}{{12}}", "ROWS 1"])
    assert code == 1


@NO_GIT
def test_h_failed_id_not_passed_in_base_is_not_a_kill(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("h", "FLAG = False", "FLAG = True")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape("h ERROR (failed only ids not passed in BASE: tests.test_mod::test_flag) | 1 failed of 6 ids | "
                  "ENV True ") + P, RESTORED, "ROWS 1"])
    assert code == 1


@NO_GIT
@pytest.mark.parametrize("rid, anchor, repl, verdict, counts", [
    ("i", "# marker", "import nosuchmod_124", "ERROR (pytest exit 2)", "counts n/a"),
    ("p", "return 3", "return 4", "ERROR (1 errors)", "0 failed of 6 ids"),
], ids=["i", "p"])
def test_i_p_row_errors(tmp_path, capsys, rid, anchor, repl, verdict, counts):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row(rid, anchor, repl)])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape(f"{rid} {verdict} | {counts} | ENV True ") + P, RESTORED, "ROWS 1"])
    assert code == 1


@NO_GIT
def test_j_k_rows_that_never_run_pytest(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [
        _row("j0", "nosuch", "x"), _row("j2", "# dup", "# x"), _row("k", "return 1", "return ("),
        _row("k0", "return 1", "return 1")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape("j0 ANCHOR MISSING (count 0) | pytest not run"),
        re.escape("j2 ANCHOR MISSING (count 2) | pytest not run"),
        r"k ERROR \(mutation does not compile: .+, line 2\) \| pytest not run",
        re.escape("k0 ERROR (mutation does not change the file) | pytest not run"), "ROWS 4"])
    assert code == 1


@NO_GIT
def test_l_not_restored_stops_the_run(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    monkeypatch.setattr(mutants, "_restore", lambda path, original: None)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2"),
                                                 _row("s1", "# marker", "# changed")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        rf"NOT RESTORED: pkg/mod\.py \(sha256 {HEX}{{12}} != blob {HEX}{{12}}\)", "STOPPED: 1 rows not run"])
    assert code == 2
    assert _worktrees(root) == 1


@NO_GIT
def test_m_env_per_run(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    monkeypatch.setenv("PYTEST_ADDOPTS", "-k nosuch")
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2"),
                                                 _row("s1", "# marker", "# changed")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, rf"s1 SURVIVED \| 0 failed of 6 ids \| ENV True {P}", RESTORED, "ROWS 2"])
    assert code == 0
    prefixes = [m[1] for ln in lines if (m := re.search(r"ENV True (\S+)$", ln))]
    assert len(prefixes) == 3 and len(set(prefixes)) == 3, lines
    for p in prefixes:
        assert Path(p).name.startswith("pyc-") and Path(p).is_absolute()
        assert "/wt/" not in p + "/" and not p.endswith("/wt"), p


@NO_GIT
def test_m_env_line_mismatch_stops_before_base(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    monkeypatch.setattr(mutants, "_env_line", lambda env, wt, timeout: "False None")
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root) + [SELECT, re.escape("ENV ERROR (got 'False None')")])
    assert code == 2


@NO_GIT
@pytest.mark.parametrize("got", ["", "True"], ids=["empty", "true-only"])
def test_m2_env_line_part_of_expected_stops_before_base(tmp_path, capsys, monkeypatch, got):
    """Round 2 (06 F-2, RI-002/RI-012): an env line that is part of the expected text (the child printed nothing,
    or a cut-off `True`) is an ENV ERROR, never a pass."""
    root = _fixture(tmp_path)
    monkeypatch.setattr(mutants, "_env_line", lambda env, wt, timeout: got)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root) + [SELECT, re.escape(f"ENV ERROR (got '{got}')")])
    assert code == 2


@NO_GIT
@pytest.mark.parametrize("got", ["", "True"], ids=["empty", "true-only"])
def test_m2r_row_env_line_part_of_expected_is_row_error(tmp_path, capsys, monkeypatch, got):
    """Round 2 (06 F-2, row twin): BASE gets the real env line; the row's env line is part of the expected text.
    The row is an ERROR, pytest is not run and nothing is written (no RESTORED line)."""
    root = _fixture(tmp_path)
    real, calls = mutants._env_line, []

    def fake(env, wt, timeout):
        calls.append(1)
        return real(env, wt, timeout) if len(calls) == 1 else got
    monkeypatch.setattr(mutants, "_env_line", fake)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape(f"k1 ERROR (ENV ERROR (got '{got}')) | pytest not run"), "ROWS 1"])
    assert code == 1
    assert len(calls) == 2, calls


@NO_GIT
def test_n_row_timeout(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("n", "return 1", '__import__("time").sleep(10) or 1')],
                        "--timeout", "5")
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape("n ERROR (timeout 5 s) | counts n/a | ENV True ") + P, RESTORED, "ROWS 1"])
    assert code == 1


@NO_GIT
def test_n2_base_timeout(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [], "--timeout", "1", paths=("tests/test_slow.py",))
    _expect(lines, _head(root, ("tests/test_slow.py",)) + [
        re.escape("SELECT tests/test_slow.py"), f"ENV True {P}", re.escape("BASE ERROR (timeout 1 s)")])
    assert code == 2


RESERVED_IDS = ("BASE", "ROWS", "ENV", "FILE", "REF", "SELECT", "CLEAN", "STALE", "DIRTY", "SETUP", "STOPPED",
                "RESTORED", "SCRATCH", "MEMORY")


def test_reserved_tuple_is_the_planned_one():
    assert mutants.RESERVED == RESERVED_IDS


def _setup_case(tmp_path, capsys, root, rows, extra=(), paths=PATHS, ref=None, rows_text=None):
    rf = tmp_path / "rows.json"
    rf.write_text(json.dumps(rows) if rows_text is None else rows_text, encoding="utf-8")
    argv = ["--repo", str(root), "--ref", ref or _sha(root), "--rows", str(rf)]
    if paths:
        argv += ["--paths", *paths]
    code = mutants.main([*argv, *extra])
    return code, capsys.readouterr().out.splitlines()


GOOD = [_row("k1", "return 1", "return 2")]


def _fake_getrlimit(monkeypatch, hard):
    """Item 140 round 2 (F7, cc1): getrlimit answers (1, hard) only for RLIMIT_AS, unlimited for any other
    resource; returns the list of resources asked for."""
    import resource
    asked = []

    def fake(r):
        asked.append(r)
        return (1, hard) if r == resource.RLIMIT_AS else (resource.RLIM_INFINITY, resource.RLIM_INFINITY)
    monkeypatch.setattr(resource, "getrlimit", fake)
    return asked


@NO_GIT
@pytest.mark.parametrize("case", [
    "git", "ref", "scratch_in", "scratch_root", "scratch_file", "scratch_noparent", "scratch_in_missing",
    "scratch_badref",
    "memcap0", "memcap_neg", "cap_unsupported", "cap_getrlimit_raises", "cap_hard_below", "cap_hard_zero",
    "plugin_missing",
    "unreadable", "notlist", "noanchor", "dup", "badid", "notincommit", "dotdot", "abs", "pathempty", "pathdot",
    "nopaths", "notobject",
])
def test_o_setup_refusals(tmp_path, capsys, monkeypatch, case):
    root = _fixture(tmp_path)
    s = _sha(root)[:12]
    rows, extra, paths, ref, text = GOOD, (), PATHS, None, None
    absent = None                                           # item 140: a path the refusal must not create
    if case == "git":
        monkeypatch.setattr(mutants.shutil, "which", lambda name: None)
        want = "SETUP: git not found"
    elif case == "ref":
        ref, want = "nosuchref", "SETUP: ref nosuchref not found"
    elif case == "scratch_in":
        (root / "sub").mkdir()
        extra, want = ("--scratch", str(root / "sub")), f"SETUP: scratch {root / 'sub'} is inside the repo"
    elif case == "scratch_root":
        extra, want = ("--scratch", str(root)), f"SETUP: scratch {root} is inside the repo"
    elif case == "scratch_file":
        (tmp_path / "afile").write_text("x", encoding="utf-8")
        extra = ("--scratch", str(tmp_path / "afile"))
        want = f"SETUP: scratch {tmp_path / 'afile'} is not a directory"
    elif case == "scratch_noparent":
        extra, absent = ("--scratch", str(tmp_path / "nope" / "sub")), tmp_path / "nope"
        want = f"SETUP: scratch {tmp_path / 'nope' / 'sub'} parent does not exist"
    elif case == "scratch_in_missing":
        extra, absent = ("--scratch", str(root / "newsub")), root / "newsub"
        want = f"SETUP: scratch {root / 'newsub'} is inside the repo"
    elif case == "scratch_badref":
        extra, absent = ("--scratch", str(tmp_path / "new")), tmp_path / "new"
        ref, want = "nosuchref", "SETUP: ref nosuchref not found"
    elif case in ("memcap0", "memcap_neg"):
        v = "0" if case == "memcap0" else "-1"
        extra, want = ("--mem-cap", v), f"SETUP: --mem-cap {v} is not a positive byte count"
    elif case == "cap_unsupported":
        monkeypatch.setitem(sys.modules, "resource", None)
        want = "SETUP: memory cap not supported (ModuleNotFoundError)"   # measured: an ImportError subclass
    elif case == "cap_getrlimit_raises":
        import resource

        def boom(r):
            raise OSError("no")
        monkeypatch.setattr(resource, "getrlimit", boom)
        want = "SETUP: memory cap not supported (OSError)"
    elif case == "cap_hard_below":
        asked = _fake_getrlimit(monkeypatch, 3071999999)
        want = "SETUP: --mem-cap 3072000000 is above the inherited hard limit 3071999999"
    elif case == "cap_hard_zero":
        asked = _fake_getrlimit(monkeypatch, 0)                # round 3: 0 is a real limit, below any cap
        want = "SETUP: --mem-cap 3072000000 is above the inherited hard limit 0"
    elif case == "plugin_missing":
        monkeypatch.setattr(mutants, "PLUGIN", tmp_path / "nosuch" / "_mutants_rec.py")
        want = f"SETUP: run record plugin {tmp_path / 'nosuch' / '_mutants_rec.py'} not found"
    elif case == "unreadable":
        text = "{not json"
        want = None
    elif case == "notlist":
        text, want = '{"id": "x"}', f"SETUP: rows file {tmp_path / 'rows.json'} is not a JSON list"
    elif case == "noanchor":
        rows, want = [{"id": "x", "file": "pkg/mod.py", "replacement": "y"}], "SETUP: row 1 lacks anchor"
    elif case == "notobject":
        rows, want = ["x"], "SETUP: row 1 is not a JSON object"
    elif case == "dup":
        rows, want = GOOD + GOOD, "SETUP: row id 'k1' is used twice"
    elif case == "badid":
        rows, want = [_row("1x", "return 1", "return 2")], "SETUP: row id '1x' is not [A-Za-z][A-Za-z0-9_.-]*"
    elif case == "notincommit":
        rows = [_row("k1", "return 1", "return 2", file="pkg/absent.py")]
        want = f"SETUP: row k1 file pkg/absent.py not in {s}"
    elif case == "dotdot":
        rows, want = [_row("k1", "x", "y", file="../x")], "SETUP: path ../x is not repo-relative"
    elif case == "abs":
        rows, want = [_row("k1", "x", "y", file="/abs")], "SETUP: path /abs is not repo-relative"
    elif case == "pathempty":
        paths, want = ("tests/nosuch.py",), f"SETUP: path tests/nosuch.py not in {s}"
    elif case == "pathdot":
        paths, want = ("./tests/test_mod.py",), "SETUP: path ./tests/test_mod.py is not repo-relative"
    else:
        paths, want = (), "SETUP: no --paths"
    code, lines = _setup_case(tmp_path, capsys, root, rows, extra, paths, ref, text)
    assert len(lines) == 1, lines
    if want is None:
        assert re.fullmatch(rf"SETUP: rows file {re.escape(str(tmp_path / 'rows.json'))} unreadable \(.+\)",
                            lines[0]), lines
    else:
        assert lines[0] == want
    assert code == 2
    assert _worktrees(root) == 1
    if absent is not None:
        assert not absent.exists(), absent
    if case in ("cap_hard_below", "cap_hard_zero"):
        import resource
        assert asked == [resource.RLIMIT_AS], asked


@NO_GIT
@pytest.mark.parametrize("rid", RESERVED_IDS)
def test_o_reserved_ids_refused(tmp_path, capsys, rid):
    root = _fixture(tmp_path)
    code, lines = _setup_case(tmp_path, capsys, root, [_row(rid, "return 1", "return 2")])
    assert lines == [f"SETUP: row id '{rid}' is reserved"]
    assert code == 2
    assert _worktrees(root) == 1


@NO_GIT
def test_q_module_check(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    seen = []
    real = mutants._module_file

    def spy(wt, module, env, timeout):
        ok, where = real(wt, module, env, timeout)
        seen.append((module, ok, where, str((Path(wt) / "pkg" / "mod.py").resolve())))
        return ok, where
    monkeypatch.setattr(mutants, "_module_file", spy)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    assert code == 0 and lines[-1] == "ROWS 1", lines
    assert len(seen) == 1 and seen[0][0] == "pkg.mod" and seen[0][1] is True and seen[0][2] == seen[0][3]

    monkeypatch.setattr(mutants, "_module_file", lambda wt, module, env, timeout: (True, "/elsewhere/mod.py"))
    code, lines = _main(root, tmp_path, capsys, [_row("q", "return 1", "return 2"),
                                                 _row("t", "assert mod.G == 1", "assert mod.G == 2",
                                                      file="tests/test_mod.py")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape("q ERROR (code under test is /elsewhere/mod.py) | pytest not run"),
        rf"t KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_g"),
        f"RESTORED tests/test_mod\\.py sha256 {HEX}{{12}}", "ROWS 2"])
    assert code == 1


def test_q_module_name_rule(tmp_path):
    (tmp_path / "pkg" / "sub").mkdir(parents=True)
    (tmp_path / "pkg" / "__init__.py").write_text("")
    (tmp_path / "pkg" / "sub" / "__init__.py").write_text("")
    (tmp_path / "scripts").mkdir()
    assert mutants._module_name(tmp_path, "pkg/mod.py") == "pkg.mod"
    assert mutants._module_name(tmp_path, "pkg/sub/x.py") == "pkg.sub.x"
    assert mutants._module_name(tmp_path, "pkg/__init__.py") == "pkg"
    assert mutants._module_name(tmp_path, "scripts/x.py") is None
    assert mutants._module_name(tmp_path, "pkg/data.json") is None
    assert mutants._module_name(tmp_path, "top.py") is None


def test_r_source_pins():
    src = (REPO / "scripts" / "mutants.py").read_text(encoding="utf-8")
    assert "file_digest" not in src
    cmd = mutants.pytest_cmd(Path("/w"), Path("/j.xml"), ["tests/a.py"], "x and y", ["tests/a.py::t"], 3072000000)
    assert "-I" not in cmd
    assert cmd[1:3] == ["-c", mutants.LAUNCHER]
    assert cmd == [mutants.sys.executable, "-c", mutants.LAUNCHER, "3072000000", mutants.sys.executable, "-m",
                   "pytest", "-q", "-p", "no:cacheprovider", "-p", "_mutants_rec", "-rfE", "--rootdir=/w",
                   "--junit-xml=/j.xml", "tests/a.py", "-k", "x and y", "--deselect=tests/a.py::t"]
    assert mutants.pytest_cmd(Path("/w"), Path("/j.xml"), ["tests/a.py"], None, [], 1)[-1] == "tests/a.py"


@NO_GIT
def test_s_contract_with_check_pipeline(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2"),
                                                 _row("s1", "# marker", "# changed")])
    assert code == 0
    base = [ln for ln in lines if ln.startswith("BASE ")]
    m = cp.BASE_LINE.fullmatch(base[0])
    assert len(base) == 1 and m and (m[1], m[2]) == ("6", _sha(root)[:12])
    r = cp.ROWS_LINE.fullmatch(lines[-1])
    assert r and int(r[1]) == 2
    assert not any(cp.ROWS_LINE.fullmatch(ln) or cp.BASE_LINE.fullmatch(ln) for ln in lines if ln not in
                   (base[0], lines[-1]))


@NO_GIT
def test_t_blob_unreadable_is_not_in_commit(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    real = mutants._blob
    monkeypatch.setattr(mutants, "_blob", lambda repo, sha, path: None if path == "tests/test_tab.py"
                        else real(repo, sha, path))
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    head = _head(root)
    head[3] = re.escape("NOT IN COMMIT: tests/test_tab.py")
    _expect(lines, head[:-1])
    assert code == 2


@NO_GIT
@pytest.mark.parametrize("fail_on", [1, 2], ids=["u", "u2"])
def test_u_junit_unreadable(tmp_path, capsys, monkeypatch, fail_on):
    root = _fixture(tmp_path)
    real = mutants.read_junit
    calls = []

    def fake(path):
        calls.append(path)
        if len(calls) == fail_on:
            raise mutants.JunitError("gone")
        return real(path)
    monkeypatch.setattr(mutants, "read_junit", fake)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    if fail_on == 1:
        _expect(lines, _head(root) + [SELECT, f"ENV True {P}", re.escape("BASE ERROR (no junit result)")])
        assert code == 2
    else:
        _expect(lines, _head(root) + [SELECT] + _base(root) + [
            re.escape("k1 ERROR (no junit result) | counts n/a | ENV True ") + P, RESTORED, "ROWS 1"])
        assert code == 1


@NO_GIT
def test_v_deselect(tmp_path, capsys):
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")],
                        "--deselect", "tests/test_mod.py::test_g")
    _expect(lines, _head(root) + [
        re.escape("SELECT tests/test_mod.py tests/test_tab.py --deselect=tests/test_mod.py::test_g")]
        + _base(root, n=5, passed=4) + [
        rf"k1 KILLED \| 1 failed of 5 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, "ROWS 1"])
    assert code == 0


@NO_GIT
def test_w_untracked_write_is_not_restored(tmp_path, capsys, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("w", "G = 1", 'G = open("pkg/leak.txt", "w").close() or 1'),
                                                 _row("s1", "# marker", "# changed")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"w SURVIVED \| 0 failed of 6 ids \| ENV True {P}",
        re.escape("NOT RESTORED: pkg/mod.py (git status: ?? pkg/leak.txt)"), "STOPPED: 1 rows not run"])
    assert code == 2
    assert _worktrees(root) == 1


def test_ref_is_required(capsys):
    """Item 138 (b): the templates name `--ref <that sha>` because the runner refuses to start without it."""
    with pytest.raises(SystemExit) as e:
        mutants.main(["--rows", "x"])
    assert e.value.code == 2
    assert "the following arguments are required: --ref" in capsys.readouterr().err


# ---- item 140: --scratch creation, run record plugin, memory cap ----

@NO_GIT
@pytest.mark.parametrize("name", ["new", "zzz"])
def test_scratch_created(tmp_path, capsys, name):
    """C4/Decision 6: a missing --scratch (last component) is made after every SETUP check, named first.
    [zzz] (round 2 F4, sp05): a sibling that sorts after `repo` is not inside the repo."""
    root = _fixture(tmp_path)
    new = tmp_path / name
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")], "--scratch", str(new))
    _expect(lines, [re.escape(f"SCRATCH created {new.resolve()}")] + _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, "ROWS 1"])
    assert code == 0
    assert new.is_dir() and list(new.iterdir()) == []


@NO_GIT
def test_scratch_existing_dir_used(tmp_path, capsys):
    """Round 2 F2 (sp10): an existing empty --scratch dir is used, not refused, and gets no SCRATCH line."""
    root = _fixture(tmp_path)
    have = tmp_path / "have"
    have.mkdir()
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")], "--scratch", str(have))
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, "ROWS 1"])
    assert code == 0
    assert have.is_dir() and list(have.iterdir()) == []


C6_CONFTEST = ("import pytest\n\n\n@pytest.hookimpl(tryfirst=True)\ndef pytest_runtest_protocol(item, nextitem):\n"
               "    return True if item.name == \"test_g\" else None\n")


@NO_GIT
def test_x_base_ids_differ_from_collection(tmp_path, capsys, monkeypatch):
    """C6: test_g is collected but never reported; BASE junit holds 5 ids, _base_verdict is ok, and only the
    collection compare stops the run."""
    monkeypatch.setitem(FILES, "tests/conftest.py", C6_CONFTEST)
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root, ("pkg/mod.py", "tests/conftest.py", "tests/test_mod.py", "tests/test_tab.py"))
            + [SELECT, f"ENV True {P}", re.escape("BASE ERROR (ids differ from collection: -1 +0)"),
               re.escape("MISSING tests.test_mod::test_g")])
    assert code == 2


def _record_none_on(monkeypatch, n):
    """_read_record returns None on its n-th call (1 = BASE, 2 = first row), else the real result."""
    real, calls = mutants._read_record, []

    def fake(path):
        calls.append(path)
        return None if len(calls) == n else real(path)
    monkeypatch.setattr(mutants, "_read_record", fake)
    return calls


@NO_GIT
def test_x2_no_collection_record(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    _record_none_on(monkeypatch, 1)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root) + [SELECT, f"ENV True {P}", re.escape("BASE ERROR (no collection record)")])
    assert code == 2


_BX, _BY, _BZ = "tests/test_a.py::test_x", "tests/test_a.py::test_y", "tests/test_a.py::test_z"


@pytest.mark.parametrize("collected, base, want", [
    ([_BX, _BY], [_BX, _BY], (None, [])),
    ([_BX, _BY], [_BX], ("ids differ from collection: -1 +0", ["MISSING tests.test_a::test_y"])),
    ([_BX], [_BX, _BZ], ("ids differ from collection: -0 +1", ["EXTRA tests.test_a::test_z"])),
    ([_BX, _BY], [_BX, _BZ], ("ids differ from collection: -1 +1",
                              ["MISSING tests.test_a::test_y", "EXTRA tests.test_a::test_z"])),
], ids=["same", "missing", "extra", "both"])
def test_base_record_verdict_sides(collected, base, want):
    """Round 2 F1 (br04, br5): both sides of `missing or extra`, as a unit test (an EXTRA junit id end to end
    would need pytest's private report API; 04 round 2 notes)."""
    b = {mutants.junit_key(n): "passed" for n in base}
    assert mutants._base_record_verdict({"collected": collected, "memory": []}, b) == want


@NO_GIT
def test_no_run_record_row(tmp_path, capsys, monkeypatch):
    """A row with no run record is ERROR (no run record), never KILLED (k1 kills test_f otherwise)."""
    root = _fixture(tmp_path)
    calls = _record_none_on(monkeypatch, 2)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        re.escape("k1 ERROR (no run record) | 1 failed of 6 ids | ENV True ") + P, RESTORED, "ROWS 1"])
    assert code == 1
    assert len(calls) == 2, calls


_GOOD_REC = ['{"start": true}', '{"collected": ["tests/test_a.py::test_x", "tests/test_a.py::test_y[1]"]}',
             '{"memory": "tests/test_a.py::test_x", "when": "call"}',
             '{"memory": "tests/test_a.py::test_y[1]", "when": "setup"}']
_RECORD_SHAPES = {
    "missing": None,
    "empty": "",
    "badjson": '{"start": true}\n{nope\n{"collected": []}\n',
    "listline": '{"start": true}\n[1]\n{"collected": []}\n',
    "nostart": '{"collected": []}\n',
    "twostarts": '{"start": true}\n{"start": true}\n{"collected": []}\n',
    "nocollected": '{"start": true}\n',
    "twocollected": '{"start": true}\n{"collected": []}\n{"collected": []}\n',
    "notstr": '{"start": true}\n{"collected": [1]}\n',
    "collectedstr": '{"start": true}\n{"collected": "tests/a.py::t"}\n',
    "unknownkey": '{"start": true}\n{"other": 1}\n{"collected": []}\n',
    "memnotstr": '{"start": true}\n{"collected": []}\n{"memory": 1, "when": "call"}\n',
    "whennotstr": '{"start": true}\n{"collected": []}\n{"memory": "tests/test_a.py::test_x"}\n',
    "good": "\n".join(_GOOD_REC) + "\n",
}


def test_read_record_shapes(tmp_path):
    got = {}
    for name, text in _RECORD_SHAPES.items():
        f = tmp_path / f"{name}.jsonl"
        if text is not None:
            f.write_text(text, encoding="utf-8")
        got[name] = mutants._read_record(f)
    assert [n for n, v in got.items() if v is None] == [n for n in _RECORD_SHAPES if n != "good"]
    assert got["good"] == {"collected": ["tests/test_a.py::test_x", "tests/test_a.py::test_y[1]"],
                           "memory": [("tests/test_a.py::test_x", "call"), ("tests/test_a.py::test_y[1]", "setup")]}


@NO_GIT
def test_m3_inherited_record_env_is_replaced(tmp_path, capsys, monkeypatch):
    """C3: an inherited MUTANTS_RECORD/PYTHONPATH (step 8 runs this file under the runner) never reaches the
    record: each pytest child gets its own file and the plugin dir first on PYTHONPATH."""
    outer = tmp_path / "outer.jsonl"
    monkeypatch.setenv("MUTANTS_RECORD", str(outer))
    monkeypatch.setenv("PYTHONPATH", str(tmp_path / "elsewhere"))
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2"),
                                                 _row("s1", "# marker", "# changed")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, rf"s1 SURVIVED \| 0 failed of 6 ids \| ENV True {P}", RESTORED, "ROWS 2"])
    assert code == 0
    assert not outer.exists()


CAP_TEST = ("import resource\n\n\ndef test_cap():\n"
            "    assert resource.getrlimit(resource.RLIMIT_AS) == ({n}, {n})\n")


@NO_GIT
@pytest.mark.parametrize("cap", [None, 2048000000], ids=["default", "2048000000"])
def test_cap_in_child(tmp_path, capsys, monkeypatch, cap):
    """Decision 4/5: each pytest child runs under RLIMIT_AS = (cap, cap); the default is 3072000000.
    [2048000000] is L1's killer under step 8 (Extra research 4: [default] holds by inheritance there)."""
    n = cap or 3072000000
    monkeypatch.setitem(FILES, "tests/test_cap.py", CAP_TEST.format(n=n))
    root = _fixture(tmp_path)
    extra = () if cap is None else ("--mem-cap", str(cap))
    code, lines = _main(root, tmp_path, capsys, [], *extra, paths=("tests/test_cap.py",))
    _expect(lines, _head(root, ("tests/test_cap.py",)) + [
        re.escape("SELECT tests/test_cap.py"), f"ENV True {P}",
        re.escape(f"BASE exit 0 | 1 ids | {_sha(root)[:12]} | 1 passed, 0 skipped"), "ROWS 0"])
    assert code == 0


@NO_GIT
@pytest.mark.parametrize("hard", ["equal", "infinity", "neg2"])
def test_cap_hard_limit_runs(tmp_path, capsys, monkeypatch, hard):
    """Decision 5: an inherited hard limit equal to the cap, or unlimited, runs (139/146 `ulimit -v 3000000`).
    Round 3 `neg2`: python3.11 reads a hard limit of 2**64-2 as -2 (140/06 r2); a negative limit is unlimited."""
    import resource
    h = {"equal": 3072000000, "infinity": resource.RLIM_INFINITY, "neg2": -2}[hard]
    asked = _fake_getrlimit(monkeypatch, h)
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
        RESTORED, "ROWS 1"])
    assert code == 0
    assert asked == [resource.RLIMIT_AS], asked


@NO_GIT
def test_mem_row_is_error_not_killed(tmp_path, capsys):
    """Decision 3: a call-phase MemoryError fails test_f (passed in BASE), but the row is ERROR (memory)."""
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("mem", "return 1", "raise MemoryError")])
    _expect(lines, _head(root) + [SELECT] + _base(root) + [
        rf"mem ERROR \(memory\) \| 1 failed of 6 ids \| ENV True {P}", re.escape("    MEMORY tests.test_mod::test_f"),
        RESTORED, "ROWS 1"])
    assert code == 1


@NO_GIT
def test_mem_setup_phase(tmp_path, capsys):
    """Decision 3 (C2/P1): a MemoryError in fixture fx's setup is recorded too (setup phase, junit error)."""
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("fx", "    return 3", "    raise MemoryError",
                                                      file="tests/test_mod.py")])
    _expect(lines, _head(root, ("tests/test_mod.py", "tests/test_tab.py")) + [SELECT] + _base(root) + [
        rf"fx ERROR \(memory\) \| 0 failed of 6 ids \| ENV True {P}", re.escape("    MEMORY tests.test_mod::test_fx"),
        f"RESTORED tests/test_mod\\.py sha256 {HEX}{{12}}", "ROWS 1"])
    assert code == 1


@NO_GIT
def test_mem_base(tmp_path, capsys, monkeypatch):
    """Decision 3, BASE twin: a MemoryError in BASE is BASE ERROR (memory), exit 2."""
    monkeypatch.setitem(FILES, "tests/test_memb.py", "def test_ok():\n    assert True\n\n\n"
                                                     "def test_m():\n    raise MemoryError\n")
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")], paths=("tests/test_memb.py",))
    _expect(lines, _head(root, ("pkg/mod.py", "tests/test_memb.py")) + [
        re.escape("SELECT tests/test_memb.py"), f"ENV True {P}", re.escape("BASE ERROR (memory)"),
        re.escape("    MEMORY tests.test_memb::test_m")])
    assert code == 2


@NO_GIT
def test_mem_teardown_phase(tmp_path, capsys, monkeypatch):
    """Round 2 F6 (T1, docstring c3): a MemoryError in a yield fixture's teardown is recorded; junit keeps the
    teardown error on the call's testcase (04 round 2 research 5)."""
    monkeypatch.setitem(FILES, "tests/test_memt.py", "import pytest\n\n\n@pytest.fixture\ndef td():\n    yield 1\n"
                                                     "    pass  # td-end\n\n\ndef test_ok():\n    assert True\n\n\n"
                                                     "def test_t(td):\n    assert td == 1\n")
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row("td", "    pass  # td-end", "    raise MemoryError",
                                                      file="tests/test_memt.py")], paths=("tests/test_memt.py",))
    _expect(lines, _head(root, ("tests/test_memt.py",)) + [re.escape("SELECT tests/test_memt.py")]
            + _base(root, n=2, passed=2, skipped=0) + [
                rf"td ERROR \(memory\) \| 0 failed of 2 ids \| ENV True {P}",
                re.escape("    MEMORY tests.test_memt::test_t"),
                f"RESTORED tests/test_memt\\.py sha256 {HEX}{{12}}", "ROWS 1"])
    assert code == 1


@NO_GIT
@pytest.mark.parametrize("rid, anchor, repl", [("k1", "return 1", "return 2"), ("nb", "FLAG = False", "FLAG = True")],
                         ids=["k", "nb"])
def test_row_exit_0_with_failed_is_error(tmp_path, capsys, monkeypatch, rid, anchor, repl):
    """Round 2 F8 (04 research 7): a run forced to exit 0 with a failed id is ERROR (exit 0 with 1 failed), never
    KILLED [k] and never the failed-only text [nb]."""
    monkeypatch.setitem(FILES, "tests/conftest.py", "def pytest_sessionfinish(session, exitstatus):\n"
                                                    "    session.exitstatus = 0  # hook-140\n")
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [_row(rid, anchor, repl)])
    _expect(lines, _head(root, ("pkg/mod.py", "tests/conftest.py", "tests/test_mod.py", "tests/test_tab.py"))
            + [SELECT] + _base(root) + [
                rf"{rid} ERROR \(exit 0 with 1 failed\) \| 1 failed of 6 ids \| ENV True {P}", RESTORED, "ROWS 1"])
    assert code == 1


def test_plugin_record_path_fixed_at_configure(tmp_path, monkeypatch):
    """Round 2 F9 (R2-C2, G1, T1, pm01-pm05): the plugin reads MUTANTS_RECORD once, at pytest_configure, and
    records a MemoryError of the teardown phase; exec(compile()) writes no pyc, unlike an import."""
    src_path = REPO / "scripts" / "_mutants_rec.py"
    ns = {"__name__": "_mutants_rec_t"}
    exec(compile(src_path.read_text(encoding="utf-8"), str(src_path), "exec"), ns)
    a, b = tmp_path / "a.jsonl", tmp_path / "b.jsonl"
    monkeypatch.setenv("MUTANTS_RECORD", str(a))
    ns["pytest_configure"](None)
    monkeypatch.delenv("MUTANTS_RECORD")
    ns["pytest_collection_finish"](SimpleNamespace(items=[SimpleNamespace(nodeid="t.py::a")]))
    monkeypatch.setenv("MUTANTS_RECORD", str(b))
    item = SimpleNamespace(nodeid="t.py::a")
    assert ns["pytest_runtest_makereport"](item, SimpleNamespace(excinfo=SimpleNamespace(value=MemoryError()),
                                                                 when="teardown")) is None
    assert ns["pytest_runtest_makereport"](item, SimpleNamespace(excinfo=None, when="call")) is None
    assert ns["pytest_runtest_makereport"](item, SimpleNamespace(excinfo=SimpleNamespace(value=ValueError()),
                                                                 when="call")) is None
    assert a.read_text(encoding="utf-8").splitlines() == [
        '{"start": true}', '{"collected": ["t.py::a"]}', '{"memory": "t.py::a", "when": "teardown"}']
    assert not b.exists()


def test_plugin_configure_without_record_env_raises(tmp_path, monkeypatch):
    """Round 3 F10 (R3-C2, X1): a missing MUTANTS_RECORD at pytest_configure raises KeyError and writes nothing.
    The runner always assigns the variable (C3), so this is reached only when the plugin is loaded outside it."""
    src_path = REPO / "scripts" / "_mutants_rec.py"
    ns = {"__name__": "_mutants_rec_t"}
    exec(compile(src_path.read_text(encoding="utf-8"), str(src_path), "exec"), ns)
    monkeypatch.delenv("MUTANTS_RECORD", raising=False)
    monkeypatch.chdir(tmp_path)
    with pytest.raises(KeyError):
        ns["pytest_configure"](None)
    assert ns["_PATH"] is None
    assert list(tmp_path.iterdir()) == []


_T3 = "def test_1():\n    assert True\n\n\ndef test_2({a}):\n    assert True\n\n\ndef test_3():\n    assert True\n"
_EXIT0 = "pytest.exit(\"s\", returncode=0)"
ABORT_SHAPES = {
    "i": ({"tests/test_ab.py": f"import pytest\n\n\n@pytest.fixture\ndef stop():\n    {_EXIT0}\n    yield\n\n\n"
                               + _T3.format(a="stop")},
          ["BASE ERROR (ids differ from collection: -2 +0)", "MISSING tests.test_ab::test_2",
           "MISSING tests.test_ab::test_3"], 2),
    "ii": ({"tests/test_ab.py": f"import pytest\n\n\n@pytest.fixture\ndef stop():\n    yield\n    {_EXIT0}\n\n\n"
                                + _T3.format(a="stop")},
           ["BASE ERROR (ids differ from collection: -1 +0)", "MISSING tests.test_ab::test_3"], 2),
    "iii": ({"tests/conftest.py": f"import pytest\n\n\ndef pytest_runtest_setup(item):\n"
                                  f"    if item.name == \"test_2\":\n        {_EXIT0}\n",
             "tests/test_ab.py": _T3.format(a="")},
            ["BASE ERROR (ids differ from collection: -2 +0)", "MISSING tests.test_ab::test_2",
             "MISSING tests.test_ab::test_3"], 2),
    "iv": ({"tests/test_ab.py": "import pytest\n\n\n@pytest.fixture(scope=\"session\")\ndef stop():\n    yield\n"
                                f"    {_EXIT0}\n\n\n" + _T3.format(a="stop")},
           ["BASE exit 0 | 3 ids | {s} | 3 passed, 0 skipped", "ROWS 0"], 0),
}


@NO_GIT
@pytest.mark.parametrize("shape", list(ABORT_SHAPES))
def test_6a_abort_shapes(tmp_path, capsys, monkeypatch, shape):
    """03 step 6a, pinned as measured by I2 (pytest 9.1.1): pytest.exit(returncode=0) in a function fixture's
    setup (i) or teardown (ii) used by the 2nd of 3 tests, or in a conftest pytest_runtest_setup for test_2
    (iii), leaves ids that pytest collected out of junit: only the collection compare stops BASE. In a
    session fixture's teardown (iv) the abort comes after every id is in junit (3 collected, 3 reported), so
    BASE is ok: a named known pass."""
    files, want, exit_code = ABORT_SHAPES[shape]
    monkeypatch.setattr(sys.modules[__name__], "FILES", dict(files))
    root = _fixture(tmp_path)
    code, lines = _main(root, tmp_path, capsys, [], paths=("tests/test_ab.py",))
    _expect(lines, _head(root, tuple(sorted(files))) + [
        re.escape("SELECT tests/test_ab.py"), f"ENV True {P}"] + [
        re.escape(w.format(s=_sha(root)[:12])) for w in want])
    assert code == exit_code
