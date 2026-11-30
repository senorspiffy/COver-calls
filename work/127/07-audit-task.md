# 07 Audit task - 127
I3 PASS (round 1) at build commit 217bdf5. Things to look at:
1. The 121 survivors are closed: re-run I-colon-anywhere (`p.startswith(":")` -> `":" in p`) and A-truthy (pathspec env test -> `os.environ.get(var) not in (None, "", "0")`) on main after merge; expect `test_added_real_path_args_pass_precheck[colon-inside]` and `test_added_pathspec_env_any_value_not_computed[zero]`/`[empty]` to fail (06 table).
2. C1 (I1's addition, 04 "The change"): the AST walk in `test_added_docstrings` reads scripts/check_pipeline.py by path from `REPO`. Check that it still finds the `added_report` prints if a later item splits or renames the function (it asserts `len(func) == 1`, so a rename fails rather than passes). The floor is 8; 9 sites today.
3. Over-refusal kept on purpose (03 OQ1): `GIT_*_PATHSPECS=0` or empty is refused although git reads it as off. The git-reading alternative is the person's choice and is not built; name it in the PR body.
4. OQ6 (117 diff-env fixture sets only `"x"`) was left out of scope; decide whether it needs an EFFICIENCY item.
5. Repo check is red only for 122's I3 FAIL (item 071); re-run `test_repo_pipeline_has_no_skipped_items` after 122 passes.
6. Oldest-python compile ran with 3.11 only (no python3.10 on the runner).
A1 result: PASS (2026-11-30, logs/audit/2026-11-30-127.md)
