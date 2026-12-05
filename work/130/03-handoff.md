# 03 Research hand-off - 130
Status: READY

Scope: FULL (request.md L3), so no 07-audit-task.md from R3. The item adds code (scripts/check_pipeline.py, tests), which FULL allows (item 062 not triggered).

Recurring issues checked (item 013), open or ESCALATED first:
- RI-001 (ESCALATED): every filter rule in the map has a computed count in the Feasibility column (R3's own Grep over all log files, per ID and agent). No "always" or "every" without a count.
- RI-014 (OPEN): the new count uses no git. It reads logs/ through `_read` (via `_item_lines`). An unreadable log file or request.md gives "not checked", never "none" (Missing inputs). A shallow clone does not change it.
- RI-016 (OPEN): step 5 asks for a mutant table with an unmutated BASE row that exits 0 and collects the same test ids as every mutant row, plus a sha256 file check (124's proposal). The item number is 130 >= MUTANT_ROWS_FROM = 124 (check_pipeline.py L486), so 05 and 06 also need the `Mutant rows:` marker that matches the runner's fenced `ROWS <n>` line.
- GUARDED entries that also apply: RI-002 (an unknown count is never turned into "not flagged"), RI-004/RI-005 (Self-check below), RI-006 (totals are left to check_handoff), RI-007 (a person-only decision gets a checkable form), RI-010 (the duty gets a field and a check), RI-012 (fullmatch on column-0 lines outside fences, never a substring; ASCII `[0-9]`).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 1. 01 F1: the rule is one sentence, "Stop after 3 loops on the same step and report to the person." No line says how the answer is recorded or what a loop is | .claude/commands/run-item.md L15 (whole file read; repo grep for "loop limit", "3 loops", "Allow round" finds no rule text) | VERIFIED | - |
| 2. 01 F2: 05 L31 says the person allowed round 4 "per the orchestrator's task message ... I did not see the card myself" | work/122/05-build-report.md L31 | VERIFIED | - |
| 3. 01 F2: similar text at 05 L529 and L1921 | work/122/05-build-report.md L529 ("per the orchestrator's task message the person allowed it"), L1921 ("as relayed by the orchestrator") | VERIFIED | - |
| 4. 01 F2: 06 L346 "(decision card, 2026-11-29 20:25 UTC, as relayed by the orchestrator)" | work/122/06-verification.md L346 | VERIFIED | - |
| 5. 01 F2: the decision card is not in the repo, so its time and text are UNVERIFIED | grep "decision card" / "Allow round 4": hits only in work/122/05, 06 and logs/audit | VERIFIED | The card's text and time stay unverified. They are not used anywhere in the map. |
| 6. 01 F3: audit L117 "3 send-backs to I2 = loop limit (run-item.md): stopped, asked the person." L121 "(2) 122: allow round 4 (tests only) or drop it from #42." | logs/audit/2026-11-28.md L117, L121 | VERIFIED | - |
| 7. 01 F3: so round 4 is the first round that needs the person's OK | L117 (the stop came after 3 send-backs, before I2's 4th line at 21:02) | VERIFIED | - |
| 8. 01 F4: 06 L584 and L622 say round 5 needs the person's OK | work/122/06-verification.md L584, L622 | VERIFIED | - |
| 9. 01 F5: `FAST_BY_PERSON` is at L610 with `re.M`. classify uses `.search` at L805, so any column-0 Scope line counts | scripts/check_pipeline.py L610, L805 | VERIFIED | - |
| 10. 01 F5: `WAIVED_LINE` L581, `WAIVE_BUILD_BY_PERSON` L575, `PERSON_DATED` L582 and `_person_dated` L662-671 read the first Waived line only and use `.match`. The docstring gaps are quoted correctly (L666-668) | scripts/check_pipeline.py L575-582, L662-671 | VERIFIED | - |
| 11. 01 F6: with MULTILINE, `^` matches at the start of each line | https://docs.python.org/3/library/re.html (re.MULTILINE) | VERIFIED | - |
| 12. 01 F6: `re.match` matches only at the start of the string, even in MULTILINE mode | https://docs.python.org/3.11/library/re.html (re.match note) | VERIFIED | - |
| 13. 01 F6: in str patterns `\d` matches any Unicode Nd digit unless ASCII is set | https://docs.python.org/3/library/re.html and 3.11 (`\d`) | VERIFIED | - |
| 14. 01 F6: item 122 uses `[0-9]` for counts ("ASCII digits only") | scripts/check_pipeline.py L487-489 | VERIFIED | - |
| 15. 01 F6: `re.prefixmatch` is in the current docs but not in 3.11. The repo keeps `re.match` (L665) | 3/library/re.html ("Added in version 3.15"); 3.11 page has no "prefixmatch"; check_pipeline.py L665 | VERIFIED | Note: added in 3.15. `re.fullmatch` (since 3.4) is fine for the project's minimum, 3.10. |
| 16. 01 F7: `SEND_BACK` is at L522 | scripts/check_pipeline.py L522 | VERIFIED | - |
| 17. 01 F7: `_sent_back` (L1340-1360) returns a bool only | scripts/check_pipeline.py L1340-1360 | VERIFIED | - |
| 18. 01 F7: `_round_refusal` (L1381-1431) orders steps but does not count rounds | scripts/check_pipeline.py L1381-1431 | VERIFIED | - |
| 19. 01 F7: no log line names a send-back target. The I3 format is at L591. `Sent back to:` is read from the first line only (L549, L37-41). A1 FAIL lives in 07 | scripts/check_pipeline.py L37-41, L549, L591, L1357-1360 | VERIFIED | - |
| 20. 01 F7: the rounds of S can be counted as the number of S's *well-formed* log lines | scripts/check_pipeline.py L465 (LOG_CHECK_FROM = 45), L1528-1552 (`_item_lines`: "a malformed line still marks when a step logged") | fixed | Count every LOG_LINE-shaped line of S for the item (`_item_lines`), whatever its fields. Below item 045 a malformed line is not INCOMPLETE, so dropping it would hide a round. Today the two counts are the same (every 122 line fits its format). |
| 21. 01 F8: 122 has I1 1 line (11-28 23:44); I2 4 (00:46, 02:20, 03:19, 21:02); I3 4 (FAIL 01:00, PASS 02:31, FAIL 03:55, FAIL 21:35) | logs/implementation/2026-11-28.md L17; 2026-11-29.md L12-21 | VERIFIED | - |
| 22. 01 F8: the A1 FAIL between I3 PASS r2 and I2 r3 is in 07 and logs/audit, not in the I3 log | work/122/07-audit-task.md L12; logs/audit/2026-11-28.md L117 | VERIFIED | - |
| 23. 01 F8: 4 send-backs to I2 so far. Round 4 came after 3 of them | the counts above (I3 r1, A1, I3 r3 before 21:02; I3 r4 at 21:35 after it) | VERIFIED | - |
| 24. 01 F9: I2 has at most 4 lines per item (122 only), 3 for 002, 069 and 070, and at most 2 for every other item | R3 Grep `^\d{2}:\d{2} \| I2 \| \d{3}` over all 29 logs/implementation files, counted per ID | VERIFIED | - |
| 25. 01 F9: I3 has at most 4 lines per item (122 only) | same Grep for I3 (002, 069 and 070 have 3) | VERIFIED | - |
| 26. 01 F9: I1 has at most 3 lines per item (002) | same Grep for I1 | VERIFIED | - |
| 27. 01 F9: R-step counts UNVERIFIED; logs/research has 364 lines in 27 files | R3 Grep count of `\| R[123] \| \d{3} \|` per file | fixed | 364 lines in 27 files was true before 2026-11-29.md got lines. Today it is 373 lines in 28 files. R-step counts are now measured: R1 and R2 have at most 1 line per item, R3 at most 2 (001, 061). |
| 28. 01 Numbers: reading (a) "round N >= 4 needs the line" fits F3 and the Done line. Reading (b) "send-backs > 3" does not flag round 4 (3 > 3 is false) | arithmetic; request.md L7, L17 | VERIFIED | The map uses (a). |
| 29. 01 Numbers: under (a), 1 item is flagged today (122). 002, 069 and 070 are at the limit (3 >= 4 is false) | counts in rows 24-27 | VERIFIED | The same result holds for all six agents (row 37). |
| 30. 01 Read first: no earlier item covers loop-limit recording; the only grep hits are the 122/130 lines listed | R3 grep of logs/ and work/ | fixed | The list leaves out logs/audit/2026-11-29.md L116 ("Allow round 5 ... confirm in PR #42 that you allowed round 4"), which is also a 122 line. work/086/02 L49 and work/065/04 L68 mention loops but not how a go-ahead is recorded. The claim holds. |
| 31. 01 Q7: 122's 05/06 are on PR #42 (e320e06). 122 is not complete, so item 053 does not apply | request.md L9; logs/audit/2026-11-29.md L35; work/122/07 L12 (only `A1 result: FAIL`) | VERIFIED | - |
| 32. 02: the only grep hits for "round 4", "Allow round", "loop limit", "relayed", "hearsay" are 11-28 L117, L121; 11-29 L16, L36, L111; efficiency L4; RI L121 | R3 Grep, case-insensitive, over logs/ | fixed | It also hits logs/audit/2026-11-29.md L35 ("round 4") and L116 ("Allow round", "round 4"). |
| 33. 02: audit L36 (hearsay, "-> 130 (EFFICIENCY). Not counted as an error.") and L16 ("results as relayed") are quoted correctly | logs/audit/2026-11-29.md L16, L36 | VERIFIED | - |
| 34. 02: 105's R2 made the "format gate, not proof" point (AGAINST 3) | work/105/02-improvements.md L36-37 | VERIFIED | - |
| 35. 02: RI-010's root cause is "some step duties exist only in the agent text; the template has no field for them and no script checks them" | logs/recurring-issues.md L122 | VERIFIED | - |
| 36. 02: R-step lines measured over "all 29 logs/research files": at most 1 per R step, except 001 R3 (2) and 061 R3 (2) | R3 Grep `^\d{2}:\d{2} \| R[123] \| \d{3}` | fixed | The counts are right. There are 28 logs/research files (2026-10-30 to 2026-11-29, no 11-08, 11-22 or 11-23), not 29. |
| 37. 02: "round >= 4 of any of the six steps" flags exactly one item today: 122 | rows 24-27, 36 | VERIFIED | 1 of the 130 IDs (001-130) that have log lines. |
| 38. 02: re-read line numbers: SEND_BACK L522, PERSON_DATED L582, LOG_LINE L609 (`(\d{3})` ID, `\d{2}` times), FAST_BY_PERSON L610, _sent_back L1340-1360, _round_refusal L1381-1431 | scripts/check_pipeline.py | VERIFIED | - |
| 39. 02: correction to R1: `_md_lines` is defined at L705. L1376 is a call to it inside `_first_verdict` (L1363-1378) | scripts/check_pipeline.py L705, L1363-1378 | VERIFIED | - |
| 40. 02: a `Loop limit:` reader can reuse `_first_verdict` | scripts/check_pipeline.py L1363-1378 (keyed to VERDICT_OF agents; returns the first labelled line only) | fixed | `_first_verdict` cannot be reused: it reads one line and only for R3/I1/I3. The reader must walk every `_md_lines` "out" row of request.md (02 FOR 3 says this too). |
| 41. 02 FOR 1: the loop limit is "the only person-only decision in run-item with no form" | run-item.md L15 ("only the person drops or clears a stash entry") | fixed | It is one of two. The person-only stash drop (L15) has no recorded form either. That one is out of scope here. |
| 42. 02 FOR 2: "122's 4 send-backs to I2 = 4 I2 lines, so round 4 is the 4th line" | rows 21-23 | fixed | WRONG as written. 3 send-backs (I3 r1, A1, I3 r3) came before the 4th I2 line. The 4th send-back (I3 r4, 21:35) opens I2 round 5, which has no line yet. Rounds of S = 1 + send-backs before it, when there is one line per round. |
| 43. 02 FOR 2: 002 (I1 3), 069 and 070 (I2 3) sit at the limit and are not flagged | rows 24, 26 | VERIFIED | 002, 069 and 070 also have I3 = 3, and are not flagged either. |
| 44. 02 FOR 3: `_round_refusal` already refuses out-of-order `--log` lines. A person-only gap exits 1 (SKIPPED) | scripts/check_pipeline.py L1381-1431, L25-27 | VERIFIED | - |
| 45. 02 FOR 3: run-item L10 says request.md lines are what "the person sees in review" | run-item.md L10 | VERIFIED | - |
| 46. 02 AGAINST 1(c): nothing in the repo shows the decision card has a stable URL | grep "decision card": only work/122 prose | VERIFIED | No pointer field is required. |
| 47. 02 AGAINST 2: run-item L17 step (3) makes a check_handoff FAIL "one loop on R3" with no log line | run-item.md L17 | VERIFIED | Listed as a known gap in the map. |
| 48. 02 AGAINST 2: not verified whether `--log` refuses a second line of the same step in one round | scripts/check_pipeline.py L1449-1460 (write_log), L1404-1431 (rule c refuses only a *later* step) | fixed | R3 read the code: it is not refused. Without a send-back, only a later step file blocks it. In a sent-back round, rule (c) refuses later steps only. So a duplicate line raises the count. This fails safe (an extra flag) and is pinned by fixture F12. |
| 49. 02 AGAINST 2: editing run-item.md is a RULE_PATHS change (RULES BRANCH) that needs the person's OK in review | scripts/check_pipeline.py L562 | VERIFIED | templates/ is also in RULE_PATHS. |
| 50. 02 AGAINST 3: item 053 forbids editing work/122 only once 122's 07 has `A1 result: PASS`, which it does not yet have | work/122/07 L12; run-item.md L19 | VERIFIED | - |
| 51. 02 AGAINST 3: "This branch contains PR #42, so the edit lands here" | this checkout has e320e06's text (06 L584, L622; 05 L31); .git/HEAD = daily-fixes/2026-11-29 | fixed | Content checked only. R3 has no shell and did not check ancestry, so map step 0 runs `git merge-base --is-ancestor e320e06 HEAD`. |
| 52. 02 AGAINST 3: 105's R2 asked for the refusal message to print the expected form (AGAINST 1) | work/105/02-improvements.md L27-30 | VERIFIED | - |
| 53. 02 Holes: UNVERIFIED whether `open_branches` copies a branch's logs/ | scripts/check_pipeline.py L1892-1905 | fixed | It does not. Only `work/<item>/` files are written into a TemporaryDirectory before `classify`. So the log count is for HEAD only. Branch items are checked when their branch is HEAD. The map states this gap in the docstring and pins it. |
| 54. 02 Holes: count only well-formed lines; a malformed line "is already INCOMPLETE" | scripts/check_pipeline.py L465, L1528-1552 | fixed | INCOMPLETE checks formats only from item 045 on. The map counts every LOG_LINE-shaped line (row 20). |
| 55. 02 Holes: expected flags today with no 122 line: 122 I2 round 4 and I3 round 4 | rows 21, 25 | VERIFIED | This gives one entry: round 4 (I2, I3). One line per round N covers every step at N (map step 2). |
| 56. 02: no new external claims; languages N/A | 01 F6 and 02 body | VERIFIED | - |
| 57. request.md: main's run shows 122 only as `BRANCH FAIL` (information) | logs/audit/2026-11-29.md L23 | VERIFIED | - |
| 58. 02 AGAINST 1(b): 122's line "is added in the PR #42 commit range" by the team, and the PR body asks the person to confirm | orchestrator task for this R3 run: a `Loop limit:` line for 122 must come from the person in PR #42 review | removed | Dropped. This item writes no line for 122 (map step 7). |
| 59. 01 Q7: add the round 4 line to 122's 05 (an edit inside another open item) | same as row 58; also 02 FOR 3 (a line in 05 is typed by the agent whose round is allowed) | removed | Dropped. The line goes in request.md and only from the person. 122 is not edited by 130. |

**Totals:** 59 rows checked → **45 VERIFIED as-is**, **12 fixed**, **2 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
- Row 58: 02 AGAINST 1 mitigation (b), the team adds 122's `Loop limit:` line in the PR #42 commit range. Why: the line must come from the person in PR #42 review, not from this item or from a relayed message.
- Row 59: 01 Q7, add the round 4 line to work/122/05. Why: same reason. Also, a line in 05 would be typed by I2, the agent whose round is being allowed. That is the hearsay this item exists to remove (02 FOR 3).

## Implementation map
Rule used throughout. A "round" of step S for an item is one LOG_LINE-shaped line `HH:MM | S | <ID> | ...` in logs/research or logs/implementation (`_item_lines`). With k such lines, rounds 4..k (LOOP_LIMIT = 3, run-item L15; boundary from logs/audit/2026-11-28.md L117) each need a line of this form in work/<ID>/request.md:

`Loop limit: round <N> allowed (person, <YYYY-MM-DD>)`

One line for round N covers every step's Nth round. It is a format check, not proof of who wrote it (105's wording). It is written only from the person's own words, never from a relayed agent message.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 0 | Preconditions, no file change. (a) `git merge-base --is-ancestor e320e06 HEAD` must exit 0, so this branch carries 122's round 4 files. (b) Build one at a time with every other item that edits scripts/check_pipeline.py or tests/test_pipeline_check.py (run-item L17). (c) `python3 scripts/check_pipeline.py` after `git fetch origin`; build on any RULES BRANCH it names (run-item L12). | git, this checkout | 3 command outputs pasted in 05 | 05 shows exit 0 for (a), and the build order for (b) | – |
| 1 | scripts/check_pipeline.py: `LOOP_LIMIT = 3` (comment cites run-item L15 and logs/audit/2026-11-28.md L117). `LOOP_LABEL = "Loop limit:"`. `LOOP_LINE = re.compile(r"Loop limit: round ([1-9][0-9]*) allowed \(person, ([0-9]{4}-[0-9]{2}-[0-9]{2})\)[ \t]*")`, used only with `.fullmatch` (RI-012), with ASCII `[0-9]` and never `\d`. `_loop_allowed(req_text)` returns (set of allowed N, count of bad lines). It looks at every `_md_lines` row whose state is "out" and whose line starts with `LOOP_LABEL` at column 0 (no strip). A row counts only if LOOP_LINE fullmatches it and `dt.date.fromisoformat(group 2)` does not raise; any other row with the label is a bad line. Lines that are indented, fenced, inside HTML comments, or have the label later in the text are never read. | request.md text | (set[int], int) | Unit tests on the forms in step 5 (negatives N1-N10) | – |
| 2 | scripts/check_pipeline.py: `loop_limit_items(logs=Path("logs"), work=Path("work"))` returns (entries, not_checked). It counts k(ID, agent) over `_item_lines(logs)` with no format filter. For each work/<ID>/ with request.md: needed = union over agents with k >= LOOP_LIMIT + 1 of range(LOOP_LIMIT + 1, k + 1); missing = needed - allowed. If missing is not empty, the entry is `<ID> (round <N>: <agents with k >= N>; ...; no \`Loop limit: round <N> allowed (person, <YYYY-MM-DD>)\` line in request.md (item 130))`. If there are bad lines, the entry is `<ID> (<n> Loop limit: line(s) not in the form ... (item 130))`. An unreadable request.md gives `<ID> (not checked: work/<ID>/request.md unreadable; item 130)`. An unreadable log file gives not_checked = `<files> unreadable` (no entry is computed). All six agents are counted. There is no `*_FROM` floor and no LEGACY list. | logs/research/*.md, logs/implementation/*.md, work/*/request.md | entries list, not_checked | Fixtures F1-F12 (step 5). On this branch the real run gives exactly `122 (round 4: I2, I3; ...)` | 1 of 130 IDs flagged (122: I2 4 lines, I3 4 lines, so round 4). All IDs 001-130 with log lines were checked, 2026-10-30 to 2026-11-29. Method: R3 Grep `^\d{2}:\d{2} \| <agent> \| \d{3}` for each of the 6 agents over logs/research (28 files) and logs/implementation (29 files), counted per ID. Highest other counts: I1 3 (002); I2 3 (002, 069, 070); I3 3 (002, 069, 070); R3 2 (001, 061); R1 and R2 1 each. Empty result is `LOOP LIMIT: none`. |
| 3 | scripts/check_pipeline.py `main()`: print `LOOP LIMIT: <entries joined by ", "  or none>` right after the `A1 FAIL:` line. Print `LOOP LIMIT: not checked (<files> unreadable; item 130)` when not_checked, never `none`. Exit 1 for any entry or not checked (a person-only gap, like SKIPPED, RI-007). Add a module docstring paragraph listing: the rule; one line per round; one line covers all steps at N; format check, not proof; `person` is case-sensitive; the date is validated; known gaps: (i) HEAD only, because open_branches copies only work/<item>/ (L1892-1905), so OPEN BRANCHES has no LOOP LIMIT; (ii) unlogged check_handoff loops on R3 (run-item L17 step 3) are not counted; (iii) a duplicate same-step line counts as a round (fails safe). | output of step 2 | one report line, exit code | F1-F12 assert the line text and the exit code. A test asserts the docstring names gaps (i)-(iii) by their item references | – |
| 4 | scripts/check_pipeline.py `write_log`: after the format and request.md checks and the 086/090 checks, compute n = k(item, agent) + 1. If n >= LOOP_LIMIT + 1 and n is not in `_loop_allowed(request.md)`, refuse with exit 2 and write nothing. The message prints the exact form with n filled in: `--log refused: this would be <agent> round <n> of work/<ID>, past run-item's 3-loop limit; the person's go-ahead goes in work/<ID>/request.md as "Loop limit: round <n> allowed (person, <YYYY-MM-DD>)" (item 130)`. An unreadable log file or request.md also refuses ("round not counted"), never a pass. | logs/, request.md | exit 2 or the written line | Tests L1-L4 (step 5) | Today a next line would be refused for: 122 I2 and I3 (k = 4, so n = 5, no line); 002 I1/I2/I3 and 069/070 I2/I3 (k = 3, so n = 4). Every other (ID, agent) has k <= 2, so n <= 3 and it is allowed. Same Grep as step 2. |
| 5 | tests/test_pipeline_check.py (tmp_path fixtures, no repo data). Report: F1 3 I2 lines, no line → no entry. F2 4 I2 lines, no line → round 4 entry, exit 1. F3 4 I2 lines plus a round 4 line → no entry. F4 5 I2 lines plus a round 4 line only → round 5 entry only. F5 5 I2 lines plus a round 5 line only → round 4 entry only. F6 (request's Done fixture) I2 x5, with 4 send-backs (I3 FAIL x3 plus a 07 `A1 result: FAIL`), no line → rounds 4 and 5. F7 4 I2 + 4 I3 lines plus one round 4 line → no entry. F8 4 R3 lines → entry (all six agents). F9 a correct line in 05, not request.md → entry. F10 3 good + 1 malformed I2 line → entry. F11 unreadable log file → `LOOP LIMIT: not checked`, exit 1, never `none`. F12 4 I2 lines in one round with no send-back (duplicates) → entry. F13 another ID's lines do not count. F14 a branch item with 4 lines is not reported (gap i, pinned). Negative forms N1-N10 (each with 4 I2 lines, still flagged): fenced copy; indented copy; inside an HTML comment; `(Person, ...)`; `(I2, 2026-11-29)`; `(person)` with no date; `round ٤`; `round 04`; date `2026-13-45`; text after `)`. Also the line quoted mid-sentence, which is not read. N4-N6 and N7-N10 give the bad-line entry. --log: L1 `--log I2` as the 4th I2 line with no line → exit 2, nothing written, form printed. L2 the same with a round 4 line → written. L3 with a round 5 line only → refused. L4 `--log I3` 4th line with a round 4 line → written. Mutant table (runner with BASE row exit 0 and the same ids, `Mutant rows:` = fenced `ROWS n`), at least: `>= 4` → `>= 5`; `> 4`; only round k checked; any line accepted regardless of N; `[0-9]` → `\d`; fullmatch → match and → search; "out" state test dropped; startswith → `in`; case-insensitive person; fromisoformat dropped; format filter added to the count; exit 1 dropped; --log refusal removed. | step 1-4 code | tests, mutant table in 05 | Every listed mutant is killed by a named test, or stated EQUIVALENT with a reason. The suite passes except `test_repo_pipeline_has_no_skipped_items`, whose expected failure names `I3 FAIL: 122` and `LOOP LIMIT: 122` only | F2 4 > 3 flagged; F1 3 not; arithmetic in Self-check |
| 6 | .claude/commands/run-item.md L15: after "Stop after 3 loops on the same step and report to the person." add: "A loop is one round of a step, i.e. one log line of that step for the item; check_handoff loops with no log line are not counted. A 4th or later round of any step runs only after the person's own answer is recorded in request.md as `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)`, one line per round, never copied from a relayed message; `check_pipeline.py` reports a missing line as LOOP LIMIT and `--log` refuses the round (item 130)." templates/request.md: add the comment `<!-- Optional, one per round past 3: Loop limit: round <N> allowed (person, <YYYY-MM-DD>) (item 130). Only from the person's own words. -->` after the Waived comment. Both are RULE_PATHS: the PR description names them for the person's OK. | rule files | 2 edited rule files | A test reads run-item.md and templates/request.md and asserts the form string equals the one in the LOOP_LINE docstring/hint. The template comment is inside `<!-- -->`, so `_md_lines` drops it (asserted by N3) | – |
| 7 | No edit to work/122. After the build, this branch's `check_pipeline.py` prints `LOOP LIMIT: 122 (round 4: I2, I3; ...)` and exits 1 (it already exits 1 for `I3 FAIL: 122`). 05 lists it under "For the person": in PR #42 review, write (or confirm by your own words) `Loop limit: round 4 allowed (person, <your date>)` in work/122/request.md, and round 5 if you allow it. Until then `--log I2 122` for round 5 is refused. | real repo | 05 note | A real-repo run pasted in 05 shows exactly that one LOOP LIMIT entry | 1 entry (row 37 count) |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| logs/research/*.md, logs/implementation/*.md (`_item_lines`, steps 2 and 4) | An unreadable file (not UTF-8, a directory, no permission) | `LOOP LIMIT: not checked (<files> unreadable; item 130)`, exit 1 (also on UNREADABLE). `--log` refuses with "round not counted". Never `none` and never an allowed round. |
| logs/ folders missing entirely | No log lines | k = 0 for every agent, so nothing is needed. This is a real zero (no rounds ran), not a default. |
| work/<ID>/request.md (`_loop_allowed`) | Unreadable | `<ID> (not checked: work/<ID>/request.md unreadable; item 130)`, exit 1. `--log` refuses. |
| work/<ID>/request.md | Missing | The item is not listed (main lists only folders with request.md, L2518). Its log lines are ORPHAN LOG or `--log` refuses (no request.md, L1446). |
| The `Loop limit:` line | Absent for a needed N | Entry `round <N>: <agents>; no ... line`, exit 1. Never treated as allowed. |
| The `Loop limit:` line | Present but not in the form, or the date is not a real date | Bad-line entry (`<n> Loop limit: line(s) not in the form ...`). That N is not allowed. |
| A log line's time (invalid HH:MM) | Not a valid stamp | Still counted as a round (the count does not use time). Ordering is 090's. |
| Open-branch logs | Not copied by open_branches | Not checked on OPEN BRANCHES (docstring gap i, F14). The item is checked when its branch is HEAD. |
| Unlogged loops (check_handoff FAIL on R3) | No log line exists | Not counted (gap ii). run-item.md states it. |

## Self-check
Re-derive every numeric threshold in the map from that step's "How we check it" formula, and run every worked example against the trigger of the rule it shows. Show the arithmetic.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| First round needing a line | needed = range(LOOP_LIMIT + 1, k + 1) | LOOP_LIMIT 3, so the first N is 3 + 1 = 4. Fits audit L117 (stop after 3 send-backs, before round 4) and the Done line ("round 4 ... carries the line") | holds |
| F1 (3 lines) | range(4, 4) | empty, so no entry | holds (not flagged) |
| F2 (4 lines, no line) | range(4, 5) - {} | {4}, so an entry. Mutant `>= 5`: range(5, 5) is empty, so F2 kills it | holds |
| F4 (5 lines, round 4 line) | range(4, 6) - {4} | {4, 5} - {4} = {5}, so a round 5 entry only. The "any line" mutant gives empty, killed | holds |
| F5 (5 lines, round 5 line) | {4, 5} - {5} | {4}. The "only the latest round" mutant gives empty, killed | holds |
| F6 (Done fixture, 4 send-backs) | rounds = 1 + send-backs, so 5 I2 lines; {4, 5} - {} | {4, 5}, flagged. Reading (b): 4 > 3, also flagged. So F2 is the fixture that pins the boundary | holds |
| F7 (I2 4 + I3 4, one round 4 line) | union {4} ∪ {4} - {4} | empty, no entry | holds |
| 122 real run | I1 1, I2 4, I3 4: {} ∪ {4} ∪ {4} - {} | {4}, one entry `122 (round 4: I2, I3; ...)` | holds |
| 122 send-back arithmetic | I2 round 4 = 1 + send-backs before 21:02 | 1 + 3 (I3 FAIL 01:00, A1 FAIL, I3 FAIL 03:55) = 4. The 4th send-back (I3 FAIL 21:35) makes the next I2 line round 5 | holds (row 42's fix) |
| 002 / 069 / 070 | k = 3 for I1 (002), I2, I3 | range(4, 4) is empty | holds (not flagged) |
| 001 / 061 R3 | k = 2 | empty | holds |
| --log L1 | n = k + 1 = 3 + 1 = 4 >= 4, 4 not in {} | refused, exit 2 | holds |
| --log 122 I2 next | n = 4 + 1 = 5 >= 4, 5 not in {} | refused until the person's round 5 line | holds |
| --log item with k = 2 | n = 3 < 4 | allowed, no request.md read needed | holds |
| N7 `round ٤` | `[1-9][0-9]*` against U+0664 (Nd) | no match, so a bad line. With the `\d` mutant it would match and int("٤") = 4 would allow it, so N7 kills that mutant | holds |
| N8 `round 04` | `[1-9]` against "0" | no match, so a bad line | holds |
| N9 date 2026-13-45 | regex `[0-9]{4}-[0-9]{2}-[0-9]{2}` matches; fromisoformat("2026-13-45") | ValueError (month 13), so a bad line, round not allowed | holds |

Rule text vs fixtures (item 121). Clauses of the step 3 docstring, the step 4 message and the step 6 run-item sentence:

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| c1 "a 4th or later round of any step needs the line" | F1, F2 | 3 not flagged, 4 flagged | holds |
| c2 "one line per round" | F4, F5, L3 | a round 4 line does not excuse round 5, and the reverse | holds |
| c3 "one line covers every step's Nth round" | F7, L4 | I3's 4th line is allowed by the round 4 line | holds |
| c4 "in request.md, column 0, outside fences and comments" | F9, N1, N2, N3, the quoted mid-sentence row | each one still flagged | holds |
| c5 "exact form; `person` case-sensitive; ASCII digits; real date" | N4-N10 | each one is a bad line or flagged | holds |
| c6 "a round is any log line of the step (no format filter)" | F10 | the malformed 4th line counts | holds |
| c7 "all six agents" | F8 | R3 with 4 lines is flagged | holds |
| c8 "unreadable means not checked, exit 1, never none" | F11 | not checked, exit 1 | holds |
| c9 "HEAD only; open branches not checked" (gap i) | F14 | no LOOP LIMIT for a branch item | holds (pinned known gap) |
| c10 "--log refuses and prints the form" | L1 (stderr contains the form with n = 4) | exit 2, nothing written | holds |
| c11 "unlogged check_handoff loops not counted" (gap ii) | F1 counts lines only. No fixture has loops without lines, because there is nothing to count | silent, then covered | add F15: R3 with 3 log lines and a 03 whose text names 2 more check_handoff loops → no entry (pins gap ii) |
| c12 "a duplicate same-step line counts" (gap iii) | F12 | 4 lines with no send-back are flagged | holds |
| c13 "only from the person's own words, never relayed" | no fixture can check who wrote it (format check, not proof) | silent, by design | stated in the docstring and run-item. Step 7 keeps 122 flagged until the person acts |

F15 (from c11) belongs to step 5's fixture list. I2 adds it with F1-F14.

`check_handoff output (run by the orchestrator 2026-11-29 23:40 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 2
fact-check rows: 59
totals line: 59 rows -> 45 as-is, 12 fixed, 2 removed
PASS
```
