# 07 Audit task - 116
For A1. Item 116 (EFFICIENCY, FULL): `who` removed from parse_request; D-110 dating clause pinned. Build commit c863bf0.

Look at:
1. Step 0 on the audit day: after `git fetch origin`, re-run both `--added` commands from 04 (N and B patterns) and confirm every
   listed ref gives `k = 0`; any ref adding a 3-target `parse_request` unpack would now crash at unpack time (check the
   branch that 118 builds on, which also edits tests/test_pipeline_check.py).
2. P-DOC and BW-DOC word for word in scripts/check_pipeline.py vs 03's Implementation map; PR body section
   "Rule text for your review (item 116)" (05 Deviations 3) pasted by the orchestrator.
3. Mutants M-d1, M-d2, M-4b, M-4c each fail exactly the named pin (1 failed); M-b1/M-b2 and I3's M-x3 fail loudly.
4. `grep -nw who scripts/check_pipeline.py`: 6 prose lines, 0 code lines.
5. Whole-output: base (bb07574) and head script output identical, exit codes equal.
6. Whether keeping the hash `4404a28` in a test (by design, docstring says so) is the intended churn when 110's figures are
   re-measured.
A1 result: PASS (2026-11-28, logs/audit/2026-11-28-116.md)
