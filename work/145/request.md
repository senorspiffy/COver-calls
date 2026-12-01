# Work item 145
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
recap_check holiday handling: year-end span, first/last holiday corruption, empty holiday lists, covers lo>hi.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
136 I3: bad-table legs corrupting the first and last holiday survive (I3-d/e); holidays [] accepted; early_closes unvalidated. 136 A1: no fixture spanning year-end (2026-12-21..2027-01-04); {} / [] holidays and covers start>end not refused.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY).
## Recurring issue link (RI-#, if any)
RI-003 (follow-up), RI-002 style fail-closed.
## Done looks like
recap_check refuses [], {}, unvalidated early_closes and covers lo>hi with a named error; year-end fixture and first/last corruption legs fail a test.
