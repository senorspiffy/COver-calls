# 05 Build report - 125
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229

## Changes made (file: what changed)
File counts, from the item-012 commands before the first commit:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
4
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
3
```
7 files changed (4 new, 3 changed), the 7 files in 04's list.

- scripts/conjuncts.py (new): the lister. `main`, `run`, `_read`/`_need`, `_pipeline`, `find_function`, `parse_window`, `body_items` (with `_in`, `_call_ops`, `_cmp_ops`, `_is_str`), `regex_sources` (with `_literal`, `_is_re_call`), `tokenize_pattern` (with `_alt`, `_seq`, `_class_end`), `keys`, `render`, `coverage`. The docstring opens "Item 125 (RI-010)" and states rules a-h with C1-C6, the known gaps and the Python note. Reads go through `_read` (bytes, strict UTF-8), no `read_text`/`write_text`, no same-quote f-strings, every pattern `.fullmatch`/`.sub`/`.split` only (no `.search`/`.match` on any text).
- tests/test_conjuncts.py (new): P1, P2, P3, g1, h1, w1, e1-e8 (e1b, e3b, e5b), r-a, r-b, k1-k12, rule text pins, CLI smoke, plus I2's k11b, k13, k15-k19 (they kill dogfood mutants of `coverage`; see Deviations). 54 test ids.
- tests/conjuncts_fixture_122.py (new): `import re`, then check_pipeline.py's MUTANT_ROWS_VALUE, ROWS_LINE and TABLE_DELIM lines and `mutant_rows_problems`, copied from HEAD (C7). Copy source: `diff` of 03's commit dc2e41e (`git show dc2e41e:scripts/check_pipeline.py`, L489-L491 and L1032-L1086) against HEAD (L512-L514, L1070-L1124) printed nothing for both ranges, so HEAD's text is identical to 03's and no older sha was needed.
- tests/conjuncts_fixture_122_05.md (new): work/122/05-build-report.md L582 (`Mutant rows: 97`) to L682 (the last row of that table), verbatim (`sed -n 582,682p`; 97 rows counted by `grep -c '^|'` on L586-L682).
- templates/build-plan.md: the one `- Compound checks:` line (found by text) replaced with 03 step 6's text, word for word.
- .claude/agents/i2-builder.md: S-I2 inserted in step 2 right after 124's sentence ("... copy BASE onto `Mutant base:` and ROWS onto `Mutant rows:` (item 124).") that follows the 122 sentence. Found by text: the edit script anchored on the 122 sentence's end and then skipped one following sentence only if it ends "(item 124).", so it holds after 124 r2 rewords that sentence as long as it still ends "(item 124)." (the text pin checks only S-I2 itself). Step 4 untouched.
- .claude/agents/i3-verifier.md: S-I3 inserted in step 3 right after "another step's `ROWS` line is quoted in prose, never in a fence (item 122)." In this file 124's sentence comes before the 122 sentence, not after it, so 04's rule puts S-I3 after the 122 sentence.

## Connectivity check
- [x] every new function/rule is used: `main` is called by `__main__` and the tests; `run` by `main`; each helper by `run` or another helper (`_need` x2, `_pipeline` by `coverage`, `_class_end` by `_seq`, `_seq`/`_alt` recursive by `tokenize_pattern`, `_is_re_call` by `regex_sources`). KEY_RE and EQUIV_RE by `coverage`; WINDOW_RE by `parse_window`; COLLAPSE by `render`; every tuple constant by a rule function. The template line and S-I2/S-I3 are pinned by `test_rule_text_pins`; the fixtures are read by r-a/r-b.
- [x] every input has a source, every output has a consumer: inputs are the CLI args and files; output lines go to stdout for 05/06 pastes (template line, S-I2, S-I3), the exit code to the caller.
- [x] every branch ends in a defined result: each missing input is one named ERROR line with exit 2 (e1-e8, k9), an `np` key (P1, P3) or a MISSING line (k2-k8, k11, k13). A function with no key at all and no `--lines` is `ERROR empty window: lines <def line>-<end line> in <f>` (see Deviations), never `CONJUNCTS 0` with exit 0.
- [x] no leftover TODOs or unused files: `grep -n "TODO\|FIXME\|XXX" scripts/conjuncts.py tests/test_conjuncts.py` prints nothing. The fixture .py is parsed only (not collected: its name is not `test_*.py`), and it is compiled by test_every_py_compiles_on_oldest_python.

Missing-data grep (run from the repo root):
```
$ grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l
38
$ git diff --stat HEAD -- ccbot/ | tail -1

$ grep -nE "<same pattern>" scripts/conjuncts.py tests/test_conjuncts.py tests/conjuncts_fixture_122.py
scripts/conjuncts.py:54:   m + u > 0, else 0. An unreadable md is `ERROR unreadable: <md> (<detail>)`.
scripts/conjuncts.py:329:        ops += tuple(name for ch, name in QC if q is not None and ch != q)
scripts/conjuncts.py:444:    return out, 1 if missing or unknown else 0
```
- ccbot/: 38 hits, none new or changed (this item does not touch ccbot/; the diff stat is empty).
- conjuncts.py:54: docstring text of rule h, not code.
- conjuncts.py:329: `q` is None when the atom has no quantifier, which is a parsed fact, not missing data; QC ops are added only for a real quantifier.
- conjuncts.py:444: the exit code is 0 only when m + u, both computed from the md lines, is 0. An unreadable md never gets here (ERROR, exit 2; k9, e8).
- 014 patterns: no dataclass in the new files. Every `<`/`>` in conjuncts.py compares ints from `len()`, `int()` or ast line numbers (never NaN or None: `_pos` raises ERROR on a None end position before any sort).

Feasibility numbers named by the plan (printed, not typed):
- w1 window: `CONJUNCTS 25` for FX `--lines 13-14` (test_w1, and the run below).
- Function lookup: `grep -n "^def mutant_rows_problems" scripts/check_pipeline.py` → `1070:def mutant_rows_problems(text, step):` (1 of 1); e3b and e4 pin not found / ambiguous.
- 03 Self-check "Window feasibility" (9 keys, R3's Read): at HEAD the block runs from L1372 (`if int(item_dir.name) >= MUTANT_ROWS_FROM:`) to L1389 (that block's `missing += problems + ...`), found by text; `diff` against dc2e41e L1287-L1304 printed nothing, so the text is 03's, and the printed n is 9 (below). No Deviation to R3.

## Test output (pasted, not summarized)
Suite: 1 failed, 1526 passed, 1 skipped in 186.61s (0:03:06)

`python3 -m pytest -q` from the repo root (python3 is Python 3.13.18 here), tail of the output as printed:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1526 passed, 1 skipped in 186.61s (0:03:06)
```
The one failure is `test_repo_pipeline_has_no_skipped_items`. Its assertion text lists only the known lines (orchestrator's list): `I3 FAIL: 122, 124`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)` and `UNTRACKED CHANGE: ab4effa ...`. Item 125 shows as `125: in progress (FULL: next 05)`. These are expected while 122 and 124 are sent back (item 071), not a defect of this build. `python3 scripts/check_pipeline.py` prints the same lines, exit 1.

Targeted run before the suite:
```
$ python3 -m pytest -q tests/test_conjuncts.py tests/test_safety.py "tests/test_pipeline_check.py::test_added_flag_rule_template_line"
................................................................         [100%]
64 passed in 2.21s
```

py_compile (step 9) and Python versions (RI-008):
```
$ python3.11 -m py_compile scripts/conjuncts.py tests/test_conjuncts.py tests/conjuncts_fixture_122.py; echo "py_compile exit $?"
py_compile exit 0
$ which python3.10
$ python3.11 --version
Python 3.11.18
```
python3.10 is not installed, so it was not run (RI-008). python3.11 has no pytest here, so the suite ran on 3.13. To cover 3.11 behaviour (ast positions), the lister was run on both versions over every fixture and both real targets, and the outputs compared with sha256: `same` for fx, t, m, g, h, the frozen 122 function, `coverage` in conjuncts.py, and check_pipeline.py's `mutant_rows_problems`.

Step-8 real runs at build HEAD (information):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py incomplete --lines 1372-1389
incomplete/cmp@+183.1:gt int(item_dir.name) >= MUTANT_ROWS_FROM
incomplete/cmp@+183.1:lt int(item_dir.name) >= MUTANT_ROWS_FROM
incomplete/call@+183.1:drop int(item_dir.name)
incomplete/not@+186.1:drop not path.exists()
incomplete/cmp@+195.1:is-not seen is False
incomplete/and@+200.1:swap seen is None and sha7
incomplete/opnd@+200.1:drop seen is None
incomplete/cmp@+200.1:is-not seen is None
incomplete/opnd@+200.2:drop sha7
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 2
NOT LISTED augassign 2
NOT LISTED int-constant 0
CONJUNCTS 9
```
`python3 scripts/conjuncts.py scripts/check_pipeline.py mutant_rows_problems` exits 0 with `CONJUNCTS 150`, and its whole output equals the output on the frozen copy tests/conjuncts_fixture_122.py (`diff` printed nothing, `SAME_AS_FROZEN`). Its last lines:
```
NOT LISTED other-call 28
NOT LISTED subscript 26
NOT LISTED binop 4
NOT LISTED augassign 4
NOT LISTED int-constant 25
CONJUNCTS 150
```

Mutants and the dogfood `--check` (Compound checks target `scripts/conjuncts.py::coverage`): pending. Per 124's rule they run with `scripts/mutants.py --ref <build sha>` after this commit, and the results are added in the next commit with the I2 log line.

Mutant rows: none (mutants run at the build sha after this commit; the table is added in the next commit)

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat` lists scripts/conjuncts.py, tests/test_conjuncts.py, tests/conjuncts_fixture_122.py, tests/conjuncts_fixture_122_05.md, templates/build-plan.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md; none is in TRIGGER or TRIGGER_DIRS)

## Deviations from plan
`RULES BRANCH:` prints `none`, and the orchestrator named this branch. `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` was not needed to choose a base; this build is on daily-fixes/2026-11-29 as told.

1. r-a count: 04 says "these 22 key/segment pairs". Its own list has 21 distinct pairs (10 body + 11 regex: r1, r3 x2, r4, r5, q3, q4, q5, q6, q7, q8), and 20 parts + 1 extra key for r3 is 21. The test asserts the 21 pairs 04 lists (`len(REPLAY) == 21`). This is a count error in 04's prose, not a missing key.
2. I2's extra --check tests (k11b, k13, k15-k19). C8 asks for one mutant row per printed key of `coverage`. Several KEY_RE edits survive the k1-k12 fixtures (P1 has only one- and two-letter names, one-digit locs and ords). The added tests use hand-written keys, not lister output: k11b (prefix `a`, before `fx`), k13 (indented `|` row), k15 (a one-letter function), k16 (a long name, `+10` loc, ord 10, the multi-letter Name loc `LONG_RE`), k17 (near-miss key shapes ignored), k18 (100 operands, ord 100), k19 (one-letter op is a key shape). My first hand list for k16 got C3 wrong (it put the call keys after all opnd keys). The rule puts `call@+10.1` right after `opnd@+10.1`, the same node, so I fixed the expectation by the rule. The lister was not changed.
3. A function with no key and no `--lines`: rule b names the error only for a window. This build reports `ERROR empty window: lines <def line>-<end line> in <f>` (exit 2) instead of `CONJUNCTS 0` with exit 0, per 03's Missing inputs ("never '0 conjuncts'"). Not pinned by a test.
4. Choices where 03/04 leave the text open (in the docstring, not pinned): `ERROR syntax: <file> line n/a` when the SyntaxError/ValueError has no line; `}` and `]` outside a class are np (Python reads them as literals); an empty branch at the end of a pattern names `end`; a starred argument or a `**` keyword counts as a flags argument; ords count per (kind, loc) across sources, so two inline patterns on one line give `.1` and `.2` (rule f as written), never a repeated key.
5. Python note: the docstring says "Checked on 3.11 and 3.13 only" instead of 04's "run here on 3.11 only", because python3 is 3.13 here and the suite ran on it (above).
6. `scripts/mutants.py` (item 124) is on HEAD but under rework (124 is I3 FAIL: u3/u8 survivors). The mutant run uses it as is.

Recurring issues checked (logs/recurring-issues.md read first; each open or ESCALATED entry, plus the GUARDED ones this item touches):
- RI-001 (ESCALATED): w1's 25 and the step-8 window's 9 are printed by the script; the 9 equals R3's Read on identical block text.
- RI-014 (OPEN): the lister has no git call (reads files only).
- RI-016 (OPEN): mutants run with 124's scripts/mutants.py at the committed build sha (next commit).
- RI-002, RI-006, RI-010, RI-012, RI-015, RI-008, RI-004/005, RI-007: see the RI status lines in the next commit's version of this file.
