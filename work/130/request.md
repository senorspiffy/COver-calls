# Work item 130
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
When the person allows a round past run-item's 3-loop limit, the item records it in a checkable form, e.g. a line `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` in the step file that starts the round, and `check_pipeline.py` reports an item whose send-backs to one step exceed 3 without such a line (same pattern as `FAST (person, <date>)`, item 042, and person-dated waivers, item 105).
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
- origin/daily-fixes/2026-11-28 (e320e06) work/122/05-build-report.md L31 and L529: round 4 "is past the 3-loop limit: per the orchestrator's task message, the person allowed it (decision card, 2026-11-29 20:25 UTC: "Allow round 4"); I did not see the card myself." 06 L346: "as relayed by the orchestrator".
- .claude/commands/run-item.md L15: "Stop after 3 loops on the same step and report to the person." No rule says how the person's go-ahead is recorded, and check_pipeline.py does not count rounds: main's run today shows 122 only as `BRANCH FAIL` (information).
- 06 r4 L622: round 5 again "needs the person's OK"; the same hearsay record would repeat.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). The loop limit is a rule with no field and no check, so whether a round was allowed is visible only in prose relayed by the orchestrator, and A1 cannot verify it from the repo.
## Recurring issue link (RI-#, if any)
RI-007 (person-only decisions must be person-dated; no occurrence: no round ran without the person's OK as far as the repo shows).
## Done looks like
A fixture with 4 send-backs to I2 and no `Loop limit:` line is flagged by check_pipeline.py; with the person-dated line it is not; 122's round 4 (and any round 5) carries the line.
