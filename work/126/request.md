# Work item 126
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
Probe the two remaining "(YAML's reading not checked)" labels in tests/test_agent_tools.py (item 096 and item 104 paragraphs) on PyYAML 6.0.1 and 6.0.3, and replace each with the measured result or pin it like 119.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-29-119.md P-1; work/119/03 open questions (branch daily-fixes/2026-11-28). 119 found the same label stale for D5.
## Root cause and prevention guardrail (BUG only)
Root cause: docstring labels written before any probe; nothing re-checks them.
Guardrail: 119's `test_known_disagreements_named` covers each label once pinned.
## Recurring issue link (RI-#, if any)
RI-002 (near miss, not counted).
## Done looks like
No unprobed "not checked" label left; each shape pinned or measured.
