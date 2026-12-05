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
from pathlib import Path

import pytest

from conftest import REPO

_spec = importlib.util.spec_from_file_location("mutants", REPO / "scripts" / "mutants.py")
mutants = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mutants)
_cspec = importlib.util.spec_from_file_location("check_pipeline_124", REPO / "scripts" / "check_pipeline.py")
cp = importlib.util.module_from_spec(_cspec)
_cspec.loader.exec_module(cp)

NO_GIT = pytest.mark.skipif(shutil.which("git") is None, reason="git not on PATH")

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
                "RESTORED")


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


@NO_GIT
@pytest.mark.parametrize("case", [
    "git", "ref", "scratch_in", "scratch_nodir", "unreadable", "notlist", "noanchor", "dup", "badid",
    "notincommit", "dotdot", "abs", "pathempty", "pathdot", "nopaths", "notobject",
])
def test_o_setup_refusals(tmp_path, capsys, monkeypatch, case):
    root = _fixture(tmp_path)
    s = _sha(root)[:12]
    rows, extra, paths, ref, text = GOOD, (), PATHS, None, None
    if case == "git":
        monkeypatch.setattr(mutants.shutil, "which", lambda name: None)
        want = "SETUP: git not found"
    elif case == "ref":
        ref, want = "nosuchref", "SETUP: ref nosuchref not found"
    elif case == "scratch_in":
        (root / "sub").mkdir()
        extra, want = ("--scratch", str(root / "sub")), f"SETUP: scratch {root / 'sub'} is inside the repo"
    elif case == "scratch_nodir":
        extra = ("--scratch", str(tmp_path / "nodir"))
        want = f"SETUP: scratch {tmp_path / 'nodir'} is not a directory"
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
    cmd = mutants.pytest_cmd(Path("/w"), Path("/j.xml"), ["tests/a.py"], "x and y", ["tests/a.py::t"])
    assert "-I" not in cmd
    assert cmd == [mutants.sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rfE", "--rootdir=/w",
                   "--junit-xml=/j.xml", "tests/a.py", "-k", "x and y", "--deselect=tests/a.py::t"]
    assert mutants.pytest_cmd(Path("/w"), Path("/j.xml"), ["tests/a.py"], None, [])[-1] == "tests/a.py"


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
