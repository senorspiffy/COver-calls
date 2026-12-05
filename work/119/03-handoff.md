# 03 Research hand-off - 119
Status: READY

Type BUG, Scope FULL. R3 has no shell: it ran no test, PyYAML call or git command. Repo facts were read with Read/Grep (2026-11-28) and are cited as path:line. External sources were fetched again with WebFetch on 2026-11-28 (R2 L3 asked for this). Every PyYAML verdict that 114/115's I2, I3 and A1 have not measured is left for I2's step 1 probe, which has a fixed outcome table (rule D-P below). No verdict is claimed before that probe runs.

Recurring issues checked (item 013; logs/recurring-issues.md read first):
- RI-001 (ESCALATED): every selector in the map has a count in the Feasibility column (kp/kf ids today 0, by Grep; real tree 0 of 21 lines). The guard test fails on 0 ids instead of passing on an empty set (Self-check 9, mutant G5).
- RI-014 (OPEN): no check_pipeline or git path is touched. Not applicable.
- RI-002 (GUARDED; this item is a near miss and is not counted, request L14): no unmeasured verdict is turned into a pass or a docstring claim. H-1/H-2 get a docstring line only if step 1 measures a disagreement (outcome table).
- RI-004/RI-005: each fixture's expected line number and result is re-derived from the code in the Self-check (rows 1-5).
- RI-006: Totals come from check_handoff (orchestrator). I2 pastes the mutant row count as the runner's `ROWS n` line, never typed by hand.
- RI-012: the guard reads ids with an anchored regex (`\bk[pf]\d+_\w+`) and fullmatch on CASES keys, never a loose substring. Both directions of a mismatch have a mutant (G1, G4).
- RI-015: the probe and mutant runs use PYTHONDONTWRITEBYTECODE=1 plus a fresh PYTHONPYCACHEPREFIX (or `-I -B -X pycache_prefix=`), and 05 pastes the `True <pyc dir>` line.
- RI-010: the orchestrator writes every log line. RI-003, 007, 009, 011 and 013 do not apply (no calendar, scope, branch, merge-base or realtest path).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: D3 `hooks:` / `- \|` / ` x` gives INDENT(4) in the test and loads `{'hooks': ['x\n'], 'tools': 'Read, Write'}` in 6.0.1 Safe and 6.0.3 Safe and CSafe | work/114/05-build-report.md L78, L93, L106; work/115/05-build-report.md L83, L113, L141, L154; work/115/06-verification.md L94, L102; logs/audit/2026-11-28-114.md L55-L57; logs/audit/2026-11-28-115.md L74 | VERIFIED | – |
| 01 F2: D5 (a) gives {Read, Write} in the test; 6.0.1/6.0.3 Safe raise ScannerError "...not allowed here", CSafe "...in this context" | work/115/05-build-report.md L80, L110, L138, L151; 06 L94, L99; 115 audit L74 | VERIFIED | – |
| 01 F3: D5 (b) gives {Read, Write}; Safe ParserError "expected <block end>, but found '<scalar>'", CSafe "did not find expected key" | work/115/05-build-report.md L81, L111, L139, L152; 06 L94, L100 | VERIFIED | – |
| 01 F4: `  m: x` variant gives VALUE(5), and every loader raises ParserError | work/115/05-build-report.md L82, L112, L140, L153 | VERIFIED | – |
| 01 F5: the stale "Not checked (YAML's reading not checked)" sentence is at tests/test_agent_tools.py L108-L112 | tests/test_agent_tools.py L108-L112 (read) | VERIFIED | – |
| 01 F6: 03 fixed the text before the probe; 05/06 T3 read "Not checked" only as "the test passes"; "Info rows have no expectation" | work/115/03-handoff.md L148-L150, L230; work/115/05-build-report.md L157; work/115/06-verification.md L105; work/115/04-build-plan.md L95 | VERIFIED | – |
| 01 F7: CASES has no info kind; every entry is (text, tools, error), checked by test_agent_tools_parser | tests/test_agent_tools.py L501, L772-L782 | VERIFIED | – |
| 01 F8: all 7 agent files have `---` on L1 and L5; no L2-L4 line starts with a space, tab or `-` or has a `\|`/`>` header; 0 of 21 lines | R3 Grep `^---$` and `^([ \t-]\|[A-Za-z]+: *[\|>])` on .claude/agents, 2026-11-28: markers L1/L5 in 7 files, other hits only on body lines L11+ | VERIFIED | – |
| 01 F9: `_node` sets `col = pos + e`, with e from ITEMS_RE; for `- \|` col = 2 | tests/test_agent_tools.py L127 (ITEMS_RE; 01's L126-L127 range also covers BLOCK_RE), L281-L284 | VERIFIED | – |
| 01 F10: a block header sets `block = col`; later lines that are blank or indented more than `block` are skipped | tests/test_agent_tools.py L353-L356, L412-L413 | VERIFIED | – |
| 01 F11: D3 trace: levels {0, 2}, block 2, ` x` (1) ends the block, pops 2, top 0 ≠ 1 → INDENT(4) | tests/test_agent_tools.py L377-L381, L399-L404; R3 trace (Self-check 1) | VERIFIED | – |
| 01 F12: the block skip never records a content indent; sc1 gives INDENT(5) because ` b` (1) is not > 2 | tests/test_agent_tools.py L353-L356, L731 | VERIFIED | – |
| 01 F13: D5 (b) trace: `  m` ends the block, takes the continuation branch with cont True → pass | work/115/03-handoff.md L288 (Self-check 30); tests/test_agent_tools.py L365-L371, L411 | VERIFIED | – |
| 01 F14: D5 (a) trace, and 115/03 L149's note that P on landed lines would break sc1 | work/115/03-handoff.md L149; R3 trace (Self-check 2) | VERIFIED | – |
| 01 F15: PyYAML scan_block_scalar: `min_indent = self.indent+1`, `if min_indent < 1:` → 1, `indent = max(min_indent, max_indent)`, `indent = min_indent+increment-1` with an indicator, and `while self.column == indent and self.peek() != '\0':` | https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py (WebFetch 2026-11-28, each line confirmed verbatim) | VERIFIED | – |
| 01 F16: scan_block_scalar_indentation keeps `max_indent = self.column` whenever the column is larger, while it skips spaces and line breaks before the content | same URL: `if self.column > max_indent:`; loop `while self.peek() in ' \r\n\x85\u2028\u2029':`, forward() for a space, scan_line_break() otherwise | VERIFIED | – |
| 01 F17: fetch_block_entry calls `self.add_indent(self.column)`; add_indent raises the indent only `if self.indent < column:` | same URL (WebFetch, verbatim fragments) | VERIFIED | – |
| 01 F18: under `hooks:` / `- \|` the indent stays 0, so min_indent = 1 and ` x` is content; the lowest content column under `- \|` is the dash + 1 | F15-F17 reading; agrees with the measured load in F1 | VERIFIED | – |
| 01 F19: in block context fetch_value calls `add_indent(key.column)`, so the lowest content column under a key header is key column + 1 | logs/audit/2026-11-28-115.md L28 (A1 quote `if self.add_indent(key.column)`, scanner.py L559) | VERIFIED | – |
| 01 F20: sc1 ` b` raises ParserError; B1 alone would make sc1 pass | work/114/05-build-report.md L70; R3 reading of F10 (` b` 1 > 0 under a dash + 1 threshold) | VERIFIED | Option B is not taken (Decisions), so this only backs that choice |
| 01 F21: scan_plain sets `indent = self.indent+1` and stops at a break when `(not self.flow_level and self.column < indent)`; D5 (a) reading | same URL (verbatim fragments); agrees with measured F2 | VERIFIED | – |
| 01 F22: D5 (b) reading; parser.py gives "expected <block end>, but found %r" | logs/audit/2026-11-28-115.md L30-L31 (A1 read parser.py L393, L439); agrees with measured F3 | VERIFIED | – |
| 01 F23: YAML 1.2.2 §6.1 "Each node must be indented further than its parent node." and "All sibling nodes must use the exact same indentation level."; §8 text could not be read | https://yaml.org/spec/1.2.2/ (WebFetch 2026-11-28: both §6.1 sentences found; the page text is 97,515 characters and ends in §6.6, so §8.1.1.1 is unreadable here as well) | VERIFIED | – |
| 01 F24: CSafeLoader is available only with LibYAML bindings; "subtle (but not really significant) differences" | https://pyyaml.org/wiki/PyYAMLDocumentation (WebFetch 2026-11-28) | VERIFIED | – |
| 01 Numbers: test_agent_tools.py 200 tests; suite 1160 passed, 1 skipped at 84593e4 | logs/audit/2026-11-28-115.md L39-L43 | VERIFIED | The map uses I2's own base F0/S0, because 116-118 share the branch |
| 01 Option A: 3 new CASES, 200 + 3 = 203, BASE 0 failed | arithmetic; each pins the measured result (F1-F3) | VERIFIED | The map adds the guard test and 0-2 H pins: F0 + 4 + h (Self-check 10) |
| 01 Option B predictions: under B1 + B2, D3 → pass, sc1 → INDENT(5), sc2 → pass, w11/v9/v10/v12 unchanged | R1 trace, not run | UNSUPPORTED | Removed. Option B is not taken |
| 01 OQ2: under B3, `  m` → NO_CONT(5) and `  m: x` stays VALUE(5) | R1 prediction, not run | UNSUPPORTED | Removed. B3 is not taken; D5 (b) is pinned as kp2 |
| 01 OQ3: Rule P on a landed bare line at an open item's content column gives ` c: d` → VALUE(5), with kk2 still passing | R1 prediction, marked UNVERIFIED by R1 | UNSUPPORTED | Removed. D5 (a) is pinned as kp1 |
| 01 OQ5: other "(YAML's reading not checked)" labels exist at docstring L46-L49 (096) and L63-L67 (104) | tests/test_agent_tools.py L46-L49, L63-L67 | VERIFIED | Out of scope (request L7, L16). Left for an A1 follow-up, not probed here |
| 01 OQ6: D-P lives only in 115's 03/04 text, not in a template | work/115/04-build-plan.md L95; templates/build-plan.md L11-L14 (no info-row line) | VERIFIED | – |
| 01 Fit: test-only, so no $3k strategy limit applies | request; map touches tests/ and one template line only | VERIFIED | – |
| 02: 114 audit P-1 (L75-L79): D3 loads in both, root cause node column (dash + 2) vs dash + 1, "not a hole (fail-closed), but undocumented" (L63-L64) | logs/audit/2026-11-28-114.md L63-L64, L75-L79 | VERIFIED | – |
| 02: 115 audit F-1 (L100-L105) and P-2 (L111-L114) as summarised | logs/audit/2026-11-28-115.md L100-L114 | VERIFIED | – |
| 02: A1's 10 extra shapes all agree; x5 loads; none is a block scalar with two content indents | logs/audit/2026-11-28-115.md L75-L78 | VERIFIED | – |
| 02: the docstring makes no completeness claim ("That does not show that no other file PyYAML rejects passes.") | logs/audit/2026-11-28-115.md L86-L87; tests/test_agent_tools.py L107 | VERIFIED | – |
| 02: 115/02 AGAINST 2: a PyYAML match is not a runtime match; the disclaimer stays | work/115/02-improvements.md L34-L36 | VERIFIED | – |
| 02: 2026-11-27 rotation was German, Korean, Italian (118) and German, Korean, Portuguese (115); 114 logged N/A | logs/research/2026-11-27.md L10, L12, L13 | VERIFIED | – |
| 02: "No R2 lines exist yet for 2026-11-28" | logs/research/2026-11-28.md L8-L11 (read by R3) | WRONG | Fixed: when R3 checked, the file held R2 lines for 121, 123, 120 and 122 (23:28-23:30), all before 119's line (L12). French, Russian and Dutch are still not among 2026-11-27's languages, so the choice stands |
| 02 FOR 1: D3 is a false error (fail-closed), not a false pass; 0 of 21 real lines | 114 audit L63-L64; F8 | VERIFIED | – |
| 02 FOR 1 (Chinese): "默认情况下,YAML 从第一个非空行确定块标量的缩进级别。" / "确保跨不同 YAML 库的一致解析"; translation correct | https://devtoolbox-blue.vercel.app/zh/blog/yaml-multiline-string-block-folded (WebFetch 2026-11-28) | VERIFIED | – |
| 02 FOR 1 / AGAINST 1 (Chinese, KCL): "YAML 通常第一个非空行确定字符串的缩进级别…要求必须使用显式缩进指示符"; translation correct | https://www.kcl-lang.io/zh-CN/docs/user_docs/support/faq-yaml (WebFetch 2026-11-28; full sentence also cites `\|2`, `\|1`) | VERIFIED | – |
| 02 FOR 1 / H-2 basis: PyYAML takes the content indent from the widest run of leading spaces, blank lines before the content included | scanner.py, F16 row (verbatim loop and `if self.column > max_indent:`) | VERIFIED | Code reading only. H-2's loader verdict is measured in step 1 |
| 02 FOR 1: fixture `kf1_block_item_one_col` = (`_fm("hooks:", "- \|", " x", TOOLS)`, None, INDENT.format(4)) | F1; Self-check 1 | VERIFIED | – |
| 02 FOR 2: guard test design (kp/kf prefixes; docstring ids = CASES ids; kp expects {Read, Write}; kf expects an error; mutants delete an id or flip a kp) | R3 check of the design against tests/test_agent_tools.py | WRONG | Fixed: R2's design passes on an empty set (a broken regex finds 0 ids on both sides). Added `assert pinned` and mutant G5; mutants G1-G5 are data edits that only the guard catches (Self-check 9) |
| 02 FOR 2 / AGAINST 3: "Before fixing incorrect behavior, add a passing test that records the observed result and labels it as known incorrect." / "Do not silently freeze known-bad behavior..." / "Changing the expectation does not weaken the test." / "...describes what the system must do." | https://www.joshka.net/practice/patterns/characterize-then-fix/ (WebFetch 2026-11-28, all four found) | VERIFIED | – |
| 02 FOR 2: fixture `kp1_plain_then_key_on_open_item` = (`_fm("hooks:", "-", " b", " c: d", TOOLS)`, {Read, Write}, None) | F2; Self-check 2 | VERIFIED | – |
| 02 FOR 3: under B3, the continuation branch after a block header is reachable only through Rule P's bare-header path | R2 trace, not run | UNSUPPORTED | Removed. B3 is not taken |
| 02 FOR 3: negative bn1 `a:` / `  \|` / `    t` / `b: c` loads and gives {Read, Write} | R2 prediction, not measured | UNSUPPORTED | Removed. Not needed without B3 |
| 02 FOR 3: H-1 `description: \|` / `    a` / `  b` / TOOLS gives {Read, Write} in today's test | R3 trace (Self-check 4) | VERIFIED | – |
| 02 FOR 3: PyYAML raises on H-1 ("expected <block end>, but found '<scalar>'") | R2 prediction from F15-F16 | UNSUPPORTED | Fixed: it becomes a step 1 measurement with a fixed outcome table (pin as kp3 / no change / back to R3). No message text goes into the docstring |
| 02 FOR 3: B2 (`bind`) and its negative bn2 `description: \|` / `  a` / `    b` / `  c` | R2 trace and prediction, not measured | UNSUPPORTED | Removed. B2 is not taken |
| 02 AGAINST 1: `_frontmatter_error`'s docstring lists 7 items (080, 087, 096, 104, 106, 111, 115) | tests/test_agent_tools.py L308 | VERIFIED | – |
| 02 AGAINST 1 (French): "PyYAML, js-yaml, gopkg.in/yaml.v3 de Go et Psych de Ruby produisent tous des formulations différentes" / "Vérifiez toujours quelle version de la spécification votre parseur d'exécution implémente."; translation correct | https://abacktools.com/fr/blog/how-to-detect-and-fix-yaml-errors (WebFetch 2026-11-28) | VERIFIED | – |
| 02 table (Spanish): "Los mensajes de error de YAML varían significativamente según el parser." / "Comprueba siempre qué versión de la especificación implementa tu parser en tiempo de ejecución."; translation correct | https://abacktools.com/es/blog/how-to-detect-and-fix-yaml-errors (WebFetch 2026-11-28) | VERIFIED | Same article as fr/ru (R2 L67), so one source |
| 02 AGAINST 2: messages differ by loader; Qiita "yaml: line XX: mapping values are not allowed in this context" and the quoting sentence; translation correct | F2; https://qiita.com/SnowCait/items/a0fbf676726624d6dca6 (WebFetch 2026-11-28) | VERIFIED | – |
| 02 AGAINST 2: "not checked" appears at 3 places in the docstring (L46, L63-L64, L108-L109) | tests/test_agent_tools.py L46, L63-L64, L108-L109 | VERIFIED | – |
| 02 AGAINST 3: counts 203 / 204 / 207 by option | arithmetic on base 200 | VERIFIED | The map's option gives F0 + 4 + h (Self-check 10) |
| 02 table (Russian): "PyYAML и js-yaml молча используют последнее вхождение, тогда как yaml.v3 в Go сообщает об ошибке." and Habr "Формат YML предъявляет строгие требования к индентации содержимого..."; translations correct | https://abacktools.com/ru/blog/how-to-detect-and-fix-yaml-errors ; https://qna.habr.com/q/1311488 (WebFetch 2026-11-28) | VERIFIED | – |
| 02 table (Dutch): "Zorg voor consistente inspringing om parsefouten te voorkomen." / "Je kunt een `key: value`-paar makkelijk op de verkeerde plek laten belanden, dus let goed op de inspringing!"; translation correct | https://www.datacamp.com/nl/blog/what-is-yaml (WebFetch 2026-11-28) | VERIFIED | – |
| 02 H-2: `a: \|` / 4 spaces / `  x` / TOOLS gives {Read, Write} in today's test | R3 trace (Self-check 5); `_fm` keeps whitespace-only lines (L477-L478) | VERIFIED | – |
| 02 H-2: PyYAML takes indent 4 from the blank line, so `  x` ends the scalar and the file is rejected | R2 prediction from F16 | UNSUPPORTED | Fixed: step 1 measurement with the same outcome table (pin as kp4 / no change / back to R3) |
**Totals:** 62 rows checked → **52 VERIFIED as-is**, **4 fixed**, **6 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
1. 01 Option B predictions (B1 + B2: D3 → pass, sc1 → INDENT(5), sc2 → pass). Not measured; option not taken.
2. 01 OQ2: B3 → `  m` NO_CONT(5). Not measured; not taken.
3. 01 OQ3: Rule P on landed lines → ` c: d` VALUE(5). Not measured; not taken.
4. 02 FOR 3: B3's reach trace. Not run; not taken.
5. 02 FOR 3: bn1 loads. Not measured; not taken.
6. 02 FOR 3: B2 (`bind`) and bn2. Not measured; not taken.

None of these may appear in 04/05/06 as a rule or a YAML fact.

## Decisions
- D1, scope: the smallest change that meets "Done looks like" (request L16). Pin all three request shapes, take no parser change (option A), and rewrite the stale sentence as a measured list. Why not B or B3: each would add a rule for 0 of 21 real lines (F8), and the predictions it rests on are unmeasured (Removed 1-6). D3 fails closed (114 audit L63-L64).
- D2, ids. `kp<n>_` is a known pass of a file every loader rejects; `kf<n>_` is a known fail-closed false error on a file every loader loads. Today no CASES key and no docstring token matches `\bk[pf]\d+_` (R3 Grep on tests/, 0 hits; the existing `k2_`, `k4_`, `kk1_`, `kk2_` do not match). Ids are fixed: kf1 (D3), kp1 (D5 (a)), kp2 (D5 (b)), kp3 (H-1, if pinned), kp4 (H-2, if pinned). A gap such as kp4 without kp3 is allowed.
- D3, H-1 and H-2 (R2's holes, one root cause with D3: how the test reads block-scalar content indent). Step 1 measures them, and the outcome table below fixes what follows. The request's guardrail (L12) covers measured shapes, so they cannot be measured and then left unlisted.
- D4, other stale labels (docstring L46-L49, L63-L67): not probed and not changed (outside request L7/L16). Named for A1 as a follow-up candidate.
- D-P, the probe rule for this item (it extends 115 D-P to info rows; this is the request's guardrail):
  - Step 1 runs before steps 2-3. The probe input, loader and version are never edited to match a prediction.
  - D3, D5 (a), D5 (b): the expected result is the 115 measurement (F1-F3). Any other result, in any loader or build → stop, and 03 goes back to R3.
  - H-1, H-2 outcome table (each row on its own):
    - (1) every loader in both builds raises, and the test gives {Read, Write} → pin it (kp3 / kp4) and add its docstring clause (step 3).
    - (2) every loader in both builds loads, and the test gives {Read, Write} → agreement. No fixture and no docstring line; 05 records it as information.
    - (3) anything else (loaders or builds disagree, or the test result differs from Self-check 4/5) → stop, and 03 goes back to R3.
  - A measured result that contradicts any text this 03 fixes word for word (the docstring paragraph, a fixture, an expected count) is a Deviation that sends 03 back to R3. It is never corrected silently in 04/05.

## Implementation map
In table cells `\|` is the Markdown escape for a plain `|` in the file. h = number of H rows (H-1, H-2) with outcome (1); h is 0, 1 or 2.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | PyYAML probe in I2's scratch dir, before any edit. Two runs as in 115: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso probe.py` (system 6.0.1, pure); (ii) user site with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (6.0.3, libyaml). For each of 5 frontmatter texts, load the text with `yaml.SafeLoader`, and with `yaml.CSafeLoader` if `yaml.__with_libyaml__`, and run today's `agent_tools` on the `_fm` form. Texts: D3 `'hooks:\n- \|\n x\ntools: Read, Write\n'`; D5 (a) `'hooks:\n-\n b\n c: d\ntools: Read, Write\n'`; D5 (b) `'a:\n  \|\n    t\n  m\ntools: Read, Write\n'`; H-1 `'description: \|\n    a\n  b\ntools: Read, Write\n'`; H-2 `'a: \|\n' + ' ' * 4 + '\n  x\ntools: Read, Write\n'`. Print `yaml.__version__`, `__with_libyaml__`, and per loader `loads <value>` or `<ExceptionClass> (<problem>)`. Where CSafeLoader is absent, print "not measured (CSafeLoader absent, <version>)". Paste the env-check line (RI-015) | scratch dir; tests/test_agent_tools.py as on the branch | probe table in 05 (text, test result, expected, each loader and version); the exact texts; h | D-P: D3, D5 (a), D5 (b) must equal F1-F3 (test INDENT(4) / {Read, Write} / {Read, Write}; D3 loads `['x\n']`, D5 (a) ScannerError, D5 (b) ParserError in every loader). H-1 and H-2: test {Read, Write} (Self-check 4, 5); their loader verdicts decide outcome (1), (2) or (3). Outcome (3), or any D3/D5 change → stop, 03 back to R3. I3 re-runs the probe, and its table must equal 05's | 5 texts. D3/D5 measured 3 times each (114/115 I2, I3, A1); H-1/H-2 measured 0 times before this step. Every outcome has a defined result (D-P table), so no empty case |
| 2 | tests/test_agent_tools.py CASES: after `kk2_plain_on_open_item` (L768), add the comment line `# Item 119: measured disagreements with PyYAML (kp = known pass, kf = known fail-closed error); making one agree is a fix: rename its id and update the module docstring.`, then `"kf1_block_item_one_col": (_fm("hooks:", "- \|", " x", TOOLS), None, INDENT.format(4)),` `"kp1_plain_then_key_on_open_item": (_fm("hooks:", "-", " b", " c: d", TOOLS), {"Read", "Write"}, None),` `"kp2_plain_at_block_header_col": (_fm("a:", "  \|", "    t", "  m", TOOLS), {"Read", "Write"}, None),` and only if step 1 gave outcome (1) for that row: `"kp3_block_dedent_inside": (_fm("description: \|", "    a", "  b", TOOLS), {"Read", "Write"}, None),` / `"kp4_block_blank_wider": (_fm("a: \|", " " * 4, "  x", TOOLS), {"Read", "Write"}, None),`. No parser change | step 1 h | 3 + h cases | `pytest tests/test_agent_tools.py` → `F0 + 3 + h passed`, 0 failed, where F0 is I2's own count for the file before step 2 (each case pins today's result, Self-check 1-5). 05 pastes the pytest line and F0 | kp/kf ids in CASES: 0 today (R3 Grep `\bk[pf]\d` in tests/, 0 hits) → 3 + h after. Real tree: 0 of 21 frontmatter lines (7 files × L2-L4) has any of the 5 shapes (F8) |
| 3 | Same file. (a) Module docstring: in the "Item 115" paragraph, delete from "Not checked (YAML's reading not checked):" to the paragraph end ("…`    t` / `  m`)."), so it ends "…This says nothing about what Claude Code does with such a file." (b) Add the "Item 119" paragraph below as the last paragraph, wrapped to the docstring's width, with `<versions>` and the H clauses filled from step 1. (c) After `test_agent_tools_parser`, add `KNOWN_RE` and `test_known_disagreements_named` (code below) | step 1 printout; step 2 ids | docstring; 1 test | `pytest tests/test_agent_tools.py` → `F0 + 4 + h passed`. 05 runs `ast.get_docstring` (flattened) and shows: the "Item 119" paragraph equals the step 3 text with the fills; "YAML's reading not checked" occurs exactly 2 times (L46, L64; the L109 one is gone); each kp/kf id occurs once in the docstring | Guard selector: today 0 ids on both sides (an empty set, which the guard turns into a failure); after: 3 + h docstring ids = 3 + h CASES ids |
| 4 | Mutants G1-G5 on a scratch copy, as exact before → after strings. The runner asserts each before-string matches exactly once, restores the file (sha256 check), and runs with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. G1 (docstring → CASES direction): docstring `` `kp1_plain_then_key_on_open_item` `` → empty. G2 (kp conjunct): two edits, `` `kf1_block_item_one_col` `` → `` `kp5_block_item_one_col` `` and `"kf1_block_item_one_col": (` → `"kp5_block_item_one_col": (`. G3 (kf conjunct): `` `kp2_plain_at_block_header_col` `` → `` `kf5_plain_at_block_header_col` `` and `"kp2_plain_at_block_header_col": (` → `"kf5_plain_at_block_header_col": (`. G4 (CASES → docstring direction): `"kf1_block_item_one_col": (` → `"d3b_block_item_one_col": (`. G5 (empty set): `re.compile(r"\bk[pf]\d+_\w+")` → `re.compile(r"\bkq\d+_\w+")` | file after step 3 | kill table in 05: failed ids from junit XML, the assertion message, full pytest line, and the runner's `ROWS n` line | Each row fails exactly `test_known_disagreements_named` (1 failed, F0 + 3 + h passed) with message: G1, G4 `docstring ids != CASES ids`; G2 `kp entry expects an error`; G3 `kf entry expects a pass`; G5 `no kp/kf ids`. A different failed set or message → Deviation with run output; 0 failed → stop, back to R3 | 5 rows (`ROWS 5`), 5 predicted killed, 0 equivalent (Self-check 9) |
| 5 | Full suite and real tree | repo | pytest line | `pytest` → `S0 + 4 + h passed, 1 skipped`, where S0 is I2's own suite base before step 2. `test_no_shell_agents_leave_commands_to_orchestrator` passes | Real tree: 7 files, 21 frontmatter lines, 0 change (no parser change; F8) |
| 6 | templates/build-plan.md, under `## Guardrail tests`, after the "Compound checks" line, add one line: `- Info rows: <probe info row> → the 03 text or fixture it supports; a measured result that contradicts text 03 fixed word for word (a docstring, a label, a count) is a Deviation that sends 03 back to R3, the same as a fixture mismatch (item 119)`. Rule text: needs the person's OK in PR review | – | 1 template line | 05 shows `git diff templates/build-plan.md` (one `+` line, nothing removed); `tests/test_pipeline_check.py::test_rules_branch_template_line` and `::test_added_rule_template_line` still pass (they pin other lines of this file) | – |

Step 3 (b) "Item 119" paragraph (exact text; `<versions>` = what step 1 printed, for example "PyYAML 6.0.1 (SafeLoader) and 6.0.3 (SafeLoader and CSafeLoader)"; `<H1>` and `<H2>` are empty unless that row had outcome (1)):

"Item 119: the frontmatter shapes below were measured to disagree with PyYAML. Each is pinned by the CASES id named with it. A `kp` id is a known pass and a `kf` id a known fail-closed false error. Making one agree is a fix: its id is then renamed and its entry here removed, and test_known_disagreements_named checks that the ids here and in CASES match. Measured on <versions>, items 115 and 119. Known passes of files PyYAML rejects (every loader raises): a key or plain line at the content column of an open `- ` item after a plain line there (`-` / ` b` / ` c: d`, `kp1_plain_then_key_on_open_item`); a line with no `: ` at a bare block header's column after its content (`a:` / `  |` / `    t` / `  m`, `kp2_plain_at_block_header_col`)<H1><H2>. Known fail-closed false errors (every loader loads the file): block-scalar content one column past the dash of a `- |` item (`hooks:` / `- |` / ` x`, `kf1_block_item_one_col`). That does not show that no other file PyYAML rejects passes. This says nothing about what Claude Code does with such a file."

- `<H1>` = "; a block-scalar content line indented less than the first content line but past the header's key (`description: |` / `    a` / `  b`, `kp3_block_dedent_inside`)"
- `<H2>` = "; a whitespace-only line before block-scalar content with more spaces than the first content line (`a: |` / four spaces / `  x`, `kp4_block_blank_wider`)"

Step 3 (c) code (plain Python 3.10; `re` is already imported):
```python
KNOWN_RE = re.compile(r"\bk[pf]\d+_\w+")


def test_known_disagreements_named():
    """Item 119: every kp/kf CASES id is named in the module docstring and back; kp pins a pass, kf an error."""
    assert __doc__ is not None, "module docstring missing (run without -OO)"
    pinned = {c for c in CASES if KNOWN_RE.fullmatch(c)}
    assert pinned, "no kp/kf ids in CASES (item 119 pins kf1, kp1, kp2 until fixed)"
    named = set(KNOWN_RE.findall(__doc__))
    assert named == pinned, f"docstring ids != CASES ids: {sorted(named ^ pinned)}"
    for c in sorted(pinned):
        tools, error = CASES[c][1:]
        if c.startswith("kp"):
            assert (tools, error) == ({"Read", "Write"}, None), f"kp entry expects an error: {c}"
        else:
            assert tools is None and error is not None, f"kf entry expects a pass: {c}"
```
G5's failure message is the second assert's text, which starts "no kp/kf ids".

Prevention guardrail (BUG; the request's L12, plus one check that runs):
- Every measured disagreement on this item's shapes is a CASES pin named in the docstring (steps 2-3). `test_known_disagreements_named` fails if the two lists drift apart, if a kp/kf pin's meaning flips, or if none is found (G1-G5).
- The probe's info rows have expectations, and a contradiction of 03-fixed text goes back to R3 (D-P, this item). For later items the same rule goes into templates/build-plan.md (step 6, person's OK).
- No completeness claim. The disclaimer stays.

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| PyYAML verdicts for H-1, H-2 (step 1) | not measured before step 1 | No claim and no fixture until measured. Outcome (3), or no output for a row → stop, 03 back to R3. Never assumed to be "raises" |
| CSafeLoader in run (i) (step 1) | 6.0.1 under `-I` has no libyaml | "not measured (CSafeLoader absent, 6.0.1)", as in 115 |
| `<versions>` (step 3 docstring) | probe printed no version | Stop. The docstring is not written with a guessed version |
| Module `__doc__` (step 3 guard) | python run with `-OO` | The guard fails: "module docstring missing (run without -OO)". It never passes on a missing docstring |
| kp/kf ids (step 3 guard) | 0 ids found (broken regex, all pins deleted) | The guard fails: "no kp/kf ids in CASES". Not a vacuous pass (G5) |
| Base counts F0, S0 (steps 2, 5) | 116-118 share the branch | I2 takes them from its own runs before step 2. 03 gives only F0/S0-relative counts |
| Claude Code's YAML reader | not named anywhere | No runtime claim; the disclaimer stays |

## Self-check
R3 traced these by hand (no shell) on tests/test_agent_tools.py as read. `n = i + 2` (`_fm` line 1 is `---`). S = stack, K = kind, L = last_open, prev = (column, open). `hooks:` / `a:` / `description:` at column 0 open S [0] with K map, and are the first line, so no C/P branch runs.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. kf1 expects INDENT(4) | INDENT when popped and S[-1] ≠ ind (L377-L381) | `hooks:` S [0], L[0] True, prev_open True. `- \|`: 096 item after open key, ok; `_node`: e = 2, col = 2, t `\|` → sb. Lands on 0; MAP_ITEM needs L[0] False, it is True → ok. Levels {0, 2}, K[2] None; prev = (2, False) (sb, so not the dash branch); block = 2. ` x`: 1 > 2 F → block ends; prev (2, False): 1 > 2 F → structure; pop 2 → S [0]; 0 ≠ 1 → INDENT; i = 2 → n = 4 | INDENT(4) = measured F1 |
| 2. kp1 expects {Read, Write} | no check fires | `-`: ITEMS_RE `-$` e = 1, col 1, open; lands on 0 (L True); levels {0, 1}, K[1] None, prev (1, True). ` b`: prev open → structure; lands on 1; K None → no SEQ_LEVEL/NO_KEY; prev (1, False). ` c: d`: 1 > 1 F → structure; key `c`, value `d` no colon; lands on 1, K None → no check. TOOLS: pops 1, lands on 0, key; `_field` → Read, Write | {Read, Write} = measured F2 |
| 3. kp2 expects {Read, Write} | 115 Self-check 30 | `  \|` P → prev (0, False), block 2; `    t` content (4 > 2); `  m`: 2 > 2 F → block ends; 2 > 0 → continuation; no colon; cont True → no error. TOOLS lands on 0 | {Read, Write} = measured F3 |
| 4. H-1 test result | block skip (L353-L355) | `description: \|`: key, t `\|` → sb; S [0]; prev (0, False); cont True; block 0. `    a`: 4 > 0 skip. `  b`: 2 > 0 skip. TOOLS: 0 > 0 F → block ends; 0 > 0 F → structure; lands on 0, key | {Read, Write} (expected test result in step 1) |
| 5. H-2 test result | block skip; blank line rule | `a: \|` as row 4, block 0. 4-space line: VALUE_START_RE finds no `\S` → no match; `t = ""` → skip. `  x`: 2 > 0 skip. TOOLS ends the block, lands on 0 | {Read, Write} |
| 6. Step 2 BASE | each new case pins today's result | rows 1-3 = measured results; kp3/kp4 added only with outcome (1), where the test result is {Read, Write} (rows 4, 5) | 0 new failures → `F0 + 3 + h passed` |
| 7. Guard today and after | pinned = CASES keys matching `\bk[pf]\d+_\w+`; named = docstring matches | Today: Grep `\bk[pf]\d` in tests/ → 0 hits, so pinned = named = ∅, and the new `assert pinned` would fail (the test does not exist yet). After step 3: pinned = {kf1, kp1, kp2} + h; the docstring names exactly those (the Item 119 text has kf1, kp1, kp2, plus kp3/kp4 only through `<H1>`/`<H2>`, which are filled only with outcome (1)). kp1, kp2 (and kp3, kp4) expect ({Read, Write}, None); kf1 expects (None, INDENT(4)) | guard passes on the build |
| 8. No false match | regex on existing text | Existing keys `k2_item_after_reset_key`, `k4_reopened_level_map`, `kk1_plain_on_map_level`, `kk2_plain_on_open_item`: `k2`/`k4` have no `p`/`f`, and `kk` has `k`, not `p`/`f`, after the first `k` → no match. The docstring before step 3 has 0 hits; the new paragraph's `` `kp` `` / `` `kf` `` and "test_known_disagreements_named" have no digit after `kp`/`kf` → no match | 0 false ids |
| 9. Mutants G1-G5 | each data edit breaks exactly one guard condition; parser cases still pass | G1: named = pinned − {kp1} → equality fails. G2: kp5 in both lists, so equality holds; kp5 expects (None, INDENT(4)) ≠ ({Read, Write}, None) → "kp entry expects an error"; case kp5 itself passes (same text and expectation). G3: kf5 expects ({Read, Write}, None); tools not None → "kf entry expects a pass". G4: pinned lacks kf1 (`d3b_` does not match), named has it → equality fails; case d3b passes. G5: the regex matches no key → pinned = ∅ → "no kp/kf ids". Each before-string occurs once: backticked ids only in the docstring, `"<id>": (` only in CASES, the `re.compile` text only at KNOWN_RE | 5 of 5 killed, each with 1 failed (the guard) |
| 10. Counts | F0 + new tests | step 2 adds 3 + h parametrized cases; step 3 adds 1 test. File: F0 + 3 + h + 1 = F0 + 4 + h. Example with F0 = 200 (115 A1, before 116-118) and h = 0: 200 + 4 = 204; h = 2: 206. Suite: S0 + 4 + h. Mutant rows: G1-G5 = 5 | as in steps 2, 3, 5; `ROWS 5` |
| 11. Docstring label count | "YAML's reading not checked" occurrences (flattened) | Today 3 (L46, L64, L108-L109). Step 3 (a) deletes the L108-L109 sentence → 3 − 1 = 2. The Item 119 paragraph does not contain the phrase | 2 after the build |
| 12. Step 3 (a) leaves a correct end | the 115 paragraph after the deletion | The text before "Not checked" is "…This says nothing about what Claude Code does with such a file." (L107-L108), so the paragraph ends on that sentence | ends as stated |

`check_handoff output (run by the orchestrator 2026-11-28 23:41 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 62
totals line: 62 rows -> 52 as-is, 4 fixed, 6 removed
PASS
```
