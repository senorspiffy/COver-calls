# 01 Research brief - 125
## Question
Can a script (`scripts/conjuncts.py <file> <function>`, an AST pass) list every conjunct of a named function: each and/or operand, each comparison, each if/while test and each regex part? Would its output for `scripts/check_pipeline.py::mutant_rows_problems` have named every rule part that item 122's reviewers found by hand? Which Python library behaviour does the design rest on, and where does a plain AST walk fall short?

Inputs read: work/125/request.md; logs/recurring-issues.md (RI-010 near misses 2026-11-29, RI-002 near misses x6/A-mkstate/q18/q3, RI-016, RI-015); logs/audit/2026-11-29-122.md (A-mkstate/A-strip/A-eof, proposal B-1); work/122/06-verification.md rounds 1-4 (x6/x7, r1-r13, q1-q22); work/122/04-build-plan.md L155 (Compound checks line); templates/build-plan.md L14 and L17; work/124/request.md (shared runner, RI-016); logs/efficiency/2026-11-29.md L5; scripts/check_pipeline.py L486-491 and L1032-1086 (the current branch, daily-fixes/2026-11-29); pyproject.toml L9.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Evidence from the repo (the cited file and line are the source):
- F1. 122's reviewers found 11 untested rule parts in rounds 1-3: x6 and x7 (06 r1), A-mkstate, A-strip and A-eof (logs/audit/2026-11-29-122.md L58-60), and r1, r3, r4, r5, r8 and r9 (06 r3 L223-229). I3 round 4 found 9 more: q1-q8 and q18 (06 r4 L386-393, L403). It accepted q20 as equivalent (06 r4 L557). [repo: work/122/06-verification.md, logs/audit/2026-11-29-122.md]
- F2. Where each of the 20 sits in `mutant_rows_problems` (scripts/check_pipeline.py, current branch):
  - x6 (L1056): an `or` operand.
  - x7 (L1063): an `and` operand.
  - A-mkstate (L1047): an `and` operand in a comprehension `if`.
  - A-eof (L1071): an `or` operand.
  - q18 (L1080): a `!=` operator replaced by `>`.
  - A-strip (L1054), q1 (L1061), q2 (L1071): a `.strip()` call inside a test.
  - r9 (L1047): the receiver of the `.startswith` call.
  - r8 (L1054/L1055 `int(...)`, compared at L1085): an `int()` call.
  - r1 (L490 ROWS_LINE), r3/r4/r5 and q6/q7/q8 (L491 TABLE_DELIM), q3/q4/q5 (L489 MUTANT_ROWS_VALUE): atoms inside regex string constants.
  [repo: scripts/check_pipeline.py L489-491, L1046-1085]
- F3. 10 of the 20 parts (all the regex ones) are not in the function's body at all. They are in module-level `re.compile(...)` assignments (L489-491) that the function reads only through a Name (`MUTANT_ROWS_VALUE.fullmatch(v)`, `ROWS_LINE.fullmatch(...)`, `TABLE_DELIM.fullmatch(...)`). So a walk of the named function alone cannot list them. The script must resolve each Name used as `<Name>.fullmatch/match/search/split(...)` to its module-level `re.compile` assignment. It must also handle inline literals such as `re.split(r"(?<!\\)\|", r)` at L1076 (I3's q12). [repo: scripts/check_pipeline.py L489-491, L1051, L1054, L1064, L1076]
- F4. 04's Compound checks line for 122 named "one mutant per conjunct of `mutant_rows_problems` and of the `incomplete()` block". The template rule (item 114) gives no list source and no check. [repo: work/122/04-build-plan.md L155; templates/build-plan.md L14]
- F5. In every round, each reviewer's list covered its own idea of a "part" and missed operator classes. I3 r4: "05's list covers each atom by dropping it ... but for the `*` quantifiers it tried only ... and for the walk's two blank-line tests it dropped the whole conjunct ... but never the `.strip()` inside it. Relational operators were tried as `!=` → `==`, not as `!=` → `>`." So listing the node is necessary but not enough: the operator set per node must be fixed as well. [repo: work/122/06-verification.md L374]
- F6. The repo already uses `ast.parse`/`ast.walk` on scripts/check_pipeline.py in tests (e.g. tests/test_pipeline_check.py L2522-2524, L6618-6624, L6849-6852). The project declares `requires-python = ">=3.10"`, and only python3.11 (not 3.10) is on this machine's PATH (06 r1 L44). [repo: tests/test_pipeline_check.py, pyproject.toml L9, work/122/06-verification.md L44]

Python `ast` library behaviour:
- F7. BoolOp: "Consecutive operations with the same operator, such as `a or b or c`, are collapsed into one node with several values". So each element of `BoolOp.values` is one operand. A mixed `a and (b or c)` nests a second BoolOp, which has to be walked too. [https://docs.python.org/3/library/ast.html]
- F8. `not` is not part of BoolOp: "This doesn't include `not`, which is a UnaryOp". q1/q2's `not rows[k][0].strip()` is therefore UnaryOp(Not) around a Call. [https://docs.python.org/3/library/ast.html]
- F9. Compare: "`left` is the first value in the comparison, `ops` the list of operators, and `comparators` the list of values after the first element". A chained compare (`1 <= a < 10`) is one node with several ops, so the lister should print one line per op. [https://docs.python.org/3/library/ast.html]
- F10. comprehension: "`ifs` is a list of test expressions: each `for` clause can have multiple `ifs`". These are the tests of A-mkstate and r9 (L1047) and of the walrus test at L1054. They are neither If nor While nodes, so a lister that looks only at If/While misses them. [https://docs.python.org/3/library/ast.html]
- F11. If: "`elif` clauses don't have a special representation in the AST, but rather appear as extra `If` nodes within the `orelse` section of the previous one". So walking `orelse` reaches each elif test. IfExp, While and Assert each have a single test field. [https://docs.python.org/3/library/ast.html]
- F12. NamedExpr (walrus, added in 3.8) has `target` and `value`. At L1054 the regex call sits inside `(m := ROWS_LINE.fullmatch(line.strip()))`. [https://docs.python.org/3/library/ast.html]
- F13. `ast.walk` yields nodes "in no specified order". To get stable output (needed if 05/06 rows are matched against it), the script must sort by position, e.g. (lineno, col_offset). [https://docs.python.org/3/library/ast.html]
- F14. Position attributes: lineno/end_lineno are 1-indexed, and col_offset/end_col_offset "are the corresponding UTF-8 byte offsets". The end positions "are not required by the compiler and are therefore optional". [https://docs.python.org/3/library/ast.html]
- F15. `ast.get_source_segment` (added in 3.8) returns the source text of a node, or `None` if location information is missing. This is the safe way to print an operand's text: slicing a `str` by byte offsets is wrong on non-ASCII lines. [https://docs.python.org/3/library/ast.html]
- F16. `ast.unparse` (added in 3.9) output "will not necessarily be equal to the original code". Operand text printed for matching should therefore come from `get_source_segment`, not `unparse`. [https://docs.python.org/3/library/ast.html]
- F17. "The abstract syntax itself might change with each Python release". `feature_version` is a "best-effort" attempt with "no guarantee that the parse ... is the same". A pin test on a fixture function is needed under each Python the suite runs on (3.11 here; 3.10 declared). [https://docs.python.org/3/library/ast.html]

Python `re` library behaviour (regex parts):
- F18. The `re` docs give no public API that parses a pattern into a syntax tree. The only related item is `re.DEBUG`: "Display debug information about compiled expression". Its output format is not specified. [https://docs.python.org/3/library/re.html]
- F19. `sre_parse` is undocumented and deprecated since 3.11: "Undocumented modules sre_compile, sre_constants and sre_parse are now deprecated." [https://mail.python.org/pipermail/python-checkins/2022-October/179611.html]
- F20. On 3.11, `sre_parse.py` issues a `DeprecationWarning` and re-exports the private `re._parser` (`from re import _parser as _`). [https://raw.githubusercontent.com/python/cpython/3.11/Lib/sre_parse.py]
- F21. A CPython core developer on code that depends on the `sre_*` modules: "the code that depends on these modules is fragile and can be broken by other ways." [https://bugs.python.org/msg416328]
- F22. The quantifiers that the regex mutants changed: `*` "0 or more repetitions", `+` "1 or more", `?` "0 or 1", `{m,n}` "from m to n". "Repetition operators or quantifiers ... cannot be directly nested." [https://docs.python.org/3/library/re.html]
- F23. `fullmatch` vs `search`: fullmatch matches only "If the whole string matches", while search scans "for the first location". These are I3 x3/t5's swaps. [https://docs.python.org/3/library/re.html]

Mutation-operator sets in established tools (to fix the operator list per node, F5):
- F24. PIT's Conditionals Boundary mutator "replaces the relational operators `<, <=, >, >=`" with their boundary counterparts. It also has separate Negate Conditionals and Remove Conditionals mutators. So boundary, negation and removal are three distinct, standard classes. q18 (`!=` → `>`) is none of PIT's three exactly: it is a relational-operator replacement. [https://pitest.org/quickstart/mutators/]
- F25. mutmut's docs show string literals mutated by wrapping (`"Foo"` → `"XXFooXX"`) and `<` changed to `<=`. They describe no mutation inside regex patterns, so an off-the-shelf tool would not produce the 10 regex rows of F2. [https://mutmut.readthedocs.io]

## Numbers used (show the math)
- 122's untested parts named by the request: 2 (06 r1: x6, x7) + 3 (A1: A-mkstate, A-strip, A-eof) + 6 (06 r3: r1, r3, r4, r5, r8, r9) = 11. Round 4 adds 9 (q1-q8 = 8, plus q18 = 1). Total 20 (q20 is equivalent, so it is not counted).
- By node class (F2): and/or operand 4 (x6, x7, A-mkstate, A-eof) + Compare operator 1 (q18) + Call inside a test or regex argument 5 (A-strip, q1, q2, r9, r8) + regex atom 10 (r1, r3, r4, r5, q3, q4, q5, q6, q7, q8) = 20.
- A lister limited to the request's first three kinds (and/or operands, comparisons, if/while tests) would list the nodes holding 5 of 20 (4 + 1). Adding Calls inside listed tests brings it to 10 of 20. Adding regex atoms of resolved module-level patterns brings it to 20 of 20.
- Not computed here (no shell, item 072): how many items the lister prints for `mutant_rows_problems`, and how many for the 122 block of `incomplete()`. I2 must measure both with the script itself; any count typed here would be hand-counted (RI-006).

## Fit for a ~$3k account
Process and test tooling only (a script under scripts/, a test, and template/agent text). No ccbot/, config/, strategy, order or broker path changes. The $3k, assignment, dividend, tax, commission and liquidity limits do not apply.

## Open questions
1. Operator set per node (F5, F24). Listing a node is not enough: x7 (drop) was killed while r9 (widen the receiver with `lstrip()`) and q18 (`!=` → `>`) survived on nodes that had already been listed. Should the script print a fixed operator list per node class, with each 05/06 row naming `<item>.<operator>`? Candidate classes:
   - BoolOp operand: drop, `and`↔`or`.
   - Compare: each other relational op, boundary first.
   - Call in a test: drop the call (`x.strip()` → `x`).
   - Regex quantifier: each other of `* + ?`.
   - Regex class: drop or widen (`\S` → `.`).
   The cost is more rows (not measured). R3/R2 to decide.
2. Regex parsing (F18-F21). There is no public parser. The options are:
   - (a) `re._parser.parse`: private, the 3.10 name is `sre_parse`, deprecated and "fragile".
   - (b) parse `re.DEBUG` output: the format is unspecified.
   - (c) a small tokenizer for the subset the repo uses (literals, escapes, `[...]`, `(?:...)`, `(?<!...)`, `|`, quantifiers). It fails closed (`not parsed: <pattern>`) on any other syntax, in the RI-002 spirit.

   (c) has no version dependence. (a) is fewer lines but would need a test on 3.10 and 3.11.
3. Row matching ("a row missing for a listed conjunct is flagged"). This needs a stable id per listed item. Line numbers move with every edit, so candidates are:
   - the source segment (F15) plus an ordinal among equal segments;
   - kind + line relative to the `def`.

   Which id do 05/06 rows quote? Is the flag part of `mutant_rows_problems` (122) or a separate check? Note that the 122 table format pins only marker, row count and distinct first cells.
4. Scope inside `incomplete()`: its 122 block is a few lines of a very large function. Does the script take `--lines a-b` or "the If whose test names MUTANT_ROWS_FROM"? Listing the whole function would bury the block.
5. Overlap with 124 (shared runner, RI-016). Could the runner read the lister's output and apply the fixed operators itself, so rows are generated rather than typed (efficiency log 2026-11-29 L5; A1 122 E-2)? Ordering between 124 and 125 is for R3.
6. Equivalent mutants: F3 says the regexes are separate module-level constants. q20/e1-e5-style equivalents (06 r2, r4) need an `equivalent: <reason>` line per listed item. Is a pinned test also required for each equivalent, as 04 for 122 asked?
