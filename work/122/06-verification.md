# 06 Verification - 122
Verdict: FAIL (round 4; earlier rounds: FAIL r1, PASS r2, FAIL r3)
Sent back to: I2
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_

Inside the scratch dir is one detached worktree `wt` at the head 257f41c (I2's build commit). Before the first mutant I checked that all 7 built files are present there and byte-equal to 257f41c (`git cat-file -e` + `cmp`, each file holds its `item 122` lines: check_pipeline.py 14, test_pipeline_check.py 23, the 5 template/agent files 1 each; `git status --porcelain` 0 lines). The full suite ran first; mutants ran only after it finished. Each run has its own `pyc-*` dir. My runners are `runner.py` (9 mutants) and `runner2.py` (the two survivors against the whole pipeline test files), both in the scratch dir; each restores scripts/check_pipeline.py from `orig/` and checks it equals the original. In the main checkout I ran only check_handoff, check_pipeline (step 2 and `--log`), read-only `mutant_rows_problems` calls on files and commit_step; no tests, because item 123's I2 is editing there. No `git stash`.

## I1 audit (plan vs research)
04 follows 03's map steps 1-8, rules a-h and fixtures (a)-(s). Its Rule trace covers every map step, rule a-h, the order rule, the unreadable rule, Q1-Q6, the follow-ups (DROPPED as out of scope, per 03) and the Notes for I1. The cutoff stays 124 (03 Q4). Each addition is declared under "Changes to 03" with its reason and source:
- C1 (existing fixtures at ID >= 124): sourced by Grep of `_scratch_line` call sites; I2 measured it (N0 159 failed without the helper).
- C2 (marker ordinal instead of a line number): reasoned from `_md_lines` dropping HTML comments first, with a measured count (0 multi-line comment openers).
- C3 (ASCII digits): sourced (CPython re docs, `\d` is any Unicode decimal digit).
- C4 (own unreadable entry): from the code, 089's 05 entry exists only on the Suite path.
- C5 (SE_CASES for the new `elif unsure` branch): the item 101 pattern, RI-014.
- C6 (06 quotes 05's ROWS in prose): needed so a correct 06 is not flagged.
- C7 (fixtures t-w): extra conjunct fixtures.
The GFM Example 202/203 points are sourced (re-fetched URL) and the 203 gap is stated as a known gap, not a rule. None of 03's removed claims (01 F20 second half) appears in 04. No 001 rule changes. Nothing unsourced.

## I2 audit (build vs plan)
I compared `git diff 257f41c^ 257f41c` with 04 line by line:
- scripts/check_pipeline.py: `MUTANT_ROWS_FROM = 124` after `ROUND_BUILD_FROM` with the plan's comment. `MUTANT_ROWS_VALUE`, `ROWS_LINE`, `TABLE_DELIM` have the plan's exact patterns and are used with `.fullmatch` only. `mutant_rows_problems` implements rules a-h with C2's eight entry texts, word for word; b/c return alone; first cell split on `(?<!\\)\|`; int compare. The `incomplete()` block sits after the SCRATCH block, before the verdict block, and gates exactly as SCRATCH (`_rule_seen(..., "MUTANT_ROWS_FROM", env)`, False → not_seen pair `no Mutant rows check`, `elif unsure` → unchecked, else missing + sha7). One compare site. Docstrings: module paragraph after 082, `incomplete()` sentence and the unchecked list, and the 088 cost sentence (05 Deviation 5, doc only).
- Deviation 2 (rule d returns alone) matches 03's fixture (h) "rule d entry" and is fine. Deviations 1, 3, 4, 6 are justified: v2/v3 + m18 make m14 killable (I confirmed `[1-9]\d*` cannot be killed by `٣` alone); the template order lets a filled marker sit right above its table.
- tests: `_mutant_line` + `_scratch_line` (C1); T1 25 params + (s); T2-T8 as planned; SITE_ROWS 18 (17 + 1); S7, `test_unreadable_06`, `test_unreadable_05_at_suite_check` have extended expected texts and no assert removed.
- templates (3) and agent files (2): each has the planned line or sentence, once (T7 pins). They are RULE_PATHS edits and need the person's OK in PR review.
- Connectivity (re-done): `mutant_rows_problems` is called by `incomplete()` (my x4/x5 mutants on that block fail T3/T4 through the CLI) and by T1/T6; the three regexes are read inside it (x3); `_mutant_line` is read by `_scratch_line` (I2's N0 run: 159 failures without it). Every branch ends in an entry or []. No TODO in the added lines.
- Grep reasons in 05: ccbot/ is unchanged (`git diff --stat 257f41c^ 257f41c -- ccbot/` empty), so the 38 grep hits are old; the reason holds. No data window in this item, so no data-hole edge check applies; the table-end edge (EOF vs blank vs a non-pipe line) is covered by fixtures (a), (p).
- RI-012 negatives present: (n) `x ROWS 3` in a fence, (m) an "out" `ROWS 3`, (v)/(v2)/(v3) non-ASCII digits. Present, so no item-059 FAIL.
- No 001 rule the person follows changes; no simulator/replay of the bot's pickers (item 062 n/a).

**Problem found (FAIL, to I2).** 04's Compound checks line says: "one mutant per conjunct of `mutant_rows_problems` and of the `incomplete()` block ... each with the fixture it fails. None is declared equivalent. If I2 finds one, 05 states the reason and a pin test". My mutants x6 and x7 below are conjuncts of `mutant_rows_problems` that no test kills, not in T1 only but in all 725 tests of tests/test_pipeline_check.py and tests/test_real_data_field.py:
1. x6, the "other marker" half of rule d (`len(markers) > 1 or found` → `found`). Unmutated, `Mutant rows: none (a)` + `Mutant rows: none (b)` gives `["05 has 'Mutant rows: none' and mutant rows (item 122)"]`. Under the mutant it gives `[]`: a fail-open (RI-002 shape). 03 rule d names "any other marker"; only the ROWS half has a fixture, (h). Fix: a fixture with two `none` markers and no ROWS line → `[MR_D]` (and optionally `none` + a count marker with no ROWS line).
2. x7, the header-is-a-pipe-line conjunct of rule e (`rows[k][0].startswith("|")` dropped). Unmutated, `Mutant rows: 2`, blank, `prose line`, `|---|---|`, two `|` body rows, blank, fenced `ROWS 2` gives the e1 entry `is not followed by a table`. Under the mutant it gives `[]`: a prose line is accepted as the header. Fix: a fixture of that shape → `[_mr_e1(2)]`.
3. Equivalent, needs only a stated reason (04 says 05 states it): x8, the body-line state check (`rows[k][1] == "out"` in the body loop) dropped. It survives because a `|` run from an "out" line can reach an "in" line only through a "mark" line, and a fence line never starts with `|` (`_md_lines`, FENCE_OPEN). Same for the delimiter row's `rows[k + 1][1] == "out"`. 05 should list these as equivalent with that reason, or add a pin.
Add the new fixtures to T1, add rows for x6/x7 to 05's mutant table under a new `Mutant rows:` marker from the runner's ROWS line (round 2 section), and re-run the suite.

## Tests re-run (output)
Full suite in the scratch worktree at 257f41c, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`, last line as printed:
```
1252 passed, 1 skipped in 250.08s (0:04:10)
```
Same counts as 05's Suite line (1252 passed, 1 skipped). Oldest-Python check: python3.11 is on PATH, python3.10 is not (`which` found only /usr/bin/python3.11); `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran (`1 passed in 0.22s`), so it compiled with 3.11, not skipped. The item's tests alone (`-k "mutant_rows or site_census or from_site or shallow_elif"`): `74 passed, 1179 deselected in 12.10s`.

check_handoff (main checkout, exit 0):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 70
totals line: 70 rows -> 59 as-is, 10 fixed, 1 removed
PASS
```

Guardrail would have caught the original error (BUG, step 3). `mutant_rows_problems` on the real work/114/05-build-report.md with `Mutant rows: 24` + a blank line above its one mutant-table header (the typed 24 of the RI-006 occurrence 2), and for contrast with the true count 23:
```
114 replay ["05 'Mutant rows: 24' (marker 1), table has 23 body rows (item 122)", "05 has 1 'Mutant rows:' count line(s) and 0 fenced ROWS line(s) (item 122)"]
114 replay with 23 ["05 has 1 'Mutant rows:' count line(s) and 0 fenced ROWS line(s) (item 122)"]
```
So the typed 24 is flagged against the 23-row table, and even the right count is flagged because 114's runner printed no ROWS line. Both fix and guardrail are in place (the check plus T6 r1 and the template/agent lines); the RI-002 probe for this item is my x2 (rule b made to return `[]`, a fail-open default): killed by fixture (f).

T11, `mutant_rows_problems` output for 122's own files (from the scratch worktree's module, on the files in the main checkout; 122 < 124, so check_pipeline does not check them). 05's runner line in 05 says ROWS 18 OK 18, above I2's 18-row table:
```
05 []
06 []
```
The 06 result is for this file as committed (re-run after the last edit).

Mutants (I3's own; runner `runner.py` in the scratch dir, one targeted test each, with `-x`). RI-015 env check, printed per row in the ENV column (fresh pyc dir per run), e.g. for BUILD:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-BUILD-suqt0pi_
```
x1-x5 and x9 redo I2's m1, m2, m5, m9, m10 and the h2 compare in my own runner; x6-x8 are conjuncts I2 did not mutate.

Mutant rows: 9

| Id | Mutant | Test run | Outcome |
|---|---|---|---|
| x1 | e2 `len(body) != n` → `==` | test_mutant_rows_fixtures[b] | KILLED |
| x2 | rule b returns `[]` | test_mutant_rows_fixtures[f] | KILLED |
| x3 | `ROWS_LINE.fullmatch` → `.search` | test_mutant_rows_fixtures[n] | KILLED |
| x4 | cutoff `>=` → `>` | test_mutant_rows_cutoff_boundary[FROM] | KILLED |
| x5 | gate removed (`seen, sha7 = None, ""`) | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | KILLED |
| x6 | rule d `len(markers) > 1 or found` → `found` | test_mutant_rows_fixtures (all 25) | SURVIVED (also all 725 pipeline + real-data tests) |
| x7 | header `rows[k][0].startswith("\|")` dropped | test_mutant_rows_fixtures (all 25) | SURVIVED (also all 725 pipeline + real-data tests) |
| x8 | body loop `rows[k][1] == "out"` dropped | test_mutant_rows_fixtures (all 25) | SURVIVED, equivalent (reason in I2 audit point 3) |
| x9 | h2 `if n != r` → `if False` | test_mutant_rows_fixtures[c] | KILLED |

Runner output, whole:
```
BUILD exit 0 | 25 passed in 0.93s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-BUILD-suqt0pi_
x1 KILLED | test_mutant_rows_fixtures[b] | 1 failed in 1.05s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x1-6hsr10pd
x2 KILLED | test_mutant_rows_fixtures[f] | 1 failed in 1.07s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x2-z4cca7ku
x3 KILLED | test_mutant_rows_fixtures[n] | 1 failed in 1.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x3-13pxkubo
x4 KILLED | test_mutant_rows_cutoff_boundary[FROM] | 1 failed in 5.62s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x4-tu526wco
x5 KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | 1 failed in 1.62s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x5-vt24_qa6
x6 SURVIVED | test_mutant_rows_fixtures | 25 passed in 1.09s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x6-q9rgc9e9
x7 SURVIVED | test_mutant_rows_fixtures | 25 passed in 0.96s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x7-fq8x7gjy
x8 SURVIVED | test_mutant_rows_fixtures | 25 passed in 1.31s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x8-p0lue75j
x9 KILLED | test_mutant_rows_fixtures[c] | 1 failed in 1.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco/pyc-x9-0jkxt8ac
RESTORED
ROWS 9
```

The two real survivors against the whole pipeline test files (`runner2.py`, same restore; the un-mutated shapes from the fixtures I propose, run on the restored module):
```
x6 full pipeline+real_data tests: 725 passed in 179.19s (0:02:59)
x7 full pipeline+real_data tests: 725 passed in 186.56s (0:03:06)
RESTORED True
two none markers: ["05 has 'Mutant rows: none' and mutant rows (item 122)"]
prose header: ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
```

## Tests re-run (round 2)
Round 2 checks I2's round 2 (d3f9bbe) against the three problems of round 1. Scratch dir `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7` (new, made by mkdtemp with prefix i3-122-r2-), one detached worktree `wt` at d3f9bbe made by `git worktree add --detach`. Before any run I checked that all 7 built files are present there and byte-equal to d3f9bbe (`git cat-file -e` + `cmp`; `item 122` line counts: check_pipeline.py 14, test_pipeline_check.py 23, the 5 template/agent files 1 each; `git status --porcelain` 0 lines). The full suite ran first; mutants ran only after it finished. Each run has its own `pyc-*` dir. In the main checkout I ran only check_handoff, check_pipeline (step 2 and `--log`), read-only `mutant_rows_problems` calls and commit_step. No `git stash`.

I2 audit, round 2. `git diff 1501b0c d3f9bbe -- tests/` is 7 insertions and 1 deletion in tests/test_pipeline_check.py only: MR_CASES gains `x` (two `none` markers, no ROWS → `[MR_D]`), `x2` (`none` + a count marker with its table, no ROWS → `[MR_D]`) and `y` (prose line in the header's place → `[_mr_e1(2)]`), and the T1 docstring is extended (the one deleted line is the old docstring line). scripts/check_pipeline.py is unchanged (d3f9bbe's file equals 257f41c's: the `cmp` above plus empty `git diff 257f41c d3f9bbe -- scripts/`), so nothing is due to I1. Problem 1 (x6) is fixed by x/x2, problem 2 (x7) by y, and problem 3 (x8) is stated in 05 as equivalent e4 with a reason, together with e1-e3 and e5 (the other `== "out"` state tests). I checked the reason against `_md_lines` and FENCE_OPEN: a "mark" line is 0-3 spaces then backticks or tildes, so it is never blank and never starts with `|`. Every step of the table walk needs a blank line, a `|` line or a TABLE_DELIM row, so the walk stops at a mark line and never reaches an "in" line. The equivalence holds. 05's round 2 rows quote `Mutant rows: 25` above a 25-row table, and the second fenced runner ROWS line says 25 OK 20 EQUIV 5.

Item 123's tests are still there (123's 07 point 3): `-k "zero_count or count_command"` in my worktree gives `11 passed, 1254 deselected in 17.18s`. The collected ids are test_log_plan_only_round_zero_counts, test_zero_count_rule_texts, the 7 `test_count_command_counts_deletes_and_renames` params and the 2 `test_count_command_fails_closed` params, so 123's 9 new ids are all there. The body of `test_zero_count_rule_texts` hashes the same at 12b9a91 and d3f9bbe (sha256 5eb35613...). `git diff 12b9a91 d3f9bbe -- tests/test_pipeline_check.py` deletes only one line, the old T1 docstring line.

Full suite in the worktree at d3f9bbe, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`, failing line and last line as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1263 passed, 1 skipped in 308.95s (0:05:08)
```
These are the same counts as 05's round 2 Suite line. The one failure is the expected item 071 state: its assertion output has only `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122` as non-none lines (`INCOMPLETE: none`, `SKIPPED: none`, `UNREADABLE: none`, RULE NOT SEEN only 083). This 06 PASS clears it. Oldest Python: python3.11 is on PATH and python3.10 is not, and `test_every_py_compiles_on_oldest_python` ran (`1 passed in 0.36s`), so it compiled with 3.11 and was not skipped.

check_handoff (main checkout, exit 0):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 70
totals line: 70 rows -> 59 as-is, 10 fixed, 1 removed
PASS
```

My own mutants, round 2. I re-ran round 1's x1-x9 with `runner.py` in my new scratch dir. It is round 1's runner with the scratch path changed and x6/x7 pointed at their new killing fixtures ([x], [y]). It uses `-x` and one named test each, restores from `orig/` after each mutant and checks the hash at the end. After the run, `cmp` of orig against the worktree passed and `git status --porcelain` has 0 lines. RI-015 env check, per row in the ENV column (fresh pyc dir per run), e.g. BUILD's:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-BUILD-jt2zqfhb
```

Mutant rows: 9

| Id | Mutant | Test run | Outcome |
|---|---|---|---|
| x1 | e2 `len(body) != n` → `==` | test_mutant_rows_fixtures[b] | KILLED |
| x2 | rule b returns `[]` | test_mutant_rows_fixtures[f] | KILLED |
| x3 | `ROWS_LINE.fullmatch` → `.search` | test_mutant_rows_fixtures[n] | KILLED |
| x4 | cutoff `>=` → `>` | test_mutant_rows_cutoff_boundary[FROM] | KILLED |
| x5 | gate removed (`seen, sha7 = None, ""`) | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | KILLED |
| x6 | rule d `len(markers) > 1 or found` → `found` | test_mutant_rows_fixtures[x] (and [x2], runner2) | KILLED |
| x7 | header `rows[k][0].startswith("\|")` dropped | test_mutant_rows_fixtures[y] | KILLED |
| x8 | body loop `rows[k][1] == "out"` dropped | test_mutant_rows_fixtures (all 28); whole pipeline + real-data files (runner2) | SURVIVED, EQUIVALENT (05 e4, reason checked above) |
| x9 | h2 `if n != r` → `if False` | test_mutant_rows_fixtures[c] | KILLED |

Runner output, whole:
```
BUILD exit 0 | 28 passed in 1.28s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-BUILD-jt2zqfhb
x1 KILLED | test_mutant_rows_fixtures[b] | 1 failed in 1.33s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x1-snv1oryr
x2 KILLED | test_mutant_rows_fixtures[f] | 1 failed in 1.26s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x2-1fvkinbr
x3 KILLED | test_mutant_rows_fixtures[n] | 1 failed in 1.75s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x3-i49aiu4q
x4 KILLED | test_mutant_rows_cutoff_boundary[FROM] | 1 failed in 9.32s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x4-rbzmvmd5
x5 KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | 1 failed in 12.64s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x5-dsirkkn0
x6 KILLED | test_mutant_rows_fixtures[x] | 1 failed in 1.34s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x6-j3g4hkzx
x7 KILLED | test_mutant_rows_fixtures[y] | 1 failed in 1.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x7-phj9duan
x8 SURVIVED | test_mutant_rows_fixtures | 28 passed in 1.77s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x8-5x6rg0zw
x9 KILLED | test_mutant_rows_fixtures[c] | 1 failed in 1.85s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x9-b9wfazop
RESTORED
ROWS 9
```

`runner2.py` (same restore, no ROWS line: its rows are extra runs of x6 and x8 and are not new mutants). It runs x6 against all of T1, so the [x2] kill is shown too. It also runs x8 against both whole test files, deselecting `test_repo_pipeline_has_no_skipped_items`, which reads the worktree's own work/ where 122 is in I3 FAIL:
```
x6-x2 exit 1 | 2 failed, 26 passed in 1.85s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x6-x2-y7xv0k01
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[x] - assert []...
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2] - assert [...
x8-full exit 0 | 736 passed, 1 deselected in 190.18s (0:03:10) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7/pyc-x8-full-nqn4prls
RESTORED True
```
8 of 8 non-equivalent mutants killed, by assert (FAILED lines are `assert` failures). x8 survives the whole 736-test set, which fits 05's equivalence reason.

T11, `mutant_rows_problems` on 122's own files (main checkout module, read-only; 122 < 124, so check_pipeline itself does not check them). 05 has two count markers (18, 25), each above its table, and two fenced ROWS lines (18, 25). This 06 has two count markers (9, 9) and two fenced ROWS lines (9, 9). Output after the last edit of this file:
```
05 []
06 []
```

## Tests re-run (round 3)
Round 3 checks I2's round 3 (556c974: tests/test_pipeline_check.py and 05 only) against A1's FAIL (4a16525, logs/audit/2026-11-29-122.md: A-mkstate, A-strip, A-eof survived). Scratch dir `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu` (new, mkdtemp with prefix i3-122-r3-), one detached worktree `wt` at 556c974 made by `git worktree add --detach`. Before any run I checked that the 7 built files are present there (`git cat-file -e 556c974:<file>`) and byte-equal to the main checkout (`cmp`); `item 122` line counts: check_pipeline.py 14, test_pipeline_check.py 23, the 5 template/agent files 1 each; `git status --porcelain` 0 lines. The full suite ran first; mutants ran only after it finished; each run has its own `pyc-*` dir. In the main checkout I ran only check_handoff, check_pipeline (step 2 and `--log`), read-only `mutant_rows_problems` calls and commit_step. No `git stash`.

I1 audit, round 3: `git diff 4a16525 556c974 --stat` is tests/test_pipeline_check.py (14 lines), work/122/05-build-report.md and the I2 log line; 04 is unchanged, scripts/check_pipeline.py is unchanged (`git diff 257f41c 556c974 -- scripts/` empty). Nothing new for I1.

I2 audit, round 3: MR_CASES gains z1, z2, z3, z3b (A1's three, with the no-trailing-newline variant) and z4, z5, z6 (I2's own), and the T1 docstring names them. Each fixture's expected list is what the unmutated module returns (BASE below passes all 35 T1 params). I2's 52-row table (`Mutant rows: 52` above it, runner line `ROWS 52 KILLED 47 SURVIVED 5`, quoted here in prose) covers A1's three as a1, g2, x2. The 5 equivalents (w2, t2, t4, y2, x3) are round 2's e1-e5, re-checked by A1 (logs/audit/2026-11-29-122.md Tests 3) and by me in round 2 (x8 = e4).

My own conjunct list. I read `mutant_rows_problems`, the three regexes it reads (MUTANT_ROWS_VALUE, ROWS_LINE, TABLE_DELIM, defined for it alone) and the item 122 block of `incomplete()` at 556c974, and listed every part 03/04 name as a rule: rule a (column 0, "out", the `Mutant rows:` prefix, the stripped value fullmatching `[1-9][0-9]*|none \(.*\S.*\)`), rule b, c, d (`len(counts) < len(markers)` and `len(markers) > 1 or found`), e (skip loop bounds and state, header bounds / state / `|`, delimiter state and TABLE_DELIM `\|(?:\s*:?-+:?\s*\|)+\s*` with its colons, `-+` and trailing `\s*`, body loop, end test `k == len(rows) or` blank "out"), e2, f (split, `[1]`, strip, count), g (`state == "in"`, `.strip()`, ROWS_LINE `ROWS ([0-9]+)(?: .*)?` with its `(?: .*)?` tail), h (lengths, pairing, and 04 C3's int compare: "A pair is compared as int(n_i) != int(ROWS_i) ("ROWS 057" equals marker 57)"), and the block (cutoff, steps, exists, unreadable entry + `continue`, gate, unsure, sha7 note). I2's table has a row for each of these except the regex sub-parts it did not name (only c3-c5 and g4 are regex internals), the int compare and the column-0 condition. I mutated those, re-ran A1's three and I2's z4-z6 targets, and added a few boundary/ordinal ones.

Full suite in the worktree at 556c974, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`, failing line and last line as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1270 passed, 1 skipped in 287.18s (0:04:47)
```
Same counts as 05's round 3 Suite line. The one failure is the expected state: its assertion output's only non-none item lines are `122: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))` and `A1 FAIL: 122` (`I3 FAIL: none`, `INCOMPLETE: none`, `SKIPPED: none`). Oldest Python: python3.11 is on PATH, python3.10 is not (`which` finds only /usr/bin/python3.11); `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran (`1 passed in 0.28s`), so it compiled with 3.11, not skipped.

check_handoff (main checkout, exit 0):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 70
totals line: 70 rows -> 59 as-is, 10 fixed, 1 removed
PASS
```

Mutants, round 3. Runner `runner.py` in my scratch dir: BASE first (must exit 0 with no FAILED id, asserted), then each mutant as one exact-once string replacement in the worktree's scripts/check_pipeline.py, restored from `orig/` after each run (sha256 checked at the end, then `cmp` with orig and `git status --porcelain` 0 lines). Selection for every row, BASE included: `tests/test_pipeline_check.py tests/test_real_data_field.py -k "mutant_rows or site_census or from_site or shallow_elif or mutant_line or scratch"`, `-rf`; a row is KILLED only by FAILED ids, and BASE has none, so every kill is by an id that passes in BASE. RI-015 env check per row in the ENV column (fresh pyc dir per run).

Mutant rows: 18

| Id | Mutant | Outcome | Failed (ids passing in BASE) |
|---|---|---|---|
| A-mkstate | rule a marker `state == "out" and` dropped (A1's) | KILLED | test_mutant_rows_fixtures[z1] |
| A-strip | rule g `ROWS_LINE.fullmatch(line.strip())` → `(line)` (A1's) | KILLED | test_mutant_rows_fixtures[z2] |
| A-eof | rule e end `k == len(rows) or` dropped (A1's) | KILLED | test_mutant_rows_fixtures[z3], [z3b] |
| w1 | skip loop `k < len(rows) and` dropped | KILLED | test_mutant_rows_fixtures[z4] |
| t1 | header `k + 1 < len(rows) and` dropped | KILLED | test_mutant_rows_fixtures[z4], [z5] |
| t5 | `TABLE_DELIM.fullmatch` → `.match` | KILLED | test_mutant_rows_fixtures[z6] |
| xnt | end test `not table or` dropped | KILLED | test_mutant_rows_fixtures[z4] |
| r1 | ROWS_LINE tail `(?: .*)?` → `.*` | SURVIVED (also whole files, runner2) | none |
| r2 | MUTANT_ROWS_VALUE `none \(.*\S.*\)` → `none \(.*\S.*` | KILLED | test_mutant_rows_fixtures[t] |
| r3 | TABLE_DELIM colons `:?` dropped | SURVIVED (also whole files, runner2) | none |
| r4 | TABLE_DELIM trailing `\s*` dropped | SURVIVED (also whole files, runner2) | none |
| r5 | TABLE_DELIM `-+` → `-*` | SURVIVED (also whole files, runner2) | none |
| r8 | 04 C3 int compare: a ROWS value with a leading 0 kept as text | SURVIVED (also whole files, runner2) | none |
| r9 | rule a column 0: `line.startswith` → `line.lstrip().startswith` | SURVIVED (also whole files, runner2) | none |
| r10 | rule d `len(markers) > 1` → `> 2` | KILLED | test_mutant_rows_fixtures[x], [x2] |
| r11 | marker ordinal `enumerate(counts, 1)` → `0` | KILLED | test_mutant_rows_fixtures[b], [i], [l] (+8) |
| r12 | rule f first cell `[1]` → `[-2]` | KILLED | test_mutant_rows_fixtures[a], [b], [c] (+16) |
| r13 | block: `continue` after the unreadable entry → `body = ""` | KILLED in whole files only (runner2) | test_unreadable_05_at_suite_check, test_unreadable_06 |

Runner output, whole:
```
BASE exit 0 | 114 passed, 630 deselected in 21.44s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-BASE-qtxjc1v5
A-mkstate KILLED | exit 1 | 1 failed, 113 passed, 630 deselected in 22.98s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-A-mkstate-repa0hst
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z1]
A-strip KILLED | exit 1 | 1 failed, 113 passed, 630 deselected in 26.29s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-A-strip-83d97pon
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
A-eof KILLED | exit 1 | 2 failed, 112 passed, 630 deselected in 13.88s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-A-eof-fp5kqtaf
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
w1 KILLED | exit 1 | 1 failed, 113 passed, 630 deselected in 14.50s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-w1-lr_pyc2w
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
t1 KILLED | exit 1 | 2 failed, 112 passed, 630 deselected in 14.94s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-t1-txs9d66_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
t5 KILLED | exit 1 | 1 failed, 113 passed, 630 deselected in 15.99s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-t5-sfzizsxw
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
xnt KILLED | exit 1 | 1 failed, 113 passed, 630 deselected in 15.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-xnt-wkbljnir
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
r1 SURVIVED | exit 0 | 114 passed, 630 deselected in 14.57s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r1-in5v6g7x
r2 KILLED | exit 1 | 1 failed, 113 passed, 630 deselected in 13.88s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r2-adxi0zde
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
r3 SURVIVED | exit 0 | 114 passed, 630 deselected in 13.69s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r3-ak3o5v7e
r4 SURVIVED | exit 0 | 114 passed, 630 deselected in 13.87s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r4-35blxi31
r5 SURVIVED | exit 0 | 114 passed, 630 deselected in 14.47s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r5-pa6akh6p
r8 SURVIVED | exit 0 | 114 passed, 630 deselected in 13.15s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r8-b5_y3ayo
r9 SURVIVED | exit 0 | 114 passed, 630 deselected in 14.05s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r9-04z6h6ai
r10 KILLED | exit 1 | 2 failed, 112 passed, 630 deselected in 13.61s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r10-_4kogob_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
r11 KILLED | exit 1 | 11 failed, 103 passed, 630 deselected in 14.51s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r11-f7liy8x3
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
r12 KILLED | exit 1 | 19 failed, 95 passed, 630 deselected in 16.01s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r12-8h35dm5l
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
r13 SURVIVED | exit 0 | 114 passed, 630 deselected in 13.99s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r13-vcpa66v1
RESTORED True
ROWS 18
```

`runner2.py` (same restore and BASE assert; it re-runs the 7 survivors of the targeted selection against both whole test files, deselecting `test_repo_pipeline_has_no_skipped_items`, which reads the worktree's own work/ where 122 is in A1 FAIL; these are re-runs, not new rows):
```
BASE exit 0 | 743 passed, 1 deselected in 186.86s (0:03:06) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-BASE-xhr4i4fa
r1 SURVIVED | exit 0 | 743 passed, 1 deselected in 194.71s (0:03:14) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r1-3aphl270
r3 SURVIVED | exit 0 | 743 passed, 1 deselected in 183.60s (0:03:03) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r3-2fyy16f8
r4 SURVIVED | exit 0 | 743 passed, 1 deselected in 150.76s (0:02:30) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r4-su1pdxhb
r5 SURVIVED | exit 0 | 743 passed, 1 deselected in 152.21s (0:02:32) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r5-o84k21ee
r8 SURVIVED | exit 0 | 743 passed, 1 deselected in 152.71s (0:02:32) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r8-1bif3v9o
r9 SURVIVED | exit 0 | 743 passed, 1 deselected in 147.84s (0:02:27) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r9-7z1gwby6
r13 KILLED | exit 1 | 2 failed, 741 passed, 1 deselected in 152.14s (0:02:32) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r3-aj7cattu/pyc-r13-3nwhcog1
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_unreadable_06
RESTORED True
(re-runs of survivors, not new rows: 7)
exit 0
```

None of the 6 survivors is equivalent. The unmutated module on the shapes that tell them apart (main checkout module, read-only; label then result):
```
r1 fenced ROWS-2x line -> ["05 has 1 'Mutant rows:' count line(s) and 0 fenced ROWS line(s) (item 122)"]
r3 aligned delimiter |:---|---:|:---:| -> []
r4 delimiter |---|---|---| + trailing space -> []
r5 delimiter |||| -> ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
r8 marker 2, fenced ROWS-02 line -> []
r9 only an indented marker (2 spaces) Mutant rows: 2 -> ["05 has no 'Mutant rows:' line (item 122)"]
```
Under the mutants (same shapes, `probe.py` in my scratch dir, mutated source exec'd in memory, never written to a file): r1 gives `[]` on the `ROWS 2x` line (a fail-open: a malformed runner line is paired as ROWS 2; the RI-012 shape, pattern followed by other text); r3 and r4 give the e1 entry `is not followed by a table` on a correct aligned table / a delimiter row with a trailing space (false INCOMPLETE on a valid GFM table); r5 gives `[]` on the `||||` delimiter (a fail-open: a non-table accepted); r8 gives `'Mutant rows: 2' (marker 1) but ROWS line 1 says 02` (against 04 C3's stated example); r9 reads `  Mutant rows: none (x)` as a marker whose value is `s: none (x)` (rule a's column 0 untested).

**Problem found (FAIL, to I2, round 4).** 04's Compound checks line ("one mutant per conjunct of `mutant_rows_problems` and of the `incomplete()` block ... each with the fixture it fails") is still not met: 6 rule parts have no killing test in any of the 743 pipeline + real-data tests. 05 r3 says "Every non-equivalent conjunct has a killing test"; its own list mutated regex internals only for c3-c5 and g4. Tests only (the code is right on every shape above; nothing for I1). Add to MR_CASES (expected lists are the unmutated results above):
1. r1: marker 2 + its 2-row table + a fence holding `ROWS 2x` → `[_mr_h1(1, 0)]` (ROWS_LINE tail; RI-012 negative with the pattern followed by other text).
2. r3: a table whose delimiter row is `|:---|---:|:---:|`, fenced `ROWS 2` → `[]`.
3. r4: delimiter row `|---|---|---| ` (trailing space), fenced `ROWS 2` → `[]`.
4. r5: delimiter row `||||`, fenced `ROWS 2` → `[_mr_e1(2)]`.
5. r8: marker 2, its table, fenced `ROWS 02` → `[]` (04 C3 int compare).
6. r9: `x` then `  Mutant rows: 2` (indented) only → `[MR_NONE]` (rule a column 0).
Then a round 4 mutant table in 05 under its own `Mutant rows:` marker from the runner's fenced ROWS line, with r1, r3, r4, r5, r8, r9 among the rows (or a stated equivalence reason if I2 shows one), and re-run the suite.

T11, `mutant_rows_problems` on 122's own files (main checkout module, read-only; 122 < 124, so check_pipeline itself does not check them). 05 has three count markers (18, 25, 52) and three fenced ROWS lines; this 06 has three count markers (9, 9, 18) and three fenced ROWS lines (9, 9, 18). Output after the last edit of this file:
```
05 []
06 []
```

## Tests re-run (round 4)
Round 4 checks I2's round 4 (b5f3a11: tests/test_pipeline_check.py and 05 only) against my round 3 FAIL (34cf3d4: r1, r3, r4, r5, r8, r9 survived). The person allowed this round past the loop limit (decision card, 2026-11-29 20:25 UTC, as relayed by the orchestrator). Scratch dir `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_` (new, mkdtemp with prefix i3-122-r4-), two detached worktrees inside it at b5f3a11 made by `git worktree add --detach`: `wt` (full suite) and `wt2` (mutants), so no mutant ran in the tree the suite was reading. Before any run I checked that the 7 built files are present (`git cat-file -e b5f3a11:<file>`) and byte-equal to the main checkout (`cmp`); `item 122` line counts: check_pipeline.py 14, test_pipeline_check.py 24, the 5 template/agent files 1 each; `git status --porcelain` 0 lines in both worktrees (also after the mutants, and `cmp` of wt2's check_pipeline.py with `orig/` passes). Each run has its own `pyc-*` dir. In the main checkout I ran only check_handoff, check_pipeline (step 2 and `--log`), read-only `mutant_rows_problems` calls and commit_step. No `git stash`.

I1 audit, round 4: `git diff 34cf3d4 b5f3a11 --stat` is tests/test_pipeline_check.py (23 lines), work/122/05-build-report.md and the I2 log line; `git diff 257f41c b5f3a11 -- scripts/check_pipeline.py` is empty (0 lines), so the build is unchanged and 04 is unchanged. Nothing new for I1. (The one other rule-file change since 257f41c, .claude/agents/i2-builder.md step 4, is item 123's 12b9a91, not this item.)

I2 audit, round 4: MR_CASES gains z7-z22 (16 params) and the T1 docstring names them; no other test changes, no assert removed. z7-z12 are my six from round 3 with the expected lists I gave (each matches the unmutated module: they pass in BASE). Connectivity is unchanged from rounds 1-3 (the call site in `incomplete()` is untouched; T2 `test_mutant_rows_incomplete_05_06` through `incomplete()` and the T4 gate tests pass in my suite run). I2's table: `Mutant rows: 97` above it, runner line quoted here in prose: `ROWS 97 KILLED 91 SURVIVED 6 (w2,t2,t4,y2,x3,R-h)`.

R-h (ROWS_LINE tail `(?: .*)?` → `(?: .+)?`) equivalence, checked. ROWS_LINE is used once, as `ROWS_LINE.fullmatch(line.strip())`, and `line` comes from `_md_lines`, which uses `str.splitlines()`, so a line never holds `\n` (the one char `.` does not match). The two regexes differ only where the tail is a single space with nothing after it, that is a string ending in a space, and `.strip()` has removed every trailing whitespace char. So no input separates them. My fuzz (`rh.py` in my scratch dir: random lines from `ROWS`, spaces, tab, digits, `\r`, `\x0b`, `\x1c`, `\x85`, U+2028, U+00A0, split with `splitlines()` and stripped, as the code does):
```
R-h fuzz: 300000 texts, 0 stripped lines differ
unstripped 'ROWS 2 ': True False
```
The second line shows the difference exists only before `.strip()`. R-h is equivalent. w2, t2, t4, y2, x3 are round 2's e1-e5, accepted in round 2 (my x8 = e4) and by A1; unchanged code, unchanged reason.

Full suite in `wt` at b5f3a11, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`, failing line and last line as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1286 passed, 1 skipped in 178.35s (0:02:58)
```
Same counts as 05's round 4 Suite line. The one failure is the expected state: its assertion output's item lines are `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122`, with `A1 FAIL: none`, `INCOMPLETE: none`, `UNREADABLE: none`, `SKIPPED: none`. Oldest Python: python3.11 is on PATH, python3.10 is not (`which` finds only /usr/bin/python3.11); `test_every_py_compiles_on_oldest_python` is among the passes, so it compiled with 3.11, not skipped.

check_handoff (main checkout, exit 0):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 70
totals line: 70 rows -> 59 as-is, 10 fixed, 1 removed
PASS
```

My own conjunct list, round 4. I read `mutant_rows_problems`, MUTANT_ROWS_VALUE, ROWS_LINE, TABLE_DELIM and the item 122 block of `incomplete()` at b5f3a11 and compared them with 05 r4's list. 05's list covers each atom by dropping it or swapping it with a narrower char class, but for the `*` quantifiers it tried only `*` → dropped / ` *` / `?` on `[0-9]*`, and for the walk's two blank-line tests it dropped the whole conjunct (w3, x4) but never the `.strip()` inside it. Relational operators were tried as `!=` → `==`, not as `!=` → `>`. So my rows are: the `.strip()` inside the two blank tests (q1, q2), `\S` → `.` and the two `.*` → `.?` of the none reason (q3-q5), the three `\s*` → `\s?` of TABLE_DELIM (q6-q8), the ROWS_LINE quantifiers (q9, q10), the h2 ordinal (q11), the split lookbehind (q12), `> 1` → `>= 1` (q13), `<` → `<=` in rule d (q14), the int compare (q15, two parts), the marker and ROWS state tests widened (q16, q20), `or` → `and` in rule d (q17), h1 `!=` → `>` (q18), the header bound (q19), and two block parts (q21, q22).

Runner `runner.py` in my scratch dir: it asserts the target equals `orig/`, runs BASE first and asserts exit 0 with no FAILED id, then applies each mutant as exact-once replacement(s) (asserted), runs the same selection, asserts every row collects BASE's total, restores from `orig/` and asserts equality, and prints `ROWS <n>`. Selection for every row, BASE included: `tests/test_pipeline_check.py tests/test_real_data_field.py -k "mutant_rows or shallow_elif or unreadable or site_census or from_site or scratch"`, `-rf`. A row is KILLED only by FAILED ids, and BASE has none, so every kill is by an id that passes in BASE. RI-015 env check (before the mutant results):
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-ao33ofrb
```
and per row in the ENV column below (fresh pyc dir per run).

Mutant rows: 22

| Id | Mutant | Outcome | Failed (ids passing in BASE) |
|---|---|---|---|
| q1 | rule e skip loop `not rows[k][0].strip()` → `not rows[k][0]` | SURVIVED (also whole files, runner2) | none |
| q2 | rule e end test `not rows[k][0].strip()` → `not rows[k][0]` | SURVIVED (also whole files, runner2) | none |
| q3 | MUTANT_ROWS_VALUE `\S` → `.` | SURVIVED (also whole files, runner2) | none |
| q4 | MUTANT_ROWS_VALUE leading `.*` → `.?` | SURVIVED (also whole files, runner2) | none |
| q5 | MUTANT_ROWS_VALUE trailing `.*` → `.?` | SURVIVED (also whole files, runner2) | none |
| q6 | TABLE_DELIM cell leading `\s*` → `\s?` | SURVIVED (also whole files, runner2) | none |
| q7 | TABLE_DELIM cell trailing `\s*` → `\s?` | SURVIVED (also whole files, runner2) | none |
| q8 | TABLE_DELIM trailing `\s*` → `\s?` | SURVIVED (also whole files, runner2) | none |
| q9 | ROWS_LINE `[0-9]+` → `[0-9]?` | KILLED | test_mutant_rows_fixtures[b], [c], [j] (+6 more) |
| q10 | ROWS_LINE tail `.*` → `.?` | KILLED | test_mutant_rows_fixtures[a], [b], [c] (+8 more) |
| q11 | h2 ordinal `enumerate(zip(counts, found), 1)` → `0` | KILLED | test_mutant_rows_fixtures[c], [k] |
| q12 | rule f split lookbehind dropped | KILLED | test_mutant_rows_fixtures[w] |
| q13 | rule f `ids.count(x) > 1` → `>= 1` | KILLED | test_mutant_rows_fixtures[a], [b], [c] (+27 more) |
| q14 | rule d `len(counts) < len(markers)` → `<=` | KILLED | test_mutant_rows_fixtures[a], [b], [c] (+27 more) |
| q15 | int compare → text compare (`m[1]`, `str(n) != r`) | KILLED | test_mutant_rows_fixtures[z11] |
| q16 | marker `state == "out"` → `state != "mark"` | KILLED | test_mutant_rows_fixtures[z1] |
| q17 | rule d `len(markers) > 1 or found` → `and found` | KILLED | test_mutant_rows_fixtures[h], [x], [x2] |
| q18 | rule h `len(counts) != len(found)` → `>` | SURVIVED (also whole files, runner2) | none |
| q19 | header bound `k + 1 < len(rows)` → `<=` | KILLED | test_mutant_rows_fixtures[z5] |
| q20 | ROWS `state == "in"` → `state != "out"` | SURVIVED, EQUIVALENT (also whole files, runner2) | none |
| q21 | block steps `("05", "06")` → `("06",)` | KILLED | test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], [mutant05-nogit] (+6 more) |
| q22 | block unreadable entry dropped (`continue` kept) | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_mutant_rows_unreadable_05_not_checked |

Runner output, whole:
```
BASE exit 0 | 158 passed, 602 deselected in 11.76s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-BASE-b71s4g8j
q1 SURVIVED | exit 0 | 158 passed, 602 deselected in 11.93s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q1-mn8t25ug | skip loop blank test .strip() dropped
q2 SURVIVED | exit 0 | 158 passed, 602 deselected in 11.62s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q2-ymey96yt | end test blank .strip() dropped
q3 SURVIVED | exit 0 | 158 passed, 602 deselected in 12.12s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q3-8pj6gdae | MUTANT_ROWS_VALUE \S -> .
q4 SURVIVED | exit 0 | 158 passed, 602 deselected in 12.22s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q4-rrrswwyd | MUTANT_ROWS_VALUE leading .* -> .?
q5 SURVIVED | exit 0 | 158 passed, 602 deselected in 12.08s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q5-je2qbcpn | MUTANT_ROWS_VALUE trailing .* -> .?
q6 SURVIVED | exit 0 | 158 passed, 602 deselected in 12.25s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q6-jzdngnyt | TABLE_DELIM cell leading \s* -> \s?
q7 SURVIVED | exit 0 | 158 passed, 602 deselected in 16.72s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q7-tjv3g581 | TABLE_DELIM cell trailing \s* -> \s?
q8 SURVIVED | exit 0 | 158 passed, 602 deselected in 11.64s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q8-fi97crl6 | TABLE_DELIM trailing \s* -> \s?
q9 KILLED | exit 1 | 9 failed, 149 passed, 602 deselected in 12.88s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q9-lojil_px | ROWS_LINE [0-9]+ -> [0-9]?
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
q10 KILLED | exit 1 | 11 failed, 147 passed, 602 deselected in 13.68s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q10-mklxfpyk | ROWS_LINE tail .* -> .?
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
q11 KILLED | exit 1 | 2 failed, 156 passed, 602 deselected in 12.73s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q11-iligr3xe | h2 ordinal enumerate(zip, 1) -> 0
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
q12 KILLED | exit 1 | 1 failed, 157 passed, 602 deselected in 12.45s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q12-8ujvuu_e | rule f split lookbehind dropped
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
q13 KILLED | exit 1 | 30 failed, 128 passed, 602 deselected in 14.82s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q13-y9bm0ij2 | rule f count > 1 -> >= 1
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
q14 KILLED | exit 1 | 30 failed, 128 passed, 602 deselected in 15.87s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q14-6ji2yl3y | rule d len(counts) < len(markers) -> <=
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
q15 KILLED | exit 1 | 1 failed, 157 passed, 602 deselected in 12.45s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q15-q44_ze79 | int compare -> text compare (two parts)
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
q16 KILLED | exit 1 | 1 failed, 157 passed, 602 deselected in 12.69s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q16-q7a3130z | marker state == out -> != mark
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z1]
q17 KILLED | exit 1 | 3 failed, 155 passed, 602 deselected in 12.86s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q17-hj8wk_yy | rule d `or found` -> `and found`
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
q18 SURVIVED | exit 0 | 158 passed, 602 deselected in 12.61s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q18-vl5t_l95 | h1 != -> >
q19 KILLED | exit 1 | 1 failed, 157 passed, 602 deselected in 12.75s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q19-oy4nyq2j | table header k + 1 < len -> k + 1 <= len (bound)
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
q20 SURVIVED | exit 0 | 158 passed, 602 deselected in 12.61s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q20-uhdt5ij9 | ROWS state == in -> != out
q21 KILLED | exit 1 | 9 failed, 149 passed, 602 deselected in 12.78s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q21-pqgb3j5v | cutoff block steps drop 05
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_unreadable_05_not_checked
    tests/test_pipeline_check.py::test_mutant_rows_no_anchor_env_is_strict
q22 KILLED | exit 1 | 3 failed, 155 passed, 602 deselected in 12.17s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-q22-07wl2jmn | unreadable entry dropped (continue kept)
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_mutant_rows_unreadable_05_not_checked
RESTORED True
ROWS 22
```

`runner2.py` (same restore and BASE assert; it re-runs the 10 survivors against both whole test files, deselecting `test_repo_pipeline_has_no_skipped_items`, which reads the worktree's own work/ where 122 is in I3 FAIL; these are re-runs, not new rows):
```
BASE exit 0 | 759 passed, 1 deselected in 112.42s (0:01:52) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-BASE-ptnhgscz
q1 SURVIVED | exit 0 | 759 passed, 1 deselected in 111.97s (0:01:51) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q1-qe4kdaxb | skip loop blank test .strip() dropped
q2 SURVIVED | exit 0 | 759 passed, 1 deselected in 114.12s (0:01:54) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q2-0mzdbt8o | end test blank .strip() dropped
q3 SURVIVED | exit 0 | 759 passed, 1 deselected in 115.20s (0:01:55) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q3-93espimt | MUTANT_ROWS_VALUE \S -> .
q4 SURVIVED | exit 0 | 759 passed, 1 deselected in 111.62s (0:01:51) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q4-te5soprr | MUTANT_ROWS_VALUE leading .* -> .?
q5 SURVIVED | exit 0 | 759 passed, 1 deselected in 114.84s (0:01:54) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q5-svv6uny0 | MUTANT_ROWS_VALUE trailing .* -> .?
q6 SURVIVED | exit 0 | 759 passed, 1 deselected in 117.79s (0:01:57) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q6-eea7y0zi | TABLE_DELIM cell leading \s* -> \s?
q7 SURVIVED | exit 0 | 759 passed, 1 deselected in 119.89s (0:01:59) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q7-ofju9v_q | TABLE_DELIM cell trailing \s* -> \s?
q8 SURVIVED | exit 0 | 759 passed, 1 deselected in 112.13s (0:01:52) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q8-y0c016gs | TABLE_DELIM trailing \s* -> \s?
q18 SURVIVED | exit 0 | 759 passed, 1 deselected in 117.10s (0:01:57) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q18-gn86lrqf | h1 != -> >
q20 SURVIVED | exit 0 | 759 passed, 1 deselected in 117.09s (0:01:57) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r4-8bvg3d6_/pyc-full-q20-gb_nds31 | ROWS state == in -> != out
RESTORED True
(re-runs of survivors, not new rows: 10)
exit 0
```

q20 is equivalent: widening the ROWS state test from "in" to "not out" adds only "mark" lines, and a mark line is a FENCE_OPEN match or a closer, so after 0-3 spaces it starts with a backtick or tilde; stripped, it can never fullmatch `ROWS ...`. The other 9 survivors are not equivalent. The unmutated module and each mutant on the shape that tells them apart (`probe.py` in my scratch dir: mutated source exec'd in memory, never written to a file; label, the unmutated result, then the mutant's):
```
q1 base [] | mutant ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
q2 base [] | mutant ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
q3 base ["05 'Mutant rows:' value 'none ( )' is not a count or none (<reason>) (item 122)"] | mutant []
q4 base [] | mutant ["05 'Mutant rows:' value 'none (  x)' is not a count or none (<reason>) (item 122)"]
q5 base [] | mutant ["05 'Mutant rows:' value 'none (x  )' is not a count or none (<reason>) (item 122)"]
q6 base [] | mutant ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
q7 base [] | mutant ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
q8 base [] | mutant ["05 'Mutant rows: 2' (marker 1) is not followed by a table (item 122)"]
q18 base ["05 has 1 'Mutant rows:' count line(s) and 2 fenced ROWS line(s) (item 122)"] | mutant []
q20 base [] | mutant []
```
Shapes: q1 a whitespace-only line (3 spaces) between the marker and the table; q2 a whitespace-only line right after the table; q3 `Mutant rows: none ( )`; q4 `none (  x)`; q5 `none (x  )`; q6 delimiter `|  ---|---|---|`; q7 `|---  |---|---|`; q8 `|---|---|---|  ` (two trailing spaces); q18 a fence with `ROWS 2` and `ROWS 3` under one marker 2; q20 a fence opened by ```` ```ROWS 2 ````.

What they mean:
- q18 is a fail-open and the most serious: with one more fenced ROWS line than count markers, the mutant pairs the first ones with `zip` and returns `[]`. That is exactly 04 C6's case (06 pastes 05's runner output or ROWS line in a fence: "that 06 has an extra ROWS line and is flagged, which is correct"). Every h1 fixture in MR_CASES has fewer ROWS lines than markers (d, m, n, v3, z4, z5, z7, z18 and the 114 replay all expect `_mr_h1(1, 0)`); none has more. So C6's flag is untested.
- q3 is a fail-open (RI-002 shape): a blank reason `none ( )` is accepted. Fixture (t) is `none ()`, which `.` still rejects.
- q1, q2, q4-q8 are false INCOMPLETEs on valid input: a whitespace-only blank line (GFM: a blank line is one with no characters or only spaces or tabs) before or after the table, a reason with two leading or trailing spaces, and a delimiter cell padded with two spaces (z16 has one space, z17 one tab).

**Problem found (FAIL, to I2, round 5).** 04's Compound checks line ("one mutant per conjunct ... each with the fixture it fails") is still not met: 9 rule parts have no killing test in any of the 759 pipeline + real-data tests. 05 r4 says "Every non-equivalent part in the list above has a killing test"; that holds for its own list, but its list left out quantifier `*` → `?`, the `.strip()` inside the two blank-line tests and relational `!=` → `>`. Tests only (the code is right on every shape above; nothing for I1). Add to MR_CASES, with these expected lists (the unmutated results above):
1. q18: `_mr(2)` + a fence with `ROWS 2` and `ROWS 3` → `[_mr_h1(1, 2)]` (04 C6).
2. q3: `Mutant rows: none ( )` → `[_mr_c("none ( )")]`.
3. q1: `Mutant rows: 2`, a line of 3 spaces, the table, a blank line, fenced `ROWS 2` → `[]`.
4. q2: `Mutant rows: 2`, blank line, the table, a line of 3 spaces, fenced `ROWS 2` → `[]`.
5. q4: `Mutant rows: none (  x)` → `[]`; q5: `Mutant rows: none (x  )` → `[]`.
6. q6, q7, q8: three fixtures with delimiter rows `|  ---|---|---|`, `|---  |---|---|` and `|---|---|---|` followed by two spaces, each with fenced `ROWS 2` → `[]`.
Then a round 5 mutant table in 05 under its own `Mutant rows:` marker from the runner's fenced ROWS line, with q1-q8 and q18 among the rows (and q20 stated equivalent or killed), and re-run the suite. Because this would be round 5, past the loop limit again, the person decides whether it runs.

T11, `mutant_rows_problems` on 122's own files (main checkout module, read-only; 122 < 124, so check_pipeline itself does not check them). 05 has four count markers (18, 25, 52, 97) and four fenced ROWS lines; this 06 has four count markers (9, 9, 18, 22) and four fenced ROWS lines (9, 9, 18, 22). Output after the last edit of this file:
```
05 []
06 []
```

## Real-data effect (diff_reports output, pasted)
not required (scripts/check_pipeline.py, tests/test_pipeline_check.py, templates/build-plan.md, templates/build-report.md, templates/verification.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md: no TRIGGER file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014 (open/ESCALATED), plus RI-002, RI-006, RI-008, RI-009, RI-010, RI-012, RI-015 (rounds 1-4)
- RI-001 (ESCALATED): re-ran the feasibility numbers: cutoff 124 leaves 0 real items checked (`INCOMPLETE: none` below); ROWS_LINE matches the one real line (T6 r2 passes); the 114 replay flags 23 vs 24. The cited numbers match.
- RI-014 (OPEN): no new git call; the new `elif unsure` branch has shallow and no-git SE params (in the 74 targeted passes).
- RI-002: round 1's x6 fail-open on two `none` markers is now killed by fixtures x and x2 (round 2). x2 (rule b fail-open) is killed in both rounds.
- RI-006: this item; each of my 06 markers (9, 9) comes from my own runner's ROWS line of that round; 05's ROWS lines are quoted in prose here, not in a fence.
- RI-008: compile test ran with python3.11 (3.10 not on PATH).
- RI-009: all tests and mutants in my own mkdtemp worktree (a new dir in round 2, never round 1's or I2's); no `git stash`.
- RI-010: agent/template text is backed by the check and pinned (T7).
- RI-012: fullmatch only, negatives (n), (m), (v)-(v3) present.
- RI-015: PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX per run; `True <pyc dir>` per row.

- Round 3: RI-001: the feasibility numbers are unchanged (cutoff 124, `INCOMPLETE: none`; T6 r1/r2 in the passing suite). RI-002: A1's A-mkstate fail-open is now killed (z1); two new fail-open survivors, r1 (`ROWS 2x` paired as ROWS 2) and r5 (`||||` accepted as a delimiter): near misses, not counted (found before merge). RI-006: my round 3 marker (18) is from my runner's fenced `ROWS 18`; 05's `ROWS 52 ...` is quoted in prose. RI-008: compile test ran with python3.11 (3.10 not on PATH). RI-009: new mkdtemp dir i3-122-r3-aj7cattu, own worktree, no `git stash`. RI-010: the same untested-conjunct class as r1 x6/x7 and A1's three, a third time; 05 r3's own list left out regex sub-parts, the int compare and column 0 (A1's proposed B-1 covers this class). RI-012: r1 is an untested suffix negative for ROWS_LINE (prefix negative (n) exists). RI-014: no new git call, SE params pass. RI-015: fresh PYTHONPYCACHEPREFIX per row, `ENV True` on every row.
- Round 4: RI-001: feasibility numbers unchanged (cutoff 124, `INCOMPLETE: none`; T6 r1/r2 pass in my suite run). RI-002: round 3's r1/r5 fail-opens are killed (z7, z10); two new fail-open survivors, q18 (an extra fenced ROWS line passes, 04 C6) and q3 (`none ( )` accepted): near misses, not counted (found before merge). RI-006: my round 4 marker (22) is from my runner's fenced `ROWS 22`; 05's `ROWS 97 ...` is quoted in prose. RI-008: compile test ran with python3.11 (3.10 not on PATH). RI-009: new mkdtemp dir i3-122-r4-8bvg3d6_, own worktrees wt and wt2, no `git stash`, nothing written to I2's dir. RI-010: the same untested-conjunct class a fourth time (quantifier `*` → `?`, `.strip()` in the blank tests, `!=` → `>`); a hand-written conjunct list keeps missing operator classes, which supports A1's proposed B-1 (a fixed mutation-operator set). RI-012: z7 now pins the ROWS_LINE suffix negative. RI-014: no new git call, SE params pass. RI-015: env line pasted above the mutant results, fresh PYTHONPYCACHEPREFIX per row, `ENV True` on every row.

## Pipeline line (step 2)
check_pipeline line: `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`

Round 4 run (main checkout, after this 06 and the `--log` line were written; exit 1, expected in a FAIL round): `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`, `I3 FAIL: 122`, `AWAITING A1: none`, `A1 FAIL: none`, `INCOMPLETE: none`, `UNREADABLE: none`, `SKIPPED: none`, `STASH: none`, `LOG TIME: none`, RULE NOT SEEN only 083.

Round 3 run (main checkout, after this 06 and the `--log` line were written; exit 1, expected in a FAIL round): `I3 FAIL: 122`, `A1 FAIL: none`, `INCOMPLETE: none`, `UNREADABLE: none`, `SKIPPED: none`, `STASH: none`, RULE NOT SEEN only 083.

Round 2's line was `122: awaiting A1 (FULL)`.

Round 2 run (main checkout, after this 06, 07 and the `--log` line were written; exit 0): `AWAITING A1: 122`, `I3 FAIL: none`, `A1 FAIL: none`, `INCOMPLETE: none`, `UNREADABLE: none`, `SKIPPED: none`, RULE NOT SEEN only 083. Round 1's line was `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`.

## Sent back / sent to Audit
Round 4: FAIL, sent back to I2 (round 5, which needs the person's OK: past the loop limit). Tests only: fixtures for q18, q3, q1, q2, q4, q5, q6, q7, q8 (Problem found, round 4), a round 5 mutant table in 05 from the runner's ROWS line, and a suite re-run. Nothing for I1. No new 07 (07 stays as round 2 wrote it, with A1's FAIL line). Not sent to audit.

Round 3: FAIL, sent back to I2 (round 4). Tests only: six fixtures for r1, r3, r4, r5, r8, r9 (Problem found, round 3), a round 4 mutant table in 05 from the runner's ROWS line, and a suite re-run. Nothing for I1. No new 07 (07 stays as round 2 wrote it, with A1's FAIL line). Not sent to audit.

Round 2: PASS. Problems 1-3 of round 1 are fixed or stated (x6 killed by x/x2, x7 by y, x8 equivalent as 05 e4, reason checked). Nothing is sent back. Sent to audit: `work/122/07-audit-task.md`.

Round 1: sent back to I2 (round 1 FAIL), problems 1-3 in the I2 audit: add killing fixtures for x6 (two `none` markers, no ROWS → rule d) and x7 (prose line in place of the header → e1), state x8 (and the delimiter-row state check) as equivalent with the reason, re-run the mutants with a new `Mutant rows:` marker from the runner's ROWS line, and re-run the suite. Nothing for I1. No 07 written. Not sent to audit.
