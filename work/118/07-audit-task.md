# 07 Audit task - 118
I3 PASS (round 1) at head f70347c. Things to look at:
1. RULE_PATHS: the two new agent sentences.
   - .claude/agents/i2-builder.md step 4: the `0 files changed` rule, which needs `git exit 0`.
   - .claude/agents/i1-reviewer.md: `0 files planned`.
   The person approves these in the PR. Check they are visible in `git diff --stat origin/main...HEAD -- .claude` (04 C6).
2. The A6 gap is closed: M1 (`elif False:`) kills `[1-pin]` and `[3-pin]` by name (05 and 06 agree).
   - Re-run M1 and one of M3a/M3b on main after merge.
   - The old census kept 4 inline asserts. Check that nothing the old `SITE_ROWS[6]` index checked is lost: the helper finds the row by site id and column.
3. P1 (I3 probe): `k.startswith("EQUIVALENT")` → `"EQUIVALENT" in k` survives (649 passed).
   - This is not a FAIL. The text is a hand-written test table, and the same `startswith` was already there 3 times before 118.
   - Decide whether a SITE_ROWS negative with `EQUIVALENT` inside other text (RI-012 style) is worth an EFFICIENCY item.
4. The `0 files changed` rule is text only (03 Option c2 not adopted).
   - Watch the next no-code I2 round: its 05 should paste the porcelain listing with `git exit 0` and log 0.
   - 112's `1 files changed` line stays as it was.
5. K7p prints S7_GUARD at the guard in all 4 `test_s7_from1_same_output` failures. The docstring states the no-git skip, which is not measured here (git is on PATH).
6. Timing: the head full suite took 223.59s in I3's worktree and 131.46s in 05's run, under parallel load. The counts are equal.
A1 result: PASS (2026-11-28, logs/audit/2026-11-28-118.md)
