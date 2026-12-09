# 04 Build plan - 141
Fit verdict: FIT WITH CHANGES

Fit check. Account fit: no trading path is touched. This is a tooling item: scripts/mutants.py, tests/ and 3 agent texts, with nothing under ccbot/ or config/. The ~$3k account, the strategy rules (001) and the ticker missing-data policy are unaffected. No rule the person follows (001: slack, tolerance, cap) changes, so no rule text needs an update.

Code fit, read 2026-12-09 on daily-fixes/2026-12-08 after 140 (A1 PASS):
- scripts/mutants.py: L59-63 is the probe_guardrails load. L46-57 import only stdlib. Only `junit_key`, `read_junit` and `JunitError` come from `_pg` (L63, L274, L282, L547-548, L627-628). `main` parses its args at L432 before any git call.
- scripts/probe_guardrails.py imports only stdlib at L14-24. `__file__` is read only in `main` (L354), which mutants.py never calls.
- tests/conftest.py, tests/test_stale_bytecode.py: as 03 describes.
- tests/test_pipeline_check.py: BYTECODE at L5813-5829, ENV_FACT_RULE at L6273-6283, L6489-6492.

Item 140's lines are not touched except the probe_guardrails load block (03 Decision 1) and one added docstring sentence. Item 142 (next) edits scripts/check_pipeline.py and tests/test_md_comments.py. This plan changes neither, so there is no file overlap.

03's decisions and steps are kept. The changes below tighten them; none reverses a 03 decision. Each one closes an edge R3 did not measure, and each has a fixture or a stated reason:
- C1. **Option clusters.** CPython's option parser reads clustered short options from one argv element: `-IB` is `-I -B`, and in `-Ec` the `c` takes the next element (getopt.c, Extra research 1). 03's rule matches only the exact strings `"-I"`/`"-E"`, so `[python, "-IB", ...]` would pass the static check. `_isolating` (Files 2) flags any str literal Python reads as a cluster of no-argument options that holds I or E. Pinned by s10 and s13, with the negatives in s2 (`-B`, `-Wignore::ImportWarning`, `-c`, `"pI"`). Two fact legs (h) and (i) show that 3.13 and the oldest python parse such clusters.
- C2. **Where -I/-E is looked for.** It is looked for in every positional argument (an `ast.walk` over each one), not only in a literal list/tuple first argument. Reason: `asyncio.create_subprocess_exec(python, "-I", ...)` passes argv spread out (s13).
- C3. **Any receiver.** A spawn is matched by the call's last name, whatever it is called on: `<x>.run`, `<x>.Popen`, bare `run`, and so on. This also covers `import subprocess as sp` and `from subprocess import run as r` when the last name is kept. The cost is a fail-closed false positive: `platform.system()` in a wider fixture is flagged (s14). The 6 real wider fixtures call none of these names (bodies read: conftest L38-55, test_realtest L72-79 and L545-546, test_report L14-20 and L87-93), so the real tree stays at 0 flagged. Names that cannot take a keyword `env=` (`os.system`, `os.popen`, `os.exec*`, `os.spawn*`, `os.posix_spawn*`, `pty.spawn`, `subprocess.getoutput`, `subprocess.getstatusoutput`) are always flagged, even if `env=child_env()` is written next to them.
- C4. **Decorator edge cases.** `@pytest.fixture(**opts)` is read as wider: its scope cannot be known, so it fails closed (missing input). Any `<x>.fixture` counts as a fixture decorator, not only `pytest.fixture`, which is also fail closed. A positional decorator argument is wider (03). pytest's `scope` is keyword-only (Extra research 2), so pytest itself never reads a positional argument as a scope.
- C5. **`child_env` sets the guard last.** It returns `{**os.environ, **extra, "PYTHONDONTWRITEBYTECODE": "1"}`, so `child_env(PYTHONDONTWRITEBYTECODE="")` cannot undo the guard. The static check accepts any `child_env(...)` call, so with 03's order an override would pass it. Pinned by test_child_env_helper's override leg (mutant M11).
- C6. **The read side of Decision 1 is pinned.** 03 Decision 1 says the new load stops both the write and the stale read, but its step 1 test checks writes only. The new test `test_mutants_never_reads_stale_pg_pyc` plants a valid stale pyc of probe_guardrails.py. It has the same size and mtime as the source, built the way `_stale` does it, and a mutants.py import must not read it. A second new test, `test_mutants_import_writes_no_pg_pyc`, covers the in-process import path that tests/test_mutants.py uses (01 Y13), not only `--help`. It also pins `_pg.__name__` and `_pg.__file__` (03: "module_from_spec still sets `__file__`").
- C7. **Exact census.** The real-tree test asserts the exact list of the 6 wider fixtures, not just "contains runs and synth_a". This pins 03's Feasibility count (RI-001; agent step 1a: a filter rule needs a test that pins its count). Adding a wider fixture later means updating the list, so the new fixture gets reviewed.
- C8. **Exact helper code.** The static check is split into 5 small top-level functions with their exact code below (Files 2). The lister's keys can then be predicted and traced to a killer one by one before the build (lesson from 140: I3 rounds 1-2).

## Extra research (with sources)
1. **Clustered options.** CPython `Python/getopt.c` has `#define SHORT_OPTS L"bBc:dEhiIm:OPqRsStuvVW:xX:?"`. `_PyOS_GetOpt` steps through one argv element a character at a time (`wchar_t option = *getopt->ptr++;`). For an option with `:` (takes a value) it takes the rest of the element if any (`if (*getopt->ptr != L'\0') { getopt->arg = getopt->ptr; ...`), else the next element (https://raw.githubusercontent.com/python/cpython/main/Python/getopt.c, read 2026-12-09). So:
   - `-IB` is `-I -B`.
   - In `-Ec`, the `c` takes the next element as its command.
   - `-Wignore::ImportWarning` is `-W` with a value, so the `I` inside it is not an option.
   - The no-value letters are `bBdEhiIOPqRsStuvVx?`, which is PY_FLAGS below.
   The docs list the letters together as `python [-bBdEhiIOPqRsSuvVWx?]` but do not describe clustering (https://docs.python.org/3/using/cmdline.html, stored copy 2026-12-08). This is main-branch source, so legs (h)/(i) measure clustering on 3.13 and on the oldest python on PATH. If either leg fails, I2 stops and writes back.
2. **pytest.fixture signature.** `@pytest.fixture(fixture_function, *, scope='function', params=None, autouse=False, ids=None, name=None)`: `scope` is keyword-only, and it may be a callable (dynamic scope) (https://docs.pytest.org/en/stable/reference/reference.html, stored copy 2026-12-08). So a literal `scope="function"` or no `scope` keyword at all is function scope. Anything else (a non-literal, a callable, a `**` mapping, or a positional argument that pytest would refuse) is read as wider, which fails closed (C4).
3. **A repeated keyword does not compile.** `f(env=1, env=2)` is rejected by `compile()` ("keyword argument repeated"). Every tracked .py is compiled by tests/test_safety.py::test_every_py_compiles_on_oldest_python (L114-128). So `env` in `_spawn_problem` holds at most one item for any real input. This is the reason for the env[0] equivalence below, and test_spawn_tables pins it with `pytest.raises(SyntaxError)` on `compile("f(env=1, env=2)", "<s>", "exec")`.

## Files to create/change
1. **scripts/mutants.py** (03 Decision 1, step 2).
   - Replace L59-63 with:
     ```
     _PG_PATH = Path(__file__).resolve().parent / "probe_guardrails.py"
     _spec = importlib.util.spec_from_file_location("probe_guardrails", _PG_PATH)
     _pg = importlib.util.module_from_spec(_spec)
     exec(compile(_PG_PATH.read_bytes(), str(_PG_PATH), "exec", dont_inherit=True), _pg.__dict__)
     junit_key, read_junit, JunitError = _pg.junit_key, _pg.read_junit, _pg.JunitError
     ```
   - In the docstring paragraph that starts "The repo's working files are never opened for writing", add as its last sentence: "probe_guardrails.py is loaded with the builtin compile, so the runner reads and writes no `.pyc` of it (item 141)."
   - No other line changes.
2. **tests/test_stale_bytecode.py** (03 steps 1, 4, 6, plus C1-C8).
   - Add `import ast`, `import itertools`, `import shutil` and `import pytest`, and `from conftest import REPO, child_env`.
   - Module constants, exactly:
     ```
     # Item 141 (RI-015): static check of wider-scoped fixtures. Names matched on a call's last name, any receiver.
     ENV_SPAWNS = ("run", "Popen", "call", "check_call", "check_output", "create_subprocess_exec",
                   "create_subprocess_shell")
     ALWAYS_SPAWNS = ("system", "popen", "spawn", "getoutput", "getstatusoutput", "execl", "execle", "execlp",
                      "execlpe", "execv", "execve", "execvp", "execvpe", "spawnl", "spawnle", "spawnlp", "spawnlpe",
                      "spawnv", "spawnve", "spawnvp", "spawnvpe", "posix_spawn", "posix_spawnp")
     PY_FLAGS = frozenset("bBdEhiIOPqRsStuvVx?")   # CPython getopt.c SHORT_OPTS letters that take no value
     ISOLATE = frozenset("IE")
     ```
   - The five helpers, exactly. Each docstring stays on one line, so the key locs below hold:
     ```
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


     def _spawn_problem(call):
         """None, or why one call in a wider fixture may start a child that writes bytecode (item 141)."""
         f = call.func
         name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", None)
         if name in ALWAYS_SPAWNS:
             return "spawn with no env= parameter"
         if name not in ENV_SPAWNS:
             return None
         env = [kw.value for kw in call.keywords if kw.arg == "env"]
         if not env or not _child_env_call(env[0]):
             return "no env=child_env()"
         if any(_isolating(n) for a in call.args for n in ast.walk(a)):
             return "-I or -E in argv"
         return None


     def _wider_spawns(source, name):
         """(`name:line fixture why` per flagged spawn, `name::fixture` per wider fixture) for one file (item 141)."""
         flagged, wider = [], []
         for node in ast.walk(ast.parse(source)):
             if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                 continue
             if "wider" not in [_fixture_scope(d) for d in node.decorator_list]:
                 continue
             wider.append(f"{name}::{node.name}")
             for sub in ast.walk(node):
                 why = _spawn_problem(sub) if isinstance(sub, ast.Call) else None
                 if why:
                     flagged.append(f"{name}:{sub.lineno} {node.name} {why}")
         return flagged, wider
     ```
     The walk over a wider fixture includes nested defs (03), its decorators and its argument defaults. A decorator call such as `pytest.fixture(...)` has the last name `fixture`, which is in neither table.
   - Tests: see Tests and checks T1-T10.
3. **tests/conftest.py** (03 step 5, C5).
   - Add `import os`.
   - Add the helper:
     ```
     def child_env(**extra):
         """os.environ plus extra, with PYTHONDONTWRITEBYTECODE=1 set last so extra cannot unset it (item 141)."""
         return {**os.environ, **extra, "PYTHONDONTWRITEBYTECODE": "1"}
     ```
   - Append to the comment above `no_child_bytecode`, word for word from 03 step 5: "A session/module/class/package fixture runs before this function fixture, so a child it starts must use env=child_env() (static test in tests/test_stale_bytecode.py). That test sees direct calls in the fixture body only, not a helper that spawns (item 141)."
4. **tests/test_pipeline_check.py** (03 step 3).
   - Next to BYTECODE (after L5829), add the constant `I_FLAG_RULE`, holding 03 Decision 2's quoted sentence byte for byte.
   - Add `test_i_flag_rule_in_three_agents`, which asserts all of:
     - `"-B -X pycache_prefix=<pyc dir>" in I_FLAG_RULE` and `"py_compile" in I_FLAG_RULE`.
     - For each of i2-builder.md, i3-verifier.md and a1-auditor.md: `text.count(I_FLAG_RULE) == 1` and `(BYTECODE + " " + I_FLAG_RULE) in text`. The second assert pins "right after BYTECODE" (03 Decision 2).
     - `run-item.md` count is 0.
5. **.claude/agents/i2-builder.md, i3-verifier.md, a1-auditor.md**: insert `" " + I_FLAG_RULE` right after the BYTECODE sentence (i2 L19, i3 L14, a1 L39), on the same line. No other text changes. run-item.md is unchanged.

Not changed: ccbot/, config/, templates/, run-item.md, scripts/probe_guardrails.py, scripts/_mutants_rec.py, scripts/check_pipeline.py, tests/test_mutants.py, logs/.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Every test that starts a child uses `_env()`, which strips PYTHONDONTWRITEBYTECODE and PYTHONPYCACHEPREFIX, unless it says otherwise. So no result depends on the outer env or on the runner's guard. Every python3/pytest/mutants/conjuncts command I2 runs carries the item-107 env line, and every `-I`/`-E` command also carries `-B -X pycache_prefix=<pyc dir>` (this item's own rule).

New tests in tests/test_stale_bytecode.py:

- **T1** `test_mutants_help_writes_no_pyc[plain, isolated]` (03 step 1, unchanged). Params `[]` and `["-I"]`.
  - Copy mutants.py, probe_guardrails.py and _mutants_rec.py from `REPO/"scripts"` to `tmp_path/"a"/"scripts"`.
  - Run `[sys.executable, *flags, <a>/scripts/mutants.py, "--help"]` with cwd `a`. Assert exit 0 and `sorted(a.rglob("*.pyc")) == []`.
  - Control leg in `tmp_path/"b"`: the old `exec_module` load of probe_guardrails.py, run with `-c`, leaves exactly 1 `__pycache__/probe_guardrails.*.pyc`.
  - I2 pastes the red run at the pre-build code: both params fail with 1 pyc.
- **T2** `test_mutants_import_writes_no_pg_pyc` (C6).
  - Copy the same three files into `tmp_path/"a"/"scripts"`.
  - Child `[sys.executable, "-c", "import importlib.util, sys; s = importlib.util.spec_from_file_location('mutants', sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); print(m._pg.__name__, m._pg.__file__, m.read_junit is m._pg.read_junit)", <a>/scripts/mutants.py]`, cwd `a`.
  - Assert exit 0 and stdout `probe_guardrails <str((a/"scripts"/"probe_guardrails.py").resolve())> True`.
  - Assert `sorted(p.name.split(".")[0] for p in a.rglob("*.pyc")) == ["mutants"]`. The mutants pyc comes from the child's own `exec_module` of mutants.py. It shows that writing is on in this env, so it is the built-in positive control.
  - Pre-build: `["mutants", "probe_guardrails"]`, so red.
- **T3** `test_mutants_never_reads_stale_pg_pyc` (C6, the RI-015 read side). In `tmp_path/"c"/"scripts"`, copy mutants.py and _mutants_rec.py, and let `src` be the bytes of probe_guardrails.py.
  1. Write `src + b"\nSTALE_141 = 1\n"` as probe_guardrails.py.
  2. Load it once with the old `exec_module` in a child (this writes its timestamp pyc). Assert `c/scripts/__pycache__/probe_guardrails.*.pyc` exists (precondition text "(item 141)").
  3. Note `st = os.stat(...)`. Write `src + b"\nSTALE_141 = 0\n"` (same size). Run `os.utime(path, ns=(st.st_atime_ns, st.st_mtime_ns))`. Assert int(mtime) and size are equal, as `_stale` L53-55 does.
  4. Run the T2 import child, printing `m._pg.STALE_141`.

  Expected: `0`. Under the old load the stale pyc is read and it prints `1`. This is the same mechanism as test_stale_pyc_survives_without_full_guard. Pre-build: `1`, so red.
- **T4** `test_isolated_cli_guard[current, oldest]` (03 step 4, plus C1 legs). The oldest param is `shutil.which("python3.10") or shutil.which("python3.11")`. When neither exists, it skips with "neither python3.10 nor python3.11 on PATH" and never passes. Env: `_env(PYTHONDONTWRITEBYTECODE="1", PYTHONPYCACHEPREFIX=<tmp a>)`. Legs:
  - (a) `-I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'` prints `False None`.
  - (b) the same with `-E` prints `False None`.
  - (c) `-I -B -X pycache_prefix=<tmp b>` prints `True <tmp b>`.
  - (d) the same with `-E` prints `True <tmp b>`.
  - (h) `-IB -c 'import sys; print(int(sys.flags.isolated), int(sys.flags.dont_write_bytecode))'` prints `1 1`.
  - (i) `-Ec 'import sys; print(int(sys.flags.ignore_environment))'` prints `1`.

  If (c), (d), (h) or (i) fails on the oldest python: stop and send 03 back to R3.
- **T5** `test_py_compile_ignores_B` (03 step 4 legs e, f, g, sys.executable only, exactly as 03):
  - (e) A relative `-X pycache_prefix=rel` puts the pyc under `e/rel/`, and `e/__pycache__` does not exist.
  - (f) `-B -m py_compile m.py` writes 1 `f/__pycache__/m.*.pyc`.
  - (g) builtin `compile` leaves 0 pyc under `g/`.
- **T6** `test_child_env_helper` (03 step 5, plus C5).
  - With PYTHONDONTWRITEBYTECODE deleted by monkeypatch: `child_env()["PYTHONDONTWRITEBYTECODE"] == "1"`.
  - `child_env(X141="a")["X141"] == "a"`.
  - `child_env(PYTHONDONTWRITEBYTECODE="")["PYTHONDONTWRITEBYTECODE"] == "1"`.
  - A child `[sys.executable, "-c", "import sys; print(sys.dont_write_bytecode)"]` with `env=child_env()` prints `True`.
- **T7** `test_fixture_scope_table[d1..d15]` (unit, through `ast.parse(expr, mode="eval").body`):

| id | decorator | expected |
|---|---|---|
| d1 | `pytest.fixture` | function |
| d2 | `fixture` | function |
| d3 | `pytest.fixture()` | function |
| d4 | `pytest.fixture(scope="session")` | wider |
| d5 | `pytest.fixture(scope="function")` | function |
| d6 | `pytest.fixture(scope=pick)` | wider |
| d7 | `pytest.fixture("module")` | wider |
| d8 | `pytest.fixture(**opts)` | wider |
| d9 | `pytest.fixture(autouse=True)` | function |
| d10 | `pytest.fixture(autouse=True, scope="class")` | wider |
| d11 | `pytest.fixture(scope=1)` | wider |
| d12 | `pytest.mark.slow` | None |
| d13 | `pytest.mark.parametrize("x", [1])` | None |
| d14 | `registry[0]` | None |
| d15 | `fixture(scope="session")` | wider |

- **T8** `test_wider_spawn_check_flags_synthetic[s1..s19]`. Each case is built by `_case(deco, body, params="", kind="def")`, which returns `f"import asyncio, os, platform, subprocess, sys\nimport pytest\n\n{deco}\n{kind} fx({params}):\n    {body}\n"`. The body is therefore always line 6.
  - Assert `_wider_spawns(src, cid) == ([f"{cid}:6 fx {why}"] if why else [], [f"{cid}::fx"] if wide else [])`.
  - Short forms used in the table: S = `@pytest.fixture(scope="session")`, M = `@pytest.fixture(scope="module")`, R = `subprocess.run`, CE = `env=child_env()`, PY = `sys.executable`.

| id | deco | body (params/kind) | wide | why |
|---|---|---|---|---|
| s1 | S | `R([PY, "-c", "1"])` | yes | no env=child_env() |
| s2 | S | `R([PY, "-B", "-Wignore::ImportWarning", "-c", "pI"], -1, CE)` | yes | none |
| s3 | `@pytest.fixture(scope=pick)` | `R(["x"])` | yes | no env=child_env() |
| s4 | `@pytest.fixture(autouse=True)` | `R(["x"])` (params `scope="session"`) | no | none |
| s5 | M | `R([PY, "-I", "-c", "1"], CE)` | yes | -I or -E in argv |
| s6 | `@pytest.fixture(scope="function")` | `R(["x"])` | no | none |
| s7 | M | `os.system("python3 x.py")` | yes | spawn with no env= parameter |
| s8 | `@fixture(scope="class")` | `run(["x"])` | yes | no env=child_env() |
| s9 | S | `R(["x"], env={**os.environ})` | yes | no env=child_env() |
| s10 | S | `subprocess.Popen([PY, "-IB", "-c", "1"], CE)` | yes | -I or -E in argv |
| s11 | S | `R(["x"], env=dict(os.environ))` | yes | no env=child_env() |
| s12 | S | `R(["x"], env=os.environ.copy())` | yes | no env=child_env() |
| s13 | `@pytest.fixture(scope="package")` | `asyncio.create_subprocess_exec(PY, "-Ec", "1", CE)` | yes | -I or -E in argv |
| s14 | `@pytest.fixture("session")` | `platform.system()` | yes | spawn with no env= parameter |
| s15 | `@pytest.fixture(**opts)` | `x.check_output(["x"])` | yes | no env=child_env() |
| s16 | S | `def inner(): R(["x"])` | yes | no env=child_env() |
| s17 | `@pytest.mark.slow` | `R(["x"])` | no | none |
| s18 | S | `R(["x"])` (kind `async def`) | yes | no env=child_env() |
| s19 | S | `R(["x"], **kw)` | yes | no env=child_env() |

  Flagged: s1, s3, s5, s7-s16, s18, s19. Not flagged: s2, s4, s6, s17. 03's s1-s9 keep their meaning: s2 is still "wider plus child_env, not flagged", now with extra negatives, and s9 is still `{**os.environ}`.
- **T9** `test_spawn_tables` checks:
  - `PY_FLAGS == frozenset("bBdEhiIOPqRsStuvVx?")` and `ISOLATE == frozenset("IE")`.
  - `set(ALWAYS_SPAWNS) >= {n for n in dir(os) if n.startswith(("exec", "spawn", "posix_spawn"))} | {"system", "popen"}`.
  - ENV_SPAWNS equals the literal tuple above, and `not set(ENV_SPAWNS) & set(ALWAYS_SPAWNS)`.
  - `pytest.raises(SyntaxError)` on `compile("f(env=1, env=2)", "<s>", "exec")` (Extra research 3).
- **T10** `test_wider_fixtures_use_child_env` walks `sorted((REPO/"tests").rglob("*.py"))`, with name = the posix path relative to REPO. Assert flagged == [] and the sorted wider list equals exactly:

  `tests/conftest.py::runs, tests/conftest.py::synth_a, tests/test_realtest.py::bac, tests/test_realtest.py::data_root, tests/test_report.py::infeasible_csv, tests/test_report.py::quick`

  These are 03's 6 of 12 (C7). Print the list as well. I2 pastes it with `-s` or `-rP`.

New test in tests/test_pipeline_check.py: **T11** `test_i_flag_rule_in_three_agents` (Files 4).

Runs (I2 in 05, I3 in 06):
1. Red run before the mutants.py change: T1 (both params), T2 and T3 fail, and T1's control leg passes. Paste it.
2. `python3 -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_pipeline_check.py -k "stale or child_env or i_flag or bytecode or env_fact"`, then the full suite. Paste the pytest line as printed. The only allowed failure is the known `test_repo_pipeline_has_no_skipped_items` line (122 parked, RI-018), with 141's in-progress lines listed in it.
3. Python 3.10/3.11: `tests/test_safety.py::test_every_py_compiles_on_oldest_python`. Never `python3.11 -m py_compile` (I_FLAG_RULE). State which interpreter ran or that it skipped. Also state whether T4[oldest] ran or skipped.
4. Done line (03 step 8): a fresh scratch worktree of the build sha, with `find scripts -name '*.pyc' | wc -l` = 0 first. Then `env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 scripts/mutants.py --help` (exit 0), then the same `find`: expected 0. Paste all three.
5. Compound checks and mutants: see Guardrail tests.
6. `python3 scripts/check_pipeline.py`: paste the line for 141.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Decision 1: builtin compile + exec into the module_from_spec module; the request's flag not used | Files 1; T1, T2, T3 (the read side, C6); M1, M1c |
| Decision 2: I_FLAG_RULE once in i2/i3/a1 right after BYTECODE; run-item unchanged; BYTECODE not extended | Files 4, 5; T11 (count 1, adjacency, run-item 0); M9, M9b |
| Decision 3: static test plus named helper child_env; session autouse fixture parked | Files 2, 3; T6-T10 |
| Decision 4: limit stated in 05/06 and in the conftest comment (text pin is not obedience; direct calls only) | Files 3 comment; 05/06 Limit paragraph (I2/I3 copy 03 Decision 4) |
| Step 1: test-first `--help` test, two params, control leg, red run pasted | T1; Runs 1 |
| Step 2: mutants.py load and docstring sentence; tests/test_mutants.py passes unchanged | Files 1; Runs 2 (full suite includes test_mutants.py) |
| Step 3: I_FLAG_RULE text and pin | Files 4, 5; T11 |
| Step 4: fact legs (a)-(g), oldest param skip text, stop gate on (c)/(d) | T4 (a)-(d) plus C1 legs (h), (i); T5 (e)-(g); stop gate extended to (h)/(i) |
| Step 5: child_env + conftest comment + helper test | Files 3 (order changed, C5); T6; M10, M11 |
| Step 6: `_wider_spawns` rules, real-tree test, s1-s9 | Files 2 (C1-C4, C8); T7, T8 (s1-s9 kept, s10-s19 added), T10 (exact list, C7) |
| Step 6 rule "literal list/tuple argv holding -I/-E" | Widened: any positional str literal that is an option cluster with I or E (C1, C2); s5, s10, s13 |
| Step 6 rule "decorator pytest.fixture / fixture" | Widened to any `<x>.fixture` (C4, fail closed); d1, d2, d15 |
| Step 7: mutants M1-M10 via scripts/mutants.py, two runner calls | Guardrail tests (Mutant ids); M3 is the key `_spawn_problem/opnd@+9.2:drop` |
| Step 8: suite, Done line in a fresh worktree, no py_compile | Runs 2-4 |
| Prevention guardrail A, B, C each with mutants | T11 + M9/M9b (A); T1-T3 + M1/M1c (B); T6-T10 + key rows (C) |
| Parked P1 other pyc writers | DROPPED: parked by R3 (not in the request; separate follow-up request suggested in 03) |
| Parked P2 session autouse fixture | DROPPED: parked by R3 (unmeasured interaction; conftest comment names the limit) |
| Parked P3 RI-008 status text | DROPPED: A1's file on main (item 036); fix branches never edit logs/recurring-issues.md |
| Parked P4 detective stray-pyc count | DROPPED: suggestion only (03) |
| Missing input: python3.10/3.11 absent | T4[oldest] skip text; Runs 3 states it |
| Missing input: probe_guardrails.py not in the copy | T1: `--help` exits non-zero, so T1 fails (never "0 pyc" by default) |
| Missing input: `scope=` non-literal or positional | d6, d7, d11, s3, s14 (wider) |
| Missing input (I1): `**` in the decorator call | d8, s15 (wider) |
| Missing input: env= absent or not child_env(...) | s1, s9, s11, s12; `**kw` in the spawn call: s19 |
| Missing input: bare-name spawn of unknown origin | s8 (flagged) |
| Missing input: outer PYTHONDONTWRITEBYTECODE/PYTHONPYCACHEPREFIX | every child uses `_env()` (T1-T6) |
| Missing input: ticker screen inputs | DROPPED: n/a, tooling item (03) |
| Feasibility: 6 of 12 decorated fixtures wider, 0 spawning (2026-12-09) | T10 exact list and flagged == [] |
| Rule the person follows (001) | none changed; no rule text update |

## Guardrail tests
- Feasibility: wider fixtures 6 of 12, 0 spawning (03, Grep and bodies read 2026-12-09) → T10 pins the exact 6 names and `flagged == []`. The synthetic cases show the check can fail: 15 of the 19 cases are flagged by design.
- Missing inputs: see the Rule trace rows. Oldest python → T4 skip. Missing probe file → T1. Scope unknown → d6, d7, d8, d11, s3, s14, s15. env absent → s1, s19. Bare name → s8. Outer env → `_env()`.
- Compound checks: I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py tests/test_stale_bytecode.py <fn>`, and the same command with `--check work/141/05-build-report.md`, for each fn in `_fixture_scope`, `_child_env_call`, `_isolating`, `_spawn_problem` and `_wider_spawns`. Also `python3 scripts/conjuncts.py tests/conftest.py child_env`. That one is expected to print `ERROR empty window: ...` (exit 2), because the dict display has no keyed node. Its two hand rows M10 and M11 stand in. There is one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 `equivalent: <key> <reason>`. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125).

  The predicted keys and killers are traced below. The locs assume the exact code in Files 2. A printed key not in this list, or a key in this list that is not printed, is a Deviation: I2 traces a killer for it or writes back. I2 must not mark it SURVIVED-and-fine. The predicted CONJUNCTS lines are `_fixture_scope` 12, `_child_env_call` 5, `_isolating` 7, `_spawn_problem` 10 and `_wider_spawns` 4. These are predictions to compare against the lister, not counts to copy.

  **`_fixture_scope`**: every key is killed by T7.

  | Key | Killer |
  |---|---|
  | test@+2.1:negate | d1 (crash) |
  | test@+3.1:negate | d1 (crash) |
  | test@+4.1:negate | d1 (gives None) |
  | cmp@+5.1:eq | d1 |
  | cmp@+7.1:is-not | d1 (crash) |
  | test@+9.1:negate | d3 |
  | cmp@+12.1:is-not | d9 |
  | cmp@+14.1:ne | d9 |
  | and@+15.1:swap | d6 (crash), d11 |
  | opnd@+15.1:drop | d6 (crash) |
  | opnd@+15.2:drop | d4 |
  | cmp@+15.1:ne | d5 |

  NOT LISTED: other-call 4. Hand row M8b (`getattr(f, "id", None)` → `None` in this function) is killed by d2. The 3 isinstance calls get "none: each is the test or an operand of a keyed node above, whose key mutant already removes it". Subscript, binop, augassign and int-constant are all 0.

  **`_child_env_call`**:

  | Key | Killer |
  |---|---|
  | and@+2.1:swap | s9 (Dict has no .func, crash) |
  | opnd@+2.1:drop | s9 (crash) |
  | opnd@+2.2:drop | s12 (Attribute func has no .id, crash) |
  | opnd@+2.3:drop | s11 (`dict(...)` accepted) |
  | cmp@+2.1:ne | s2 (child_env refused) |

  NOT LISTED: other-call 2, "none: both isinstance calls are operands with their own drop keys". All other kinds are 0.

  **`_isolating`**:

  | Key | Killer |
  |---|---|
  | and@+2.1:swap | s2 (List node has no .value, crash) |
  | opnd@+2.1:drop | s2 (crash) |
  | opnd@+2.2:drop | s2 (`-1` walks to an int Constant, `1[:1]` crash) |
  | and@+3.1:swap | s2 (`-B` flagged) |
  | opnd@+3.1:drop | s2 (`"pI"` flagged) |
  | opnd@+3.2:drop | s2 (`-B` flagged) |
  | cmp@+3.1:ne | s5 |

  NOT LISTED: other-call 5, subscript 2, binop 1, int-constant 2. Hand rows:
  - hs1: `s[:1] == "-"` → `s == "-"`, killed by s5.
  - hs2: `s[1:])))` → `s)))`, killed by s5.
  - hi1: `s[:1]` → `s[:2]`, killed by s5.
  - hi2: `s[1:]` → `s[2:]`, killed by s5.
  - hb1: `ISOLATE & set(` → `ISOLATE | set(`, killed by s2.
  - ht1: `itertools.takewhile(PY_FLAGS.__contains__, s[1:])` → `filter(PY_FLAGS.__contains__, s[1:])`, killed by s2 (`-Wignore::ImportWarning`).

  Other calls: "none: isinstance has drop keys; bool's operand is dropped by opnd@+3.2; set → frozenset gives the same truth value for every input".

  **`_spawn_problem`**:

  | Key | Killer |
  |---|---|
  | test@+3.1:negate | s1 |
  | cmp@+4.1:not-in | s1 (reason text), s2 |
  | cmp@+6.1:in | s1 |
  | cmp@+8.1:ne | s2 |
  | or@+9.1:swap | s1 (env[0] IndexError) |
  | opnd@+9.1:drop | s1 (IndexError) |
  | opnd@+9.2:drop | s9 (03 M3) |
  | not@+9.1:drop | s2 |
  | not@+9.2:drop | s2 |
  | test@+11.1:negate | s2, s5 |

  NOT LISTED: other-call 6, subscript 1, int-constant 1. Hand rows:
  - M8: `getattr(f, "id", None)` → `None` in this function, killed by s8.
  - hw1: `for n in ast.walk(a))` → `for n in [a])`, killed by s5.

  The subscript `env[0]` and its int constant 0 get "none: env holds at most one item for every source that compiles (a repeated keyword is a SyntaxError, pinned in T9; every tracked .py compiles, test_safety L114-128), so any index of a one-item list is the same item". The other calls get "none: isinstance is a keyed test; _child_env_call and _isolating have their own keys; any is the keyed test@+11".

  **`_wider_spawns`**:

  | Key | Killer |
  |---|---|
  | not@+4.1:drop | s1, and T10 (real list) |
  | cmp@+6.1:in | s1, s6, and T10 |
  | test@+10.1:negate | s1 (crash) |
  | test@+11.1:negate | s2 |

  NOT LISTED: other-call 9. Hand rows:
  - hw2: `ast.walk(node)` → `node.body`, killed by s1.
  - ha1: `(ast.FunctionDef, ast.AsyncFunctionDef)` → `ast.FunctionDef`, killed by s18.

  Rest: "none: append/parse/walk of the module and the scope call are pinned by every flagged case and T10".

- Info rows: T4 (a)-(d), (h) and (i) on the oldest python are new measurements. They support I_FLAG_RULE and C1. A result that contradicts I_FLAG_RULE's text or C1 is a Deviation that sends 03 back to R3 (item 119).
- Guard flags: none. The tables ENV_SPAWNS, ALWAYS_SPAWNS, PY_FLAGS and ISOLATE are pinned whole by T9.
- Mutant ids. Run with `scripts/mutants.py --ref <sha holding build + 05>` only, `--paths tests/test_stale_bytecode.py`; I2 may split the rows into chunks.
  - Runner call 1, the hand rows. Anchors are I2's, and each must occur once:
    - M1: L62-form load back to `_spec.loader.exec_module(_pg)` (T1, T2, T3).
    - M1c: `importlib.util.module_from_spec(_spec)` → `type(sys)("probe_guardrails")` (T2: no `__file__`).
    - M2: `if "wider" not in [...]:` → `if True:` (s1).
    - M4: `isinstance(kw.value, ast.Constant) and kw.value.value == "function"` → `not isinstance(kw.value, ast.Constant) or kw.value.value == "function"` (d6, s3).
    - M5: `_fixture_scope`'s last `return "function"` → `return "wider"` (d9, s4).
    - M6: `if any(_isolating(n) ...)` → `if False:` (s5, s10, s13).
    - M7: `if name in ALWAYS_SPAWNS:` → `if False:` (s7, s14).
    - M8, M8b, hw1, hw2, ha1, hs1, hs2, hi1, hi2, hb1, ht1 (traced above).
    - M10: child_env without `"PYTHONDONTWRITEBYTECODE": "1"` (T6).
    - M11: child_env order back to `{**os.environ, "PYTHONDONTWRITEBYTECODE": "1", **extra}` (T6 override leg).
  - Runner call 1 also runs one row per printed conjunct key of the five functions.
  - Runner call 2: `--paths tests/test_pipeline_check.py -k i_flag_rule`.
    - M9: I_FLAG_RULE deleted from a1-auditor.md.
    - M9b: in i3-verifier.md, `(item 107). Under` → `(item 107).  Under`, which breaks adjacency.
  - Equivalent, not run as a row: M1b (`dont_inherit=True` → `False`). Reason: mutants.py has no `from __future__` import (L46-57), so `compile` inherits no future flags whether the value is True or False, for every input.
  - I2 and I3 copy the counts from the runner's ROWS lines (item 122). Every run needs BASE exit 0 and the same ids on every row (RI-016). A row that prints ERROR is not a kill.

## Expected result
- scripts/mutants.py loads probe_guardrails.py with the builtin compile. A `--help` run with or without `-I` leaves 0 pyc (T1). An in-process import writes only mutants' own pyc (T2). A planted valid stale probe_guardrails pyc is never read (T3: prints 0). All three are red before the change.
- I_FLAG_RULE appears once in each of i2/i3/a1, right after BYTECODE, and 0 times in run-item.md (T11). BYTECODE and ENV_FACT_RULE pins still pass unchanged.
- tests/conftest.py has `child_env` (guard set last) and the 03 comment. The static check flags 15 of the 19 synthetic cases and 0 on the real tree, with the 6 wider fixtures listed exactly (T7-T10).
- Fact legs: (a)-(d), (h) and (i) hold on 3.13 and on the oldest python, or that param skips with the stated text. (e)-(g) hold on 3.13.
- Full suite: 0 failed except the known `test_repo_pipeline_has_no_skipped_items` line. The Done line `find scripts -name '*.pyc' | wc -l` gives 0 after an unguarded `mutants.py --help` in a fresh worktree (137 A1 measured 1 before).
- Every conjunct key of the five functions is KILLED or has a column-0 equivalent with the reason above. Every hand row is KILLED, except M1b, which is equivalent with its reason. The five `--check` runs on 05 exit 0.
- No file under ccbot/ or config/ changes.

## Recurring issues checked
I read logs/recurring-issues.md first (all 201 lines). I checked this plan against each open or ESCALATED entry:
- RI-001 (ESCALATED): the one filter rule in this item is "wider-scoped fixture". It carries 03's dated count: 6 of 12, 0 spawning, 2026-12-09. T10 now pins the exact list, not only that the list holds two names. The new option-cluster rule is pinned by flagged and not-flagged cases (s2, s5, s10, s13). Its premise (clustering) is measured by legs (h) and (i) on both interpreters, not assumed.
- RI-014 (OPEN): no new test or check reads git history. T10 walks the working tree. The Done line uses a fresh worktree only as a clean copy.
- RI-016 (OPEN): mutants run only through scripts/mutants.py at a sha holding the build and 05, with BASE exit 0 and the same ids. Every conjunct key and hand row has a named killer before the build, and the one equivalent carries an every-input reason. The mutants.py change touches only the probe_guardrails load, not BASE, ids or verdicts, and tests/test_mutants.py runs in the full suite.
- RI-017 (OPEN): this file holds no HTML comment. I_FLAG_RULE contains no `<!--`, so test_md_comments' scope (.claude/agents/*.md) is unaffected.

Also applied:
- RI-002: every unknown fails closed: decorator scope (`**`, non-literal, positional), env (absent, `**kw`, non-child_env), receiver (any), and an override of the guard (C5).
- RI-006: no typed mutant totals; the CONJUNCTS figures are labelled predictions.
- RI-008: T4[oldest]; syntax checked by test_safety, never py_compile.
- RI-012: the static check reads AST nodes, and negatives sit beside positives (s2, s4, s6, s17).
- RI-015: this item's RI. C6 pins the read side.
- RI-018: the known 122 line is the only allowed suite failure.

Scratch dir: /tmp/scratch/i1-141-r1-g5c9yoj1 (made by the orchestrator with mkdtemp, 2026-12-09 06:48 UTC). Not used; I1 has no shell and wrote no file there.

Sources:
- https://raw.githubusercontent.com/python/cpython/main/Python/getopt.c (SHORT_OPTS, clustering; read 2026-12-09)
- https://docs.python.org/3/using/cmdline.html (option synopsis, -I, -X pycache_prefix; stored copy 2026-12-08)
- https://docs.pytest.org/en/stable/reference/reference.html (pytest.fixture signature, keyword-only scope; stored copy 2026-12-08)

Log fields: FIT WITH CHANGES | 7 files planned

## Round 2 (I1, 2026-12-09)
Fit verdict: FIT WITH CHANGES

Inputs: 06 round 1 (I3 FAIL, Problems 1-4), 05 round 1, the build at 37af812 as read in tests/test_stale_bytecode.py L116-185 and L334-395 and tests/conftest.py L23-36 (2026-12-09), logs/recurring-issues.md (all 201 lines). Round 1 above is kept as history; where this round differs, this round wins. Fit is unchanged: tests/ only (no ccbot/, config/, scripts/, agent text). 03's decisions are kept; round 2 narrows what the static check accepts (fail closed), so no 03 decision is reversed.

How each I3 problem is closed:
- **Problem 1 (argv as `args=`).** C2 is replaced. The argv of a spawn is read by the new helper `_argv`: the items of one literal list/tuple given once, either as the first positional or as `args=` (Popen's `args` is positional-or-keyword, Extra research R2-1), or every positional for `create_subprocess_exec`. I3's k1 is now s20 (flagged `-I or -E in argv`); its killers are `_argv/cmp@+2.1:ne` and M6.
- **Problem 2 (shell strings).** Fix (a), fail closed. A spawn with `env=child_env()` is flagged `shell, executable= or ** keyword` when its name is `create_subprocess_shell`, or it has a `shell=` keyword (any value, `shell=False` included), an `executable=` keyword (it replaces the program, so `["x", "-c", "..."]` can run a shell: Extra research R2-1), or a `**` keyword (unknown keys, RI-002). I3's k2 is s30 and k3 is s34. In addition, the argv must be `[sys.executable, <str literals>...]` (new `_sys_executable`; `rest` line), else `argv not [sys.executable, str literals]`. This closes the same hole through literal argv (`["sh", "-c", "python3 -I x.py"]`, s29), extra positionals (Popen's 3rd positional is `executable` and its 9th is `shell`, R2-1; s32), a variable or starred argv (s21, s37), a non-literal element (s23, s26), and bytes elements, which `_isolating` never reads (s27).
- **Problem 3 ("takes no value" unpinned).** New unit table T12 `test_isolating_table[i1..i17]` with a value-taking letter before I/E for each of c, m, W, X (i6-i9: `-cI`, `-mIPython`, `-WE`, `-XI`), plus i4 `-BE` (E after a no-value letter). I3's p3 (`PY_FLAGS.__contains__` → `str.isalpha`) becomes hand row hp1, killed by i6-i9 and by s38 (`[PY, "-mIPython"]`, I3's k4, not flagged). `_isolating`'s code does not change.
- **Problem 4 (I2).** All keys of all eight functions and every hand row are re-run at the new sha (Mutant ids below).
- **I1's own addition (same family as Problem 1): renamed imports.** C3 matched only the written last name, so `from subprocess import run as go; go(...)` was not matched. New helper `_spawn_aliases` maps `from <m> import <spawn name> as <alias>` anywhere in the module (fixture bodies included), and `_spawn_problem` looks the name up. An alias of a non-spawn name keeps the written name, so `from shlex import split as run; run(...)` is still flagged (fail closed, s41). Real tree: the only `from ... import ... as` under tests/ is `from ccbot import costs, expiries, realtest as rt` (tests/test_realtest.py L16, grep 2026-12-09); `realtest` is in neither table, so the map is empty there and T10 is unchanged.

Limit (05/06 copy this paragraph word for word; it replaces round 1's Limit, 03 Decision 4 widened): a text pin proves the sentence exists, not that a manual command obeyed it. The static check reads spawn calls written inside a wider fixture's own def only, not fixture -> helper -> subprocess. It matches a spawn by its last name or a `from ... import ... as` alias of it; a spawn bound by assignment, `functools.partial` or `getattr` is not matched, because following a value through names is data flow that a per-call AST check cannot see. For a matched spawn it accepts only env=child_env(), argv `[sys.executable, <str literals>...]` and no shell=, executable= or ** keyword; it does not read what that child program then runs (its -c code, script or modules), the same reach as the helper limit. multiprocessing and concurrent.futures process pools are not listed: their child command line copies the parent's -B, -I and -E through subprocess._args_from_interpreter_flags (multiprocessing/spawn.py get_command_line), so their children write bytecode only when the parent does.

### Extra research (round 2, with sources)
- R2-1. **Popen arguments.** Signature `Popen(args, bufsize=-1, executable=None, stdin=None, stdout=None, stderr=None, preexec_fn=None, close_fds=True, shell=False, cwd=None, env=None, ..., *, group=None, ...)`: `args` has no `/` marker, so `args=` is a valid keyword, and `executable` (3rd) and `shell` (9th) can be passed by position. "When `shell=False`, *executable* replaces the program to execute specified by *args*", and with `shell=True` it replaces `/bin/sh` (https://docs.python.org/3/library/subprocess.html, stored copy 2026-12-08). So: read `args=` (Problem 1), refuse extra positionals and `executable=` (Problem 2).
- R2-2. **Process pools mirror the parent.** `multiprocessing/spawn.py` `get_command_line` returns `[exe] + opts + ['-c', prog, '--multiprocessing-fork']` with `opts = util._args_from_interpreter_flags()` (https://raw.githubusercontent.com/python/cpython/main/Lib/multiprocessing/spawn.py, read 2026-12-09). `subprocess._args_from_interpreter_flags` maps `sys.flags.dont_write_bytecode` to `-B` and adds `-I` (or `-E`) from the parent's flags (https://raw.githubusercontent.com/python/cpython/main/Lib/subprocess.py, stored copy 2026-11-21). So a pool child writes bytecode only when its parent does. This is why pools are named in the Limit and not added to the tables.

### Files to create/change (round 2)
1. **tests/test_stale_bytecode.py**
   - After `ISOLATE = frozenset("IE")` add exactly:
     ```
     SHELL_KEYS = ("shell", "executable")   # keywords that let a child run a program string (subprocess docs)
     ```
   - Between `_isolating` and `_spawn_problem` add these three helpers, exactly (two blank lines between top-level defs, each docstring on one line):
     ```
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
     ```
   - Replace `_spawn_problem` with exactly:
     ```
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
     ```
   - Replace `_wider_spawns` with exactly:
     ```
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
     ```
   - `_fixture_scope`, `_child_env_call`, `_isolating`, ENV_SPAWNS, ALWAYS_SPAWNS, PY_FLAGS, ISOLATE: unchanged.
   - Next to `NO_CE, NO_ENV, I_ARGV` add `SHELL, ARGV = "shell, executable= or ** keyword", "argv not [sys.executable, str literals]"`.
   - SYNTH: s2's body loses `-1` (an extra positional is now refused, s32). New s2 body: `R([PY, "-B", "-Wignore::ImportWarning", "-c", "pI"], CE)`, still not flagged. Add rows s20-s43 (T8 below). T8's docstring becomes "141 T8: a row with a why is flagged with it; a row with None is not." (no typed total, RI-006).
   - T9: add `assert SHELL_KEYS == ("shell", "executable")`.
   - Add T12 (below).
2. **tests/conftest.py**: the comment above `no_child_bytecode` gets one more sentence after "...not a helper that spawns (item 141).", word for word, wrapped as `# ` lines no longer than the lines above it: "It accepts only argv [sys.executable, <str literals>] with no shell=, executable= or ** keyword, and it does not read what that child program runs (item 141 round 2)." No code change in conftest.py.

Not changed in round 2: scripts/mutants.py, tests/test_pipeline_check.py, the three agent texts, ccbot/, config/, templates/, logs/.

### Tests and checks (round 2)
Short forms as in T8: S, R, CE, PY. Every new row uses deco S, params "", kind def, so it is wide. The body is one line (line 6); s40-s43 put an import and a call on that line with `;`.

T8 new rows:

| id | body | why |
|---|---|---|
| s20 | `R(args=[PY, "-I", "-c", "1"], CE)` (I3 k1) | -I or -E in argv |
| s21 | `R(cmd, CE)` | argv not [sys.executable, str literals] |
| s22 | `R([PY, "-c", "1"], CE, **kw)` | shell, executable= or ** keyword |
| s23 | `R([exe, "-c", "1"], CE)` | argv not [sys.executable, str literals] |
| s24 | `R([sys.prefix, "-c", "1"], CE)` | argv not [sys.executable, str literals] |
| s25 | `R([a.b.executable, "-c", "1"], CE)` | argv not [sys.executable, str literals] |
| s26 | `R([PY, "-c", code], CE)` | argv not [sys.executable, str literals] |
| s27 | `R([PY, b"-I", "-c", "1"], CE)` | argv not [sys.executable, str literals] |
| s28 | `R(CE)` | argv not [sys.executable, str literals] |
| s29 | `R(["sh", "-c", "python3 -I x.py"], CE)` | argv not [sys.executable, str literals] |
| s30 | `R("python3 -I x.py", shell=True, CE)` (I3 k2) | shell, executable= or ** keyword |
| s31 | `asyncio.create_subprocess_exec([PY, "-c", "1"], CE)` | argv not [sys.executable, str literals] |
| s32 | `R([PY, "-c", "1"], -1, CE)` | argv not [sys.executable, str literals] |
| s33 | `R((PY, "-I", "-c", "1"), CE)` | -I or -E in argv |
| s34 | `asyncio.create_subprocess_shell("python3 -E x.py", CE)` (I3 k3) | shell, executable= or ** keyword |
| s35 | `R([PY, "-c", "1"], executable="/bin/sh", CE)` | shell, executable= or ** keyword |
| s36 | `R([PY, "-c", "1"], shell=False, CE)` | shell, executable= or ** keyword |
| s37 | `R([PY, *rest], CE)` | argv not [sys.executable, str literals] |
| s38 | `R([PY, "-mIPython"], CE)` (I3 k4) | None |
| s39 | `asyncio.create_subprocess_exec(PY, "-c", "1", CE)` | None |
| s40 | `from subprocess import run as go; go([PY, "-c", "1"])` | no env=child_env() |
| s41 | `from shlex import split as run; run(["x"])` | no env=child_env() |
| s42 | `from subprocess import run; fns[0](["x"])` | None |
| s43 | `from os import system as sh; sh("x")` | spawn with no env= parameter |

CE is the keyword `env=child_env()`, written where the table shows it (a keyword after a positional, before `**kw`). Rows s1-s19 keep their why (s2 with its new body). I3's k5 is s5.

T12 `test_isolating_table[i1..i17]`: `assert _isolating(ast.parse(expr, mode="eval").body) is want`.

| id | expr | want | why |
|---|---|---|---|
| i1 | `"-I"` | True | |
| i2 | `"-E"` | True | |
| i3 | `"-IB"` | True | cluster (C1) |
| i4 | `"-BE"` | True | E after a no-value letter |
| i5 | `"-Ec"` | True | E before a value letter |
| i6 | `"-cI"` | False | c takes a value: I is the command |
| i7 | `"-mIPython"` | False | m takes a value |
| i8 | `"-WE"` | False | W takes a value |
| i9 | `"-XI"` | False | X takes a value (x, no value, is in PY_FLAGS) |
| i10 | `"-B"` | False | |
| i11 | `"pI"` | False | no leading `-` |
| i12 | `"-Wignore::ImportWarning"` | False | |
| i13 | `"-"` | False | |
| i14 | `b"-I"` | False | bytes: refused earlier by `rest` (s27) |
| i15 | `1` | False | non-str constant |
| i16 | `x` | False | Name, no .value |
| i17 | `sys.executable` | False | Attribute |

Runs: as round 1 Runs 2-6 (targeted selection adds `isolating_table`), with the Done line and red run not repeated (scripts/mutants.py is unchanged since 37af812). T10 must still list the same 6 wider fixtures with flagged == [].

### Rule trace (round 2)
| Rule (03 step, or 06 round 1 problem) | Plan line, or DROPPED: <reason> |
|---|---|
| 03 step 6 "literal list/tuple argv holding -I/-E" (replaces round 1 C2) | `_argv` (positional or `args=`, spread for create_subprocess_exec); s5, s10, s13, s20, s33; argv refused unless `[sys.executable, <str literals>]`: s21, s23-s29, s31, s32, s37 |
| 06 r1 Problem 1 (`args=`) | `_argv` line +2; s20; key `_argv/cmp@+2.1:ne` |
| 06 r1 Problem 2 (shell strings), fix (a) | `_spawn_problem` line +12, SHELL_KEYS; s22, s30, s34, s35, s36; argv-form refusal s29, s32; Limit paragraph names the child program's own content |
| 06 r1 Problem 3 (C1 "takes no value") | T12 i4, i6-i9; s38; hand rows hp1 (I3's p3), hp2 |
| 06 r1 Problem 4 (I2 rebuild and re-run) | Guardrail tests (round 2), all eight functions |
| C3 renamed imports (I1) | `_spawn_aliases`; s40-s43; Limit names assignment/partial/getattr |
| 03 Decision 4 Limit | Round 2 Limit paragraph above; conftest sentence (Files 2) |
| Missing input: argv absent | s28 (flagged) |
| Missing input: argv a Name, Starred or non-literal element | s21, s26, s37, s23 (flagged) |
| Missing input: `**` keyword next to env=child_env() | s22 (flagged) |
| Missing input: non-str argv constant | s27 (flagged), i14, i15 |
| Feasibility: new refusals on the real tree | 0 spawns in the 6 wider fixtures (03 count, I3 06 r1 re-run 2026-12-09: 6 wider, 0 flagged) → T10 `flagged == []` unchanged; synthetic rows show each new refusal fires |
| Rule the person follows (001) | none changed |

### Guardrail tests (round 2)
- Feasibility: as round 1 (T10 exact list, flagged == []). The new refusals can only flag spawns, and the real wider fixtures hold none.
- Missing inputs: see the Rule trace rows above.
- Compound checks: I2 pastes, whole and fenced, the lister output and the `--check work/141/05-build-report.md` output for each of the eight functions `_fixture_scope`, `_child_env_call`, `_isolating`, `_argv`, `_sys_executable`, `_spawn_aliases`, `_spawn_problem`, `_wider_spawns` (plus `tests/conftest.py child_env`, still `ERROR empty window`, M10/M11 stand in). 05's round 2 run section repeats the full mutant table and every `equivalent:` line (conjuncts rule h reads only the last run section). Predicted CONJUNCTS (predictions, not counts to copy): `_fixture_scope` 12, `_child_env_call` 5, `_isolating` 7, `_argv` 10, `_sys_executable` 6, `_spawn_aliases` 5, `_spawn_problem` 29, `_wider_spawns` 4. A printed key not listed here, or a listed key not printed, is a Deviation (trace a killer or write back). In this repo `swap` is the operator swap (`and` ↔ `or`), as 05 round 1 ran it.

  **`_fixture_scope`**: code and keys unchanged; killers as round 1 (T7), M8b (d2).

  **`_child_env_call`**: unchanged; killers as round 1 (s9, s12, s11, s2; s2 still has CE and is still not flagged).

  **`_isolating`** (code unchanged; s2 lost `-1`, so the killers move to T12):

  | Key | Killer |
  |---|---|
  | and@+2.1:swap | i15 (`1[:1]` crash) |
  | opnd@+2.1:drop | i16 (Name has no .value, crash) |
  | opnd@+2.2:drop | i15 (crash) |
  | and@+3.1:swap | i10, i11 |
  | opnd@+3.1:drop | i11 |
  | opnd@+3.2:drop | i10 |
  | cmp@+3.1:ne | i1 |

  NOT LISTED: other-call 5, subscript 2, binop 1, int-constant 2. Hand rows: hs1 (i1), hs2 (i1), hi1 (i1), hi2 (i1), hb1 (i10), ht1 (i6, i12), hp1 `PY_FLAGS.__contains__` → `str.isalpha` (I3's p3: i6, i7, i8, i9, s38), hp2 `PY_FLAGS.__contains__` → `ISOLATE.__contains__` (i4). Other calls: as round 1.

  **`_argv`** (new):

  | Key | Killer |
  |---|---|
  | cmp@+2.1:ne | s2, s20 (env's call read as argv) |
  | or@+3.1:swap | s21 (Name has no .elts, crash), s32 |
  | opnd@+3.1:drop | s31 |
  | opnd@+3.2:drop | s32 |
  | opnd@+3.3:drop | s21 (crash) |
  | cmp@+3.1:ne | s2 |
  | cmp@+3.2:eq | s2 |
  | cmp@+3.2:lt | s32 |
  | cmp@+3.2:gt | s28 (`parts[0]` IndexError) |
  | not@+3.1:drop | s2 |

  NOT LISTED (predicted): other-call 2, subscript 2, int-constant 3. Hand rows: hi5 `len(parts) != 1` → `len(parts) != 2` (s2); hi6 `isinstance(parts[0]` → `isinstance(parts[1]` (s2, IndexError); hi7 `parts[0].elts` → `parts[1].elts` (s2, IndexError); ha3 `(ast.List, ast.Tuple)` → `ast.List` (s33). Other calls: "none: len is an operand of the keyed cmp@+3.2; isinstance is the operand of not@+3.1 and opnd@+3.3".

  **`_sys_executable`** (new):

  | Key | Killer |
  |---|---|
  | and@+2.1:swap | s29 (Constant has no .attr, crash), s24 |
  | opnd@+2.1:drop | s23, s29 (crash) |
  | opnd@+2.2:drop | s24 |
  | opnd@+2.3:drop | s25 |
  | cmp@+2.1:ne | s2 |
  | cmp@+2.2:ne | s2 |

  NOT LISTED (predicted): other-call 2. Hand row M8c `getattr(node.value, "id", None)` → `node.value.id` (s25, crash). isinstance: "none: operand with its own drop key".

  **`_spawn_aliases`** (new):

  | Key | Killer |
  |---|---|
  | test@+3.1:negate | s1 (Module has no .names, crash) |
  | and@+4.1:swap | s41 |
  | opnd@+4.1:drop | s42 (map {None: "run"} flags `fns[0](...)`) |
  | opnd@+4.2:drop | s41 |
  | cmp@+4.1:not-in | s40 |

  NOT LISTED (predicted): other-call 2, binop 1. Hand rows: hb2 `ENV_SPAWNS + ALWAYS_SPAWNS` → `ENV_SPAWNS` (s43); hw3 `for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)` → `for n in tree.body if isinstance(n, ast.ImportFrom)` (s40: the import sits in the fixture body). isinstance: "none: it is the keyed test@+3".

  **`_spawn_problem`** (rewritten; locs from the exact code above):

  | Key | Killer |
  |---|---|
  | test@+3.1:negate | s1 |
  | cmp@+5.1:not-in | s1 (reason text), s2 |
  | cmp@+7.1:in | s1 |
  | cmp@+9.1:ne | s2 |
  | or@+10.1:swap | s1 (env[0] IndexError) |
  | opnd@+10.1:drop | s1 (IndexError) |
  | opnd@+10.2:drop | s9, s11, s12 (reason becomes the argv one) |
  | not@+10.1:drop | s2 |
  | not@+10.2:drop | s2 |
  | or@+12.1:swap | s30, s34 |
  | opnd@+12.1:drop | s34 |
  | cmp@+12.1:ne | s2 |
  | opnd@+12.2:drop | s30, s35 |
  | or@+12.2:swap | s30 |
  | opnd@+12.3:drop | s22 |
  | cmp@+12.2:is-not | s2 |
  | opnd@+12.4:drop | s30, s35 |
  | cmp@+12.3:not-in | s2 |
  | and@+15.1:swap | s27, s26 (Name has no .value, crash) |
  | opnd@+15.1:drop | s26 (crash) |
  | opnd@+15.2:drop | s27 |
  | or@+16.1:swap | s29, s28 (crash) |
  | opnd@+16.1:drop | s28 (IndexError) |
  | not@+16.1:drop | s2 |
  | opnd@+16.2:drop | s29 |
  | not@+16.2:drop | s2 |
  | opnd@+16.3:drop | s27, s26 |
  | not@+16.3:drop | s2 |
  | test@+18.1:negate | s2, s5 |

  NOT LISTED (predicted): other-call 12, subscript 3, int-constant 3. Hand rows: M8 `getattr(f, "id", None)` → `None` here (s8); M8d `name = renamed.get(name, name)` → `name = name` (s40); ha2 `rest = all(` → `rest = any(` (s27); hi3 `argv[1:]` → `argv[0:]` (s2); hi4 `_sys_executable(argv[0])` → `_sys_executable(argv[1])` (s2). `env[0]` and its 0: "none: env holds at most one item for every source that compiles" (round 1 reason, T9). Other calls: "none: isinstance is the keyed test@+3; _child_env_call, _argv, _sys_executable and _isolating have their own keys; any (+12) is dropped by opnd@+12.2; isinstance (+15) calls are operands with drop keys; any (+18) is the keyed test@+18". hw1 is gone (no ast.walk in this function now).

  **`_wider_spawns`** (two lines added, locs move):

  | Key | Killer |
  |---|---|
  | not@+6.1:drop | s1, and T10 |
  | cmp@+8.1:in | s1, s6, and T10 |
  | test@+12.1:negate | s1 (crash) |
  | test@+13.1:negate | s2 |

  NOT LISTED (predicted): other-call 10. Hand rows hw2 (`for sub in ast.walk(node):` → `for sub in node.body:`, s1) and ha1 (s18) as round 1. Rest: as round 1, plus `_spawn_aliases` has its own keys.

- Guard flags: none. SHELL_KEYS is pinned whole by T9, and each entry has a killing row: hk1 `("shell", "executable")` → `("shell",)` (s35), hk2 → `("executable",)` (s30, s36).
- Mutant ids (round 2). One `scripts/mutants.py --ref <sha holding the round 2 build + 05>` series, `--paths tests/test_stale_bytecode.py`, chunks allowed:
  - one row per printed key of the eight functions;
  - hand rows M2, M4, M5, M6 (anchor `if any(_isolating(n) for n in argv):`; killers s5, s10, s13, s20, s33), M7 (s7, s14, s43), M8, M8b, M8c, M8d, M10, M11, hs1, hs2, hi1-hi7, hb1, hb2, ht1, hp1, hp2, hw2, hw3, ha1, ha2, ha3, hk1, hk2;
  - M1, M1c (scripts/mutants.py unchanged since 37af812, re-run once so the series is at the new sha);
  - call 2, `--paths tests/test_pipeline_check.py -k i_flag_rule`: M9, M9b.
  - Equivalent, not run: M1b (round 1 reason). Anchors are I2's and each must occur once. Counts come from the ROWS lines only (item 122); BASE exit 0 and the same ids on every row (RI-016).

### Expected result (round 2)
- I3's k1-k5 shapes: k1 (s20), k2 (s30), k3 (s34) and k5 (s5) are flagged; k4 (s38) is not; p3 (hp1) is KILLED.
- Every SYNTH row gives exactly its why (None rows: s2, s4, s6, s17, s38, s39, s42). T12 passes. T10 lists the same 6 wider fixtures, flagged == [].
- Every printed key of the eight functions is KILLED by a named killer or has a column-0 `equivalent:` line; every hand row is KILLED; the eight `--check` runs on 05 exit 0.
- Full suite: only the known `test_repo_pipeline_has_no_skipped_items` line fails. No file under ccbot/, config/, scripts/ or .claude/ changes in this round.

### Recurring issues checked (round 2)
I read logs/recurring-issues.md first (all 201 lines) and checked this round against each open or ESCALATED entry:
- RI-001 (ESCALATED): the new refusals are filter rules on spawns; the real count stays 0 spawns in 6 wider fixtures (I3 re-run 2026-12-09), pinned by T10, and every new refusal has a synthetic row that fires it.
- RI-014 (OPEN): nothing reads git history.
- RI-016 (OPEN): every row at one sha through scripts/mutants.py, BASE exit 0, same ids; every key has a named killer before the build.
- RI-017 (OPEN): no HTML comment in this file.
Also: RI-002 (every unknown argv form, `**` keyword, missing argv and non-str element fails closed), RI-006 (no typed totals; CONJUNCTS are labelled predictions; T8 docstring has no count), RI-008 (no py_compile), RI-012 (T12 puts in-text negatives beside the positives: `-cI`, `-mIPython`, `-WE`, `-XI`, `pI`), RI-015 (this item), RI-018 (known 122 line only).

Scratch dir: /tmp/scratch/i1-141-r2-760fwplb (made by the orchestrator with mkdtemp, 2026-12-09 07:30 UTC). Not used; I1 has no shell and wrote no file there.

Sources (round 2):
- https://docs.python.org/3/library/subprocess.html (Popen signature, `executable`, `args`; stored copy 2026-12-08)
- https://raw.githubusercontent.com/python/cpython/main/Lib/multiprocessing/spawn.py (get_command_line; read 2026-12-09)
- https://raw.githubusercontent.com/python/cpython/main/Lib/subprocess.py (_args_from_interpreter_flags; stored copy 2026-11-21)

Log fields: FIT WITH CHANGES | 2 files planned
