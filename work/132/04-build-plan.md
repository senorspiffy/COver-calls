# 04 Build plan - 132
Fit verdict: FIT WITH CHANGES

Read on branch daily-fixes/2026-11-30 (rules branch; .claude/agents/i1-reviewer.md read there, with the item 118 sentence). Inputs: work/132/request.md, 01, 02, 03 (Status: READY, check_handoff PASS 2026-11-30 23:33 UTC). I1 has no shell: every expected line below is derived from the code at this checkout (Read/Grep), not run. I2 measures, and the measured line wins.

Fit check:
- Account / strategy: no effect. This is tooling only. Nothing under ccbot/, config/, broker or order paths changes, and no rule the person follows changes. The ~$3k account and the 001 strategy rules do not apply.
- Existing code: only tests/test_mutants.py changes (two new cases and one docstring clause). scripts/mutants.py is unchanged. The new cases reuse `_fixture`, `_isolate`, `_hook`, `_head`, `_base`, `_expect` and `monkeypatch.setitem(FILES, ...)` as they are (L46-127, L168, L188). pyproject.toml stays out of the shared FILES, so C7 (124 04 L13) and every other case's `_head` are unchanged. I found no other test that reads the "no pyproject" docstring clause. Grep over tests/ for `no pyproject|on purpose` finds test_mutants.py L4 and test_probe_guardrails.py L46, and that one is a different file's own docstring.
- Conflicts: none. RI-016's guardrail (124, PR #43) is not merged yet. This item only adds tests against it on the same rules branch.
- Change (C1, why WITH CHANGES): the template's Compound checks line applies to the two lines this item pins, mutants.py L242 (`_row_verdict`) and L120 (`_probed_files`). 03 has no rows for the lister keys of those lines. I add four mutant rows, one per derived key (cmp-eq, cmp-lt, cmp-gt at L242 and cmp-notin at L120), to I2's single mutant run in map step 5, and I add the conjuncts.py duty. The derivation (below) says each one is killed: cmp-lt by g2 alone, which strengthens the case for g2; cmp-gt by (g) and g2. This does not change 03's code plan.
- Change (C2): 03 step 6 says "no new failure beyond the ones already present on the branch before the build". I keep that, but I2 must list the parent-commit failures by test id, from a run at the parent sha, before the build. The same id set must fail after the build, never fewer typed by hand (RI-006).

## Extra research (with sources)
1. **Porcelain v1 line shape for the a5 inner output (information only).** git-status docs: the short format, which "also describes the porcelain format", prints `<xy> <path>`, and the row `[ MTARC] | M | work tree changed since index` covers X = space, Y = M. So under a5 the inner runner's fifth line would be `DIRTY:  M pyproject.toml` (two spaces). That matches 01/03. It stays unasserted (03 Missing inputs, last row). d2 asserts only that no line starts with `DIRTY`. Source: https://git-scm.com/docs/git-status (fetched 2026-11-30).
2. **A hook-free way to make pyproject.toml stale: considered, not adopted.** gitattributes: `eol=crlf` "converts the file's line endings in the working directory to CRLF when the file is checked out", and `$GIT_DIR/info/attributes` "has the highest precedence". So `pyproject.toml text eol=crlf` in .git/info/attributes would make the worktree bytes differ from the blob with no /bin/sh dependency (02 AGAINST 2). I do not adopt it, for two reasons. The resulting `git status` state under a5 is unmeasured: renormalization may show the file clean, so a5 would run pytest inside the fixture, which is a different and slower failure shape. And the hook shape is already measured twice: case (d), and A1's probe q5 (logs/audit/2026-11-30-124.md L97-98). If the d2 hook ever fails on a host, 05 names this as the fallback. Source: https://git-scm.com/docs/gitattributes (fetched 2026-11-30).
3. **Lister keys for the two pinned lines (edge case R3 did not cover).** These are derived from scripts/conjuncts.py rules b, c5, c6, c7 and f (L14-28, L45-47, L86-88), not run:
   - `_row_verdict` (def L230), `--lines 242-242`. The line `if set(results) != set(base):` has one Compare NotEq. Its operands are calls, not str constants, so T1 gives ops eq, lt, gt and the keys `_row_verdict/cmp@+12.1:eq`, `:lt`, `:gt`. The If test is itself a Compare, so it gets no `test` key. Expected: NOT LISTED other-call 2 (the two `set(...)` calls), CONJUNCTS 3.
   - `_probed_files` (def L98), `--lines 120-120`. The comprehension `if PurePosixPath(ln).name in ("conftest.py", "pyproject.toml")` is one Compare In, so op not-in gives the key `_probed_files/cmp@+22.1:not-in`. It is already keyed, so there is no `test` key. Expected: other-call 3 (`files.update`, `ls.stdout.splitlines`, `PurePosixPath`), CONJUNCTS 1.
   - Derived outcomes on the fixture cases: eq makes every same-set row IDS CHANGED (-0 +0), so (a) and many others fail. lt (`<`, proper subset): (g) still gives IDS CHANGED, but g2 (not a subset) falls through to SURVIVED, exit 0, so only g2 fails. gt (`>`): (g) and g2 both fall through to SURVIVED, so both fail. not-in: every non-conftest/pyproject file in the fixture (pkg/__init__.py, tests/test_red.py, tests/test_slow.py, ...) becomes probed, every `_head` gains FILE lines, and most cases fail.
   - a1 and a5 are operand mutants. They are not lister ops, so they stay as hand rows.

## Files to create/change
1. **tests/test_mutants.py** (the only file changed):
   - L3-4 module docstring (03 step 3): "no pyproject, no .gitignore, on purpose" becomes "no pyproject (except case d2, which adds one through monkeypatch.setitem), no .gitignore, on purpose". No behaviour change.
   - New `test_g2_same_count_other_ids_is_ids_changed(tmp_path, capsys)`, `@NO_GIT`, placed right after `test_g_changed_id_set_is_never_killed` (03 step 1, word for word). `root = _fixture(tmp_path)`. One row, `_row("g2", "def test_g():", "def test_g2():", file="tests/test_mod.py")`, default PATHS.
     `_expect(lines, _head(root, ("tests/test_mod.py", "tests/test_tab.py")) + [SELECT] + _base(root) + [rf"g2 IDS CHANGED \(-1 \+1\) \| 0 failed of 6 ids \| ENV True {P}", re.escape("MISSING tests.test_mod::test_g"), re.escape("EXTRA tests.test_mod::test_g2"), f"RESTORED tests/test_mod\\.py sha256 {HEX}{{12}}", "ROWS 1"])`, then `assert code == 1`.
     Docstring: "same count, other ids: the set compare, not the count, gives IDS CHANGED (A1 row a1, item 132)".
   - New `test_d2_stale_pyproject_stops_before_base(tmp_path, capsys, monkeypatch)`, `@NO_GIT`, placed right after `test_d_stale_test_file_stops_before_base` (03 step 2, word for word). The order matters:
     1. `monkeypatch.setitem(FILES, "pyproject.toml", '[project]\nname = "fx132"\n')`
     2. `_isolate(tmp_path, monkeypatch)`
     3. `root = _fixture(tmp_path)`
     4. `_hook(root, 'echo "# stale" >> pyproject.toml\n')`
     5. Run with row `_row("k1", "return 1", "return 2")`, default PATHS.

     Then `s = _sha(root)[:12]`; `head = _head(root, ("pkg/mod.py", "pyproject.toml", "tests/test_mod.py", "tests/test_tab.py"))`; `head[2] = rf"STALE: pyproject\.toml sha256 {HEX}{{12}} != {s}:pyproject\.toml {HEX}{{12}} " r"\(check core\.autocrlf and filter config\)"`; `_expect(lines, head[:-1])`; `assert code == 2`.
     Guards: `assert sum(ln.startswith("STALE: pyproject.toml ") for ln in lines) == 1, lines` and `assert not any(ln.startswith(("DIRTY", "BASE", "CLEAN")) for ln in lines), lines`.
     Docstring: "a tracked pyproject.toml (probed by name, mutants.py L120) made stale by a post-checkout hook stops before BASE (A1 row a5, item 132)".
   - Nothing else changes. FILES, PATHS and the helpers stay as they are, and pyproject.toml never enters the shared FILES.
2. scripts/mutants.py: **not changed**. Rows are applied only inside the runner's worktree.

## Tests and checks
RULES BRANCH: this checkout is a rules branch. To see the rule files it and its unmerged base change, I2 runs `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` (never switching to origin/main, item 113). No check here depends on another branch adding something, so no `--added` count is needed.

I2, in order. Every pytest/mutants run has PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and I2 pastes the env-check `True <pyc dir>` line (RI-015 Watch).
1. Before editing, at the parent sha: `python3 -m pytest -q` (the full suite). Record the failing ids by name, if any (C2).
2. After editing, unmutated: `python3 -m pytest -q tests/test_mutants.py -k "test_g2 or test_d2" --durations=0`. Expected `2 passed`, with both durations reported (02 AGAINST 2). Then `python3 -m pytest -q tests/test_mutants.py`, with the passed/skipped split copied as printed. Derived: 65 ids (03 S7).
3. Commit tests/test_mutants.py together with 05 (MB_AGENT sentence). Then, at that sha: `python3 scripts/mutants.py --ref <sha> --rows <scratch>/rows.json --paths tests/test_mutants.py --scratch <scratch>/runs`. One run, with the rows in "Mutant ids" below. Paste the whole output in one fence with its ROWS line, and put a `Mutant base: <n> ids at <sha12>` line, copied from the fenced `BASE exit 0` line, directly above `Mutant rows:` (MUTANT_BASE_FROM = 131 applies to 132). Rows file anchors, each with count 1 in scripts/mutants.py by Grep at this checkout:
   - a1: `if set(results) != set(base):` becomes `if len(results) != len(base):`
   - a5: `("conftest.py", "pyproject.toml")` becomes `("conftest.py",)`
   - a1m: `if set(results) != set(base):` becomes `if set(base) - set(results):` (information only)
   - c-eq: `if set(results) != set(base):` becomes `if set(results) == set(base):`
   - c-lt: same anchor, becomes `if set(results) < set(base):`
   - c-gt: same anchor, becomes `if set(results) > set(base):`
   - c-notin: `.name in ("conftest.py", "pyproject.toml")` becomes `.name not in ("conftest.py", "pyproject.toml")`
4. Lister (item 125): `python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --lines 242-242` and `python3 scripts/conjuncts.py scripts/mutants.py _probed_files --lines 120-120`, each pasted whole and fenced, then each again with `--check work/132/05-build-report.md`, which must exit 0. If a printed key differs from Extra research 3, the printed key wins and gets its own row. That is an I1 derivation miss and goes in 05, not back to R3.
5. `python3 -m pytest -q` (the full suite) at the build sha. The failing ids must equal step 1's set. Then `python3 scripts/check_pipeline.py`: no `UNTRACKED CHANGE` for this item's commit.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map step 1: test g2 (row, head, 12 lines, exit 1, docstring) | Files 1, `test_g2_same_count_other_ids_is_ids_changed`; Tests 2 |
| Map step 2: test d2 (setitem, `_isolate`, `_hook`, 4-file head, STALE at index 2, `head[:-1]`, exit 2, two guards, never in shared FILES) | Files 1, `test_d2_stale_pyproject_stops_before_base`; Tests 2 |
| Map step 3: module docstring L3-4 names d2 | Files 1, docstring line |
| Map step 4: unmutated runs, env line, durations, whole-file count copied | Tests 2 |
| Map step 5: mutant run a1, a5, a1m at the build+05 sha; whole output; Mutant base line | Tests 3 (plus C1 rows c-eq, c-lt, c-gt, c-notin) |
| Map step 6: full suite and check_pipeline | Tests 1 and 5 (C2: parent failures listed by id) |
| Fact-check correction "01 Numbers d2 under a5" (kill at index 2, not by length) | Files 1: d2 keeps the full `_expect(lines, head[:-1])`. Nothing is replaced by a length or exit-only check |
| Fact-check correction "01 X5 inference" (keep pyproject.toml out of the shared FILES because every `_head` would change) | Files 1: setitem in d2 only |
| Fact-check correction "63 + 2 = 65" (counted; BASE line authoritative) | Tests 2/3: n copied from the printed BASE line, never typed |
| Missing inputs: git on PATH (`NO_GIT`), hook prerequisites, inherited git config, outer counts, a5 DIRTY text | Guardrail tests, Missing inputs |
| Self-check S1-S9, rule-text R1-R4 | Expected result (derived counts restated, not re-typed as test assertions beyond 03's) |
| Person-facing rule (001 slack/tolerance/cap) | DROPPED: none touched (tooling only) |

## Guardrail tests
- Feasibility: anchor `def test_g():` occurs once in FILES["tests/test_mod.py"] (L33; 03 S9) → `test_g2_same_count_other_ids_is_ids_changed` (an ANCHOR MISSING line would fail its `_expect`). Probed-file count 4 for d2 (03 step 2 Feasibility, S5) → `test_d2_stale_pyproject_stops_before_base`'s 4-file `_head`. Runner anchors (count 1 each, Grep at this checkout, L120 and L242) → Tests 3. A count other than 1 shows as `ANCHOR MISSING (count n)` in the pasted output.
- Missing inputs:
  - git absent → both new cases skip (`NO_GIT`). The runner's own absent-git case is already pinned by `test_o_setup_refusals[git]` (`SETUP: git not found`). A skipped g2/d2 is not a kill, so the item is not done (03).
  - pyproject.toml / conftest.py absent from the commit (the normal fixture) → `test_a_killed_and_survived_exit_0`'s exact 3-file `_head` (no extra FILE line). Unchanged and still green.
  - Hook not run (/bin/sh, executable bit, inherited `GIT_CONFIG_PARAMETERS` or repo hooksPath) → d2 fails loudly with FILE/CLEAN/BASE lines. No skip is added (02 AGAINST 2). 05 quotes the output and names Extra research 2 as the fallback.
  - Outer BASE n / skipped count → copied from the fenced BASE line, never defaulted (RI-002).
- Compound checks: `scripts/mutants.py::_row_verdict --lines 242-242` and `scripts/mutants.py::_probed_files --lines 120-120` → I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py <file> <function> --lines A-B` and of the same command with `--check work/132/05-build-report.md`. Each printed key gets one mutant row, with the key in the first cell and the runner id plus the fixture it fails in later cells, or a column-0 `equivalent: <key> <reason>`. Expected keys and rows:
  - `_row_verdict/cmp@+12.1:eq` → c-eq (fails test_a and others)
  - `_row_verdict/cmp@+12.1:lt` → c-lt (fails test_g2 only)
  - `_row_verdict/cmp@+12.1:gt` → c-gt (fails test_g and test_g2)
  - `_probed_files/cmp@+22.1:not-in` → c-notin (fails test_a and most head-asserting cases)

  NOT LISTED: other-call is 2 and 3 in the two windows. These are `set(...)`, `files.update`, `splitlines` and `PurePosixPath`. They get hand rows a1 (the `set` operands become `len`) and a5 (the tuple operand). Otherwise it is "none: <reason>" per call, written in 05.
- Info rows: a1m (the missing-only set compare) → 02 AGAINST 3 / 03 step 5 "expected SURVIVED". If it survives, 05 names a follow-up for a "+1 -0" case, and that does not block 132. If it is KILLED, that contradicts 03's step 5 text "a1m expected SURVIVED", which is a Deviation back to R3 (item 119). The a5 inner DIRTY text is not observable from the outer run, so it is not an info row.
- Guard flags: none (no flag tuple added or changed).
- Mutant ids: a1, a5, a1m, c-eq, c-lt, c-gt, c-notin. The count comes from the runner's ROWS line.

## Expected result
- tests/test_mutants.py has two new cases and one amended docstring clause. scripts/mutants.py is byte-identical.
- Unmutated: `-k "test_g2 or test_d2"` gives `2 passed`. The whole file gives 65 ids (derived; the printed split wins), and nothing that passed before fails.
- Mutant run at the build+05 sha, exit 0, with `ROWS` equal to the number of ids listed above. Derived:
  - a1 KILLED, with `FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed` (1 failed of 65)
  - a5 KILLED, with `FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base` (1 failed of 65)
  - a1m SURVIVED (information only)
  - c-eq KILLED (several)
  - c-lt KILLED with g2 only
  - c-gt KILLED with test_g and g2
  - c-notin KILLED (several)

  Any ERROR or IDS CHANGED row makes the run exit 1 and must be explained in 05 before 06.
- Both conjuncts `--check` runs exit 0.
- Full suite: same failing-id set as the parent sha. check_pipeline: no UNTRACKED CHANGE for 132.
- The request's "Done looks like" holds: a1 and a5 are killed by named tests (g2, d2).

Recurring issues checked (open or ESCALATED in logs/recurring-issues.md):
- RI-001 (ESCALATED): every count here is computed. The anchor counts come from Grep. The probed files (4) and ids (65) come from 03 S5/S7. The lister keys are derived from conjuncts.py's rules and measured by I2. No window or filter is asserted as "always found".
- RI-014 (OPEN): the new cases build their own fixture repos, and the outer run uses a worktree of a committed sha. There is no clone-depth dependence.
- RI-016 (OPEN): one shared-runner run at the build+05 sha, with BASE exit 0, the same ids per row, and the `Mutant base:` line copied from BASE.

Also checked these GUARDED entries that touch this item: RI-002 (n and skips copied, never defaulted), RI-006 (ids only, no typed totals), RI-007 (code committed with 05), RI-010 (lister duty for the pinned lines, C1), RI-012 (whole-line fullmatch and prefix checks only), RI-015 (env line in each run).

Log fields: FIT WITH CHANGES | 1 files planned
