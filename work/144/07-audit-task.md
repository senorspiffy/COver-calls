# 07 Audit task - 144
From: I3 (PASS, round 1, 2026-12-10). Head 7161952 (build fef4117, parent 2486e9c).

What A1 should look at:
1. `_shape` in `tests/test_pipeline_check.py::test_added_docstrings`: are there print shapes in `added_report` it reads as `literal` that hide a missing `(item N)` tag (for example a JoinedStr whose first value is a str Constant but whose tag sits in a FormattedValue)? The known unread paths (print through an alias, `sys.stdout.write`, 135 R-3) are named in the test docstring, not pinned.
2. `ADDED_GUARD_CLAUSES` is tied to the guard count, not to each guard: a clause reworded in the docstring fails, but a guard replaced by a different guard with the same count passes. Decide if that residual needs an item.
3. 04's K6c anchor did not compile as written (missing `)`); I2 and I3 both used the whole line. Check whether i1-reviewer.md should require each mutant row's mutated file to compile at plan time (a process near miss, RI-005 shape).
4. Parent survival for x1, x4, x2, K5a, K5b, A-name, A-fieldfirst, K6c is I2's evidence only (05 runs P1-P3); I3 did not re-run the parent. Re-run one parent row if you want independent evidence.
5. I3's added rows `i3-noargs`, `i3-starred`, `i3-clausecount` (06 run 4): all KILLED; confirm C2 (the dropped `and node.args` skip) is what kills `i3-noargs`.
6. Process note: the parent-worktree check_pipeline run now shows this pushed branch as `IN PR: 144` and `RULES BRANCH:` (06 Tests re-run); this is the same observation 143's I3 made, not a defect of 144.
A1 result: PASS (2026-12-10, logs/audit/2026-12-10-144.md)
