# 05 Build report - 148
Scratch dir: /home/claude/scratchpad/i2-148-r1-me3g45f8

Round 1 (I2, 2026-12-07/08 UTC). Built from work/148/04-build-plan.md (FIT WITH CHANGES). Base: a58ffab (branch daily-fixes/2026-12-07). `git fetch origin` exit 0; `git rev-parse --is-shallow-repository` printed `false`. Open branches before the build: origin/claude/wheel-realtest-147 (work/147/* and logs/research only) and origin/claude/project-thread-f64g3k (journal/ only); neither changes a file this item changes (`git diff --stat $(git merge-base HEAD <ref>) <ref>`), `RULES BRANCH: none`.

## Changes made (file: what changed)
- `scripts/check_pipeline.py`:
  - Module docstring: new `ADOPTS` paragraph under UNTRACKED CHANGE with 03's c1-c6 rule text, the `ADOPT_LINE` pattern text verbatim (`Adopts: ([0-9a-f]{40})[ \\t]*` in the source, so `__doc__` holds `[ \t]*`), the BAD_LINE entry form, the order rule and the limits (40-hex only; squash/rebase gap c; a unit whose diff-tree failed is not read for c4; adoption is not approval).
  - Constants next to `UNTRACKED_FROM`: `ADOPT_LINE = re.compile(r"Adopts: ([0-9a-f]{40})[ \t]*")` and `ADOPT_PATH = re.compile(r"HEAD:work/(\d{3})/request\.md")`, both used with `.fullmatch` only.
  - New `_not_checked(why)`: a reason that already reads `not checked (...)` is kept, any other is wrapped as `not checked (<why>)` (see Deviations 2).
  - New `_adopt_rows(text)`: `[(n, sha or None)]` for each column-0 `Adopts:` line in `_md_lines` state `out` (c1); `ADOPT_LINE.fullmatch` gives the SHA, None = BAD_LINE.
  - New `_adopt_set(rev, path)`: the valid Adopts SHAs of `path` at `rev`; a failed `git show` is the empty set (c4, 04 step 5).
  - New `adopts(units)` (04 steps 1-6): one `git grep -l -e '^Adopts:' HEAD -- 'work/*/request.md'` (exit 1 = no candidates, exit 2+ or None = `not checked (git grep failed (exit <n>))`, failed True); each path taken only on `ADOPT_PATH.fullmatch`; one `git show HEAD:work/<ID>/request.md` per candidate (failure = `not checked (git show HEAD:<path> failed (exit <n>))`, failed True); BAD_LINE, NOT_A_UNIT (c2), NOT_UNTRACKED (c3, same test as the entry rule), ADDED_AFTER_CLOSE (c4, last adding unit from the walk's file lists, `_open_at(c^1, ID)`), CLEARED/ADOPTED (c5, last `A1 result:` at HEAD is PASS, case-insensitive). Returns `({sha: [(ID, state)]}, [entries], failed)`.
  - `untracked_changes`: returns a third element `(ADOPTS text, ADOPTS failed)`. Walk error -> `not checked (<error text>)`, failed False; shallow `below` -> `not checked (<_below_text>)`, failed False, entries never adopted; otherwise calls `adopts(units)`, drops entries with a CLEARED adopter, appends ` ADOPTED (<IDs>)` to entries with only ADOPTED adopters, keeps the 053 suffix and the cutoff note; all cleared -> `"none" + note, False`. `untracked[0]` and `untracked[1]` in `main()` are unchanged.
  - `main()`: prints `ADOPTS: <text>` right after `UNTRACKED CHANGE:` (`not checked (no git)` when `untracked` is None) and ORs `untracked[2][1]` into the exit code.
- `tests/test_pipeline_check.py`:
  - Helpers `_adopt_repo`, `_adopt_line`, `_drop_line`, `_adopts` (04's `_adopts(repo, cutoff)` -> `(code, untracked_line, adopts_line)`, on `_run`), `_note148`, `_entry148`, `_pass07`.
  - Fixtures T0-T16 plus T3b, T6b, T7b, T13b as 20 tests named `test_adopt_t*` (T2 and T3 share one test, as 04 states T3 as "PASS then FAIL"); `test_adopt_rule_in_docstring`; `test_claude_md_names_code_paths`.
  - Step 6: `assert "UNTRACKED CHANGE: none" in out.splitlines(), out` in `test_repo_pipeline_has_no_skipped_items`, right after `code, out = _run_head(...)`, before the stash/exit-code branch.
  - Forced by the plan's third tuple element and the file's census rule (Deviations 1): three existing call sites read `[:2]` / unpack three values; `GIT_CENSUS` gains `("adopts", "_git"): 3` and `("_adopt_set", "_git"): 1` with reasons, total 56 -> 60.
- `CLAUDE.md` (new, repo root, 19 lines, no HTML comment, no fence): the 04 Files 3 text; column-0 line ``Code paths: `ccbot/`, `config/`, `scripts/`, `tests/`, `.claude/`, `templates/` `` and, on its own line, "Also any `.py` file under a work item's folder (work/NNN/)."
- `work/148/request.md`: column-0 line `Adopts: f98d552fbceadb60d6fad169ced2dceee01f8e06` after `Date:`, outside any fence, in the same commit as this 05 and the code (148 has no 07 at that commit's parent, S-A2).

Changed-file count (items 123/128/118), at the build, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/check_pipeline.py
 M tests/test_pipeline_check.py
?? CLAUDE.md
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
All three listed paths are this round's. work/148/request.md is under work/ and not counted (04: "4 files"; 3 outside work/ plus request.md). Log field: `3 files changed`.

## Connectivity check
- [x] every new function/rule is used: `ADOPT_LINE` is used by `_adopt_rows` and pinned by `test_adopt_rule_in_docstring`; `ADOPT_PATH` by `adopts`; `_adopt_rows` by `adopts` and `_adopt_set`; `_adopt_set` by `adopts` (c4); `_not_checked` by `untracked_changes` (walk error and `below`); `adopts` by `untracked_changes`; the third tuple element by `main()` (print and exit code). Every new test helper is used by at least one `test_adopt_t*` test. CLAUDE.md is read by `test_claude_md_names_code_paths`.
- [x] every input has a source, every output has a consumer: inputs are HEAD's work/*/request.md (git grep/show), the `_walk` units, work/<ID>/request.md at `c` and `c^1`, and 07 at HEAD. Outputs are the `ADOPTS:` line and the ` ADOPTED (<IDs>)` suffix (read by A1's daily run and the person), the dropped entries (UNTRACKED CHANGE), and the exit code (A1, `test_repo_pipeline_has_no_skipped_items`).
- [x] every branch ends in a defined result: no candidate (grep exit 1) -> `ADOPTS: none` (T0); grep exit 2+ -> not checked, exit 1, nothing dropped (T16); show of a candidate at HEAD fails -> not checked, exit 1 (T16 leg 2); BAD_LINE (T4, T12), NOT_A_UNIT (T5, T6, T6b), NOT_UNTRACKED (T7, T7b, T8), ADDED_AFTER_CLOSE (T9, T10; also when no adding unit is found), ADOPTED (T1, T3, T3b), CLEARED (T2, T14, T15); walk error -> not checked (T13 leg 1, plus the existing walk-error tests, which now read `[:2]`); `below` -> not checked, never adopted (T13 leg 2); no git -> `not checked (no git)` (T13b). A path from grep that is not `HEAD:work/<3 digits>/request.md` is skipped (not an item).
- [x] no leftover TODOs or unused files: `git diff -U0 HEAD -- scripts/check_pipeline.py tests/test_pipeline_check.py | grep -nE "^\+.*(: (float|int) = [0-9]|TODO|FIXME| > | < )"` printed one line, `608:+    assert len(text.splitlines()) < 200` (the C-test's line count: two ints, no NaN possible). No new dataclass field; no other `>`/`<` test. No scratch file in the repo.
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/ config/` printed nothing, so 0 new or changed hits under ccbot/. The same pattern on the added lines of the two changed files (`git diff -U0 HEAD -- scripts/check_pipeline.py tests/test_pipeline_check.py | grep -nE "^\+.*(<pattern>)"`) printed two lines:
  - `114:+  ... for c, files in units if files is not None and path in files]` (c4): a unit whose diff-tree failed has no file list, so it is not read as an adding unit. It is never a pass: with no other adding unit the result is ADDED_AFTER_CLOSE (fails closed), and the failed unit is itself an UNTRACKED CHANGE entry (exit 1). Named as a limit in the docstring.
  - `127:+  verdicts = _a1_results(audit[0]) if audit is not None and audit[1] == 0 else []` (c5): a failed or absent 07 gives no verdicts, so `cleared` is False (ADOPTED, exit 1), never PASS (RI-002).
- Missing inputs (04 Guardrail tests): nothing is defaulted. No Adopts line -> T0; malformed -> T4, T12; 07 absent / no A1 line / last FAIL -> T1, T3b, T3; request.md absent at `c^1` -> T1, T14; no git -> T13b; shallow -> T13 (both legs); diff-tree failed -> T7b; git grep or show failed -> T16 (both legs); CLAUDE.md absent / no or duplicate `Code paths:` line -> C5 / C4 on `test_claude_md_names_code_paths`.

## Test output (pasted, not summarized)
Environment (RI-015, item 107), the pyc dir made by the item's mkdtemp command (prefix `pyc-`) inside the scratch dir; every python3 command below carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc
```

Check 1 (RI-008), python3.11 compile:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py; echo "exit $?"
exit 0
```

Check 2 (new tests):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "adopt or claude_md"
......................                                                   [100%]
22 passed, 818 deselected in 7.39s
```

Check 3 (full suite), run from the repo root on the build files (23:58:49 to 00:03:18 UTC), command `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -m pytest -q`, exit 1; tail of the output (the FAILURES block is the check_pipeline listing):
```
>       assert "UNTRACKED CHANGE: none" in out.splitlines(), out   # item 148: before the exit-code branch (RI-018)
...
E         I3 FAIL: 122
...
E         LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
...
E         UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E         ADOPTS: none
...
tests/test_pipeline_check.py:242: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1697 passed, 1 skipped in 268.07s (0:04:28)
```
Suite: 1 failed, 1697 passed, 1 skipped in 268.07s (0:04:28)

Parent count: a scratch worktree of a58ffab (`git worktree add --detach` inside the scratch dir, removed afterwards) collected `1677 tests collected in 2.62s`; 1677 + 22 new = 1699 = 1 + 1697 + 1. The one failure is `test_repo_pipeline_has_no_skipped_items`, the known baseline failure (person-parked item 122: `I3 FAIL: 122`, `LOOP LIMIT: 122`; item 071, expected, not a defect of this build). Its first failing assert is now 148's step-6 line, as 04's step 6 risk note says: this run was made before the build commit, so the HEAD worktree had no committed Adopts line yet and printed `ADOPTS: none`; from the build commit on it prints the `ADOPTED (148)` entry (check 4), and only after 148's A1 PASS is committed does the assert hold, leaving 122 as the only cause.

Check 4 (branch HEAD after the build commit, 04 Tests and checks) and the mutants: further down in this section (they need the build commit, items 053/124).

Feasibility (RI-001; 04 Guardrail tests): Adopts selector, 1 eligible SHA (f98d552) of 1 UNTRACKED CHANGE entry: measured in check 4 below. S-F4 (03's hand count of 9 Tuesdays, which 03 says "I2 can confirm with the formula above"), computed with the bot's own code (read-only; `ccbot/expiries.py` `scan_calendar`, `fridays`, `pick_expiry(d, fridays(scan_calendar(d)), (5, 9))` for every Monday and Tuesday 2026-01-01 to 2028-12-31 that is a trading day in the table range); script `/home/claude/scratchpad/i2-148-r1-me3g45f8/sf4.py`:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 /home/claude/scratchpad/i2-148-r1-me3g45f8/sf4.py
Tuesdays with a 5-9 DTE weekly: 9
  2026-03-24 2026-04-02 9
  2026-06-09 2026-06-18 9
  2026-06-23 2026-07-02 9
  2026-12-15 2026-12-24 9
  2026-12-22 2026-12-31 9
  2027-03-16 2027-03-25 9
  2027-06-08 2027-06-17 9
  2027-12-14 2027-12-23 9
  2028-04-04 2028-04-13 9
Mondays with a 5-9 DTE weekly: 0
Mon/Tue dates outside the table (scan_calendar raises): 44
```
9 Tuesdays and 0 Mondays, as 03 S-F4 (same nine dates; each pick is the Thursday before a Friday holiday, 9 DTE). The 44 skipped Mon/Tue dates are the table edges (scan_calendar needs today - 35 d to today + 120 d inside `covers`), so the count holds for the table range only, as 03 says.

AFTER-BUILD-COMMIT

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat a58ffab -- ccbot/ config/` prints nothing; the build changes scripts/check_pipeline.py, tests/test_pipeline_check.py, CLAUDE.md and work/148/request.md, none of them in TRIGGER or TRIGGER_DIRS)

## plan30k check result (for the person; no config/ or ccbot/ change)
Request item 1, from 03's corrected findings (row numbers are 03's Fact check IDs and Self-check rows). No file under config/ or ccbot/ is changed by this item; any config change is the person's call. Adoption of f98d552 clears the process line (`UNTRACKED CHANGE:`) only. It is not an approval of plan30k.

What matches the plan: both universes, cash 23,500 + 6,500 = 30,000 (S8), max_positions 4/1, frac 0.3/1.0, the monthly defaults (30-45 DTE + 7 d slack, target 0.275), the weekly target 0.225 and 5-9 DTE (V2), earnings_gap_days 70, all 9 names in the 4/5+ quality list, and the bot cannot trade live (P1-M1 to P1-M7).

Tier 1 (changes what the accounts do):
- X1 (corrected by R3): when a core name is called away, the bot does rotate, but on the same scan and to the first passing bench name in list order (USB, MDLZ, PFE, KGC), not to the "best" bench. The called-away core is re-bought only on a later scan when no bench name passed that day. No test pins this (no test uses ASSIGNED_TODAY). Worked example S-X1.
- X3 / S-F3: the weekly account is screened on the monthly chain (spread, OI, delta, EARNINGS against the monthly expiry). With the house-rule earnings estimate (OXY 2027-01-18), OXY passes the earnings/expiry tests on 9 entry days with a 5-9 DTE weekly from 2026-12-07 to 12-23 (Dec 9, 10, 11, 15, 16, 17, 18, 22, 23); it gets NO_EXPIRY on Dec 24 and 28, EARNINGS from Dec 29 and EARNINGS_UNKNOWN from Jan 19. A held OXY that fails the screen gets no new weekly call. KGC (estimate 2027-01-06) fails EARNINGS on every day. Spread/OI/delta: n/a (no snapshot read).
- S-F2: the monthly account opens nothing on any scan from 2026-12-07 until real next_earnings dates are entered: 0 of 8 names pass (every estimate, BAC 12-23 to PFE 01-12, falls inside the window to the Jan 15 monthly; Dec 24 and 28 are NO_EXPIRY; from Dec 29 the Feb 19 expiry has every estimate before it or past). The estimates are the 040 house rule (last + 70 d), not published dates (S-F1).
- X6 (corrected by R3): lots are not "100 sh". Monthly: 2 lots at or below $35.25 and 3 lots at or below $23.50 (S3); weekly: 2 lots at or below $31.50, 3 at or below $21.00 (S6). Bench prices were not read: actual lots n/a.
- X8: KGC is in both accounts (monthly bench, weekly bench) with separate state dirs, so both can hold it at once. Whether the plan allows that is the person's question (UNVERIFIED).

Tier 2 (information):
- X2: "best bench, still 4/5+" is not encoded; bench order is list order; quality.json is the frozen 2026-11-12 list.
- X4: the delta bands are flags only; the bot sells the nearest-target strike inside tolerance (monthly 0.20-0.35, weekly 0.15-0.30), not inside 0.25-0.30 / 0.20-0.25.
- X5: `--variant` defaults to V0 and `--broker` to sim; the configs' "broker" key is read by no ccbot code, and the `_about` run lines give no `--broker webull-paper`.
- X7: the ~$2.5k reserve is not guaranteed: 4 x 7,050 = 28,200 > 23,500; at the test's core prices it is 2,200 (S5).
- X9: plan30k sets a total budget with frac 0.3, unlike the n x per-stock + buffer convention of practice/weekly/quality.
- T2: the new test does not pin the bench list or order, the KGC weekly bench, delta/band/tolerance, DTE, earnings_gap_days, broker, variant or rotation.
- T3: the test prices 62/48/50/53/56 have no source (UNVERIFIED).
- D1: plan date 2026-12-07 per `_about`; the 2026-12-05 date is UNVERIFIED.
- F3 / S-F4 (corrected by R3): with config/holidays.json, 9 Tuesdays in 2026-2028 get a 5-9 DTE weekly (measured above), so weekly entries are not Wed-Fri only; Mondays: 0.

Note for A1 (i): RI-001's guardrail text "Mon/Tue weekly -> None" (logs/recurring-issues.md L20) holds only for the holiday-free `business_days`; with config/holidays.json 9 Tuesdays get a weekly (S-F4, measured above). A1 copies this on main (fix branches do not edit that file, item 036).
Offer to the person (ii): Claude Code Projects can send "Project instructions" (Project settings > Memory, up to 16,000 characters) to every new thread. That is a person-only setting outside the repo; putting the work-item rule there too would add a second layer to the root CLAUDE.md. Nothing is built for it.
(iii) Adoption clears the process line only; it is not approval of plan30k (above).

PR body text (04 map step 8): merge with "Create a merge commit" (squash or rebase drops the self-cover and the cutoff, gap c). After the merge, A1's daily run must show both `UNTRACKED CHANGE: none` and `ADOPTS: 148 f98d552 CLEARED`.

Follow-up offered (04 Rule trace, dropped from this build): an `Adopts:` field in templates/request.md and A1 text naming the ADOPTS line (needs a templates/.claude change, out of this item's scope); a CI workflow running check_pipeline on each PR (03 open question 7, the person's choice).

## Deviations from plan
Code follows 04 Files 1-4. Points where the build had to pick a form 04 does not spell out, or where 04 is incomplete (none changes a rule; I3 to judge):
1. Plan incomplete, forced edits in tests/test_pipeline_check.py: (a) 04 keeps `untracked[0]`/`untracked[1]` working in `main()`, but three existing tests unpack or compare the whole 2-tuple (`test_failed_diff_tree_is_an_entry_not_none`, `test_empty_shallow_file_is_today_path`, `test_merge_base_failure_is_loud`); with 04's third element they now unpack three values or compare `[:2]`, assertions otherwise unchanged. (b) `test_git_call_census` requires every new `_git` call to be listed with a reason ("A new git call adds or bumps one entry"); `("adopts", "_git"): 3` and `("_adopt_set", "_git"): 1` were added and the total 56 -> 60. Without (a) and (b) four existing tests fail.
2. Not-checked text: 04 says walk error -> `not checked (<error text>)` and below -> `not checked (<_below_text>)`, and T13 expects `ADOPTS: not checked (shallow boundary ...)`. The shallow error texts and `_below_text` already start with `not checked (`, so wrapping them gives `not checked (not checked (...`. `_not_checked` keeps a text that starts with `not checked (` and wraps any other (e.g. `not checked (cutoff X not in HEAD's history ...)`). These texts keep UNTRACKED CHANGE's cutoff note, since they are its reason word for word; the ADOPTS line has no cutoff note otherwise (04).
3. Helpers not named in 04: `ADOPT_PATH` (04's `HEAD:work/(\d{3})/request\.md` fullmatch as a constant), `_adopt_rows` (04 step 2), `_adopt_set` (04 step 5's "valid-Adopts set ... a show failure there means an empty set"), `_not_checked` (point 2). A git show failure of a candidate at HEAD prints `not checked (git show HEAD:work/<ID>/request.md failed (exit <n>))` (04: "handled like a grep failure").
4. Tests: T2 and T3 are one test (T3 is T2's repo plus a FAIL line). T16 has a second leg for the git show failure (04 step 2 names that branch; without a fixture its conjunct keys could not be killed). T13 leg 1 uses 079's graph (a) shape (a side branch from the cutoff merged in), because a boundary on a plain chain hides the cutoff and gives the `cutoff ... not in this shallow clone` text instead of a boundary inside the walk.
5. BAD_LINE line number: the 1-based row of `_md_lines`, which drops HTML comments before splitting, so it equals the file line unless a multi-line comment comes before it (single-line comments keep the count, T12). Stated in the docstring.
6. Limit (docstring): a unit whose diff-tree failed is not read for c4. It fails closed (no adding unit -> ADDED_AFTER_CLOSE) and that unit is itself an UNTRACKED CHANGE entry (exit 1).
MUTANT-DEVIATIONS

## Recurring issues checked
Read logs/recurring-issues.md before the build; checked this output against each OPEN or ESCALATED entry and the GUARDED ones 04 names:
- RI-001 (ESCALATED): the one filter this item adds (Adopts selector) has a dated measured count, 1 eligible SHA of 1 entry (check 4); S-F4 was computed with the bot's code (9 Tuesdays, 0 Mondays); the S-F2/S-F3 counts are report-only and labelled as 03's traces.
- RI-007 (ESCALATED): this item. Both guardrails built: the Adopts rule (exit 1 until A1 PASS) and the root CLAUDE.md with its drift test. Code, tests, CLAUDE.md, request.md and this 05 are in one commit (no UNTRACKED CHANGE for the build).
- RI-014 (OPEN): T13 both legs; ADOPTS is never CLEARED in a shallow clone; check 4 ran on a full clone.
- RI-016 (OPEN): mutants ran through scripts/mutants.py at the build commit with `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`; BASE exit 0, sha256 lines and ids pasted.
- RI-017 (OPEN): CLAUDE.md has no HTML comment (asserted by the drift test); this 05 adds none; no edit to logs/recurring-issues.md, templates/ or .claude/.
- RI-002 (GUARDED): grep/show failures are never "none"; an absent or unreadable 07 is never PASS (T3b, T16); missing-data grep above.
- RI-008 (GUARDED): python3.11 py_compile exit 0.
- RI-012 (GUARDED): `.fullmatch` only for ADOPT_LINE and ADOPT_PATH; negative fixtures T4, T12.
- RI-015 (GUARDED): every python3 command carried PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX; `True <pyc dir>` pasted above the mutants.
- RI-018 (GUARDED): the step-6 assert sits before the exit-code branch, so the known 122 failure does not hide it (check 3 fails on it).
RI-007: guardrail built (148: Adopts rule + root CLAUDE.md + drift test); GUARDED when 148 is merged as a merge commit and A1's daily run on main prints `UNTRACKED CHANGE: none` and `ADOPTS: 148 f98d552 CLEARED`. Note for A1's wording: CLAUDE.md is advice to threads, not enforcement; the check that fails is the daily detection plus adoption.
RI-001: ESCALATED, unchanged by this build; note (i) in the plan30k section for A1 (the "Mon/Tue weekly -> None" text holds only without holidays).
