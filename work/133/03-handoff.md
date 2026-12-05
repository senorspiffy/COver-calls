# 03 Research hand-off - 133
Status: READY
## Fact check
Every cited source was opened: the three web pages (docs.python.org ast and compound_stmts, github.github.com/gfm) by WebFetch on 2026-11-30, and every repo file and line at the checkout (branch daily-fixes/2026-11-30) by Read/Grep. Nothing was run (no shell, item 072). "By reading" means I traced the code by hand, and I2 must measure it before asserting it.

| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: expr/stmt nodes have lineno, col_offset, end_lineno, end_col_offset; lineno/end_lineno are the first and last lines, 1-indexed | https://docs.python.org/3/library/ast.html ("first and last line numbers of source text span (1-indexed ...)") | VERIFIED | – |
| 01 F2: end positions are optional | same page: "the end positions are not required by the compiler and are therefore optional" | VERIFIED | – |
| 01 F3: If/While/Assert `test` wording | same page: If "holds a single node, such as a Compare node"; While and Assert "holds the condition, such as a Compare node" | VERIFIED | – |
| 01 F4: if/while conditions are `assignment_expression` | https://docs.python.org/3/reference/compound_stmts.html (`if_stmt: "if" assignment_expression ":" suite ...`, `while_stmt: "while" assignment_expression ":" suite ...`) | VERIFIED | – |
| 01 F5: NamedExpr is the walrus node (3.8); target and value are single nodes | ast page ("both target and value must be single nodes", "Added in version 3.8") | VERIFIED | – |
| 01 F6: Constant values: str, bytes, int, float, complex, bool, None, Ellipsis | ast page | VERIFIED | – |
| 01 F7: BinOp "a binary operation (like addition or division)"; left/right any expression | ast page | VERIFIED | – |
| 01 F8: get_source_segment returns None when location info is missing (3.8) | ast page | VERIFIED | – |
| 01 F9: ast.walk "in no specified order"; keys() sorts by _pos | ast page; scripts/conjuncts.py L396 | VERIFIED | – |
| 01 F10: comprehension.ifs "a list of test expressions"; match_case guard | ast page | VERIFIED | – |
| 01 F11: the parenthesised walrus segment excludes the parens (measured by A1/I3) | logs/audit/2026-11-30-125.md L246 (`g/test@+19.1:negate y := a.next`); work/125/06 L5445 | VERIFIED | – |
| 01 A1: L204 tests the window on the test node `t`; i3x1's cell is "test window on the If/While stmt line, not the test node"; the exact edit text is not quoted | conjuncts.py L204; 125/06 L5634, L5444 | VERIFIED | – |
| 01 A2: `_keyed` excludes only BoolOp, Compare, UnaryOp(Not) and a listed Call; i3x7/8/9 add NamedExpr/Constant/BinOp; a1r3-i3x7-namedexpr is the same edit | conjuncts.py L177-L180; 125/06 L5640-L5642; audit L243-L244 | VERIFIED | – |
| 01 A3: there is no NamedExpr, Constant or BinOp test fixture, and no test on a later line than its if/while (tests L318-L386) | tests/test_conjuncts.py | WRONG (line range only) | The c7 fixtures run from L315 (BT_SRC) to L386 (c7b). The substance holds: BT, nt, w2, k21, c7b hold no such shape. |
| 01 A4: c6 counts `a + 1` as binop 1 plus int-constant 1; `True` is not counted (bool); NamedExpr/Attribute are not counted | conjuncts.py L219-L226 (`type(node.value) in (int, float)`) | VERIFIED | – |
| 01 A5: pin a-1 expected outputs (`--lines 3-3` gives the key with exit 0; `2-2` gives `ERROR empty window: lines 2-2 in h` with exit 2) | conjuncts.py L144-L145, L204, L396-L397, L454-L456 (by reading) | VERIFIED | – |
| 01 A6: pin a-2 expected outputs (3 keys at +1/+3/+5, binop 1, int-constant 1, CONJUNCTS 3) | conjuncts.py L166-L226, L388-L397 (by reading) | VERIFIED | – |
| 01 A7: the c7 docstring already says the window applies to the test node, and only BoolOp/Compare/not/listed Call are keyed | conjuncts.py L24-L28 | VERIFIED | – |
| 01 B1: `coverage` pools every "out" `\|` line and every column-0 `equivalent:` line of every md | conjuncts.py L423-L439 | VERIFIED | – |
| 01 B2: Deviation 13: N 22-35 renamed to N+2, 58 cells, `.22`/`.23` are now `test`, before the rename the check printed 12 UNKNOWN and exit 1; A1 difflib "renamed 58 other 4" | 125/05 L9017, L8804, L8858-L8859, L8897; audit L250 | VERIFIED | – |
| 01 B3: stale-row hazard (07 Round 3 item 4); 04 asked only for "R2 rows plus every new or renamed key row" | 125/07 L18; 125/04 L445 | WRONG (quote) | The hazard is VERIFIED (07 L18). R1 paraphrased 04 L445, and the exact text is "the R2 rows (mt1-mt15, mt12b, a1-dup-unknown, q1, and every new or renamed `coverage` key row)". The meaning is unchanged. |
| 01 B4: several `Mutant rows:` tables per round are normal: 124/06 has 3+3, 130/06 has 2, 123/06 has 2 | Grep `^(## \|Mutant rows:)` on 123/124/130 06 | VERIFIED | 124/06 L55/164/262 under L28 and L364/493/591 under L321; 130/06 L151/198 under L112; 123/06 L128/170 under L62 |
| 01 B5: RUN_HEADING (L568), `_section_flags` (L1762), the mutant_rows_problems locator (L1097-L1111) | scripts/check_pipeline.py | VERIFIED | – |
| 01 B6: under b1 the dogfood `CHECK 78 of 78` would still hold (UNVERIFIED) | 125/05 L5617-L8990 | UNSUPPORTED as written (not computed) | Now computed by reading. The last section (L5617 `## Test output (round 3, pasted)` to L8990) holds table rows L5725-L5802, which are 78 key rows in the same order as the 78 listed keys at L8811-L8888. 228 `\| coverage/` rows in the file = 75 + 75 + 78, so no other coverage row is in that section. Result: 78 of 78. I2 measures it (map step 7). |
| 01 B7: b2 is a RULE_PATHS change (templates/); RI-010 root cause | check_pipeline.py L600; recurring-issues RI-010 | VERIFIED | – |
| 01 B8: option b3 (fail on one key with differing Mutation cells) may be workable | no source; 125/05 L123 shows only that Mutation is free text | UNSUPPORTED | Removed. b3 is not adopted. |
| 01 C1: GFM trims spaces between pipes and cell content; leading/trailing pipes are recommended for clarity | https://github.github.com/gfm/ ("Spaces between pipes and cell content are trimmed"; "A leading and trailing pipe is also recommended for clarity of reading") | VERIFIED | – |
| 01 C2: header must match delimiter cell count; table breaks at the first empty line; `coverage` checks neither | GFM page; conjuncts.py L426-L431 | VERIFIED | – |
| 01 C3: L431 split of `\|k\|KILLED\|` gives cell 1 = `k`; a1-pipe-space is `startswith("\| ")` and fails closed | conjuncts.py L431; audit L81, L114 | VERIFIED | – |
| 01 C4: check_pipeline's mutant_rows_problems takes rows with `startswith("\|")` | check_pipeline.py L1101, L1106 | VERIFIED | – |
| 01 C5: pin c-1 expects `(0, [*P1, _check_line(45, 0, 0)])`; a1-pipe-space gives MISSING | tests L158, L178-L184, L449-L451; conjuncts.py L431 (by reading) | VERIFIED | – |
| 01 Numbers: 6 survivor rows = 4 I3 edits + 1 A1 duplicate + 1 A1 edit | 125/06 L5634, L5640-L5642; audit L75, L228 | VERIFIED | – |
| 01 Numbers: a-2 `CONJUNCTS 3`, binop 1, int-constant 1 | arithmetic below (Self-check) | VERIFIED | – |
| 01 Numbers: a-1 loc +2 = 3 − 1 | rule f, conjuncts.py L397 | VERIFIED | – |
| 01 Numbers: 14 atoms (22..35), 58 cells | 35 − 22 + 1 = 14; 125/05 L8804 "58 cells (29 per table)" | VERIFIED | – |
| 01 Numbers: P1 has 45 keys | tests L40-L90 (`CONJUNCTS 45`) | VERIFIED | – |
| 02: audit L228, L246, L250, L255 and follow-ups L262-L273 quoted | logs/audit/2026-11-30-125.md | VERIFIED | – |
| 02: with no `--lines`, i3x1 gives the same output as the build | 125/06 L5444; conjuncts.py L145 (`window is None or ...`) | VERIFIED | – |
| 02: i3x6 SURVIVED; "I have not checked whether it is equivalent (UNVERIFIED)" | 125/06 L5639, L5443 | UNSUPPORTED as written | I3 judged i3x6 equivalent with a reason (06 L5443: a `test` item never shares a node or span with another item, the same reason as mf2). It stays out of scope and is not pinned here. |
| 02: the 4 column-0 `equivalent:` lines (125/05 L2583-L2586) "sit in the round 2 section only" | Grep `^## ` on 125/05: L52 `## Test output (pasted, not summarized)`, L2770 `## Test output (round 2, pasted)` | WRONG | They sit in the round 1 section (L52-L2769). Under round-scoped equivalents none of them is read. The 4 keys are still covered, by their round 3 rows L5726/L5744/L5748/L5749. The rest of the claim (no renumbered atom; a row in every table) is VERIFIED. |
| 02: `_in` reads only lineno (L145); Known gaps L60-L64 | conjuncts.py | VERIFIED | – |
| 02 FOR 1: last section of 125/05 is L5617-L8990, with the only round 3 `Mutant rows: 161` (L5721); the dogfood 78 of 78 should hold (UNVERIFIED) | 125/05 Grep | UNSUPPORTED as written (not computed) | Same computation as the 01 B6 row: 78 of 78 by reading. I2 measures it (step 7). |
| 02 FOR 2: If lineno 2, test lineno 3 in pin a-1; testing both edges covers either mutant form | conjuncts.py L145, L204 (by reading) | VERIFIED | – |
| 02 FOR 3: `_table` ends in "\n" with no blank line; k20 is at L466-L469 | tests L178-L180, L466-L469 | VERIFIED | – |
| 02 AGAINST 1: I3's round 3 run of 172 rows took 5m4.693s; 125/05 is over 9,000 lines | 125/06 L5466, L5469; 125/05 L8993-L9032 | VERIFIED | – |
| 02 AGAINST 2: every current `--check` test md is built by `_table` with no run heading | tests L178-L180, L370-L380, L439-L548; also tests/conjuncts_fixture_122_05.md (only `Mutant rows: 97` at L1, no heading) | VERIFIED | – |
| 02 AGAINST 3: the walrus segment was measured on 3.11/3.13 only; 3.10 not run | conjuncts.py L6-L7; RI-008 | VERIFIED | – |
| 02: R2 for 134 logged `languages: N/A` | logs/research/2026-11-30.md L7 | VERIFIED | – |

**Totals:** 48 rows checked → **41 VERIFIED as-is**, **6 fixed**, **1 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)
Fixed: 01 A3 (line range), 01 B3 (quote), 01 B6 (now computed), 02 i3x6 (I3's equivalence reason), 02 equivalent-lines section (WRONG section), 02 FOR 1 (now computed).

## Removed claims
- 01 B8 / option b3: no source shows it would work, and it is not adopted. Nothing replaces it.

## Implementation map
Decisions taken (01 open questions 1-5, 02 AGAINST 1-3):
- (b) is b1: a code check, not template text. b2 is not adopted, so no RULE_PATHS file changes and the person's OK is not needed for this item. AGAINST 1 is accepted on the record: each round's last run section must hold a row (or a section-local `equivalent:`) for every printed key, so I2 re-runs the full table each round. 125 round 3 already did this (161 of 161 rows, Deviation 13), and the cost was 172 rows in 5m4.693s (06 L5466).
- The headless case (AGAINST 2) is settled as "an md with no run heading is one section, read whole", the same as today. It is pinned by the unchanged k1-k23 and r-b tests and stated in the docstring's Known gaps. Feasibility: 0 of the 80 step files of items 091-130 have no run heading (every 05 and 06 of 091-130 has at least one `## Test output` / `## Tests re-run` line, Grep count 2026-11-30). Item 091's STRAY_RUN_HEADING check already makes any differently named run heading INCOMPLETE.
- `equivalent:` lines are round-scoped (02 recommendation), so a stale equivalent cannot cover a renumbered key.
- (a): pin a-1 covers both statement kinds and both window edges, because i3x1's exact text is not quoted (01 A1). (c): the pin is adopted and the docstring keeps `|` (01 C4).
- In the table below, `\|` inside code is a markdown-escaped `|`. Write it as a plain `|` in Python.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | tests/test_conjuncts.py: new `test_a1_window_on_multiline_test_node` (kills i3x1), parametrized over 4 ids. Source string (explicit "\n" form, no leading newline): `def h(a):\n    if (\n        a\n    ):\n        pass\n    while (\n        a\n    ):\n        pass\n` (def L1, `if (` L2, `a` L3, `while (` L6, `a` L7). Expected outputs: `3-3` → `(0, ["h/test@+2.1:negate a", *ZEROS, "CONJUNCTS 1"])`; `7-7` → `(0, ["h/test@+6.1:negate a", *ZEROS, "CONJUNCTS 1"])`; `2-2` → `(2, ["ERROR empty window: lines 2-2 in h"])`; `6-6` → `(2, ["ERROR empty window: lines 6-6 in h"])` | rule c7/b; conjuncts.py L144-L145, L204, L454-L456 | 4 new test ids | All 4 pass on the build. The i3x1 row is KILLED by at least one id (a statement-line window empties 3-3/7-7 or fills 2-2/6-6). I2 prints the build output before asserting (01 Q5) | Window 3-3: 1 of the 2 test nodes passes (L3); 7-7: 1 of 2 (L7); 2-2 and 6-6: 0 of 2, so the result is the named `ERROR empty window`, exit 2 (rule b). Computed by reading L145 and L204 |
| 2 | tests: new `test_a2_bare_namedexpr_constant_binop_tests` (kills i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr). Source `def g(a):\n    while (y := a.next):\n        pass\n    while True:\n        pass\n    if a + 1:\n        pass\n`. Expected `(0, ["g/test@+1.1:negate y := a.next", "g/test@+3.1:negate True", "g/test@+5.1:negate a + 1", "NOT LISTED other-call 0", "NOT LISTED subscript 0", "NOT LISTED binop 1", "NOT LISTED augassign 0", "NOT LISTED int-constant 1", "CONJUNCTS 3"])`. One function, no `--lines` | rule c6/c7 | 1 new test id | Passes on the build. Each of the 4 mutant rows drops exactly one key with exit 0 and is KILLED | – (no window or filter; 3 of 3 bare tests keyed, by reading `_keyed` L177-L180) |
| 3 | tests: new `test_k24_no_space_row_covers  # kills a1-pipe-space`: `gone = P1_KEYS[5]`; md = `_table([k for k in P1_KEYS if k != gone]) + f"\|{gone}\|KILLED\|\n"`; expect `(0, [*P1, _check_line(45, 0, 0)])`. Docstring rule h: "an 'out' line starting with `\|` (with or without a space after it)" | rule h; L431 | 1 new test id; docstring clause | Passes on the build; a1-pipe-space KILLED (gives `MISSING fx/cmp@+1.2:gt`, exit 1) | Row form: 1 of 1 no-space row covers (by reading L431 split → `['', 'fx/cmp@+1.2:gt', 'KILLED', '']`) |
| 4 | scripts/conjuncts.py `coverage` (b1): per md, take the `_md_lines` rows. If any "out" row `re.match`es an opener in `check_pipeline.RUN_HEADING.values()` (both `## Test output\b` and `## Tests re-run\b`, read from that dict, not copied), read only the rows after the LAST such opener that `cp._section_flags(rows, <union>)` marks inside (so the section closes at the next "out" `# `/`## ` row, and `### ` does not close). Otherwise read the whole md. Inside the read rows, `\|` rows and column-0 `equivalent:` lines work exactly as today. `--check` stays repeatable and pooled across mds. Docstring rule h is rewritten to say all of this, and Known gaps adds: "an md with no run heading is read whole, so a non-template md is not round-scoped" | conjuncts.py L423-L439; check_pipeline L568, L1762 | changed `coverage` (+ an optional helper) and docstring | All existing tests pass unchanged (k1-k23, k21, r-b: headless, so read whole). Step 5 pins pass. No ERROR is added | 125/05: 78 of 78 listed `coverage` keys covered by the last section (L5617-L8990, rows L5725-L5802); step files 091-130: 80 of 80 have an opener, 0 read whole; the last round's tables sit inside the last section in 123/06 (2 of 2 markers), 124/06 (3 of 3), 130/06 (2 of 2). By reading (Grep line numbers) |
| 5 | tests: b1 pins, each with whole expected output, using P1/fx, `gone = P1_KEYS[5]` = `fx/cmp@+1.2:gt`. **(i)** `## Test output (pasted, not summarized)` + full `_table(P1_KEYS, ["fx/cmp@+99.1:gt"])`, then `## Test output (round 2, pasted)` + `_table(P1_KEYS minus gone)` → `(1, [*P1, "MISSING fx/cmp@+1.2:gt", _check_line(45, 1, 0)])`: the stale row does not cover, and the stale unknown is not reported. **(i-06)** the same with `## Tests re-run (output)` / `## Tests re-run (round 2)`. **(ii)** `## Tests re-run (output)` (empty), then `## Tests re-run (round 2)` + `_table(P1_KEYS[:20])` + `### more` + `_table(P1_KEYS[20:])` → `(0, [*P1, _check_line(45, 0, 0)])`. **(iii)** round 1 section: `_table(P1_KEYS minus gone)` + `equivalent: {gone} r`; last section: `_table(P1_KEYS minus gone)` → MISSING gone, exit 1. **(iii-b)** the same line inside the last section → `(0, ...45, 0, 0)`. **(iv)** last section `_table(P1_KEYS minus gone)`, then `## Deviations from plan` + `\| {gone} \| KILLED \|` → MISSING gone. **(v)** `## Test output (...)` + full table, then a fenced (```) `## Test output (round 9)` line, or (id "indented") `  ## Test output (round 9)` → `(0, ...45, 0, 0)`. **(vii)** last section with `\| {gone} \| SURVIVED \|` → covers (Known gap: outcome not read) | step 4 rule | ~8 new test ids | Every pin passes on the build. On today's pooled code, (i) and (i-06) print no MISSING line and print `UNKNOWN fx/cmp@+99.1:gt` with `_check_line(45, 0, 1)` instead, and (iii) exits 0. So all three fail there, which shows they pin the new rule. Mutants KILLED: read every section (i), first section not last (i), only the 05 opener (i-06), only the 06 opener (i), `equivalent:` file-wide (iii), no close at `## ` (iv), fence/indent state ignored for openers (v) | Each fixture has 1 or 2 openers; the last section holds 44 or 45 of the 45 keys as stated per pin. Computed by reading |
| 6 | 05 mutant run via scripts/mutants.py: the 6 target rows (i3x1, i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr, a1-pipe-space), the step 5 b1 mutants, and the Compound checks rows for the changed `coverage` (and any new helper): one row per printed key, in a full table in the latest `## Test output` section. PYTHONDONTWRITEBYTECODE=1 + fresh PYTHONPYCACHEPREFIX env line (RI-015); FILE sha256, CLEAN, BASE exit 0, same ids (RI-016) | build commit | 05 `Mutant rows:` table | All 6 targets and every b1 mutant are KILLED by a named test; survivors get an `equivalent:` line inside the last section; ROWS = marker = table rows (RI-006) | – |
| 7 | Measurements (pasted whole in 05): (a) `python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/133/05-build-report.md` exit 0 (S-I2). (b) Feasibility probe on 125's data: `git show 78ee5ad:scripts/conjuncts.py > <scratch>/c125.py; python3 scripts/conjuncts.py <scratch>/c125.py coverage --check work/125/05-build-report.md` → expect `CONJUNCTS 78`, `CHECK 78 of 78 listed covered, 0 missing, 0 unknown`, exit 0 under b1 | build | pasted outputs | (a) exit 0; (b) the printed CHECK line equals 78 of 78. If not, a Deviation says why and the printed number stands | 78 of 78 expected (computed by reading, see the 01 B6 row) |
| 8 | 05/06 text: i3x6 stays open (I3: equivalent, 06 L5443); "c7 fully pinned" is not claimed. No ccbot/, config/, broker or order change | – | note | Grep 05 for "i3x6" | – |

Rule trace (request → rule → test): (a) multi-line test window → c7 "window applies to the test node" → step 1. (a) NamedExpr/Constant/BinOp → c7 "already keyed" list → step 2. (b) latest round only → rule h (step 4) → step 5 (i), (i-06), (iii). (c) `|key|` → rule h → step 3. Done-looks-like "a stale row from an older table no longer covers a new key" → step 5 (i).

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| Run heading in a `--check` md (step 4) | The md is one section and is read whole. This is a stated rule in the docstring's Known gaps, not a filled value; 0 of 80 step files (091-130) reach it | Docstring: "an md with no run heading is read whole, so a non-template md is not round-scoped" |
| Rows/equivalents in the last run section (step 4) | Every key with no row there is reported missing; never a pass | `MISSING <key>`, exit 1 |
| A `--check` md file (unreadable) | Existing error, unchanged | `ERROR unreadable: <md> (<detail>)`, exit 2 |
| `--lines` window with no key (step 1, edges 2-2/6-6) | No `CONJUNCTS 0`; an error | `ERROR empty window: lines A-B in <function>`, exit 2 |
| Source segment of a node (get_source_segment None) | Existing error, unchanged | `ERROR no source segment: line <n>`, exit 2 |
| python3.10 parse positions for the walrus segment (step 2) | Not measured: python3.10 is not installed (RI-008, docstring L6-L7) | n/a: the suite runs on 3.13 (and 3.11 by py_compile/lister); 05 says "3.10 not run" |
| i3x1's exact edit text (step 1) | Not quoted in 06 | Both statement kinds and both window edges are pinned, so no guess about the form is needed |

## Self-check
Re-derive every numeric threshold in the map from that step's "How we check it" formula, and run every worked example against the trigger of the rule it shows. Show the arithmetic.
Rule text vs fixtures: for each clause of a rule text (template line, docstring, usage line), list every fixture outcome it speaks about and mark it holds, fails or silent; a clause that fails is fixed before READY, and a clause no fixture speaks about gets one (item 121).

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| Step 1 loc (rule f) | `+<test lineno − def lineno>` | if test: 3 − 1 = +2; while test: 7 − 1 = +6 | holds (`@+2.1`, `@+6.1`) |
| Step 1 window (rule b, L145, L204) | test kept iff A ≤ t.lineno ≤ B | 3-3: 3 ≤ 3 ≤ 3 yes, 7 no → 1 key; 7-7: 7 yes, 3 no → 1 key; 2-2: 3 no, 7 no → 0 → ERROR; 6-6: 0 → ERROR | holds; 1, 1, 0, 0 |
| Step 1 i3x1 kill | mutant reads the If/While line (2 or 6) | 3-3: 2 ∉ [3,3] → 0 keys → ERROR ≠ build key; 2-2: 2 ∈ [2,2] → key printed, exit 0 ≠ build ERROR | killed in both directions |
| Step 1 NOT LISTED | Name `a` and Pass are not counted kinds | 5 zeros; CONJUNCTS = 1 | holds |
| Step 2 locs | def L1; L2 while walrus, L4 while True, L6 if | 2−1 = +1, 4−1 = +3, 6−1 = +5 | holds |
| Step 2 counts (c6, L221-L226) | binop counts BinOp; int-constant needs `type in (int, float)` | `a + 1`: binop 1; `1`: int → 1; `True`: type bool ∉ (int, float) → 0; total int-constant 1; other-call/subscript/augassign 0 | holds |
| Step 2 CONJUNCTS | keys = bare tests × ops | 3 × 1 (`negate`) = 3 | holds |
| Step 2 kills | each mutant adds 1 type to `_keyed` | its key drops → 2 keys, CONJUNCTS 2, exit 0 ≠ expected | 4 rows killed (i3x7 = a1r3-i3x7-namedexpr) |
| Step 3 example | split `\|fx/cmp@+1.2:gt\|KILLED\|` on unescaped `\|` | → `['', 'fx/cmp@+1.2:gt', 'KILLED', '']`, cell 1 fullmatches KEY_RE (fx / cmp @ +1 . 2 : gt) | covers; CHECK 45 − 0 = 45 of 45 |
| Step 3 a1-pipe-space | `startswith("\| ")` on `\|fx...` | 2nd char `f` ≠ space → key "" → not covered | `MISSING fx/cmp@+1.2:gt`, `_check_line(45, 1, 0)` = "CHECK 44 of 45 ..."; killed |
| `gone` | `P1_KEYS[5]` | P1 index 0 and@+1.1, 1 opnd@+1.1, 2 cmp@+1.1:le, 3 cmp@+1.1:ge, 4 cmp@+1.2:lt, 5 cmp@+1.2:gt | `fx/cmp@+1.2:gt` |
| Step 5 (i) | last section covers 44 of 45 | 45 − 1 = 44; `_check_line(45, 1, 0)` → "CHECK 44 of 45 listed covered, 1 missing, 0 unknown"; the `+99` unknown is in the old section → u = 0 | holds. Today's pooled code: 45 of 45 covered, 0 missing, 1 unknown → `_check_line(45, 0, 1)`, exit 1, different lines, so the pin fails on today's code |
| Step 5 (iii) on today's code | pooled equivalent covers gone | 0 missing, 0 unknown → exit 0 ≠ expected exit 1 | fails today, holds under b1 |
| Step 5 (ii) | 20 + 25 rows in one section | P1_KEYS[:20] + P1_KEYS[20:] = 45 → 45 of 45 | holds |
| Step 4/7 feasibility on 125/05 | last-section key rows / listed keys | rows L5725..L5802 = 5802 − 5725 + 1 = 78; listing L8811..L8888 = 8888 − 8811 + 1 = 78; all 228 `\| coverage/` rows = 75 + 75 + 78 | 78 of 78 |
| Step 4 headless reach | step files 091-130 with no opener | 40 items × 2 files = 80; all 80 in the Grep count list | 0 of 80 headless |
| Step 4 marker placement | marker line inside the last section's span | 123/06: 128, 170 ∈ [62, 182); 124/06: 364, 493, 591 ∈ [321, 663); 130/06: 151, 198 ∈ [112, 227) | 2/2, 3/3, 2/2 |
| Docstring c7 "window applies to the test node" | fixture outcomes | w2 (same line) holds; step 1 (later line) holds | holds |
| Docstring c7 "already keyed (BoolOp, Compare, not, listed Call) gets no test key" (others do) | fixture outcomes | nt holds; BT/c7b (Name, Attribute, Subscript, other-call, USub) hold; step 2 (NamedExpr, Constant, BinOp) holds | holds; was silent for 3 types, now pinned |
| Docstring c6 "int/float Constant (not bool)" | fixture outcomes | P2 `True` not counted holds; step 2 `True` holds | holds |
| New rule h "only the last run section of each md" | fixtures | (i), (i-06) | holds (pinned) |
| New rule h "opener = column-0 out line matching either RUN_HEADING value" | fixtures | (i) 05 heading, (i-06)/(ii) 06 heading, (v) fenced/indented do not open | holds |
| New rule h "closes at next `#`/`##`; `###` does not" | fixtures | (iv) closes; (ii) `### more` does not | holds |
| New rule h "`equivalent:` lines only in that section" | fixtures | (iii) older only → MISSING; (iii-b) in last → covers | holds |
| New rule h "no run heading → whole md" | fixtures | k1, k4, k10, k20, k21, k23, r-b unchanged | holds |
| Rule h "`\|` row with or without a space" | fixtures | `_table` rows (with space) all k-tests; step 3 (no space) | holds |
| Known gap "outcome not read" | fixture | step 5 (vii) SURVIVED row covers | holds (was silent, now pinned) |
| Rule h "repeatable, pooled across mds" | fixture | k10 (two headless mds) | holds |

Recurring issues checked (logs/recurring-issues.md read first):
- RI-001 (ESCALATED): every window and filter rule in the map has a computed count: step 1 (1, 1, 0, 0 per window); step 4 (78 of 78 on 125/05; 0 of 80 headless; 2/2, 3/3, 2/2 markers); step 5 pins (44 or 45 of 45). The empty results are named (`ERROR empty window`, `MISSING`). Held.
- RI-014 (OPEN): the change has no git call in the lister. Only step 7(b) uses `git show` (an orchestrator/I2 measurement, not code). Not touched.
- RI-016 (OPEN): step 6 requires scripts/mutants.py with sha256/CLEAN/BASE exit 0/same ids. Held in the plan.
- GUARDED ones this item touches: RI-002 (no default: headless is a stated rule and counted at 0 of 80, and every absent row is MISSING); RI-004/RI-005 (every worked example re-derived above); RI-006 (totals are left to check_handoff; ROWS = marker in step 6); RI-008 (3.10 not run, stated); RI-010 (b1 is a check, not text; b2 not adopted); RI-012 (openers use `re.match` at column 0, step 5 (v)); RI-015 (env line in step 6).

`check_handoff output (run by the orchestrator 2026-11-30 23:38 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 48
totals line: 48 rows -> 41 as-is, 6 fixed, 1 removed
PASS
```
