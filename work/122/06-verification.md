# 06 Verification - 122
Verdict: PASS (round 2; earlier rounds: FAIL r1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r1-t_uk1bco
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-122-r2-nmrg2ow7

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

## Real-data effect (diff_reports output, pasted)
not required (scripts/check_pipeline.py, tests/test_pipeline_check.py, templates/build-plan.md, templates/build-report.md, templates/verification.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md: no TRIGGER file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014 (open/ESCALATED), plus RI-002, RI-006, RI-008, RI-009, RI-010, RI-012, RI-015
- RI-001 (ESCALATED): re-ran the feasibility numbers: cutoff 124 leaves 0 real items checked (`INCOMPLETE: none` below); ROWS_LINE matches the one real line (T6 r2 passes); the 114 replay flags 23 vs 24. The cited numbers match.
- RI-014 (OPEN): no new git call; the new `elif unsure` branch has shallow and no-git SE params (in the 74 targeted passes).
- RI-002: round 1's x6 fail-open on two `none` markers is now killed by fixtures x and x2 (round 2). x2 (rule b fail-open) is killed in both rounds.
- RI-006: this item; each of my 06 markers (9, 9) comes from my own runner's ROWS line of that round; 05's ROWS lines are quoted in prose here, not in a fence.
- RI-008: compile test ran with python3.11 (3.10 not on PATH).
- RI-009: all tests and mutants in my own mkdtemp worktree (a new dir in round 2, never round 1's or I2's); no `git stash`.
- RI-010: agent/template text is backed by the check and pinned (T7).
- RI-012: fullmatch only, negatives (n), (m), (v)-(v3) present.
- RI-015: PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX per run; `True <pyc dir>` per row.

## Pipeline line (step 2)
check_pipeline line: `122: awaiting A1 (FULL)`

Round 2 run (main checkout, after this 06, 07 and the `--log` line were written; exit 0): `AWAITING A1: 122`, `I3 FAIL: none`, `A1 FAIL: none`, `INCOMPLETE: none`, `UNREADABLE: none`, `SKIPPED: none`, RULE NOT SEEN only 083. Round 1's line was `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`.

## Sent back / sent to Audit
Round 2: PASS. Problems 1-3 of round 1 are fixed or stated (x6 killed by x/x2, x7 by y, x8 equivalent as 05 e4, reason checked). Nothing is sent back. Sent to audit: `work/122/07-audit-task.md`.

Round 1: sent back to I2 (round 1 FAIL), problems 1-3 in the I2 audit: add killing fixtures for x6 (two `none` markers, no ROWS → rule d) and x7 (prose line in place of the header → e1), state x8 (and the delimiter-row state check) as equivalent with the reason, re-run the mutants with a new `Mutant rows:` marker from the runner's ROWS line, and re-run the suite. Nothing for I1. No 07 written. Not sent to audit.
