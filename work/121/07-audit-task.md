# 07 Audit task - 121
I3 PASS (round 1) at head bac37c6. Things to look at:
1. RI-012-style near miss (I3 found it; not a FAIL). Mutant I-colon-anywhere changes `p.startswith(":")` to `":" in p` in `added_report`, and it survives: 73 passed on the `test_added_ or census or research_handoff or repo_paths` selection.
   - No test passes a literal path with a non-leading `:` (e.g. `a:b.txt`). Such a path should get past the pre-check.
   - The mutant only over-refuses (exit 1, never a wrong k), so it is fail-closed.
   - Decide whether a one-id negative fixture is worth an EFFICIENCY item. It could be a `[colon-inside]` id in `test_added_real_path_args_pass_precheck` style.
2. Rule text for the person (RULE_PATHS):
   - templates/build-plan.md T-117 is replaced (L7).
   - templates/research-handoff.md gains R-121 in `## Self-check`.
   - The PR body must quote old and new T-117, D-117, U-117, ADDED_USAGE and R-121 (05 "Rule text for your review"), and name OQ3: should a ref line with `confirm not computed` mean "keep"?
3. The repo check is red only because of 120.
   - `test_repo_pipeline_has_no_skipped_items` fails at bac37c6 because `check_pipeline.py` exits 1 on `I3 FAIL: 120` alone (120's I3 r1 FAIL; r2 running).
   - Re-run after 120 passes I3. The suite should then be 1205 passed, 1 skipped, unless other items change the count.
   - The same output shows `MAIN AHEAD: origin/main has 1 commits not in HEAD`. Merge it before the PR.
4. Mutant re-runs on main after merge: one each of MG-* (e.g. MG-colon), MP-* (e.g. MP-icase), MC1, and MT/MR. All were killed in 05, and I re-killed MG-none/MP-all/MG-bracket equivalents in 06.
5. C1 depends on git's die exit (128 measured on git 2.43.0). The test asserts only the prefix and exit 1, so it does not depend on the exact number.
6. Old T-117 copies in work/115/04, 116/04, 118/04 and 120/04 stay as history (OQ1). Check that no live template or agent file still has "k = 0 only when every base gives 0": `grep -rn` over .claude/ and templates/.
A1 result: PASS (2026-11-29, logs/audit/2026-11-29-121.md)
