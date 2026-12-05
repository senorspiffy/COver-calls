# 07 Audit task - 123
I3 PASS (round 1) at head 1501b0c (build 12b9a91). Things to look at:
1. **Rule text for the person (RULE_PATH).** `.claude/agents/i2-builder.md` step 4 (L21) is replaced whole.
   - The PR body must quote the old and new sentences: old = `git show 12b9a91^:.claude/agents/i2-builder.md | sed -n 21p`.
   - It must also say what changes for I2: one `--no-renames` all-entries count, the listing plus `git exit 0` pasted every round (not only on no-code rounds), and a delete, type change or each rename side counts 1.
2. **The repo check is red only because of 122.**
   - `test_repo_pipeline_has_no_skipped_items` fails at 1501b0c on `I3 FAIL: 122` alone (122 I3 r1 FAIL d60ef77; r2 running).
   - Re-run after 122 passes I3. With no other count change, the suite should be 1261 passed, 1 skipped.
3. **Shared file with 122 r2.**
   - 122's I2 round 2 has an uncommitted edit to `tests/test_pipeline_check.py` in the main checkout. That edit sits on top of 123's committed version.
   - After 122 r2 commits, check that `test_zero_count_rule_texts` still has P1-P6 and that the 9 new ids are still collected (`-k "zero_count or count_command"` → 11 passed).
4. **Mutant re-run on main after merge.** Run one text mutant (M1 or M10) and one behaviour mutant (M3 or M9) from `work/123/06`. All 10 were killed in 06, and the 8 shared ones also in 05.
5. **Environment-dependent pieces.**
   - The shapes were measured on git 2.43.0 only.
   - `--no-renames` on git < 2.18 is an inference (04 Extra research 1). The fail-closed path is pinned by `[unknown-option]`.
   - The compile test ran with python3.11 only. python3.10 is not on PATH here.
6. **First real use.** The next I2 round after merge should paste both commands with `git exit 0`. A deleting or renaming round, when one happens, is the first live check of the new `<n>`.
A1 result: PASS (2026-11-29, logs/audit/2026-11-29-123.md)
