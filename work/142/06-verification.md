# 06 Verification - 142
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/scratch/i3-142-r1-t4i9d3m8

Round 1 (I3, 2026-12-09 UTC). Inputs: work/142/request.md, 01-05, logs/recurring-issues.md, templates/verification.md, the orchestrator's facts.md and before.txt (read only). Head checked: 7201964 (build e2a7919 + I2's full 05 and log line; `git diff --stat e2a7919 7201964` lists only logs/implementation/2026-12-09.md and work/142/05-build-report.md). Notation (04 C6): this file never writes the literal HTML comment delimiters; OPENER/CLOSER (or `MD_OPEN`/`MD_CLOSE`) stand for them, also in pasted outputs marked "(delimiters shown as OPENER/CLOSER)", which went through `sed -e 's/\x3c!--/OPENER/g' -e 's/--\x3e/CLOSER/g'` and nothing else. The template's instruction comment under the Sent back line is left out for that reason.

## I1 audit (plan vs research)
- 03 is READY; check_handoff passes (output below: 57 rows, 48 / 8 / 1, PASS). 04 copies 03 Decision 2 (R-a to R-g, G1-G7), Decisions 1 and 3-7, steps 1-9 and the Missing inputs rows; every one has a Rule trace line. DROPPED lines carry reasons (Decision 7 settled by 8502aef; M1 replaced by the red run).
- 04's additions are sourced or reasoned, not invented: C1 (R-e2, ATX line has no look-ahead) cites CommonMark 0.31.2 §4.2 and 03 F15; C2 (escaped constants, bounded loop) cites scripts/mutants.py's timeout scoring; C3 (F18-F40) maps each new fixture to a claim; C4 replaces 03's 20-row Table B by the lister's keys plus hand rows, each 03 M-row mapped; C5 (G8, BOM) is a measured repo fact (0 scoped files start with U+FEFF); C6 is a writing duty for 05/06, which this file follows. My pandoc runs (below) agree with C1 on the heading case.
- The plan's code is traceable to every rule: I compared it to the build (next section) and traced the claim table against the fixtures (each docstring clause has a fixture id).
- No unsourced addition found. 03's "G7: 9 files, 11 occurrences" is a minor count slip in 03, not in 04's logic: my own count of splitlines-only characters gives the same 9 files (plus 142/04, see Deviation 1) with 18 characters (096/03 2, 104/01 2, 104/03 2, 106/01 2, 106/03 2, 111/01 2, 117/05 1, 126/02 2, 126/06 3). No code or test reads the 11 or the 9 (the test asserts a reason per file and prints the list; it has no upper bound), so nothing depends on it. Noted for A1.

## I2 audit (build vs plan)
- Code. The four functions and four constant lines in scripts/check_pipeline.py equal 04 Files 1 exactly, docstrings aside (AST compare of 04's python block against the build, docstrings blanked; my output below: all 8 `True`). The three docstring edits of 04 Files 2 (ADOPTS c1, REAL-DATA FIELD fence sentence, `mutant_base_problems`) are in the diff as worded. No line of check_pipeline.py holds a literal OPENER.
- Docstring claims. `_md_lines` lists the return value, R-a to R-g with R-e2, G1-G8, and the "row n is line n" sentence; each clause names fixture ids. I checked each clause against its fixtures and my probes (P1-P11 below) and found no clause the code does not keep. The `_md_inline` docstring states the loop bound reason; mutant `o-bound-1` (`range(len(s))`) is KILLED (empty lines raise), and 200,000 random texts from the delimiter/backtick/heading/fence alphabet ran with no exception and one row per line, so the bound is tight below and never reached above.
- Tests. tests/test_pipeline_check.py: the 40 fixtures and expected rows are 04 T1's, F1's id names "reconstructed (138/06 L190)", and `test_md_lines_readers_on_f1_f11` asserts the three reader values 04 names. tests/test_md_comments.py: WIDE_SCOPE, scope_files loop, old/new split with `>= 11` and `>= 20`, pins 1129/120 with `REPO / d in p.parents`, `_scope_tree` +2 files, the worktree test at 6 files plus the depth-2 claim, reopen_short + count 2, relative path, the three new MISSING cases, the closer assert, and 3a/3b with SPLITLINES_ONLY: all as 04 Files 4 lists. One cosmetic point: the Scope docstring line in tests/test_md_comments.py is now longer than its neighbours (no rule on line length; not a send-back).
- Connectivity re-done: `_md_lines` keeps its 11 check_pipeline callers and the conjuncts.py caller (signature and return shape unchanged); each new helper is called; the effect gate below shows the whole check_pipeline output unchanged on the same tree.
- Deviations, judged:
  1. G7 exclusion list 10, not "at most 9": accepted. The 10th file is work/142/04-build-plan.md itself, which quotes the SPLITLINES_ONLY string with literal U+2028/U+2029 after R3's Grep; the other 9 are exactly the files I count above. The test has no numeric bound, asserts the reason per file and prints the list, so the guardrail is not weakened. 04's Info-rows line ("a measured result that contradicts 03's text goes back to R3") is met by recording the corrected count here and in 07 for A1; no code, test or rule text changes, so no round is needed.
  2. `_md_lines` docstring wording (fixture ids in place of "finding 6/8" and "as today's regex"): accepted. I compared it with 03 Decision 2 clause by clause: same rules, and the replaced references would point into 01 or describe the removed code.
  3. Code, fixtures and 27/13 split unchanged from 04: confirmed by my AST compare and my red run (30 failed = 27 + 3 named tests).
  4. NOT LISTED kinds of `scope_files` (other-call 6, binop 2, augassign 1) reasoned, not run: accepted, and I ran two of them as probes: `files += found` -> `files += found[1:]` (augassign/subscript) and the `append` message built from `pattern` in place of `d` (other-call argument). Both KILLED (run 4). 04's NOT LISTED words for the four check_pipeline functions (binop -> H1-H9; subscript/other-call/augassign "none: ...") hold: I re-ran H7, H10, H12, H13 and they are KILLED.
- 05's grep reasons checked: the two added `is not None and` hits are a regex match object and a look-ahead line index, neither a defaulted value. No ccbot/ or config/ file changed.
- Mutant tables in 05: 97 table rows, all KILLED, 0 SURVIVED or ERROR; the 25 fenced `ROWS` lines add to 97 (my tally); every BASE line in 05 is `43 ids | e2a791912154` (call A) or `57 ids | e2a791912154` (call B), at the build commit that holds the code and 05's build part (items 053/124). I quote 05's last call-B line in prose only: "ROWS 1".

## Tests re-run (output)
Environment (RI-015, items 107, 141). Two pyc dirs, both from the mkdtemp command with prefix `pyc-` in my scratch dir: the first for the full suite, effect gate and rows check; a second one made before check_handoff, the probes and every mutant run, because one read-only listing command of mine ran as `python3 -I -B -c` (stdlib only, from the repo root, no repo module imported) without `-X pycache_prefix`. Check lines:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7
```
No other `-I`/`-E` command was run.

check_handoff (step 2):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/check_handoff.py 142
sources count (unique URLs in 01-research.md): 7
fact-check rows: 57
totals line: 57 rows -> 48 as-is, 8 fixed, 1 removed
PASS
exit 0
```

Build vs 04 Files 1 (AST, docstrings blanked):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 /tmp/scratch/i3-142-r1-t4i9d3m8/astcmp.py   # cwd: scratch worktree of 7201964
stmt MD_OPEN, MD_CLOSE True
stmt BLOCK_OPEN True
stmt ATX True
stmt TICKS True
_fence_open True
_para_end True
_md_inline True
_md_lines True
```

Full suite, my scratch worktree of 7201964 (`/tmp/scratch/i3-142-r1-t4i9d3m8/wt`), 09:49:27 to 09:55:25 UTC, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 timeout 580 python3 -m pytest -q -p no:cacheprovider`, tail:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1884 passed, 1 skipped in 356.30s (0:05:56)
```
Same single failure as 05's base and build runs (the live-repo pipeline test; its `E` lines name items 122 and 143-145, `SKIPPED: none`), same 1884 passed and 1 skipped as 05's build run. No new failure.

Targeted runs at the same worktree:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 python3 -m pytest -q -p no:cacheprovider -s tests/test_md_comments.py 2>&1 | grep -E "FAILED|passed|failed|new-scope|left out"
1253 new-scope files, 20 openers
........................................................left out (G7): 10: ['work/096/03-handoff.md', 'work/104/01-research.md', 'work/104/03-handoff.md', 'work/106/01-research.md', 'work/106/03-handoff.md', 'work/111/01-research.md', 'work/117/05-build-report.md', 'work/126/02-improvements.md', 'work/126/06-verification.md', 'work/142/04-build-plan.md']
57 passed in 1.29s
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k md_lines 2>&1 | tail -1
41 passed, 849 deselected in 1.12s
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 python3 -m pytest -q -p no:cacheprovider -rA tests/test_safety.py -k compiles_on_oldest 2>&1 | grep -E "PASSED|SKIPPED|FAILED|passed|failed"
PASSED tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed, 8 deselected in 0.23s
```
`1253 new-scope files` = 1129 + 120 at 08:34 UTC plus 142's own 02, 03, 04 and 05 (work/*/*.md is now 1133). RI-008: python3.10 is not on PATH; `/usr/bin/python3.11` is, so the compile test ran on 3.11 (not skipped). python3 is 3.13.18.

Red run (BUG guardrail would have caught the original error): a second scratch worktree of the base d89968e with only the two new test files checked out from e2a7919 (`git checkout e2a7919 -- tests/test_pipeline_check.py tests/test_md_comments.py`, inside that worktree; removed after; delimiters shown as OPENER/CLOSER):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py tests/test_md_comments.py -k "md_lines or md_comments" 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
text = '# 06\nProse `OPENER` here.\nVerdict: PASS (round 1; earlier rounds: none)\nSent back to: none\nSuite: 1 passed in 0.01s\nMore `CLOSER` prose.\n'
rows = [('# 06', 'out'), ('Prose `OPENER` here.', 'out'), ('Verdict: PASS (round 1; earlier rounds: none)', 'out'), ('Sent back to: none', 'out'), ('Suite: 1 passed in 0.01s', 'out'), ('More `CLOSER` prose.', 'out')]
E         At index 0 diff: [('# 06', 'out'), ('Prose `` prose.', 'out')] != [('# 06', 'out'), ('Prose `OPENER` here.', 'out'), ('Verdict: PASS (round 1; earlier rounds: none)', 'out'), ('Sent back to: none', 'out'), ('Suite: 1 passed in 0.01s', 'out'), ('More `CLOSER` prose.', 'out')]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F2]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F3]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F4]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F5]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F6]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F7]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F8]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F9]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F10]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F11]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F12]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F13]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F14]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F17]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F18]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F20]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F21]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F22]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F23]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F26]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F28]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F31]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F32]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F34]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F36]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F38]
FAILED tests/test_pipeline_check.py::test_md_lines_readers_on_f1_f11
FAILED tests/test_md_comments.py::test_md_lines_keeps_line_numbers
FAILED tests/test_md_comments.py::test_md_lines_agrees_with_comment_scan
30 failed, 68 passed, 849 deselected in 7.06s
```
30 failed = 04's 27 red fixtures + `test_md_lines_readers_on_f1_f11` + 3a + 3b. F1 (the 138/06 shape, reconstructed) on the base code gives 2 rows (`# 06`, a prose row with both spans merged), so `Verdict:`, `Sent back to:` and `Suite:` are invisible to the readers, which is the original error; at the head it gives 6 rows and the readers see `("PASS", "none")` and `["1 passed in 0.01s"]`.

Effect gate re-done (03 step 6, 04 T6), in my scratch worktree of 7201964 (full clone: `git rev-parse --is-shallow-repository` printed `false`). Base copy: `git show d89968e:scripts/check_pipeline.py > /tmp/scratch/i3-142-r1-t4i9d3m8/old_cp.py` (exit 0); neither file uses `__file__` (`grep -c` 0 and 0), so both read the same tree.

(b) Same tree, whole output, old against new:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 python3 /tmp/scratch/i3-142-r1-t4i9d3m8/old_cp.py > /tmp/scratch/i3-142-r1-t4i9d3m8/b_old.txt 2>&1; echo "old exit $?"
old exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-7t7b75h6 python3 scripts/check_pipeline.py > /tmp/scratch/i3-142-r1-t4i9d3m8/b_new.txt 2>&1; echo "new exit $?"
new exit 1
$ diff -u /tmp/scratch/i3-142-r1-t4i9d3m8/b_old.txt /tmp/scratch/i3-142-r1-t4i9d3m8/b_new.txt; echo "diff (b) exit $?"
diff (b) exit 0
$ wc -l /tmp/scratch/i3-142-r1-t4i9d3m8/b_old.txt /tmp/scratch/i3-142-r1-t4i9d3m8/b_new.txt
  172 /tmp/scratch/i3-142-r1-t4i9d3m8/b_old.txt
  172 /tmp/scratch/i3-142-r1-t4i9d3m8/b_new.txt
```
(c) before.txt (C5, 90746a8, read only) against my new output:
```
$ diff -u /tmp/scratch/orch-142-facts-tuz95hgm/before.txt /tmp/scratch/i3-142-r1-t4i9d3m8/b_new.txt
--- /tmp/scratch/orch-142-facts-tuz95hgm/before.txt	2026-12-09 08:34:53.354934299 +0000
+++ /tmp/scratch/i3-142-r1-t4i9d3m8/b_new.txt	2026-12-09 09:55:39.645359574 +0000
@@ -139,7 +139,7 @@
 139: complete (FULL)
 140: complete (FULL)
 141: complete (FULL)
-142: in progress (FULL: next 02)
+142: in progress (FULL: next 06)
 143: STUCK (FULL, opened 2026-11-30, 9 day(s) with request.md only)
 144: STUCK (FULL, opened 2026-11-30, 9 day(s) with request.md only)
 145: STUCK (FULL, opened 2026-11-30, 9 day(s) with request.md only)
```
The one changed line is 142's own (`next 02` -> `next 06`: 02, 03, 04 and 05 were committed since 90746a8). No other item's status or summary line moved. No stop condition of 03 step 6 holds.

(a) Rows, independent of I2's script: for every scoped file I compared the multiset of non-blank rows of the old and new `_md_lines`, listed every row only the new reader shows that starts with a reader label (or holds a pytest summary), and checked that every row only the old reader shows is still present, in order, in the new rows' text (none lost). Whole output (delimiters shown as OPENER/CLOSER):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 /tmp/scratch/i3-142-r1-t4i9d3m8/rowcheck.py /tmp/scratch/i3-142-r1-t4i9d3m8/old_cp.py
files 1271 files-with-change 34 rows-only-new 296 rows-only-old 74 badlen 0
HIT work/070/05-build-report.md - T22 `test_t22_total_line_inside_a_comment_does_not_count` (found by problem 3): with eac out
HIT work/077/03-handoff.md ## Removed claims out
HIT work/077/03-handoff.md ## Implementation map out
HIT work/077/03-handoff.md ### Decisions out
HIT work/077/03-handoff.md | 1 | tests/test_real_data_field.py t23 (L157-161): append to the i3 `must` list `"never u out
HIT work/139/01-research.md ## Findings (one claim per line, each with [source URL] or UNVERIFIED) out
HIT work/139/01-research.md ## Numbers used (show the math) out
HIT work/139/01-research.md ## Fit for a ~$3k account out
HIT work/139/01-research.md ## Open questions out
HIT work/139/02-improvements.md ## 3 ways FOR out
HIT work/139/02-improvements.md ## Findings by language out
HIT work/139/04-build-plan.md ## Extra research (with sources) out
HIT work/139/04-build-plan.md ## Files to create/change out
HIT work/139/04-build-plan.md ## Tests and checks out
HIT work/139/04-build-plan.md - Full suite: 0 failed. out
HIT work/139/04-build-plan.md ## Rule trace out
HIT work/139/04-build-plan.md ## Guardrail tests out
HIT work/139/04-build-plan.md ## Expected result out
HIT work/139/04-build-plan.md - Branch head: tests/test_md_comments.py passes with 0 problems over 18 files and 11 opene out
HIT work/139/04-build-plan.md ## Round 2 (2026-12-01, I1, after I2 stopped before building round 1) out
HIT work/139/04-build-plan.md Fit verdict: FIT WITH CHANGES (unchanged). Files planned: the same 2 (fixture and tests/te out
HIT work/139/04-build-plan.md ### What I2 found (relayed by the orchestrator; I2 wrote no file) out
old-only rows whose text is not kept in order in the new rows: 0
```
296 rows restored in 34 files (05: 204 restored + 92 restored-prefix-changed = 296, 34 of 1270 files; my file count is 1271 because 05 now exists), 0 lines one-way lost, and every scoped file has one row per line (`badlen 0`). The `rows-only-old` 74 are the base reader's merged rows (text across a dropped span joined into one row); each one's characters are all still in the new rows, in order. Reader-label hits: the `##`/`###` headings and the `Fit verdict:` row are in 01/02/03/04 files, whose only reader is `--log`'s first-line `Status:`/`Fit verdict:` (L2 of 139/03 and 139/04, visible in both readers, 03 step 6's first-line exception); the 077/03 `|` row is in a file no `conjuncts.py --check` command names; work/070/05 L179's `(27 passed)` is visible in both readers (05's reasoning holds); 139/04's "Full suite: 0 failed." is in an 04, not read for Suite. With (b) empty, no reader result moved.

Probes of the docstring claims at the head (multiple openers per line, double-backtick spans, unclosed span across lines, heading-line rule; delimiters shown as OPENER/CLOSER; script prints `_md_lines` rows and open_at_end):
~~~
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 /tmp/scratch/i3-142-r1-t4i9d3m8/probe.py 2>&1 | head -11
P1 two openers, 2nd closes next line -> ['a  b ', ' d', 'Verdict: PASS'] False
P2 three openers one line, middle in span -> ['x `OPENER` y z', 'Verdict: PASS'] False
P3 double-backtick span holding single-backtick opener -> ['`` a `OPENER` b `` c  e', 'Suite: 1 passed'] False
P4 double span not closed by single -> ['`` a ', '', ''] False
P5 unclosed span across lines (G1) -> ['x `a ', '', ''] False
P6 ATX heading, opener, closer next line -> ['# H OPENER x', 'Verdict: PASS', 'y CLOSER'] False
P7 ATX heading same-line comment -> ['## H  tail', 'Verdict: PASS'] False
P8 setext-like/para then heading closer line -> ['a OPENER b', '# c CLOSER', 'Verdict: PASS'] False
P9 block opener after inline unclosed -> ['a OPENER b', '', '', '', 'Suite: 1 passed'] False
P10 triple backticks inline span -> ['```a``` ', '', ''] False
P11 closer before opener same line -> ['x CLOSER y OPENER z', 'Verdict: PASS'] False
~~~
The same script's fuzz loop (seed 142, 200,000 random texts of 0-30 tokens from OPENER, CLOSER, 1-3 backticks, space, `a`, `#`, `## `, LF, blank line, `~~~`, 4 spaces, `-`, `>`, `!`) printed `fuzz ok 200000`: no RuntimeError or other exception, one row per `splitlines()` line every time.
pandoc 3.1.3 (`pandoc -f gfm -t html`, information only; not GitHub's renderer) on P1, P4, P6, P8 and P10 agrees with every row above: P1 hides from the second OPENER to the next line's CLOSER and shows `Verdict: PASS`; P4 (a double-backtick string with no equal-length closer is text) hides line 2; P6 renders `# H` with the OPENER as text and shows lines 2-3 (R-e2); P8 keeps the heading as a paragraph end, so the OPENER is text; P10 makes a code span of the triple backticks and hides lines 2-3. P5 is named gap G1 (a span across a line break), as 05's pandoc run already shows for F16.

Probe P (04 T8) re-run in my worktree: the 8c9d8b3 fixture copied over logs/recurring-issues.md, then restored with `git checkout HEAD -- logs/recurring-issues.md` (status then empty; delimiters shown as OPENER/CLOSER):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 -m pytest -q -p no:cacheprovider tests/test_md_comments.py 2>&1 | grep -E "^(FAILED|E  +AssertionError)|passed|failed"
E       AssertionError: logs/recurring-issues.md:6 OPENER never closed; hides L6-L175
E       AssertionError: logs/recurring-issues.md: no line equal to the closer
FAILED tests/test_md_comments.py::test_repo_markdown_comments_closed - Assert...
FAILED tests/test_md_comments.py::test_ri_headings_visible - assert ([7, 24, ...
FAILED tests/test_md_comments.py::test_closer_dropped_from_head_copy_hides_headings
3 failed, 54 passed in 1.49s
```
Same as 05: the 139 extra now fails with a message naming the file, not ValueError.

Mutants (step 3; my own runner only). Run with `scripts/mutants.py --ref 7201964`: 7201964 holds the build (e2a7919) and the whole 05 (items 053/124); the main checkout was clean before each run (`git status --porcelain | wc -l` printed 0) and each run's CLEAN line says `0 lines`. Row files `/tmp/scratch/i3-142-r1-t4i9d3m8/rows/run<n>.json`, written by `/tmp/scratch/i3-142-r1-t4i9d3m8/rows/mk.py`, which asserts that each anchor occurs exactly once in its file and differs from its replacement and compiles each mutated text with the builtin `compile()` (it printed `ok`). Rows: a sample of 05's rows (prefix `s-`, first cell the conjunct key where 05 ran one, else 05's hand id) and my own probes (prefix `o-`). Call A is 04 T7's selection (`--paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`), call B is `--paths tests/test_md_comments.py`. At most 4 rows per command.

Run 1, call A (09:57:52 to 09:58:10 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/mutants.py --ref 7201964 --rows /tmp/scratch/i3-142-r1-t4i9d3m8/rows/run1.json --scratch /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1
REF 7201964 = 72019640a86e37edc0594a1452ecaf1e7491caab
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 72019640a86e:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == 72019640a86e:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 72019640a86e:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == 72019640a86e:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == 72019640a86e:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1/tmph423ohsm/pyc-base-6ew8c61n
BASE exit 0 | 43 ids | 72019640a86e | 43 passed, 0 skipped
s-H12 KILLED | 3 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1/tmph423ohsm/pyc-0-bj3aqy10
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
s-cmp13-le KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1/tmph423ohsm/pyc-1-qeg6gkoh
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
o-e2-off KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1/tmph423ohsm/pyc-2-9ekopq52
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
o-bound-1 KILLED | 4 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-1/tmph423ohsm/pyc-3-r51yf20a
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at 72019640a86e
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Killer named in 04/05 (in failed set) | Failed |
|---|---|---|---|---|---|
| H12 | s-H12 | span branch `kept, i = kept + s[i:stop], stop` -> `return kept + s[i:], None` (reading stops after the first span) | KILLED 3 of 43 | F10: yes | F2, F4, F10 |
| _md_inline/cmp@+13.1:le | s-cmp13-le | `len(u[0]) == len(t[0])` -> `<=` (double-backtick span closed by a shorter string) | KILLED 1 of 43 | F31: yes | F31 |
| o-e2-off | o-e2-off | `x = None if ATX.match(s) else next(` -> `x = None if False else next(` (heading-line rule R-e2 off) | KILLED 1 of 43 | F26 (04 C1): yes | F26 |
| o-bound-1 | o-bound-1 | `for _ in range(len(s) + 1):` -> `range(len(s))` (loop bound one short) | KILLED 4 of 43 | F5 (blank line raises RuntimeError): yes | F5, F19, 3a, 3b |

Run 2, call A (multiple openers per line, unclosed span, double-backtick and heading probes):
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/mutants.py --ref 7201964 --rows /tmp/scratch/i3-142-r1-t4i9d3m8/rows/run2.json --scratch /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2
REF 7201964 = 72019640a86e37edc0594a1452ecaf1e7491caab
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 72019640a86e:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == 72019640a86e:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 72019640a86e:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == 72019640a86e:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == 72019640a86e:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2/tmpu_qhh83a/pyc-base-trl2bept
BASE exit 0 | 43 ids | 72019640a86e | 43 passed, 0 skipped
s-H13 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2/tmpu_qhh83a/pyc-0-y979cdy2
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
o-span-eol KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2/tmpu_qhh83a/pyc-1-e0vf89sl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
o-ticks-1 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2/tmpu_qhh83a/pyc-2-8y58tbwa
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
o-atx-eol KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-2/tmpu_qhh83a/pyc-3-1z688guu
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at 72019640a86e
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Killer named in 04/05 (in failed set) | Failed |
|---|---|---|---|---|---|
| H13 | s-H13 | `kept, i = kept + s[i:k], c + 3` -> `return kept + s[i:k], None` (no rescan after a same-line closer: several openers on one line) | KILLED 1 of 43 | F10: yes | F10 |
| o-span-eol | o-span-eol | `stop = t.end() if close is None else ...` -> `stop = len(s) if ...` (unmatched backtick treated as a span to the end of the line) | KILLED 1 of 43 | F4: yes | F4 |
| o-ticks-1 | o-ticks-1 | `TICKS` pattern backtick-plus -> one backtick (double-backtick strings split) | KILLED 1 of 43 | F3: yes | F3 |
| o-atx-eol | o-atx-eol | `ATX` `(?:[ \t]\|$)` -> `(?:[ \t])` (a bare `##` line no longer ends the paragraph) | KILLED 1 of 43 | F21: yes | F21 |

Run 3, call A (05 sample: paragraph end, fence order, unclosed block, kept-empty rows):
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/mutants.py --ref 7201964 --rows /tmp/scratch/i3-142-r1-t4i9d3m8/rows/run3.json --scratch /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3
REF 7201964 = 72019640a86e37edc0594a1452ecaf1e7491caab
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 72019640a86e:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == 72019640a86e:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 72019640a86e:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == 72019640a86e:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == 72019640a86e:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3/tmpxqg3af0i/pyc-base-fxaubndk
BASE exit 0 | 43 ids | 72019640a86e | 43 passed, 0 skipped
s-pe-blank KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3/tmpxqg3af0i/pyc-0-wczrj_h5
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
s-H10 KILLED | 3 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3/tmpxqg3af0i/pyc-1-pxwap34x
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
s-x-isnot KILLED | 8 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3/tmpxqg3af0i/pyc-2-6jchc6h2
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
s-H7 KILLED | 11 failed of 43 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-3/tmpxqg3af0i/pyc-3-2t67tnh1
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at 72019640a86e
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Killer named in 04/05 (in failed set) | Failed |
|---|---|---|---|---|---|
| _para_end/opnd@+3.1:drop | s-pe-blank | `not line.strip(" \t") or` dropped (blank line no paragraph end) | KILLED 1 of 43 | F5: yes | F5 |
| H10 | s-H10 | `if char is not None:` -> `if char is not None and not BLOCK_OPEN.match(line):` (comment check before fence) | KILLED 3 of 43 | F6: yes | F6, F25, F35 |
| _md_lines/cmp@+67.1:is-not | s-x-isnot | `if x is None:` -> `if x is not None:` (unclosed block read as closed) | KILLED 8 of 43 | F9, F11: yes | F7, F8, F9, F11, F18, F34, F36, readers_on_f1_f11 |
| H7 | s-H7 | `(end[0] - j - 1)` -> `(end[0] - j)` (one extra empty row) | KILLED 11 of 43 | F11, 3a: yes | F2, F4, F7, F8, F11, F20, F23, F28, F38, readers_on_f1_f11, 3a |

Run 4, call B (05 sample M15b, M20 and my probes of Deviation 4's NOT LISTED kinds): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/mutants.py --ref 7201964 --rows /tmp/scratch/i3-142-r1-t4i9d3m8/rows/run4.json --scratch /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4 --timeout 300 --paths tests/test_md_comments.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4
REF 7201964 = 72019640a86e37edc0594a1452ecaf1e7491caab
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 72019640a86e:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 72019640a86e:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == 72019640a86e:tests/test_md_comments.py
CLEAN 0 lines
SELECT tests/test_md_comments.py
ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4/tmppsug0bec/pyc-base-t3np7g_h
BASE exit 0 | 57 ids | 72019640a86e | 57 passed, 0 skipped
s-M15b KILLED | 9 failed of 57 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4/tmppsug0bec/pyc-0-n3f3tdgv
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_md_comments::test_missing_inputs[empty_audit]
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
    FAILED tests.test_md_comments::test_missing_inputs[no_ri_file]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
s-M20 KILLED | 1 failed of 57 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4/tmppsug0bec/pyc-1-e9j6i2ri
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
RESTORED tests/test_md_comments.py sha256 4e86b7517004
o-files-slice KILLED | 3 failed of 57 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4/tmppsug0bec/pyc-2-yfwl9ph2
    FAILED tests.test_md_comments::test_claude_md_dirs_in_scope
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
o-append-msg KILLED | 4 failed of 57 ids | ENV True /tmp/scratch/i3-142-r1-t4i9d3m8/mut-4/tmppsug0bec/pyc-3-1p880yej
    FAILED tests.test_md_comments::test_missing_inputs[empty_audit]
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[empty_work]
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
RESTORED tests/test_md_comments.py sha256 4e86b7517004
ROWS 4
mutants exit 0
```

Mutant base: 57 ids at 72019640a86e
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Killer named in 04/05 (in failed set) | Failed |
|---|---|---|---|---|---|
| M15b | s-M15b | `("work", "*/*.md")` -> `("work", "*.md")` | KILLED 9 of 57 | test_repo_markdown_comments_closed: yes | 3a, 3b, MISSING empty_audit, empty_dir, missing_dir, no_ri_file, R, worktrees, SP |
| M20 | s-M20 | `if not found:` -> `if not found and (root / d).is_dir():` | KILLED 1 of 57 | MISSING[missing_dir]: yes | missing_dir |
| o-files-slice | o-files-slice | `files += found` -> `files += found[1:]` (augassign/subscript, Deviation 4) | KILLED 3 of 57 | test_scope_pins (05's reason): yes | claude_md_dirs, worktrees, SP |
| o-append-msg | o-append-msg | `f"no files under {d}"` -> `f"no files under {pattern}"` (other-call argument, Deviation 4) | KILLED 4 of 57 | MISSING cases: yes | empty_audit, empty_dir, empty_work, missing_dir |

All 16 rows KILLED, 0 SURVIVED, 0 ERROR; every row's 04/05-named killer is in its failed set. Short names in the Failed column: `F<n>` = test_md_lines_comment_rules[F<n>], 3a/3b = test_md_lines_keeps_line_numbers / test_md_lines_agrees_with_comment_scan, R = test_repo_markdown_comments_closed, SP = test_scope_pins, worktrees = test_scope_ignores_worktrees, claude_md_dirs = test_claude_md_dirs_in_scope.

RI-002 default probe: not applicable. This build removes no default and adds no numeric default (05 grep reasons above); the closest fail-closed shape, "an unclosed block comment hides to the last line" (R-c), is pinned by s-x-isnot (KILLED 8). RI-001 feasibility tests: the scope floors are re-run (`test_scope_pins` and `test_repo_markdown_comments_closed` pass in my run: 1133 work, 120 audit, 20 new openers, all at or over 1129 / 120 / 20, the counts 03/04 cite).

Compound checks (item 125), `--check` on 05 for each 04 target, whole outputs:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _fence_open --check work/142/05-build-report.md; echo "exit $?"
_fence_open/call@+3.1:to-match FENCE_OPEN.fullmatch(line)
_fence_open/call@+3.1:to-search FENCE_OPEN.fullmatch(line)
_fence_open/and@+4.1:swap m and not (m[1][0] == "`" and "`" in m[2])
_fence_open/opnd@+4.1:drop m
_fence_open/opnd@+4.2:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/not@+4.1:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/and@+4.2:swap m[1][0] == "`" and "`" in m[2]
_fence_open/opnd@+4.3:drop m[1][0] == "`"
_fence_open/cmp@+4.1:ne m[1][0] == "`"
_fence_open/opnd@+4.4:drop "`" in m[2]
_fence_open/cmp@+4.2:not-in "`" in m[2]
_fence_open/np@FENCE_OPEN.1:hand  {0,3}(`{3,}|~{3,})(.*) ({ at 1)
NOT LISTED other-call 1
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 6
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _para_end --check work/142/05-build-report.md; echo "exit $?"
_para_end/or@+3.1:swap not line.strip(" \t") or _fence_open(line) or BLOCK_OPEN.match(line) or ATX.match(line)
_para_end/opnd@+3.1:drop not line.strip(" \t")
_para_end/not@+3.1:drop not line.strip(" \t")
_para_end/opnd@+3.2:drop _fence_open(line)
_para_end/opnd@+3.3:drop BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-fullmatch BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-search BLOCK_OPEN.match(line)
_para_end/opnd@+3.4:drop ATX.match(line)
_para_end/call@+3.2:to-fullmatch ATX.match(line)
_para_end/call@+3.2:to-search ATX.match(line)
_para_end/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
_para_end/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _md_inline --check work/142/05-build-report.md; echo "exit $?"
_md_inline/call@+11.1:to-fullmatch TICKS.search(s, i)
_md_inline/call@+11.1:to-match TICKS.search(s, i)
_md_inline/and@+12.1:swap t is not None and (k == -1 or t.start() < k)
_md_inline/opnd@+12.1:drop t is not None
_md_inline/cmp@+12.1:is t is not None
_md_inline/opnd@+12.2:drop k == -1 or t.start() < k
_md_inline/or@+12.1:swap k == -1 or t.start() < k
_md_inline/opnd@+12.3:drop k == -1
_md_inline/cmp@+12.2:ne k == -1
_md_inline/cmp@+12.2:le k == -1
_md_inline/cmp@+12.2:ge k == -1
_md_inline/opnd@+12.4:drop t.start() < k
_md_inline/cmp@+12.3:le t.start() < k
_md_inline/cmp@+12.3:ge t.start() < k
_md_inline/cmp@+13.1:ne len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:le len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:ge len(u[0]) == len(t[0])
_md_inline/cmp@+14.1:is-not close is None
_md_inline/cmp@+16.1:ne k == -1
_md_inline/cmp@+16.1:le k == -1
_md_inline/cmp@+16.1:ge k == -1
_md_inline/cmp@+18.1:eq (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:lt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:gt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/call@+21.1:to-fullmatch ATX.match(s)
_md_inline/call@+21.1:to-search ATX.match(s)
_md_inline/or@+22.1:swap _para_end(lines[x]) or MD_CLOSE in lines[x]
_md_inline/opnd@+22.1:drop _para_end(lines[x])
_md_inline/opnd@+22.2:drop MD_CLOSE in lines[x]
_md_inline/cmp@+22.1:not-in MD_CLOSE in lines[x]
_md_inline/and@+23.1:swap x is not None and not _para_end(lines[x])
_md_inline/opnd@+23.1:drop x is not None
_md_inline/cmp@+23.1:is x is not None
_md_inline/opnd@+23.2:drop not _para_end(lines[x])
_md_inline/not@+23.1:drop not _para_end(lines[x])
_md_inline/re@TICKS.1:drop `+
_md_inline/re@TICKS.1:star `+
_md_inline/re@TICKS.1:opt `+
_md_inline/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 19
NOT LISTED subscript 12
NOT LISTED binop 12
NOT LISTED augassign 0
NOT LISTED int-constant 12
CONJUNCTS 39
CHECK 39 of 39 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _md_lines --check work/142/05-build-report.md; echo "exit $?"
_md_lines/cmp@+42.1:le j < len(lines)
_md_lines/cmp@+42.1:ge j < len(lines)
_md_lines/cmp@+44.1:is char is not None
_md_lines/call@+45.1:to-match re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+45.1:to-search re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+52.1:to-fullmatch BLOCK_OPEN.match(line)
_md_lines/call@+52.1:to-search BLOCK_OPEN.match(line)
_md_lines/cmp@+53.1:is fence is not None
_md_lines/cmp@+58.1:is-not m is None
_md_lines/cmp@+63.1:eq c != -1
_md_lines/cmp@+63.1:lt c != -1
_md_lines/cmp@+63.1:gt c != -1
_md_lines/cmp@+66.1:not-in MD_CLOSE in lines[x]
_md_lines/cmp@+67.1:is-not x is None
_md_lines/cmp@+71.1:is end is not None
_md_lines/cmp@+77.1:is char is not None
_md_lines/np@+45.1:hand re.fullmatch argument is not a str literal
_md_lines/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
NOT LISTED other-call 18
NOT LISTED subscript 9
NOT LISTED binop 13
NOT LISTED augassign 5
NOT LISTED int-constant 17
CONJUNCTS 18
CHECK 18 of 18 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py tests/test_md_comments.py scope_files --check work/142/05-build-report.md; echo "exit $?"
scope_files/test@+4.1:negate ri.is_file()
scope_files/not@+10.1:drop not found
NOT LISTED other-call 6
NOT LISTED subscript 0
NOT LISTED binop 2
NOT LISTED augassign 1
NOT LISTED int-constant 0
CONJUNCTS 2
CHECK 2 of 2 listed covered, 0 missing, 0 unknown
exit 0
```
All five exit 0, every listed key covered (12, 12, 39, 18, 2).

`--check` on this 06 (my sample only, so most keys are MISSING by design; the three sampled conjunct keys are covered by my rows above):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _fence_open --check work/142/06-verification.md; echo "exit $?"
_fence_open/call@+3.1:to-match FENCE_OPEN.fullmatch(line)
_fence_open/call@+3.1:to-search FENCE_OPEN.fullmatch(line)
_fence_open/and@+4.1:swap m and not (m[1][0] == "`" and "`" in m[2])
_fence_open/opnd@+4.1:drop m
_fence_open/opnd@+4.2:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/not@+4.1:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/and@+4.2:swap m[1][0] == "`" and "`" in m[2]
_fence_open/opnd@+4.3:drop m[1][0] == "`"
_fence_open/cmp@+4.1:ne m[1][0] == "`"
_fence_open/opnd@+4.4:drop "`" in m[2]
_fence_open/cmp@+4.2:not-in "`" in m[2]
_fence_open/np@FENCE_OPEN.1:hand  {0,3}(`{3,}|~{3,})(.*) ({ at 1)
NOT LISTED other-call 1
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 6
CONJUNCTS 12
MISSING _fence_open/call@+3.1:to-match
MISSING _fence_open/call@+3.1:to-search
MISSING _fence_open/and@+4.1:swap
MISSING _fence_open/opnd@+4.1:drop
MISSING _fence_open/opnd@+4.2:drop
MISSING _fence_open/not@+4.1:drop
MISSING _fence_open/and@+4.2:swap
MISSING _fence_open/opnd@+4.3:drop
MISSING _fence_open/cmp@+4.1:ne
MISSING _fence_open/opnd@+4.4:drop
MISSING _fence_open/cmp@+4.2:not-in
MISSING _fence_open/np@FENCE_OPEN.1:hand
CHECK 0 of 12 listed covered, 12 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _para_end --check work/142/06-verification.md; echo "exit $?"
_para_end/or@+3.1:swap not line.strip(" \t") or _fence_open(line) or BLOCK_OPEN.match(line) or ATX.match(line)
_para_end/opnd@+3.1:drop not line.strip(" \t")
_para_end/not@+3.1:drop not line.strip(" \t")
_para_end/opnd@+3.2:drop _fence_open(line)
_para_end/opnd@+3.3:drop BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-fullmatch BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-search BLOCK_OPEN.match(line)
_para_end/opnd@+3.4:drop ATX.match(line)
_para_end/call@+3.2:to-fullmatch ATX.match(line)
_para_end/call@+3.2:to-search ATX.match(line)
_para_end/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
_para_end/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
MISSING _para_end/or@+3.1:swap
MISSING _para_end/not@+3.1:drop
MISSING _para_end/opnd@+3.2:drop
MISSING _para_end/opnd@+3.3:drop
MISSING _para_end/call@+3.1:to-fullmatch
MISSING _para_end/call@+3.1:to-search
MISSING _para_end/opnd@+3.4:drop
MISSING _para_end/call@+3.2:to-fullmatch
MISSING _para_end/call@+3.2:to-search
MISSING _para_end/np@BLOCK_OPEN.1:hand
MISSING _para_end/np@ATX.1:hand
CHECK 1 of 12 listed covered, 11 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _md_inline --check work/142/06-verification.md; echo "exit $?"
_md_inline/call@+11.1:to-fullmatch TICKS.search(s, i)
_md_inline/call@+11.1:to-match TICKS.search(s, i)
_md_inline/and@+12.1:swap t is not None and (k == -1 or t.start() < k)
_md_inline/opnd@+12.1:drop t is not None
_md_inline/cmp@+12.1:is t is not None
_md_inline/opnd@+12.2:drop k == -1 or t.start() < k
_md_inline/or@+12.1:swap k == -1 or t.start() < k
_md_inline/opnd@+12.3:drop k == -1
_md_inline/cmp@+12.2:ne k == -1
_md_inline/cmp@+12.2:le k == -1
_md_inline/cmp@+12.2:ge k == -1
_md_inline/opnd@+12.4:drop t.start() < k
_md_inline/cmp@+12.3:le t.start() < k
_md_inline/cmp@+12.3:ge t.start() < k
_md_inline/cmp@+13.1:ne len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:le len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:ge len(u[0]) == len(t[0])
_md_inline/cmp@+14.1:is-not close is None
_md_inline/cmp@+16.1:ne k == -1
_md_inline/cmp@+16.1:le k == -1
_md_inline/cmp@+16.1:ge k == -1
_md_inline/cmp@+18.1:eq (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:lt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:gt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/call@+21.1:to-fullmatch ATX.match(s)
_md_inline/call@+21.1:to-search ATX.match(s)
_md_inline/or@+22.1:swap _para_end(lines[x]) or MD_CLOSE in lines[x]
_md_inline/opnd@+22.1:drop _para_end(lines[x])
_md_inline/opnd@+22.2:drop MD_CLOSE in lines[x]
_md_inline/cmp@+22.1:not-in MD_CLOSE in lines[x]
_md_inline/and@+23.1:swap x is not None and not _para_end(lines[x])
_md_inline/opnd@+23.1:drop x is not None
_md_inline/cmp@+23.1:is x is not None
_md_inline/opnd@+23.2:drop not _para_end(lines[x])
_md_inline/not@+23.1:drop not _para_end(lines[x])
_md_inline/re@TICKS.1:drop `+
_md_inline/re@TICKS.1:star `+
_md_inline/re@TICKS.1:opt `+
_md_inline/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 19
NOT LISTED subscript 12
NOT LISTED binop 12
NOT LISTED augassign 0
NOT LISTED int-constant 12
CONJUNCTS 39
MISSING _md_inline/call@+11.1:to-fullmatch
MISSING _md_inline/call@+11.1:to-match
MISSING _md_inline/and@+12.1:swap
MISSING _md_inline/opnd@+12.1:drop
MISSING _md_inline/cmp@+12.1:is
MISSING _md_inline/opnd@+12.2:drop
MISSING _md_inline/or@+12.1:swap
MISSING _md_inline/opnd@+12.3:drop
MISSING _md_inline/cmp@+12.2:ne
MISSING _md_inline/cmp@+12.2:le
MISSING _md_inline/cmp@+12.2:ge
MISSING _md_inline/opnd@+12.4:drop
MISSING _md_inline/cmp@+12.3:le
MISSING _md_inline/cmp@+12.3:ge
MISSING _md_inline/cmp@+13.1:ne
MISSING _md_inline/cmp@+13.1:ge
MISSING _md_inline/cmp@+14.1:is-not
MISSING _md_inline/cmp@+16.1:ne
MISSING _md_inline/cmp@+16.1:le
MISSING _md_inline/cmp@+16.1:ge
MISSING _md_inline/cmp@+18.1:eq
MISSING _md_inline/cmp@+18.1:lt
MISSING _md_inline/cmp@+18.1:gt
MISSING _md_inline/call@+21.1:to-fullmatch
MISSING _md_inline/call@+21.1:to-search
MISSING _md_inline/or@+22.1:swap
MISSING _md_inline/opnd@+22.1:drop
MISSING _md_inline/opnd@+22.2:drop
MISSING _md_inline/cmp@+22.1:not-in
MISSING _md_inline/and@+23.1:swap
MISSING _md_inline/opnd@+23.1:drop
MISSING _md_inline/cmp@+23.1:is
MISSING _md_inline/opnd@+23.2:drop
MISSING _md_inline/not@+23.1:drop
MISSING _md_inline/re@TICKS.1:drop
MISSING _md_inline/re@TICKS.1:star
MISSING _md_inline/re@TICKS.1:opt
MISSING _md_inline/np@ATX.1:hand
CHECK 1 of 39 listed covered, 38 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py scripts/check_pipeline.py _md_lines --check work/142/06-verification.md; echo "exit $?"
_md_lines/cmp@+42.1:le j < len(lines)
_md_lines/cmp@+42.1:ge j < len(lines)
_md_lines/cmp@+44.1:is char is not None
_md_lines/call@+45.1:to-match re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+45.1:to-search re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+52.1:to-fullmatch BLOCK_OPEN.match(line)
_md_lines/call@+52.1:to-search BLOCK_OPEN.match(line)
_md_lines/cmp@+53.1:is fence is not None
_md_lines/cmp@+58.1:is-not m is None
_md_lines/cmp@+63.1:eq c != -1
_md_lines/cmp@+63.1:lt c != -1
_md_lines/cmp@+63.1:gt c != -1
_md_lines/cmp@+66.1:not-in MD_CLOSE in lines[x]
_md_lines/cmp@+67.1:is-not x is None
_md_lines/cmp@+71.1:is end is not None
_md_lines/cmp@+77.1:is char is not None
_md_lines/np@+45.1:hand re.fullmatch argument is not a str literal
_md_lines/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
NOT LISTED other-call 18
NOT LISTED subscript 9
NOT LISTED binop 13
NOT LISTED augassign 5
NOT LISTED int-constant 17
CONJUNCTS 18
MISSING _md_lines/cmp@+42.1:le
MISSING _md_lines/cmp@+42.1:ge
MISSING _md_lines/cmp@+44.1:is
MISSING _md_lines/call@+45.1:to-match
MISSING _md_lines/call@+45.1:to-search
MISSING _md_lines/call@+52.1:to-fullmatch
MISSING _md_lines/call@+52.1:to-search
MISSING _md_lines/cmp@+53.1:is
MISSING _md_lines/cmp@+58.1:is-not
MISSING _md_lines/cmp@+63.1:eq
MISSING _md_lines/cmp@+63.1:lt
MISSING _md_lines/cmp@+63.1:gt
MISSING _md_lines/cmp@+66.1:not-in
MISSING _md_lines/cmp@+71.1:is
MISSING _md_lines/cmp@+77.1:is
MISSING _md_lines/np@+45.1:hand
MISSING _md_lines/np@BLOCK_OPEN.1:hand
CHECK 1 of 18 listed covered, 17 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-142-r1-t4i9d3m8/pyc-bkhazcz7 python3 scripts/conjuncts.py tests/test_md_comments.py scope_files --check work/142/06-verification.md; echo "exit $?"
scope_files/test@+4.1:negate ri.is_file()
scope_files/not@+10.1:drop not found
NOT LISTED other-call 6
NOT LISTED subscript 0
NOT LISTED binop 2
NOT LISTED augassign 1
NOT LISTED int-constant 0
CONJUNCTS 2
MISSING scope_files/test@+4.1:negate
MISSING scope_files/not@+10.1:drop
CHECK 0 of 2 listed covered, 2 missing, 0 unknown
exit 1
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat d89968e 7201964`: logs/implementation/2026-12-09.md, scripts/check_pipeline.py, tests/test_md_comments.py, tests/test_pipeline_check.py, work/142/05-build-report.md; no ccbot/realtest.py, TRIGGER or TRIGGER_DIRS file, so no head run is needed)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (open or ESCALATED); also RI-002, RI-006, RI-008, RI-012, RI-013, RI-015
- RI-001 (ESCALATED): every count the build relies on is measured and re-run by me (scope 1253 / 20 openers, pins 1129 / 120, G7 list of 10 with the cause of the 10th, 296 restored rows in 34 files). The new ATX window has a fixture on each side (F21, F22 ends; F23, F28 non-ends) and my o-atx-eol and o-e2-off mutants are KILLED.
- RI-014 (OPEN): the effect gate ran in a full clone (`is-shallow-repository` false); old and new outputs are byte-equal.
- RI-016 (OPEN): all my mutants went through scripts/mutants.py at 7201964 with sha256 FILE lines, CLEAN 0 and BASE exit 0, same ids in every row; the loop bound turns a looping mutant into a failure, not a timeout (o-bound-1 shows the bound is tight).
- RI-017 (OPEN, this item): the fix and the widened guardrail are in place (red run 30 failed on the base, all pass at head; scope now work/*/*.md and logs/audit/*.md). This 06 holds no literal OPENER or CLOSER (`grep -c` 0 before commit), so the widened test and the new reader both read it whole.
- RI-002: no absent input becomes a pass: missing or empty scope dirs fail with `no files under <dir>` (M20, o-append-msg KILLED); an unclosed block hides to the end (s-x-isnot KILLED).
- RI-006: every `Mutant rows:` and `Mutant base:` value above is copied from its fenced ROWS/BASE line; 05's 97 rows are my tally of its 25 ROWS lines and of its table rows (both 97).
- RI-008: compile test ran on python3.11 (3.10 absent), passed; walrus and f-strings are 3.8+.
- RI-012: the new code classifies text by delimiter matching; negatives with the pattern inside other text are in the fixtures (OPENER inside a code span F1, F3, F10, F31, F32; `#` mid-line F28; 4-space indented opener F15, F19; BOM F40) and in my probes P2, P3. Not a reply/status classifier.
- RI-013: effect judged by whole-output diffs ((b) empty, (c) only 142's own line), not by picked fields.
- RI-015: every python3 and pytest command carried `PYTHONDONTWRITEBYTECODE=1` and a `pyc-` dir from mkdtemp (check lines above), except one stdlib-only `python3 -I -B -c` listing, after which I made a new pyc dir for all later probe and mutant runs.
Item 062 (replay pickers) and the 001 rule-text duty do not apply: no simulator, no ccbot/config, no rule a person follows changes (no .claude/ or templates/ edit; the only new writing duty, 04 C6, is kept by 05 and this file).

## Pipeline line (step 2)
check_pipeline line: `142: awaiting A1 (FULL)` (run after this 06, 07 and my `--log` line `10:03 | I3 | 142 | PASS | sent to audit: yes`; exit 1 from other items: `STUCK: 143, 144, 145`, `I3 FAIL: 122`, `LOOP LIMIT: 122`; also `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `UNCOMMITTED STEP: none`, `STASH: none`, `SKIPPED: none`). The base reader (`/tmp/scratch/i3-142-r1-t4i9d3m8/old_cp.py`, d89968e) run on the same tree at that moment gives byte-equal output (`diff -u` exit 0), so this 06 reads the same under both readers.

## Sent back / sent to Audit
PASS, round 1. Sent to Audit: work/142/07-audit-task.md. Nothing sent back. Notes for A1 (not send-backs): 03's G7 "9 files, 11 occurrences" is 9 files and 18 characters, plus 142/04 itself (10 files printed by the test); the Scope docstring line in tests/test_md_comments.py is long; 05's 97 rows and my 16 rows are all KILLED.
