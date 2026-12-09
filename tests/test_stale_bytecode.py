"""Stale .pyc survives a mutant run unless both bytecode guards are set (item 107; RI-013 family).

Worked example (03): m.py `X = 1\\n` (6 bytes) is imported once unguarded, so src/__pycache__/m.*.pyc holds X = 1.
The mutant `X = 2\\n` is also 6 bytes and gets the old mtime back with os.utime, so the timestamp pyc still
validates (int(st_mtime) and size match). Unguarded, `-B` only, or PYTHONDONTWRITEBYTECODE=1 only: the stale pyc is
read, test_m passes (exit 0) and `import m` prints 1, a false survivor. With PYTHONDONTWRITEBYTECODE=1 and
PYTHONPYCACHEPREFIX=<new empty dir> the in-tree pyc is ignored: exit 1 (mutant killed), prints 2, nothing written.
Item 137: the conftest `no_child_bytecode` fixture gives test children PYTHONDONTWRITEBYTECODE=1; pinned below
without the outer env."""
import ast
import itertools
import os
import re
import shutil
import subprocess
import sys

import pytest

from conftest import REPO, child_env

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


# Item 141 (RI-015): static check of wider-scoped fixtures. Names matched on a call's last name, any receiver.
ENV_SPAWNS = ("run", "Popen", "call", "check_call", "check_output", "create_subprocess_exec",
              "create_subprocess_shell")
ALWAYS_SPAWNS = ("system", "popen", "spawn", "getoutput", "getstatusoutput", "execl", "execle", "execlp",
                 "execlpe", "execv", "execve", "execvp", "execvpe", "spawnl", "spawnle", "spawnlp", "spawnlpe",
                 "spawnv", "spawnve", "spawnvp", "spawnvpe", "posix_spawn", "posix_spawnp")
PY_FLAGS = frozenset("bBdEhiIOPqRsStuvVx?")   # CPython getopt.c SHORT_OPTS letters that take no value
ISOLATE = frozenset("IE")
SHELL_KEYS = ("shell", "executable")   # keywords that let a child run a program string (subprocess docs)


def _fixture_scope(dec):
    """None (not a `fixture` / `<x>.fixture` decorator), "function" or "wider" for one decorator (item 141)."""
    call = dec if isinstance(dec, ast.Call) else None
    f = dec.func if call else dec
    name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", None)
    if name != "fixture":
        return None
    if call is None:
        return "function"
    if call.args:
        return "wider"
    for kw in call.keywords:
        if kw.arg is None:
            return "wider"
        if kw.arg == "scope":
            return "function" if isinstance(kw.value, ast.Constant) and kw.value.value == "function" else "wider"
    return "function"


def _child_env_call(node):
    """True for a call of the bare name child_env (tests/conftest.py), the one accepted env= value (item 141)."""
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "child_env"


def _isolating(node):
    """True for a str literal Python reads as an option cluster holding I or E: -I, -E, -IB, -Ec (item 141)."""
    s = node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else ""
    return s[:1] == "-" and bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))


def _argv(call, name):
    """argv nodes of one ENV_SPAWNS call: the items of one literal list/tuple, else the parts as given (item 141)."""
    parts = [*call.args, *(kw.value for kw in call.keywords if kw.arg == "args")]
    if name == "create_subprocess_exec" or len(parts) != 1 or not isinstance(parts[0], (ast.List, ast.Tuple)):
        return parts
    return parts[0].elts


def _sys_executable(node):
    """True for the expression sys.executable, the one accepted argv[0] in a wider fixture (item 141)."""
    return isinstance(node, ast.Attribute) and node.attr == "executable" and getattr(node.value, "id", None) == "sys"


def _spawn_aliases(tree):
    """{alias: name} for each `from <m> import <spawn name> as <alias>` anywhere in one module (item 141)."""
    names = ENV_SPAWNS + ALWAYS_SPAWNS
    return {a.asname: a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names
            if a.asname and a.name in names}


def _spawn_problem(call, renamed):
    """None, or why one call in a wider fixture may start a child that writes bytecode (item 141)."""
    f = call.func
    name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", None)
    name = renamed.get(name, name)
    if name in ALWAYS_SPAWNS:
        return "spawn with no env= parameter"
    if name not in ENV_SPAWNS:
        return None
    env = [kw.value for kw in call.keywords if kw.arg == "env"]
    if not env or not _child_env_call(env[0]):
        return "no env=child_env()"
    if name == "create_subprocess_shell" or any(kw.arg is None or kw.arg in SHELL_KEYS for kw in call.keywords):
        return "shell, executable= or ** keyword"
    argv = _argv(call, name)
    rest = all(isinstance(n, ast.Constant) and isinstance(n.value, str) for n in argv[1:])
    if not argv or not _sys_executable(argv[0]) or not rest:
        return "argv not [sys.executable, str literals]"
    if any(_isolating(n) for n in argv):
        return "-I or -E in argv"
    return None


def _wider_spawns(source, name):
    """(`name:line fixture why` per flagged spawn, `name::fixture` per wider fixture) for one file (item 141)."""
    flagged, wider = [], []
    tree = ast.parse(source)
    renamed = _spawn_aliases(tree)
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if "wider" not in [_fixture_scope(d) for d in node.decorator_list]:
            continue
        wider.append(f"{name}::{node.name}")
        for sub in ast.walk(node):
            why = _spawn_problem(sub, renamed) if isinstance(sub, ast.Call) else None
            if why:
                flagged.append(f"{name}:{sub.lineno} {node.name} {why}")
    return flagged, wider


def _run(argv, cwd=None, env=None):
    return subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=120)


def _copy_scripts(dst, names):
    dst.mkdir(parents=True)
    for n in names:
        shutil.copyfile(REPO / "scripts" / n, dst / n)


THREE = ("mutants.py", "probe_guardrails.py", "_mutants_rec.py")
OLD_LOAD = ("import importlib.util, sys; s = importlib.util.spec_from_file_location('probe_guardrails', sys.argv[1]); "
            "m = importlib.util.module_from_spec(s); s.loader.exec_module(m)")


def _import_mutants(root, expr):
    return _run([sys.executable, "-c", "import importlib.util, sys; s = importlib.util.spec_from_file_location("
                 "'mutants', sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); "
                 f"print({expr})", str(root / "scripts" / "mutants.py")], cwd=root, env=_env())


@pytest.mark.parametrize("flags", [[], ["-I"]], ids=["plain", "isolated"])
def test_mutants_help_writes_no_pyc(tmp_path, flags):
    """141 step 1: `mutants.py --help` leaves 0 pyc with the env stripped, with or without -I; the old
    exec_module load of probe_guardrails.py (control, own copy) leaves exactly 1."""
    b = tmp_path / "b"
    _copy_scripts(b / "scripts", ("probe_guardrails.py",))
    r = _run([sys.executable, "-c", OLD_LOAD, str(b / "scripts" / "probe_guardrails.py")], cwd=b, env=_env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert len(list(b.glob("scripts/__pycache__/probe_guardrails.*.pyc"))) == 1, "control wrote no pyc (item 141)"
    assert len(list(b.rglob("*.pyc"))) == 1
    a = tmp_path / "a"
    _copy_scripts(a / "scripts", THREE)
    r = _run([sys.executable, *flags, str(a / "scripts" / "mutants.py"), "--help"], cwd=a, env=_env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert sorted(a.rglob("*.pyc")) == []


def test_mutants_import_writes_no_pg_pyc(tmp_path):
    """141 C6: an in-process import of mutants.py writes only mutants' own pyc (positive control), never one of
    probe_guardrails; `_pg` keeps its name and `__file__`."""
    a = tmp_path / "a"
    _copy_scripts(a / "scripts", THREE)
    r = _import_mutants(a, "m._pg.__name__, m._pg.__file__, m.read_junit is m._pg.read_junit")
    assert r.returncode == 0, r.stdout + r.stderr
    assert r.stdout.strip() == f"probe_guardrails {(a / 'scripts' / 'probe_guardrails.py').resolve()} True"
    assert sorted(p.name.split(".")[0] for p in a.rglob("*.pyc")) == ["mutants"]


def test_mutants_never_reads_stale_pg_pyc(tmp_path):
    """141 C6 (RI-015 read side): a valid stale pyc of probe_guardrails.py (same size and mtime) is never read."""
    c = tmp_path / "c"
    _copy_scripts(c / "scripts", ("mutants.py", "_mutants_rec.py"))
    src = (REPO / "scripts" / "probe_guardrails.py").read_bytes()
    pg = c / "scripts" / "probe_guardrails.py"
    pg.write_bytes(src + b"\nSTALE_141 = 1\n")
    r = _run([sys.executable, "-c", OLD_LOAD, str(pg)], cwd=c, env=_env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert list((c / "scripts" / "__pycache__").glob("probe_guardrails.*.pyc")), "setup wrote no pyc (item 141)"
    st = os.stat(pg)
    pg.write_bytes(src + b"\nSTALE_141 = 0\n")
    os.utime(pg, ns=(st.st_atime_ns, st.st_mtime_ns))
    now = os.stat(pg)
    assert int(now.st_mtime) == int(st.st_mtime), "precondition int(st_mtime) differs (item 141)"
    assert now.st_size == st.st_size, "precondition size differs (item 141)"
    r = _import_mutants(c, "m._pg.STALE_141")
    assert r.returncode == 0, r.stdout + r.stderr
    assert r.stdout.strip() == "0"


@pytest.mark.parametrize("which", ["current", "oldest"])
def test_isolated_cli_guard(tmp_path, which):
    """141 step 4 (a)-(d), C1 (h), (i): -I/-E ignore both variables; -B -X pycache_prefix restores both; Python
    reads -IB and -Ec as option clusters."""
    exe = sys.executable if which == "current" else shutil.which("python3.10") or shutil.which("python3.11")
    if exe is None:
        pytest.skip("neither python3.10 nor python3.11 on PATH")
    pa, pb = tmp_path / "a", tmp_path / "b"
    pa.mkdir()
    pb.mkdir()
    env = _env(PYTHONDONTWRITEBYTECODE="1", PYTHONPYCACHEPREFIX=str(pa))
    show = "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"
    for leg, pre, want in (("a", ["-I"], "False None"), ("b", ["-E"], "False None"),
                           ("c", ["-I", "-B", "-X", f"pycache_prefix={pb}"], f"True {pb}"),
                           ("d", ["-E", "-B", "-X", f"pycache_prefix={pb}"], f"True {pb}")):
        r = _run([exe, *pre, "-c", show], env=env)
        assert (r.returncode, r.stdout.strip()) == (0, want), f"leg ({leg}) {exe}: " + r.stdout + r.stderr
    r = _run([exe, "-IB", "-c", "import sys; print(int(sys.flags.isolated), int(sys.flags.dont_write_bytecode))"],
             env=env)
    assert (r.returncode, r.stdout.strip()) == (0, "1 1"), f"leg (h) {exe}: " + r.stdout + r.stderr
    r = _run([exe, "-Ec", "import sys; print(int(sys.flags.ignore_environment))"], env=env)
    assert (r.returncode, r.stdout.strip()) == (0, "1"), f"leg (i) {exe}: " + r.stdout + r.stderr


def test_py_compile_ignores_B(tmp_path):
    """141 step 4 (e)-(g): a relative prefix lands in cwd; `-B -m py_compile` still writes a pyc; the builtin
    compile writes none."""
    for d in "efg":
        (tmp_path / d).mkdir()
        (tmp_path / d / "m.py").write_text("X = 1\n", encoding="utf-8")
    e, f, g = tmp_path / "e", tmp_path / "f", tmp_path / "g"
    r = _run([sys.executable, "-X", "pycache_prefix=rel", "-c", "import m"], cwd=e, env=_env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert len(list((e / "rel").rglob("m.*.pyc"))) == 1 and not (e / "__pycache__").exists(), "(e)"
    r = _run([sys.executable, "-B", "-m", "py_compile", "m.py"], cwd=f, env=_env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert len(list((f / "__pycache__").glob("m.*.pyc"))) == 1, "(f)"
    r = _run([sys.executable, "-B", "-c", "compile(open('m.py', encoding='utf-8').read(), 'm.py', 'exec')"], cwd=g,
             env=_env())
    assert r.returncode == 0, r.stdout + r.stderr
    assert sorted(g.rglob("*.pyc")) == [], "(g)"


def test_child_env_helper(monkeypatch):
    """141 step 5, C5: child_env sets PYTHONDONTWRITEBYTECODE=1 last, keeps extra keys, and a child honours it."""
    monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)
    assert child_env()["PYTHONDONTWRITEBYTECODE"] == "1"
    assert child_env(X141="a")["X141"] == "a"
    assert child_env(PYTHONDONTWRITEBYTECODE="")["PYTHONDONTWRITEBYTECODE"] == "1"
    r = _run([sys.executable, "-c", "import sys; print(sys.dont_write_bytecode)"], env=child_env())
    assert (r.returncode, r.stdout.strip()) == (0, "True"), r.stdout + r.stderr


@pytest.mark.parametrize("expr, want", [
    ("pytest.fixture", "function"),
    ("fixture", "function"),
    ("pytest.fixture()", "function"),
    ('pytest.fixture(scope="session")', "wider"),
    ('pytest.fixture(scope="function")', "function"),
    ("pytest.fixture(scope=pick)", "wider"),
    ('pytest.fixture("module")', "wider"),
    ("pytest.fixture(**opts)", "wider"),
    ("pytest.fixture(autouse=True)", "function"),
    ('pytest.fixture(autouse=True, scope="class")', "wider"),
    ("pytest.fixture(scope=1)", "wider"),
    ("pytest.mark.slow", None),
    ('pytest.mark.parametrize("x", [1])', None),
    ("registry[0]", None),
    ('fixture(scope="session")', "wider"),
], ids=[f"d{i}" for i in range(1, 16)])
def test_fixture_scope_table(expr, want):
    """141 T7: decorator scope, fail closed on anything not a literal "function" or absent."""
    assert _fixture_scope(ast.parse(expr, mode="eval").body) == want


def _case(deco, body, params="", kind="def"):
    return f"import asyncio, os, platform, subprocess, sys\nimport pytest\n\n{deco}\n{kind} fx({params}):\n    {body}\n"


S, M, R, CE, PY = '@pytest.fixture(scope="session")', '@pytest.fixture(scope="module")', "subprocess.run", \
    "env=child_env()", "sys.executable"
NO_CE, NO_ENV, I_ARGV = "no env=child_env()", "spawn with no env= parameter", "-I or -E in argv"
SHELL, ARGV = "shell, executable= or ** keyword", "argv not [sys.executable, str literals]"
SYNTH = [
    ("s1", S, f'{R}([{PY}, "-c", "1"])', "", "def", True, NO_CE),
    ("s2", S, f'{R}([{PY}, "-B", "-Wignore::ImportWarning", "-c", "pI"], {CE})', "", "def", True, None),
    ("s3", "@pytest.fixture(scope=pick)", f'{R}(["x"])', "", "def", True, NO_CE),
    ("s4", "@pytest.fixture(autouse=True)", f'{R}(["x"])', 'scope="session"', "def", False, None),
    ("s5", M, f'{R}([{PY}, "-I", "-c", "1"], {CE})', "", "def", True, I_ARGV),
    ("s6", '@pytest.fixture(scope="function")', f'{R}(["x"])', "", "def", False, None),
    ("s7", M, 'os.system("python3 x.py")', "", "def", True, NO_ENV),
    ("s8", '@fixture(scope="class")', 'run(["x"])', "", "def", True, NO_CE),
    ("s9", S, f'{R}(["x"], env={{**os.environ}})', "", "def", True, NO_CE),
    ("s10", S, f'subprocess.Popen([{PY}, "-IB", "-c", "1"], {CE})', "", "def", True, I_ARGV),
    ("s11", S, f'{R}(["x"], env=dict(os.environ))', "", "def", True, NO_CE),
    ("s12", S, f'{R}(["x"], env=os.environ.copy())', "", "def", True, NO_CE),
    ("s13", '@pytest.fixture(scope="package")', f'asyncio.create_subprocess_exec({PY}, "-Ec", "1", {CE})', "", "def",
     True, I_ARGV),
    ("s14", '@pytest.fixture("session")', "platform.system()", "", "def", True, NO_ENV),
    ("s15", "@pytest.fixture(**opts)", 'x.check_output(["x"])', "", "def", True, NO_CE),
    ("s16", S, f'def inner(): {R}(["x"])', "", "def", True, NO_CE),
    ("s17", "@pytest.mark.slow", f'{R}(["x"])', "", "def", False, None),
    ("s18", S, f'{R}(["x"])', "", "async def", True, NO_CE),
    ("s19", S, f'{R}(["x"], **kw)', "", "def", True, NO_CE),
    ("s20", S, f'{R}(args=[{PY}, "-I", "-c", "1"], {CE})', "", "def", True, I_ARGV),
    ("s21", S, f'{R}(cmd, {CE})', "", "def", True, ARGV),
    ("s22", S, f'{R}([{PY}, "-c", "1"], {CE}, **kw)', "", "def", True, SHELL),
    ("s23", S, f'{R}([exe, "-c", "1"], {CE})', "", "def", True, ARGV),
    ("s24", S, f'{R}([sys.prefix, "-c", "1"], {CE})', "", "def", True, ARGV),
    ("s25", S, f'{R}([a.b.executable, "-c", "1"], {CE})', "", "def", True, ARGV),
    ("s26", S, f'{R}([{PY}, "-c", code], {CE})', "", "def", True, ARGV),
    ("s27", S, f'{R}([{PY}, b"-I", "-c", "1"], {CE})', "", "def", True, ARGV),
    ("s28", S, f'{R}({CE})', "", "def", True, ARGV),
    ("s29", S, f'{R}(["sh", "-c", "python3 -I x.py"], {CE})', "", "def", True, ARGV),
    ("s30", S, f'{R}("python3 -I x.py", shell=True, {CE})', "", "def", True, SHELL),
    ("s31", S, f'asyncio.create_subprocess_exec([{PY}, "-c", "1"], {CE})', "", "def", True, ARGV),
    ("s32", S, f'{R}([{PY}, "-c", "1"], -1, {CE})', "", "def", True, ARGV),
    ("s33", S, f'{R}(({PY}, "-I", "-c", "1"), {CE})', "", "def", True, I_ARGV),
    ("s34", S, f'asyncio.create_subprocess_shell("python3 -E x.py", {CE})', "", "def", True, SHELL),
    ("s35", S, f'{R}([{PY}, "-c", "1"], executable="/bin/sh", {CE})', "", "def", True, SHELL),
    ("s36", S, f'{R}([{PY}, "-c", "1"], shell=False, {CE})', "", "def", True, SHELL),
    ("s37", S, f'{R}([{PY}, *rest], {CE})', "", "def", True, ARGV),
    ("s38", S, f'{R}([{PY}, "-mIPython"], {CE})', "", "def", True, None),
    ("s39", S, f'asyncio.create_subprocess_exec({PY}, "-c", "1", {CE})', "", "def", True, None),
    ("s40", S, f'from subprocess import run as go; go([{PY}, "-c", "1"])', "", "def", True, NO_CE),
    ("s41", S, 'from shlex import split as run; run(["x"])', "", "def", True, NO_CE),
    ("s42", S, 'from subprocess import run; fns[0](["x"])', "", "def", True, None),
    ("s43", S, 'from os import system as sh; sh("x")', "", "def", True, NO_ENV),
]


@pytest.mark.parametrize("cid, deco, body, params, kind, wide, why", SYNTH, ids=[c[0] for c in SYNTH])
def test_wider_spawn_check_flags_synthetic(cid, deco, body, params, kind, wide, why):
    """141 T8: a row with a why is flagged with it; a row with None is not."""
    src = _case(deco, body, params, kind)
    assert _wider_spawns(src, cid) == ([f"{cid}:6 fx {why}"] if why else [], [f"{cid}::fx"] if wide else [])


def test_spawn_tables():
    """141 T9: the four tables pinned whole; a repeated keyword does not compile (env holds at most one item)."""
    assert PY_FLAGS == frozenset("bBdEhiIOPqRsStuvVx?") and ISOLATE == frozenset("IE")
    assert SHELL_KEYS == ("shell", "executable")
    assert set(ALWAYS_SPAWNS) >= {n for n in dir(os) if n.startswith(("exec", "spawn", "posix_spawn"))} | {"system",
                                                                                                        "popen"}
    assert ENV_SPAWNS == ("run", "Popen", "call", "check_call", "check_output", "create_subprocess_exec",
                          "create_subprocess_shell")
    assert not set(ENV_SPAWNS) & set(ALWAYS_SPAWNS)
    with pytest.raises(SyntaxError):
        compile("f(env=1, env=2)", "<s>", "exec")


def test_wider_fixtures_use_child_env():
    """141 T10 (RI-001 count): the real tests/ tree has exactly these 6 wider fixtures and 0 flagged spawns."""
    flagged, wider = [], []
    for p in sorted((REPO / "tests").rglob("*.py")):
        fl, wi = _wider_spawns(p.read_text(encoding="utf-8"), p.relative_to(REPO).as_posix())
        flagged += fl
        wider += wi
    print("wider fixtures:", sorted(wider))
    assert flagged == []
    assert sorted(wider) == ["tests/conftest.py::runs", "tests/conftest.py::synth_a", "tests/test_realtest.py::bac",
                             "tests/test_realtest.py::data_root", "tests/test_report.py::infeasible_csv",
                             "tests/test_report.py::quick"]


@pytest.mark.parametrize("expr, want", [
    ('"-I"', True),
    ('"-E"', True),
    ('"-IB"', True),
    ('"-BE"', True),
    ('"-Ec"', True),
    ('"-cI"', False),
    ('"-mIPython"', False),
    ('"-WE"', False),
    ('"-XI"', False),
    ('"-B"', False),
    ('"pI"', False),
    ('"-Wignore::ImportWarning"', False),
    ('"-"', False),
    ('b"-I"', False),
    ("1", False),
    ("x", False),
    ("sys.executable", False),
], ids=[f"i{i}" for i in range(1, 18)])
def test_isolating_table(expr, want):
    """141 T12: an option cluster holds I/E only before a value-taking letter (c, m, W, X); in-text negatives."""
    assert _isolating(ast.parse(expr, mode="eval").body) is want
