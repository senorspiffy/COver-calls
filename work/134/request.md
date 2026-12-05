# Work item 134
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
A test in tests/test_agent_tools.py that asserts the flattened module docstring still holds 'not all of them are named' in the 096 paragraph and both 'That does not show that no other file PyYAML ...' sentences in the 119 paragraph.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-30-126.md (branch daily-fixes/2026-11-29) Round 3 Follow-up 1 and Tests 4: A1-r3-4 ("and not all of them are named" -> "and all of them are named") gives 222 passed, SURVIVED; work/126/06 r3 W1, W2 survive. A1 r1 F-1 and I3 F-r2-2 were both a claim over an open shape class that read as closed.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). Open-class wording is the fix for 126 F-1 but has no pin.
## Recurring issue link (RI-#, if any)
RI-002 (near miss, not counted).
## Done looks like
W1, W2 and A1-r3-4 killed by the new test.
