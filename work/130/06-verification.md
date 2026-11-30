# 06 Verification - 130
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-130-r1-z30lwcsf

Build commit 2181689 on daily-fixes/2026-11-29 (HEAD at verification start 2181689). Two `git worktree add --detach` worktrees of 2181689 inside the scratch dir: `wt` (full suite, `--log` probe) and `wtm` (mutants). Bytecode dirs (mkdtemp, prefix `pyc-`, inside the scratch dir): `pyc-pmqy1c89` (suite, compile, probe) and `pyc-r__7237h` (mutants). No `git stash`, no checkout switch, nothing written in the main checkout except this file, 07 and my log line. Python 3.13.18 (pytest), python3.11/3.12/3.13 for the equivalence probe.

## I1 audit (plan vs research)
04 follows 03's verified map step by step; its Rule trace has a row for every 03 step 0-7, every Missing-inputs row, Self-check c1-c13 and both removed claims. I checked each row against 03:
- Steps 1-4 (constants, `_loop_allowed`, `loop_limit_items`, `main` line + exit, `write_log` refusal after the 086/090 checks): 04 Files 1 restates them with 03's regex, form, order and messages unchanged.
- Step 5 fixtures F1-F15, N1-N10, L1-L4, mutant list: all kept.
- Step 6 (run-item.md sentence, templates/request.md comment): kept, with the form taken from one LOOP_FORM constant (C5, which is 03 step 6's "How we check it" test).
- Step 7 (no edit to work/122; one real entry; "For the person" note): kept.
Additions C1-C8, each sourced:
- C1 (F16, F17): 03 Missing-inputs rows 2 and 3, which had no fixture.
- C2: fixes 03's `...` entry string.
- C3 (L5-L8): 03 step 4 "unreadable refuses" plus the L7 refusal-order constraint (04 research 4, which cites test L5073-5082).
- C4: RI-001 pin of 03's Feasibility counts.
- C5: 03 step 6.
- C6: 04 research 3.
- C7 (N9b, N11): 04 research 1-2, with a docs.python.org source for the 3.11 `fromisoformat` change.
- C8: 03 c11 (F15).
The one DROPPED rule (request.md missing) gives a reason and points to existing code (L2518, item 047).

No unsourced additions. One 04 reading was wrong: research 3 says no existing fixture reaches 4 lines of one agent, but `test_log_i2_untimed_refused_from_090` does (4 `--log I2 990` calls). 04 labelled this as "a reading, not a run" and planned C6 for exactly this case. I2 handled it the way C6 says (05 Deviation 1). This is not an I1 defect.

## I2 audit (build vs plan)
I read `git diff 7fdff82 2181689` line by line against 04 Files 1-4:
- Constants: `LOOP_LIMIT = 3` (comment cites run-item L15 and audit 2026-11-28 L117), `LOOP_FORM`, `LOOP_LABEL`, and `LOOP_LINE`. LOOP_LINE uses ASCII `[0-9]` only and is used only with `.fullmatch`. All four sit after SEND_BACK, as planned.
- `_loop_allowed`: reads `_md_lines(...)[0]` rows with `state == "out"` that start with the label at column 0 (no strip), then fullmatch plus `date.fromisoformat` in a try. Any other labelled row adds 1 to the bad count. This matches 04.
- `loop_limit_items`:
  - an unreadable log returns `([], joined)`;
  - k is counted per AGENT (R1..I3) with no format filter;
  - needed is the union of `range(4, k + 1)`;
  - an unreadable request.md gives the not-checked entry;
  - the entry parts are ordered as in C2;
  - a bad-line-only item still gets an entry;
  - IDs with no request.md are not listed.
  All of this matches 04.
- `_loop_refusal`, called in `write_log` right after the `elif sent:` block and before `now = ...` (05 Deviation 2: a helper instead of inline code, same logic):
  - an unreadable log refuses with "round not counted";
  - n = this agent's lines + 1, and request.md is read only when n >= 4;
  - an unreadable request.md refuses;
  - the message is 03 step 4's text, with n and LOOP_FORM filled in.
  This matches 04.
- `main`: the `LOOP LIMIT:` line comes right after `A1 FAIL:`, prints `not checked (...)` and never `none` when nc, and `or loop_entries or loop_nc` is added to the exit expression. This matches 04.
- Docstring paragraph: the rule, one line per round, one line covers every step, person-only, "format check, not proof", case-sensitive `person`, ASCII digits, real date, and gaps (i)-(iii). It sits after the LEGACY sentence (Deviation 3).
- run-item.md L15 and templates/request.md: the exact 03 step-6 texts. Both files are RULE_PATHS, flagged for the person in 05.
- Tests: every fixture in 04 maps to a named test (05's map list). I checked the bodies: each asserts the whole `LOOP LIMIT:` line and the exit code, or the whole stderr message.

05 lists 9 deviations. I judged each one:
1. One existing fixture gets a `Loop limit: round 4 allowed (person, 2026-11-29)` line. Accepted. This is exactly 04 C6 ("fixed only by adding a Loop limit line to that fixture, never by changing the rule"). The test still asserts its 090 messages unchanged, and the rule code was not touched for it.
2. The helper `_loop_refusal`. Accepted. The call site, the order and the messages are all as planned. L7 and m-order-before-090 pin the order.
3. Docstring placement. Accepted. LOOP LIMIT is a report line, not an item status.
4. The existing `AGENT` dict is used for agent order. Accepted (same R1..I3 order).
5. Staggered fixture times and an I1 line in F7. Accepted. Without them, 090's `no line before I2` INCOMPLETE would mask F7's exit code. This is a fixture concern, not a rule change.
6. Some fixtures share a test function, each with its own assert. Accepted.
7. 24 mutant rows instead of 04's 21 ids, with m-gt4 moved onto `_loop_refusal`'s bound. Accepted. On the report side `> 4` is the same integer test as m-ge5, so the move adds coverage.
8. `A1 FAIL: 126` also appears in the expected repo-test failure. Accepted. It comes from 126's 07 (7fdff82), not from this build.
9. Step-0 output was first written to the scratchpad root and then moved into the scratch dir. Accepted as reported. `cp0.txt` is now inside `i2-130-r1-wpahdvf7` and no other agent's dir holds a 130 file.

Connectivity, redone:
- `_loop_allowed` is called by `loop_limit_items` and `_loop_refusal`.
- `loop_limit_items` is called by `main`.
- `_loop_refusal` is called by `write_log`.
- LOOP_FORM is used by the report, the refusal message, run-item.md, the template and the docstring (`test_loop_form_in_rule_files`).
- Every branch ends in a defined result (F16, F1, F2, F18, F11, F17, L1-L8).
- No TODOs in the diff.

05's missing-data grep reasons hold. `git diff --stat` shows no ccbot/ change. The two new hits in scripts/check_pipeline.py are not defaults:
- `real = m is not None and ...` gives False, so the line is bad and allows nothing;
- the `else 0` exit is unchanged in kind.

Text-match negatives (item 059, RI-012): the label and the whole form inside other text are tested. N3b has the form mid-sentence, and N10 has trailing text. N1-N3 cover fenced, indented and commented copies. N4-N11 cover wrong-case `person`, wrong who, no date, a Unicode digit, a leading zero, bad dates and the basic date form. PASS on this point.

Rule the person follows (001 clause): run-item.md is changed in this same item. No strategy rule changes. Simulator rule (062): not applicable.

BUG-only checks (step 3 fix + guardrail, RI-002 default probe): not applicable. This is an EFFICIENCY item, and no default was removed. Data-window edges: not applicable (no data window). The analogous edges are tested: no logs dir (F16), an unreadable log (F11, L5), an unreadable request.md (F17, L6), and k = 3/4 on both the report and `--log` sides (F1/F2, L1/L8).

Real repo check, run read-only in the main checkout at 2181689 (lines other than `complete`/LEGACY shown, exit 1):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
124: in progress (FULL: next 05)
125: in progress (FULL: next 05)
126: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))
130: in progress (FULL: next 06)
RULES BRANCH: none
I3 FAIL: 122
A1 FAIL: 126
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
UNREADABLE: none
SKIPPED: none
```
Exactly one LOOP LIMIT entry (122, round 4: I2, I3), as 03 step 7 and 04 Expected result predict. `--log` probe in my worktree `wt` (nothing written: `git status --porcelain -- logs` empty):
```
$ python3 scripts/check_pipeline.py --log I2 122 "1 files changed | tests 1 passed in 0.01s"
--log refused: this would be I2 round 5 of work/122, past run-item's 3-loop limit; the person's go-ahead goes in work/122/request.md as "Loop limit: round 5 allowed (person, <YYYY-MM-DD>)" (item 130)
exit=2
```

check_handoff (re-run by me from the repo root):
```
$ python3 scripts/check_handoff.py 130
sources count (unique URLs in 01-research.md): 2
fact-check rows: 59
totals line: 59 rows -> 45 as-is, 12 fixed, 2 removed
PASS
exit=0
```

## Tests re-run (output)
Full suite in worktree `wt` (2181689), with `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=.../pyc-pmqy1c89`:
```
$ python3 -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1374 passed, 1 skipped in 218.91s (0:03:38)
```
This is the same count as 05's `1 failed, 1374 passed, 1 skipped`. The one failure is the expected repo-state test. Its output names only the expected items:
```
E             I3 FAIL: 122
E             A1 FAIL: 126
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             SKIPPED: none
```
Oldest-Python compile (items 027, 032): python3.10 is not on PATH. `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran with python3.11 and passed (`1 passed, 8 deselected`), so it did not skip. Direct check: `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py` gave `py311=0`.

Mutants. My own runner is `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-130-r1-z30lwcsf/runner_i3.py`, run on worktree `wtm`. Before every row and during it, it checks the sha256 of all four build files against `git show 2181689:<file>`. The unmutated BASE run goes first and must exit 0. Every row's collected ids are asserted equal to BASE's. The file is restored after each row and the hashes are checked again at the end. BASE is not a row.

It holds I2's 24 mutants, re-implemented from 05's list, plus 10 of my own (`x-` ids):
- `x-log-count-all-agents`: `--log` counts every agent's lines;
- `x-log-any-allowed`: any round line allows;
- `x-no-bad-part`, `x-bad-zero`: the bad-line entry is dropped;
- `x-agents-any`: the agents for round N become "any line";
- `x-nc-print-none`: not checked is printed as `none`;
- `x-limit-4`;
- `x-trailing-ws`;
- `x-all-ids`: other IDs' lines are counted;
- `x-no-missing-part`.

Table 1 uses 05's `-k` subset (39 ids). Table 2 re-runs the survivors on the whole tests/test_pipeline_check.py file, with only the expected repo-state test deselected (763 ids). 05's own runner reported 24 rows (22 killed, 2 survived).
Env check:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-130-r1-z30lwcsf/pyc-r__7237h python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-130-r1-z30lwcsf/pyc-r__7237h
```
Table 1 (subset scope; the runner's table, moved out of the fence; its other lines are in the fence below it):

Mutant rows: 34

| id | exit | outcome | pytest summary | failing test functions (each passed in BASE) |
|---|---|---|---|---|
| m-ge5 | 1 | KILLED | 21 failed, 18 passed, 725 deselected in 13.56s | test_loop_limit_boundary_3_and_4, test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_done_fixture_4_send_backs, test_loop_limit_duplicates_and_other_ids, test_loop_limit_line_in_05_does_not_count, test_loop_limit_malformed_line_counts_as_round, test_loop_limit_negative_forms, test_loop_limit_one_line_covers_every_step, test_loop_limit_one_line_per_round |
| m-gt4 | 1 | KILLED | 4 failed, 35 passed, 725 deselected in 11.14s | test_loop_log_i3_covered_by_round_line, test_loop_log_refused_without_line, test_loop_log_unreadable_request_refused_at_4_not_at_3, test_loop_log_written_with_line |
| m-only-k | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 11.76s | test_loop_limit_done_fixture_4_send_backs, test_loop_limit_one_line_per_round |
| m-any-N | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.03s | test_loop_limit_one_line_per_round |
| m-d-digit | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.86s | test_loop_limit_negative_forms |
| m-d-digit-date | 0 | SURVIVED | 39 passed, 725 deselected in 11.38s | - |
| m-match | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 15.20s | test_loop_limit_negative_forms |
| m-search | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.13s | test_loop_limit_negative_forms |
| m-no-out | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.96s | test_loop_limit_negative_forms |
| m-in-not-startswith | 1 | KILLED | 3 failed, 36 passed, 725 deselected in 10.73s | test_loop_limit_negative_forms, test_loop_limit_on_repo_data |
| m-icase-person | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.89s | test_loop_limit_negative_forms |
| m-no-fromiso | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.44s | test_loop_limit_negative_forms |
| m-format-filter | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.13s | test_loop_limit_malformed_line_counts_as_round |
| m-union-to-one | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.80s | test_loop_limit_counts_r_steps_and_unions_agents |
| m-no-exit1 | 1 | KILLED | 17 failed, 22 passed, 725 deselected in 13.01s | test_loop_limit_bad_line_only, test_loop_limit_boundary_3_and_4, test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_negative_forms, test_loop_limit_one_line_per_round |
| m-no-exit1-nc | 0 | SURVIVED | 39 passed, 725 deselected in 10.79s | - |
| m-no-log-refusal | 1 | KILLED | 5 failed, 34 passed, 725 deselected in 11.02s | test_loop_log_i3_covered_by_round_line, test_loop_log_refused_without_line, test_loop_log_unreadable_log_refused, test_loop_log_unreadable_request_refused_at_4_not_at_3, test_loop_log_written_with_line |
| m-log-n-ge-dropped | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.55s | test_log_i2_untimed_refused_from_090, test_loop_log_unreadable_request_refused_at_4_not_at_3 |
| m-log-allowed-dropped | 1 | KILLED | 3 failed, 36 passed, 725 deselected in 10.49s | test_log_i2_untimed_refused_from_090, test_loop_log_i3_covered_by_round_line, test_loop_log_written_with_line |
| m-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.66s | test_loop_limit_unreadable_log_not_checked |
| m-log-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.92s | test_loop_log_unreadable_log_refused |
| m-req-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.41s | test_loop_limit_unreadable_request_not_checked |
| m-log-req-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.57s | test_loop_log_unreadable_request_refused_at_4_not_at_3 |
| m-order-before-090 | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 11.96s | test_loop_log_refusal_order_090_first, test_round_unreadable_log_refused |
| x-log-count-all-agents | 0 | SURVIVED | 39 passed, 725 deselected in 11.23s | - |
| x-log-any-allowed | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.89s | test_loop_log_written_with_line |
| x-no-bad-part | 1 | KILLED | 10 failed, 29 passed, 725 deselected in 12.53s | test_loop_limit_bad_line_only, test_loop_limit_negative_forms |
| x-bad-zero | 1 | KILLED | 10 failed, 29 passed, 725 deselected in 10.15s | test_loop_limit_bad_line_only, test_loop_limit_negative_forms |
| x-agents-any | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.66s | test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_done_fixture_4_send_backs |
| x-nc-print-none | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.56s | test_loop_limit_unreadable_log_not_checked |
| x-limit-4 | 1 | KILLED | 26 failed, 13 passed, 725 deselected in 13.39s | test_loop_form_in_rule_files, test_loop_limit_boundary_3_and_4, test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_done_fixture_4_send_backs, test_loop_limit_duplicates_and_other_ids, test_loop_limit_line_in_05_does_not_count, test_loop_limit_malformed_line_counts_as_round, test_loop_limit_negative_forms, test_loop_limit_one_line_covers_every_step, test_loop_limit_one_line_per_round, test_loop_log_i3_covered_by_round_line, test_loop_log_refused_without_line, test_loop_log_unreadable_request_refused_at_4_not_at_3, test_loop_log_written_with_line |
| x-trailing-ws | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.58s | test_loop_allowed_positive_forms |
| x-all-ids | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.92s | test_loop_limit_duplicates_and_other_ids, test_loop_limit_on_repo_data |
| x-no-missing-part | 1 | KILLED | 21 failed, 18 passed, 725 deselected in 12.87s | test_loop_limit_boundary_3_and_4, test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_done_fixture_4_send_backs, test_loop_limit_duplicates_and_other_ids, test_loop_limit_line_in_05_does_not_count, test_loop_limit_malformed_line_counts_as_round, test_loop_limit_negative_forms, test_loop_limit_one_line_covers_every_step, test_loop_limit_one_line_per_round |

```
BASE exit 0 | 39 passed, 725 deselected in 10.87s | ids 39 | ENV 1 /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-130-r1-z30lwcsf/pyc-r__7237h
collected ids per row: 39 (same on every row, BASE included); files equal 2181689 after run
ROWS 34 KILLED 31 SURVIVED 3 (m-d-digit-date,m-no-exit1-nc,x-log-count-all-agents)
```

Table 2 (whole-file scope, survivors of table 1 only):

Mutant rows: 3

| id | exit | outcome | pytest summary | failing test functions (each passed in BASE) |
|---|---|---|---|---|
| m-d-digit-date | 0 | SURVIVED | 763 passed, 1 deselected in 129.98s (0:02:09) | - |
| m-no-exit1-nc | 0 | SURVIVED | 763 passed, 1 deselected in 130.76s (0:02:10) | - |
| x-log-count-all-agents | 1 | KILLED | 3 failed, 760 passed, 1 deselected in 129.97s (0:02:09) | test_log_after_i3_fail_is_written, test_log_plan_only_round_zero_counts, test_round_069_shape |

```
BASE exit 0 | 763 passed, 1 deselected in 129.64s (0:02:09) | ids 763 | ENV 1 /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-130-r1-z30lwcsf/pyc-r__7237h
collected ids per row: 763 (same on every row, BASE included); files equal 2181689 after run
ROWS 3 KILLED 1 SURVIVED 2 (m-d-digit-date,m-no-exit1-nc)
```

Results:
- I2's 24 rows reproduce exactly: the same 22 killed and the same 2 survivors (`m-d-digit-date`, `m-no-exit1-nc`).
- 9 of my 10 extra mutants are killed by the new tests.
- `x-log-count-all-agents` survives the subset but is killed on the whole file by three existing `--log` tests (`test_log_after_i3_fail_is_written`, `test_log_plan_only_round_zero_counts`, `test_round_069_shape`). So the per-agent count on the `--log` side is pinned, by older tests.

The two survivors are judged EQUIVALENT:
- `m-d-digit-date` (`\d` in the date part). With `\d`, a date in non-ASCII digits matches the regex and then goes to `date.fromisoformat`. The mutant is equivalent only if `fromisoformat` rejects every such string. I measured this exhaustively with the probe `nd.py` (in my scratch dir; it imports no repo code and was run with `-I -B`). It takes every Unicode Nd character other than 0-9 and puts it in each digit position of `2026-11-29`, and also uses it for all 8 digit positions:
  ```
  3.11.18 nd 650 tried 5850 accepted 0
  3.12.3 nd 670 tried 6030 accepted 0
  3.13.18 nd 670 tried 6030 accepted 0
  ```
  None was accepted, so under the mutant the line is still a bad line and allows nothing: the result is the same. python3.10 is not on PATH, so it was not measured there. 3.10's `fromisoformat` accepts only `YYYY-MM-DD` and is stricter, not looser. The round-number `\d` mutant has no second check, and it is killed (`m-d-digit`, N7/N8). EQUIVALENT accepted.
- `m-no-exit1-nc` (`or loop_nc` dropped from the exit). I confirmed by reading the code that `loop_nc` is non-empty only when `_item_lines` returns unreadable entries (L1647-1650). Those come only from `_read`, which records every failure in `_UNREAD` (L671; `missing_ok` is not used there). `_UNREAD` is cleared only at the start of `main` (L2581). `unreadable = bool(_UNREAD)` is computed at L2773, after `loop_limit_items()` (L2715), and it is in the same exit expression. So whenever `loop_nc` is set, the exit is already 1. The mutant also survives the whole file. EQUIVALENT accepted. The term is kept for clarity, as 04 asks.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 7fdff82 2181689`: .claude/commands/run-item.md, logs/implementation/2026-11-30.md, scripts/check_pipeline.py, templates/request.md, tests/test_pipeline_check.py, work/130/05-build-report.md; no ccbot/realtest.py, costs.py, expiries.py, config.py, pricing.py, config/, tickers.json, holidays.json or data/real/ file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-002, RI-004, RI-005, RI-006, RI-007, RI-008, RI-009, RI-010, RI-012, RI-015
- RI-001 (ESCALATED): I re-ran the one filter count. My real run gives exactly 1 LOOP LIMIT entry (122), and `test_loop_limit_on_repo_data` passes in my suite (it pins k(122, I2/I3) >= 4, 002 = 3/3/3, 069 I2 = 3, 070 I3 = 3). The rule text (run-item L15) cites "3 loops", which matches LOOP_LIMIT = 3 and the F1/F2 boundary.
- RI-014 (OPEN): no git in the new code. Unreadable inputs give "not checked" or a refusal, never `none` (F11, F17, L5, L6; `m-unreadable-pass`, `m-req-unreadable-pass`, `m-log-*-unreadable-pass` and `x-nc-print-none` are killed).
- RI-016 (OPEN): my mutants ran in my own worktree. The sha256 of every build file was checked against commit 2181689 (not the main checkout) before and during every row. BASE exit 0 first, the same ids on every row, and hashes re-checked after the run. 130 < MUTANT_BASE_FROM (131), so no `Mutant base:` line is required.
- RI-002: no value is defaulted. The two new grep hits are judged above.
- RI-004/RI-005: 03's Self-check arithmetic matches the measured results: F1 none, F2 round 4, F4 round 5 only, F5 round 4 only, the 122 real run round 4: I2, I3, and `--log I2 122` refused as round 5.
- RI-006: every count in this file is pasted from a command (the pytest lines and the runner's ROWS lines).
- RI-007: this item's guardrail. The person's go-ahead now has a dated form, a report line and a `--log` refusal. No line was written for 122.
- RI-008: the python3.11 compile is clean. The compile test ran with 3.11 (3.10 is absent).
- RI-009: work happened only in my own mkdtemp dir and worktrees, with no `git stash`.
- RI-010: the loop-limit duty has a field and a check.
- RI-012: fullmatch on column-0 "out" rows only. The in-text negatives are N3b and N10.
- RI-015: every mutant/probe command set PYTHONDONTWRITEBYTECODE=1 and a mkdtemp PYTHONPYCACHEPREFIX (env line above). The `nd.py` probe was run with `-I -B` and imports no repo code.

## Pipeline line (step 2)
check_pipeline line: `130: awaiting A1 (FULL)` (run after 06, 07 and my --log line were written; the whole run exits 1 for the expected I3 FAIL: 122, A1 FAIL: 126 and LOOP LIMIT: 122 only; INCOMPLETE, SKIPPED, LOG TIME, LOG BATCH name no 130; STASH none)

## Sent back / sent to Audit
PASS: sent to Audit (07-audit-task.md). Nothing is sent back.

Guardrail status (for A1 to copy on main, item 036): RI-007: guardrail extended (130). A person-dated `Loop limit: round <N> allowed (person, <date>)` line in request.md is required for every round past 3; it is reported as LOOP LIMIT (exit 1) and refused by `--log`. I3 re-ran it: 34 distinct mutants, 32 killed (31 on the subset plus `x-log-count-all-agents` on the whole file), 2 measured EQUIVALENT. RI-010: the duty has a field and a check, with no new occurrence. RI-016: OPEN, unchanged.
