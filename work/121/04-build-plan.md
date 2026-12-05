# 04 Build plan - 121
Fit verdict: FIT WITH CHANGES

Fit check. 121 changes wording and one path pre-check in the `--added` tooling (scripts/check_pipeline.py `ADDED_USAGE`, `added_hits`, `added_report`, module docstring), one template rule line (templates/build-plan.md T-117), and one Self-check line in templates/research-handoff.md. It does not touch the strategy, the ~$3k account rules, ccbot/, config/ or any 001 rule text the person trades by. 03 is Status READY, and check_handoff PASSED (48 rows, 38/9/1). I re-read every symbol on the working tree of daily-fixes/2026-11-28 after 120's build (120/05 is present), on 2026-11-29. Code line numbers are unchanged from 03, because 120 changed only tests and the template: `_ADDED_FLAGS`/`ADDED_USAGE` L1835-1836, `added_hits` L1859, `added_k` L1886, `added_report` L1916 (diff-env loop L1933-1936, ls-tree loop L1948-1955, ref print L1967-1972), module usage line L8, `_git`/`_git_ok` L1625-1651. In tests: the 117 block L6488-6835 (`T117_TEMPLATE_LINE` L6490, `D117` L6498, `U117` L6500, `USAGE117` L6505, `_at117` L6542 deletes only GIT_EXTERNAL_DIFF and GIT_DIFF_OPTS), and 120's block L6838-7011 (`_at120`, `ADDED_FLAG_ROWS`, `test_added_flag_rule_template_line`). `test_git_call_census` (L2509-2526) still sums 56. I2 finds every place by name, not by these numbers. 122 builds after 121 and adds a bullet under `## Guardrail tests` in templates/build-plan.md. 121 edits only the T-117 line under `## Tests and checks`, so the two edits are line-disjoint.

The changes that make this "with changes":
- **C1 (edge R3 missed: empty and outside paths).** `-- ''` and an absolute path outside the repo have no glob trigger, so they get past the step 5 pre-check. Each one then makes `git ls-tree` die: since the 2.16-era change, an empty pathspec is fatal ("empty string is not a valid pathspec", research 1), and a path outside the work tree dies in prefix_path. `_git_ok` turns either die into `git ls-tree failed (exit <n>)`, so the run stops with `not computed`, exit 1, which is the safe side. Nothing pins this today. **Change:** add `test_added_empty_or_outside_path_not_computed` with ids `[empty]` and `[outside]` (Missing inputs). No code change.
- **C2 (Feasibility pin).** The step 5 pre-check is a filter rule, and 03 counts 8 of 8 logged uses passing (args `scripts`, `tests`) and 0 refused repo names, but no test pins either count (i1 1a). **Change:** add `test_added_real_path_args_pass_precheck` with ids `[scripts]` and `[tests]`. Each runs `main(["--added", CALLS, "--", <arg>])` with `_git_ok` faked to give `(None, "no git")` for `branch`, and asserts exactly `ADDED: open-branch check not computed (no git) (item 117)`, exit 1, which shows the pre-check let the arg through. Also add `test_repo_paths_have_no_pathspec_trigger` (`@NO_GIT`): `git ls-files` in REPO gives 0 paths that start with `:` or contain one of `*?[\`.
- **C3 (guard tuple as a constant, T-120 style).** 03 step 6 lists the four pathspec variables inline. **Change:** put them in a module constant `_PATHSPEC_ENV = ("GIT_LITERAL_PATHSPECS", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS", "GIT_ICASE_PATHSPECS")`. Add a table test, `test_added_pathspec_env_table_matches_tuple`, that asserts `set(PATHSPEC_ENV_IDS) == set(cp._PATHSPEC_ENV)` (the test's parametrize list), with no duplicates. This tuple is a refusal list, not a flag that overrides config, so T-120's "config takes effect without the flag" leg does not apply (see Guardrail tests).
- **C4 (test env helper).** The new git-repo tests (7a, C1) must also delete the four pathspec variables, or a runner that sets one would print the step 6 line instead of the result under test. **Change:** add a new helper `_at121(repo, monkeypatch)` that calls `_at117` and then deletes each `_PATHSPEC_ENV` name (`raising=False`). It also needs a pure variant, `_no_env121(monkeypatch)`, which deletes all six variables (the two 117 names plus `_PATHSPEC_ENV`) and does no chdir. `_at117`, `_at120` and the existing 117 tests are not edited (03 step 1). An existing real-repo test on a runner with such a variable set still fails loudly, as 03 step 6 intends.

Recurring issues checked (item 013): RI-001 (ESCALATED), RI-014 (OPEN), and the GUARDED entries this item touches: RI-002, 004, 005, 006, 009, 010, 011, 012, 015. The results are in "Recurring issues check" at the end.

## Extra research (with sources)
1. **Empty pathspec is fatal (C1).** The git patch "pathspec: die on empty strings as pathspec" changes the earlier warning (v2.11.0) into a `die()` in `parse_pathspec`: "empty string is not a valid pathspec. please use . instead if you meant to match all paths". Source: https://lore.kernel.org/all/xmqq60fngvky.fsf@gitster.mtv.corp.google.com/T/ (fetched 2026-11-29). The release notes for 2.16.0 list it (https://code.googlesource.com/git/+/e277ff43d34af1f9f5fbbde92307737f85afaa56/Documentation/RelNotes/2.16.0.txt, search result only, not fetched). ls-tree goes through `parse_pathspec` (03 R1-14), so `-- ''` dies there. The runner's git is 2.43.0 (120/05). The exit number of `die` is not quoted from a source, so the C1 test asserts the prefix `ADDED: not computed (git ls-tree failed (exit ` and exit 1, and I2 pastes the measured line in 05.
2. **Outside path (C1).** I have no fetched source for the "outside repository" die in prefix_path, so it is UNVERIFIED. I2 measures it first: in a `_calls_repo` scratch clone, run `git ls-tree -r --name-only HEAD -- <abs path outside>` and paste the exit code and stderr. A non-zero exit gives the `[outside]` id. Exit 0 with empty stdout gives the existing `matches no file in HEAD` line instead, also exit 1. That changes only the expected line, so 05 records it as a Deviation with the measured output. A k line printed for that path is a LIVE HOLE: I2 stops and sends it back to I1.
3. **Why refuse all four pathspec variables when the pre-check already refuses every trigger.** git.adoc (03 R2-18): with no glob or magic in an accepted path, LITERAL, GLOB and NOGLOB change nothing for that path. Only ICASE changes what a literal path matches, in both ls-tree and diff. Refusing all four errs on the safe side (exit 1, never a wrong k). The cost is a refusal on a runner that sets them, and 03 measured 0 such runners and scripts. So the plan keeps all four. Each one is pinned by its own id (MP-*), and none is claimed to change git's output.
4. **Simpler method considered: one pure helper.** I considered factoring the pre-check into `_path_problem(p)`. I kept it inline as 03 maps it, because 03's mutants (MG-*) and Self-check rows are written against the inline loop, and a helper adds nothing a test needs. No new git call: census stays 56.

## Files to create/change
1. **scripts/check_pipeline.py**
   - Module docstring L8: replace the `--added` usage line with U-117 from 03 step 4, word for word.
   - `ADDED_USAGE`: the new text from 03 step 4, word for word.
   - New constant `_PATHSPEC_ENV` (C3), next to `_ADDED_FLAGS`. Leave `_ADDED_FLAGS` alone.
   - `added_hits` docstring: replace the D-117 sentence with 03 step 3's text, word for word.
   - `added_report`: (i) right after the GIT_EXTERNAL_DIFF / GIT_DIFF_OPTS loop (whose text stays unchanged), add `for var in _PATHSPEC_ENV: if var in os.environ: print(f"ADDED: not computed ({var} set) (item 121)"); return 1`. (ii) Then, before the branch read, `for p in paths: if p.startswith(":") or any(c in p for c in "*?[\\"): print(f"ADDED: not computed (path {p} is a glob or pathspec magic; give literal paths or directories) (item 121)"); return 1`. (iii) In the docstring, `<path>...` becomes `<literal path or directory>...`, and the two new guards join the guard list, each marked `(item 121)`.
   - Nothing else changes. `added_k`, `_added_lines`, the ls-tree loop and the ref print stay as they are.
2. **tests/test_pipeline_check.py**
   - In the 117 block, update only the constants: `T117_TEMPLATE_LINE` = T-117 from 03 step 2, `D117` = 03 step 3, `U117` and `USAGE117` = 03 step 4, each word for word. The test bodies stay the same.
   - A new block after 120's `test_added_flag_rule_template_line`: `# Item 121: T-117 wording, literal-path pre-check, pathspec env refusal.` Contents:
     - `PATHSPEC_ENV_IDS` (the four names) and the helpers `_at121`, `_no_env121` (C4). Also `_raise_git(*a)`, which raises `AssertionError(f"git run: {a}")`.
     - `test_added_glob_or_magic_path_not_computed`, with ids star `*.txt`, qmark `?.txt`, bracket `[ab].txt`, bslash `a\b.txt`, top `:(top)calls.txt`, exclude `:!calls.txt`. It is pure: `_no_env121`, and `cp._git` = `_raise_git`. Each id asserts exit 1 and stdout exactly `ADDED: not computed (path <p> is a glob or pathspec magic; give literal paths or directories) (item 121)\n`.
     - `test_added_glob_after_literal_path_not_computed`: `-- calls.txt '*.txt'` prints the line naming `*.txt`, exits 1, and runs no git.
     - `test_added_pathspec_env_not_computed[<4 ids>]`: pure, `_no_env121`, then setenv `<var>` `1`, `_git` raises. It asserts exit 1 and stdout exactly `ADDED: not computed (<var> set) (item 121)\n`.
     - `test_added_pathspec_env_table_matches_tuple` (C3).
     - `test_added_directory_path_counts` (03 step 7a): `_calls_repo`, then `(repo / "sub").mkdir()`, `_commit117(repo, "main", {"sub/calls.txt": f"{T117}\n"})`, `_git(repo, "branch", "-f", "fix", "main")`, `_commit117(repo, "fix", {"sub/calls.txt": f"{T117}\n{NEW117}\n"})`, `_at121`. `cp.main(["--added", CALLS, "--", "sub"]) == 0`, and stdout lines are exactly `[f"origin/fix: k = 1 (bases {_sha(repo, 'origin/fix~1')[:7]})", f"  origin/fix:sub/calls.txt: {NEW117}"]`.
     - `test_added_confirm_not_computed_line_counts` (03 step 7b), as written in 03 step 7b, with `_no_env121`.
     - `test_added_empty_or_outside_path_not_computed[empty, outside]` (C1, `@NO_GIT`): `_f_ii`, `_at121`. The path is `''` or `str(tmp_path / "outside.txt")` (the file is written first). It asserts exit 1, exactly one stdout line, that line starts with `ADDED: not computed (git ls-tree failed (exit ` and ends with `) (item 117)`, and no `origin/fix:` text. If research 2 measures otherwise, see there.
     - `test_added_real_path_args_pass_precheck[scripts, tests]` (C2).
     - `test_repo_paths_have_no_pathspec_trigger` (C2, `@NO_GIT`, runs `git ls-files -z` in REPO in the test only, so the census is unchanged).
     - `test_research_handoff_rule_vs_fixtures_line` (03 step 8): the R-121 line appears exactly once in templates/research-handoff.md, and its index lies after `## Self-check` and before the next `## ` heading or the `check_handoff output` line.
3. **templates/build-plan.md**: line 7 (the T-117 line, found by its text) is replaced by T-117 from 03 step 2. This is a RULE_PATHS change, so the person's OK is needed in PR review.
4. **templates/research-handoff.md**: R-121 (03 step 8, word for word) goes on its own line right after the "Re-derive every numeric threshold..." line in `## Self-check`, before the table header. This is a RULE_PATHS change, so the person's OK is needed in PR review.

The old T-117 copies in work/115/04, 116/04, 118/04 and 120/04 stay as history. 05 says they predate 121. No ccbot/, config/ or .claude/ file changes.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117).
(The two lines above are the template as it reads before 121. 121 replaces the second one.)

Build order for I2:
1. Pre-measure: `git --version`; `git ls-files | grep -c '[][*?\\]'` and `git ls-files | grep -c '^:'` (0 and 0 expected); `git grep -c PATHSPECS -- ':!work'` (0 expected, before the edit); `env | grep -c PATHSPECS` (0 expected); and the research 2 outside-path ls-tree run plus `git ls-tree -r --name-only HEAD -- ''` in a scratch clone. Paste each into 05.
2. Edit the code, the constants, and the two templates. Before: `grep -c "k = 0 only when every base gives 0" templates/build-plan.md` = 1. After: 0.
3. `pytest tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths"` before and after. Paste pytest's own lines (RI-006). The new ids are listed under Expected result, not as a typed total. Then the full suite, `Suite:` copied whole.
4. Mutants: run each in a scratch worktree with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX per mutant, and paste the `True <pyc dir>` env line (RI-015). Restore by sha256. For each mutant, list the expected failed ids:
   - MT: template L7 back to the old text → `test_added_rule_template_line`.
   - MD: old D-117 in the code → `test_added_docstrings`.
   - MU1: old ADDED_USAGE → `test_added_usage_errors_exit_2`.
   - MU2: old module line → `test_added_docstrings`.
   - MG-star, MG-qmark, MG-bracket, MG-bslash (one trigger char dropped) → the matching id.
   - MG-colon (leading `:` test dropped) → `[top]`, `[exclude]`.
   - MG-first (only `paths[0]` checked) → `test_added_glob_after_literal_path_not_computed`.
   - MG-none (pre-check removed) → all 6 glob ids + after-literal.
   - MG-dir (also refuse a path with no `.`) → `test_added_directory_path_counts`, `test_added_real_path_args_pass_precheck[scripts]`, `[tests]`.
   - MP-literal, MP-glob, MP-noglob, MP-icase (one name dropped from `_PATHSPEC_ENV`) → its own id, plus `test_added_pathspec_env_table_matches_tuple`.
   - MC1 (return 1 when any confirm starts "confirm not computed") → 7b.
   - MC2 (drop `more`) → 7b. No other fixture prints a multi-base ref line (03 R1-10).
   - MR (R-121 removed) → `test_research_handoff_rule_vs_fixtures_line`.
   - ME (pre-check moved after the ls-tree loop) → the 6 glob ids (with `_git` raising they fail by exception; I2 records assert or crash).

   Any extra or missing id is explained in 05 before FIT. Re-run 117's M1, M12, X1 and 120's A-* mutants on the combined head (RI-009).
5. `test_git_call_census` passes unchanged at 56. `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py` where available (RI-008).
6. `python3 scripts/check_handoff.py --all`: exit unchanged. `python3 scripts/check_pipeline.py` on the branch: no new INCOMPLETE beyond 121's pending steps.
7. PR body section "Rule text for your review (item 121)": old and new T-117, D-117, U-117, ADDED_USAGE, the new R-121 line, and 03's Self-check clause table. It also names OQ3 for the person: whether a ref line with `confirm not computed` should mean "keep", which would be a code change outside 121.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1 build order after 120; no edit to `_ADDED_FLAGS`, `_at117`, 120's block | Fit check (120/05 present); Files 2 "new block after 120's"; C4 keeps `_at117` unedited |
| Step 2 T-117 new text + `T117_TEMPLATE_LINE` | Files 3; Files 2 constants; mutant MT; Tests 2 grep count |
| Step 3 D-117 + `D117` | Files 1 `added_hits` docstring; Files 2 constants; mutant MD |
| Step 4 U-117, ADDED_USAGE, `U117`, `USAGE117` | Files 1 module docstring + `ADDED_USAGE`; Files 2 constants; mutants MU1, MU2 |
| Step 5 glob/magic pre-check, 6 ids + after-literal test | Files 1 `added_report` (ii); Files 2 two tests; mutants MG-*, ME |
| Step 5 Feasibility (8 of 8 real uses pass; 0 repo names refused) | C2: `test_added_real_path_args_pass_precheck`, `test_repo_paths_have_no_pathspec_trigger`; Tests 1 pre-measure |
| Step 6 four pathspec env vars refused | Files 1 `_PATHSPEC_ENV` (C3) + `added_report` (i); `test_added_pathspec_env_not_computed`; table test; mutants MP-* |
| Step 6 Feasibility (0 repo files, runner env 0) | Tests 1 pre-measure (`git grep`, `env`) |
| Step 7a directory path counts | Files 2 `test_added_directory_path_counts` (explicit `mkdir`, `_at121`); mutant MG-dir |
| Step 7b confirm-not-computed ref line counts | Files 2 `test_added_confirm_not_computed_line_counts`; mutants MC1, MC2 |
| Step 8 R-121 Self-check line | Files 4; `test_research_handoff_rule_vs_fixtures_line`; mutant MR |
| Step 9 census, suite, py_compile, re-run 117/120 mutants, PR body | Tests 3-7 |
| Decisions OQ1 (old copies stay as history) | Files "old T-117 copies stay"; 05 note |
| Decisions OQ2, OQ3 | Steps 3 and 2 above; OQ3 code question named in PR body (Tests 7) |
| Decisions OQ4 option A, OQ5 moot | Files 1; option B is DROPPED: 03 follow-up for A1, not built |
| Decisions OQ6 (template only, no agent-file change) | Files 4; no .claude/ change |
| 02 AGAINST 3 (env vars refused in 121) | Step 6 row |
| Missing inputs rows 1-2 (glob/magic, env) | Step 5/6 tests |
| Missing inputs row 3 (path matches nothing) | unchanged `test_added_path_matching_nothing_not_computed` still passes |
| Missing inputs row 4 (ls-tree fails) | C1 `test_added_empty_or_outside_path_not_computed` (new absent case) + existing `test_added_branch_read_fails` pattern |
| Missing inputs rows 5-6 (confirm, 117 guards) | 7b; existing 117 tests unchanged |

No rule the person trades by (001) changes, so no 001 text update is needed. The rule texts 121 does change (T-117, R-121) are template lines for agents, and they go to the person in the PR body.

## Guardrail tests
- Feasibility: step 5 pre-check → `test_added_real_path_args_pass_precheck[scripts, tests]` (the 8 logged uses use only these two args) and `test_repo_paths_have_no_pathspec_trigger` (0 refused names). Step 6 → measured 0 by I2 (Tests 1). An existing real-repo test fails loudly if the runner sets one of the variables.
- Missing inputs: glob/magic path → the 6 ids + after-literal. Pathspec env → 4 ids. Empty or outside path → C1 two ids. Path matching nothing → existing 117 test. Confirm not computable → 7b.
- Compound checks: `p.startswith(":") or any(c in p for c in "*?[\\")` in `added_report` → one mutant per disjunct and per char: MG-colon, MG-star, MG-qmark, MG-bracket, MG-bslash, each with its id (assert: the line is missing, then `_git` raises, so the test fails by AssertionError from `_raise_git`; I2 records which). The loop over all paths → MG-first. The order (before any git call) → ME.
- Info rows: 03 Self-check clause table for T-117 → backed by fixtures cc, cc2, the 5 confirm ids, the one-base fixtures, and the new 7b and 7a. If I2 measures a result that contradicts T-117, D-117 or U-117 word for word, that is a Deviation that sends 03 back to R3.
- Guard flags: `_ADDED_FLAGS` is unchanged by 121 (pinned by 120's `test_added_flag_table_matches_tuple`). `_PATHSPEC_ENV` is a refusal tuple: one mutant per entry (MP-*), each killed by its own id, and a table test asserts the ids equal the tuple (C3). The "config takes effect without the flag" leg does not apply: research 3 shows that three of the four names change nothing for an accepted literal path, so they are refused on the safe side, not because a wrong k was measured.

## Expected result
- `added_report` refuses globs, pathspec magic and the four pathspec variables with a named `not computed` line, exit 1, before any git call. Literal files and directories (`scripts`, `tests`, `sub`) work as before. The empty and outside paths stop at ls-tree with `not computed`.
- T-117, D-117, U-117 and ADDED_USAGE match the tested behaviour: the cc clause holds, and the confirm-not-computed line counts with its k. templates/research-handoff.md has the R-121 clause-vs-fixture line.
- New test ids: `test_added_glob_or_magic_path_not_computed[star, qmark, bracket, bslash, top, exclude]`, `test_added_glob_after_literal_path_not_computed`, `test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS, GIT_GLOB_PATHSPECS, GIT_NOGLOB_PATHSPECS, GIT_ICASE_PATHSPECS]`, `test_added_pathspec_env_table_matches_tuple`, `test_added_directory_path_counts`, `test_added_confirm_not_computed_line_counts`, `test_added_empty_or_outside_path_not_computed[empty, outside]`, `test_added_real_path_args_pass_precheck[scripts, tests]`, `test_repo_paths_have_no_pathspec_trigger`, `test_research_handoff_rule_vs_fixtures_line`. All pass. The existing 117 and 120 tests pass unchanged, with only the constants updated. I2 reports the counts from pytest's printed line.
- Census 56. No ccbot/ or strategy effect.

## Recurring issues check
- RI-001 (ESCALATED): the one new filter (step 5) has a dated count in 03, and C2 adds a test that pins it. Step 6's count is measured by I2. No "always" claim is made without a count.
- RI-014 (OPEN): no new git call. The new checks are pure Python, so a failed git read cannot become "none".
- RI-002 (GUARDED): every new path (glob, env, empty, outside) ends in `not computed`, exit 1, never k = 0. The confirm-not-computed k line is labelled, and T-117 now states it.
- RI-004/005: each fixture string hits one trigger (03 Self-check). The 7a and 7b expected lines are rebuilt from the f-strings at L1967-1971.
- RI-006: ids are listed and counts come from pytest's printed line, never a typed total.
- RI-009: builds after 120 (05 present) and before 122, with line-disjoint template edits.
- RI-010: every new or changed text has a pin test and a mutant (MT, MD, MU1, MU2, MR).
- RI-011: T-117's multi-base clauses are checked against cc and cc2. Code unchanged.
- RI-012: the pre-check tests characters of the argument, not error text.
- RI-015: mutant env as Tests 4.

Log fields: FIT WITH CHANGES | 4 files planned
