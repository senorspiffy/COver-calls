"""Stale .pyc survives a mutant run unless both bytecode guards are set (item 107; RI-013 family).

Worked example (03): m.py `X = 1\\n` (6 bytes) is imported once unguarded, so src/__pycache__/m.*.pyc holds X = 1.
The mutant `X = 2\\n` is also 6 bytes and gets the old mtime back with os.utime, so the timestamp pyc still
validates (int(st_mtime) and size match). Unguarded, `-B` only, or PYTHONDONTWRITEBYTECODE=1 only: the stale pyc is
read, test_m passes (exit 0) and `import m` prints 1, a false survivor. With PYTHONDONTWRITEBYTECODE=1 and
PYTHONPYCACHEPREFIX=<new empty dir> the in-tree pyc is ignored: exit 1 (mutant killed), prints 2, nothing written.
Item 137: the conftest `no_child_bytecode` fixture gives test children PYTHONDONTWRITEBYTECODE=1; pinned below
without the outer env."""
import os
import re
import subprocess
import sys

from conftest import REPO

STRIP = ("PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX", "PYTEST_ADDOPTS", "PYTHONSAFEPATH")


def _env(**extra):
    env = {k: v for k, v in os.environ.items() if k not in STRIP}
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    env.update(extra)
    return env


def _pytest(src, env, *pre):
    return subprocess.run([sys.executable, *pre, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                           f"--rootdir={src}", "test_m.py"], cwd=src, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=120)


def _import_x(src, env):
    r = subprocess.run([sys.executable, "-c", "import m; print(m.X)"], cwd=src, env=env, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=120)
    return r.stdout.strip()


def _stale(tmp_path):
    """src/ with a valid pyc for X = 1 and source X = 2 of the same size and mtime."""
    src = tmp_path / "src"
    src.mkdir()
    (src / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    m = src / "m.py"
    m.write_text("X = 1\n", encoding="utf-8")
    (src / "test_m.py").write_text("from m import X\ndef test_x():\n    assert X == 1\n", encoding="utf-8")
    st = os.stat(m)
    r = _pytest(src, _env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert list((src / "__pycache__").glob("m.*.pyc")), "setup wrote no src/__pycache__/m.*.pyc (item 107)"
    m.write_text("X = 2\n", encoding="utf-8")
    os.utime(m, ns=(st.st_atime_ns, st.st_mtime_ns))
    now = os.stat(m)
    assert int(now.st_mtime) == int(st.st_mtime), "precondition int(st_mtime) differs (item 107)"
    assert now.st_size == st.st_size == 6, f"precondition size {now.st_size} != {st.st_size} or != 6 (item 107)"
    return src


def test_stale_pyc_survives_without_full_guard(tmp_path):
    """Cases (a) unguarded, (b) `-B` only, (c) PYTHONDONTWRITEBYTECODE=1 only: the stale pyc is read, exit 0."""
    src = _stale(tmp_path)
    r = _pytest(src, _env())
    assert r.returncode == 0, "stale case not reproduced on this Python (item 107)\n" + r.stdout + r.stderr
    assert _import_x(src, _env()) == "1"
    r = _pytest(src, _env(), "-B")
    assert r.returncode == 0, "(b) -B only: " + r.stdout + r.stderr
    r = _pytest(src, _env(PYTHONDONTWRITEBYTECODE="1"))
    assert r.returncode == 0, "(c) PYTHONDONTWRITEBYTECODE=1 only: " + r.stdout + r.stderr


def test_guard_kills_stale_mutant(tmp_path):
    """Case (d): both guards, prefix a new empty sibling of src: exit 1, `import m` prints 2, no file written."""
    src = _stale(tmp_path)
    prefix = tmp_path / "pyc-guard"
    prefix.mkdir()
    env = _env(PYTHONDONTWRITEBYTECODE="1", PYTHONPYCACHEPREFIX=str(prefix))
    r = _pytest(src, env)
    assert r.returncode == 1, "(d) full guard did not kill the mutant (item 107)\n" + r.stdout + r.stderr
    assert _import_x(src, env) == "2"
    assert [p for p in prefix.rglob("*") if p.is_file()] == []


def _child_flag(env, *pre):
    r = subprocess.run([sys.executable, *pre, "-c", "import sys; print(sys.dont_write_bytecode)"], env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    return r.stdout.strip()


def test_children_get_no_bytecode_env():
    """137: a child started with env=None or an os.environ copy writes no bytecode; -I and -E ignore the variable."""
    assert _child_flag(None) == "True"
    assert _child_flag({**os.environ, "X137": "1"}) == "True"
    assert _child_flag(None, "-I") == "False"
    assert _child_flag(None, "-E") == "False"


def test_conftest_sets_no_bytecode_without_outer_env(tmp_path):
    """137: with PYTHONDONTWRITEBYTECODE stripped from the outer env, a child pytest (-B, fresh pyc prefix) still
    passes test_children_get_no_bytecode_env, so the conftest fixture, not the outer env, sets the variable."""
    env = _env(PYTHONPYCACHEPREFIX=str(tmp_path / "pyc"))
    env.pop("PYTEST_PLUGINS", None)
    (tmp_path / "pyc").mkdir()
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--rootdir={REPO}",
                        "tests/test_stale_bytecode.py::test_children_get_no_bytecode_env"], cwd=REPO, env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr
    last = [ln for ln in r.stdout.splitlines() if ln.strip()][-1]
    assert re.fullmatch(r"1 passed in [0-9.]+s", last), r.stdout + r.stderr
