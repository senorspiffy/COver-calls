# 06 Verification - 118
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-118-r1-i5ytw_ut

Inside it: four detached worktrees of the head commit f70347c (`wt` for the unmutated head run, `wt1`-`wt3` for mutants;
`git rev-parse --is-shallow-repository` = `false`), pyc dirs `pyc-s4gh87pq` (wt), `pyc-105ln9zx` (wt1),
`pyc-qaupgfsi` (wt2), `pyc-q92vk1cs` (wt3), and the runner `mut.py`. Nothing ran in the main checkout except
check_pipeline and commit_step. No stash. Worktrees removed after the runs.

## I1 audit (plan vs research)
04 follows 03's hand-off map step by step (Rule trace covers 03 steps 0-9, every Missing-inputs row and the 11 fact-check
fixes). Its six changes are each sourced:
- C1 is a real bug in 03. The 03 S7_GUARD text has `(item 112 04 R2-1, item 118)`, which does not contain `(item 118)`, so 03's own pin would fail.
- C2 and C3 add the `0-equivalent` and `other-column` cases for the second direction of `!= 1` and the second conjunct of `(site, col) != (...)` (item 114 compound-check rule).
- C4 adds mutants only.
- C5 moves OTHER/EQ into the test body, sourced to pytest's exit-code page.
- C6 corrects 03's `RULES BRANCH:` claim, sourced to item 113's standing line.
No unsourced additions. The added delta (+10, not 03's +8) is computed from 1 + 7 + 1 + 1.

## I2 audit (build vs plan)
I diffed 5a4d2a4..f70347c (`.claude/agents/i1-reviewer.md`, `.claude/agents/i2-builder.md`, `tests/test_pipeline_check.py`, plus 05 and the I2 log line) against 04 Files 1-3, line by line:
- S7_GUARD is the C1 text, and the guard is `assert src.count(S7_SITE) == 1, S7_GUARD`.
- The docstring sentences match 03 step 1 word for word, wrapped between words.
- There is one comment line above SITE_ROWS.
- `EQUIV_SITE` and `_equivalent_problems` match the 04 code exactly.
- The census's 4 inline lines are replaced by `assert _equivalent_problems(SITE_ROWS) == []`, and `len(SITE_ROWS) == 17` and the loops are kept.
- The 7 cases, ids, edit-key check and exact list compare match 04.
- `test_log_plan_only_round_zero_counts` and `test_zero_count_rule_texts` match 04.
- The i2-builder sentence matches 03 step 5 word for word. My runner's T7 asserts the whole sentence occurs exactly once.
- The i1-reviewer sentence matches 04 Files 3 (plain `|`).
- There is no change in scripts/, ccbot/, config/ or templates/.
05's deviations 1-3 are cosmetic or about the re-run, with no code effect.
Connectivity, re-done:
- `_equivalent_problems` is called at the census and in the 7-case test (Grep L6263, L6322).
- `EQUIV_SITE` is used by both.
- `S7_GUARD` is used by the guard (L6427) and the text pin (L6452).
- The two agent sentences are read by `test_zero_count_rule_texts`.
- No unused code.
05's grep reasons: 38 ccbot/ hits, all pre-existing (no ccbot/ diff), so I confirm 0 new hits. The `e.get((r[0], c), k)` is guarded by the `set(e) <=` real-cell assert, as 05 says.
File count: 05 pastes the porcelain listing with `git exit 0` and 0 + 3 = 3, which matches the I2 log line `3 files changed` (the new step-4 rule applied to its own round).
check_handoff (re-run in `wt`):
```
$ python3 scripts/check_handoff.py 118
sources count (unique URLs in 01-research.md): 6
fact-check rows: 80
totals line: 80 rows -> 69 as-is, 11 fixed, 0 removed
PASS
exit 0
```
BUG duties (step 3: fix plus guardrail, RI-002 default put-back): n/a, Type EFFICIENCY. Rule the person follows (001):
not changed. The two agent sentences are RULE_PATHS and reach the person in the PR diff (04 C6). Data-hole edge check:
n/a (no data path). Simulator/picker rule (item 062): n/a.
RI-012 / item 059 (text matching): the new helper classifies SITE_ROWS kill strings with `k.startswith("EQUIVALENT")`.
This is not an error or reply classifier. It is a hand-written table in the same test file, and the same `startswith`
was already used three times before 118 (5a4d2a4 L6229, L6237, L6267). I probed it anyway (P1 below,
`startswith` → `"EQUIVALENT" in k`): it survives, because no kill string has `EQUIVALENT` inside other text. I note it
for Audit and do not count it as a FAIL.

## Tests re-run (output)
Head run, my own, worktree `wt` at f70347c, made after 05 existed:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<wt pyc dir> python3 -m pytest -q -p no:cacheprovider -rs
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
1170 passed, 1 skipped in 223.59s (0:03:43)
exit 0
```
This equals 05's count (1170 passed, 1 skipped). The single skip is the calendar import. None of the 4 Layer 2
`test_s7_from1_same_output` ids is skipped. Targeted run:
`-k "s7_from1_same_output or s7_guard or zero_count or census or plan_only"` → `21 passed, 589 deselected in 12.81s`.
Oldest Python: python3.10 is not on PATH, and python3.11 (3.11.18) is.
`tests/test_safety.py::test_every_py_compiles_on_oldest_python` → `PASSED` (it ran with 3.11 and did not skip).

### Mutants (bytecode-guarded, `python3 -I mut.py <wt> <pyc dir> <names>`; each replaced text asserted to occur exactly once, original bytes restored in `finally`)
```
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-118-r1-i5ytw_ut/pyc-105ln9zx
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-118-r1-i5ytw_ut/pyc-qaupgfsi
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-118-r1-i5ytw_ut/pyc-q92vk1cs
```
Each line is printed by the runner as the env check, one per worktree. The T mutants ran only the pinning id. The M mutants and P1 ran `tests/test_pipeline_check.py tests/test_real_data_field.py`. K7p, M8 and M8b ran the full suite.
```
T1: exit 1 | 1 failed in 1.05s        (test_s7_guard_text_written)
T2: exit 1 | 1 failed in 0.97s        (same)
T3: exit 1 | 1 failed in 0.89s        (same)
T4: exit 1 | 1 failed in 0.88s        (same)
T5: exit 1 | 1 failed in 0.98s        (same)
T6a: exit 1 | 1 failed in 0.92s       (same)
T6b: exit 1 | 1 failed in 0.85s       (same)
T7: exit 1 | 1 failed in 0.90s        (test_zero_count_rule_texts)
T8: exit 1 | 1 failed in 1.03s        (same)
T9: exit 1 | 1 failed in 0.94s        (same)
T10: exit 1 | 1 failed in 0.96s       (same)
M1: exit 1 | 2 failed, 647 passed in 134.16s (0:02:14)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[1-pin]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[3-pin]
M2a: exit 1 | 1 failed, 648 passed in 136.44s (0:02:16)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[3-pin]
M2b: exit 1 | 1 failed, 648 passed in 142.88s (0:02:22)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[1-pin]
M3a: exit 1 | 1 failed, 648 passed in 141.72s (0:02:21)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[2-equivalent]
M3b: exit 1 | 1 failed, 648 passed in 138.03s (0:02:18)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[0-equivalent]
M4a: exit 1 | 1 failed, 648 passed in 134.19s (0:02:14)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-column]
M4b: exit 1 | 1 failed, 648 passed in 136.50s (0:02:16)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-site]
M5: exit 1 | 1 failed, 648 passed in 142.91s (0:02:22)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[no-pin]
M9: exit 1 | 1 failed, 648 passed in 141.63s (0:02:21)
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-column]
M10: exit 1 | 8 failed, 641 passed in 137.90s (0:02:17)
   FAILED tests/test_pipeline_check.py::test_from_site_census - AssertionError: ...
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[1-pin]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[3-pin]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[no-pin]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[0-equivalent]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[2-equivalent]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-site]
   FAILED tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-column]
P1 (I3 probe, startswith -> "EQUIVALENT" in k): exit 0 | 649 passed in 145.43s (0:02:25)
K7p: exit 1 | 4 failed, 1166 passed, 1 skipped in 209.62s (0:03:29)
   FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[089-untimed]
   FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[089-malformed]
   FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[090-control]
   FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[089-identity]
   guard lines with S7_GUARD: 4
M8: exit 1 | 2 failed, 1168 passed, 1 skipped in 223.20s (0:03:43)
   FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
   FAILED tests/test_pipeline_check.py::test_log_plan_only_round_zero_counts - a...
   E             INCOMPLETE: 100 (log line for I2 does not match its format (item 045): I2 wants "<n> files changed | tests <last line of python3 -m pytest -q, as printed, with its ` in <s>s` time>")
M8b: exit 1 | 5 failed, 1165 passed, 1 skipped in 228.04s (0:03:48)
   FAILED tests/test_pipeline_check.py::test_log_plan_only_round_zero_counts - a...
   FAILED tests/test_pipeline_check.py::test_log_after_blocked_or_not_a_fit_is_written[implementation-I1-NOT A FIT | 0 files planned-steps1-verdict1]
   FAILED tests/test_pipeline_check.py::test_round_content_refusal[04-fit] - Ass...
   FAILED tests/test_pipeline_check.py::test_round_content_refusal[04-unfilled]
   FAILED tests/test_pipeline_check.py::test_round_open_refuses_later_step - Ass...
worktree status after (each of wt1, wt2, wt3): '' git exit 0
```
All 24 planned mutants fail exactly their 04 Tests 3 set, with no extra id. A6 (M1) is now killed by name. K7p prints the
S7_GUARD text at the guard in 4 of 4 failures. No failure names an item that was sent back.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 5a4d2a4 f70347c`: .claude/agents/i1-reviewer.md, .claude/agents/i2-builder.md, logs/implementation/2026-11-28.md, tests/test_pipeline_check.py, work/118/05-build-report.md; no TRIGGER/TRIGGER_DIRS path)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014 (open/ESCALATED); RI-002, RI-010, RI-012, RI-015 (GUARDED, touched)
- RI-001 (ESCALATED): I re-measured every count rather than reading it. 1 of 34 kills is EQUIVALENT (the census passes and M10 gives 34 found, so 8 fail). The S7 site count is 1 (K7p gives 4 at the guard). There is one I2 `0 files changed` line (M8 gives INCOMPLETE: 100). The +10 ids match: my head run is 1170 passed, the same as 05. Each failing set was re-run.
- RI-014 (OPEN): no git-depth path added. My worktrees are not shallow, so M8's repo test ran and failed instead of skipping.
- RI-002: no default on missing data. Missing EQUIVALENT, pin or OTHER fails, and a typo edit key fails the `set(e) <=` assert. Not a BUG, so the put-back probe is n/a.
- RI-010: every new sentence is pinned, and T1-T10 each kill.
- RI-012: exact list compares are used. The P1 note is above (pre-existing `startswith`, not an error classifier).
- RI-015: the env-check lines are pasted, with a fresh pyc dir per worktree, and every mutant command carries both variables.

## Pipeline line (step 2)
check_pipeline line: `118: awaiting A1 (FULL)` (run after this file, 07 and the I3 log line were written; exit 0, INCOMPLETE: none, I3 FAIL: none, SKIPPED: none)

## Sent back / sent to Audit
Sent to Audit (07-audit-task.md). Nothing sent back.
