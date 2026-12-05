# 04 Build plan - 137
Fit verdict: FIT WITH CHANGES

I1 has no shell. Repo facts come from files read in this checkout (path:line). Nothing here was run. Every count that only a run can give is an I2/I3 check below, not a claim.

Recurring issues read first (logs/recurring-issues.md) and checked against this plan at the end: RI-001 (ESCALATED), RI-014 (OPEN), RI-016 (OPEN), RI-017 (OPEN); also RI-002, RI-006, RI-007, RI-012, RI-015 (GUARDED, relevant).

## Fit check
- ~$3k account: test-only change (tests/ only). No ccbot/, config/, broker, order or screen path is touched, so the share price cap, assignment, dividends, taxes, commissions and liquidity are unaffected. Tests stay offline (tests/conftest.py `no_network` is kept as is). No brokerage connection.
- Strategy rules: no rule the person follows changes (no slack, tolerance or cap). No rule-text update and no new request are needed.
- Existing code: no production code changes. scripts/check_pipeline.py `_loop_refusal` (L1595-1612) is only read, and its per-agent count (L1603, the only `r[1] == agent` in the file) is pinned. The conftest fixture sits next to `no_network` (tests/conftest.py L15-19). It does not conflict with tests/test_stale_bytecode.py (STRIP env, L12-19), tests/test_probe_guardrails.py L283-287 (function-scoped `monkeypatch.delenv` on the same instance), mutants.py/probe_guardrails.py `_child_env` (these already set the variable), or test_pipeline_check.py L6998/L7076 (`-B`).
- Why "with changes" (all small, and none changes 03's design):
  1. Step 4 target: add an `-E` call next to the `-I` call, so the conftest clause can say "-I or -E" and both parts are pinned (03 Self-check row "-I or -E" left the pick to I1).
  2. Step 4 wrapper: reuse test_stale_bytecode's own `_env()` (it already strips PYTHONDONTWRITEBYTECODE, PYTHONPYCACHEPREFIX, PYTEST_ADDOPTS and PYTHONSAFEPATH, and sets PYTEST_DISABLE_PLUGIN_AUTOLOAD=1). Pop PYTEST_PLUGINS in the wrapper only, so STRIP and the 107 cases stay unchanged. Give the child pytest a fresh `PYTHONPYCACHEPREFIX=<tmp_path>/pyc` so it cannot read a stale rewritten conftest pyc from tests/__pycache__ (extra research 1, RI-015).
  3. Step 5: add mutant M-b4 (autouse dropped). Correct 03's expected kills: M-b2 (`""`) is also killed directly by the target test, because the fixture's `""` overrides the runner's outer `1`. M-b1, M-b3 and M-b4 are killed by the wrapper only.
  4. The conftest comment must not contain the mutant anchors verbatim (see Guardrail tests), or mutants.py stops with ANCHOR MISSING/ambiguity.

## Extra research (with sources)
1. pytest's assertion rewriter writes its rewritten pyc only when `sys.dont_write_bytecode` is false (`write = not sys.dont_write_bytecode`). It puts the pyc under `sys.pycache_prefix` when that is set, otherwise in `<dir>/__pycache__`. `_read_pyc` accepts an existing pyc when the magic number, the source mtime (`int(st_mtime)`) and the size match. Source: _pytest/assertion/rewrite.py (`exec_module`, `get_cache_dir`, `_read_pyc`), https://happytest-apidoc.readthedocs.io/en/apidoc/_modules/_pytest/assertion/rewrite/ (an older rendered copy; the current Debian copy https://sources.debian.org/data/main/p/pytest/8.3.5-2/src/_pytest/assertion/rewrite.py was behind a JS wall for WebFetch). Use in this plan: the wrapper's child pytest, run with `-B`, writes no rewritten pyc for tests/conftest.py or tests/test_stale_bytecode.py. Without a prefix it could still read a stale one whose mtime and size match, the RI-015 shape. A fresh prefix makes Python and pytest look only under the new empty dir ("Any __pycache__ directories in the source code tree will be ignored", https://docs.python.org/3/library/sys.html, already in 01 F19). So change 2 above.
2. Child census re-derived (RI-006: not copied from 01/03). Grep `sys\.executable` in tests/ gives 16 lines. Spawns with no bytecode guard: test_pipeline_check.py L83 (`_run`), L710, L766 (`_log`), L2678, L2709, L4094, L4195 (`_run3h`), L6489; test_conjuncts.py L574; test_diff_reports.py L12; test_commit_step.py L65 (env `{**os.environ, **IDENT}`) = 11. The other 5 lines: L6998 and L7076 (`-B`), test_stale_bytecode.py L23 and L29 (STRIP env), test_mutants.py L563 (an assert on `cmd`, not a spawn; 03 cited L530, the line has moved). Plus tests/test_safety.py L127 (`[py, "-c", ...]`, env None). All 12 children use env None or an os.environ copy, so they inherit the variable. scripts/: only mutants.py and probe_guardrails.py spawn `sys.executable`, and both already use `_child_env`. Shell spawns (test_pipeline_check.py L3576-3599) run `git status`/`grep`, not Python (L3478-3479). This matches 03 row 31.
3. The step 1 fixture was traced against the helpers. `_written` (tests/test_pipeline_check.py L3423-3426) skips 2000-01-01.md, the file `_log_line` (L3416-3420) and `_loop_log_item` (L8056-8064) write. So the 2 pre-written I3 lines cannot make `_written(.., "I3", ..)` true on their own, and the assert proves the new line was written. `_item_lines` (check_pipeline.py L1714-1738) reads both teams' dated files, so the I2 lines in implementation/2000-01-01.md are counted under item 999. `_sent_back` (L1443-1463) is False for FIELDS["I2"] and FIELDS["I3"] (PASS), so 090's `_round_refusal` is not reached (L1633-1642). With no step files, rule D does not fire either.

## Files to create/change
1. **tests/test_pipeline_check.py** (change). Add after `test_loop_log_i3_covered_by_round_line` (L8093-8099):
   ```
   def test_loop_log_counts_own_agent_only(tmp_path):
       """137 (130 follow-up 1, logs/audit/2026-11-30-130.md L59): each agent's `--log` round counts only that
       agent's lines. a: 3 I2 + 2 I3 lines, no Loop limit line -> I3 round 3 = LOOP_LIMIT, written.
       b (mirror): 3 I3 + 2 I2 lines -> I2 round 3, written."""
   ```
   Case a: `_loop_log_item(tmp_path / "a", 3)`, then 2 × `_log_line(tmp_path / "a", "implementation", "999", "I3", FIELDS["I3"])`, then `assert _log(tmp_path / "a", "I3", "999", FIELDS["I3"]) == (0, "")` and `assert _written(tmp_path / "a", "I3", "999")`. Case b: `_loop_log_item(tmp_path / "b", 3, agent="I3")`, then 2 × `_log_line(tmp_path / "b", "implementation", "999", "I2", FIELDS["I2"])`, then `_log(tmp_path / "b", "I2", "999", FIELDS["I2"]) == (0, "")` and `_written(tmp_path / "b", "I2", "999")`. Not parametrized. No step files, no FAIL fields, no request text.
2. **tests/conftest.py** (change). After `no_network`, add:
   ```
   # 137 (RI-015): every child Python a test starts with env=None or an os.environ copy gets
   # PYTHONDONTWRITEBYTECODE=1, so it writes no .pyc on import (the parent's -B is not passed on).
   # A child started with -I or -E ignores it. It only stops writing: an existing pyc is still read
   # (RI-015; tests/test_stale_bytecode.py).
   @pytest.fixture(autouse=True)
   def no_child_bytecode(monkeypatch):
       monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
   ```
   Function-scoped (pytest undoes it after each test, https://docs.pytest.org/en/stable/how-to/monkeypatch.html, 03 row 38). No session-scoped fixture and no module-level `os.environ[...] =` (02 Holes 3). The comment must not contain the strings `setenv("PYTHONDONTWRITEBYTECODE"` or `autouse=True)\ndef no_child_bytecode` other than in the code itself (mutant anchors).
3. **tests/test_stale_bytecode.py** (change). Add one line to the module docstring ("Item 137: the conftest `no_child_bytecode` fixture gives test children PYTHONDONTWRITEBYTECODE=1; pinned below without the outer env."). Add `import re` and `from conftest import REPO` (pyproject `pythonpath = ["tests"]`). Two tests:
   - `test_children_get_no_bytecode_env()`. Child `[sys.executable, *pre, "-c", "import sys; print(sys.dont_write_bytecode)"]`, stdout stripped, compared as a whole value (RI-012):
     - env=None, pre=() → `== "True"`;
     - env=`{**os.environ, "X137": "1"}`, pre=() → `== "True"`;
     - env=None, pre=("-I",) → `== "False"`;
     - env=None, pre=("-E",) → `== "False"`.
   - `test_conftest_sets_no_bytecode_without_outer_env(tmp_path)`. `env = _env(PYTHONPYCACHEPREFIX=str(tmp_path / "pyc"))`, then `env.pop("PYTEST_PLUGINS", None)`, then `(tmp_path / "pyc").mkdir()`. Run `[sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--rootdir={REPO}", "tests/test_stale_bytecode.py::test_children_get_no_bytecode_env"]` with cwd=REPO, capture_output, text, encoding utf-8, errors replace, timeout 120. Assert `r.returncode == 0` and that the last non-empty stdout line fullmatches `1 passed in [0-9.]+s` (message: stdout + stderr). Neither name holds `loop`.

Files planned: 3 (0 created, 3 changed).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

I2/I3 runs (set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX and paste the env line, RI-015, except where step T6 says otherwise):
- T1 (03 step 1): `python3 -B -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py::test_loop_log_counts_own_agent_only` → 1 passed.
- T2 (03 step 2, Done line a): first, on the build's parent, `pytest --collect-only -q tests/test_pipeline_check.py -k "loop or round_unreadable_log_refused or untimed_refused_from_090"` gives N. Then scripts/mutants.py `--ref <build sha> --paths tests/test_pipeline_check.py -k "loop or round_unreadable_log_refused or untimed_refused_from_090"`, with rows (all in scripts/check_pipeline.py, anchor `if r[1] == agent) + 1`, one occurrence, L1603):
  - `x-log-count-all-agents` → `) + 1`;
  - `x-half-i3` → `if r[1] in ("I3", agent)) + 1`;
  - `x-half-i2` → `if r[1] in ("I2", agent)) + 1`.
  
  Paste the `Mutant base:` line and the runner's ROWS line. If N was not measured, write "subset count not measured" (03 Missing inputs) and never type 39 or 40.
- T3 (03 steps 3-4): `python3 -B -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_probe_guardrails.py` → all pass. Run it once with the outer PYTHONDONTWRITEBYTECODE=1 and once with `env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX`; both pass.
- T4 (03 step 5): scripts/mutants.py `--ref <build sha> --paths tests/test_stale_bytecode.py tests/test_probe_guardrails.py`, rows in tests/conftest.py:
  - `M-b1`: `monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")` → `pass`;
  - `M-b2`: `setenv("PYTHONDONTWRITEBYTECODE", "1")` → `setenv("PYTHONDONTWRITEBYTECODE", "")`;
  - `M-b3`: `setenv("PYTHONDONTWRITEBYTECODE",` → `setenv("PYTHONDONTWRITEBYTECODE_X",`;
  - `M-b4`: `@pytest.fixture(autouse=True)\ndef no_child_bytecode` → `@pytest.fixture\ndef no_child_bytecode`.
- T5: `python3 scripts/conjuncts.py` is not required: no function in scripts/ or ccbot/ changes (see Guardrail tests, Compound checks).
- T6 (03 step 6, Done line b): in a scratch worktree of the parent commit, then of the build: (1) `rm -rf scripts/__pycache__`; (2) `env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider`; (3) `git status --short --ignored scripts/`. Record the pytest seconds for both runs. Optional per-file runs on the parent name the writer (tests/test_commit_step.py, tests/test_conjuncts.py, `tests/test_pipeline_check.py -k handoff`).
- T7 (03 step 7): full suite `python3 -B -m pytest -q -p no:cacheprovider`; `python3 scripts/check_pipeline.py`; `python3.11 -m py_compile` (or 3.10) on the 3 changed files (RI-008). No edit to logs/recurring-issues.md on the branch (item 036).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map step 1: test_loop_log_counts_own_agent_only, case a (3 I2 + 2 I3 → `--log I3` written) and case b mirror, name holds `loop`, no step files, FIELDS only | Files 1; T1 |
| Map step 2: mutant rerun on 130's `-k` subset, BASE ids N + 1, same ids per row, 3 rows KILLED by the new test | T2; Expected result 2 |
| Map step 3: conftest autouse function-scoped `monkeypatch.setenv` + comment (4 clauses) | Files 2 (comment kept word for word except "-I or -E", already 03's wording) |
| Map step 4: target test (env None, os.environ copy, `-I`) + wrapper (strips outer env, `-B`, child pytest on the target, last line `1 passed`) | Files 3; T3. Changed: `-E` call added; wrapper env from `_env()` plus fresh prefix and PYTEST_PLUGINS popped; last line fullmatch instead of startswith (RI-012) |
| Map step 5: M-b1, M-b2, M-b3 on test_stale_bytecode + test_probe_guardrails | T4; M-b4 added; M-b2 expected kill corrected (Fit change 3) |
| Map step 6: Done line b before/after, `git status --short --ignored scripts/`, suite seconds | T6; Expected result 5 |
| Map step 7: full suite = parent + 3 ids; check_pipeline; no recurring-issues edit | T7; Expected result 6 |
| Missing input: outer PYTHONDONTWRITEBYTECODE (present masks a dropped fixture) | Wrapper test (Files 3) strips it; T3 second run and T6 use `env -u` |
| Missing input: pre-change subset count N | T2: "subset count not measured" if absent, no typed 39/40 |
| Missing input: no scripts/__pycache__ on the parent run | T6/Expected result 5: "writer not reproduced; Done line unproven", never "passed" |
| Missing input: python3.10/3.11 absent | Existing skip in tests/test_safety.py L117-119; T7 says which ran |
| Missing input: ticker screen inputs | DROPPED: n/a, no ticker, screen, ccbot/ or config/ change |
| Self-check: loop limit cases a/b, mutant arithmetic (6 ≥ 4), half mutants, boundary = LOOP_LIMIT | Files 1 docstring; T2 rows x-log-count-all-agents, x-half-i3, x-half-i2 |
| Self-check: conftest clause "env=None or an os.environ copy gets ... =1" | Target test calls 1-2 |
| Self-check: clause "the parent's -B is not passed on" | Wrapper test + M-b1/M-b4 |
| Self-check: clause "A child started with -I or -E ignores it" | Target test calls 3-4 (`-I`, `-E`) |
| Self-check: clause "an existing pyc is still read" | Existing test_stale_bytecode.py::test_stale_pyc_survives_without_full_guard case (c) L62-63 |
| Self-check: value `""` is off (docs "non-empty string") | M-b2 |
| Fact-check fixes (11 rows): line numbers, F16 writers list, F20 precedent, F22 census hole, 02 FOR 3 WRONG | Used as fixed in this plan (02 FOR 3 → wrapper; F22 → behaviour pin, not a census; test_mutants line now L563, extra research 2). No other rule |
| Rule text the person follows (001 slack, tolerance, cap) | None changed; no rule-text update or request needed |

## Guardrail tests
- Feasibility: loop rule over the fixture, 2 of 2 cases below round 4 (03 Feasibility, trace of L1603-1604) → tests/test_pipeline_check.py::test_loop_log_counts_own_agent_only (both cases written; any all-agent or half count refuses one of them).
- Feasibility: spawn census, 11 unguarded `sys.executable` children + test_safety L127 = 12, all inherit (extra research 2; 03 step 3). Pinned by behaviour, not by a list: tests/test_stale_bytecode.py::test_children_get_no_bytecode_env (both env forms the 12 sites use) and ::test_conftest_sets_no_bytecode_without_outer_env. 0 of 6 wider-scoped fixtures spawn a child (03 step 3, read); a future session fixture that spawns would miss the variable. This is named in 05 as a known limit, not tested.
- Missing inputs: outer PYTHONDONTWRITEBYTECODE absent → tests/test_stale_bytecode.py::test_conftest_sets_no_bytecode_without_outer_env (strips it; fails under M-b1/M-b3/M-b4 although mutants.py's own env sets it, mutants.py L138).
- Missing inputs: stale rewritten pyc in tests/__pycache__ for the wrapper's child → fresh PYTHONPYCACHEPREFIX in the wrapper env (extra research 1). No separate test: test_stale_bytecode case (d) already pins that a fresh prefix ignores in-tree pyc.
- Compound checks: none. No function in scripts/ or ccbot/ changes. The new conftest fixture is one unconditional call, and the new tests have no compound condition under test. So `python3 scripts/conjuncts.py` has no target function (items 114, 125).
- Info rows: none (no probe info rows in 03).
- Guard flags: none (no flag tuple added or changed).
- Mutant ids: x-log-count-all-agents, x-half-i3, x-half-i2 (T2); M-b1, M-b2, M-b3, M-b4 (T4). I2/I3 copy counts from the runner's ROWS line (item 122).

## Expected result
1. T1: the new test passes on the build. By trace, it fails with x-log-count-all-agents: case a gives n = 3 + 2 + 1 = 6 ≥ 4, so it is refused, exit 2, "this would be I3 round 6 of work/999".
2. T2: BASE exit 0 with ids = N + 1. Every row has the same ids (RI-016). All three rows are KILLED, each with test_loop_log_counts_own_agent_only among the failing ids (it passed in BASE):
   - x-log-count-all-agents: both cases are refused;
   - x-half-i3: case b gives I2 n = 6;
   - x-half-i2: case a gives I3 n = 6.
   
   Older tests may also fail on x-log-count-all-agents; that is expected and not needed for the kill. Do not compare with work/130/06's 39.
3. T3: the 107 tests, the 2 new tests and test_probe_guardrails all pass, with and without the outer variable.
4. T4: BASE exit 0, same ids per row. Expected kills (trace, not run):
   - M-b1, M-b3, M-b4: KILLED by test_conftest_sets_no_bytecode_without_outer_env only. The target passes directly because mutants.py's outer env gives the variable =1.
   - M-b2: KILLED by both test_children_get_no_bytecode_env and the wrapper, because `""` overrides the outer 1 and turns bytecode writing back on.
   
   A row that survives is a Deviation, sent back to I1.
5. T6: on the parent, `git status --short --ignored scripts/` shows a `!! scripts/__pycache__/` line. If it does not, write "writer not reproduced; Done line unproven". On the build, there is no scripts/__pycache__ line. Suite seconds are reported for both runs; the extra cost of recompiling the 2865-line check_pipeline.py in importing children is reported, not judged.
6. T7: full-suite pass count = parent + 3 (1 + 2). The only allowed failure is the repo-state test, and only if it already fails on the parent. check_pipeline exits as on the parent, apart from this item's own lines. py_compile is clean.

## Recurring issues checked
- RI-001 (ESCALATED): both rules in the plan have a count: the loop rule (2 of 2 cases, traced) and the spawn census (12 children, re-derived by grep in extra research 2). Each is pinned by a named test (Guardrail tests). No "always" without a count. The one unpinned case (a future session-scoped fixture that spawns) is named as a limit.
- RI-014 (OPEN): nothing depends on clone depth. T6 uses a scratch worktree of a full clone, and T2/T4 use mutants.py's worktree.
- RI-016 (OPEN): T2 and T4 use scripts/mutants.py (sha256 file check, BASE exit 0, same ids, kill = failed id that passed in BASE). N for T2 is measured, not 130's 39.
- RI-017 (OPEN): this file has no HTML comment, so no `<!--` can be left open.
- Also checked: RI-002 (no value defaulted: missing N, missing pyc on the parent and missing outer env each have stated text); RI-006 (no typed totals; ROWS line copied); RI-007 (FULL scope, no step skipped); RI-012 (whole-value asserts: `== (0, "")`, `== "True"`/`"False"`, fullmatch on the summary line); RI-015 (wrapper child gets a fresh prefix; conftest comment keeps "an existing pyc is still read").

Log fields: FIT WITH CHANGES | 3 files planned
