# Work item 128
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
i2-builder step 4's count command works from any folder (`-- ':/' ':!/work' ':!/logs'`, drop "from the repo root") or the "from the repo root" clause is pinned; add a `[from-subdir]` behaviour test.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-29-123.md E-1: from an empty subfolder the pinned command printed `git exit 0` and a count of 0 with 2 files changed; the mutant deleting the clause passes all 11 tests.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). 04 C3 wording added without a test.
## Recurring issue link (RI-#, if any)
RI-002 (near miss, not counted).
## Done looks like
Run from a subfolder gives the right count, pinned by a test.
