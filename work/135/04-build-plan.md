# 04 Build plan - 135
Fit verdict: FIT WITH CHANGES

Fit check (I1, 2026-11-30, checkout daily-fixes/2026-11-30). Test-only, one file (tests/test_pipeline_check.py). No ccbot/, config/, broker, order or strategy path, so the ~$3k account and the 001 rules are untouched. No 001 rule the person follows changes (no slack, tolerance or cap), so no rule text update or request is needed. No conflict with built code. I re-read the code 03 cites and it matches:
- scripts/check_pipeline.py L2217-2220: the diff env loop is a presence test.
- L2198-2265: 13 `print` calls in `added_report`.
- L2660-2661: `main` dispatches `--added` before anything else.
- tests L7345-7354: the `"x"` fixture.
- tests L7479-7499: `test_added_docstrings`.
- tests L7699-7706: `_no_env121`, `_raise_git`.
- tests L7747-7758: 127's `any_value` test.

scripts/mutants.py and scripts/conjuncts.py are on this branch (Glob, 2026-11-30), so step 5's "if on this branch" holds.

Changes to 03:
- C1 (i1 step 1a, RI-001): 03 filters the prints with `startswith("ADDED:")`. The count it selects (9 of 13) is dated in 03, but only the `not computed` subset (8) is pinned. Add `assert len(added) == 9, added`. Mutant M-2251-prefix (L2251 loses `"ADDED: "`) then fails `test_added_docstrings` as well as `test_added_no_open_branches`. Upkeep is the same as `len(guards) == 8`. I2 measures 9 before writing it, as for 8. The docstring addition becomes "every `ADDED:` line it prints (9 today) ends in `(item 117)` or `(item 121)`, and 8 of them are `not computed` guards, tagged or not (item 135)."
- C2 (template, compound checks): the clause this item pins is the `if var in os.environ` test at L2218. I2 pastes the conjuncts output for that window (see Guardrail tests). The D-* rows are hand rows.
- C3 (edge R3 missed, residual only, no build): on Windows, setting a variable to `""` may remove it (see Extra research 1). There the `[ext-empty]`/`[opts-empty]` ids would hit the unset path. The `_raise_git` stub raises, so the test fails closed and can never pass falsely. The project runs on Linux. This is recorded as residual R-7, with no skip marker (127's `empty` id has the same shape).

## Extra research (with sources)
1. Empty env values by platform. On Windows CRT `_putenv`, "You can remove a variable from the environment by specifying an empty value_string" (V. Stinner quoting Microsoft, bpo-39413, https://mail.python.org/pipermail/python-bugs-list/2020-January/430721.html; issue https://github.com/python/cpython/issues/83594). So a `""` value is a POSIX-only meaning of "set". The repo's runner is Linux, and git's `getenv` there returns `""` for a set-empty variable (03 F20). Effect: residual R-7 (C3). The test fails closed on such a platform.
2. pytest `MonkeyPatch.setenv(name, value, prepend=None)`: "Set environment variable `name` to `value`". `delenv(name, raising=True)`: "Raises `KeyError` if it does not exist, unless `raising` is set to False" (https://docs.pytest.org/en/stable/reference/reference.html). Setting `""` is a plain set. `_no_env121` already uses `raising=False`, so the new test needs no extra cleanup. monkeypatch restores both the env and `cp._git` at teardown.
3. Implicit concatenation (03 F17, https://docs.python.org/3/reference/expressions.html 6.2.3.2). The test joins every `str` Constant part of the first argument in order. Its result is the same whether CPython merges the trailing `" (item 121)"` into the last Constant or keeps it as a separate value, so the L2227-2228 text ends `(item 121)` either way. I2 still prints the 9 texts before writing the asserts (03 step 2).
4. Simpler method considered and rejected: build the expected strings from `cp` at runtime instead of walking the AST. That only covers paths a fixture reaches. MNEW-untagged (a new guard with no fixture) would survive, so the AST walk stays.

## Files to create/change
1. tests/test_pipeline_check.py (the only file; no scripts/ edit; 03 step 1)
   - `test_added_docstrings` (L7479-7499), changed in place:
     - In the loop, also append each joined `text` to `texts = []`.
     - After the loop:
       ```
       added = [t for t in texts if t.startswith("ADDED:")]
       guards = [t for t in added if "not computed" in t]
       assert len(added) == 9, added          # C1
       assert len(guards) == 8, guards
       assert all(t.endswith(("(item 117)", "(item 121)")) for t in added), added
       ```
     - Keep the two existing `items` asserts.
     - Add the docstring sentence in C1.
   - New `test_added_diff_env_any_value_not_computed`, right after `test_added_pathspec_env_any_value_not_computed` (L7758), under `# Item 135: "any value" pin for the 117 diff env loop (RI-012, A1 127 F-2).` Body and docstring exactly as 03 step 3:
     - parametrize `("var, value")` over the 4 pairs, ids `ext-zero`, `ext-empty`, `opts-zero`, `opts-empty`
     - no `@NO_GIT`
     - `_no_env121`, `setenv(var, value)`, `_git` -> `_raise_git`
     - `main([...]) == 1`, exact line `f"ADDED: not computed ({var} set) (item 117)\n"`
     - The docstring makes no claim about how git parses either variable.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Not applicable here: this item adds no caller, key or rule on another branch.

I2 runs these in order and pastes each output as printed:
1. Measure first (RI-001). Print `added` and `guards` on the shipped code with the test's own walk: expect 9 and 8, and the L2227-2228 text ending `(item 121)`. Only then write the 9 and the 8.
2. Runner env: `env | grep -c -e GIT_EXTERNAL_DIFF -e GIT_DIFF_OPTS` (expect 0; grep exits 1 on 0, which is fine).
3. Live re-measure of the new docstring's citation (outside any test), on the runner's git:
   ```
   git --version
   git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 HEAD~5 HEAD -- scripts tests | sha256sum
   ```
   Run the diff 5 times: both vars unset, then each var set to `""` and to `"0"`. Expect 5 equal hashes and non-empty output. If the hashes differ, that is a Deviation: the docstring sentence goes back to R3.
4. Selection count: `-k "test_added_ or census or research_handoff or repo_paths"`, collected before and after the build. Copy both from pytest's lines (after = before + 4). Never type a total.
5. Full suite, pytest line as printed. Then `python3.11 -m py_compile tests/test_pipeline_check.py` (RI-008).
6. `git diff <base>..<build> --stat` names only tests/test_pipeline_check.py. `test_git_call_census` passes unchanged.
7. Mutant table with scripts/mutants.py:
   - sha256 vs build, a BASE row with exit 0, the same ids per row (RI-016).
   - PYTHONDONTWRITEBYTECODE=1, a fresh PYTHONPYCACHEPREFIX, and the `True <pyc dir>` env line per run (RI-015).
   - Rows: see Mutant ids. Each row's failed ids must include the ids named for it. Extra failed ids are listed, never dropped.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Request (a): every `ADDED:` + `not computed` print ends `(item 117)`/`(item 121)` | Files 1, `all(...)` over `added` (a superset of the request's filter, 03 decision "take 02 FOR 1") |
| Request (b): `0` and `""` ids for GIT_EXTERNAL_DIFF and GIT_DIFF_OPTS | Files 1, new test, 4 ids |
| Decision (a) filter: all 9 `ADDED:` prints | Files 1 `added`; count pinned by C1 `len(added) == 9` |
| Decision (a) count: `len(guards) == 8`, measured first | Files 1; Tests and checks 1 |
| Decision (a) blind spots not built (R-1 to R-4) | DROPPED: residuals by 03 decision; listed in Expected result for A1 |
| Decision (b) Option 1, one parametrize, 4 explicit ids | Files 1, new test |
| Decision (b) docstring: repo evidence only, no git-parsing claim | Files 1, new test docstring as 03 step 3; Tests and checks 3 |
| Alternative for the person (read the value the way git does; drop the GIT_EXTERNAL_DIFF guard) | DROPPED: a rule change needing its own item and the person's choice (03); this item pins today's presence rule. Residual R-6 |
| Map step 1: base = head of daily-fixes/2026-11-30; test-only; placement | Files 1; Tests and checks 6 |
| Map step 2: test (a), I2 prints the texts first, mutants MNEW-untagged, MNEW-items, MNEW-reworded, M-2251, M-prefix | Files 1; Tests and checks 1, 7; Mutant ids |
| Map step 3: test (b), D-nonempty, D-notx, D-notzero, D-var, live 5-hash re-measure | Files 1; Tests and checks 2, 3, 7 |
| Map step 4: ids before + 4, from pytest | Tests and checks 4 |
| Map step 5: suite, py_compile, mutants.py, RI-015 env, 127's MNEW-130 and A-nonempty re-run | Tests and checks 5, 7 |
| Missing inputs row 1: diff env var unset -> loop goes on; set to any value -> refused | Set: new test plus the `"x"` fixture. Unset: Guardrail tests, Missing inputs |
| Missing inputs row 2: non-literal print argument not selected | DROPPED: residual R-1/R-2/R-4 by 03; L2214 is the stderr usage line |
| Missing inputs row 3: `added_report` renamed or split -> `len(func) == 1` fails | Kept as is (existing assert, unchanged) |
| Residuals R-1 to R-6 | DROPPED: not built by 03; carried to Expected result. R-7 added (C3) |
| Self-check rows 1-12 | Each maps to Tests and checks 1/3/7 and Mutant ids; rows 8-12 are docstring clauses pinned by the new asserts or the live re-measure |

## Guardrail tests
- Feasibility: `startswith("ADDED:")` filter, 9 of 13 prints (R3 read 2026-11-30; I2 re-measures) → `test_added_docstrings` `len(added) == 9` (C1).
- Feasibility: `not computed` subset, 8 of 13 → `test_added_docstrings` `len(guards) == 8`.
- Feasibility: diff env pairs refused, 4 of 4 (03 Self-check row 4) → `test_added_diff_env_any_value_not_computed[ext-zero, ext-empty, opts-zero, opts-empty]`.
- Missing inputs: GIT_EXTERNAL_DIFF / GIT_DIFF_OPTS absent → `test_added_glob_or_magic_path_not_computed[*]` and `test_added_pathspec_env_not_computed[*]`. Both run with `_no_env121` (both diff vars unset) and reach later lines, so the unset path is pinned. A mutant that refuses when the variable is unset fails them. Set to `"x"`/`"0"`/`""` → `test_added_diff_env_not_computed[*]` and the new test.
- Missing inputs: non-literal print text → not selected, by design (residuals R-1/R-2/R-4). Not a pass.
- Compound checks: scripts/check_pipeline.py::added_report lines 2217-2220. I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py scripts/check_pipeline.py added_report --lines 2217-2220 and of the same command with --check 05. Each printed key gets one mutant row (first cell = the key, e.g. the `in` Compare key), each with the fixture it fails (`test_added_diff_env_not_computed[*]` or the new test), or a column-0 equivalent: <key> <reason>. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>":
  - the `print` Call: its text is pinned by exact-output asserts
  - the int Constant in `return 1`: pinned by `== 1`

  The D-* rows below are hand rows: value-reading rewrites that conjuncts does not list (items 114, 125).
- Info rows: Tests and checks 3 (5 hashes) → the new test's docstring citation "same diff as unset on git 2.43.0". A mismatch is a Deviation and sends 03 back to R3 (item 119).
- Guard flags: none. No `_ADDED_FLAGS` or other tuple changes (item 120).
- Mutant ids: BASE, MNEW-untagged, MNEW-items, MNEW-reworded, M-2251, M-2251-prefix, M-prefix, D-nonempty, D-notx, D-notzero, D-var, MNEW-130, A-nonempty, plus the conjuncts key rows. Expected failures:
  - MNEW-untagged, MNEW-items, MNEW-reworded → `test_added_docstrings`
  - M-2251 → `test_added_docstrings`, `test_added_no_open_branches`
  - M-2251-prefix → `test_added_docstrings` (`len(added)`), `test_added_no_open_branches`
  - M-prefix → `test_added_docstrings` (`len(guards)`), plus the shallow exact-output test if selected
  - D-nonempty → `[ext-empty]`, `[opts-empty]`
  - D-notx → all 4 new ids
  - D-notzero → `[ext-zero]`, `[opts-zero]`
  - D-var → `[opts-empty]`
  - MNEW-130, A-nonempty → as in 127

  I2/I3 copy the count from the runner's ROWS line (item 122).

## Expected result
- `test_added_docstrings` passes on the shipped code with the 3 new asserts. The new test's 4 ids pass. Suite green, pytest line as printed. py_compile clean on 3.11. Diff stat: tests/test_pipeline_check.py only.
- The selection grows by exactly 4 ids (pytest's numbers).
- Done (request): MNEW-untagged, MNEW-items, D-nonempty and D-notx are KILLED by named tests. MNEW-reworded, M-2251, M-2251-prefix, M-prefix, D-notzero and D-var are also KILLED. BASE exits 0.
- Live re-measure: 5 equal non-empty hashes on the runner's git (version pasted).
- Residuals carried to A1 (not fixed):
  - R-1: `print(msg)` guard
  - R-2: t-string guard (3.14)
  - R-3: `sys.stdout.write`/`logging` guard
  - R-4: f-string starting with a field
  - R-5: the docstring's guard list names no clause for L2244
  - R-6: over-refusal of both diff vars (the person's choice)
  - R-7 (new, C3): on Windows an empty value may unset the variable, so the `empty` ids (135 and 127) fail closed there; the Linux runner only

Recurring issues checked (logs/recurring-issues.md read first, 2026-11-30):
- RI-001 (ESCALATED): every filter count (9, 8, 4 of 4) is dated in 03 and re-measured by I2 before it is written. C1 pins the 9 the plan relied on unpinned.
- RI-014 (OPEN): the new ids stub git (`_raise_git`) and do not depend on clone depth. The live hash check is outside any test. The 5-commit `HEAD~5` needs depth ≥ 6: if it fails, I2 reports not run and does not substitute.
- RI-016 (OPEN): Tests and checks 7 requires sha256 vs build, a BASE row with exit 0 and the same ids per row, via scripts/mutants.py.
- RI-017 (OPEN): this file has no HTML comment. Nothing is planned in templates or logs.

GUARDED entries also checked:
- RI-002: nothing is defaulted; an unreadable print text is a named residual.
- RI-012: both edges are pinned.
- RI-015: the env line is required per run.
- RI-006, RI-010: no typed totals; counts come from pytest and the ROWS line.
- RI-008: py_compile.

Not touched: RI-003, RI-004, RI-005, RI-007, RI-009, RI-011, RI-013.

Log fields: FIT WITH CHANGES | 1 files planned
