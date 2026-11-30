# 06 Verification - 125
Verdict: PASS (round 2; earlier rounds: FAIL r1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7

Worktrees inside it: `wt` (detached at 7caaa6c, suite and lister re-runs) and `wt2` (detached at build sha e0cc72c, probes; every probe file restored with `git checkout HEAD -- scripts/conjuncts.py`, `git status --porcelain` 0 lines after each). The mutant runner made its own worktree under the same dir. No `git stash` was run.

## Findings (round 1, sent back to I2; all closed in round 2, see `## Tests re-run (round 2)`)
- **F-1 (r05 is not equivalent).** 05 claims `coverage/re@KEY_RE.3:widen` (r05, `[A-Za-z0-9_]*` -> `.*` in group 1) is equivalent. It is not. EQUIV_RE is built from KEY_RE.pattern, so in the mutant the key group of an `equivalent:` line can run over spaces up to the last `/`. Probe (wt2, FX keys, every key a row except `fx/cmp@+1.1:le`, which gets `equivalent: fx/cmp@+1.1:le same as fx/cmp@+1.2:lt here`): build `CHECK 45 of 45 listed covered, 0 missing, 0 unknown`, exit 0; r05 mutant `MISSING fx/cmp@+1.1:le`, `CHECK 44 of 45 ...`, exit 1. A differential fuzz (40000 random lines x 3 function names, seed 125) found the same class of difference for r05 and none for c02, c19, r02, r03. Fix: a test with an `equivalent:` line whose reason names another key (the probe above), and drop the r05 `equivalent:` line from 05.
- **F-2 (Deviation 3 unpinned, fail-open shape, RI-002).** A function with no key and no `--lines` gives `ERROR empty window: lines <def>-<end> in <f>`, exit 2, but no test pins it. Mutant p01 (`if not pairs:` -> `if not pairs and window is not None:`) SURVIVES all 54 ids and then `def f(x):\n    return x\n` prints the five NOT LISTED lines and `CONJUNCTS 0` with exit 0 on 3.13 and 3.11 (output below), the "0 conjuncts" pass 03's Missing inputs forbids. p02 (bounds `(0, 0)`) survives too. Fix: a test pinning `ERROR empty window: lines 1-2 in f`, exit 2, for that fixture.
- **F-3 (Deviation 4 choices unpinned).** p05 (starred argument not a flags argument), p06 (`**` keyword not a flags argument), p07 (`}`/`]` outside a class no longer np) and p08 (`end` construct text) all survive. p05-p07 turn a fail-closed `np` key into a parsed pattern with no test noticing. Fix: one fixture line each (or one P3-style fixture) with the exact expected np line. p03/p04 (the `ValueError` and `n/a` branches) also survive; on 3.11.18 and 3.13 a NUL byte already gives SyntaxError with no lineno (`ERROR syntax: <path> line n/a`, measured), so p03 is measured equivalent here; p04 is killed by a test on the NUL-byte file pinning `line n/a`, which F-3 asks for too.
- **F-4 (05 misses the item-123/128 file listing).** i2-builder step 4 (on this branch since before e0cc72c): "Every round, paste `env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"` in 05 ... Then paste `... | grep -c .` with the number it prints; `<n>` in the log line is that number." 05 pastes the older `grep -c '^??'` / `grep -c '^ M'` commands instead, with no `git exit` line. The number is right (`git diff --stat 089fbb3 e0cc72c` lists 7 files outside work/ and logs/), but the required listing is not there. Fix: in round 2's 05, paste both commands as the rule gives them.
- I1 note (not sent back): 04's r-a says "these 22 key/segment pairs"; its own list has 21 (I re-counted: 10 body + 11 regex). I2 caught it (Deviation 1) and the test asserts 21. No other unsourced addition in 04.

## I1 audit (plan vs research)
04 follows 03's map steps 1-9, rules a-h and tables T1/T2; every 03 row is in the Rule trace (DROPPED only for hole 12 and F-1..F-4, both out of scope by 03). The additions C1-C8 are each labelled and argued: C1 (function prefix) closes a cross-function fail-open shown in 04; C2-C6 fix text 03 left open; C7 freezes the 122 inputs; C8 narrows step 7's dogfood to `coverage` with a stated reason. Extra research 1-2 carries URLs. One count error: r-a "22 pairs" is 21 (see I1 note above). Plan accepted; nothing sent back to I1.

## I2 audit (build vs plan)
File list: `git diff --stat 089fbb3 e0cc72c` lists the 7 planned files outside work/ and logs/ (scripts/conjuncts.py, tests/test_conjuncts.py, tests/conjuncts_fixture_122.py, tests/conjuncts_fixture_122_05.md, templates/build-plan.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md). No edit to check_pipeline.py.
- conjuncts.py matches rules a-h with C1-C6 line by line (read in full at e0cc72c): `find_function` top level only; `parse_window` fullmatch with A <= B; `body_items` walks `func.body` only; T1 str guard; d1/d2 with C4 reasons and D2_LIMIT; tokenizer per T2; `keys` sort with C3 rank; `render` with C2 collapse and the None-segment ERROR; `coverage` with `_md_lines`, column-0 `equivalent:` by fullmatch, other prefixes skipped. Everything is built before printing (C6).
- Test texts: FX, P1, P2, P3 in tests/test_conjuncts.py equal 04's fenced blocks byte for byte (script compare: True for each), so the pins were not copied from lister output.
- Frozen fixtures: tests/conjuncts_fixture_122.py after its `import re` line equals `git show dc2e41e:scripts/check_pipeline.py` L489-L491 + L1032-L1086 except two blank lines between the constants and the def; tests/conjuncts_fixture_122_05.md equals `git show dc2e41e:work/122/05-build-report.md` L582-L682 (`diff` empty).
- Template line and S-I2 / S-I3: word for word as 04, each present once (`test_rule_text_pins`, and `grep -c`: 1, 1).
- Connectivity: re-done; every function is reached from `run`/`main` (read), no TODO, the fixture .py is not collected and is compiled by test_safety (passed).
- Missing-data grep reasons in 05: checked; the three conjuncts.py hits are docstring text, a quantifier-present test, and the exit expression, as 05 says. No ccbot/ change.
- Deviations: 1 confirmed (21 is right). 2 accepted (hand-written keys, C8 need). 3 and 4: the behaviour is defined but unpinned (F-2, F-3). 5 accepted. 6 accepted (my run uses the same runner, BASE exit 0). The RULES BRANCH paragraph: `git branch -r --no-merged HEAD` is not needed here (orchestrator named the branch).
- Equivalence claims (05: 6 survivors): c02, c19, r02, r03 confirmed by a 40000-line differential fuzz of `coverage` (0 differences each); mf2 confirmed by comparing the build's and the mf2 mutant's whole output for every top-level function in scripts/*.py, ccbot/*.py and the 122 fixture (323 functions, 0 differ on python3 3.13 and on python3.11). r05 refuted (F-1).
- Guardrail would have caught 122's error: on the frozen 122 function, `test_replay_ra_122_parts_have_keys` finds all 21 keys for the 20 parts, and `--check` on the frozen 122/05 table exits 1 with MISSING count = CONJUNCTS n, no UNKNOWN (`test_replay_rb_122_table_is_flagged`, passed). Real HEAD runs: `mutant_rows_problems` gives `CONJUNCTS 150`, output byte-equal to the frozen copy (`cmp`: SAME_AS_FROZEN); `incomplete --lines 1372-1389` gives `CONJUNCTS 9` (L1372 and L1389 are the 122 block's first and last lines), matching 03's 9 (RI-001).
- RI-012: KEY_RE / EQUIV_RE / WINDOW_RE are fullmatch only; negative tests k8 (key in prose), k12/k17 near-miss shapes, k6 indented line exist and kill their mutants in my run.
- No rule the person follows (001) changes; no simulator or replay of the bot's rule.

## Tests re-run (output)
Full suite in `wt` (7caaa6c), python3 3.13:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1526 passed, 1 skipped in 180.53s (0:03:00)
```
The failure lists only the known lines: `I3 FAIL: 122, 124`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, `UNTRACKED CHANGE: ab4effa ...`; 125 shows `in progress (FULL: next 06)`. `tests/test_safety.py`: 9 passed (python3.11 is on PATH, so `test_every_py_compiles_on_oldest_python` ran on 3.11; python3.10 is not installed).

check_handoff (from `wt`):
```
sources count (unique URLs in 01-research.md): 7
fact-check rows: 83
totals line: 83 rows -> 73 as-is, 10 fixed, 0 removed
PASS
exit 0
```

Compound checks target `scripts/conjuncts.py::coverage`: `--check` on 05 (run in `wt` at 7caaa6c, exit 0 as required; its text equals 05's pasted output, `cmp`: SAME_AS_05):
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

Probe outputs for F-2 (wt2, `nokey.py` = `def f(x):\n    return x\n`, `nul.py` = a NUL byte in line 2):
```
== build
ERROR empty window: lines 1-2 in f
python3 exit 2
ERROR syntax: <scratch>/probe/nul.py line n/a
ERROR empty window: lines 1-2 in f
python3.11 exit 2
ERROR syntax: <scratch>/probe/nul.py line n/a
== p01+p03 applied
NOT LISTED other-call 0
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 0
python3 exit 0
ERROR syntax: <scratch>/probe/nul.py line n/a
(the same six lines and exit 0 on python3.11)
```

Mutants: my own `scripts/mutants.py` run at the build sha e0cc72c, rows = 05's 128 rows file copied unchanged plus my probes p01-p08 (rows file `rows.json` in my scratch dir), selection tests/test_conjuncts.py. Command: `python3 scripts/mutants.py --ref e0cc72cfec041f27a1c86204bce47410ca3059f4 --rows <my scratch>/rows.json --paths tests/test_conjuncts.py --scratch <my scratch>` (exit 0). RI-015 env check, before the run:
```
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/pyc-0vssr18l
```
That pyc dir was used for every probe command above; the runner sets its own fresh prefix per row (the `ENV True` part of each row line). 05's runner reported 54 ids at e0cc72cfec04 and 128 rows; mine reproduces all 122 of 05's KILLED rows and its 6 survivors. The first cell is the lister key where 05 used one, else the id.

Mutant base: 54 ids at e0cc72cfec04
Mutant rows: 136

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | as 05 row c01 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+7.1:to-match | c02 | as 05 row c02 | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | as 05 row c03 | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/call@+8.1:drop | c04 | as 05 row c04 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+8.2:lstrip | c05 | as 05 row c05 | KILLED | test_k13_indented_row_does_not_cover |
| coverage/call@+9.1:to-match | c06 | as 05 row c06 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c07 | as 05 row c07 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c08 | as 05 row c08 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.1:drop | c09 | as 05 row c09 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/not@+10.1:drop | c10 | as 05 row c10 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.2:drop | c11 | as 05 row c11 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c12 | as 05 row c12 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+10.1:lt | c13 | as 05 row c13 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c14 | as 05 row c14 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c15 | as 05 row c15 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+14.1:in | c16 | as 05 row c16 | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| coverage/cmp@+16.1:in | c17 | as 05 row c17 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/np@EQUIV_RE.1:hand | c18 | as 05 row c18 | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@+8.1:drop | c19 | as 05 row c19 | SURVIVED | none |
| coverage/re@+8.2:drop | c20 | as 05 row c20 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@+8.3:drop | c21 | as 05 row c21 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.1:drop | r01 | as 05 row r01 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.2:drop | r02 | as 05 row r02 | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | as 05 row r03 | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | as 05 row r04 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.3:widen | r05 | as 05 row r05 | SURVIVED | none |
| coverage/re@KEY_RE.3:plus | r06 | as 05 row r06 | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | as 05 row r07 | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | as 05 row r08 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.5:drop | r09 | as 05 row r09 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.6:drop | r10 | as 05 row r10 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.7:drop | r11 | as 05 row r11 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.8:drop | r12 | as 05 row r12 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.9:drop | r13 | as 05 row r13 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.10:drop | r14 | as 05 row r14 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.11:drop | r15 | as 05 row r15 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.12:drop | r16 | as 05 row r16 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.13:drop | r17 | as 05 row r17 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.14:drop | r18 | as 05 row r18 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.15:drop | r19 | as 05 row r19 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.16:drop | r20 | as 05 row r20 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.17:drop | r21 | as 05 row r21 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.18:drop | r22 | as 05 row r22 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.19:drop | r23 | as 05 row r23 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.20:drop | r24 | as 05 row r24 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.21:drop | r25 | as 05 row r25 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.22:drop | r26 | as 05 row r26 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.23:drop | r27 | as 05 row r27 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.24:drop | r28 | as 05 row r28 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.25:drop | r29 | as 05 row r29 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:drop | r30 | as 05 row r30 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:widen | r31 | as 05 row r31 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.26:star | r32 | as 05 row r32 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.26:opt | r33 | as 05 row r33 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord, test_k7_unlisted_key_is_unknown |
| coverage/re@KEY_RE.27:drop | r34 | as 05 row r34 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:drop | r35 | as 05 row r35 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.28:widen | r36 | as 05 row r36 | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.29:drop | r37 | as 05 row r37 | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.29:widen | r38 | as 05 row r38 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.29:plus | r39 | as 05 row r39 | KILLED | 26 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.29:opt | r40 | as 05 row r40 | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.30:drop | r41 | as 05 row r41 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.31:drop | r42 | as 05 row r42 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.31:widen | r43 | as 05 row r43 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.32:drop | r44 | as 05 row r44 | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.32:widen | r45 | as 05 row r45 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le] |
| coverage/re@KEY_RE.32:plus | r46 | as 05 row r46 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.32:opt | r47 | as 05 row r47 | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.33:drop | r48 | as 05 row r48 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.34:drop | r49 | as 05 row r49 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.34:widen | r50 | as 05 row r50 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.35:drop | r51 | as 05 row r51 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.35:widen | r52 | as 05 row r52 | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.35:plus | r53 | as 05 row r53 | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.35:opt | r54 | as 05 row r54 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ho1 | ho1 | as 05 row ho1 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs1 | hs1 | as 05 row hs1 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs2 | hs2 | as 05 row hs2 | KILLED | test_k4_equivalent_line_covers |
| hs3 | hs3 | as 05 row hs3 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs4 | hs4 | as 05 row hs4 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ma1 | ma1 | as 05 row ma1 | KILLED | test_e3b_nested_def_is_not_top_level |
| ma2 | ma2 | as 05 row ma2 | KILLED | test_e4_ambiguous |
| ma3 | ma3 | as 05 row ma3 | KILLED | test_e2_syntax_error |
| ma4 | ma4 | as 05 row ma4 | KILLED | test_e1b_not_utf8, test_k9_md_not_utf8 |
| mb1 | mb1 | as 05 row mb1 | KILLED | test_w1_window_lines_13_14 |
| mb2 | mb2 | as 05 row mb2 | KILLED | test_w1_window_lines_13_14 |
| mb3 | mb3 | as 05 row mb3 | KILLED | test_e5_empty_window[1-6], test_e5_empty_window[12-12] |
| mb4 | mb4 | as 05 row mb4 | KILLED | test_e7_bad_lines[9-3] |
| mb5 | mb5 | as 05 row mb5 | KILLED | test_h1_decorators_and_defaults_are_not_body, test_k15_one_letter_function |
| mc1 | mc1 | as 05 row mc1 | KILLED | 32 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc2 | mc2 | as 05 row mc2 | KILLED | 31 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc3 | mc3 | as 05 row mc3 | KILLED | 30 ids, first test_cli_smoke, test_h1_decorators_and_defaults_are_not_body |
| mc4 | mc4 | as 05 row mc4 | KILLED | test_p2_other_kinds |
| mc5 | mc5 | as 05 row mc5 | KILLED | test_p2_other_kinds |
| mc6 | mc6 | as 05 row mc6 | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc7 | mc7 | as 05 row mc7 | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc8 | mc8 | as 05 row mc8 | KILLED | test_p2_other_kinds |
| mc9 | mc9 | as 05 row mc9 | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc10 | mc10 | as 05 row mc10 | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc11 | mc11 | as 05 row mc11 | KILLED | test_p2_other_kinds |
| mc12 | mc12 | as 05 row mc12 | KILLED | 34 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| md1 | md1 | as 05 row md1 | KILLED | test_p3_np_cases |
| md2 | md2 | as 05 row md2 | KILLED | test_p3_np_cases |
| md3 | md3 | as 05 row md3 | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md4 | md4 | as 05 row md4 | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md5 | md5 | as 05 row md5 | KILLED | 33 ids, first test_cli_smoke, test_e6_no_source_segment |
| me1 | me1 | as 05 row me1 | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me2 | me2 | as 05 row me2 | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me3 | me3 | as 05 row me3 | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me4 | me4 | as 05 row me4 | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me5 | me5 | as 05 row me5 | KILLED | 28 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me6 | me6 | as 05 row me6 | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me7 | me7 | as 05 row me7 | KILLED | test_p3_np_cases |
| mf1 | mf1 | as 05 row mf1 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| mf2 | mf2 | as 05 row mf2 | SURVIVED | none |
| mf3 | mf3 | as 05 row mf3 | KILLED | 30 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf4 | mf4 | as 05 row mf4 | KILLED | 32 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf5 | mf5 | as 05 row mf5 | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mf6 | mf6 | as 05 row mf6 | KILLED | 37 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mg1 | mg1 | as 05 row mg1 | KILLED | test_g1_multiline_segment_is_one_line |
| mg2 | mg2 | as 05 row mg2 | KILLED | test_e6_no_source_segment |
| mg3 | mg3 | as 05 row mg3 | KILLED | 37 ids, first test_cli_smoke, test_e8_missing_md |
| mh1 | mh1 | as 05 row mh1 | KILLED | test_k3_row_inside_a_fence |
| mh4 | mh4 | as 05 row mh4 | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh7 | mh7 | as 05 row mh7 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| mh8 | mh8 | as 05 row mh8 | KILLED | test_k10_two_mds_are_pooled |
| mh9 | mh9 | as 05 row mh9 | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh10 | mh10 | as 05 row mh10 | KILLED | test_e8_missing_md, test_k9_md_not_utf8 |
| p01 | p01 | `if not pairs:` -> `if not pairs and window is not None:` (Deviation 3) | SURVIVED | none |
| p02 | p02 | no-window bounds `(func.lineno, func.end_lineno)` -> `(0, 0)` (Deviation 3) | SURVIVED | none |
| p03 | p03 | `except (SyntaxError, ValueError)` -> `except SyntaxError` (Deviation 4) | SURVIVED | none |
| p04 | p04 | syntax line `'n/a' if line is None else line` -> `line` (Deviation 4) | SURVIVED | none |
| p05 | p05 | starred argument no longer a flags argument (Deviation 4) | SURVIVED | none |
| p06 | p06 | `**` keyword no longer a flags argument (Deviation 4) | SURVIVED | none |
| p07 | p07 | `}` and `]` outside a class no longer np (Deviation 4) | SURVIVED | none |
| p08 | p08 | empty last branch construct `end` -> `` (Deviation 4) | SURVIVED | none |

Runner output (whole):
```
REF e0cc72cfec041f27a1c86204bce47410ca3059f4 = e0cc72cfec041f27a1c86204bce47410ca3059f4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e0cc72cfec04:pyproject.toml
FILE scripts/conjuncts.py sha256 d7eaac6ad3c6d8e2b7be73bd20936eb601061d0ffabb9b8405e413a86195adf4 == e0cc72cfec04:scripts/conjuncts.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == e0cc72cfec04:tests/conftest.py
FILE tests/test_conjuncts.py sha256 44a0ad8326850a9d0b1fed2e1fba6da8770a826ae237718cfc4d84837c3971b4 == e0cc72cfec04:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-base-501mr4un
BASE exit 0 | 54 ids | e0cc72cfec04 | 54 passed, 0 skipped
c01 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-0-jcudeuyv
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c02 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-1-qif3g1fj
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c03 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-2-s99v3pzi
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c04 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-3-u91jf5kf
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c05 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-4-v9v2z2kk
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c06 KILLED | 3 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-5-k60n_bml
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c07 KILLED | 3 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-6-i6vaze2k
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c08 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-7-_uvhd5sz
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c09 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-8-zehcb9ji
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c10 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-9-fev8t5kl
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c11 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-10-adyptvia
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c12 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-11-3jiwkv1k
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c13 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-12-j41q4_a6
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c14 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-13-1ymn84fx
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c15 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-14-kgcpsk3u
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c16 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-15-u711pcyg
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c17 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-16-rrgjrnib
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c18 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-17-vznhcwf7
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c19 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-18-cw_x5hy3
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c20 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-19-3pmgph69
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c21 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-20-o2uil57_
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r01 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-21-ne45wbo0
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r02 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-22-3838p0ur
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r03 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-23-ecqy6qly
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r04 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-24-ppibdpez
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r05 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-25-6ad2fioy
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r06 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-26-x1bova6k
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r07 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-27-dz3oor5m
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r08 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-28-mo2l51k2
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r09 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-29-yyswkckd
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r10 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-30-ualvrvht
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r11 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-31-yfxhmlc8
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r12 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-32-p3itf_3v
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r13 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-33-th6kl8v1
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r14 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-34-klckv_za
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r15 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-35-kvh782_r
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r16 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-36-9xio0zmq
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r17 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-37-dz6zi90a
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r18 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-38-sw0dw0bn
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r19 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-39-jeg6khze
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r20 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-40-400fokyt
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r21 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-41-us989_s4
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r22 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-42-3gk5vbge
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r23 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-43-m8gtatl9
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r24 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-44-6j8v9k63
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r25 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-45-csvf_re4
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r26 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-46-2ijfvnfu
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r27 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-47-1_5m6mub
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r28 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-48-fr7a770f
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r29 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-49-0ui5xyoo
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r30 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-50-u2z94pcy
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r31 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-51-msabf4jp
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r32 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-52-7iec1z2m
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r33 KILLED | 3 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-53-ce25526t
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r34 KILLED | 27 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-54-jo7sr6y6
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r35 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-55-1gcuodn2
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r36 KILLED | 4 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-56-9eczao6a
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r37 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-57-sj5uvis7
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r38 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-58-h4z5s2nm
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r39 KILLED | 26 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-59-akq3uwq7
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r40 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-60-qwxqc5uo
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r41 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-61-rpdd6kxy
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r42 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-62-fn4y2_cb
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r43 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-63-hayt1_hs
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r44 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-64-yv5cctt6
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r45 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-65-lv0gi1y5
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r46 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-66-1uuvb1x6
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r47 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-67-rkc7kshz
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r48 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-68-e7nsvke5
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r49 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-69-lir1vrw0
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r50 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-70-g873iojj
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r51 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-71-6ld10nz5
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r52 KILLED | 4 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-72-zzovewbi
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r53 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-73-cjw57xkx
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r54 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-74-af4v0dwt
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
ho1 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-75-iigerl4f
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
hs1 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-76-1u2wuycy
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
hs2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-77-se1s49hu
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs3 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-78-u0xzgldy
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
hs4 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-79-yhtzvrt2
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
ma1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-80-zh29du3i
    FAILED tests.test_conjuncts::test_e3b_nested_def_is_not_top_level
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-81-6_n_th4g
    FAILED tests.test_conjuncts::test_e4_ambiguous
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma3 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-82-s19oaeco
    FAILED tests.test_conjuncts::test_e2_syntax_error
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma4 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-83-hngug3m0
    FAILED tests.test_conjuncts::test_e1b_not_utf8
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-84-2sabs0jd
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-85-vk416euj
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb3 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-86-2ozdiy5y
    FAILED tests.test_conjuncts::test_e5_empty_window[1-6]
    FAILED tests.test_conjuncts::test_e5_empty_window[12-12]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb4 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-87-vk_ptlo5
    FAILED tests.test_conjuncts::test_e7_bad_lines[9-3]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb5 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-88-57rfzjc_
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k15_one_letter_function
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc1 KILLED | 32 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-89-zuxxhzkm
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
mc2 KILLED | 31 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-90-lma2gr0v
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
mc3 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-91-pfkilnq_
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
mc4 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-92-9frgbtmm
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc5 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-93-8jgwipjw
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc6 KILLED | 31 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-94-j5vjri2q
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
mc7 KILLED | 31 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-95-rcfy4z6s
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
mc8 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-96-tnjsexof
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc9 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-97-jqqzshvg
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
mc10 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-98-soi54dj_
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
mc11 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-99-ukmxexti
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc12 KILLED | 34 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-100-cmw46li5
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
md1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-101-7joyld1i
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-102-p50wowkl
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md3 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-103-_dyxng1b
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
md4 KILLED | 32 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-104-bmvmbscv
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
md5 KILLED | 33 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-105-_y_tgghq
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
me1 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-106-bg0jlkzy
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
me2 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-107-d5fr0wfk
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
me3 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-108-pyy5on1v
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
me4 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-109-sma_k5jl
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
me5 KILLED | 28 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-110-uhe7ena4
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
me6 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-111-294hq8mk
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
me7 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-112-3dn1h80w
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-113-y90fjj50
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf2 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-114-qhv3lq65
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf3 KILLED | 30 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-115-r0rqxgc1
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
mf4 KILLED | 32 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-116-8fkklzh7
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
mf5 KILLED | 29 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-117-6j_8ah0i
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
mf6 KILLED | 37 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-118-x2tkap0m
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
mg1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-119-g9exr3i_
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg2 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-120-tmqxul3c
    FAILED tests.test_conjuncts::test_e6_no_source_segment
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg3 KILLED | 37 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-121-aebvbu95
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
mh1 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-122-7f4tqdic
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh4 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-123-n3j9utqp
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh7 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-124-ub2509jb
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh8 KILLED | 1 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-125-4yaludw5
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh9 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-126-6c9tpzec
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh10 KILLED | 2 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-127-czgpwohx
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p01 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-128-ob8vnhd1
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p02 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-129-ww6haq_s
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p03 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-130-giyv27io
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p04 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-131-xkrxz_7c
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p05 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-132-v9jqhoj5
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p06 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-133-f7hq8ylf
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p07 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-134-4z49kps8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p08 SURVIVED | 0 failed of 54 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r1-ncrn60eu/tmp70x8bf0z/pyc-135-xn9r4ol1
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ROWS 136
```

Equivalent survivors, confirmed by measurement (each key's line covers it in this file):
equivalent: coverage/call@+7.1:to-match measured: 0 differences between build and mutant `coverage` over 40000 fuzzed lines x 3 function names; 05's reason (no `\n` in a `_md_lines` line, so `.match` reaches the end) holds, since `_md_lines` uses splitlines after dropping comments.
equivalent: coverage/re@+8.1:drop measured: 0 differences over the same fuzz; a first cut at `\|` leaves a trailing `\`, which KEY_RE never accepts.
equivalent: coverage/re@KEY_RE.2:drop measured: 0 differences over the same fuzz; group 1 must equal an identifier function name, which both patterns accept the same way.
equivalent: coverage/re@KEY_RE.2:widen measured: 0 differences over the same fuzz; same reason as KEY_RE.2:drop.
Not equivalent: `coverage/re@KEY_RE.3:widen` (F-1). mf2 equivalent as measured above (323 functions, 3.11 and 3.13). p03 equivalent on 3.11/3.13 (NUL byte gives SyntaxError); p01, p02, p04-p08 are F-2/F-3.

Dogfood `--check` on this 06 (run after this file was written; the fenced lines above do not count). It exits 0 although r05 is a non-equivalent survivor: the r05 row's first cell covers the key, and a row's outcome is not checked (docstring known gap):
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/125/06-verification.md; echo "check exit $?"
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

## Tests re-run (round 2)
Round 2 checks I2 r2 (c9be366: tests/test_conjuncts.py + 05 `### Round 2 build`; 773d9c9: 05 results + I2 log line). Worktrees in my round 2 scratch dir: `wt` (detached at 773d9c9, suite, check_handoff, dogfood `--check`) and `wt2` (detached at build sha c9be366, probes and the runner script); `git status --porcelain` 0 lines in both after use. The runner made its own worktrees under `runs` and `runs-q`. No `git stash` was run.

Round 1 findings, each re-checked:
- F-1 (r05): fixed. `test_k20_equivalent_reason_naming_another_key_covers` is my r1 probe (every P1 key a row except `fx/cmp@+1.1:le`, plus `equivalent: fx/cmp@+1.1:le same as fx/cmp@+1.2:lt here`), expects exit 0 and `CHECK 45 of 45 ...`; r05 is KILLED by it in my run. 05's column-0 `equivalent:` lines are now 4 (c02, c19, r02, r03; `grep -n "^equivalent:"` L2582-L2585); the r05 one is replaced by a bracketed note (Deviation 9).
- F-2 (no key, no `--lines`): fixed. `test_e9` pins `ERROR empty window: lines 1-2 in f`, exit 2; p01 and p02 KILLED by it. Measured directly on python3 3.13 and python3.11 with the build lister: `ERROR empty window: lines 1-2 in f`, exit 2 on both.
- F-3 (Deviation 4 choices): fixed. `test_e10` (NUL byte, `line n/a`) kills p04; `test_p4_flags_args_and_np_constructs[starred|kwargs|brace|bracket|end]` kill p05, p06, p07 (two ids), p08, each with the whole expected output written from the rules. Deviation 7 (`test_e10b`, ast.parse patched to raise ValueError for the FX text only) kills p03; I accept it: the branch is live on python3.10 (pyproject's minimum), and on 3.11/3.13 a NUL byte gives SyntaxError (re-measured: python3.11 `ast.parse("x=1\x00\n")` -> `SyntaxError: source code string cannot contain null bytes`; the lister prints `ERROR syntax: nul.py line n/a`, exit 2 on 3.13 and 3.11). The patch narrows to `source == FX`, so it proves the lister reads the file as text and passes it to `ast.parse` unchanged (otherwise the test fails, not passes).
- F-4 (file listing): fixed. 05 round 2 pastes both i2-builder step 4 commands as the rule gives them, with ` M tests/test_conjuncts.py`, `git exit 0` and `grep -c .` = `1`; the I2 log field `1 files changed` is that number. `git show --stat c9be366` lists tests/test_conjuncts.py plus work/125/05 only; `git diff e0cc72c c9be366 -- scripts/conjuncts.py` is empty (the .claude/agents edits in that range are item 124's 8634ca6, not this item).
- Build vs 05: the test diff (`git diff feb0925 c9be366 -- tests/test_conjuncts.py`) is exactly the 9 ids 05 lists (k20, e9, e10, e10b, P4 x5) plus the docstring sentence; 54 + 9 = 63 ids, as BASE shows. Deviations 7-10 accepted (8: one parametrized test is "one fixture each"; 10: the per-(kind, loc) ord choice was already pinned by P1/P3 `fx/re@+8.1` to `.3`).

Full suite in `wt` (773d9c9), python3 3.13:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1542 passed, 1 skipped in 276.98s (0:04:36)
```
Equals 05's `1 failed, 1542 passed, 1 skipped` counts. The one failure lists only the known lines: `125: I3 FAIL (FULL; sent back to I2, ...)` (my round 1, until this round), `I3 FAIL: 122, 124, 125`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, `UNTRACKED CHANGE: ab4effa ...`, `INCOMPLETE: none`. `tests/test_safety.py` in `wt`: `9 passed in 2.15s` (python3.11 is on PATH, so `test_every_py_compiles_on_oldest_python` ran on 3.11; python3.10 is not installed: `which python3.10` exit 1). `python3.11 -m py_compile tests/test_conjuncts.py`: exit 0. `tests/test_conjuncts.py` on python3 3.13: `63 passed in 0.43s`; python3.11 has no pytest here, so the 63 tests ran on 3.13 only (the lister itself was run on 3.11 for e9/e10's inputs above).

RI-015 env check (my pyc prefix for the commands above):
```
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/pyc-a
```

check_handoff (from `wt`):
```
sources count (unique URLs in 01-research.md): 7
fact-check rows: 83
totals line: 83 rows -> 73 as-is, 10 fixed, 0 removed
PASS
exit 0
```

Dogfood `--check` at 773d9c9 (`python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/125/05-build-report.md`): `check exit 0`, last lines `CONJUNCTS 75` / `CHECK 75 of 75 listed covered, 0 missing, 0 unknown`; its whole output equals the block 05 pastes at L5528-L5609 (`cmp`: SAME_AS_05). With the r05 `equivalent:` line gone, r05's key is covered by its round 2 KILLED table row.

Mutants: my own run of `scripts/mutants.py` (the c9be366 copy, from `wt2`) at the build sha, rows = I2's round 2 rows.json copied unchanged into my scratch dir (136 rows; its first 136 equal my round 1 rows.json exactly, script compare True), selection tests/test_conjuncts.py. Command: `python3 <wt2>/scripts/mutants.py --ref c9be366373a6e0bd04cd1a419406a397b0ea295e --rows <my scratch>/rows_i2.json --paths tests/test_conjuncts.py --scratch <my scratch>/runs --repo /home/claude/cover-calls` (exit 0), env `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` in my scratch dir. Every row line, compared by script with 05's round 2 runner lines and with 05's round 2 table Outcome cells: 136 of 136 equal (0 differ). 05 quotes `ROWS 136` and `BASE exit 0 | 63 ids | c9be366373a6 | 63 passed, 0 skipped`. Result: 131 KILLED, 5 SURVIVED (c02, c19, r02, r03, mf2). Those five are the survivors I confirmed equivalent in round 1 (40000-line differential fuzz of `coverage` for c02, c19, r02, r03; whole-output compare over 323 functions on 3.13 and 3.11 for mf2); scripts/conjuncts.py is byte-identical to the round 1 build (sha256 d7eaac6ad3c6 in both runs' FILE lines), so those measurements still hold. The table is written by a script from the runner lines (Mutation cells from my round 1 table).

Mutant base: 63 ids at c9be366373a6
Mutant rows: 136

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | as 05 row c01 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+7.1:to-match | c02 | as 05 row c02 | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | as 05 row c03 | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/call@+8.1:drop | c04 | as 05 row c04 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/call@+8.2:lstrip | c05 | as 05 row c05 | KILLED | test_k13_indented_row_does_not_cover |
| coverage/call@+9.1:to-match | c06 | as 05 row c06 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c07 | as 05 row c07 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c08 | as 05 row c08 | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.1:drop | c09 | as 05 row c09 | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/not@+10.1:drop | c10 | as 05 row c10 | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/opnd@+10.2:drop | c11 | as 05 row c11 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c12 | as 05 row c12 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+10.1:lt | c13 | as 05 row c13 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c14 | as 05 row c14 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c15 | as 05 row c15 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+14.1:in | c16 | as 05 row c16 | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| coverage/cmp@+16.1:in | c17 | as 05 row c17 | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/np@EQUIV_RE.1:hand | c18 | as 05 row c18 | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@+8.1:drop | c19 | as 05 row c19 | SURVIVED | none |
| coverage/re@+8.2:drop | c20 | as 05 row c20 | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@+8.3:drop | c21 | as 05 row c21 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.1:drop | r01 | as 05 row r01 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.2:drop | r02 | as 05 row r02 | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | as 05 row r03 | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | as 05 row r04 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.3:widen | r05 | as 05 row r05 | KILLED | test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.3:plus | r06 | as 05 row r06 | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | as 05 row r07 | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | as 05 row r08 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.5:drop | r09 | as 05 row r09 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.6:drop | r10 | as 05 row r10 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.7:drop | r11 | as 05 row r11 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.8:drop | r12 | as 05 row r12 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.9:drop | r13 | as 05 row r13 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.10:drop | r14 | as 05 row r14 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.11:drop | r15 | as 05 row r15 | KILLED | 29 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.12:drop | r16 | as 05 row r16 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.13:drop | r17 | as 05 row r17 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.14:drop | r18 | as 05 row r18 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.15:drop | r19 | as 05 row r19 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.16:drop | r20 | as 05 row r20 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.17:drop | r21 | as 05 row r21 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.18:drop | r22 | as 05 row r22 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.19:drop | r23 | as 05 row r23 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.20:drop | r24 | as 05 row r24 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.21:drop | r25 | as 05 row r25 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.22:drop | r26 | as 05 row r26 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.23:drop | r27 | as 05 row r27 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.24:drop | r28 | as 05 row r28 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.25:drop | r29 | as 05 row r29 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:drop | r30 | as 05 row r30 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.26:widen | r31 | as 05 row r31 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.26:star | r32 | as 05 row r32 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.26:opt | r33 | as 05 row r33 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord, test_k7_unlisted_key_is_unknown |
| coverage/re@KEY_RE.27:drop | r34 | as 05 row r34 | KILLED | 28 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.28:drop | r35 | as 05 row r35 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.28:widen | r36 | as 05 row r36 | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.29:drop | r37 | as 05 row r37 | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.29:widen | r38 | as 05 row r38 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.29:plus | r39 | as 05 row r39 | KILLED | 27 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.29:opt | r40 | as 05 row r40 | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.30:drop | r41 | as 05 row r41 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.31:drop | r42 | as 05 row r42 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.31:widen | r43 | as 05 row r43 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.32:drop | r44 | as 05 row r44 | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.32:widen | r45 | as 05 row r45 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.32:plus | r46 | as 05 row r46 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.32:opt | r47 | as 05 row r47 | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.33:drop | r48 | as 05 row r48 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.34:drop | r49 | as 05 row r49 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.34:widen | r50 | as 05 row r50 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.35:drop | r51 | as 05 row r51 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/re@KEY_RE.35:widen | r52 | as 05 row r52 | KILLED | 5 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.35:plus | r53 | as 05 row r53 | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.35:opt | r54 | as 05 row r54 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ho1 | ho1 | as 05 row ho1 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs1 | hs1 | as 05 row hs1 | KILLED | 31 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs2 | hs2 | as 05 row hs2 | KILLED | test_k20_equivalent_reason_naming_another_key_covers, test_k4_equivalent_line_covers |
| hs3 | hs3 | as 05 row hs3 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| hs4 | hs4 | as 05 row hs4 | KILLED | 30 ids, first test_k10_two_mds_are_pooled, test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| ma1 | ma1 | as 05 row ma1 | KILLED | test_e3b_nested_def_is_not_top_level |
| ma2 | ma2 | as 05 row ma2 | KILLED | test_e4_ambiguous |
| ma3 | ma3 | as 05 row ma3 | KILLED | test_e10_nul_byte_syntax_line_na, test_e2_syntax_error |
| ma4 | ma4 | as 05 row ma4 | KILLED | test_e1b_not_utf8, test_k9_md_not_utf8 |
| mb1 | mb1 | as 05 row mb1 | KILLED | test_w1_window_lines_13_14 |
| mb2 | mb2 | as 05 row mb2 | KILLED | test_w1_window_lines_13_14 |
| mb3 | mb3 | as 05 row mb3 | KILLED | test_e5_empty_window[1-6], test_e5_empty_window[12-12], test_e9_no_key_and_no_lines_is_empty_window |
| mb4 | mb4 | as 05 row mb4 | KILLED | test_e7_bad_lines[9-3] |
| mb5 | mb5 | as 05 row mb5 | KILLED | test_h1_decorators_and_defaults_are_not_body, test_k15_one_letter_function |
| mc1 | mc1 | as 05 row mc1 | KILLED | 33 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc2 | mc2 | as 05 row mc2 | KILLED | 32 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mc3 | mc3 | as 05 row mc3 | KILLED | 31 ids, first test_cli_smoke, test_h1_decorators_and_defaults_are_not_body |
| mc4 | mc4 | as 05 row mc4 | KILLED | test_p2_other_kinds |
| mc5 | mc5 | as 05 row mc5 | KILLED | test_p2_other_kinds |
| mc6 | mc6 | as 05 row mc6 | KILLED | 37 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc7 | mc7 | as 05 row mc7 | KILLED | 32 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc8 | mc8 | as 05 row mc8 | KILLED | test_p2_other_kinds |
| mc9 | mc9 | as 05 row mc9 | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc10 | mc10 | as 05 row mc10 | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mc11 | mc11 | as 05 row mc11 | KILLED | test_p2_other_kinds |
| mc12 | mc12 | as 05 row mc12 | KILLED | 40 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| md1 | md1 | as 05 row md1 | KILLED | test_p3_np_cases |
| md2 | md2 | as 05 row md2 | KILLED | test_p3_np_cases |
| md3 | md3 | as 05 row md3 | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md4 | md4 | as 05 row md4 | KILLED | 36 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| md5 | md5 | as 05 row md5 | KILLED | 34 ids, first test_cli_smoke, test_e6_no_source_segment |
| me1 | me1 | as 05 row me1 | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me2 | me2 | as 05 row me2 | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me3 | me3 | as 05 row me3 | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me4 | me4 | as 05 row me4 | KILLED | 34 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me5 | me5 | as 05 row me5 | KILLED | 29 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me6 | me6 | as 05 row me6 | KILLED | 31 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| me7 | me7 | as 05 row me7 | KILLED | test_p3_np_cases |
| mf1 | mf1 | as 05 row mf1 | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| mf2 | mf2 | as 05 row mf2 | SURVIVED | none |
| mf3 | mf3 | as 05 row mf3 | KILLED | 31 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf4 | mf4 | as 05 row mf4 | KILLED | 33 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mf5 | mf5 | as 05 row mf5 | KILLED | 30 ids, first test_cli_smoke, test_k10_two_mds_are_pooled |
| mf6 | mf6 | as 05 row mf6 | KILLED | 43 ids, first test_cli_smoke, test_g1_multiline_segment_is_one_line |
| mg1 | mg1 | as 05 row mg1 | KILLED | test_g1_multiline_segment_is_one_line |
| mg2 | mg2 | as 05 row mg2 | KILLED | test_e6_no_source_segment |
| mg3 | mg3 | as 05 row mg3 | KILLED | 43 ids, first test_cli_smoke, test_e8_missing_md |
| mh1 | mh1 | as 05 row mh1 | KILLED | test_k3_row_inside_a_fence |
| mh4 | mh4 | as 05 row mh4 | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh7 | mh7 | as 05 row mh7 | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| mh8 | mh8 | as 05 row mh8 | KILLED | test_k10_two_mds_are_pooled |
| mh9 | mh9 | as 05 row mh9 | KILLED | test_k19_one_letter_op_is_a_key_shape, test_k7_unlisted_key_is_unknown |
| mh10 | mh10 | as 05 row mh10 | KILLED | test_e8_missing_md, test_k9_md_not_utf8 |
| p01 | p01 | `if not pairs:` -> `if not pairs and window is not None:` (Deviation 3) | KILLED | test_e9_no_key_and_no_lines_is_empty_window |
| p02 | p02 | no-window bounds `(func.lineno, func.end_lineno)` -> `(0, 0)` (Deviation 3) | KILLED | test_e9_no_key_and_no_lines_is_empty_window |
| p03 | p03 | `except (SyntaxError, ValueError)` -> `except SyntaxError` (Deviation 4) | KILLED | test_e10b_value_error_syntax_line_na |
| p04 | p04 | syntax line `'n/a' if line is None else line` -> `line` (Deviation 4) | KILLED | test_e10_nul_byte_syntax_line_na, test_e10b_value_error_syntax_line_na |
| p05 | p05 | starred argument no longer a flags argument (Deviation 4) | KILLED | test_p4_flags_args_and_np_constructs[starred] |
| p06 | p06 | `**` keyword no longer a flags argument (Deviation 4) | KILLED | test_p4_flags_args_and_np_constructs[kwargs] |
| p07 | p07 | `}` and `]` outside a class no longer np (Deviation 4) | KILLED | test_p4_flags_args_and_np_constructs[brace], test_p4_flags_args_and_np_constructs[bracket] |
| p08 | p08 | empty last branch construct `end` -> `` (Deviation 4) | KILLED | test_p4_flags_args_and_np_constructs[end] |

Runner output (whole):
```
REF c9be366373a6e0bd04cd1a419406a397b0ea295e = c9be366373a6e0bd04cd1a419406a397b0ea295e
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == c9be366373a6:pyproject.toml
FILE scripts/conjuncts.py sha256 d7eaac6ad3c6d8e2b7be73bd20936eb601061d0ffabb9b8405e413a86195adf4 == c9be366373a6:scripts/conjuncts.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == c9be366373a6:tests/conftest.py
FILE tests/test_conjuncts.py sha256 942129b2d77324a788e6ef4e574611f9c71b0d59d6acb7328c22833198e754ed == c9be366373a6:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-base-runt0plk
BASE exit 0 | 63 ids | c9be366373a6 | 63 passed, 0 skipped
c01 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-0-15c4unxc
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c02 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-1-i1kbyi6x
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c03 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-2-_ki4d35t
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c04 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-3-saybos19
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c05 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-4-nlf3et7o
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c06 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-5-76g_2xy2
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c07 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-6-50sc2064
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c08 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-7-2t0wp006
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c09 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-8-qlpw57mv
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c10 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-9-_xzmou33
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c11 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-10-mrrjpxt_
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c12 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-11-ufos4dmq
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c13 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-12-qwqz3mq2
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c14 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-13-d1wf_vcf
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c15 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-14-4_1j1prl
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c16 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-15-6hwrifwg
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c17 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-16-bn_hci1b
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c18 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-17-pj8paf32
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c19 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-18-do81ywav
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
c20 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-19-muxf6u1t
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
c21 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-20-wgnze18f
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r01 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-21-11053_wm
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r02 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-22-z00tegip
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r03 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-23-7bd5c_p7
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r04 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-24-znrjllas
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r05 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-25-n370glr1
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r06 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-26-pcsd1pg2
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r07 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-27-wd3d835w
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r08 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-28-ooj8o5e0
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r09 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-29-3hztg4pm
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r10 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-30-pzuhr4rh
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r11 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-31-9pt4vjnh
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r12 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-32-joz7xzj_
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r13 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-33-q4beec8d
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r14 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-34-qx3krcil
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r15 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-35-qy_28ym8
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r16 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-36-xd4dwvxn
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r17 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-37-v_qdnkbl
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r18 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-38-n68dvj5c
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r19 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-39-7o06qbf9
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r20 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-40-9l60hbu9
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r21 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-41-97au42_p
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r22 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-42-0l555cgk
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r23 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-43-w6kz0d_p
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r24 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-44-k_ojbs_m
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r25 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-45-kz5_o4jc
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r26 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-46-njxtegbs
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r27 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-47-0y0udmux
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r28 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-48-k3i5dyil
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r29 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-49-04j62_9a
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r30 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-50-fzm_t6_b
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r31 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-51-y9y626eg
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r32 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-52-5xopo23n
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r33 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-53-hxm91h7k
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r34 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-54-y7dm932h
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r35 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-55-i4aeibkh
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r36 KILLED | 4 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-56-ceerkn4y
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r37 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-57-b892xdqr
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r38 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-58-hh9y6anw
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r39 KILLED | 27 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-59-qp_g6woo
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r40 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-60-pyi7aves
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r41 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-61-1m61orim
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r42 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-62-9m0phhce
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r43 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-63-pd6mp5oi
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r44 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-64-_2cx7ug7
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r45 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-65-39l0035g
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r46 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-66-3kkyics1
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r47 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-67-e3_dr_xr
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r48 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-68-rutbko_p
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r49 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-69-eqjotb4x
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r50 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-70-585j9jnu
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r51 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-71-4mgz5cfm
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
r52 KILLED | 5 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-72-olg1ug1u
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r53 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-73-bro8500d
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
r54 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-74-4hz_04ks
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
ho1 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-75-2mkoqy4f
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
hs1 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-76-azduigkl
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
hs2 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-77-qvb850ji
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
hs3 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-78-krg1mt1t
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
hs4 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-79-7iknqijp
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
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
ma1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-80-ozlah0ru
    FAILED tests.test_conjuncts::test_e3b_nested_def_is_not_top_level
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-81-6ywcu6l9
    FAILED tests.test_conjuncts::test_e4_ambiguous
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma3 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-82-aw2l9m9f
    FAILED tests.test_conjuncts::test_e10_nul_byte_syntax_line_na
    FAILED tests.test_conjuncts::test_e2_syntax_error
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ma4 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-83-ac033hmd
    FAILED tests.test_conjuncts::test_e1b_not_utf8
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-84-5kcd15w2
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-85-n9nlzplq
    FAILED tests.test_conjuncts::test_w1_window_lines_13_14
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb3 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-86-oamt4s_t
    FAILED tests.test_conjuncts::test_e5_empty_window[1-6]
    FAILED tests.test_conjuncts::test_e5_empty_window[12-12]
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-87-yy2g9vbn
    FAILED tests.test_conjuncts::test_e7_bad_lines[9-3]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mb5 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-88-270nr00a
    FAILED tests.test_conjuncts::test_h1_decorators_and_defaults_are_not_body
    FAILED tests.test_conjuncts::test_k15_one_letter_function
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc1 KILLED | 33 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-89-h4an15kl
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
mc2 KILLED | 32 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-90-1gnab7e1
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
mc3 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-91-a0ugg00n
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
mc4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-92-_9qb3_nu
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc5 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-93-cq0rvc7p
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc6 KILLED | 37 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-94-0y_gm7os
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
mc7 KILLED | 32 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-95-imc4myin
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
mc8 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-96-330awqqr
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc9 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-97-e_4mlbr9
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
mc10 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-98-y5a32_ne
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
mc11 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-99-e_9mqmfp
    FAILED tests.test_conjuncts::test_p2_other_kinds
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mc12 KILLED | 40 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-100-zzanq6ss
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
md1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-101-r1paf362
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-102-pavd9goa
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
md3 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-103-uzfp9mkc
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
md4 KILLED | 36 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-104-8_1rdt29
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
md5 KILLED | 34 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-105-4kcfp6c5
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
me1 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-106-npmng03f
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
me2 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-107-9pvp_2qy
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
me3 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-108-hiy5wcvm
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
me4 KILLED | 34 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-109-5s08f_w3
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
me5 KILLED | 29 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-110-xp5ns1lv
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
me6 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-111-ho7nuhlf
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
me7 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-112-cwafc0h3
    FAILED tests.test_conjuncts::test_p3_np_cases
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-113-00nmpfu_
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf2 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-114-rbw1js34
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mf3 KILLED | 31 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-115-rgcaa5vj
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
mf4 KILLED | 33 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-116-am58uyrb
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
mf5 KILLED | 30 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-117-dp3iayjv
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
mf6 KILLED | 43 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-118-7fjopvkw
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
mg1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-119-ecl1dhkq
    FAILED tests.test_conjuncts::test_g1_multiline_segment_is_one_line
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-120-kpfpgabp
    FAILED tests.test_conjuncts::test_e6_no_source_segment
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mg3 KILLED | 43 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-121-zoj5n55g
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
mh1 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-122-wzgyn9tq
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh4 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-123-3f9lybz_
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh7 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-124-nl63kip6
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh8 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-125-39munnp7
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh9 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-126-rjji_5hb
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
mh10 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-127-jwluneew
    FAILED tests.test_conjuncts::test_e8_missing_md
    FAILED tests.test_conjuncts::test_k9_md_not_utf8
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p01 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-128-w2hi1skb
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p02 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-129-p60_7his
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p03 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-130-692psp3l
    FAILED tests.test_conjuncts::test_e10b_value_error_syntax_line_na
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p04 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-131-74ez5ywa
    FAILED tests.test_conjuncts::test_e10_nul_byte_syntax_line_na
    FAILED tests.test_conjuncts::test_e10b_value_error_syntax_line_na
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p05 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-132-lep12izm
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[starred]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p06 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-133-qdjcoczb
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[kwargs]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p07 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-134-z5c3n7rx
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[brace]
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[bracket]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
p08 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs/tmpy1wrne_c/pyc-135-kmrlnb65
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ROWS 136
```

My own extra probes (round 2, not in 05's rows), same runner and sha, rows file `rows_i3.json` in my scratch dir, each anchor asserted to occur once: q1 (conversion `int(*a)` starred check removed, L157), q2 (`_alt` empty last branch no longer np, the code path P4[end] pins), q3 (empty-window ERROR text). Command as above with `--rows <my scratch>/rows_i3.json --scratch <my scratch>/runs-q` (exit 0).

Mutant base: 63 ids at c9be366373a6
Mutant rows: 3

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| q1 | q1 | conversion `and not isinstance(args[0], ast.Starred)` removed (L157) | SURVIVED | none |
| q2 | q2 | `if j == i:` -> `if j == i and i < len(p):` in `_alt` (empty last branch no longer np) | KILLED | test_p4_flags_args_and_np_constructs[end] |
| q3 | q3 | empty window ERROR text drops ` in {name}` | KILLED | test_e5_empty_window[1-6], test_e5_empty_window[12-12], test_e9_no_key_and_no_lines_is_empty_window |

Runner output (whole):
```
REF c9be366373a6e0bd04cd1a419406a397b0ea295e = c9be366373a6e0bd04cd1a419406a397b0ea295e
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == c9be366373a6:pyproject.toml
FILE scripts/conjuncts.py sha256 d7eaac6ad3c6d8e2b7be73bd20936eb601061d0ffabb9b8405e413a86195adf4 == c9be366373a6:scripts/conjuncts.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == c9be366373a6:tests/conftest.py
FILE tests/test_conjuncts.py sha256 942129b2d77324a788e6ef4e574611f9c71b0d59d6acb7328c22833198e754ed == c9be366373a6:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs-q/tmprxu76wyu/pyc-base-erre2pdk
BASE exit 0 | 63 ids | c9be366373a6 | 63 passed, 0 skipped
q1 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs-q/tmprxu76wyu/pyc-0-a3x8kidd
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
q2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs-q/tmprxu76wyu/pyc-1-gfdquaxt
    FAILED tests.test_conjuncts::test_p4_flags_args_and_np_constructs[end]
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
q3 KILLED | 3 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-125-r2-4sf6aoj7/runs-q/tmprxu76wyu/pyc-2-2za92mj6
    FAILED tests.test_conjuncts::test_e5_empty_window[1-6]
    FAILED tests.test_conjuncts::test_e5_empty_window[12-12]
    FAILED tests.test_conjuncts::test_e9_no_key_and_no_lines_is_empty_window
RESTORED scripts/conjuncts.py sha256 d7eaac6ad3c6
ROWS 3
```

q1 is not equivalent, but fails closed: with the starred check removed, `def f(a):\n    return int(*a)\n` gives `f/call@+1.1:drop int(*a)`, five NOT LISTED 0 lines, `CONJUNCTS 1`, exit 0, where the build gives `ERROR empty window: lines 1-2 in f`, exit 2 (measured on a copy of the lister in my scratch dir, `q1copy/`). The mutant adds a key the person must cover; it never hides a key, and `--check` would print the extra key MISSING until a row or `equivalent:` line covers it, so it is not an RI-002 shape. It is code from round 1 that 05 does not list as a Deviation (rule c4 says "one positional", and a Starred is not one). Not sent back; listed for Audit in 07 (item 3).

Round 2 verdict: PASS. F-1 to F-4 are closed, every 05 round 2 claim re-measured, no new fail-open shape found.

## Real-data effect (diff_reports output, pasted)
not required (round 2: `git diff --stat e0cc72c c9be366` adds only tests/test_conjuncts.py outside work/ and logs/ for this item; round 1: `git diff --stat 089fbb3 e0cc72c` lists scripts/conjuncts.py, tests/test_conjuncts.py, tests/conjuncts_fixture_122.py, tests/conjuncts_fixture_122_05.md, templates/build-plan.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md, plus work/ and logs/; none is in TRIGGER or TRIGGER_DIRS)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001 (window count 9 and w1 25 unchanged, lister unchanged), RI-002 (round 1 F-2 fail-open p01/p02 now KILLED by e9; my q1 probe is fail-closed, an extra key, 07 item 3), RI-006 (my ROWS/BASE copied from my runner lines; 136 of 136 row lines equal 05's by script; 05's file count 1 from the step 4 listing), RI-008 (py_compile and test_safety on 3.11; python3.10 not installed; NUL byte SyntaxError measured on 3.11/3.13, the 3.10 ValueError path covered by e10b's patch only), RI-010 (F-4 checklist listing now pasted; `--check` still does not read a row's outcome, 07 item 4), RI-012 (fullmatch only; k20 adds an `equivalent:` reason holding another key, the in-text negative for EQUIV_RE), RI-014 (no git call in the lister), RI-015 (env line pasted; runner ENV per row), RI-016 (runner FILE sha256 == blob for 4 files, CLEAN 0 lines, BASE exit 0, 63 ids every row); round 1: RI-001 (window count 9 re-run at HEAD equals 03's; w1 25 pinned), RI-002 (F-2: no-window empty function fails open under p01, unpinned; C1 cross-prefix closed, mh7 killed), RI-006 (my ROWS/BASE copied from my runner; 05's 7-file count re-derived from git diff --stat; F-4 listing missing), RI-008 (test_safety compiled on 3.11; 3.10 not installed; mf2 and lister compared on 3.11), RI-010 (the guardrail itself: lister + --check; still a text duty, F-1 follow-up; F-4 is a skipped checklist step), RI-012 (fullmatch only; k6/k8/k12/k17 negatives kill), RI-014 (no git call in the lister), RI-015 (env line pasted, runner ENV per row), RI-016 (runner FILE sha256 lines, CLEAN 0, BASE exit 0, ids 54 every row)

## Pipeline line (step 2)
check_pipeline line: `125: awaiting A1 (FULL)`

Round 2: run in the main checkout after this file, 07 and the `--log` line (`03:42 | I3 | 125 | PASS | sent to audit: yes`) were written; exit 1. Other lines: `AWAITING A1: 125`, `I3 FAIL: 122, 124`, `LOOP LIMIT: 122 (...)`, `UNTRACKED CHANGE: ab4effa ...` (known), `INCOMPLETE: none`, `STASH: none`, `SKIPPED: none`, LOG TIME / LOG BATCH name no item from 125.

Round 1: check_pipeline line: `125: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` (run after the round 1 `--log` line `03:00 | I3 | 125 | FAIL | sent to audit: no`; exit 1; other lines as known then, `INCOMPLETE: 124 (...)` from 124's round 2 in progress).

## Sent back / sent to Audit
Round 1: sent back to I2 with F-1 to F-4. Not sent to Audit; no 07.
Round 2: PASS, sent to Audit: work/125/07-audit-task.md (8 items; q1 fail-closed survivor is item 3). Nothing sent back.
