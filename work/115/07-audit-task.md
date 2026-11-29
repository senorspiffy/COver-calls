# 07 Audit task - 115
Audit should look at:
1. **RI-002 post-merge probe (03 RI-002 note).** On main, N1, C1, P1 and K1 should each fail their named fixtures: N1 nc1-nc6, C1 oc1, P1 pp1-pp3, K1 kk1. Use the 04 table strings. In I3's run at a45cf04, all 57 rows (24 new, 23 from 114, 10 M-forms) fail the same ids with the same classes as 05 (06, script compare: `rows differing: none`).
2. **D5 holes, a follow-up candidate (not fixed here).** Both of these give {Read, Write} in the test while PyYAML 6.0.1 and 6.0.3 reject them in both loaders (06 T2/T3):
   - (a) `hooks:` / `-` / ` b` / ` c: d`
   - (b) `a:` / `  |` / `    t` / `  m`

   The docstring names them under "Not checked". Decide whether to open an item. 03 D5 notes that making P run on landed lines breaks 114's sc1.
3. **114's D3 false INDENT(4)** (`hooks:` / `- |` / ` x`). It is unchanged and still not in the docstring (04 Rule trace: DROPPED, A1's call). PyYAML loads it as `['x\n']`.
4. **The docstring wording.** I1 added "closed" to 03's paragraph (04 Extra research 1, YAML 1.2.1 §2.3/§5.1). Check that the paragraph claims no completeness: "That does not show that no other file PyYAML rejects passes" is kept, and so is the Claude Code disclaimer.
5. **04's count error.** 04 says "114's 24 rows", but there are 23 (05 Deviation 1, confirmed by I3). Nothing was dropped. If this repeats, it is an RI-006-style hand count.
6. **RI-015 watch.** This item is one of the 3 A1 watches. 05 and 06 both paste the `True <pyc dir>` env line, both runners assert it per row, and I3's worktrees hold 0 `.pyc`.
7. **RI-012.** X2 (06): `" #"` replaced by any `#` fails only nc7. Consider whether a named mutant for that belongs in the 04 table of future parser items.
8. **Suite state.** At a45cf04: `1160 passed, 1 skipped` (I3 run, wt), equal to 05 T6 and B + 19.
A1 result: PASS (2026-11-28, logs/audit/2026-11-28-115.md)
