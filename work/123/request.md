# Work item 123
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-28
## What we want
i2-builder step 4's file count also counts files a round deletes (` D`) or renames, or names each such path and adds it to `<n>`.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-28-118.md proposed item (PR #41): the count commands only count `??` and ` M`, so a round that deletes one file and edits another logs 1, not 2. No round has done this yet.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). Pin the new sentence in `test_zero_count_rule_texts`.
## Recurring issue link (RI-#, if any)

## Done looks like
A deleting round's count is right and the rule sentence is pinned.
