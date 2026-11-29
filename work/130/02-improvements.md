# 02 Improvements - 130
## What past logs say
- No earlier item covers how the loop-limit go-ahead is recorded. I grepped logs/ for "round 4", "Allow round", "loop limit", "relayed" and "hearsay" (case-insensitive). The only hits are the 122/130 lines R1 cites: logs/audit/2026-11-28.md L117 and L121, logs/audit/2026-11-29.md L16, L36 and L111, logs/efficiency/2026-11-29.md L4, and the RI-010 status line in logs/recurring-issues.md L121.
- logs/audit/2026-11-29.md L36: "05 r4 L31 and 06 r4 L346 record the person's OK only as relayed by the orchestrator ('I did not see the card myself'). I cannot verify it from the repo -> 130 (EFFICIENCY). Not counted as an error." L16: "(Inbox step run by the orchestrator today; results as relayed.)". This item exists because the record is hearsay. A format check alone does not remove that (AGAINST 1).
- RI-007 (person-only decisions) and RI-012 (anchored matches, never a substring) are the patterns to copy. Item 105 already put the dated person form in one helper, `_person_dated` (scripts/check_pipeline.py L662-671). Its docstring states the known gaps: "a format check on the documented form, not proof of who wrote it", `person` is case-sensitive, the date is not validated, and `\d` matches non-ASCII digits. 105's R2 (work/105/02 AGAINST 3) made the same "format gate, not proof" point. 130 inherits all of these.
- RI-010's root cause fits this item: "some step duties exist only in the agent text; the template has no field for them and no script checks them". run-item.md L15 "Stop after 3 loops on the same step and report to the person." is such a duty: there is no field and no check.
- R1 open question 5 / F9 said the R-step counts were UNVERIFIED. **I measured them on this checkout** with a grep of `| R[123] | <ID> |` over all 29 logs/research files. Every item has at most 1 line per R step, with two exceptions: 001 R3 has 2 lines (both 2026-10-30) and 061 R3 has 2 lines (2026-11-13 and 2026-11-14). No R step has 3 or more. R3 should re-run this count. Together with R1's F9 for the I-steps (I1 max 3 for 002; I2 max 4, I3 max 4, both 122 only), a rule of "round >= 4 of any of the six steps needs the line" flags exactly one item today: 122.
- I re-read the code R1 cites. `SEND_BACK` is at L522, `PERSON_DATED` at L582, `LOG_LINE` at L609 (`(\d{3})` ID, `\d{2}` times), `FAST_BY_PERSON` at L610, `_sent_back` at L1340-1360 (returns a bool only), and `_round_refusal` at L1381-1431. One correction to R1: `_md_lines` is defined at L705. L1376 is a call to it, inside `_first_verdict` (L1363-1378). `_first_verdict` is the existing reader that takes "the first column-0 line outside code fences and HTML comments" and anchors its match. A `Loop limit:` reader can reuse it.

## 3 ways FOR
1. **Use the same form and the same anchored check as FAST and Waived. Pin the boundary at round 4 (R1 reading (a)).**
   - Reasoning chain: run-item already has two person-only lines with a fixed form: `Scope: FAST (person, <date>)` (L10, item 042) and `Waived: ... (person, <date>: <why>)` (L10, items 031/105). The loop limit is the only person-only decision in run-item with no form (L15). Adding `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` closes that gap with a shape A1 and I3 already know how to check.
   - Boundary: the person was asked after 3 send-backs and before round 4 (logs/audit/2026-11-28.md L117 and L121). The Done line says "122's round 4 (and any round 5) carries the line". So the rule is "round N of step S with N >= 4 needs a line naming round N". The request's "send-backs ... exceed 3" is off by one: 3 send-backs give round 4, and 3 > 3 is false. I recommend that I1 rewords the rule text to "a 4th or later round of one step" and that the code comment cites logs/audit/2026-11-28.md L117.
   - Fixtures:
     - 4 I2 lines (3 send-backs) and no line: flagged. This is the boundary row the request's own fixture does not pin (01 Numbers).
     - 3 I2 lines: not flagged.
     - 5 I2 lines with a line for round 4 only: flagged for round 5. One line per round, matching "any round 5" in the Done line.
     - 4 I2 lines with the dated line: not flagged.
   - Match each candidate line with `re.fullmatch` on a column-0 line outside code fences (the `_md_lines` "out" state, L705). Use `[0-9]+` for N and `[0-9]{4}-[0-9]{2}-[0-9]{2}` for the date, never `\d`. RI-012 requires this, and so does item 122's "ASCII digits only" (L487-489 per R1 F6). Then a fenced example line, an indented quote, or `round ٤` cannot count.
2. **Count the receiving step's own log lines, not send-backs. This can be computed today, covers A1 FAIL, and the measured impact is 1 item.**
   - Reasoning chain: no log line names a send-back's target. `_sent_back` (L1340-1360) returns only a bool, and 06's `Sent back to:` is overwritten each round (R1 F7). So "send-backs to I2" cannot be counted from the repo. "Rounds of I2" can be: it is the number of well-formed `| I2 | <ID> |` lines (LOG_LINE L609 + LOG_FORMAT). That count already includes the A1 FAIL round, which has no I-log line of its own (R1 F8: 122's 4 send-backs to I2 = 4 I2 lines, so round 4 is the 4th line).
   - Measured impact: I-steps only 122 (R1 F9), R-steps none (max 2, my grep above). So the rule can cover all six agents, with no `*_FROM` floor and no LEGACY list, and still flag nothing but 122. Items 002 (I1 3), 069 and 070 (I2 3) sit at the limit and are not flagged.
   - Covering all six agents now avoids a second item when an R3 BLOCKED loop first reaches round 4. Today that would pass silently.
3. **Refuse at write time in `--log`, as well as reporting, and keep the line in request.md so it exists before the round runs.**
   - Reasoning chain: item 090's `_round_refusal` (L1381-1431) already refuses a `--log` line that breaks round order. Adding "refuse the 4th-or-later line of agent S for an item unless request.md has `Loop limit: round <N> allowed (person, <date>)` for N = this line's round" stops the round from being logged. The alternative is a report line that A1 reads after the fact. This is R1 option (iii), and it matches RI-007 practice that person-only gaps exit 1 (SKIPPED). The report entry (R1 Q4, e.g. `LOOP LIMIT: <ID> <agent> round <N> (no Loop limit line)`) should also exit 1, because it marks a person-only decision missing, like SKIPPED.
   - Placement: I recommend request.md, next to `Waived:`, and not "the step file that starts the round" (05 for an I2 round).
     - run-item L10 says request.md is where person-only lines are kept and "which the person sees in review".
     - The orchestrator writes it when the person answers, before I2 runs. A write-time check then has something to read when I2 logs.
     - In 05 the line would be typed by I2, the agent whose round is being allowed, from the orchestrator's message. That is the exact hearsay in 05 L31 ("I did not see the card myself").
     - It also keeps one reader for one file, instead of scanning every round section of a 1900+ line 05 with fenced blocks.
   - If the person prefers the request's wording (the line in 05/06), the check must read every column-0 out-of-fence line of that file. `_first_verdict`'s first-line-only rule (L1376) would miss rounds after the first.

## 3 ways AGAINST
1. **It is a format check, not proof. For 122 it would turn relayed prose into a line that looks verified.**
   - Reasoning chain: `_person_dated`'s docstring (L666) already says the dated form is "not proof of who wrote it". For 122 the person's answer ("Allow round 4", 2026-11-29 20:25 UTC) is known only through the orchestrator (05 L31, 06 L346, logs/audit/2026-11-29.md L36). The decision card is not in the repo (R1 F2, UNVERIFIED).
   - If the orchestrator or I2 writes `Loop limit: round 4 allowed (person, 2026-11-29)` into 122's files, check_pipeline goes quiet. But the evidence is no stronger than the prose A1 flagged, and it is now harder to see that it is hearsay.
   - Mitigations:
     - (a) The docstring and the report say "format check, not proof" in 105's words.
     - (b) 122's line is added in the PR #42 commit range, so the person sees it in review. The PR body names it as "please confirm: you allowed 122 round 4 on 2026-11-29".
     - (c) A pointer field the person controls (R1 option ii) is UNVERIFIED. I found nothing in the repo showing that the decision card has a stable URL, so do not require one in this item.
2. **"Rounds = log lines" is a proxy. Some loops are not logged, and "loop" is still undefined in run-item.**
   - Reasoning chain: run-item L17 step (3) says that when R3's check_handoff prints FAIL, the orchestrator "write[s] no log line ... send[s] the item back to R3 with the output (one loop on R3)". That is a loop by run-item's own words, but it leaves no R3 line. So a 4th R3 loop of that kind is never counted.
   - The count also assumes exactly one line per step per round. This holds for 122 (4 I2 lines, 4 rounds, R1 F8), but no check enforces it. `--log` refuses some out-of-order lines (item 090), and I did not verify that it refuses a second line of the same step in one round. If it does not, a stray duplicate line would raise the round count and give a false flag (fails safe, but noisy).
   - Guardrail: I1 should define "loop" in run-item L15 as "a round of one step = one well-formed log line of that step for the item" and say that unlogged check_handoff loops are not counted. Editing run-item.md is a RULE_PATHS change (item 049 `RULES BRANCH:`) that needs the person's OK in PR review.
3. **Cost and branch risk: more code in a large checker, plus a back-dated edit to an open item on PR #42.**
   - Reasoning chain: the item adds a regex, a reader, a report entry and a `--log` refusal branch to scripts/check_pipeline.py, plus fixtures. It also changes two rule files (run-item.md and, if the line goes in request.md, templates/request.md), and both are RULES BRANCH files.
   - The Done line also needs 122's round 4 line, which means editing work/122 while PR #42 (daily-fixes/2026-11-28, e320e06) is open. This branch contains PR #42, so the edit lands here. If #42 is merged first, the edit is a follow-up to 122. Item 053 forbids that only once 122's 07 has `A1 result: PASS`, which it does not yet have, but the order matters.
   - If round 5 runs before 130 is built, round 5's I2 `--log` line passes under the old code, and the line would again be added afterwards.
   - A write-time refusal also fails closed. A mistyped line (`(Person, ...)`, `round four`, a fenced copy) blocks the orchestrator mid-item. The refusal message must print the exact expected form, as the SKIPPED message for 105 was asked to (work/105/02 AGAINST 1).

## Findings by language
Random languages this cycle: none (N/A)
Languages: N/A (no new external claims). 130 is an EFFICIENCY change to run-item.md, check_pipeline.py and its tests: a person-dated line, a count of log lines, and a refusal. It adds or changes no fee, market rule or statistic. The only outside facts (Python `re` anchoring and `\d` matching Unicode digits) are already sourced in 01 F6 from docs.python.org, and this review adds none.

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| All 7 | N/A (no new external claims) | - | - | - |

## Holes to watch out for (summary)
- **Off by one.** The rule is round >= 4 (3 send-backs). It is not "send-backs > 3". Pin it with a 4-line fixture that has no line (flagged) and a 3-line fixture (not flagged). A mutant `>= 5` or `> 4` must fail a named test.
- **One line per round.** A round-4 line must not excuse round 5. The fixture is 5 lines + a round 4 line only, which must be flagged. Kill a mutant that accepts any `Loop limit:` line regardless of N, and one that accepts N <= round.
- **Anchored and ASCII.** Use `fullmatch` on column-0, out-of-fence lines (`_md_lines`, L705). Use `[0-9]` for N and the date, never `\d`. Use case-sensitive `person`. Negative rows:
  - a fenced copy
  - an indented copy
  - `(Person, ...)`
  - `(I2, 2026-11-29)`
  - `(person)` with no date
  - `round ٤`
  - the line quoted inside other text
- **Count per agent per item, only from well-formed lines.** Count LOG_LINE + LOG_FORMAT fullmatch lines, the same reader as `_sent_back`. A malformed line must not count as a round, and it must not hide one either (it is already INCOMPLETE). An unreadable log file must give "not checked", never "none" (RI-014 practice).
- **Open branches.** The report must also run in the OPEN BRANCHES / BRANCH path, or say it does not. I did not read whether `open_branches` copies a branch's logs/ into its scratch dir: UNVERIFIED. If it does not, a branch item past the limit is invisible until merge.
- **122's line must come from the person, not this file or R1's brief** (R1 Q8). If the person confirms in PR review, date the line with the decision date the person gives. If not, leave 122 flagged and list it for the person. Do not type 2026-11-29 from the relayed message as if it were the person's record.
- **Measured counts to re-run (R3).**
  - R steps: max 2 (001 R3, 061 R3), from my grep of logs/research.
  - I steps: I1 max 3 (002); I2 and I3 max 4 (122 only), from R1 F9.
  - Expected flags today with no 122 line: 122 I2 round 4 and 122 I3 round 4. Both reach 4 lines, so the I3 round needs its own line too. The request names only I2, so I1 must decide whether one line covers the round across steps or each step needs its own.

Log fields: 3 for / 3 against | languages: N/A
