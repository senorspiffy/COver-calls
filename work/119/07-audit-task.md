# 07 Audit task - 119
I3 PASS (round 1) at head 7c96792. Things to look at:
1. Rule text: templates/build-plan.md gains one "Info rows" line under `## Guardrail tests`. The person approves it in PR review, so the PR description must say so. Item 120 anchors on this line, and its I2 is building in the main checkout at the same time.
2. Guard `test_known_disagreements_named` (tests/test_agent_tools.py, after `test_agent_tools_parser`).
   - G1-G9 and C-OO were killed in both 05 and 06, with the same failed sets and messages.
   - Re-run one mutant from each group (one of G1/G4, one of G6/G7, and G5) on main after merge.
3. RI-012-style probe (I3, not a FAIL):
   - X1 (KNOWN_RE without `\b`) and X2 (`fullmatch` replaced by `search`) both survive (206 passed). No repo text holds a kp/kf id inside another word.
   - The only failure the anchors prevent is fail-closed: X1 + X3 gives `docstring ids != CASES ids: ['kp9_embedded']`.
   - Decide whether a negative fixture is worth an EFFICIENCY item. It would need the guard split into a helper that takes the text, which is outside 03's word-for-word code.
4. H-1/H-2 were measured for the first time in this item.
   - Both are outcome (1) in 6.0.1 Safe, 6.0.3 Safe and 6.0.3 CSafe; 6.0.1 CSafe is absent. They are pinned as kp3/kp4.
   - The guard shows the docstring and CASES agree. It cannot find shapes nobody probed (no completeness claim; the disclaimer stays).
5. Follow-up candidate (03 D4, 05 note 4): the "(YAML's reading not checked)" labels at docstring L46-L49 (096) and L63-L67 (104) are still unprobed.
6. Cosmetic: the CASES comment line is 173 columns, because 03 gives it as one line. No line-length check is configured.
A1 result: PASS (2026-11-29, logs/audit/2026-11-29-119.md)
