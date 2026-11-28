# Work item 121
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-28
## What we want
(a) Correct T-117 / D-117 wording: "k = 0 only when every base gives 0" is false for the tested criss-cross case (bases 0 and 1, clean merge-tree, k = 0). (b) `--added` path guard uses `git ls-tree`, so a glob (`-- '*.txt'`) stops with not computed; say "literal paths or directories" in the usage text or match paths the way git diff does, with a fixture.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-28-117.md F-2, F-3 (PR #41).
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). Suggested guardrail: R3 checks each clause of a rule text against every fixture result.
## Recurring issue link (RI-#, if any)

## Done looks like
Rule text matches the code's tested behaviour; glob behaviour documented or supported, pinned by a test.
