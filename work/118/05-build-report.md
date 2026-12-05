# 05 Build report - 118
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-118-r1-o136j3ia

Fresh start after the cut-off run (orchestrator restored the main checkout to a45cf04, clean). Inside the scratch dir:
pyc dirs `pyc-ogbr54bw` (pre-check, T1-T10, M1-M10) and `pyc-_okkm4ak` (K7', M8, M8b re-run), and one scratch worktree `wt`
(`git worktree add --detach`, at a45cf04, `git rev-parse --is-shallow-repository` = `false`) with the 3 built files
applied by the same script as the main checkout (`cmp` same for all 3). The worktree is removed (`git worktree remove`).
No stash, no checkout switch in the main checkout.

Base: a45cf04 (B measured there, before any edit). While I built, HEAD moved to 5a4d2a4 (115/116 I3 and A1 commits);
`git diff --stat a45cf04 HEAD -- . ':!work' ':!logs'` printed nothing (work/ and logs/ only). The final full suite below
ran at 5a4d2a4 plus this build.

## Pre-check (03 step 0, 04 Tests 1)
Run at a45cf04 before any edit, bytecode-guarded import of the test module:
```
len(SITE_ROWS) 17
kills 34 EQUIVALENT 1
src.count(S7_SITE) 1
[('TIMED@incomplete_timed_gate', 4)]
SITE_ROWS[0][0] = TESTS_FORMAT@log_fields_ok   (OTHER for the new test)
$ grep -n ">= TIMED_FROM \\$" scripts/check_pipeline.py
1094:        if "I2" in bad and int(item_dir.name) >= TIMED_FROM \
$ grep -n "^I2_TIMED" scripts/check_pipeline.py
493:I2_TIMED = rf"\d+ files? changed \| tests {_STATS} in \d+\.\d+(?:s| seconds)(?: \(\d+:\d{{2}}:\d{{2}}\))?(?: \(.*\))?"
573:    "I1": r"(FIT|FIT WITH CHANGES|NOT A FIT) \| \d+ files planned\b.*",
$ grep -rn "0 files changed" tests/      (source files: 0 hits; only binary matches in tests/__pycache__/*.pyc)
$ grep -rn "0 files planned" tests/
tests/test_pipeline_check.py:3454, 4870, 4872, 4909  (NOT A FIT | 0 files planned fixtures)
$ grep -c "every file count\|Log fields: " tests/test_pipeline_check.py   -> 0
```
Pins that must stay green (base lines): L806-L810 `test_i2_text_defines_tests_field`; L2438 `not a defect of this build (item 071)`;
L3889-L3896 `test_suite_label_in_template_and_i2_text`; L5218-L5221 (090 timed field); L5648 `DETACH_PHRASE` count 1;
L5654 `SCRATCH_DIR_SENTENCE` count 1; tests/test_commit_step.py L270-L271 `POINTER` count 1. None pins the edited sentences.
All values equal the plan (17, 1, 1, 0). Agent lines: i2-builder.md L21 ends "Paste the command with the number.";
i1-reviewer.md L18 is the `Log fields:` paragraph. No send-back.

## Changes made (file: what changed)
- tests/test_pipeline_check.py:
  - one `#` comment line above `SITE_ROWS = [` (the plan's "4-row" wording, one line);
  - `EQUIV_SITE = "TIMED@incomplete_timed_gate"` after SITE_ROWS;
  - `test_from_site_census`: the 4 inline EQUIVALENT lines replaced by `assert _equivalent_problems(SITE_ROWS) == []`
    (`len(SITE_ROWS) == 17`, `_from_sites` compare and function-name loop kept);
  - `_equivalent_problems(rows)` after `_pins`, exactly 04's code and docstring;
  - `test_from_site_census_equivalent_problems(edits, want)`, the 7 cases of 04 (ids `1-pin`, `3-pin`, `no-pin`,
    `0-equivalent`, `2-equivalent`, `other-site`, `other-column`); OTHER and EQ computed in the body (C5); edit keys
    asserted to be real (site, 3|4) cells; exact list compare;
  - `S7_GUARD` (C1 text) after `S7_SITE`; the guard is now `assert src.count(S7_SITE) == 1, S7_GUARD`;
  - `test_s7_from1_same_output` docstring: 03 step 1's two sentences appended word for word, wrapped between words
    (`git not on PATH` and `-rs` unbroken);
  - `test_s7_guard_text_written()` (one alternation regex loop over S7_GUARD and the docstring);
  - `test_log_plan_only_round_zero_counts(tmp_path)` after `test_log_after_i3_fail_is_written`;
  - `test_zero_count_rule_texts()`.
- .claude/agents/i2-builder.md: step 4, 03 step 5's sentence added after "Paste the command with the number." (RULE_PATHS).
- .claude/agents/i1-reviewer.md: "A plan-only round (no file to create or edit) ends `Log fields: <verdict> | 0 files planned`,
  never an earlier round's count (item 118)." before "Never type a log line by hand (item 045)." Plain `|` (RULE_PATHS).

File counts (this round, main checkout, before writing 05):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
3
$ git status --porcelain -uall -- . ':!work' ':!logs'; echo "git exit $?"
 M .claude/agents/i1-reviewer.md
 M .claude/agents/i2-builder.md
 M tests/test_pipeline_check.py
git exit 0
```
`<n>` = 0 + 3 = 3. Every listed path was made by this round; no index-side path (`M `, `A `, `MM`, `AM`).

## Connectivity check
- [x] every new function/rule is used: `_equivalent_problems` is called by `test_from_site_census` and the 7-case test;
  `EQUIV_SITE` by both; `S7_GUARD` by the guard assert and `test_s7_guard_text_written`; the two agent sentences are read
  by `test_zero_count_rule_texts` and by I1/I2 agents.
- [x] every input has a source, every output has a consumer: SITE_ROWS (live table) feeds the helper; the problem list is
  asserted `== []` or `== want`; S7_GUARD is printed by pytest at the guard (K7' output below).
- [x] every branch ends in a defined result: count != 1 returns a message; wrong place, no pin and wrong pin count each
  append one; no OTHER row → IndexError inside the one test body (fails, never passes); git missing → `NO_GIT` skip
  (0 skips shown under `-rs` below); failed `git status` → the i2 rule says the count is not computed and I2 stops.
- [x] no leftover TODOs or unused files; no doc link changed.

Missing-data policy: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`
prints 38 hits, all pre-existing (`git diff --stat a45cf04 -- ccbot/` empty: 0 new or changed hits). Not seen by the grep:
the new `e.get((r[0], c), k)` keeps a cell's own value when it has no edit (not a default for absent data), and the edit
keys are first asserted to be real (site, 3|4) cells, so a typo fails rather than becoming a no-op (RI-002). No dataclass,
no numeric default, no `>`/`<` test on a possibly-NaN value in the change.
Feasibility numbers (04 Guardrail tests): 1 EQUIVALENT of 34 kills at (TIMED@incomplete_timed_gate, 4) with 2 pins;
S7 site count 1 (L1094); 1 I2 `0 files changed` line in logs/ (item 100) → INCOMPLETE: 100 under M8 (below).

## Test output (pasted, not summarized)
Base, a45cf04, main checkout, before any edit:
```
$ python3 -m pytest -q
1160 passed, 1 skipped in 157.64s (0:02:37)
exit 0
$ python3 -B -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py tests/test_real_data_field.py
639 passed in 104.13s (0:01:44)
exit 0
$ python3 -m pytest -q --collect-only | tail -1
1161 tests collected in 0.41s
```
After the build (a45cf04 + build, main checkout):
```
$ python3 -m pytest -q
1170 passed, 1 skipped in 148.61s (0:02:28)
exit 0
$ python3 -B -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py tests/test_real_data_field.py
649 passed in 87.74s (0:01:27)
exit 0
(no skip line printed: `grep -ci skip` on the output = 0, so the 4 test_s7_from1_same_output ids ran and passed)
$ python3 -m pytest -q --collect-only | tail -1
1171 tests collected in 0.45s
$ diff <(grep "::" base-collect) <(grep "::" after-collect)
> tests/test_pipeline_check.py::test_log_plan_only_round_zero_counts
> tests/test_pipeline_check.py::test_zero_count_rule_texts
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[1-pin]
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[3-pin]
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[no-pin]
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[0-equivalent]
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[2-equivalent]
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-site]
> tests/test_pipeline_check.py::test_from_site_census_equivalent_problems[other-column]
> tests/test_pipeline_check.py::test_s7_guard_text_written
$ python3.11 -m py_compile tests/test_pipeline_check.py
py_compile 3.11 ok   (Python 3.11.18)
```
Final full suite at HEAD 5a4d2a4 + build (main checkout; this is the logged line):
```
$ python3 -m pytest -q
1170 passed, 1 skipped in 131.46s (0:02:11)
exit 0
$ python3 scripts/check_pipeline.py   -> exit 0; 115/116/117 complete, 118 in progress (FULL: next 05),
  RULES BRANCH: none, I3 FAIL: none, A1 FAIL: none, INCOMPLETE: none
```
Suite: 1170 passed, 1 skipped in 131.46s (0:02:11)

Costs (04 Tests 4): collected-id delta 1161 → 1171 = +10 (want +10). Full suite 157.64s → 148.61s / 131.46s; two-file run
104.13s → 87.74s. Timings are noisy: other items' I3/A1 mutant runs shared the machine (load average ~2.1-2.4).

### Mutants (scratch worktree `wt`, bytecode-guarded)
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-118-r1-o136j3ia/pyc-ogbr54bw
```
Runner `mut.py` (in the scratch dir): for each mutant it asserts each replaced text occurs exactly once, writes the
mutant, runs the command with `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir>` in its env, and restores the
original bytes in a `finally`. Code mutants: `python3 -B -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py
tests/test_real_data_field.py`; T mutants: the same with only the pinning test id; K7', M8, M8b: `python3 -m pytest -q`.
```
T1: exit 1 | 1 failed in 1.22s     FAILED test_s7_guard_text_written
T2: exit 1 | 1 failed in 1.10s     FAILED test_s7_guard_text_written
T3: exit 1 | 1 failed in 1.10s     FAILED test_s7_guard_text_written
T4: exit 1 | 1 failed in 1.11s     FAILED test_s7_guard_text_written
T5: exit 1 | 1 failed in 1.10s     FAILED test_s7_guard_text_written
T6a: exit 1 | 1 failed in 0.85s    FAILED test_s7_guard_text_written
T6b: exit 1 | 1 failed in 1.07s    FAILED test_s7_guard_text_written
T7: exit 1 | 1 failed in 1.06s     FAILED test_zero_count_rule_texts
T8: exit 1 | 1 failed in 1.09s     FAILED test_zero_count_rule_texts
T9: exit 1 | 1 failed in 1.04s     FAILED test_zero_count_rule_texts
T10: exit 1 | 1 failed in 0.96s    FAILED test_zero_count_rule_texts
M1: exit 1 | 2 failed, 647 passed in 145.17s (0:02:25)
   FAILED test_from_site_census_equivalent_problems[1-pin]
   FAILED test_from_site_census_equivalent_problems[3-pin]
M2a: exit 1 | 1 failed, 648 passed in 144.85s (0:02:24)
   FAILED test_from_site_census_equivalent_problems[3-pin]
M2b: exit 1 | 1 failed, 648 passed in 145.69s (0:02:25)
   FAILED test_from_site_census_equivalent_problems[1-pin]
M3a: exit 1 | 1 failed, 648 passed in 156.41s (0:02:36)
   FAILED test_from_site_census_equivalent_problems[2-equivalent]
M3b: exit 1 | 1 failed, 648 passed in 148.18s (0:02:28)
   FAILED test_from_site_census_equivalent_problems[0-equivalent]
M4a: exit 1 | 1 failed, 648 passed in 142.92s (0:02:22)
   FAILED test_from_site_census_equivalent_problems[other-column]
M4b: exit 1 | 1 failed, 648 passed in 142.55s (0:02:22)
   FAILED test_from_site_census_equivalent_problems[other-site]
M5: exit 1 | 1 failed, 648 passed in 137.52s (0:02:17)
   FAILED test_from_site_census_equivalent_problems[no-pin]
M9: exit 1 | 1 failed, 648 passed in 149.18s (0:02:29)
   FAILED test_from_site_census_equivalent_problems[other-column]
M10: exit 1 | 8 failed, 641 passed in 143.02s (0:02:23)
   FAILED test_from_site_census
   FAILED test_from_site_census_equivalent_problems[0-equivalent]
   FAILED test_from_site_census_equivalent_problems[1-pin]
   FAILED test_from_site_census_equivalent_problems[2-equivalent]
   FAILED test_from_site_census_equivalent_problems[3-pin]
   FAILED test_from_site_census_equivalent_problems[no-pin]
   FAILED test_from_site_census_equivalent_problems[other-column]
   FAILED test_from_site_census_equivalent_problems[other-site]
```
Unmutated control in `wt` (same pyc dir): `python3 -m pytest -q` → `1170 passed, 1 skipped in 232.28s (0:03:52)`, exit 0.

The first K7' run was stopped by the 30-minute background limit mid-run, so its `finally` did not restore
scripts/check_pipeline.py in `wt`; I restored it with `git checkout HEAD -- scripts/check_pipeline.py` in `wt` (not the
main checkout), made a new pyc dir and re-ran K7', M8, M8b:
```
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-118-r1-o136j3ia/pyc-_okkm4ak
K7p: exit 1 | 4 failed, 1166 passed, 1 skipped in 228.07s (0:03:48)
FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[089-untimed]
FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[089-malformed]
FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[090-control]
FAILED tests/test_pipeline_check.py::test_s7_from1_same_output[089-identity]
  each failure (4 of 4, grep -c = 4):
>       assert src.count(S7_SITE) == 1, S7_GUARD
E       AssertionError: S7 site text in scripts/check_pipeline.py changed or appears more than once: every test_s7_from1_same_output row fails here by design. This is a site-text guard (item 112 04 R2-1), not a kill of S7 FROM-1 (item 118)
M8: exit 1 | 2 failed, 1168 passed, 1 skipped in 208.16s (0:03:28)
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
  E             INCOMPLETE: 100 (log line for I2 does not match its format (item 045): I2 wants "<n> files changed | tests <last line of python3 -m pytest -q, as printed, with its ` in <s>s` time>")
FAILED tests/test_pipeline_check.py::test_log_plan_only_round_zero_counts
  E       assert 2 == 0
M8b: exit 1 | 5 failed, 1165 passed, 1 skipped in 205.27s (0:03:25)
FAILED tests/test_pipeline_check.py::test_log_plan_only_round_zero_counts
FAILED tests/test_pipeline_check.py::test_log_after_blocked_or_not_a_fit_is_written[implementation-I1-NOT A FIT | 0 files planned-steps1-verdict1]
FAILED tests/test_pipeline_check.py::test_round_content_refusal[04-fit]
FAILED tests/test_pipeline_check.py::test_round_content_refusal[04-unfilled]
FAILED tests/test_pipeline_check.py::test_round_open_refuses_later_step
runner exit 0
```
Every failing set equals 04 Tests 3: 24 runs (M1, M2a, M2b, M3a, M3b, M4a, M4b, M5, M9, M10, K7', M8, M8b, T1-T5, T6a, T6b,
T7-T10), 24 killed, 0 survivors, no extra failing id. No failure named an item sent back (no item 071 case).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: .claude/agents/i1-reviewer.md, .claude/agents/i2-builder.md, tests/test_pipeline_check.py; no ccbot/, config/ or data/ file)

## Deviations from plan
1. `test_s7_guard_text_written` uses `test_s7_from1_same_output.__doc__` directly; the docstring wraps between words, so
   "a guard, not a kill" spans a line break in the docstring (not pinned there; the "not a kill" pin is on S7_GUARD).
2. The SITE_ROWS comment is one line of 135 characters, as the plan's "one `#` comment line" (the file already has 17 lines
   over 120 characters).
3. K7', M8, M8b re-run once after a background time-out (above). No code change.
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
Here `RULES BRANCH: none`. The person sees the two agent-file sentences in that diff (after this commit) and in the PR.

## Recurring issues checked (item 013)
Open or ESCALATED entries checked against this output:
- RI-001 (ESCALATED): every count in this file was measured by command (17 rows, 1 of 34 EQUIVALENT, S7 site count 1,
  +10 ids, 0/3 file counts, each mutant's failing set).
- RI-014 (OPEN): no git-depth path added; the mutant worktree is not shallow (`false`), so M8's
  `test_repo_pipeline_has_no_skipped_items` id ran and failed rather than skipping.
GUARDED entries touched: RI-002 (no default; missing EQUIVALENT/pins/OTHER fail; 0 new grep hits), RI-006 (counts by
command), RI-008 (py_compile 3.11 ok), RI-009 (own mkdtemp dir, worktree inside it, no stash), RI-010 (each new sentence
pinned and mutated: T1-T10), RI-012 (exact list compares and phrase pins), RI-015 (env check lines pasted, fresh pyc dir
after the interrupted run).

RI-001: ESCALATED, unchanged (counts measured by command in this item).
RI-014: OPEN, unchanged (no git-depth path; full clone used for M8).
RI-010: GUARDED, unchanged (both new agent sentences pinned; T7-T10 each 1 failed).
