# 03 Research hand-off - 125
Status: READY
## Fact check
R3 has no shell (tools: Read, Write, Glob, Grep, WebSearch, WebFetch). Repo facts were re-read with Read (line numbers as Read printed them) and Grep on branch daily-fixes/2026-11-29. Every external URL in 01 and 02 was re-fetched with WebFetch on 2026-11-29. Each non-English quote was re-fetched in the original language ("copy verbatim, no translation") and checked against 02's English.

| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: rounds 1-3 found 11 untested parts: x6, x7 (06 r1), A-mkstate, A-strip, A-eof (audit L58-L60), r1, r3, r4, r5, r8, r9 (06 r3 L223-L229) | work/122/06-verification.md L34-L35, L223-L229; logs/audit/2026-11-29-122.md L58-L60 | VERIFIED | 2 + 3 + 6 = 11 |
| 01 F1: round 4 found q1-q8 and q18 (06 r4 L386-L393, L403); q20 accepted as equivalent (L557) | 06 L386-L393, L403, L557 ("The other 9 survivors are not equivalent") | VERIFIED | |
| 01 F2: x6 is an `or` operand at L1056 | scripts/check_pipeline.py L1056 `(len(markers) > 1 or found)` | VERIFIED | |
| 01 F2: x7 is an `and` operand at L1063 | check_pipeline.py L1063 `rows[k][0].startswith("\|")`; 06 L35 | VERIFIED | |
| 01 F2: A-mkstate is an `and` operand in a comprehension `if` at L1047 | check_pipeline.py L1046-L1047 | VERIFIED | |
| 01 F2: A-eof is an `or` operand at L1071 | check_pipeline.py L1071 `k == len(rows) or (...)`; audit L58 | VERIFIED | |
| 01 F2: q18 is `!=` → `>` at L1080 | check_pipeline.py L1080; 06 L403 | VERIFIED | |
| 01 F2: A-strip (L1054), q1 (L1061), q2 (L1071) are `.strip()` calls inside a test | check_pipeline.py L1054, L1061, L1071; 06 L386-L387; audit L59 | VERIFIED | |
| 01 F2: r9 is the receiver of `.startswith` at L1047 | check_pipeline.py L1047; 06 L229 (`line.startswith` → `line.lstrip().startswith`) | VERIFIED | |
| 01 F2: r8 is the `int()` at L1054/L1055, compared at L1085 | check_pipeline.py L1054, L1055, L1085; 06 L228 | VERIFIED | |
| 01 F2: r1 (ROWS_LINE L490), r3/r4/r5 and q6-q8 (TABLE_DELIM L491), q3-q5 (MUTANT_ROWS_VALUE L489) are regex atoms | check_pipeline.py L489-L491; 06 L223-L227, L388-L393 | VERIFIED | |
| 01 F3: those 10 parts sit in module-level `re.compile` constants that the function reads through a Name | check_pipeline.py L489-L491, L1051, L1054, L1064 | VERIFIED | 1 + 3 + 3 + 3 = 10 |
| 01 F3: inline literal `re.split(r"(?<!\\)\|", r)` at L1076 is I3's q12 | check_pipeline.py L1076; 06 L397 | VERIFIED | |
| 01 F4: 122/04 L155 Compound checks text; template build-plan.md L14 gives no list source and no check | work/122/04-build-plan.md L155; templates/build-plan.md L14 | VERIFIED | |
| 01 F5: I3 r4 quote on `*` quantifiers, `.strip()` and `!=` → `>` | 06 L374 | VERIFIED | |
| 01 F6: tests already use `ast.parse`/`ast.walk` on check_pipeline.py (L2522-L2524, L6618-L6624, L6849-L6852) | Grep `ast\.(parse\|walk)` tests/test_pipeline_check.py: L2524, L6620, L6622, L6624, L6849, L6850, L6852 | VERIFIED | |
| 01 F6: `requires-python = ">=3.10"`; only python3.11 on PATH | pyproject.toml L9; 06 L44 | VERIFIED | |
| 01 F7: BoolOp collapses `a or b or c` into one node with several values | https://docs.python.org/3/library/ast.html | VERIFIED | |
| 01 F8: `not` is a UnaryOp, not part of BoolOp; q1/q2 are UnaryOp(Not) around a Call | ast docs; check_pipeline.py L1061, L1071 | VERIFIED | |
| 01 F9: Compare has left/ops/comparators; a chain is one node | ast docs | VERIFIED | |
| 01 F10: comprehension `ifs` is a list of tests; A-mkstate, r9 (L1047) and the L1054 walrus sit there | ast docs; check_pipeline.py L1047, L1054 | VERIFIED | |
| 01 F11: elif is an If in `orelse`; IfExp, While, Assert each have one `test` | ast docs ("`test` holds the condition, such as a Compare node") | VERIFIED | |
| 01 F12: NamedExpr has `target` and `value`, added in 3.8 | ast docs | VERIFIED | |
| 01 F13: `ast.walk` yields nodes "in no specified order" | ast docs | VERIFIED | |
| 01 F14: lineno 1-indexed, col offsets are UTF-8 byte offsets, end positions optional | ast docs | VERIFIED | |
| 01 F15: `get_source_segment` added in 3.8, returns None if location information is missing | ast docs | VERIFIED | |
| 01 F16: `ast.unparse` added in 3.9, output "will not necessarily be equal to the original code" | ast docs | VERIFIED | |
| 01 F17: "The abstract syntax itself might change with each Python release"; `feature_version` is best-effort with no guarantee | ast docs | VERIFIED | |
| 01 F18: the re docs give no public pattern parser; re.DEBUG "Display debug information about compiled expression" | https://docs.python.org/3/library/re.html | VERIFIED | |
| 01 F19: "Undocumented modules sre_compile, sre_constants and sre_parse are now deprecated." | https://mail.python.org/pipermail/python-checkins/2022-October/179611.html | VERIFIED | It is the 3.11 What's New Deprecated section (commit dfb5d27, gh-95913) |
| 01 F20: 3.11 sre_parse.py warns DeprecationWarning and re-exports `re._parser` | https://raw.githubusercontent.com/python/cpython/3.11/Lib/sre_parse.py | VERIFIED | Whole file is the warning plus `from re import _parser as _` |
| 01 F21: core developer: "the code that depends on these modules is fragile and can be broken by other ways" | https://bugs.python.org/msg416328 | VERIFIED | Author serhiy.storchaka |
| 01 F22: `*` 0 or more, `+` 1 or more, `?` 0 or 1, `{m,n}`; quantifiers "cannot be directly nested" | re docs | VERIFIED | |
| 01 F23: fullmatch "If the whole string matches", search "the first location"; these are I3's x3/t5 swaps | re docs; 06 L80 (x3 `.fullmatch` → `.search`), L221 (t5 → `.match`) | VERIFIED | |
| 01 F24: PIT Conditionals Boundary replaces `<, <=, >, >=`; Negate and Remove Conditionals are separate mutators | https://pitest.org/quickstart/mutators/ | VERIFIED | |
| 01 F24: q18 (`!=` → `>`) is none of PIT's mutators, "a relational-operator replacement" outside PIT | https://pitest.org/quickstart/mutators/ | WRONG | Fixed: PIT has "Relational Operator Replacement Mutator (ROR)" under "Experimental Mutators" (ALL group only). Its `!=` row is ROR1 `<`, ROR2 `<=`, ROR3 `>`, ROR4 `>=`, ROR5 `==`. So q18 is PIT ROR3. The map's compare set (table T1) is taken from the PIT CB, NC and ROR tables |
| 01 F25: mutmut shows `"Foo"` → `"XXFooXX"` and `<` → `<=`, and describes no mutation inside regex patterns | https://mutmut.readthedocs.io | VERIFIED | |
| 01 Numbers: 2 + 3 + 6 = 11 parts, plus 9 in round 4 = 20 (q20 not counted) | 06 r1/r3/r4; audit | VERIFIED | |
| 01 Numbers: by class 4 BoolOp + 1 Compare + 5 "Call inside a test or regex argument" (A-strip, q1, q2, r9, r8) + 10 regex = 20 | check_pipeline.py L1054-L1055 | WRONG | Fixed: r8's `int(m[1])` (L1054) and `int(v)` (L1055) are comprehension elements, not part of any test or regex argument. The sum is still 20, but the class is "Call inside a test" 4 (A-strip, q1, q2, r9) + "conversion call anywhere" 1 (r8) |
| 01 Numbers: first three kinds → 5 of 20; adding Calls inside tests → 10 of 20; adding regex → 20 of 20 | as above | WRONG | Fixed: Calls inside tests → 9 of 20 (5 + 4). r8 is reached only if conversion calls (`int`/`str`/`float`) are listed wherever they appear (map rule c4) → 10. Regex atoms → 20 |
| 01 Numbers: the lister's item count is not computed here; I2 measures it with the script | 01 L55; RI-006 | VERIFIED | The map makes the script print `CONJUNCTS <n>` |
| 01 Fit: process tooling only, $3k limits do not apply | request.md; map (scripts/, tests/, templates/, .claude/ only) | VERIFIED | |
| 01 Q2(a): the private parser is `re._parser` on 3.11 and `sre_parse` on 3.10 | 3.11 Lib/sre_parse.py (shim to `re._parser`); What's New 3.11 | VERIFIED | |
| 02: origin is the audit's L141-L143 and proposal B-1 L167-L170 (and/or operands, Compare, if/while tests, regex calls) | logs/audit/2026-11-29-122.md L141-L143, L167-L170 | VERIFIED | |
| 02: B-1's kinds reach 5 of 20, Calls inside tests 10, regex 20 | 01 Numbers | WRONG | Fixed: 5, then 9, then 10 with conversion calls, then 20 (same as the 01 Numbers row) |
| 02: RI-010 says "4th miss of a hand-written conjunct list; supports 125"; root cause is a duty in agent text only | logs/recurring-issues.md L121-L122 | VERIFIED | |
| 02: RI-002 near misses x6 and A-mkstate were fail-open shapes | logs/recurring-issues.md L25; audit L139-L140 | VERIFIED | |
| 02: RI-006 (typed counts) and RI-012 (fullmatch, no substring) apply | logs/recurring-issues.md L79-L84, L142-L143 | VERIFIED | |
| 02: 124 is the shared runner; audit E-2 and efficiency L5 ask for 125 before any 122 round 5 | work/124/request.md L7, L12; audit L177-L178; logs/efficiency/2026-11-29.md L5 | VERIFIED | |
| 02: audit E-1: five `rows[k][1] == "out"` tests in the table walk are dead code | audit L174-L176 | VERIFIED | |
| 02: the last full-search cycle (2026-11-28) used French, Russian, Dutch | logs/research/2026-11-28.md L9-L12 | VERIFIED | |
| 02: "Today's file (logs/research/2026-11-29.md) has no R2 line yet" | logs/research/2026-11-29.md L9-L15 | WRONG | Fixed: R2 lines for 130 (23:31), 129 (23:32), 127 and 128 (23:33) and 124 (23:34) come before 125's (23:36). 129, 127, 128 and 124 used the same 7 languages. Not load-bearing: no map step depends on the language choice |
| 02 FOR 1: Wikipedia MC/DC: condition is "a leaf-level Boolean expression"; "A decision does not imply a change of control flow"; assignment is a decision; loose tools "may produce false positives" | https://en.wikipedia.org/wiki/Modified_condition/decision_coverage | VERIFIED | |
| 02 FOR 1: CSDN "条件是无法进一步划分的布尔表达式。" / "决策是条件和布尔运算符的组合。" | https://blog.csdn.net/u013669912/article/details/142313304 | VERIFIED | Both found verbatim. Translation correct |
| 02 FOR 1: x7 is in an assignment (L1063-L1064); A-mkstate and r9 in a comprehension `if` (L1046-L1047); bare Name `found` (L1056); `ids.count(x) > 1` (L1077) | check_pipeline.py L1046-L1077 | VERIFIED | |
| 02 FOR 1: `match_case.guard` UNVERIFIED in the ast docs; check_pipeline.py has no match statements | ast docs; Grep `^\s*(match\|case) .*:\s*$` check_pipeline.py: 0 | UNSUPPORTED | Fixed: the ast docs have "The `guard` attribute contains an expression that will be evaluated if the pattern matches the subject" (optional `expr? guard`). The map walks every node of the body, so a guard is covered without naming it |
| 02 FOR 2: guru99 (pt) "as instruções de controle são alteradas, por exemplo, flipping um operador relacional ou negação de uma condição." | https://www.guru99.com/pt/mutation-testing.html | VERIFIED | Translation correct |
| 02 FOR 2: Spanish paper "ROR (relational operator replacement)" / "Sustitución de un operador relacional" | https://scispace.com/pdf/ensenanza-de-la-mutacion-en-pruebas-de-software-2n2drbnt53.pdf | VERIFIED | In its Table 3 |
| 02 FOR 2: MutRex (Arcaini, Gargantini, Riccobene, 2017) defines QC, CCN, C2M/M2C, RM, CCR | https://cs.unibg.it/gargantini/research/papers/mutrex_mutation17.pdf | VERIFIED | The PDF lists 13 operators (CC, CA, M2C, C2M, CCC, CCA, RM, CCR, PA, CCN, NCCO, NA, QC). The text does not print the year; 2017 comes from the file name and the benchmark URL ("mutation2017") |
| 02 FOR 2: "Only 2.3% of mutants are equivalent", 310 of 13,550 (Table II) | MutRex PDF | VERIFIED | 310 / 13,550 = 0.0229 → 2.3% |
| 02 FOR 2: mapping of r1/r3/r4/r5 to MutRex classes UNVERIFIED | MutRex operator list; 06 L223-L227 | UNSUPPORTED | Fixed: r5 (`-+` → `-*`) is QC. r1, r3 and r4 delete an atom, and none of the 13 MutRex operators deletes one. The map defines its own `drop` op for regex atoms (table T2) and takes only QC from MutRex |
| 02 FOR 2: the 2.3% rate "suggests the extra regex rows will mostly be real kills" | MutRex PDF; 06 L223-L227, L388-L397 | WRONG | Fixed: an equivalent rate tells you how many rows need an `equivalent:` line, not how many get killed. In 122 the regex rows r1, r3-r5 and q3-q8 (10) survived, and r2, q9, q10 and q12 (4) were killed |
| 02 FOR 2: use a small fail-closed tokenizer, not `sre_parse`/`re._parser` or re.DEBUG | 01 F18-F21 | VERIFIED | |
| 02 FOR 3: ids from def-relative line, ordinal and `get_source_segment` text, sorted by position | 01 F13-F16 | VERIFIED | The map adds a tie-break (outer node first) for parenthesized operands with the same start |
| 02 FOR 3: precedent: real 114 replay flagged (audit L155-L157) | audit L155-L156 | VERIFIED | |
| 02 FOR 3: guru99 (ko) "모든 변이체는 전체 테스트 스위트를 다시 실행하므로 변이체 테스트는 자동화 없이는 느리고 비용이 많이 들며 비실용적입니다." | https://www.guru99.com/ko/mutation-testing.html | VERIFIED | Translation correct |
| 02 AGAINST 1: German Wikipedia: "Wenn n atomare Bedingungen in der Bedingung stehen, dann werden Kombinationen gebildet." and "kombinatorischen Explosion nur für sicherheitskritische Software" | https://de.wikipedia.org/wiki/Kontrollflussorientierte_Testverfahren | VERIFIED | Also "Jede atomare Bedingung ... einmal mit true und einmal mit false". Translations correct |
| 02 AGAINST 1: Japanese 「...これらの組み合わせの中に無効なテストケースが生じることがある。」 (CoverageMaster text) | https://scrapbox.io/pogi-log/C2%E3%82%AB%E3%83%90%E3%83%AC%E3%83%83%E3%82%B8%E3%81%8C%E8%A4%87%E5%90%88%E6%9D%A1%E4%BB%B6%E7%B6%B2%E7%BE%85(MCC)%E3%81%8B%E3%81%A9%E3%81%86%E3%81%8B | VERIFIED | The page gives it as a translation of the CoverageMaster winAMS Tutorial (P103). Translation correct |
| 02 table: the second Japanese quote 「論理式全体は...単一の真偽判定条件として扱われます。」 is also CoverageMaster text | same scrapbox page | WRONG | Fixed: the page gives it as a translation of Steve Cornett, "Code Coverage Analysis" (Bullseye), decision coverage definition. Quote and translation correct |
| 02 AGAINST 1: guru99 (ko) "돌연변이 테스트는 수많은 돌연변이 프로그램을 생성하고 컴파일해야 하므로 매우 비용이 많이 들고 시간이 오래 걸립니다." | guru99 ko | VERIFIED | Translation correct |
| 02 AGAINST 1: Spanish "lo habitual es que entre un 18 y un 20% de los mutantes sean equivalentes" | scispace PDF | VERIFIED | Full sentence begins "Teniendo en cuenta que ..." |
| 02 AGAINST 1: line count for `mutant_rows_problems` and per-row runtime not measured | 01 Numbers | VERIFIED | The map makes the script print the count. Per-row runtime is 124's |
| 02 AGAINST 2: r8 is data flow; A-mkstate's state comes from `_md_lines` (L1045); slice L1046, index `[1]` L1076, `enumerate(counts, 1)` L1059, `k + 1` L1060, `k += 2` L1067 | check_pipeline.py L1045-L1076 | VERIFIED | |
| 02 AGAINST 2: whether a reviewer would call slices, subscripts, constants and arithmetic rule parts is UNVERIFIED | 06 L230-L232 (r10 `> 1` → `> 2`, r11 `enumerate(counts, 1)` → `0`, r12 `[1]` → `[-2]`, all KILLED); 06 L396 (q11 ordinal) | UNSUPPORTED | Fixed: I3 did mutate an int constant (r10, r11, q11) and a subscript (r12). So the lister prints a `NOT LISTED` count for each such kind, and 04/05 add hand rows or write `none` (map rules c6 and step 6) |
| 02 AGAINST 2: dropping a guard operand can crash, and the template counts a crash as a kill | templates/build-plan.md L14 ("assert or crash"); audit L94 (A-eof → IndexError) | VERIFIED | |
| 02 AGAINST 2: German "Unvollständige Auswertung einer Bedingung durch eine Programmiersprache mit sog. short circuit evaluation" | de.wikipedia (above) | VERIFIED | Translation correct |
| 02 AGAINST 3: the ast may change per release; only 3.11 runs here while 3.10 is declared | ast docs; pyproject.toml L9; 06 L44 | VERIFIED | |
| 02 AGAINST 3: a check_pipeline rule needs a `*_FROM` cutoff, census row and `_rule_seen` gating (L486, L1287-L1300); template and agent text are RULE_PATHS | check_pipeline.py L486, L562, L1287-L1304 | VERIFIED | |
| 02 AGAINST 3: 124 also edits the mutant-table template (`Mutant base:` next to `Mutant rows:`) | work/124/request.md L12 | VERIFIED | Ownership per the orchestrator: 124 owns `Mutant base:`, 125 owns the Compound checks line and the mapping |
| 02: guru99 (ko) equivalent-mutant definition "...어떤 테스트로도 제거할 수 없습니다." | guru99 ko | VERIFIED | Translation correct |
| 02: guru99 (pt) "A principal desvantagem é o custo de geração dos mutantes e de execução de cada caso de teste contra cada um deles." | guru99 pt | VERIFIED | Translation correct |
| 02: 122/02 L5 made the same full-search call | work/122/02-improvements.md L5 | VERIFIED | |
| 02 Sources tried: fuzzingbook's AST mutator (an `ast.NodeTransformer`) only deletes statements | https://fuzzingbook.org/html/MutationAnalysis.html | VERIFIED | "performs mutation by replacing the given statement with `pass`" |

**Totals:** 83 rows checked → **73 VERIFIED as-is**, **10 fixed**, **0 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
None. Each UNVERIFIED or UNSUPPORTED claim in 01/02 now has a source or a correction (the rows marked UNSUPPORTED and WRONG above, all fixed).

## Decisions on the open questions (01 Q1-Q6, 02 holes)
- Q1, operator set: fixed per class. Compare ops follow table T1 (from the PIT CB, NC and ROR tables). Regex ops follow table T2 (`drop`, QC from MutRex, `widen`). Each class has one key per (node, op). No truth-table combinations (02 AGAINST 1, German/Japanese sources).
- Q2, regex parsing: option (c). A small tokenizer for a fixed subset that fails closed with an `np` key. No `sre_parse`/`re._parser`, no re.DEBUG.
- Q3, ids: key `<kind>@<loc>.<ord>:<op>`, matched by fullmatch (KEY_RE). A 05/06 mutant-table row whose first cell is the key covers it, and so does a column-0 `equivalent: <key> <reason>` line. The check lives in the lister (`--check`) for this cycle. Adding a check_pipeline rule is follow-up F-1.
- Q4, scope inside `incomplete()`: `--lines A-B` (absolute file lines). An empty window is a named error.
- Q5, 124 overlap: 124 owns `Mutant base:` and the runner. 125 owns the lister, the build-plan.md Compound checks line and the mapping check. Neither needs the other to build. A runner that reads lister keys is follow-up F-2.
- Q6, equivalents: an `equivalent: <key> <non-blank reason>` line covers a key. It needs no pin test in this item. 122's own policy for equivalents is unchanged.
- 02 hole 12 (E-1 dead tests): out of scope. Until E-1 is done, the lister prints those keys and a 122 round 5 has to cover them (rows or `equivalent:` lines).

## Implementation map
| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | New scripts/conjuncts.py, usage `python3 scripts/conjuncts.py <file> <function> [--lines A-B] [--check <md> ...]`. It implements rules a-h below and has a module docstring "Item 125 (RI-010)" that states the rules, the known gaps and the 3.10 note. It reads files with `encoding="utf-8"` (tests/test_safety.py L51-L64) and has no same-quote f-strings (L93-L98) | a .py file; optional md files | key lines, `NOT LISTED <kind> <n>` lines, `CONJUNCTS <n>`; with --check also `MISSING`/`UNKNOWN` lines and `CHECK ...`; exit 0/1/2 | steps 2-5 tests; step 7 mutants | Function lookup: 1 of 1 top-level `def mutant_rows_problems` (check_pipeline.py L1032; Grep `^def mutant_rows_problems`). Window `--lines` on the 122 block of `incomplete()` (L1287-L1304 today): 9 keys by R3's Read (information, not a pinned count; see Self-check). Empty window → `ERROR empty window`, exit 2 (test c-err5). Key collisions with existing text: 0 (Grep `@(\+[0-9]\|[A-Z_]+\.)` and `^equivalent: ` over work/: 0 and 0) |
| 2 | tests/test_conjuncts.py, pin test: an independent fixture function, written as a string in the test (not lister output), that has one or more of each kind: mixed `and`/`or`, a chained compare `0 < a <= 9`, `is None`, `in`, `not`, a comprehension `if`, a walrus, an IfExp, while, assert, `int(x)`, `.strip()`, `.startswith`, `P.fullmatch` with module `P = re.compile(r"a[0-9]+(?: x)?\|b\S*")`, an inline `re.split(r"(?<!\\)\|", s)`, `Q = re.compile(r"x{2}")` (unsupported) and `R = re.compile(f"{s}")` (non-literal). The expected output is the exact full text, derived by hand in 04 from rules c-g | fixture source | test | exact output equality | – |
| 3 | Error-case tests: (c-err1) file missing; (c-err2) syntax error; (c-err3) function absent; (c-err4) two top-level defs of the name; (c-err5) `--lines` window with no node; (c-err6) a node with no end position (patch `get_source_segment` to return None); (c-err7) a malformed `--lines` value → named ERROR line, exit 2, no key line and no CONJUNCTS line | fixture texts | tests | each asserts the exact ERROR text and exit 2 | – |
| 4 | Replay test: tests/conjuncts_fixture_122.py, a frozen verbatim copy of check_pipeline.py L489-L491 (with `import re`) and L1032-L1086 (`mutant_rows_problems`), never imported, only parsed. The test asserts that the output holds a key for each of the 20 parts of 01 F2, as (kind, loc, segment, op) triples (Self-check row "20 parts"). Then `--check` on a copy of work/122/05-build-report.md exits 1 with one MISSING line per listed key (its ids are hand ids such as `m1`, none fullmatch KEY_RE), which shows that a hand-written table is flagged | frozen fixture; 122/05 copy | 2 tests | 20 of 20 triples present; exit 1, MISSING count = CONJUNCTS n, both read from output | 20 parts, each mapped to a class in Self-check. Keys in 122/05: 0 (Grep above) |
| 5 | `--check` tests on md fixtures built from the step-2 fixture's keys: (k1) a table whose first cells hold every key → `MISSING` none, exit 0; (k2) one row removed → `MISSING <that key>`, exit 1; (k3) one row moved inside a fence (the A-mkstate shape) → MISSING, exit 1; (k4) `equivalent: <key> because x` replaces a row → exit 0; (k5) `equivalent: <key>` with a blank reason → MISSING; (k6) an indented `  equivalent: <key> r` → MISSING; (k7) a row with an unlisted key `cmp@+99.1:gt` → `UNKNOWN`, exit 1; (k8) a key inside a prose sentence (`see cmp@+3.1:gt`) → not counted (RI-012); (k9) an unreadable md (non-UTF-8 bytes) → `ERROR unreadable`, exit 2; (k10) two md files, each with half the keys → exit 0 (pooled) | md fixtures | tests | exact lines and exit codes | – |
| 6 | templates/build-plan.md L14 (125 owns this line) becomes: `- Compound checks: <file>::<function> [lines A-B] → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py <file> <function> [--lines A-B] and of the same command with --check 05; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125)`. .claude/agents/i2-builder.md and i3-verifier.md each get one sentence in place: I2 pastes the lister and `--check 05` output; I3 re-runs `--check` on 05 and on its own 06 and pastes both. 124 owns `Mutant base:` in build-report.md/verification.md, and 125 does not touch those templates | template and agent text | rule text | a text pin test per file, item 082 pattern (each holds `scripts/conjuncts.py`, and build-plan.md holds `--check`) | – |
| 7 | Mutants of the lister in I2's scratch worktree, with the RI-015 env line, the `Mutant rows:` marker and the fenced `ROWS` line (122 format; use 124's runner if it is already merged on this branch). 04 lists ids only (item 122). At least one row each for rules a, b, c1-c6, d, e (literal run split, QC, widen, np fallback), f (KEY_RE shape, tie-break, sort), h (fence state, column 0, blank reason, UNKNOWN). 05 also pastes `conjuncts.py scripts/conjuncts.py <fn>` for its main functions and a `--check 05` that exits 0 | built code | mutant table in 05 | each row KILLED by a named test, or `equivalent:` | Keys printed by the script. No typed count |
| 8 | Real run (information): `conjuncts.py scripts/check_pipeline.py mutant_rows_problems` and the `--lines` run on the 122 block at build HEAD, both pasted whole in 05 with their `CONJUNCTS <n>` lines. No edit to check_pipeline.py | HEAD | pasted output | I3 re-runs and compares the text | n printed, not typed |
| 9 | Full suite, then `python3.11 -m py_compile scripts/conjuncts.py tests/test_conjuncts.py tests/conjuncts_fixture_122.py`. 05 says python3.10 was not run (RI-008) | HEAD | Suite line | tests/test_safety.py stays green | – |

Rules for step 1 (exact):
- a. Target. Parse `<file>` (UTF-8) with `ast.parse` and find the top-level `FunctionDef`/`AsyncFunctionDef` named `<function>`. Errors (exit 2, no key lines): `ERROR unreadable: <file> (<detail>)`, `ERROR syntax: <file> line <n>`, `ERROR not found: <function>`, `ERROR ambiguous: <function> (<n> defs)`.
- b. Window. With no `--lines`, every node of the function body (not the decorators or argument defaults), nested ones included. With `--lines A-B` (A <= B, absolute file lines), only body nodes whose `lineno` is in [A, B]. If no listed node is in the window: `ERROR empty window: lines A-B in <function>`, exit 2. A malformed `--lines` value gives `ERROR bad --lines: <v>`, exit 2.
- c. Body keys. Walk every node and emit one key per (node, op):
  - c1 `opnd`: each element of a `BoolOp.values`, op `drop`.
  - c2 `and` / `or`: each BoolOp node, op `swap`.
  - c3 `not`: each `UnaryOp(Not)`, op `drop`.
  - c4 `call`: a zero-argument `.strip()`, `.lstrip()` or `.rstrip()`, op `drop`. `int(x)`, `str(x)` or `float(x)` with exactly one positional argument and no keywords, op `drop`. `.fullmatch`, `.match` or `.search`, ops `to-<each other of the three>`. `.startswith`, op `lstrip`. `.endswith`, op `rstrip`.
  - c5 `cmp`: each operator of each Compare (a chain gives one item per operator), with ops from table T1.
  - c6 Every other Call, and every Subscript, BinOp, AugAssign and int/float Constant (not bool), is counted and not listed. Always print `NOT LISTED other-call <n>`, `subscript <n>`, `binop <n>`, `augassign <n>`, `int-constant <n>` (0 included).
- d. Regex sources, from calls inside the window:
  - d1 Call `<Name>.<m>(...)` with m in {fullmatch, match, search, split, findall, finditer, sub, subn}, where `<Name>` is assigned at module level. If its only module-level assignment is `<Name> = re.compile(<str Constant>)`, parse that pattern (loc = `<Name>`). If it is assigned by a non-literal `re.compile(...)`, by a call with a flags argument, or more than once, emit `np@<Name>.1:hand` with the reason. A Name assigned at module level to anything other than `re.compile` is not a regex and is skipped. A Name with no module-level assignment is skipped too (it is a local; its `re.compile(...)` call is reached by d2).
  - d2 Call `re.<fn>(<arg0>, ...)` with fn in {compile, fullmatch, match, search, split, findall, finditer, sub, subn}: parse arg0 if it is a str Constant and there is no flags argument (loc = `+<rel line of the call>`). Otherwise emit `np`.
  - Each source is parsed once, keyed by Name or by call position.
- e. Tokenizer (table T2). An out-of-subset construct gives one key `np@<loc>.1:hand` (segment `<pattern> (<construct> at <offset>)`) and no atom keys for that pattern.
- f. Keys and order. A key is `<kind>@<loc>.<ord>:<op>`. loc is `+<node lineno - def lineno>` for body keys and `<Name>` or `+<rel>` for patterns. ord is 1-based among items of the same kind and loc. Body items are sorted by (lineno, col_offset, -end_lineno, -end_col_offset), so an outer node comes before an inner one that starts at the same place. cmp ord counts operators in that order. Regex atoms are sorted by (start offset, -length). KEY_RE (fullmatch only): `(opnd|and|or|not|cmp|call|re|np)@(\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)\.[1-9][0-9]*:[a-z][a-z-]*`.
- g. Output. One line `<key> <segment>` per key. The segment is `ast.get_source_segment` text for body keys (the whole Compare for cmp), the atom text for regex keys, and the reason for np. A None segment gives `ERROR no source segment: line <n>`, exit 2, never a blank. Body keys come first, in rule-f order. Regex keys follow, by source in first-use order, then atom order, then op order as listed in T1/T2. Then the NOT LISTED lines, then `CONJUNCTS <n>` (n = number of key lines). Exit 0.
- h. `--check <md>` (repeatable; the keys of all md files are pooled). Read each md with `encoding="utf-8"` and take its line states from check_pipeline's `_md_lines` (imported the way check_handoff.py L57-L64 does). A key is covered by (i) an "out" line starting with `|` whose first cell (split on `|` not preceded by `\`, `[1].strip()`) fullmatches KEY_RE, or (ii) an "out" line that fullmatches `equivalent: (<KEY_RE>) (.*\S.*)` at column 0. Print `MISSING <key>` for each listed key not covered, `UNKNOWN <key>` for each covering key that is not listed, then `CHECK <c> of <n> listed covered, <m> missing, <u> unknown`. Exit 1 if m + u > 0, else 0. An unreadable md gives `ERROR unreadable: <md> (<detail>)`, exit 2. Known gaps (docstring): a row's outcome (KILLED or SURVIVED) is not checked, and NOT LISTED kinds are counted, not mapped.

Table T1, compare ops (PIT CB = boundary, NC = negate, ROR rows; https://pitest.org/quickstart/mutators/):
| Operator | Keys (op names) |
|---|---|
| `<` | `le` (CB), `ge` (NC) |
| `<=` | `lt` (CB), `gt` (NC) |
| `>` | `ge` (CB), `le` (NC) |
| `>=` | `gt` (CB), `lt` (NC) |
| `==` | `ne` (NC); plus `le`, `ge` (ROR2, ROR4) if neither adjacent operand is a str Constant |
| `!=` | `eq` (NC); plus `lt`, `gt` (ROR1, ROR3) if neither adjacent operand is a str Constant |
| `is` / `is not` | `is-not` / `is` |
| `in` / `not in` | `not-in` / `in` |

Table T2, regex subset and ops:
| Construct | In subset | Ops |
|---|---|---|
| literal run (maximal run of plain chars and escaped non-alphanumerics `\X`; a quantified char is its own atom) | yes | `drop` |
| `.` | yes | `drop` (+ QC if quantified) |
| class escape `\d \D \s \S \w \W`; class `[...]` / `[^...]` (no `]` first, no nested `[`) | yes | `drop`, `widen` (to `.`, quantifier kept) (+ QC if quantified) |
| group `(...)`, `(?:...)` | yes | `drop` (+ QC if quantified); contents listed too |
| lookbehind `(?<!...)`, `(?<=...)` | yes | `drop`; contents listed too |
| alternation with >= 2 branches | yes | `drop` per branch (segment = branch text) |
| quantifier `*`, `+`, `?` (single, not followed by `?` or `+`) | yes | QC: `star`, `plus`, `opt`, each other than the current one |
| `{`, `^`, `$`, `\b`, `\A`, `\Z`, backrefs, other alpha escapes, `(?P`, `(?=`, `(?!`, inline flags, lazy/possessive | no | whole pattern → `np@<loc>.1:hand` |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| `<file>` readable and UTF-8 (rule a) | exit 2, no keys | `ERROR unreadable: <file> (<detail>)` |
| `<file>` parses (rule a) | exit 2 | `ERROR syntax: <file> line <n>` |
| the named top-level function (rule a) | exit 2; never "0 conjuncts" | `ERROR not found: <function>` / `ERROR ambiguous: <function> (<n> defs)` |
| nodes inside `--lines A-B` (rule b) | exit 2; never an empty list with exit 0 | `ERROR empty window: lines A-B in <function>` |
| a well-formed `--lines` value (rule b) | exit 2 | `ERROR bad --lines: <v>` |
| node end positions (optional per ast docs; rule g) | exit 2, never a blank segment | `ERROR no source segment: line <n>` |
| a regex Name's literal pattern (rule d) | key `np@<Name>.1:hand` that must be covered like any key | `np@<Name>.1:hand <reason>` |
| tokenizer support for a construct (rule e) | key `np@<loc>.1:hand`, no partial atom list | `np@<loc>.1:hand <pattern> (<construct> at <offset>)` |
| md file for `--check` readable (rule h) | exit 2 | `ERROR unreadable: <md> (<detail>)` |
| a row or `equivalent:` line for a listed key (rule h) | exit 1 | `MISSING <key>` |
| an `equivalent:` reason (rule h) | not covered | `MISSING <key>` (k5) |
| python3.10 (declared minimum) | not run here; 05 says so | RI-008 note in 05 |

No ticker screen in this item, so step 3a's screen check does not apply.

## Self-check
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| Totals | as-is + fixed + removed = rows | 73 + 10 + 0 = 83 (Grep `^\| 0[12]` = 83; WRONG or UNSUPPORTED = 10) | match |
| 20 parts in 122 | 01 F1 | 2 + 3 + 6 = 11; + 8 + 1 = 20 | 20 |
| Classes after R3's fix | opnd 4 + cmp 1 + call-in-test 4 + conversion call 1 + regex 10 | 4 + 1 + 4 + 1 + 10 = 20 | 20; B-1 kinds alone: 4 + 1 = 5 |
| loc arithmetic (def at L1032) | lineno − 1032 | L1047 → +15; L1054 → +22; L1056 → +24; L1061 → +29; L1063 → +31; L1071 → +39; L1076 → +44; L1080 → +48 | used below |
| 20 parts → (kind, loc, segment, op) for the step-4 pin | rules c1, c4, c5, T1, T2 | x6 (opnd, +24, `found`, drop); x7 (opnd, +31, `rows[k][0].startswith("\|")`, drop); A-mkstate (opnd, +15, `state == "out"`, drop); A-eof (opnd, +39, `k == len(rows)`, drop); q18 (cmp, +48, `len(counts) != len(found)`, gt); A-strip (call, +22, `line.strip()`, drop); q1 (call, +29, `rows[k][0].strip()`, drop); q2 (call, +39, `rows[k][0].strip()`, drop); r9 (call, +15, `line.startswith("Mutant rows:")`, lstrip); r8 (call, +22, `int(m[1])`, drop); r1 (re, ROWS_LINE, ` `, drop); r3 (re, TABLE_DELIM, `:?`, drop; two keys, one per colon); r4 (re, TABLE_DELIM, last `\s*`, drop); r5 (re, TABLE_DELIM, `-+`, star); q3 (re, MUTANT_ROWS_VALUE, `\S`, widen); q4, q5 (re, MUTANT_ROWS_VALUE, first and second `.*`, opt); q6, q7 (re, TABLE_DELIM, the two `\s*` in the group, opt); q8 (re, TABLE_DELIM, last `\s*`, opt) | 20 of 20 have a key |
| q18 is in T1 | `!=` with non-str operands → eq, lt, gt | `len(counts)` and `len(found)` are Calls, not str Constants → gt is listed | key `cmp@+48.1:gt` (L1080 has one Compare with one operator → ord 1) |
| String compare gets negate only | `==` with a str Constant | `state == "out"` (L1047) → `ne` only | 1 key, not 3 |
| x6 worked example | opnd items starting on L1056, sorted by rule f | `len(counts) < len(markers)` (col 7) → 1; or-BoolOp `len(markers) > 1 or found` (col 39, longer) → 2; `len(markers) > 1` (col 39, shorter) → 3; `found` → 4 | `opnd@+24.4:drop` (the tie-break puts the outer node first) |
| x7 worked example | opnd items starting on L1063 | `k + 1 < len(rows)` → 1, `rows[k][1] == "out"` → 2, `rows[k][0].startswith("\|")` → 3 (the L1064 operands have loc +32) | `opnd@+31.3:drop` |
| r1 worked example | atoms of `ROWS ([0-9]+)(?: .*)?` by (offset, −length) | `ROWS ` @0 → 1; `([0-9]+)` @5 → 2; `[0-9]+` @6 → 3; `(?: .*)?` @13 → 4; ` ` @16 → 5; `.*` @17 → 6 | `re@ROWS_LINE.5:drop`. Dropping ` ` gives `(?:.*)?`, which matches the same strings as r1's `.*` |
| q9/q10 also listed | QC on `[0-9]+` and the tail `.*` | `+` → star, opt (q9 is opt); `*` → plus, opt (q10 is opt) | listed |
| q12 also listed | T2 lookbehind drop | `(?<!\\)` in the d2 inline source at +44 (L1076) | listed |
| r2 also listed | T2 literal run drop | final `\)` of MUTANT_ROWS_VALUE is its own run (after `.*`) | listed |
| T2 subset covers the 4 patterns | no out-of-subset construct | L489: classes, `*`, `\|` alternation, literal run, `\(` `\S` `\)`; L490: literal run, group, non-capturing group, `+` `*` `?`; L491: `\|`, `(?:...)+`, `\s*`, `:?`, `-+`; L1076: `(?<!\\)`, `\|`. None has `{ ^ $ \b`, a flags argument or an f-string | 0 np keys for 122's function |
| Window feasibility (step 1) | keys in L1287-L1304 by rules c1-c5 | L1287 `>=` → gt, lt (2) + `int(item_dir.name)` drop (1); L1290 `not` drop (1); L1299 `is` → is-not (1); L1304 `seen is None and sha7`: opnd ×2 (2) + and swap (1) + `is` (1) | 2 + 1 + 1 + 1 + 2 + 1 + 1 = 9 > 0 (R3's Read, information; I2 pastes the printed count) |
| Empty-window result | rule b | window holds no node → named ERROR, exit 2 | test c-err5 |
| `--check` exit (k1, k2) | exit 1 iff m + u > 0 | k1: 0 + 0 = 0 → exit 0; k2: 1 + 0 = 1 → exit 1 | holds |
| 122/05 replay (step 4) | covered keys in 122/05 = 0 | Grep found 0 KEY_RE-shaped strings in work/ → m = n | exit 1, MISSING lines = CONJUNCTS n |
| Rule text vs fixtures: build-plan L14 "one mutant row per printed key" | k1 (all keys → exit 0), k2 (one dropped → MISSING) | – | holds |
| Rule text: "or a column-0 equivalent: <key> <reason>" | k4 holds; k5 (blank reason) and k6 (indented) → MISSING | – | holds |
| Rule text: "first cell = the key" | k8 (a key in prose is not counted); k3 (fenced row → MISSING) | – | holds |
| Rule text: "NOT LISTED kind with n > 0 gets hand rows or none" | step-2 pin prints the NOT LISTED lines, 0 included | not checked by `--check` (docstring known gap) | `--check` says nothing about it; I3 reads it. Stated as a gap, not claimed |
| Usage line: `[--lines A-B]` | c-err5 (empty window), c-err7 (bad value) | – | holds |
| Usage line: `[--check <md> ...]` repeatable | k10 (two mds, keys pooled) → exit 0 | – | holds |

## Recurring issues checked
- RI-001 (ESCALATED): every window rule has a computed count with its method: function lookup 1 of 1 (Grep), `--lines` on the 122 block 9 keys (Read; I2 pastes the printed count), empty window a named error. No "always" without a count.
- RI-014 (OPEN): no git path in this item. The lister reads files only.
- RI-016 (OPEN, 124): not touched. Step 7 uses 124's runner if it is merged on this branch first. Otherwise it uses a scratch runner with BASE exit 0 (122 format).
- RI-002 (GUARDED): every missing input is a named ERROR, an `np` key or a MISSING line (Missing inputs). Nothing becomes "0 conjuncts" or a pass.
- RI-006 (GUARDED): `CONJUNCTS <n>` and `CHECK ...` are printed by the script. 04 lists ids only. The 9 in Self-check is marked as information.
- RI-010 (GUARDED, this item's near miss): the list now comes from a script, and a missing row exits 1. Limit: running `--check` is still a duty in the template and agent text (step 6). check_pipeline does not enforce it, so it is follow-up F-1.
- RI-012 (GUARDED): keys and `equivalent:` lines are matched by fullmatch only. k8 is the negative test.
- RI-015 (GUARDED): step 7 pastes the env line per row.
- RI-008 (GUARDED): 3.8/3.9-era ast APIs only. py_compile on 3.11. 05 says 3.10 was not run.
- RI-004/RI-005 (GUARDED): the worked examples (x6, x7, r1, q18) were checked against rules c-f and T1/T2 in Self-check, not only for arithmetic.
- RI-007 (GUARDED): Scope FULL. The code goes through I1-I3.

## Possible follow-ups (out of scope, not opened)
- F-1: a check_pipeline rule (`CONJUNCTS_FROM`, `_rule_seen` gate) that re-runs `--check` for a `Compound checks:` target named on a 05 line. This would close the RI-010 text-only gap.
- F-2: 124's runner reads lister keys and generates the rows, so no row is typed.
- F-3: list NOT LISTED kinds (constants, subscripts) as keys once their op sets are chosen.
- F-4: E-1 (drop the five dead `== "out"` tests) before 122 round 5, which cuts its key count.

## Notes for I1
- Items 124 and 125 build on the same branch. 124 may also add a sentence to i2-builder.md/i3-verifier.md. Find each place by its text, not by line number, and re-read the file at build time.
- Step 6 is a RULE_PATHS edit (templates/, .claude/agents/) and needs the person's OK in PR review.
- The step-2 pin's expected output is derived by hand from rules c-g. If I2's first run differs, the difference is a Deviation that goes back to R3 (item 119 rule), not a reason to copy the lister's output into the test.

`check_handoff output (run by the orchestrator 2026-11-29 23:50 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 7
fact-check rows: 83
totals line: 83 rows -> 73 as-is, 10 fixed, 0 removed
PASS
```
