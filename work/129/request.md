# Work item 129
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
A1's daily check of the recap branch expects a recap only for NYSE trading days (Mon-Fri minus `config/holidays.json` holidays), as journal/RECAP_INSTRUCTIONS.md says ("covers the previous trading day"; step 5: holiday = one line and stop). A recap is "absent" only for a trading day with no `journal/recaps/<date>.md`.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
- logs/audit/2026-11-24.md L33, 2026-11-25.md L31/L105, 2026-11-26.md L33/L109, 2026-11-27.md L33/L109, 2026-11-28.md L33/L109: "Recap for 2026-11-21 ... absent / never ran" (5 reports) and "Recap for 2026-11-26 ... never ran" (2 reports), listed under "For the person" as a VPS / Claude app check.
- 2026-11-21 is a Saturday (`date -d 2026-11-21 +%a` -> Sat); 2026-11-26 is an NYSE holiday (config/holidays.json L8, Thanksgiving). Neither is a trading day.
- origin/claude/project-thread-f64g3k (40babdc) journal/recaps/: 11-11..11-13, 11-16..11-20, 11-23..11-25, 11-27 = every trading day from 11-11 to 11-27; journal/recaps/2026-11-27.md L3: "11-26 skipped (holiday)".
- So the person was asked 5 days running to check a run that was never due. (The real late recap, 11-27, posted 11-29, was reported as absent on 11-28, which was correct.)
## Root cause and prevention guardrail (BUG only)
Root cause: the expected recap dates were taken from calendar days, not from the exchange calendar the project already keeps (config/holidays.json, RI-003); nothing in a1-auditor.md or daily-audit.md says how a recap's due date is computed, so each report copied the previous report's "absent" list.
Guardrail (proposal for R1): one sentence in .claude/agents/a1-auditor.md job B: "Recap branch: expected dates = trading days from config/holidays.json (Mon-Fri, not a holiday) up to the previous trading day; list a recap as absent only for such a day, with the date's weekday". Optionally a read-only helper (e.g. `scripts/check_pipeline.py --recaps <branch>` or a small function reusing `ccbot` scan_calendar) with a test: 2026-11-21 (Sat) and 2026-11-26 (holiday) are not expected, 2026-11-27 is.
## Recurring issue link (RI-#, if any)
RI-003 (same root cause: calendar days used where exchange trading days are meant), occurrence 2.
## Done looks like
The daily report's recap line names only missing trading days; a fixture or the agent text shows Saturday and holiday dates are not reported as absent.
