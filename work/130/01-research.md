# 01 Research brief - 130

## Question
How can the person's go-ahead for a round past run-item's 3-loop limit be recorded so a script can check it, in the same way as `Scope: FAST (person, <date>)` (item 042) and person-dated waivers (items 031, 105)? And how can `scripts/check_pipeline.py` flag an item whose rounds of one step go past the limit with no such record? This item changes process and code only. It has no trading content.

Read first: logs/recurring-issues.md (RI-007, RI-010 2026-11-29 daily note "Loop-limit go-ahead not recorded in a checkable form -> 130", RI-012), logs/audit/2026-11-28.md L117 and L121, logs/audit/2026-11-29.md L35-36 and L111, logs/efficiency/2026-11-29.md L4, .claude/commands/run-item.md, work/122/05 and 06, scripts/check_pipeline.py. No earlier item covers loop-limit recording (grep of logs/ for "loop limit", "3 loops", "Allow round": the only hits are the 122/130 lines above).

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Repo facts are cited by file and line in this checkout (branch daily-fixes/2026-11-29). They are not URLs. Python behaviour is cited by URL.

F1. The rule is a single sentence: "Stop after 3 loops on the same step and report to the person." (.claude/commands/run-item.md L15). No line in run-item.md says how the person's answer is recorded or what counts as a "loop".

F2. Today the person's OK for 122 round 4 exists only in prose that I2 and I3 wrote from the orchestrator's message:
- work/122/05-build-report.md L31: "per the orchestrator's task message, the person allowed it (decision card, 2026-11-29 20:25 UTC: "Allow round 4"); I did not see the card myself." Similar text at L529 and L1921.
- work/122/06-verification.md L346: "(decision card, 2026-11-29 20:25 UTC, as relayed by the orchestrator)".
- The decision card itself is not in the repo, so its time and text are UNVERIFIED from here.

F3. A1 asked the person before round 4. logs/audit/2026-11-28.md L117 says "3 send-backs to I2 = loop limit (run-item.md): stopped, asked the person." L121 says "(2) 122: allow round 4 (tests only) or drop it from #42." So in practice the limit was applied after 3 send-backs: round 4 is the first round that needs the person's OK.

F4. Round 5 is pending. 06 L584: "Because this would be round 5, past the loop limit again, the person decides whether it runs." L622 says the same ("needs the person's OK").

F5. Existing person-dated forms in check_pipeline.py:
- FAST: `FAST_BY_PERSON = re.compile(r"^Scope:\s*FAST\s*\(\s*person\s*,\s*\d{4}-\d{2}-\d{2}\s*\)", re.M)` (L610). classify uses it with `.search` (L805), so any column-0 Scope line in request.md counts.
- Waived: `WAIVED_LINE` (L581), `WAIVE_BUILD_BY_PERSON` / `PERSON_DATED` (L575, L582) and `_person_dated` (L662-671). These read only the first `Waived:` line and anchor with `.match`. The docstring states the known gaps: "`person` is case-sensitive (fails safe); the date is not validated (2026-13-45 matches, and since PERSON_DATED is a str pattern, non-ASCII Unicode digits match \d)" and "This is a format check on the documented form, not proof of who wrote it" (L666-668).

F6. Python behaviour these patterns depend on:
- With MULTILINE, `^` matches at the start of each line [https://docs.python.org/3/library/re.html].
- `re.match` matches only at the start of the string, even in MULTILINE mode [https://docs.python.org/3.11/library/re.html].
- In str patterns, `\d` matches any Unicode decimal digit (category Nd), not only [0-9], unless the ASCII flag is used [https://docs.python.org/3/library/re.html]. This matters for a `round <N>` number: item 122 already uses `[0-9]` for counts (check_pipeline.py L487-489, "ASCII digits only").
- `re.prefixmatch` is documented in the current docs [https://docs.python.org/3/library/re.html] but not in the 3.11 docs [https://docs.python.org/3.11/library/re.html]. The repo keeps `re.match` for that reason (RI-008; L665 "re.match, not prefixmatch").

F7. How the script sees send-backs now:
- `SEND_BACK = {"R3": (2, "BLOCKED"), "I1": (1, "NOT A FIT"), "I3": (1, "FAIL")}` (L522).
- `_sent_back` (L1340-1360) returns only True/False: whether any such log line exists, or an `A1 result: FAIL` line in 07.
- `_round_refusal` (L1381-1431) orders the steps, but it does not count rounds.
- No log line names a send-back's target. LOG_FORMAT for I3 is `(PASS|FAIL) | sent to audit: (yes|no)` (L591). 06's `Sent back to:` is read from the first line only (L549, L37-41) and is overwritten each round. A1 FAIL lives in 07 and logs/audit, not in logs/implementation.
- So "send-backs to step S" cannot be counted per target from the repo. What can be counted is the rounds of S: the number of S's well-formed log lines for the item (LOG_LINE L609, LOG_FORMAT L585-592).

F8. Measured on 122 (logs/implementation/2026-11-28.md and 2026-11-29.md, grep `| 122 |`):
- I1: 1 line (11-28 23:44).
- I2: 4 lines (11-29 00:46, 02:20, 03:19, 21:02).
- I3: 4 lines (FAIL 01:00, PASS 02:31, FAIL 03:55, FAIL 21:35).
- The A1 FAIL between I3 PASS r2 and I2 r3 is in 07 / logs/audit (logs/audit/2026-11-28.md L117), not in the I3 log.
- Send-backs to I2 so far: 4 (I3 r1, A1, I3 r3, I3 r4). I2 rounds: 4. Round 4 came after 3 send-backs (F3).

F9. Measured over the whole repo (grep of logs/implementation for `^HH:MM | <agent> | <ID>`; my count, not a script run, so R3 should re-run it):
- I2 lines per item: maximum 4 (122 only); 3 for 002, 069 and 070; at most 2 for every other item.
- I3: maximum 4 (122 only).
- I1: maximum 3 (002).
- So a rule "a 4th or later round of one step needs the line" flags exactly 122 among I-steps today.
- R1/R2/R3 lines per item were not counted (logs/research has 364 lines in 27 files): UNVERIFIED. It needs a measured count before any cutoff is chosen (RI-001).

## Numbers used (show the math)
- Round number of step S = number of S's log lines for the item (F7). For 122 I2: 4 lines, so the current round is 4, and the next I2 line would be round 5.
- Two possible limit readings:
  - (a) "round N with N >= 4 needs the line", i.e. N - 1 >= 3 send-backs. 122 I2 round 4: 4 >= 4, so it needs the line. This matches F3 and the request's "Done looks like: 122's round 4 (and any round 5) carries the line".
  - (b) "send-backs exceed 3", the request's wording in "What we want". 122 round 4 had 3 send-backs before it; 3 > 3 is false, so round 4 would not need the line. That contradicts the Done line and F3.
  - The request's fixture (4 send-backs to I2, i.e. an I2 round 5, no line) is flagged under both readings. So it does not pin the boundary. A fixture with 3 send-backs and an I2 round 4 (4 I2 lines) is flagged only under (a). One with 3 I2 lines is flagged under neither.
- Effect today under (a), I-steps (F9): 1 item flagged (122). It has 2 rounds past the limit if round 5 runs (rounds 4 and 5 each need a line). Items 002, 069 and 070 have 3 rounds, which is at the limit and not past it: 3 >= 4 is false.

## Fit for a ~$3k account
Not applicable. This is a pipeline-process item: no trading rule, order, strike, premium, assignment, dividend, tax or commission is touched. The only effect on the account is indirect: one more person-only decision becomes visible to A1 from the repo (RI-007).

## Open questions
1. Boundary (for R2/R3, then I1): reading (a) or (b) in Numbers used? Evidence F3 and the Done line support (a), so the request's "exceed 3" is off by one. Add the 3-send-back / round-4 boundary fixture either way.
2. Where the line lives:
   - The request says "the step file that starts the round" (for an I2 round, 05; 05 carries every round, so one line per round past 3).
   - Alternative: request.md, next to `Waived:`, which run-item L10 says "the person sees in review". That would keep all person-only lines in one file.
   - If it goes in 05/06, the parser must take every column-0 line outside code fences (122's 05 has fenced blocks; `_md_lines` exists, L1376) and match each with `.match`, not `.search` (RI-012). The round number must be `[0-9]+`, not `\d` (F6).
3. What the line proves: like `_person_dated` (F5), it is a format check, not proof of who wrote it. In 122 the writer would still be I2/I3 copying the orchestrator, which is the hearsay A1 flagged (logs/audit/2026-11-29.md L36). Options for R2 to weigh:
   - (i) Accept a format check, as items 042 and 105 did.
   - (ii) Require a pointer the person controls, e.g. a PR comment URL or a commit by the person. UNVERIFIED whether the decision card has a stable URL.
   - (iii) Have `--log` refuse the 4th-or-later line of a step without the line (write-time, like item 090's `_round_refusal`), as well as a report line.
4. Report name and exit code: a new `LOOP LIMIT: <ID> <agent> round <N> (no Loop limit line)` entry? Is it exit 1 like SKIPPED, or information? The request says "reports"; RI-007 practice makes person-only gaps exit 1. Not decided here.
5. Counting rule for an A1 FAIL: it sends work back with no I-log line of its own (F7, F8). Counting the receiving step's own lines (rounds) avoids needing the target. Counting send-backs would need 07 and 06 targets, which are overwritten (F7). Which steps count? All six agents, or I-steps only until the R-step counts are measured (F9, UNVERIFIED)?
6. Cutoff: the Done line needs 122 checked. Since only 122 is past the limit today (F9, I-steps), a `*_FROM` floor <= 122, or none, flags nothing else. Confirm with the R-step count first.
7. Branch: 122's 05/06 are on PR #42 (`daily-fixes/2026-11-28`, e320e06, per request.md Evidence). Adding the round 4 line to 122's 05 is an edit inside another open item (allowed: 122 is not complete, so item 053 does not apply). It must be built on that branch if `check_pipeline.py` shows it as IN PR / RULES BRANCH (run-item L12). The orchestrator should check this; I have no shell.
8. The person's decision text for round 4 ("Allow round 4", 2026-11-29 20:25 UTC) is known only through the orchestrator (F2). Whoever writes the line for 122 must have it from the person, not from this brief.
