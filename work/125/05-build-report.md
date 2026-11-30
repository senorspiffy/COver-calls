# 05 Build report - 125
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r1-k0ucb229
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw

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
| coverage/re@KEY_RE.24:drop | r26 | KEY_RE `@` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.25:drop | r27 | KEY_RE `(\+[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:drop | r28 | KEY_RE `\+[0-9]+` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.27:drop | r29 | KEY_RE `\+` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:drop | r30 | KEY_RE `[0-9]+` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:widen | r31 | KEY_RE `[0-9]+` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.28:star | r32 | KEY_RE `[0-9]+` star | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.28:opt | r33 | KEY_RE `[0-9]+` opt | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord, test_k7_unlisted_key_is_unknown |
| coverage/re@KEY_RE.29:drop | r34 | KEY_RE `[A-Za-z_][A-Za-z0-9_]*` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.30:drop | r35 | KEY_RE `[A-Za-z_]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.30:widen | r36 | KEY_RE `[A-Za-z_]` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.31:drop | r37 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.31:widen | r38 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.31:plus | r39 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.31:opt | r40 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.32:drop | r41 | KEY_RE `\.` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.33:drop | r42 | KEY_RE `[1-9]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.33:widen | r43 | KEY_RE `[1-9]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.34:drop | r44 | KEY_RE `[0-9]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.34:widen | r45 | KEY_RE `[0-9]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le] |
| coverage/re@KEY_RE.34:plus | r46 | KEY_RE `[0-9]*` plus | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.34:opt | r47 | KEY_RE `[0-9]*` opt | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.35:drop | r48 | KEY_RE `:` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.36:drop | r49 | KEY_RE `[a-z]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.36:widen | r50 | KEY_RE `[a-z]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.37:drop | r51 | KEY_RE `[a-z-]*` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.37:widen | r52 | KEY_RE `[a-z-]*` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.37:plus | r53 | KEY_RE `[a-z-]*` plus | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.37:opt | r54 | KEY_RE `[a-z-]*` opt | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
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
Final full suite (after this file's mutant, dogfood and Deviations parts were written, from the repo root, at c9be366 + this file):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1542 passed, 1 skipped in 187.84s (0:03:07)
```
Round 2's `Suite:` line (moved into this fence in round 3, item 082):
```
Suite: 1 failed, 1542 passed, 1 skipped in 187.84s (0:03:07)
```

The final run's one failure lists the same lines plus `INCOMPLETE: 125 (05 Suite line does not equal the last I2 log tests field ...)`, because the round 2 I2 log line is written right after this file (the next command); not a defect of the build.

1542 = 1533 (feb0925's I2 124 line) + 9 new ids. The one failure lists `I3 FAIL: 122, 124, 125` and `LOOP LIMIT: 122` (items sent back, expected, item 071) and `UNTRACKED CHANGE: ab4effa ...` (item 124's round 1 code-only commit, present before this round); not a defect of this build.

Mutants, round 2, after the build commit `c9be366373a6e0bd04cd1a419406a397b0ea295e` (c9be366: tests/test_conjuncts.py and this file's `### Round 2 build` part, made with commit_step.py, 0 log lines). Runner: `scripts/mutants.py` from that commit (the main checkout's copy equals it; `git diff c9be366 -- scripts/mutants.py` is empty). It makes its own detached worktree in a TemporaryDirectory under `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs` and its own pyc prefix per run (its `ENV True` lines). Rows file `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/rows.json`: round 1's 128 rows (`i2-125-r1-k0ucb229/rows.json`, copied unchanged) plus I3's p01-p08 (copied unchanged from I3's `i3-125-r1-ncrn60eu/rows.json`, read only; its first 128 rows equal round 1's, asserted), 136 rows; the build script asserted each anchor occurs once in scripts/conjuncts.py at c9be366. The table is made from the runner output by `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/mktable.py` (verdict and FAILED lines; with more than 3 ids, the count and the first two; `|` in a Mutation cell written `\|`); its first three cells for rows 1-128 equal round 1's table (script compare: 0 differ). Run 03:26:01-03:29:46 UTC, exit 0. The env line for my own commands:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/pyc-ywrccw79 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/pyc-ywrccw79
```
Command: `python3 scripts/mutants.py --ref c9be366373a6e0bd04cd1a419406a397b0ea295e --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/rows.json --paths tests/test_conjuncts.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs` (exit 0).

Mutant base: 63 ids at c9be366373a6
Mutant rows: 136

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | `state != "out"` -> `==` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+7.1:to-match | c02 | EQUIV_RE `.fullmatch` -> `.match` | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | EQUIV_RE `.fullmatch` -> `.search` (= mh2) | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/call@+8.1:drop | c04 | first cell `.strip()` dropped | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+8.2:lstrip | c05 | `line.startswith("\|")` -> `line.lstrip().startswith("\|")` | KILLED | test_k13_indented_row_does_not_cover |
| coverage/call@+9.1:to-match | c06 | KEY_RE `.fullmatch` -> `.match` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c07 | KEY_RE `.fullmatch` -> `.search` (= mh5) | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c08 | `or` -> `and` | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.1:drop | c09 | operand `not k` dropped | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/not@+10.1:drop | c10 | `not k` -> `k` | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.2:drop | c11 | operand `k[1] != func_name` dropped (= mh6) | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c12 | `!=` -> `==` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+10.1:lt | c13 | `!=` -> `<` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c14 | `!=` -> `>` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c15 | `in` -> `not in` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+14.1:in | c16 | `not in` -> `in` | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| coverage/cmp@+16.1:in | c17 | `not in` -> `in` | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/np@EQUIV_RE.1:hand | c18 | EQUIV_RE reason `(.*\S.*)` -> `(.*)` (= mh3) | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@+8.1:drop | c19 | lookbehind `(?<!\\)` dropped | SURVIVED | none |
| coverage/re@+8.2:drop | c20 | lookbehind body `\\` dropped | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@+8.3:drop | c21 | `\\|` dropped | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.1:drop | r01 | KEY_RE `([A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.2:drop | r02 | KEY_RE `[A-Za-z_]` drop | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | KEY_RE `[A-Za-z_]` widen | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.3:widen | r05 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.3:plus | r06 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | KEY_RE `/` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.5:drop | r09 | KEY_RE `(opnd\|and\|or\|not\|cmp\|call\|re\|np)` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.6:drop | r10 | KEY_RE `opnd` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.7:drop | r11 | KEY_RE `opnd` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.8:drop | r12 | KEY_RE `and` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.9:drop | r13 | KEY_RE `and` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.10:drop | r14 | KEY_RE `or` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.11:drop | r15 | KEY_RE `or` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.12:drop | r16 | KEY_RE `not` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.13:drop | r17 | KEY_RE `not` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.14:drop | r18 | KEY_RE `cmp` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.15:drop | r19 | KEY_RE `cmp` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.16:drop | r20 | KEY_RE `call` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.17:drop | r21 | KEY_RE `call` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.18:drop | r22 | KEY_RE `re` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.19:drop | r23 | KEY_RE `re` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.20:drop | r24 | KEY_RE `np` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.21:drop | r25 | KEY_RE `np` drop | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.24:drop | r26 | KEY_RE `@` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.25:drop | r27 | KEY_RE `(\+[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:drop | r28 | KEY_RE `\+[0-9]+` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.27:drop | r29 | KEY_RE `\+` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:drop | r30 | KEY_RE `[0-9]+` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:widen | r31 | KEY_RE `[0-9]+` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.28:star | r32 | KEY_RE `[0-9]+` star | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.28:opt | r33 | KEY_RE `[0-9]+` opt | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord, test_k7_unlisted_key_is_unknown |
| coverage/re@KEY_RE.29:drop | r34 | KEY_RE `[A-Za-z_][A-Za-z0-9_]*` drop | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.30:drop | r35 | KEY_RE `[A-Za-z_]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.30:widen | r36 | KEY_RE `[A-Za-z_]` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.31:drop | r37 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.31:widen | r38 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.31:plus | r39 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.31:opt | r40 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.32:drop | r41 | KEY_RE `\.` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.33:drop | r42 | KEY_RE `[1-9]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.33:widen | r43 | KEY_RE `[1-9]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.34:drop | r44 | KEY_RE `[0-9]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.34:widen | r45 | KEY_RE `[0-9]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.34:plus | r46 | KEY_RE `[0-9]*` plus | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.34:opt | r47 | KEY_RE `[0-9]*` opt | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.35:drop | r48 | KEY_RE `:` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.36:drop | r49 | KEY_RE `[a-z]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.36:widen | r50 | KEY_RE `[a-z]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.37:drop | r51 | KEY_RE `[a-z-]*` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.37:widen | r52 | KEY_RE `[a-z-]*` widen | KILLED | 5 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.37:plus | r53 | KEY_RE `[a-z-]*` plus | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.37:opt | r54 | KEY_RE `[a-z-]*` opt | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ho1 | ho1 | other-call `covered.add(key)` -> `pass` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs1 | hs1 | subscript/int `_md_lines(text)[0]` -> `[1]` | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs2 | hs2 | subscript/int `m[1]` -> `m[0]` | KILLED | test_k20_equivalent_reason_naming_another_key_covers, test_k4_equivalent_line_covers |
| hs3 | hs3 | subscript/int first cell `[1]` -> `[2]` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs4 | hs4 | subscript/int `k[1]` -> `k[2]` | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ma1 | ma1 | lookup walks nested defs | KILLED | test_e3b_nested_def_is_not_top_level |
| ma2 | ma2 | ambiguous `> 1` -> `> 2` | KILLED | test_e4_ambiguous |
| ma3 | ma3 | SyntaxError not caught | KILLED | test_e10_nul_byte_syntax_line_na, test_e2_syntax_error |
| ma4 | ma4 | decode detail -> class name | KILLED | test_e1b_not_utf8, test_k9_md_not_utf8 |
| mb1 | mb1 | window `<= B` -> `< B` | KILLED | test_w1_window_lines_13_14 |
| mb2 | mb2 | window `>= A` -> `> A` | KILLED | test_w1_window_lines_13_14 |
| mb3 | mb3 | empty-window check removed | KILLED | test_e5_empty_window[1-6], test_e5_empty_window[12-12], test_e9_no_key_and_no_lines_is_empty_window |
| mb4 | mb4 | A <= B check removed | KILLED | test_e7_bad_lines[9-3] |
| mb5 | mb5 | body walk over the whole FunctionDef (decorators, defaults) | KILLED | test_h1_decorators_and_defaults_are_not_body, test_k15_one_letter_function |
| mc1 | mc1 | no opnd keys | KILLED | 33 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc2 | mc2 | no and/or swap keys | KILLED | 32 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc3 | mc3 | no not keys | KILLED | 31 ids, first test_cli_smoke, test_h1_decorators_and_defaults_are_not_body |
| mc4 | mc4 | strip zero-argument check removed | KILLED | test_p2_other_kinds |
| mc5 | mc5 | conversion one-positional check removed | KILLED | test_p2_other_kinds |
| mc6 | mc6 | regex-method ops include the current one | KILLED | 37 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc7 | mc7 | startswith/endswith ops swapped | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc8 | mc8 | T1 str-Constant guard removed | KILLED | test_p2_other_kinds |
| mc9 | mc9 | T1 `<` and `>` op pairs swapped | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc10 | mc10 | one cmp item per Compare | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc11 | mc11 | bool counted as int-constant | KILLED | test_p2_other_kinds |
| mc12 | mc12 | NOT LISTED printed only when n > 0 | KILLED | 40 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| md1 | md1 | multiple-assignment check removed | KILLED | test_p3_np_cases |
| md2 | md2 | d1 (re.compile) flags check off | KILLED | test_p3_np_cases |
| md3 | md3 | `split` missing from the d2 set | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md4 | md4 | d2 positional limit off by one | KILLED | 36 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md5 | md5 | d2 non-literal arg parsed | KILLED | 34 ids, first test_cli_smoke, test_e6_no_source_segment |
| me1 | me1 | literal runs split per char | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me2 | me2 | QC includes the current quantifier | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me3 | me3 | widen removed | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me4 | me4 | np pattern still emits atoms | KILLED | 34 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me5 | me5 | lookbehind contents not listed | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me6 | me6 | branch drop removed | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me7 | me7 | lazy quantifier accepted | KILLED | test_p3_np_cases |
| mf1 | mf1 | KEY_RE ord `[1-9][0-9]*` -> `[0-9]+` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| mf2 | mf2 | C3 kind tie-break removed | SURVIVED | none |
| mf3 | mf3 | `-end` tie-breaks removed | KILLED | 31 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf4 | mf4 | ord counted per kind over the function, not per loc | KILLED | 33 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf5 | mf5 | atom sort `-length` -> `length` | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mf6 | mf6 | C1 prefix dropped | KILLED | 43 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mg1 | mg1 | C2 collapse removed | KILLED | test_g1_multiline_segment_is_one_line |
| mg2 | mg2 | None-segment check removed | KILLED | test_e6_no_source_segment |
| mg3 | mg3 | keys printed before an ERROR | KILLED | 43 ids, first test_cli_smoke, test_e8_missing_md |
| mh1 | mh1 | fence state ignored | KILLED | test_k3_row_inside_a_fence |
| mh4 | mh4 | UNKNOWN not reported (other-call `unknown.append`) | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh7 | mh7 | other-prefix key covers by suffix | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| mh8 | mh8 | only the first --check md read | KILLED | test_k10_two_mds_are_pooled |
| mh9 | mh9 | exit 1 on `m > 0` only | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh10 | mh10 | unreadable md read as empty | KILLED | test_e8_missing_md, test_k9_md_not_utf8 |
| p01 | p01 | `if not pairs:` -> `if not pairs and window is not None:` (I3 probe, F-2) | KILLED | test_e9_no_key_and_no_lines_is_empty_window |
| p02 | p02 | no-window bounds `(func.lineno, func.end_lineno)` -> `(0, 0)` (I3 probe, F-2) | KILLED | test_e9_no_key_and_no_lines_is_empty_window |
| p03 | p03 | `except (SyntaxError, ValueError)` -> `except SyntaxError` (I3 probe, F-3) | KILLED | test_e10b_value_error_syntax_line_na |
| p04 | p04 | syntax line `'n/a' if line is None else line` -> `line` (I3 probe, F-3) | KILLED | test_e10_nul_byte_syntax_line_na, test_e10b_value_error_syntax_line_na |
| p05 | p05 | starred argument no longer a flags argument (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[starred] |
| p06 | p06 | `**` keyword no longer a flags argument (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[kwargs] |
| p07 | p07 | `}` and `]` outside a class no longer np (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[brace], test_p4_flags_args_and_np_constructs[bracket] |
| p08 | p08 | empty last branch construct `end` -> `` (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[end] |

Runner output, whole:
```
REF c9be366373a6e0bd04cd1a419406a397b0ea295e = c9be366373a6e0bd04cd1a419406a397b0ea295e
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == c9be366373a6:pyproject.toml
FILE scripts/conjuncts.py sha256 d7eaac6ad3c6d8e2b7be73bd20936eb601061d0ffabb9b8405e413a86195adf4 == c9be366373a6:scripts/conjuncts.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == c9be366373a6:tests/conftest.py
FILE tests/test_conjuncts.py sha256 942129b2d77324a788e6ef4e574611f9c71b0d59d6acb7328c22833198e754ed == c9be366373a6:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-base-hb74cedo
BASE exit 0 | 63 ids | c9be366373a6 | 63 passed, 0 skipped
c01 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-0-5jbpg9zl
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c02 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-1-8uz4wjic
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c03 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-2-pe59z_vj
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c04 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-3-siwqz3tm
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c05 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-4-y26f7u27
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c06 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-5-n1hhlmgf
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c07 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-6-zw_jff7t
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c08 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-7-otb6lr0j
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c09 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-8-utlb8yvk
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c10 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-9-bvc63qfe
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c11 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-10-4em9reog
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c12 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-11-2tocc237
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c13 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-12-chca_qhs
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c14 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-13-tt3q60ft
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c15 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-14-5_dp_yo1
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c16 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-15-gdpzmtal
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c17 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-16-7c38ardo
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c18 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-17-immu8u2b
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c19 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-18-c7w46485
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c20 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-19-kgga0c7z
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c21 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-20-3al72bxs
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r01 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-21-11k8mfjl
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r02 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-22-l1vzbue_
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r03 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-23-d8ebnvj3
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r04 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-24-0p45klsn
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r05 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-25-tkc9lxzj
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r06 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-26-bqw7eqkq
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r07 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-27-33r1wepo
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r08 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-28-0p7sukf5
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r09 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-29-pqw0psyx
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r10 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-30-65i0ymk0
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r11 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-31-ueec_xjg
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r12 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-32-g292l89p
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r13 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-33-b0r7wcss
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r14 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-34-80j5b_so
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r15 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-35-6vtrvrs8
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r16 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-36-x_bedkag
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r17 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-37-zwspcv_j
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r18 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-38-gwi1bvtk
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r19 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-39-2bz79utg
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r20 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-40-fl7ocoyj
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r21 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-41-lqn_se8m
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r22 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-42-hgiuhvm8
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r23 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-43-59ciumq6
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r24 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-44-3mn4k2b7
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r25 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-45-30hct4tz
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r26 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-46-fv4wjmag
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r27 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-47-i3l55dol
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r28 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-48-_5u96owb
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r29 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-49-2j2wuiaz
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r30 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-50-2pyg8239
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r31 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-51-gvcora8s
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r32 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-52-965_k56x
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r33 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-53-slc74a21
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r34 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-54-cokar32u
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r35 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-55-e4v8npw3
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r36 KILLED | 4 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-56-h_ku68gs
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r37 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-57-pjn7x2z4
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r38 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-58-7gmyrujc
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r39 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-59-qfa32spi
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r40 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-60-3xera1a1
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r41 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-61-o2jftxjt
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r42 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-62-nss535pc
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r43 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-63-xigo47lf
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r44 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-64-v8z69hvd
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r45 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-65-jc_516cc
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r46 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-66-91gfbpb5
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r47 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-67-_4f9d_jw
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r48 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-68-8qt73ve1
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r49 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-69-mr3p47a0
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r50 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-70-2tcbjas1
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r51 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-71-phzr0f07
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r52 KILLED | 5 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-72-bh4yassu
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r53 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-73-a97yhjjm
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r54 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-74-syph333n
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ho1 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-75-u_e48ku8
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs1 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-76-e3bevc2_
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs2 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-77-ziwu9e3m
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs3 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-78-k4x88_o6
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs4 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-79-svrptg_4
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-80-6_hznhco
    FAILED tests.test_conjuncts::test_e3b_nested_def_is_not_top_level
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-81-cgp33vv9
    FAILED tests.test_conjuncts::test_e4_ambiguous
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma3 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-82-96jygf7k
    FAILED tests.test_conjuncts::test_e10_nul_byte_syntax_line_na
    FAILED tests.test_conjuncts::test_e2_syntax_error
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma4 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-83-8jrvfxct
    FAILED tests.test_conjuncts::test_e1b_not_utf8
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-84-w7cy0r8g
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-85-dovk0hjx
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb3 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-86-ev927tmk
    FAILED tests.test_conjuncts::test_e5_empty_window[1-6]
    FAILED tests.test_conjuncts::test_e5_empty_window[12-12]
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-87-36zipdsx
    FAILED tests.test_conjuncts::test_e7_bad_lines[9-3]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb5 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-88-kv3ezkqj
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k15_one_letter_function
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc1 KILLED | 33 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-89-2_4bib77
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
mc2 KILLED | 32 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-90-7w19n4im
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc3 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-91-qoxt8m_0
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-92-87pjdsn9
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc5 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-93-59c8d2ap
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc6 KILLED | 37 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-94-vwi7exog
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc7 KILLED | 32 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-95-xzg40se2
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
mc8 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-96-z9npoa53
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc9 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-97-fgttkse3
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc10 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-98-o819le4z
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc11 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-99-kk2rb5w_
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc12 KILLED | 40 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-100-xn4vj8b3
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-101-wijnw0ur
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-102-1guqrzji
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md3 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-103-588dmh1a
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md4 KILLED | 36 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-104-48v36kco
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md5 KILLED | 34 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-105-4g12ns6h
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
me1 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-106-2gj2uwmh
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
me2 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-107-tjz44985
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
me3 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-108-et87iiet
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
me4 KILLED | 34 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-109-eo9n1na7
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me5 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-110-6c901vp7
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
me6 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-111-r9ro_gou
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
me7 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-112-1r0nwrpd
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-113-s0eaqv86
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf2 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-114-ml37r3oa
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf3 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-115-fq8yophi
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf4 KILLED | 33 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-116-svy7vulv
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
mf5 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-117-ehg57vux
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
mf6 KILLED | 43 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-118-qi5_fi8y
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-119-81db21cv
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-120-jcb3watc
    FAILED tests.test_conjuncts::test_e6_no_source_segment
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg3 KILLED | 43 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-121-3qrm6eq0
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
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
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-122-89inxdh5
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh4 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-123-i5g185zo
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh7 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-124-e8kkdg8_
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh8 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-125-8bvlnblb
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh9 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-126-mg8pfwwf
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh10 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-127-eezs3y9m
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p01 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-128-wuvlddq8
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p02 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-129-jzrofamq
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p03 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-130-6pkyom4q
    FAILED tests.test_conjuncts::test_e10b_value_error_syntax_line_na
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p04 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-131-gu4lv5co
    FAILED tests.test_conjuncts::test_e10_nul_byte_syntax_line_na
    FAILED tests.test_conjuncts::test_e10b_value_error_syntax_line_na
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p05 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-132-4xdmr3cs
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p06 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-133-sxjeuy1f
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p07 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-134-m5dq_cmq
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p08 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r2-frdgt72q/runs/tmpka38xzq5/pyc-135-yl45az5y
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ROWS 136
```

Round 2 result: 131 KILLED, 5 SURVIVED of 136 (counted from the runner lines). Against round 1, the only outcome change in rows 1-128 is r05 SURVIVED -> KILLED (test_k20); p01-p08 are all KILLED (p01, p02 by test_e9; p03 by test_e10b; p04 by test_e10 and test_e10b; p05-p08 by test_p4 cases). The 5 survivors are c02, c19, r02, r03 and mf2, the round 1 equivalence claims I3 confirmed (06 r1: 40000-line differential fuzz of `coverage` for c02, c19, r02, r03, 0 differences; mf2 by whole output over 323 functions on 3.13 and 3.11). Their round 1 `equivalent:` lines stay (c02 = `coverage/call@+7.1:to-match`, c19 = `coverage/re@+8.1:drop`, r02 = `coverage/re@KEY_RE.2:drop`, r03 = `coverage/re@KEY_RE.2:widen`); mf2 is a hand id, its reason stays in round 1's survivor list. No row stays equivalent among p01-p08 (p03 was measured equivalent for an unpatched NUL byte on 3.11/3.13; e10b reaches the ValueError branch, Deviations round 2).


Compound checks target `scripts/conjuncts.py::coverage` (S-I2), round 2, at c9be366 (scripts/conjuncts.py unchanged since e0cc72c, so the listing equals round 1's; `diff` printed nothing). Listing, whole:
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
`--check` on this file, whole (run after the mutant table above was written; exit 0 as S-I2 requires):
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

## Test output (round 3, pasted)

### Round 3 build
Send-back #2: logs/audit/2026-11-30-125.md (A1 FAIL: F-A error, F-B gap, q1 information) and work/125/04-build-plan.md `## Round 2` (I1, FIT WITH CHANGES, R2-1 to R2-3). Branch daily-fixes/2026-11-29, HEAD at round 3 start `390679d0b5df68e188613f91d3a3c7c4e2713fca` (390679d, the I1 round 2 log commit). Changed outside work/ and logs/: scripts/conjuncts.py and tests/test_conjuncts.py only, the 2 files 04 round 2 plans. Order (orchestrator, 04 round 2 "Commit order"): code, tests and this `### Round 3 build` part in one commit with `scripts/commit_step.py` (0 log lines); then `scripts/mutants.py --ref <that sha>`; then the runner output, the `Mutant rows:` table, the dogfood outputs and the log line in a later commit.

File listing (i2-builder step 4, items 123/128), run from the repo root before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/conjuncts.py
 M tests/test_conjuncts.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
2
$ git diff --stat
 scripts/conjuncts.py    | 32 +++++++++++++++---
 tests/test_conjuncts.py | 88 ++++++++++++++++++++++++++++++++++++++++++++++++-
 2 files changed, 114 insertions(+), 6 deletions(-)
```
2 files changed (0 new, 2 changed), both made by this round; no listed path from another item.

Changes:
- scripts/conjuncts.py (R2-1, rule c7): `KEY_RE` kind group is `(opnd|and|or|not|cmp|call|re|np|test)` (`test` last, 04 research 6); `KINDS` gains `"test"` (C3 rank); new `_tests(node)` (If/While/IfExp/Assert `test`, `comprehension.ifs`, `match_case.guard` when not None, else `[]`) and `_keyed(t)` (BoolOp, Compare, `UnaryOp(Not)`, or a Call with `_call_ops(t) is not None`); in `body_items`, before the `continue`, `items += [(t, "test", ("negate",)) for t in _tests(node) if not _keyed(t) and _in(t, window)]`. Docstring: rule c gets c7 with the "already keyed" sentence, rule f's rank list gets `test`. No other code changed (R2-2 and R2-3 are tests only).
- tests/test_conjuncts.py (63 -> 71 ids): `test_bt_every_test_source` (BT, 04's text exact), `test_nt_keyed_tests_get_no_test_key` (NT), `test_w2_window_applies_to_the_test_node` (w2), `test_k21_test_keys_are_key_shapes` (both legs), `test_k23_duplicate_unknown_is_reported_once[one-md|two-mds]` (R2-2), `test_q1_starred_conversion_is_an_other_call` (R2-3), the r-a2 assertion inside `test_replay_ra_122_parts_have_keys` (the 21-pair assert unchanged), and I2's `test_c7b_second_comprehension_if_and_unary_test` (see Deviations, round 3). The module docstring names the round 3 tests.

Measured outputs (each equals 04 round 2's hand-derived text; the tests above assert the texts, these runs are information):
- BT exit 0 with the 8 `bt/test@...:negate` lines, `NOT LISTED other-call 1`, `subscript 1`, `binop 0`, `augassign 0`, `int-constant 1`, `CONJUNCTS 8`; w2 (`--lines 6-8`) `CONJUNCTS 2`; NT `CONJUNCTS 3`.
- Frozen 122 function: the `/test@` lines are exactly `mutant_rows_problems/test@+20.1:negate bad`, `.../test@+34.1:negate table`, `.../test@+46.1:negate twice`; `CONJUNCTS 153` (round 2: 150; +3 = 04's 3 dated tests).

Pre-probe (scratch copy `<scratch r3>/pre` = scripts/, tests/ and pyproject.toml copied from the checkout, `test_rule_text_pins` deselected because the copy has no templates/ or .claude/; information only, the evidence is the runner run at the build commit). All 161 rows of the round 3 rows file were applied one at a time by `<scratch r3>/preprobe.py` (PYTHONDONTWRITEBYTECODE=1, a fresh PYTHONPYCACHEPREFIX per row). Before c7b existed, my two extra probes mt16 (`return node.ifs` -> `node.ifs[:1]`) and mt17 (`_keyed`: any `UnaryOp` counts as keyed) printed `69 passed, 1 deselected` (SURVIVED); with c7b each fails 1 test. With c7b the only rows passing were c02, c19, r02, r03 and mf2, the 5 round 2 survivors.

Checks before the build commit (repo root):
```
$ python3 -m pytest -q -p no:cacheprovider tests/test_conjuncts.py | tail -1
71 passed in 0.34s
$ python3.11 -m py_compile scripts/conjuncts.py tests/test_conjuncts.py; echo "py_compile exit $?"
py_compile exit 0
$ grep -rnE "<missing-data pattern>" ccbot/ | wc -l
38
$ grep -nE "<missing-data pattern>" scripts/conjuncts.py tests/test_conjuncts.py
scripts/conjuncts.py:58:   m + u > 0, else 0. An unreadable md is `ERROR unreadable: <md> (<detail>)`.
scripts/conjuncts.py:351:        ops += tuple(name for ch, name in QC if q is not None and ch != q)
scripts/conjuncts.py:466:    return out, 1 if missing or unknown else 0
$ grep -n "TODO\|FIXME\|XXX" scripts/conjuncts.py tests/test_conjuncts.py
```
Missing-data grep: ccbot/ 38 hits, as in rounds 1 and 2, none new (no ccbot/ change). The 3 conjuncts.py hits are round 1's (L54, L329, L444 then), moved by the 22 new lines, unchanged and explained in round 1's part above; no new hit. `node.guard is not None` in `_tests` does not match the pattern; it is not a default either: a None guard means "no guard" in the AST grammar (04 research 5) and gives no key (pinned by BT's `case _:`; probe mt7 crashes on it). 014 patterns: no dataclass; no new `<`/`>` test.

Connectivity (round 3): `_tests` and `_keyed` are called only by `body_items`; the new `test` items go through `keys` (sort by `KINDS.index`, which now holds `test`) and `render` like every body item; `--check` accepts `test` keys because KEY_RE has the kind (k21). Every branch of `_tests` ends in a list (the `[]` fallback covers every other node, and a None guard). No new file, TODO or unused name.

`python3 scripts/check_pipeline.py` before the build commit (exit 1): `122: I3 FAIL`, `125: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))`, `I3 FAIL: 122`, `A1 FAIL: 125`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, `UNTRACKED CHANGE: ab4effa ...` (item 124's round 1 commit), `INCOMPLETE: none`, every other summary line `none`. `A1 FAIL: 125` names this item, sent back (item 071), not a defect of this build.

Full suite before the build commit (repo root, python3 3.13.18):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1550 passed, 1 skipped in 187.30s (0:03:07)
```
1550 = 1542 (round 2) + 8 new ids (bt, nt, w2, k21, k23 x2, c7b, q1). The one failure lists the check_pipeline lines above (`I3 FAIL: 122`, `A1 FAIL: 125`, `LOOP LIMIT: 122`, `UNTRACKED CHANGE: ab4effa`): items sent back (item 071) and item 124's commit, not a defect of this build.

Final full suite (after this file's mutant, dogfood and Deviations parts were written, from the repo root, at 78ee5ad + this file):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1550 passed, 1 skipped in 185.45s (0:03:05)
```
Suite: 1 failed, 1550 passed, 1 skipped in 185.45s (0:03:05)

The final run's one failure lists the same lines plus `INCOMPLETE: 125 (05 Suite line does not equal the last I2 log tests field ...)`, because the round 3 I2 log line is written right after this file (the next command); not a defect of the build.

Step-8 real runs at round 3 (information; check_pipeline.py L1372-L1389 is the same text as at c9be366, `diff` printed nothing):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py incomplete --lines 1372-1389
incomplete/cmp@+183.1:gt int(item_dir.name) >= MUTANT_ROWS_FROM
incomplete/cmp@+183.1:lt int(item_dir.name) >= MUTANT_ROWS_FROM
incomplete/call@+183.1:drop int(item_dir.name)
incomplete/not@+186.1:drop not path.exists()
incomplete/test@+189.1:negate why
incomplete/test@+193.1:negate problems
incomplete/cmp@+195.1:is-not seen is False
incomplete/test@+197.1:negate unsure(step)
incomplete/and@+200.1:swap seen is None and sha7
incomplete/opnd@+200.1:drop seen is None
incomplete/cmp@+200.1:is-not seen is None
incomplete/opnd@+200.2:drop sha7
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 2
NOT LISTED augassign 2
NOT LISTED int-constant 0
CONJUNCTS 12
```
`python3 scripts/conjuncts.py scripts/check_pipeline.py mutant_rows_problems` exits 0 with `CONJUNCTS 153`, and its whole output equals the frozen copy's (`diff` printed nothing, `SAME_AS_FROZEN`). r-b: `--check tests/conjuncts_fixture_122_05.md` on the frozen copy prints `CHECK 0 of 153 listed covered, 153 missing, 0 unknown`, exit 1 (round 2: 150).

Mutants, round 3, after the build commit `78ee5adf812ecb1d26f4ef8c0f312c9ab6407e34` (78ee5ad: scripts/conjuncts.py, tests/test_conjuncts.py and this file's `### Round 3 build` part, made with commit_step.py, 0 log lines). Runner: `scripts/mutants.py` from that commit (`git diff 78ee5ad -- scripts/mutants.py` is empty). It makes its own detached worktree in a TemporaryDirectory under `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs` and its own pyc prefix per run (its `ENV True` lines, RI-015). Rows file `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/rows.json` and cell file `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/rows_meta.json`, written by `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/gen_rows.py` (round 1's I2 generator, copied read-only and extended: KEY_RE anchor with `|test`, row c22 for the new body key, I3's p01-p08 as in round 2, and the round 3 rows mt1-mt19, mt12b, a1-dup-unknown, q1). It asserts that each anchor occurs exactly once, and builds each KEY_RE row by editing the pattern at the atom offsets the tokenizer gives, so the KEY_RE rows follow the renumbered keys (`.22`/`.23` are the new `test` atoms, the old `.22`-`.35` are `.24`-`.37`). Every round 2 row is re-run here at the new sha, not only the new and renamed ones. Selection: tests/test_conjuncts.py only (`--paths`). The table's Outcome and Failed cells are copied by `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/mktable.py` (round 2's, copied read-only) from the runner lines below.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/pyc-po4v3yf4 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/pyc-po4v3yf4
```
Command: `python3 scripts/mutants.py --ref 78ee5adf812ecb1d26f4ef8c0f312c9ab6407e34 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/rows.json --paths tests/test_conjuncts.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs` (exit 0; 04:11:34 to 04:16:09 UTC).

Mutant base: 71 ids at 78ee5adf812e
Mutant rows: 161

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | `state != "out"` -> `==` | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+7.1:to-match | c02 | EQUIV_RE `.fullmatch` -> `.match` | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | EQUIV_RE `.fullmatch` -> `.search` (= mh2) | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/call@+8.1:drop | c04 | first cell `.strip()` dropped | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+8.2:lstrip | c05 | `line.startswith("\|")` -> `line.lstrip().startswith("\|")` | KILLED | test_k13_indented_row_does_not_cover |
| coverage/call@+9.1:to-match | c06 | KEY_RE `.fullmatch` -> `.match` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c07 | KEY_RE `.fullmatch` -> `.search` (= mh5) | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c08 | `or` -> `and` | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.1:drop | c09 | operand `not k` dropped | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/not@+10.1:drop | c10 | `not k` -> `k` | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.2:drop | c11 | operand `k[1] != func_name` dropped (= mh6) | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c12 | `!=` -> `==` | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+10.1:lt | c13 | `!=` -> `<` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c14 | `!=` -> `>` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c15 | `in` -> `not in` | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+14.1:in | c16 | `not in` -> `in` | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| coverage/cmp@+16.1:in | c17 | `not in` -> `in` | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/test@+8.1:negate | c22 | IfExp test `m` -> `not m` | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/np@EQUIV_RE.1:hand | c18 | EQUIV_RE reason `(.*\S.*)` -> `(.*)` (= mh3) | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@+8.1:drop | c19 | lookbehind `(?<!\\)` dropped | SURVIVED | none |
| coverage/re@+8.2:drop | c20 | lookbehind body `\\` dropped | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@+8.3:drop | c21 | `\\|` dropped | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.1:drop | r01 | KEY_RE `([A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.2:drop | r02 | KEY_RE `[A-Za-z_]` drop | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | KEY_RE `[A-Za-z_]` widen | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.3:widen | r05 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.3:plus | r06 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | KEY_RE `/` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.5:drop | r09 | KEY_RE `(opnd\|and\|or\|not\|cmp\|call\|re\|np\|test)` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.6:drop | r10 | KEY_RE `opnd` drop | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.7:drop | r11 | KEY_RE `opnd` drop | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.8:drop | r12 | KEY_RE `and` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.9:drop | r13 | KEY_RE `and` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.10:drop | r14 | KEY_RE `or` drop | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.11:drop | r15 | KEY_RE `or` drop | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.12:drop | r16 | KEY_RE `not` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.13:drop | r17 | KEY_RE `not` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.14:drop | r18 | KEY_RE `cmp` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.15:drop | r19 | KEY_RE `cmp` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.16:drop | r20 | KEY_RE `call` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.17:drop | r21 | KEY_RE `call` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.18:drop | r22 | KEY_RE `re` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.19:drop | r23 | KEY_RE `re` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.20:drop | r24 | KEY_RE `np` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.21:drop | r25 | KEY_RE `np` drop | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.22:drop | r26 | KEY_RE `test` drop | KILLED | test_k21_test_keys_are_key_shapes |
| coverage/re@KEY_RE.23:drop | r27 | KEY_RE `test` drop | KILLED | test_k21_test_keys_are_key_shapes |
| coverage/re@KEY_RE.24:drop | r28 | KEY_RE `@` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.25:drop | r29 | KEY_RE `(\+[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:drop | r30 | KEY_RE `\+[0-9]+` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.27:drop | r31 | KEY_RE `\+` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:drop | r32 | KEY_RE `[0-9]+` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:widen | r33 | KEY_RE `[0-9]+` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.28:star | r34 | KEY_RE `[0-9]+` star | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.28:opt | r35 | KEY_RE `[0-9]+` opt | KILLED | 6 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.29:drop | r36 | KEY_RE `[A-Za-z_][A-Za-z0-9_]*` drop | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.30:drop | r37 | KEY_RE `[A-Za-z_]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.30:widen | r38 | KEY_RE `[A-Za-z_]` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.31:drop | r39 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.31:widen | r40 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.31:plus | r41 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.31:opt | r42 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.32:drop | r43 | KEY_RE `\.` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.33:drop | r44 | KEY_RE `[1-9]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.33:widen | r45 | KEY_RE `[1-9]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.34:drop | r46 | KEY_RE `[0-9]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.34:widen | r47 | KEY_RE `[0-9]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.34:plus | r48 | KEY_RE `[0-9]*` plus | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.34:opt | r49 | KEY_RE `[0-9]*` opt | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.35:drop | r50 | KEY_RE `:` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.36:drop | r51 | KEY_RE `[a-z]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.36:widen | r52 | KEY_RE `[a-z]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.37:drop | r53 | KEY_RE `[a-z-]*` drop | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.37:widen | r54 | KEY_RE `[a-z-]*` widen | KILLED | 5 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.37:plus | r55 | KEY_RE `[a-z-]*` plus | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.37:opt | r56 | KEY_RE `[a-z-]*` opt | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ho1 | ho1 | other-call `covered.add(key)` -> `pass` | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs1 | hs1 | subscript/int `_md_lines(text)[0]` -> `[1]` | KILLED | 34 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs2 | hs2 | subscript/int `m[1]` -> `m[0]` | KILLED | test_k20_equivalent_reason_naming_another_key_covers, test_k4_equivalent_line_covers |
| hs3 | hs3 | subscript/int first cell `[1]` -> `[2]` | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs4 | hs4 | subscript/int `k[1]` -> `k[2]` | KILLED | 33 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ma1 | ma1 | lookup walks nested defs | KILLED | test_e3b_nested_def_is_not_top_level |
| ma2 | ma2 | ambiguous `> 1` -> `> 2` | KILLED | test_e4_ambiguous |
| ma3 | ma3 | SyntaxError not caught | KILLED | test_e10_nul_byte_syntax_line_na, test_e2_syntax_error |
| ma4 | ma4 | decode detail -> class name | KILLED | test_e1b_not_utf8, test_k9_md_not_utf8 |
| mb1 | mb1 | window `<= B` -> `< B` | KILLED | test_w1_window_lines_13_14, test_w2_window_applies_to_the_test_node |
| mb2 | mb2 | window `>= A` -> `> A` | KILLED | test_w1_window_lines_13_14, test_w2_window_applies_to_the_test_node |
| mb3 | mb3 | empty-window check removed | KILLED | 4 ids, first test_e5_empty_window[1-6], test_e5_empty_window[12-12] |
| mb4 | mb4 | A <= B check removed | KILLED | test_e7_bad_lines[9-3] |
| mb5 | mb5 | body walk over the whole FunctionDef (decorators, defaults) | KILLED | test_h1_decorators_and_defaults_are_not_body, test_k15_one_letter_function |
| mc1 | mc1 | no opnd keys | KILLED | 35 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc2 | mc2 | no and/or swap keys | KILLED | 34 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc3 | mc3 | no not keys | KILLED | 34 ids, first test_cli_smoke, test_h1_decorators_and_defaults_are_not_body |
| mc4 | mc4 | strip zero-argument check removed | KILLED | test_p2_other_kinds |
| mc5 | mc5 | conversion one-positional check removed | KILLED | test_p2_other_kinds |
| mc6 | mc6 | regex-method ops include the current one | KILLED | 39 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc7 | mc7 | startswith/endswith ops swapped | KILLED | 34 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc8 | mc8 | T1 str-Constant guard removed | KILLED | test_p2_other_kinds |
| mc9 | mc9 | T1 `<` and `>` op pairs swapped | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc10 | mc10 | one cmp item per Compare | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc11 | mc11 | bool counted as int-constant | KILLED | test_p2_other_kinds |
| mc12 | mc12 | NOT LISTED printed only when n > 0 | KILLED | 47 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| md1 | md1 | multiple-assignment check removed | KILLED | test_p3_np_cases |
| md2 | md2 | d1 (re.compile) flags check off | KILLED | test_p3_np_cases |
| md3 | md3 | `split` missing from the d2 set | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md4 | md4 | d2 positional limit off by one | KILLED | 38 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md5 | md5 | d2 non-literal arg parsed | KILLED | 36 ids, first test_cli_smoke, test_e6_no_source_segment |
| me1 | me1 | literal runs split per char | KILLED | 33 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me2 | me2 | QC includes the current quantifier | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me3 | me3 | widen removed | KILLED | 33 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me4 | me4 | np pattern still emits atoms | KILLED | 36 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me5 | me5 | lookbehind contents not listed | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me6 | me6 | branch drop removed | KILLED | 33 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me7 | me7 | lazy quantifier accepted | KILLED | test_p3_np_cases |
| mf1 | mf1 | KEY_RE ord `[1-9][0-9]*` -> `[0-9]+` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| mf2 | mf2 | C3 kind tie-break removed | SURVIVED | none |
| mf3 | mf3 | `-end` tie-breaks removed | KILLED | 33 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf4 | mf4 | ord counted per kind over the function, not per loc | KILLED | 39 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| mf5 | mf5 | atom sort `-length` -> `length` | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mf6 | mf6 | C1 prefix dropped | KILLED | 50 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| mg1 | mg1 | C2 collapse removed | KILLED | test_g1_multiline_segment_is_one_line |
| mg2 | mg2 | None-segment check removed | KILLED | test_e6_no_source_segment |
| mg3 | mg3 | keys printed before an ERROR | KILLED | 51 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| mh1 | mh1 | fence state ignored | KILLED | test_k3_row_inside_a_fence |
| mh4 | mh4 | UNKNOWN not reported (other-call `unknown.append`) | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| mh7 | mh7 | other-prefix key covers by suffix | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| mh8 | mh8 | only the first --check md read | KILLED | test_k10_two_mds_are_pooled |
| mh9 | mh9 | exit 1 on `m > 0` only | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| mh10 | mh10 | unreadable md read as empty | KILLED | test_e8_missing_md, test_k9_md_not_utf8 |
| p01 | p01 | `if not pairs:` -> `if not pairs and window is not None:` (I3 probe, F-2) | KILLED | test_e9_no_key_and_no_lines_is_empty_window, test_q1_starred_conversion_is_an_other_call |
| p02 | p02 | no-window bounds `(func.lineno, func.end_lineno)` -> `(0, 0)` (I3 probe, F-2) | KILLED | test_e9_no_key_and_no_lines_is_empty_window, test_q1_starred_conversion_is_an_other_call |
| p03 | p03 | `except (SyntaxError, ValueError)` -> `except SyntaxError` (I3 probe, F-3) | KILLED | test_e10b_value_error_syntax_line_na |
| p04 | p04 | syntax line `'n/a' if line is None else line` -> `line` (I3 probe, F-3) | KILLED | test_e10_nul_byte_syntax_line_na, test_e10b_value_error_syntax_line_na |
| p05 | p05 | starred argument no longer a flags argument (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[starred] |
| p06 | p06 | `**` keyword no longer a flags argument (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[kwargs] |
| p07 | p07 | `}` and `]` outside a class no longer np (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[brace], test_p4_flags_args_and_np_constructs[bracket] |
| p08 | p08 | empty last branch construct `end` -> `` (I3 probe, F-3) | KILLED | test_p4_flags_args_and_np_constructs[end] |
| mt1 | mt1 | If test skipped | KILLED | 4 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| mt2 | mt2 | While test skipped | KILLED | test_bt_every_test_source, test_k21_test_keys_are_key_shapes, test_w2_window_applies_to_the_test_node |
| mt3 | mt3 | comprehension `ifs` skipped | KILLED | 4 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| mt4 | mt4 | IfExp skipped | KILLED | test_bt_every_test_source, test_k21_test_keys_are_key_shapes |
| mt5 | mt5 | Assert skipped | KILLED | test_bt_every_test_source, test_k21_test_keys_are_key_shapes |
| mt6 | mt6 | match guard skipped | KILLED | test_bt_every_test_source, test_k21_test_keys_are_key_shapes |
| mt7 | mt7 | guard `is not None` check removed | KILLED | test_bt_every_test_source, test_k21_test_keys_are_key_shapes, test_w2_window_applies_to_the_test_node |
| mt8 | mt8 | `_keyed` always False | KILLED | 34 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mt9 | mt9 | Not clause removed from `_keyed` | KILLED | test_nt_keyed_tests_get_no_test_key, test_replay_ra_122_parts_have_keys |
| mt10 | mt10 | Compare clause removed from `_keyed` | KILLED | 33 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mt11 | mt11 | BoolOp clause removed from `_keyed` | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mt12 | mt12 | listed-Call clause `_call_ops(t) is not None` -> `True` | KILLED | test_bt_every_test_source, test_k21_test_keys_are_key_shapes |
| mt12b | mt12b | listed-Call clause removed from `_keyed` | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mt13 | mt13 | `_in(t, window)` check removed | KILLED | test_w2_window_applies_to_the_test_node |
| mt14 | mt14 | `test` dropped from KINDS | KILLED | 6 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| mt15 | mt15 | `\|test` removed from KEY_RE | KILLED | test_k21_test_keys_are_key_shapes |
| mt16 | mt16 | only the first comprehension `if` (I2 probe) | KILLED | test_c7b_second_comprehension_if_and_unary_test |
| mt17 | mt17 | any UnaryOp counted as keyed (I2 probe) | KILLED | test_c7b_second_comprehension_if_and_unary_test |
| mt18 | mt18 | window tested on the parent node, not the test (I2 probe) | KILLED | test_w2_window_applies_to_the_test_node |
| mt19 | mt19 | op `negate` -> `drop` (I2 probe) | KILLED | 5 ids, first test_bt_every_test_source, test_c7b_second_comprehension_if_and_unary_test |
| a1-dup-unknown | a1-dup-unknown | `elif key not in unknown:` -> `else:` (A1 probe, F-B) | KILLED | test_k23_duplicate_unknown_is_reported_once[one-md], test_k23_duplicate_unknown_is_reported_once[two-mds] |
| q1 | q1 | Starred check removed from the conversion clause (06 r2 / A1 probe q1) | KILLED | test_q1_starred_conversion_is_an_other_call |

Runner output, whole:
```
REF 78ee5adf812ecb1d26f4ef8c0f312c9ab6407e34 = 78ee5adf812ecb1d26f4ef8c0f312c9ab6407e34
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 78ee5adf812e:pyproject.toml
FILE scripts/conjuncts.py sha256 53c33127d33053d6f26b0c684068de767d6b5fe8bf5966cd1c4b4e40d2b22494 == 78ee5adf812e:scripts/conjuncts.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 78ee5adf812e:tests/conftest.py
FILE tests/test_conjuncts.py sha256 6b878db30e93471c8592d0a243dc3b09513bf406fd31ad9f44aa578fa9784cb2 == 78ee5adf812e:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-base-999e6vrr
BASE exit 0 | 71 ids | 78ee5adf812e | 71 passed, 0 skipped
c01 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-0-eig3j9_m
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
c02 SURVIVED | 0 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-1-7lryqqt5
RESTORED scripts/conjuncts.py sha256 53c33127d330
c03 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-2-dr9s6grh
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c04 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-3-388i92o_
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
c05 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-4-np7lubtn
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 53c33127d330
c06 KILLED | 3 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-5-lnth2ca3
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c07 KILLED | 3 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-6-k0w4z5tt
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c08 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-7-1kyk89k0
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
c09 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-8-mtjef6ri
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
c10 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-9-d2r82eyv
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
c11 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-10-jw5zloji
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c12 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-11-bf3l020b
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
c13 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-12-lez2x_26
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c14 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-13-buemcc2t
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c15 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-14-35gew6n0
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
c16 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-15-9f2pz30s
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
c17 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-16-zw0obmwm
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
c22 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-17-m1cd5nry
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
c18 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-18-8kd35y4_
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 53c33127d330
c19 SURVIVED | 0 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-19-53bi2x4e
RESTORED scripts/conjuncts.py sha256 53c33127d330
c20 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-20-i9dhmhe5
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
c21 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-21-i3y9rwzf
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r01 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-22-ujw6n3un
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r02 SURVIVED | 0 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-23-hxqr8k4j
RESTORED scripts/conjuncts.py sha256 53c33127d330
r03 SURVIVED | 0 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-24-7jks8mua
RESTORED scripts/conjuncts.py sha256 53c33127d330
r04 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-25-hlflwtym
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r05 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-26-vo6qwtue
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 53c33127d330
r06 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-27-myuy0bl6
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 53c33127d330
r07 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-28-1plq5txs
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 53c33127d330
r08 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-29-0x2j311l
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r09 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-30-jzzvelj0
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r10 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-31-se5eqtz5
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r11 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-32-9ry9b47y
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r12 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-33-2v2rz_vb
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r13 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-34-sd2rhwdu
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r14 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-35-m5e3onzm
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r15 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-36-v84yx3ai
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r16 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-37-zvtew8ak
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r17 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-38-m19dj7f8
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r18 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-39-z4b3uk32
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r19 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-40-f5wkxoxe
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r20 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-41-ut9fb3k2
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r21 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-42-u7nmdc18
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r22 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-43-na0af0tv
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r23 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-44-3gpd02po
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r24 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-45-3f3hpjma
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r25 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-46-zkqe121p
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r26 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-47-y0gwxgev
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
r27 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-48-iipext_m
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
r28 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-49-q45fem2i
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r29 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-50-whqdz00m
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r30 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-51-rxcs2azx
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r31 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-52-rnokbc6t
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r32 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-53-8wnylz9h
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r33 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-54-v0mjqjw8
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 53c33127d330
r34 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-55-p19taiu_
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r35 KILLED | 6 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-56-r59woijs
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r36 KILLED | 30 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-57-snaeq4bz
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r37 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-58-4_pk9620
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r38 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-59-owog26yv
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r39 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-60-su5o8nhw
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 53c33127d330
r40 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-61-lf1zgdkr
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r41 KILLED | 29 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-62-mps0hoe4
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r42 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-63-4gb_5rih
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 53c33127d330
r43 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-64-d_17obu9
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r44 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-65-axi2upp0
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r45 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-66-4b51liy8
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r46 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-67-y623ouf1
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 53c33127d330
r47 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-68-ot27jico
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 53c33127d330
r48 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-69-f6b8kc_m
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r49 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-70-e52kysmf
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 53c33127d330
r50 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-71-w_1emofd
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r51 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-72-flkv4gt6
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r52 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-73-8gvr0nnx
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
r53 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-74-5fgsag2j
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
r54 KILLED | 5 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-75-t72_u_ok
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 53c33127d330
r55 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-76-9g6qsaiq
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 53c33127d330
r56 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-77-yk4puwnw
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
ho1 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-78-s7zyh_aa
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
hs1 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-79-aa2qwvwb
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 53c33127d330
hs2 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-80-_8mt1vw8
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 53c33127d330
hs3 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-81-v3731x90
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
hs4 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-82-8h4xau1k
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
ma1 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-83-feh5yq13
    FAILED tests.test_conjuncts::test_e3b_nested_def_is_not_top_level
RESTORED scripts/conjuncts.py sha256 53c33127d330
ma2 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-84-vsu0y7xg
    FAILED tests.test_conjuncts::test_e4_ambiguous
RESTORED scripts/conjuncts.py sha256 53c33127d330
ma3 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-85-mdf263yo
    FAILED tests.test_conjuncts::test_e10_nul_byte_syntax_line_na
    FAILED tests.test_conjuncts::test_e2_syntax_error
RESTORED scripts/conjuncts.py sha256 53c33127d330
ma4 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-86-drmx2w5s
    FAILED tests.test_conjuncts::test_e1b_not_utf8
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 53c33127d330
mb1 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-87-rjve07__
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mb2 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-88-y7liy5i_
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mb3 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-89-6epx0ait
    FAILED tests.test_conjuncts::test_e5_empty_window[1-6]
    FAILED tests.test_conjuncts::test_e5_empty_window[12-12]
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
    FAILED tests.test_conjuncts::test_q1_starred_conversion_is_an_other_call
RESTORED scripts/conjuncts.py sha256 53c33127d330
mb4 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-90-4eu8gxhh
    FAILED tests.test_conjuncts::test_e7_bad_lines[9-3]
RESTORED scripts/conjuncts.py sha256 53c33127d330
mb5 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-91-3t1xidoa
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k15_one_letter_function
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc1 KILLED | 35 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-92-zeqrofx2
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc2 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-93-7l2fpqb2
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc3 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-94-t62n81t4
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc4 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-95-5lht1nvy
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc5 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-96-92gya571
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc6 KILLED | 39 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-97-y1lpbnv9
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc7 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-98-fb3w1zfs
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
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
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc8 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-99-q4qf_s35
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc9 KILLED | 32 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-100-9f85343g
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc10 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-101-y_pc3_xu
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc11 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-102-dkw9rc_z
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 53c33127d330
mc12 KILLED | 47 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-103-usjtlce3
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
md1 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-104-hhrkttby
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 53c33127d330
md2 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-105-85_muloj
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 53c33127d330
md3 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-106-0ip9n5uf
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
md4 KILLED | 38 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-107-s485sh34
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
md5 KILLED | 36 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-108-e76xab8_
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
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
RESTORED scripts/conjuncts.py sha256 53c33127d330
me1 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-109-ot_6hzr4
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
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
RESTORED scripts/conjuncts.py sha256 53c33127d330
me2 KILLED | 32 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-110-oejyz1_5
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
me3 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-111-fvxuub6a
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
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
RESTORED scripts/conjuncts.py sha256 53c33127d330
me4 KILLED | 36 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-112-ah_1k621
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
me5 KILLED | 31 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-113-fs9v9dvk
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
me6 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-114-4fh8tqk9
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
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
RESTORED scripts/conjuncts.py sha256 53c33127d330
me7 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-115-ng1ohq43
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 53c33127d330
mf1 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-116-ion8eo5l
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 53c33127d330
mf2 SURVIVED | 0 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-117-6vh3__zl
RESTORED scripts/conjuncts.py sha256 53c33127d330
mf3 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-118-g5qn5lq5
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
RESTORED scripts/conjuncts.py sha256 53c33127d330
mf4 KILLED | 39 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-119-s4jxo4j3
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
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
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mf5 KILLED | 32 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-120-hk0ixi1n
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
mf6 KILLED | 50 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-121-scpu2ex1
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mg1 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-122-maoviy4p
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
RESTORED scripts/conjuncts.py sha256 53c33127d330
mg2 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-123-v7kzo374
    FAILED tests.test_conjuncts::test_e6_no_source_segment
RESTORED scripts/conjuncts.py sha256 53c33127d330
mg3 KILLED | 51 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-124-23n_mle_
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_p2_other_kinds
    FAILED tests.test_conjuncts::test_p3_np_cases
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mh1 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-125-m6w60ric
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 53c33127d330
mh4 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-126-2_t7hojv
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
mh7 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-127-g4ok7q2f
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 53c33127d330
mh8 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-128-ds2v4ptq
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
RESTORED scripts/conjuncts.py sha256 53c33127d330
mh9 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-129-sp_bkhc2
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 53c33127d330
mh10 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-130-bcp7r0t2
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 53c33127d330
p01 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-131-oi4xdilj
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
    FAILED tests.test_conjuncts::test_q1_starred_conversion_is_an_other_call
RESTORED scripts/conjuncts.py sha256 53c33127d330
p02 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-132-wizf23zn
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
    FAILED tests.test_conjuncts::test_q1_starred_conversion_is_an_other_call
RESTORED scripts/conjuncts.py sha256 53c33127d330
p03 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-133-w2eje8ku
    FAILED tests.test_conjuncts::test_e10b_value_error_syntax_line_na
RESTORED scripts/conjuncts.py sha256 53c33127d330
p04 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-134-inip936a
    FAILED tests.test_conjuncts::test_e10_nul_byte_syntax_line_na
    FAILED tests.test_conjuncts::test_e10b_value_error_syntax_line_na
RESTORED scripts/conjuncts.py sha256 53c33127d330
p05 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-135-5ak_wqq0
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
RESTORED scripts/conjuncts.py sha256 53c33127d330
p06 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-136-psaqe3xp
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
RESTORED scripts/conjuncts.py sha256 53c33127d330
p07 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-137-08jmhv6y
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
RESTORED scripts/conjuncts.py sha256 53c33127d330
p08 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-138-eebyrgih
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt1 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-139-eyhzqjdd
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt2 KILLED | 3 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-140-qyvcwo52
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt3 KILLED | 4 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-141-dwztvapr
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt4 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-142-vqft68zs
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt5 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-143-xxkf43po
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt6 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-144-qw_hqrxz
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt7 KILLED | 3 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-145-s3ndvzn6
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt8 KILLED | 34 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-146-53hgvoz6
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt9 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-147-_lbh_9lm
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt10 KILLED | 33 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-148-oa3t3lfe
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_nt_keyed_tests_get_no_test_key
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt11 KILLED | 32 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-149-glfckq7c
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt12 KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-150-96tp7zmm
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt12b KILLED | 32 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-151-isz91gb8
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
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_p1_step2_pin
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt13 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-152-c7dbick9
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt14 KILLED | 6 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-153-iilizyms
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt15 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-154-ym8hp07f
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt16 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-155-x71nm9hp
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt17 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-156-v4re_0fb
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt18 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-157-rhjjso6p
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
mt19 KILLED | 5 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-158-qwcc165l
    FAILED tests.test_conjuncts::test_bt_every_test_source
    FAILED tests.test_conjuncts::test_c7b_second_comprehension_if_and_unary_test
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_replay_ra_122_parts_have_keys
    FAILED tests.test_conjuncts::test_w2_window_applies_to_the_test_node
RESTORED scripts/conjuncts.py sha256 53c33127d330
a1-dup-unknown KILLED | 2 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-159-l72cvo25
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
RESTORED scripts/conjuncts.py sha256 53c33127d330
q1 KILLED | 1 failed of 71 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-125-r3-kml4sipw/runs/tmp0x4yoc83/pyc-160-czg4nb_e
    FAILED tests.test_conjuncts::test_q1_starred_conversion_is_an_other_call
RESTORED scripts/conjuncts.py sha256 53c33127d330
ROWS 161
```

Round 3 result: 156 KILLED, 5 SURVIVED, 0 ERROR of 161 (`grep -c ' KILLED |'` = 156, `grep -c ' SURVIVED |'` = 5, `grep -c ' ERROR |'` = 0 on the runner output). Every round 3 row (c22, r26, r27, mt1-mt19, mt12b, a1-dup-unknown, q1) is KILLED. The 5 survivors are the 5 of round 2 (c02, c19, r02, r03, mf2). Their mutations and keys did not change in round 3, so round 1's column-0 `equivalent:` lines still apply: `coverage/call@+7.1:to-match` (c02), `coverage/re@+8.1:drop` (c19), `coverage/re@KEY_RE.2:drop` (r02) and `coverage/re@KEY_RE.2:widen` (r03), all before the `test` group, so the renumbering does not touch them. mf2 (the C3 tie-break removed) is a hand id, not a key. Round 1's reason holds with `test` in KINDS. A `test` item is never at the same position as another item, because `_keyed` drops every test that has keys of its own (BoolOp, Compare, `not`, listed Call), and a test is never a BoolOp value. So the rank can only order items that the stable sort already puts in C3 order. Measured: it survives all 71 ids.

Renamed keys in the round 1 and round 2 tables (04 round 2: "05's rows for them get the new keys"). In those two tables, the first cells `coverage/re@KEY_RE.22` to `.35` named the round 1/2 atoms. After R2-1, those key texts name other atoms (`.22` is now `test` and `.24` is now `@`), and `--check` pools every row in this file. My first `--check` run, before the rename, printed `CHECK 78 of 78 listed covered, 0 missing, 12 unknown` and exit 1. The 12 UNKNOWN keys were old `.26`/`.29`/`.32`/`.35` widen/star/plus/opt keys that the renumbering left with no atom. So in those two tables only, each first cell `coverage/re@KEY_RE.<N>:<op>` with 22 <= N <= 35 is now `.<N+2>`, by a fullmatch script over the lines before `## Test output (round 3, pasted)`. It renamed 58 cells (29 per table). Runner ids, Mutation cells, outcomes and every fenced output are unchanged, so each old row now names the key of the same atom it mutated (for example, round 2's r26 `@` drop is `KEY_RE.24:drop`). This table has one row per printed key, run at 78ee5ad with the current atoms.

NOT LISTED kinds of `coverage` (from the listing below; the same as rounds 1 and 2, since `coverage` itself did not change): other-call 7, with hand rows ho1 and mh4, KILLED; subscript 4 and int-constant 4, with hand rows hs1-hs4, KILLED; binop 0 and augassign 0: none, n is 0.

Compound checks target `scripts/conjuncts.py::coverage` (S-I2), round 3, at 78ee5ad. Listing, whole:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage; echo "list exit $?"
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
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
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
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
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 7
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
list exit 0
```
`CONJUNCTS 78`, the same as 04 round 2's hand-derived 78 (75 + `coverage/test@+8.1:negate m` + `coverage/re@KEY_RE.22:drop test` + `coverage/re@KEY_RE.23:drop test`). Against round 2's listing (`diff`), the only changes are those 3 new lines, the `KEY_RE.5` segment that gains `|test`, and `KEY_RE.22`-`.35` renamed to `.24`-`.37` with the same segments and ops.

With `--check` on this file, whole:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/125/05-build-report.md; echo "check exit $?"
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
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
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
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
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 7
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
check exit 0
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat` lists scripts/conjuncts.py, tests/test_conjuncts.py, tests/conjuncts_fixture_122.py, tests/conjuncts_fixture_122_05.md, templates/build-plan.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md; none is in TRIGGER or TRIGGER_DIRS). Round 3: `git diff --stat 390679d` lists scripts/conjuncts.py and tests/test_conjuncts.py only; not required.

## Deviations from plan
`RULES BRANCH:` prints `none`, and the orchestrator named this branch. `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` was not needed to choose a base; this build is on daily-fixes/2026-11-29 as told.

1. r-a count: 04 says "these 22 key/segment pairs". Its own list has 21 distinct pairs (10 body + 11 regex: r1, r3 x2, r4, r5, q3, q4, q5, q6, q7, q8), and 20 parts + 1 extra key for r3 is 21. The test asserts the 21 pairs 04 lists (`len(REPLAY) == 21`). This is a count error in 04's prose, not a missing key.
2. I2's extra --check tests (k11b, k13, k15-k19). C8 asks for one mutant row per printed key of `coverage`. Several KEY_RE edits survive the k1-k12 fixtures (P1 has only one- and two-letter names, one-digit locs and ords). The added tests use hand-written keys, not lister output: k11b (prefix `a`, before `fx`), k13 (indented `|` row), k15 (a one-letter function), k16 (a long name, `+10` loc, ord 10, the multi-letter Name loc `LONG_RE`), k17 (near-miss key shapes ignored), k18 (100 operands, ord 100), k19 (one-letter op is a key shape). My first hand list for k16 got C3 wrong (it put the call keys after all opnd keys). The rule puts `call@+10.1` right after `opnd@+10.1`, the same node, so I fixed the expectation by the rule. The lister was not changed.
3. A function with no key and no `--lines`: rule b names the error only for a window. This build reports `ERROR empty window: lines <def line>-<end line> in <f>` (exit 2) instead of `CONJUNCTS 0` with exit 0, per 03's Missing inputs ("never '0 conjuncts'"). Not pinned by a test.
4. Choices where 03/04 leave the text open (in the docstring, not pinned): `ERROR syntax: <file> line n/a` when the SyntaxError/ValueError has no line; `}` and `]` outside a class are np (Python reads them as literals); an empty branch at the end of a pattern names `end`; a starred argument or a `**` keyword counts as a flags argument; ords count per (kind, loc) across sources, so two inline patterns on one line give `.1` and `.2` (rule f as written), never a repeated key.
5. Python note: the docstring says "Checked on 3.11 and 3.13 only" instead of 04's "run here on 3.11 only", because python3 is 3.13 here and the suite ran on it (above).
6. `scripts/mutants.py` (item 124) is on HEAD but under rework (124 is I3 FAIL: u3/u8 survivors). The mutant run uses it as is.

Round 2 (06 r1 F-1 to F-4):
7. p03 (`except (SyntaxError, ValueError)` -> `except SyntaxError`) is outside the kill list the orchestrator gave (p04-p08), and I3 measured it equivalent for a real NUL byte on 3.11/3.13. I added test_e10b, which patches `ast.parse` to raise ValueError for the FX text only, because python3.10 (pyproject's minimum, RI-008) raises ValueError for a NUL byte, so the branch is live there. It kills p03. No code changed.
8. F-3's "one fixture each" is one parametrized test, test_p4 (5 ids: starred, kwargs, brace, bracket, end), each id one small fixture with its whole expected output. p07's `}` and `]` get one id each.
9. Round 1's `equivalent:` line for r05 is replaced in place by a bracketed note (not a column-0 `equivalent:` line), so the round 1 text still reads in order. Its survivor-list heading now says the r05 claim was withdrawn.
10. Deviations 3 and 4 above ("Not pinned by a test", "not pinned"): round 2 pins them (e9, e10, e10b, P4). The `ords count per (kind, loc)` choice was already pinned by P1 (`fx/re@+8.1` to `.3`) and P3.

Round 3 (A1 F-A, F-B and q1; 04 `## Round 2`):
11. I2's extra probes mt16 to mt19 and test c7b. These four probes of the new code are not in 04's list: mt16 (`node.ifs[:1]`), mt17 (any `UnaryOp` counts as keyed), mt18 (`_in(node, window)` instead of `_in(t, window)`) and mt19 (op `negate` -> `drop`). In the pre-probe, mt16 and mt17 survived every 04 test, because BT has one `if` per comprehension and no `UnaryOp` test. I added `test_c7b_second_comprehension_if_and_unary_test` (04 Guardrail tests: "a survivor gets ... a new test"). Its fixture is `def u(xs, a):` with `[x for x in xs if x if -x]` and `if -a:`. The expected output, derived by hand from c7, is `u/test@+1.1:negate x`, `u/test@+1.2:negate -x`, `u/test@+2.1:negate -a`, five `NOT LISTED ... 0` lines and `CONJUNCTS 3`. Both probes are KILLED at 78ee5ad. c7b is the 8th new id, after 04's 7 (bt, nt, w2, k21, k23 x2, q1).
12. Printed counts against 04 round 2's expectations. These are printed numbers, and none was adjusted:
    - Dogfood `CONJUNCTS 78` = 04's 78.
    - Frozen-122 and HEAD `mutant_rows_problems` `CONJUNCTS 153` = 150 + 3.
    - r-b `CHECK 0 of 153 listed covered, 153 missing, 0 unknown`.
    - The step-8 `incomplete()` window (L1372-L1389, text unchanged since 03's read) prints `CONJUNCTS 12`, where round 1 printed 9 (R3's Self-check 9). The 3 extra keys are all c7 keys: `incomplete/test@+189.1:negate why`, `@+193.1:negate problems` and `@+197.1:negate unsure(step)`. 04 round 2 says the step-8 numbers "also change" and are information. R3's 9 was measured under 03's rule c (before c7), so this is not a Deviation back to R3.
    - Feasibility, c7 over check_pipeline.py at HEAD (information): the lister prints 201 `/test@` keys in 46 of 68 top-level functions. Restricted to Name/Attribute/Subscript tests, the count is 147 in 43, A1's number. c7 also keys 53 other-call tests and 1 IfExp test, which A1's bare-probe did not count.
13. 05 rows for the renumbered KEY_RE keys: 58 first cells of the round 1 and round 2 tables were renamed `.N` -> `.N+2` (N 22-35). Details are under the round 3 mutant results. The 04 text "05's rows for them get the new keys" does not say which tables; I renamed the old tables' cells because `--check` pools the whole file, and with the old names it printed 12 UNKNOWN and exit 1. The round 3 table is a full re-run: all 161 rows (every round 2 row plus the new ones), more than 04's "R2 rows plus every new or renamed key row".
14. Rows file: I copied round 1's gen_rows.py and round 2's mktable.py (other I2 rounds' dirs, read only) into my own scratch dir and extended them there. Nothing was written into another agent's dir.

Recurring issues checked (logs/recurring-issues.md read first; each open or ESCALATED entry, plus the GUARDED ones this item touches):
- RI-001 (ESCALATED): w1's 25 and the step-8 window's 9 are printed by the script; the 9 equals R3's Read on identical block text. Round 3: rule c7's filter counts are measured, not typed: 3 in the frozen 122 function (r-a2), 1 in `coverage` (dogfood), 201 in 46 functions of check_pipeline.py (147 in 43 of them Name/Attribute/Subscript, A1's count); window on test nodes pinned by w2; the step-8 window is 12 (Deviation 12).
- RI-014 (OPEN): the lister has no git call (reads files only); unchanged in round 3.
- RI-016 (OPEN): the mutants ran with 124's scripts/mutants.py at the committed build sha e0cc72c. Its FILE lines show sha256 equal to the blob for every probed file, `CLEAN 0 lines`, and `BASE exit 0`. Round 3: run only at the commit holding code and 05 (78ee5ad): FILE sha256 == blob for the 4 probed files, `CLEAN 0 lines`, `BASE exit 0 | 71 ids`.
- Checked against my output as well (GUARDED ones this round touches): RI-002, RI-006, RI-008, RI-010, RI-012, RI-015, listed below.

RI-001: held (w1 25 and window 9 printed by the script; 9 equals R3's Read; round 3: c7 counts 3 / 1 / 201 printed and pinned by r-a2, the dogfood and BT/w2)
RI-002: held (every missing input is a named ERROR, an np key or MISSING; C1 cross-prefix fail-open closed, k11/k11b; mutant mh7 KILLED; round 2: the no-key no-window fail-open shape (I3 p01/p02, `CONJUNCTS 0` exit 0) is pinned by test_e9, p01/p02 KILLED; round 3: F-A's fail-open (a bare if/while test with no key and no count) closed by rule c7, BT/c7b pin every test source and both absent cases (`case _:`, empty `ifs`), mt1-mt19 KILLED)
RI-006: held (CONJUNCTS, CHECK, ROWS and BASE printed by code; table columns copied by a script from the runner output; the r-a 22 vs 21 count error found, Deviation 1; round 2: file count from the item 123/128 listing with `git exit 0` and `grep -c .` = 1, F-4; 131/5 counted from the runner lines; round 3: listing `grep -c .` = 2, 156/5/0 counted by grep on the runner output, CONJUNCTS 78/153/12 printed, none adjusted)
RI-008: held for 3.11 (py_compile exit 0; lister output identical on 3.11 and 3.13); python3.10 not installed, not run; round 2: NUL byte measured SyntaxError with lineno None on 3.11.18 and 3.13.18, the 3.10 ValueError path covered by test_e10b's patch only; round 3: py_compile 3.11 exit 0; `ast.match_case` is 3.10+, the declared minimum
RI-010: partly held (the list comes from the script and the dogfood `--check` exits as printed; running it is still a text duty, follow-up F-1; round 2: the i2 step 4 listing I skipped in round 1 is pasted (F-4); `--check` still does not read a row's outcome, so a non-equivalent SURVIVED row with an `equivalent:` line passes it (06 r1 note); round 3: the request's kinds are traced (04 round 2 Rule trace) and the `test` kind closes the "if/while test" gap A1 found)
RI-012: held (KEY_RE, EQUIV_RE and WINDOW_RE fullmatch only; k8, k12, k14 cell `(dup)`, k17 negative tests; c03/c06/c07 .search/.match mutants KILLED; round 3: KEY_RE still fullmatch only, mt15/r26/r27 KILLED by k21, k23 negative)
RI-014: not touched (no git call in the lister)
RI-015: held (each runner row line shows `ENV True <fresh prefix>`, rounds 1, 2 and 3; round 3 env line pasted above the command)
RI-016: held for all three runs (round 3 at 78ee5ad: FILE sha256 == blob for the 4 probed files, CLEAN 0 lines, BASE exit 0, 71 ids; runner FILE/CLEAN/BASE lines above; round 2 at c9be366: FILE sha256 == blob for the 4 probed files, CLEAN 0 lines, BASE exit 0, 63 ids)
RI-004/RI-005: held (every expected output was derived from the rules; my k16 slip was fixed by C3, Deviation 2)
RI-007: held (05 written after 04; round 3 after 04 `## Round 2`; I3 next)
