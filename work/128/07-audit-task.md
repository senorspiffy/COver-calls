# 07 Audit task - 128
I3 PASS (round 1) at build 22c4983 (branch HEAD db1426a; the commits after the build touch only 127's files). Things to look at:
1. **Rule text for the person (RULE_PATH).** `.claude/agents/i2-builder.md` step 4 (L21) changes in two ways. The clause "from the repo root, " is removed, and both commands are now `env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'`. There is also one new "(item 128)" sentence.
   - The PR body must quote the old and new step-4 line. Get the old one with `git show 9640c77:.claude/agents/i2-builder.md`, the line starting "4. Write".
   - It must also say what changes for I2: the same count from any folder in the checkout, and `GIT_LITERAL_PATHSPECS` is ignored for these two commands.
2. **The P5 deviation.** A bare `':'` plus top-excludes from `c/` or `work/` gives 0 with `git exit 0`, and from the root or `a/` it gives 2. An exclude-only list from `c/` gives 2. So 03 Holes row 96 and 04's m6 line ("EQUIVALENT if it survives") are wrong for this form, and m6 is killed by the 2 subfolder ids. Decide whether this is worth a note under RI-001 (a labelled prediction, measured before use, so arguably the guardrail working) or nothing.
3. **The repo check is red only because of 122.** `test_repo_pipeline_has_no_skipped_items` fails at 22c4983 on `I3 FAIL: 122` alone (item 071). Re-run it after 122 passes I3.
4. **Shared files.** 122, 124, 125, 127 and 130 may also edit `i2-builder.md` step 4 or `tests/test_pipeline_check.py`. After merge, run `-k "zero_count or count_command"`, which should give 14 passed and 0 skipped. Also check that step 4 still holds each command exactly once.
5. **Mutant re-run on main after merge.** Run one behaviour mutant (m1 or m4) and one text-only mutant (m8 or m10) from `work/128/06`. All 10 were killed in 06, and m1-m7 also in 05.
6. **Environment-dependent pieces.**
   - The shapes were measured on git 2.43.0 and GNU env 9.4 only.
   - On an env without `-u`, it exits 125 and fails closed. This is not tested (04 DROPPED, with a reason).
   - The compile test ran with python3.11 only. python3.10 is not on PATH.
7. **First real use.** The next I2 round after merge should paste the NEW listing with `git exit 0`, ideally once from a subfolder, and get the same `<n>`.
A1 result: PASS (2026-11-30, logs/audit/2026-11-30-128.md)
