# 05 Build report - 125
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q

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
Round 1's `Suite:` line (moved into this fence in round 2, item 082):
```
Suite: 1 failed, 1526 passed, 1 skipped in 186.61s (0:03:06)
```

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

Mutants (step 7) and the Compound checks target `scripts/conjuncts.py::coverage` (04 C8).

The rows were run with `scripts/mutants.py` (item 124) at the committed build sha e0cc72c, the commit that holds the code and the first version of this file. 124 is in I3 FAIL (u3/u8 survivors) and its runner is being reworked; it was used as it is on HEAD. Rows file: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/rows.json, written by /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/gen_rows.py. That script asserts each anchor occurs exactly once and builds each KEY_RE row by editing the pattern at the atom offsets the tokenizer gives. Selection: tests/test_conjuncts.py only (`--paths`). The RI-015 env line is the `ENV True <prefix>` part of each row line in the runner output.

Command: `python3 scripts/mutants.py --ref e0cc72cfec041f27a1c86204bce47410ca3059f4 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/rows.json --paths tests/test_conjuncts.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229` (exit 0).

The table's first cell is the lister key for each printed key of `coverage` (C8). For each hand id of 04 it is that id, except where the hand mutation is the same as a printed key: then the key is the first cell and the hand id is named in the Mutation cell (mh2 = `coverage/call@+7.1:to-search`, mh3 = `coverage/np@EQUIV_RE.1:hand`, mh5 = `coverage/call@+9.1:to-search`, mh6 = `coverage/opnd@+10.2:drop`). Runner ids are separate because mutants.py ids must fullmatch `[A-Za-z][A-Za-z0-9_.-]*`, and a key holds `/`, `@`, `+` and `:`. Outcome and Failed columns are copied by a script from the runner lines below (FAILED lines; with more than 3 ids, the count and the first two).

Mutant base: 54 ids at e0cc72cfec04
Mutant rows: 128

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | `state != "out"` -> `==` | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+7.1:to-match | c02 | EQUIV_RE `.fullmatch` -> `.match` | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | EQUIV_RE `.fullmatch` -> `.search` (= mh2) | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/call@+8.1:drop | c04 | first cell `.strip()` dropped | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+8.2:lstrip | c05 | `line.startswith("\|")` -> `line.lstrip().startswith("\|")` | KILLED | test_k13_indented_row_does_not_cover |
| coverage/call@+9.1:to-match | c06 | KEY_RE `.fullmatch` -> `.match` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c07 | KEY_RE `.fullmatch` -> `.search` (= mh5) | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c08 | `or` -> `and` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.1:drop | c09 | operand `not k` dropped | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/not@+10.1:drop | c10 | `not k` -> `k` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.2:drop | c11 | operand `k[1] != func_name` dropped (= mh6) | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c12 | `!=` -> `==` | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+10.1:lt | c13 | `!=` -> `<` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c14 | `!=` -> `>` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c15 | `in` -> `not in` | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+14.1:in | c16 | `not in` -> `in` | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| coverage/cmp@+16.1:in | c17 | `not in` -> `in` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/np@EQUIV_RE.1:hand | c18 | EQUIV_RE reason `(.*\S.*)` -> `(.*)` (= mh3) | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@+8.1:drop | c19 | lookbehind `(?<!\\)` dropped | SURVIVED | none |
| coverage/re@+8.2:drop | c20 | lookbehind body `\\` dropped | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@+8.3:drop | c21 | `\\|` dropped | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.1:drop | r01 | KEY_RE `([A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.2:drop | r02 | KEY_RE `[A-Za-z_]` drop | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | KEY_RE `[A-Za-z_]` widen | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.3:widen | r05 | KEY_RE `[A-Za-z0-9_]*` widen | SURVIVED | none |
| coverage/re@KEY_RE.3:plus | r06 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | KEY_RE `/` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.5:drop | r09 | KEY_RE `(opnd\|and\|or\|not\|cmp\|call\|re\|np)` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.6:drop | r10 | KEY_RE `opnd` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.7:drop | r11 | KEY_RE `opnd` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.8:drop | r12 | KEY_RE `and` drop | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.9:drop | r13 | KEY_RE `and` drop | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.10:drop | r14 | KEY_RE `or` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.11:drop | r15 | KEY_RE `or` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.12:drop | r16 | KEY_RE `not` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.13:drop | r17 | KEY_RE `not` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.14:drop | r18 | KEY_RE `cmp` drop | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.15:drop | r19 | KEY_RE `cmp` drop | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.16:drop | r20 | KEY_RE `call` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.17:drop | r21 | KEY_RE `call` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.18:drop | r22 | KEY_RE `re` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.19:drop | r23 | KEY_RE `re` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.20:drop | r24 | KEY_RE `np` drop | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.21:drop | r25 | KEY_RE `np` drop | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.22:drop | r26 | KEY_RE `@` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.23:drop | r27 | KEY_RE `(\+[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.24:drop | r28 | KEY_RE `\+[0-9]+` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.25:drop | r29 | KEY_RE `\+` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:drop | r30 | KEY_RE `[0-9]+` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:widen | r31 | KEY_RE `[0-9]+` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.26:star | r32 | KEY_RE `[0-9]+` star | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.26:opt | r33 | KEY_RE `[0-9]+` opt | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord, test_k7_unlisted_key_is_unknown |
| coverage/re@KEY_RE.27:drop | r34 | KEY_RE `[A-Za-z_][A-Za-z0-9_]*` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:drop | r35 | KEY_RE `[A-Za-z_]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.28:widen | r36 | KEY_RE `[A-Za-z_]` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.29:drop | r37 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.29:widen | r38 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.29:plus | r39 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.29:opt | r40 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.30:drop | r41 | KEY_RE `\.` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.31:drop | r42 | KEY_RE `[1-9]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.31:widen | r43 | KEY_RE `[1-9]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.32:drop | r44 | KEY_RE `[0-9]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.32:widen | r45 | KEY_RE `[0-9]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le] |
| coverage/re@KEY_RE.32:plus | r46 | KEY_RE `[0-9]*` plus | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.32:opt | r47 | KEY_RE `[0-9]*` opt | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.33:drop | r48 | KEY_RE `:` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.34:drop | r49 | KEY_RE `[a-z]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.34:widen | r50 | KEY_RE `[a-z]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.35:drop | r51 | KEY_RE `[a-z-]*` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.35:widen | r52 | KEY_RE `[a-z-]*` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.35:plus | r53 | KEY_RE `[a-z-]*` plus | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.35:opt | r54 | KEY_RE `[a-z-]*` opt | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ho1 | ho1 | other-call `covered.add(key)` -> `pass` | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs1 | hs1 | subscript/int `_md_lines(text)[0]` -> `[1]` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs2 | hs2 | subscript/int `m[1]` -> `m[0]` | KILLED | test_k4_equivalent_line_covers |
| hs3 | hs3 | subscript/int first cell `[1]` -> `[2]` | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs4 | hs4 | subscript/int `k[1]` -> `k[2]` | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ma1 | ma1 | lookup walks nested defs | KILLED | test_e3b_nested_def_is_not_top_level |
| ma2 | ma2 | ambiguous `> 1` -> `> 2` | KILLED | test_e4_ambiguous |
| ma3 | ma3 | SyntaxError not caught | KILLED | test_e2_syntax_error |
| ma4 | ma4 | decode detail -> class name | KILLED | test_e1b_not_utf8, test_k9_md_not_utf8 |
| mb1 | mb1 | window `<= B` -> `< B` | KILLED | test_w1_window_lines_13_14 |
| mb2 | mb2 | window `>= A` -> `> A` | KILLED | test_w1_window_lines_13_14 |
| mb3 | mb3 | empty-window check removed | KILLED | test_e5_empty_window[1-6], test_e5_empty_window[12-12] |
| mb4 | mb4 | A <= B check removed | KILLED | test_e7_bad_lines[9-3] |
| mb5 | mb5 | body walk over the whole FunctionDef (decorators, defaults) | KILLED | test_h1_decorators_and_defaults_are_not_body, test_k15_one_letter_function |
| mc1 | mc1 | no opnd keys | KILLED | 32 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc2 | mc2 | no and/or swap keys | KILLED | 31 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc3 | mc3 | no not keys | KILLED | 30 ids, first test_cli_smoke, test_h1_decorators_and_defaults_are_not_body |
| mc4 | mc4 | strip zero-argument check removed | KILLED | test_p2_other_kinds |
| mc5 | mc5 | conversion one-positional check removed | KILLED | test_p2_other_kinds |
| mc6 | mc6 | regex-method ops include the current one | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc7 | mc7 | startswith/endswith ops swapped | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc8 | mc8 | T1 str-Constant guard removed | KILLED | test_p2_other_kinds |
| mc9 | mc9 | T1 `<` and `>` op pairs swapped | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc10 | mc10 | one cmp item per Compare | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc11 | mc11 | bool counted as int-constant | KILLED | test_p2_other_kinds |
| mc12 | mc12 | NOT LISTED printed only when n > 0 | KILLED | 34 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| md1 | md1 | multiple-assignment check removed | KILLED | test_p3_np_cases |
| md2 | md2 | d1 (re.compile) flags check off | KILLED | test_p3_np_cases |
| md3 | md3 | `split` missing from the d2 set | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md4 | md4 | d2 positional limit off by one | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md5 | md5 | d2 non-literal arg parsed | KILLED | 33 ids, first test_cli_smoke, test_e6_no_source_segment |
| me1 | me1 | literal runs split per char | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me2 | me2 | QC includes the current quantifier | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me3 | me3 | widen removed | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me4 | me4 | np pattern still emits atoms | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me5 | me5 | lookbehind contents not listed | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me6 | me6 | branch drop removed | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me7 | me7 | lazy quantifier accepted | KILLED | test_p3_np_cases |
| mf1 | mf1 | KEY_RE ord `[1-9][0-9]*` -> `[0-9]+` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| mf2 | mf2 | C3 kind tie-break removed | SURVIVED | none |
| mf3 | mf3 | `-end` tie-breaks removed | KILLED | 30 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf4 | mf4 | ord counted per kind over the function, not per loc | KILLED | 32 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf5 | mf5 | atom sort `-length` -> `length` | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mf6 | mf6 | C1 prefix dropped | KILLED | 37 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mg1 | mg1 | C2 collapse removed | KILLED | test_g1_multiline_segment_is_one_line |
| mg2 | mg2 | None-segment check removed | KILLED | test_e6_no_source_segment |
| mg3 | mg3 | keys printed before an ERROR | KILLED | 37 ids, first test_cli_smoke, test_e8_missing_md |
| mh1 | mh1 | fence state ignored | KILLED | test_k3_row_inside_a_fence |
| mh4 | mh4 | UNKNOWN not reported (other-call `unknown.append`) | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh7 | mh7 | other-prefix key covers by suffix | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| mh8 | mh8 | only the first --check md read | KILLED | test_k10_two_mds_are_pooled |
| mh9 | mh9 | exit 1 on `m > 0` only | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh10 | mh10 | unreadable md read as empty | KILLED | test_e8_missing_md, test_k9_md_not_utf8 |

Runner output, whole:
```
REF e0cc72cfec041f27a1c86204bce47410ca3059f4 = e0cc72cfec041f27a1c86204bce47410ca3059f4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e0cc72cfec04:pyproject.toml
FILE scripts/conjuncts.py sha256 d7eaac6ad3c6d8e2b7be73bd20936eb601061d0ffabb9b8405e413a86195adf4 == e0cc72cfec04:scripts/conjuncts.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == e0cc72cfec04:tests/conftest.py
FILE tests/test_conjuncts.py sha256 44a0ad8326850a9d0b1fed2e1fba6da8770a826ae237718cfc4d84837c3971b4 == e0cc72cfec04:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-base-9mztwjso
BASE exit 0 | 54 ids | e0cc72cfec04 | 54 passed, 0 skipped
c01 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-0-wo9bqi3u
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c02 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-1-u2sxtx78
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c03 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-2-xbeqqoeo
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c04 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-3-cz31lgsp
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c05 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-4-n4gw3sge
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c06 KILLED | 3 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-5-4n4ktx5j
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c07 KILLED | 3 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-6-17t1a3qj
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c08 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-7-_yzdwnte
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c09 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-8-c1rqlhqj
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c10 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-9-rvb6rt1k
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c11 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-10-idqjwr7b
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c12 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-11-ikciuhqt
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c13 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-12-xhsbiyx1
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c14 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-13-pgo5s8yb
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c15 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-14-ijvkmlla
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c16 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-15-82827063
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c17 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-16-77p_ihef
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c18 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-17-ybxj_uzc
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c19 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-18-zkccb6mg
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c20 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-19-xls7r_xp
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c21 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-20-mcr7lo88
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r01 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-21-6imkh6hh
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r02 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-22-0ky0ntku
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r03 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-23-g214jnjq
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r04 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-24-lg9edxci
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r05 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-25-2iwn590h
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r06 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-26-upf3jeaz
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r07 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-27-id50qiov
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r08 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-28-5k5y7bsg
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r09 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-29-o5flru7n
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r10 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-30-x2foe16m
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r11 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-31-mqve3l2j
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r12 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-32-9s7o7w_t
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r13 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-33-cuhvchsp
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r14 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-34-b4kkctrw
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r15 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-35-1itwbkk5
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r16 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-36-rxmxpez5
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r17 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-37-bwf75x2x
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r18 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-38-1q7q9b2r
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r19 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-39-rvvh0cl8
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r20 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-40-hget4_e5
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r21 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-41-_tqawq4o
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r22 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-42-67ufy0ok
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r23 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-43-4lud1y61
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r24 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-44-ovf06q_2
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r25 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-45-43aoelf0
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r26 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-46-si8a3_z9
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r27 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-47-r5618_et
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r28 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-48-7w9c3fdr
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r29 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-49-dt7vdgdv
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r30 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-50-wvdbpncr
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r31 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-51-4gk8extq
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r32 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-52-bj7erj8n
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r33 KILLED | 3 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-53-ltt3p0zx
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r34 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-54-4i5apszv
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r35 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-55-dzscl9_r
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r36 KILLED | 4 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-56-4d302bhw
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r37 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-57-x3gdd48x
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r38 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-58-9vmtk7rj
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r39 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-59-4iq8m5p4
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r40 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-60-4s6k1kea
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r41 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-61-pc6preor
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r42 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-62-9_1ocqp9
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r43 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-63-kn3d4jg4
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r44 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-64-93y6nkzi
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r45 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-65-vpj2h3z7
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r46 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-66-2ob289mc
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r47 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-67-hv5imcgk
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r48 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-68-bp_liggq
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r49 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-69-8ktp4ft7
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r50 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-70-1270trrz
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r51 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-71-0mlolxzt
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r52 KILLED | 4 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-72-gdh0ngcm
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r53 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-73-jnh_egdb
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r54 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-74-j7pxzg_n
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ho1 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-75-bmyhph4l
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs1 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-76-r7ptevl4
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-77-1nzmamwi
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs3 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-78-za42lozw
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs4 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-79-udoenk2b
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-80-uegi827i
    FAILED tests.test_conjuncts::test_e3b_nested_def_is_not_top_level
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-81-esffbe2j
    FAILED tests.test_conjuncts::test_e4_ambiguous
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma3 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-82-p24c1iyh
    FAILED tests.test_conjuncts::test_e2_syntax_error
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma4 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-83-l2pyt8aj
    FAILED tests.test_conjuncts::test_e1b_not_utf8
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-84-bc91ayi2
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-85-io6t6wj7
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb3 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-86-upqqzd_j
    FAILED tests.test_conjuncts::test_e5_empty_window[1-6]
    FAILED tests.test_conjuncts::test_e5_empty_window[12-12]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb4 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-87-43a8nge2
    FAILED tests.test_conjuncts::test_e7_bad_lines[9-3]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb5 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-88-1aj1a1r7
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k15_one_letter_function
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc1 KILLED | 32 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-89-vv5u8k17
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc2 KILLED | 31 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-90-y65lazha
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc3 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-91-384s15mg
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc4 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-92-4zgsj6j3
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc5 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-93-n7t2dspe
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc6 KILLED | 31 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-94-4dpom4b6
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc7 KILLED | 31 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-95-t7ayyeb6
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc8 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-96-3eoooak1
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc9 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-97-qpur77wy
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc10 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-98-07_fzi58
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc11 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-99-ox4ww39a
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc12 KILLED | 34 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-100-jr1fvcan
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-101-hrel1dbi
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-102-afh4gsf8
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md3 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-103-dqmcxg_6
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md4 KILLED | 32 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-104-tvsl5ur1
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md5 KILLED | 33 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-105-0hw3d120
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_e6_no_source_segment
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me1 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-106-_f2un1iv
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me2 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-107-k5mwcvuf
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me3 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-108-jn46suk0
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me4 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-109-j51l86zy
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me5 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-110-s6uwxqco
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me6 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-111-ns1x7may
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me7 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-112-cdfb7vpt
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-113-17fkz4aw
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf2 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-114-ua6lv8ce
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf3 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-115-40rj3z2o
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf4 KILLED | 32 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-116-3dy4g1yn
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf5 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-117-85bjfqze
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf6 KILLED | 37 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-118-8s_jj5wy
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-119-rh6rsujp
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-120-6wy1g21n
    FAILED tests.test_conjuncts::test_e6_no_source_segment
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg3 KILLED | 37 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-121-pa7j4o81
    FAILED tests.test_conjuncts::test_cli_smoke
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-122-kjioxbm4
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh4 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-123-6jz9_a8m
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh7 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-124-psijv0uf
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh8 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-125-vh2bwjb9
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh9 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-126-5dpgncdm
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh10 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229/tmpos82nydq/pyc-127-hyopssv4
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ROWS 128
```

Survivors (6 of 128), each examined as equivalent in round 1 (r05's claim refuted by I3 and withdrawn in round 2, below):
equivalent: coverage/call@+7.1:to-match EQUIV_RE ends in `(.*\S.*)`, and an md line from splitlines holds no `\n`, so any `.match` of a line extends its last `.*` to the end of the line. `.match` and `.fullmatch` therefore agree on every line, with the same group 1.
equivalent: coverage/re@+8.1:drop without the lookbehind the split also cuts at `\|`. The first piece then ends in `\`, and with the lookbehind the first cell holds `\|`. Neither can fullmatch KEY_RE (it ends in `[a-z-]`, and `|` and `\` are in no part of it), so a row with `\|` in its first cell is ignored either way.
equivalent: coverage/re@KEY_RE.2:drop only keys whose group 1 equals the function name (an identifier, since find_function found a def with that name) count. A string whose group 1 is an identifier matches the original prefix `[A-Za-z_][A-Za-z0-9_]*` too, and the rest of the pattern is unchanged.
equivalent: coverage/re@KEY_RE.2:widen same reason as KEY_RE.2:drop. With group 1 equal to an identifier, `.` matches only what `[A-Za-z_]` matches.
(Round 2: the round 1 `equivalent:` line for `coverage/re@KEY_RE.3:widen` (r05) is removed here. I3 refuted it (06 r1 F-1): EQUIV_RE is built from KEY_RE.pattern, so with `.*` the key group of an `equivalent:` line whose reason holds a later `/` runs over spaces to that `/`. Round 2 adds test_k20, which kills r05; see `### Round 2 build`.)
mf2 (C3 tie-break removed) SURVIVED. CPython's ast.walk yields a BoolOp before its values, and body_items adds the opnd item of a node N when it visits N's parent BoolOp, before N's own and/or/not/cmp/call item. sorted() is stable, so equal positions already come out in C3 order. The rank only matters if ast.walk's order changes ("in no specified order", 01 F13), so it is kept as a guard. Measured: the row survives all 54 ids. Equivalent on this CPython (3.13; the lister output on 3.11 is identical, above).

NOT LISTED kinds of `coverage` (from the lister run below):
- other-call 7: hand rows ho1 (`covered.add(key)` → `pass`) and mh4 (`unknown.append(key)` → `pass`), both KILLED. The other 5 (`_pipeline()`, `set(keys)`, `set()`, `cp._md_lines(text)`, `re.split(...)`) have no row of their own. `re.split` is reached through its 3 regex keys (c19-c21) and the `[1]`/`.strip()` rows (hs3, c04).
- subscript 4 and int-constant 4 (the four indexes `[0]`, `[1]`, `[1]`, `[1]`): hand rows hs1-hs4, all KILLED.
- binop 0, augassign 0: none: n is 0.

Dogfood listing (whole, exit 0):
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage; echo "list exit $?"
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop @
coverage/re@KEY_RE.23:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.24:drop \+[0-9]+
coverage/re@KEY_RE.25:drop \+
coverage/re@KEY_RE.26:drop [0-9]+
coverage/re@KEY_RE.26:widen [0-9]+
coverage/re@KEY_RE.26:star [0-9]+
coverage/re@KEY_RE.26:opt [0-9]+
coverage/re@KEY_RE.27:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.28:drop [A-Za-z_]
coverage/re@KEY_RE.28:widen [A-Za-z_]
coverage/re@KEY_RE.29:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.29:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.29:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.29:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop \.
coverage/re@KEY_RE.31:drop [1-9]
coverage/re@KEY_RE.31:widen [1-9]
coverage/re@KEY_RE.32:drop [0-9]*
coverage/re@KEY_RE.32:widen [0-9]*
coverage/re@KEY_RE.32:plus [0-9]*
coverage/re@KEY_RE.32:opt [0-9]*
coverage/re@KEY_RE.33:drop :
coverage/re@KEY_RE.34:drop [a-z]
coverage/re@KEY_RE.34:widen [a-z]
coverage/re@KEY_RE.35:drop [a-z-]*
coverage/re@KEY_RE.35:widen [a-z-]*
coverage/re@KEY_RE.35:plus [a-z-]*
coverage/re@KEY_RE.35:opt [a-z-]*
NOT LISTED other-call 7
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 75
list exit 0
```

Dogfood `--check` on this file (whole):
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/125/05-build-report.md; echo "check exit $?"
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop @
coverage/re@KEY_RE.23:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.24:drop \+[0-9]+
coverage/re@KEY_RE.25:drop \+
coverage/re@KEY_RE.26:drop [0-9]+
coverage/re@KEY_RE.26:widen [0-9]+
coverage/re@KEY_RE.26:star [0-9]+
coverage/re@KEY_RE.26:opt [0-9]+
coverage/re@KEY_RE.27:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.28:drop [A-Za-z_]
coverage/re@KEY_RE.28:widen [A-Za-z_]
coverage/re@KEY_RE.29:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.29:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.29:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.29:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop \.
coverage/re@KEY_RE.31:drop [1-9]
coverage/re@KEY_RE.31:widen [1-9]
coverage/re@KEY_RE.32:drop [0-9]*
coverage/re@KEY_RE.32:widen [0-9]*
coverage/re@KEY_RE.32:plus [0-9]*
coverage/re@KEY_RE.32:opt [0-9]*
coverage/re@KEY_RE.33:drop :
coverage/re@KEY_RE.34:drop [a-z]
coverage/re@KEY_RE.34:widen [a-z]
coverage/re@KEY_RE.35:drop [a-z-]*
coverage/re@KEY_RE.35:widen [a-z-]*
coverage/re@KEY_RE.35:plus [a-z-]*
coverage/re@KEY_RE.35:opt [a-z-]*
NOT LISTED other-call 7
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 75
CHECK 75 of 75 listed covered, 0 missing, 0 unknown
check exit 0
```

## Test output (round 2, pasted)

### Round 2 build
Send-back: work/125/06-verification.md round 1 (I3 FAIL, 5c81348), findings F-1 to F-4. Branch daily-fixes/2026-11-29, HEAD at round 2 start `feb0925fa360f1e166bdbe093c6f9c7a89b4628c` (feb0925, item 124's round 2 I2 log commit). Only tests/test_conjuncts.py changes outside work/ and logs/; scripts/conjuncts.py is unchanged (the behaviour I3 named was already as 05 Deviations 3 and 4 describe; only the pins were missing). Order (orchestrator): this `### Round 2 build` part and the test file in one commit with `scripts/commit_step.py` (0 log lines), then `scripts/mutants.py --ref <that sha>`, then the results and the log line in a second commit.

File listing (i2-builder step 4, items 123/128; F-4), run from the repo root before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_conjuncts.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
$ git diff --stat
 tests/test_conjuncts.py | 49 ++++++++++++++++++++++++++++++++++++++++++++++++-
 1 file changed, 48 insertions(+), 1 deletion(-)
```
1 file changed, made by this round; no listed path from another item.

Changes (tests/test_conjuncts.py, 9 new test ids, 54 -> 63; every expected line written by hand from the rules and the docstring's stated choices):
- F-1: `test_k20_equivalent_reason_naming_another_key_covers`: every P1 key a row except `fx/cmp@+1.1:le`, plus the column-0 line `equivalent: fx/cmp@+1.1:le same as fx/cmp@+1.2:lt here` (I3's probe) -> exit 0, `CHECK 45 of 45 listed covered, 0 missing, 0 unknown`. The round 1 `equivalent:` line for r05 is removed from this file (left as a bracketed note in its place, not at column 0 as `equivalent:`).
- F-2: `test_e9_no_key_and_no_lines_is_empty_window`: `def f(x):\n    return x\n`, no `--lines` -> `ERROR empty window: lines 1-2 in f`, exit 2 (kills p01, p02).
- F-3: `test_e10_nul_byte_syntax_line_na`: a NUL byte in line 2 -> `ERROR syntax: <path> line n/a`, exit 2 (kills p04). `test_e10b_value_error_syntax_line_na`: `ast.parse` patched to raise ValueError for the FX text only (python3.10, the declared minimum, raises ValueError for a NUL byte; pytest's own parses go to the real function) -> `ERROR syntax: <path> line n/a`, exit 2 (kills p03; see Deviations, round 2). `test_p4_flags_args_and_np_constructs[starred|kwargs|brace|bracket|end]`: `def f(s, a, kw):` with one call at +1, each pinned whole: `re.search(r"d", *a)` and `re.search(r"d", s, **kw)` -> `f/np@+1.1:hand re.search has a flags argument` (p05, p06); `re.match(r"a}", s)` -> `f/np@+1.1:hand a} (} at 1)`, `re.match(r"a]", s)` -> `f/np@+1.1:hand a] (] at 1)` (p07); `re.match(r"a|", s)` -> `f/np@+1.1:hand a| (end at 2)` (p08); each also has its two call keys, the five `NOT LISTED ... 0` lines and `CONJUNCTS 3`.
- The module docstring names the round 2 tests.

Measured before writing e10 (RI-008): `ast.parse` of a NUL-byte source raises `SyntaxError None source code string cannot contain null bytes` (type, lineno, text) on python3 3.13.18 and on python3.11 3.11.18, so on these two versions the ValueError branch is reached only by e10b's patch.

Pre-probe (scratch copy `<scratch r2>/pre` = scripts/, tests/ and pyproject.toml copied from the checkout; information only, the evidence is the runner below): I3's rows r05 and p01-p08 (copied from I3's rows.json, read only) each fail the new test(s) named above; `test_rule_text_pins` also fails there because the copy has no templates/ or .claude/. A first e10b that patched `ast.parse` for every caller broke pytest's own traceback parse under p03/p04 (`22 passed`, no FAILED line), so e10b now patches only the FX text.

Checks before the build commit (repo root):
```
$ python3 -m pytest -q tests/test_conjuncts.py | tail -1
63 passed in 0.69s
$ python3.11 -m py_compile tests/test_conjuncts.py; echo "py_compile exit $?"
py_compile exit 0
$ grep -rnE "<missing-data pattern>" ccbot/ | wc -l
38
$ grep -nE "<missing-data pattern>" tests/test_conjuncts.py
$ grep -n "TODO\|FIXME\|XXX" tests/test_conjuncts.py
```
Missing-data grep: ccbot/ 38 hits, as in round 1, none new (no ccbot/ change); 0 hits in the changed file. 014 patterns: no dataclass and no `<`/`>` test added.

Connectivity (round 2): each new test is collected (63 ids above) and each kills a named mutant (runner below); no new function, file or output. The two Deviation 3 / 4 branches I3 named now end in a pinned result.

`python3 scripts/check_pipeline.py` before the build commit (exit 1): `122: I3 FAIL`, `124: I3 FAIL`, `125: I3 FAIL (FULL; sent back to I2, ...)`, `I3 FAIL: 122, 124, 125`, `LOOP LIMIT: 122 (round 4: ...)`, `UNTRACKED CHANGE: ab4effa ...`, `INCOMPLETE: none`, every other summary line `none`.

Full suite before the build commit (repo root, python3 3.13.18):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1542 passed, 1 skipped in 188.37s (0:03:08)
```
Suite: 1 failed, 1542 passed, 1 skipped in 188.37s (0:03:08)

1542 = 1533 (feb0925's I2 124 line) + 9 new ids. The one failure lists `I3 FAIL: 122, 124, 125` and `LOOP LIMIT: 122` (items sent back, expected, item 071) and `UNTRACKED CHANGE: ab4effa ...` (item 124's round 1 code-only commit, present before this round); not a defect of this build.

Mutants: pending (run after the build commit).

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
- RI-016 (OPEN): the mutants ran with 124's scripts/mutants.py at the committed build sha e0cc72c. Its FILE lines show sha256 equal to the blob for every probed file, `CLEAN 0 lines`, and `BASE exit 0`.

RI-001: held (w1 25 and window 9 printed by the script; 9 equals R3's Read)
RI-002: held (every missing input is a named ERROR, an np key or MISSING; C1 cross-prefix fail-open closed, k11/k11b; mutant mh7 KILLED)
RI-006: held (CONJUNCTS, CHECK, ROWS and BASE printed by code; table columns copied by a script from the runner output; the r-a 22 vs 21 count error found, Deviation 1)
RI-008: held for 3.11 (py_compile exit 0; lister output identical on 3.11 and 3.13); python3.10 not installed, not run
RI-010: partly held (the list comes from the script and the dogfood `--check` exits as printed; running it is still a text duty, follow-up F-1)
RI-012: held (KEY_RE, EQUIV_RE and WINDOW_RE fullmatch only; k8, k12, k14 cell `(dup)`, k17 negative tests; c03/c06/c07 .search/.match mutants KILLED)
RI-014: not touched (no git call in the lister)
RI-015: held (each runner row line shows `ENV True <fresh prefix>`)
RI-016: held for this run (runner FILE/CLEAN/BASE lines above)
RI-004/RI-005: held (every expected output was derived from the rules; my k16 slip was fixed by C3, Deviation 2)
RI-007: held (05 written after 04; I3 next)
