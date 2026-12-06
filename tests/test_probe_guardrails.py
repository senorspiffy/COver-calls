"""scripts/probe_guardrails.py (items 074, 078; RI-002, RI-007, RI-009, RI-010, RI-011, RI-012, RI-013).

Every test but the git-free ones runs main() on a small committed fixture repo. The real probes
(about 4 minutes, 226.7 s on origin/main in 078/05) are never run here: scripts/ is not collected (pyproject testpaths)."""
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

from conftest import REPO

_spec = importlib.util.spec_from_file_location("probe_guardrails", REPO / "scripts" / "probe_guardrails.py")
pg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pg)

NO_GIT = pytest.mark.skipif(shutil.which("git") is None, reason="git not on PATH")

FILES = {
    "pkg/__init__.py": "",
    "pkg/mod.py": "def f():\n    return 1\n# marker\nG = 1\n",
    "pkg/twice.py": "# marker\n# marker\n",
    "tests/test_mod.py": "from pkg import mod\n\n\ndef test_f():\n    assert mod.f() == 1\n\n\n"
                         "def test_g():\n    assert mod.G == 1\n",
    "tests/test_red.py": "def test_ok():\n    assert True\n\n\ndef test_bad():\n    assert False\n",
    "tests/test_slow.py": "import time\n\n\ndef test_sleep():\n    time.sleep(5)\n",
    "tests/test_skip.py": 'import pytest\n\n\n@pytest.mark.skip(reason="x")\ndef test_s():\n    pass\n\n\n'
                          'def test_ok():\n    assert True\n',
    "tests/test_xfail.py": 'import pytest\n\n\n@pytest.mark.xfail(strict=True, reason="x")\ndef test_x():\n'
                           '    pass\n\n\ndef test_ok():\n    assert True\n',
    "pkg/data.json": '{"a": 1}\n',
    # item 146 (RI-018): a test file with one known failure (test_live) for BASELINE_EXCLUDE cases
    "tests/test_known.py": "from pkg import mod\n\n\ndef test_ok():\n    assert mod.f() == 1\n\n\n"
                           "def test_also():\n    assert mod.f() == 1\n\n\ndef test_live():\n    assert False\n",
    "tests/test_known_bad.py": "from pkg import mod\n\n\ndef test_ok():\n    assert mod.f() == 1\n\n\n"
                               "def test_live():\n    assert False\n\n\ndef test_bad():\n    assert False\n",
}


def _git(root, *args):
    return subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t",
                           "-c", "commit.gpgsign=false", *args],
                          capture_output=True, text=True, encoding="utf-8")


def _fixture(tmp_path):
    """A committed repo with no pyproject and no .gitignore, on purpose (04 Research 1, 4)."""
    root = tmp_path / "repo"
    for name, body in FILES.items():
        f = root / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(body.encode("utf-8"))
    assert _git(root, "init", "-q").returncode == 0
    assert _git(root, "add", ".").returncode == 0
    assert _git(root, "commit", "-q", "-m", "fixture").returncode == 0
    return root


def _probe(pid, **kw):
    p = {"id": pid, "ri": "RI-T", "file": "pkg/mod.py", "anchor": "return 1",
         "replacement": "return 2", "test_file": "tests/test_mod.py",
         "target": "tests/test_mod.py::test_f"}
    if "module" not in kw:
        p["no_module_reason"] = "fixture: tests/test_mod.py imports pkg/mod.py from the worktree root"
    p.update(kw)
    return {k: v for k, v in p.items() if v is not None}


def _line(out, pid):
    hits = [ln for ln in out.splitlines() if ln.startswith(pid + " (")]
    assert len(hits) == 1, out
    return hits[0]


def _hashes(root):
    return {str(f.relative_to(root)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(root.rglob("*")) if f.is_file() and ".git" not in f.relative_to(root).parts}


def _worktrees(root):
    out = _git(root, "worktree", "list", "--porcelain").stdout
    return sum(1 for ln in out.splitlines() if ln.startswith("worktree "))


def _main(root, capsys, probes, *extra):
    code = pg.main(["--repo", str(root), *extra], probes=probes)
    return code, capsys.readouterr().out


def _main_x(root, capsys, probes, exclude):
    """Item 146: main() with a fixture BASELINE_EXCLUDE dict in place of the shipped one."""
    code = pg.main(["--repo", str(root)], probes=probes, exclude=exclude)
    return code, capsys.readouterr().out


@NO_GIT
def test_holds_exits_0(tmp_path, capsys, monkeypatch):
    """(a) plus PYTEST_ADDOPTS dropped (C4) and --rootdir (C1): `-k test_g` would skip test_f."""
    root = _fixture(tmp_path)
    monkeypatch.setenv("PYTEST_ADDOPTS", "-k test_g")
    code, out = _main(root, capsys, [_probe("a", module="pkg.mod", recorded="99 failed")])
    line = _line(out, "a")
    assert "HOLDS" in line and "1 failed, 1 passed, 0 errors" in line, out
    assert "recorded 99 failed (recorded unreadable)" in line       # item 082: not RECORDED's shape
    assert "    FAILED tests.test_mod::test_f" in out
    assert "PYTEST_ADDOPTS ignored" in out
    assert out.splitlines()[0].startswith("ref HEAD = ")
    assert code == 0


@NO_GIT
def test_mixed_run_reports_every_probe(tmp_path, capsys):
    root = _fixture(tmp_path)
    before = _hashes(root)
    probes = [
        _probe("c1", anchor="nosuch", replacement="x"),
        _probe("a", module="pkg.mod"),
        _probe("b", anchor="# marker", replacement="# changed"),
        _probe("b2", anchor="G = 1", replacement="G = 2"),
        _probe("c2", file="pkg/twice.py", anchor="# marker", replacement="# x"),
        _probe("d", replacement="return ("),
        _probe("d2", anchor="# marker", replacement="import nosuchmod_074"),
        _probe("e", target="tests/test_mod.py::test_typo"),
        _probe("f", test_file="tests/test_red.py", target="tests/test_red.py::test_ok"),
        _probe("k", file="pkg/absent.py"),
        _probe("l", test_file="tests/test_nofile.py", target="tests/test_nofile.py::test_x"),
        _probe("i1", module="pkg.nosuch"),
        _probe("i2", module="pkg"),
    ]
    code, out = _main(root, capsys, probes)
    sha = _git(root, "rev-parse", "HEAD").stdout.strip()
    assert "ANCHOR MISSING (count 0)" in _line(out, "c1") and "pytest not run" in _line(out, "c1")
    assert "HOLDS" in _line(out, "a")
    assert "NOT HELD" in _line(out, "b") and "recorded: none" in _line(out, "b")
    assert not any(m in _line(out, "b") for m in ("(live differs)", "(recorded unreadable)", "(live n/a)"))
    assert "code check: n/a (fixture: tests/test_mod.py imports pkg/mod.py" in _line(out, "b")
    assert "NOT HELD" in _line(out, "b2") and "    FAILED tests.test_mod::test_g" in out
    assert "ANCHOR MISSING (count 2)" in _line(out, "c2")
    assert "ERROR (mutation does not compile" in _line(out, "d")
    assert "; ERROR (pytest exit 2);" in _line(out, "d2")
    assert "ERROR (baseline: target not found)" in _line(out, "e")
    assert "ERROR (baseline:" in _line(out, "f") and "1 failed" in _line(out, "f")
    assert f"ANCHOR MISSING (file not in {sha})" in _line(out, "k")
    assert "ERROR (baseline: pytest exit 4)" in _line(out, "l")
    assert "ERROR (code under test is" in _line(out, "i1") and "ModuleNotFoundError" in _line(out, "i1")
    assert "ERROR (code under test is " in _line(out, "i2") and "/pkg/__init__.py)" in _line(out, "i2")
    assert "TOTAL: 13 probes, 1 hold, 2 not held, 3 anchor missing, 7 error" in out
    assert out.count("baseline tests/test_mod.py:") == 1
    assert code == 1
    # (g) the repo is never written and no worktree is left
    assert _hashes(root) == before
    assert _git(root, "status", "--porcelain").stdout == ""
    assert _worktrees(root) == 1


@NO_GIT
def test_skip_entry_and_json_cases(tmp_path, capsys):
    """078: a skipped target never HOLDS (s1, s2), a strict XPASS is a failed baseline (s3),
    an entry needs module or no_module_reason (r0), invalid JSON never runs pytest (j1)."""
    root = _fixture(tmp_path)
    probes = [
        _probe("s1", replacement='import pytest; pytest.skip("x")'),
        _probe("s2", test_file="tests/test_skip.py", target="tests/test_skip.py::test_s"),
        _probe("s3", test_file="tests/test_xfail.py", target="tests/test_xfail.py::test_x"),
        _probe("r0", no_module_reason=None),
        _probe("j1", file="pkg/data.json", anchor='"a": 1', replacement='"a": '),
    ]
    code, out = _main(root, capsys, probes)
    s1 = _line(out, "s1")
    assert "0 failed, 1 passed, 0 errors, 1 skipped" in s1, out
    assert "target tests/test_mod.py::test_f failed: no" in s1 and "NOT HELD" in s1
    assert "ERROR (baseline: target skipped)" in _line(out, "s2")
    assert "ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)" in _line(out, "s3")
    r0 = _line(out, "r0")
    assert "ERROR (probe entry lacks module or no_module_reason)" in r0 and "pytest not run" in r0
    j1 = _line(out, "j1")
    assert "ERROR (mutation is not valid JSON: Expecting value, line 1)" in j1 and "pytest not run" in j1
    assert "TOTAL: 5 probes, 0 hold, 1 not held, 0 anchor missing, 4 error" in out
    assert code == 1
    assert _worktrees(root) == 1


@NO_GIT
def test_timeout(tmp_path, capsys):
    """(h) sleep 5 s against --timeout 1 (C6)."""
    root = _fixture(tmp_path)
    probe = _probe("h", test_file="tests/test_slow.py", target="tests/test_slow.py::test_sleep")
    code, out = _main(root, capsys, [probe], "--timeout", "1")
    assert "ERROR (baseline: timeout 1 s)" in _line(out, "h")
    assert code == 1
    assert _worktrees(root) == 1


@NO_GIT
@pytest.mark.parametrize("case", ["no_git", "bad_ref", "scratch_inside"])
def test_setup_errors_exit_2(tmp_path, capsys, monkeypatch, case):
    root = _fixture(tmp_path)
    extra = []
    if case == "no_git":
        monkeypatch.setattr(pg.shutil, "which", lambda name: None)
        want = "SETUP: git not found"
    elif case == "bad_ref":
        extra = ["--ref", "nosuch"]
        want = "SETUP: ref nosuch not found"
    else:
        (root / "scratch").mkdir()
        monkeypatch.setattr(tempfile, "tempdir", str(root / "scratch"))
        want = "SCRATCH INSIDE REPO"
    code, out = _main(root, capsys, [_probe("a")], *extra)
    assert want in out
    assert "a (" not in out and "TOTAL" not in out
    assert code == 2
    assert _worktrees(root) == 1


def test_classify_missing_or_bad_junit(tmp_path):
    t = "tests/test_mod.py::test_f"
    assert pg.classify(1, tmp_path / "none.xml", t, None)[0] == "ERROR (no junit result)"
    bad = tmp_path / "bad.xml"
    bad.write_bytes(b"not xml")
    assert pg.classify(1, bad, t, None)[0] == "ERROR (no junit result)"
    other = tmp_path / "other.xml"
    other.write_bytes(b'<testsuites><testsuite><testcase classname="tests.test_mod" name="test_g"/>'
                      b"</testsuite></testsuites>")
    assert pg.classify(0, other, t, None)[0] == "ERROR (target not run)"
    err = tmp_path / "err.xml"
    err.write_bytes(b'<testsuites><testsuite><testcase classname="tests.test_mod" name="test_f">'
                    b'<error message="x"/></testcase></testsuite></testsuites>')
    assert pg.classify(1, err, t, None)[0] == "ERROR (1 errors)"
    assert pg.classify(3, other, t, None)[0] == "ERROR (pytest exit 3)"
    assert pg.classify(None, other, t, 7)[0] == "ERROR (timeout 7 s)"
    skip = tmp_path / "skip.xml"
    skip.write_bytes(b'<testsuites><testsuite><testcase classname="tests.test_mod" name="test_f">'
                     b'<skipped type="pytest.skip" message="x"/></testcase></testsuite></testsuites>')
    assert pg.classify(0, skip, t, None)[0] == "NOT HELD"
    wasx = tmp_path / "wasxfail.xml"
    wasx.write_bytes(b'<testsuites><testsuite><testcase classname="tests.test_mod" name="test_f">'
                     b'<skipped message="xfail-marked test passes unexpectedly"/></testcase>'
                     b"</testsuite></testsuites>")
    assert pg.classify(1, wasx, t, None)[0] == "NOT HELD"
    assert pg.junit_key("tests/test_x.py::test_y[1-a]") == ("tests.test_x", "test_y[1-a]")


_NAMED = b'<testcase classname="tests.test_mod" name="test_f"/>'


@pytest.mark.parametrize("bad", [
    b'<testcase time="0.000"/>',
    b'<testcase name="test_g" time="0"/>',
    b'<testcase classname="tests.test_mod" time="0"/>',
    b'<testcase classname="tests.test_mod" name="" time="0"/>',
], ids=["no-attrs", "no-classname", "no-name", "empty-name"])
def test_read_junit_refuses_testcase_naming_no_test(tmp_path, bad):
    """Item 131 (RI-016 R2-a): a <testcase> with no or empty `name`, or no `classname`
    attribute, names no test; it is refused, never read as a passed id ('', '')."""
    p = tmp_path / "j.xml"
    p.write_bytes(b"<testsuites><testsuite>" + _NAMED + bad + b"</testsuite></testsuites>")
    with pytest.raises(pg.JunitError):
        pg.read_junit(p)
    assert pg.classify(0, p, "tests/test_mod.py::test_f", None) == ("ERROR (no junit result)", None)


def test_read_junit_reads_empty_classname(tmp_path):
    """Item 131 known pass: `classname=""` is what pytest writes for a whole-file report
    (junit_key of a file node id); it is read as is."""
    p = tmp_path / "j.xml"
    p.write_bytes(b"<testsuites><testsuite>" + _NAMED
                  + b'<testcase classname="" name="tests.test_x"><skipped message="collection skipped"/>'
                  b"</testcase></testsuite></testsuites>")
    assert pg.read_junit(p) == {("tests.test_mod", "test_f"): "passed", ("", "tests.test_x"): "skipped"}
    assert pg.junit_key("tests/test_x.py") == ("", "tests.test_x")


@NO_GIT
def test_unrestored_worktree_stops(tmp_path, capsys, monkeypatch):
    root = _fixture(tmp_path)
    monkeypatch.setattr(pg, "worktree_clean", lambda wt: False)
    code, out = _main(root, capsys, [_probe("first"), _probe("second")])
    assert "ERROR (worktree not restored)" in _line(out, "first")
    assert "second (" not in out
    assert "STOPPED: 1 probes not run" in out
    assert code == 1
    assert _worktrees(root) == 1


def test_shipped_probes_well_formed():
    """C12, 078: every shipped anchor occurs once in the working tree, every target def exists,
    and every entry has exactly one of module / no_module_reason."""
    assert len(pg.PROBES) == 10
    assert len({p["id"] for p in pg.PROBES}) == 10
    for p in pg.PROBES:
        assert all(p.get(k) for k in pg.REQUIRED), p["id"]
        assert pg.RECORDED.fullmatch(p.get("recorded", "")), p["id"]     # item 082
        text = (REPO / p["file"]).read_bytes().decode("utf-8")
        assert text.count(p["anchor"]) == 1, p["id"]
        name = p["target"].split("::")[-1]
        tests = (REPO / p["test_file"]).read_bytes().decode("utf-8")
        assert f"def {name}(" in tests, p["id"]
        assert bool(p.get("module")) != bool(p.get("no_module_reason")), p["id"]
        if p.get("no_module_reason"):
            base = Path(p["file"]).name
            assert base in p["no_module_reason"], p["id"]
            assert base in tests, p["id"]
        if p["file"].endswith(".json"):
            json.loads(text.replace(p["anchor"], p["replacement"], 1))
    assert [p["target"] for p in pg.PROBES] == [
        "tests/test_realtest.py::test_leading_edge_100_days_blocks",
        "tests/test_realtest.py::test_interior_gap_180_blocks",
        "tests/test_diff_reports.py::test_a_nested_key_and_list_in_dict",
        "tests/test_missing_inputs.py::test_ticker_fields_cover_file_and_code",
        "tests/test_pipeline_check.py::test_research_only_work_py_is_research_code",
        "tests/test_pipeline_check.py::test_same_id_on_main_and_open_branch_is_a_clash",
        "tests/test_pipeline_check.py::test_rules_branch_is_reported",
        "tests/test_pipeline_check.py::test_criss_cross_branch_lists_only_its_own_changes",
        "tests/test_webull_sandbox.py::test_429_inside_other_text_is_not_retried",
        "tests/test_pipeline_check.py::test_suite_line_dropped_middle_is_incomplete"]


def test_child_env_disables_bytecode_writes(monkeypatch):
    """Item 107 m3: every probe child runs with PYTHONDONTWRITEBYTECODE=1 and no outer PYTEST_ADDOPTS (pure, no git)."""
    monkeypatch.setenv("PYTEST_ADDOPTS", "x")
    monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)
    env = pg._child_env()
    assert env["PYTHONDONTWRITEBYTECODE"] == "1"
    assert "PYTEST_ADDOPTS" not in env


@NO_GIT
def test_recorded_failed_count_differs_is_marked(tmp_path, capsys):
    """Item 082 X: the live failed count (1) is not the recorded one (2): `(live differs)`, still HOLDS."""
    root = _fixture(tmp_path)
    code, out = _main(root, capsys, [_probe("x", recorded="2026-01-01: 2 failed, 1 passed")])
    line = _line(out, "x")
    assert "HOLDS" in line and "recorded 2026-01-01: 2 failed, 1 passed (live differs)" in line, out
    assert code == 0


@NO_GIT
def test_recorded_failed_count_same_is_not_marked(tmp_path, capsys):
    """Item 082 Y: only the failed count is compared (live passed 1, recorded 99): no marker."""
    root = _fixture(tmp_path)
    code, out = _main(root, capsys, [_probe("y", recorded="2026-01-01: 1 failed, 99 passed")])
    line = _line(out, "y")
    assert "HOLDS" in line, out
    assert not any(m in line for m in ("(live differs)", "(recorded unreadable)", "(live n/a)")), out
    assert "recorded 2026-01-01: 1 failed, 99 passed;" in line, out
    assert code == 0


@NO_GIT
def test_recorded_without_live_results_is_na(tmp_path, capsys):
    """Item 082 W: no pytest run (ANCHOR MISSING): the recorded count is not compared, `(live n/a)`."""
    root = _fixture(tmp_path)
    code, out = _main(root, capsys, [_probe("w", anchor="nosuch", replacement="x",
                                            recorded="2026-01-01: 1 failed, 1 passed")])
    line = _line(out, "w")
    assert "ANCHOR MISSING" in line and "recorded 2026-01-01: 1 failed, 1 passed (live n/a)" in line, out
    assert code == 1


def test_a1_text_marks_probe_markers_as_information():
    """Item 082: a1-auditor.md says the three markers are not findings (text pin)."""
    text = (REPO / ".claude" / "agents" / "a1-auditor.md").read_text(encoding="utf-8")
    assert text.count("`(live differs)`, `(recorded unreadable)` and `(live n/a)` are information, not "
                      "findings; the verdict word decides (item 082).") == 1


@NO_GIT
def test_recorded_with_trailing_text_is_unreadable(tmp_path, capsys):
    """Item 091 step 3 (082 A1 F1, M11): a well-formed `recorded` prefix followed by extra text is
    unreadable (fullmatch), never compared by its prefix (live 1 failed would equal recorded 1)."""
    root = _fixture(tmp_path)
    code, out = _main(root, capsys, [_probe("z", recorded="2026-01-01: 1 failed, 1 passed x")])
    assert "recorded 2026-01-01: 1 failed, 1 passed x (recorded unreadable)" in _line(out, "z"), out
    assert code == 0


def test_recorded_trailing_newline_is_unreadable():
    """Item 091 step 3 (M11b): a trailing newline is not RECORDED's full shape; a `$`-anchored .match
    would accept it (`$` matches before a final newline), fullmatch does not."""
    assert pg._recorded_marker({"recorded": "2026-01-01: 1 failed, 1 passed\n"}, {"t": "failed"}) \
        == " (recorded unreadable)"


_KNOWN = {"test_file": "tests/test_known.py", "target": "tests/test_known.py::test_ok"}
_KNOWN_X = {"tests/test_known.py::test_live": "fixture"}
# Item 146 (RI-018) cases: (probe kwargs, exclude, substrings of out, substrings of the probe line,
# substrings absent from out, exit code). k6 also patches run_pytest to drop `deselect`.
_EXCLUDE_CASES = {
    "k1": (_KNOWN, _KNOWN_X,
           ["baseline tests/test_known.py: 0 failed, 2 passed, 0 errors, 0 skipped;"
            " deselected tests/test_known.py::test_live (fixture); "],
           ["2 failed, 0 passed, 0 errors, 0 skipped", "HOLDS"], ["test_known::test_live"], 0),
    "k2": (_KNOWN, {"tests/test_mod.py::test_live": "other file"}, [],
           ["ERROR (baseline: exit 1, 1 failed, 2 passed, 0 errors, 0 skipped)"], [], 1),
    "k3": ({"test_file": "tests/test_known_bad.py", "target": "tests/test_known_bad.py::test_ok"},
           {"tests/test_known_bad.py::test_live": "fixture"}, ["    FAILED tests.test_known_bad::test_bad"],
           ["ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)"],
           ["FAILED tests.test_known_bad::test_live"], 1),
    "k4": ({"test_file": "tests/test_known.py", "target": "tests/test_known.py::test_live"}, _KNOWN_X, [],
           ["ERROR (baseline: target excluded)", "pytest not run"], [], 1),
    "k5": ({"test_file": "tests/test_red.py", "target": "tests/test_red.py::test_bad"},
           {"tests/test_red.py::test_ok": "fixture"}, [],
           ["ERROR (baseline: exit 1, 1 failed, 0 passed, 0 errors, 0 skipped)"], [], 1),
    "k6": ({}, {"tests/test_mod.py::test_g": "fixture"}, [],
           ["ERROR (baseline: excluded id ran: tests/test_mod.py::test_g)"], [], 1),
    "k7": ({"test_file": "tests/test_known.py", "target": "tests/test_known.py::test_live"},
           {"tests/test_known.py::test_li": "prefix"},
           ["baseline tests/test_known.py: 0 failed, 2 passed, 0 errors, 0 skipped;"
            " deselected tests/test_known.py::test_li (prefix); "],
           ["ERROR (baseline: target excluded)"], [], 1),
    "k8": ({}, {"tests/test_mod.py::test_nosuch": "absent"},
           ["baseline tests/test_mod.py: 0 failed, 2 passed, 0 errors, 0 skipped;"
            " deselected tests/test_mod.py::test_nosuch (absent); "],
           ["1 failed, 1 passed", "HOLDS"], [], 0),
    "k9": (_KNOWN, {"tests/test_a.py::test_live": "other file"}, [],
           ["ERROR (baseline: exit 1, 1 failed, 2 passed, 0 errors, 0 skipped)"], ["deselected"], 1),
    "k10": ({"test_file": "tests/test_known_bad.py", "target": "tests/test_known_bad.py::test_live"},
            {"tests/test_known_bad.py::test_live": "fixture"}, [],
            ["ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)"], ["target excluded"], 1),
}


@NO_GIT
@pytest.mark.parametrize("case", sorted(_EXCLUDE_CASES))
def test_baseline_exclude_cases(tmp_path, capsys, monkeypatch, case):
    """Item 146 (RI-018): BASELINE_EXCLUDE ids are deselected only on their own test file, in both runs,
    named on the baseline line; an excluded target (pytest's prefix rule, k7) or an excluded id that still
    runs (k6) is an ERROR; any other baseline failure stays an ERROR (k3, k5); an id that matches nothing
    is only named (k8, measured on the installed pytest)."""
    kw, exclude, in_out, in_line, not_in_out, want = _EXCLUDE_CASES[case]
    if case == "k6":
        real = pg.run_pytest

        def wrapper(wt, test_file, junit, timeout, deselect=()):
            return real(wt, test_file, junit, timeout)
        monkeypatch.setattr(pg, "run_pytest", wrapper)
    root = _fixture(tmp_path)
    code, out = _main_x(root, capsys, [_probe(case, **kw)], exclude)
    line = _line(out, case)
    for s in in_out:
        assert s in out, out
    for s in in_line:
        assert s in line, out
    for s in not_in_out:
        assert s not in out, out
    if case == "k2":
        base = [ln for ln in out.splitlines() if ln.startswith("baseline ")]
        assert len(base) == 1 and "deselected" not in base[0], out
    assert code == want, out
    assert _worktrees(root) == 1


def test_baseline_exclude_shipped():
    """Item 146 (RI-018) pin: the shipped dict whole (RI-012), each id names one existing test with no
    longer-named sibling, no PROBES target starts with it (pytest's prefix rule), the reason names RI-018 and
    146; the file-part filter applies to 5 of 10 shipped probes (03 Feasibility)."""
    the_id = "tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items"
    reason = ("reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and"
              " refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and"
              " LOOP LIMIT: 122; RI-018, item 146")
    assert pg.BASELINE_EXCLUDE == {the_id: reason}
    for i, why in pg.BASELINE_EXCLUDE.items():
        file, name = i.split("::", 1)
        assert (REPO / file).is_file(), i
        text = (REPO / file).read_bytes().decode("utf-8")
        assert text.count(f"def {name}(") == 1, i
        assert re.findall(r"def " + re.escape(name) + r"\w", text) == [], i
        assert not any(p["target"].startswith(i) for p in pg.PROBES), i
        assert "RI-018" in why and "146" in why, i
    assert sum(p["test_file"] == "tests/test_pipeline_check.py" for p in pg.PROBES) == 5
    assert pg.applied_ids(pg.BASELINE_EXCLUDE, "tests/test_pipeline_check.py") == [the_id]
    assert pg.applied_ids(pg.BASELINE_EXCLUDE, "tests/test_mod.py") == []
    others = {p["test_file"] for p in pg.PROBES} - {"tests/test_pipeline_check.py"}
    assert len(others) == 4
    assert all(pg.applied_ids(pg.BASELINE_EXCLUDE, f) == [] for f in sorted(others))
