# 05 Build report - 122
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa

Base: f1e52d3 (branch daily-fixes/2026-11-28; 120 and 121 I3 PASS commits landed while this build ran, both touch only work/120, work/121 and logs). The plan was built as written, except the points in Deviations.

## Changes made (file: what changed)
- scripts/check_pipeline.py:
  - constant `MUTANT_ROWS_FROM = 124` after `ROUND_BUILD_FROM`, with the plan's comment;
  - `MUTANT_ROWS_VALUE`, `ROWS_LINE`, `TABLE_DELIM`, each used with `.fullmatch` only;
  - new `mutant_rows_problems(text, step)` (rules a-h with C2's marker-ordinal texts, C3 ASCII digits and int compare, docstring with the known gaps);
  - new block in `incomplete()` after the SCRATCH block, before the verdict block: 05 and 06, missing file skipped, `_read` failure gives `<step> mutant rows not checked (<why>; item 122)` (C4), gate `_rule_seen(..., "MUTANT_ROWS_FROM", env)` → not_seen pair `no Mutant rows check` / `elif unsure(step)` → unchecked / else missing (+ sha7 note);
  - module docstring paragraph "Item 122 (RI-006)" after the 082 paragraph; the `incomplete()` docstring gets the 097-style sentence and Mutant rows in its unchecked list; the 088 cost sentence gets "11 from MUTANT_ROWS_FROM on" (see Deviations).
- tests/test_pipeline_check.py:
  - `_mutant_line(item)` + `_scratch_line` now appends it (docstring says so, C1);
  - T1 `test_mutant_rows_fixtures` (25 params in round 1: a-p, q-a, q-f, r, t, u, v, v2, v3, w; 28 from round 2 with x, x2, y) + `test_mutant_rows_template_line_is_rule_c` (s);
  - T2 `test_mutant_rows_incomplete_05_06` [05-b, 06-f];
  - T3 `test_mutant_rows_cutoff_boundary` [FROM, FROM-1];
  - T4 `test_mutant_rows_gate_follows_rule_file_of_05_commit` [G-not-seen, G-seen];
  - T5 `test_mutant_rows_unreadable_05_not_checked`, `test_mutant_rows_absent_step_file_no_entry`, `test_mutant_rows_no_anchor_env_is_strict`, and SE_CASES `mutant05` / `mutant06` (4 params: shallow, nogit); the cutoff loop has `cp.MUTANT_ROWS_FROM`;
  - T6 `test_mutant_rows_real_replays` [r1-114, r2-115] (insert point found by the table header text, asserted once);
  - T7 `test_mutant_rows_template_line` (2), `test_mutant_rows_verification_quotes_05_in_prose`, `test_mutant_rows_agent_texts` (2), `test_mutant_rows_build_plan_bullet`;
  - T8 SITE_ROWS row `MUTANT_ROWS@incomplete`, `len(SITE_ROWS) == 18` (17 read at build time + 1);
  - T0 fixture fixes: S7 `test_unfilled_template_suite_line_is_incomplete` (want gains the rule c entry, placeholder read from the template like `holder`), `test_unreadable_06` and `test_unreadable_05_at_suite_check` (expected text gains `<step> mutant rows not checked (...; item 122)`). No assert removed or weakened.
- templates/build-report.md and templates/verification.md: the column-0 line `Mutant rows: <n from the runner's fenced ROWS line; or none (<reason>)>` plus one prose sentence (verification adds C6's clause), under `## Test output` / `## Tests re-run`.
- templates/build-plan.md: the item 122 bullet under `## Guardrail tests`, after 120's Guard flags line (kept).
- .claude/agents/i2-builder.md: the ROWS sentence right after the `Scratch dir:` sentence. .claude/agents/i3-verifier.md: the same sentence plus C6's clause in step 3.
- Round 3 (A1 FAIL 2026-11-29, logs/audit/2026-11-29-122.md): tests/test_pipeline_check.py only. MR_CASES gains z1, z2, z3, z3b (A1's three shapes) and z4, z5, z6 (three more rule e/regex parts my own conjunct list found untested); the T1 docstring names them. scripts/check_pipeline.py and every other file unchanged.
- Steps 4-7 (templates/, .claude/agents/) are RULE_PATHS: they need the person's OK in PR review; the PR description must name them.

File counts (commands, from the repo root, before this 05 was written):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
7
```
7 files changed, 0 new.

## Connectivity check
- [x] every new function/rule is used: `mutant_rows_problems` is called by `incomplete()` and by T1/T6; `MUTANT_ROWS_FROM` by the `incomplete()` compare and the `_rule_seen` gate; the three regexes inside `mutant_rows_problems`; `_mutant_line` by `_scratch_line`; `_mr_*` helpers by the new tests.
- [x] every input has a source, every output has a consumer: 05/06 via `_read`; entries go to INCOMPLETE (exit 1), RULE NOT SEEN, or INCOMPLETE NOT CHECKED.
- [x] every branch ends in a defined result: absent file → no entry (classify reports it); unreadable → C4 entry; gate False → RULE NOT SEEN pair; unsure → unchecked; else strict. Inside the function every rule returns an entry or [].
- [x] no leftover TODOs or unused files: no new files; the scratch-only runner lives in the scratch dir.
- Round 3: no new function, rule or file; the seven new MR_CASES entries are read by T1's parametrize (35 params, in the suite); `git diff -U0 tests/test_pipeline_check.py` has 0 hits for the missing-data grep patterns and adds no TODO. The runner and table generator stay in the scratch dir.
- Round 2: no new function, rule or file; the three new MR_CASES entries are read by T1's parametrize (28 params, run in the suite); `git diff -U0 tests/test_pipeline_check.py` has 0 hits for the missing-data grep patterns and adds no TODO.

Missing-data policy: no `ccbot/` file changed (`git diff --stat -- ccbot/` is empty), so the ccbot grep (`grep -rnE ... ccbot/ | wc -l` → 38) has 0 new or changed hits. The same patterns grepped over `git diff -U0 scripts/check_pipeline.py`: 0 hits. No dataclass added. The only comparisons are on ints (counts, IDs), so there is no NaN case. A missing marker, value, table or ROWS line is never 0 rows: each is an entry (T1 d, e, f, i, u; T6 r1).

## Test output (pasted, not summarized)
T0 fixture census (plan C1). N0 is the full suite in the scratch worktree with the check built and `_mutant_line` returning "" (the helper disabled). N1 is the main checkout with the helper, before the T0 fixture fixes:
```
N0: 159 failed, 1093 passed, 1 skipped in 278.67s (0:04:38)
    134 FAILED tests/test_pipeline_check.py
     25 FAILED tests/test_real_data_field.py
N1: 4 failed, 1248 passed, 1 skipped in 162.98s (0:02:42)
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
FAILED tests/test_pipeline_check.py::test_unfilled_template_suite_line_is_incomplete
FAILED tests/test_pipeline_check.py::test_unreadable_06 - AssertionError: 150...
FAILED tests/test_pipeline_check.py::test_unreadable_05_at_suite_check - Asse...
```
In N1, `test_repo_pipeline_has_no_skipped_items` failed only on `I3 FAIL: 120` (120's I3 round 2 had not committed yet). This was expected and is not a defect of this build (item 071); it passes in the final run below. The other three are the hand-written fixtures at ID >= 124 that read a template (S7) or write an unreadable 05/06. Each was fixed by extending its expected text (see Changes).

T10, the real repo after the build (`python3 scripts/check_pipeline.py`, exit 0; lines for 120-123 and the summary lines):
```
120: awaiting A1 (FULL)
121: complete (FULL)
122: in progress (FULL: next 05)
123: in progress (FULL: next 05)
I3 FAIL: none
A1 FAIL: none
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
UNREADABLE: none
SKIPPED: none
```

Full suite, from the repo root, `python3 -m pytest -q`, last line as printed:
```
1252 passed, 1 skipped in 157.71s (0:02:37)
```
Round 1's `Suite:` line read `1252 passed, 1 skipped in 157.71s (0:02:37)`; the current one is in the round 2 section.

T9 mutants, run in the scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/wt` (detached at f1e52d3, with all 7 built files copied in and checked with `cmp` before the first mutant). The runner `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/runner.py` copies each mutant over scripts/check_pipeline.py, runs only its named test, and restores the file from `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/orig/`. The RI-015 env line, from `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-9q3unh5w
```
Every runner row also prints the same check for its own new pyc dir (ENV column). Table below: one row per mutant, BUILD (unmutated) not a row; the count comes from the runner's `ROWS` line.

Mutant rows: 18

| Id | Mutant | Must fail (04) | Failed (measured) | Outcome | pytest line |
|---|---|---|---|---|---|
| m1 | e2 `if len(body) != n:` → `==` | (b) | test_mutant_rows_fixtures[b] | KILLED (assert) | 1 failed in 1.07s |
| m2 | rule b `return [<no marker entry>]` → `return []` | (f) | test_mutant_rows_fixtures[f] | KILLED (assert) | 1 failed in 1.11s |
| m3 | h1 `if len(counts) != len(found):` → `if False:` | (d) | test_mutant_rows_fixtures[d] | KILLED (assert) | 1 failed in 1.05s |
| m4 | ROWS lines read from `state in ("in", "out")` | (m) | test_mutant_rows_fixtures[m] | KILLED (assert) | 1 failed in 1.06s |
| m5 | `ROWS_LINE.fullmatch` → `.search` | (n) | test_mutant_rows_fixtures[n] | KILLED (assert) | 1 failed in 1.11s |
| m6 | rule f `if twice:` → `if False:` | (l) | test_mutant_rows_fixtures[l] | KILLED (assert) | 1 failed in 1.11s |
| m7 | blank/EOF-after-body test removed (`if not table:` only) | (p) | test_mutant_rows_fixtures[p] | KILLED (assert) | 1 failed in 1.19s |
| m8 | rule d `if len(counts) < len(markers) and ...` → `if False:` | (h) | test_mutant_rows_fixtures[h] | KILLED (assert) | 1 failed in 1.14s |
| m9 | cutoff `>= MUTANT_ROWS_FROM` → `>` | T3[FROM] | test_mutant_rows_cutoff_boundary[FROM] | KILLED (assert) | 1 failed in 1.37s |
| m10 | gate removed: `seen, sha7 = None, ""` | T4[G-not-seen] | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | KILLED (assert) | 1 failed in 1.57s |
| m11 | b/c early returns removed (both entries kept, rules d-h still run) | (e) | test_mutant_rows_fixtures[e] | KILLED (assert) | 1 failed in 1.13s |
| m12 | `\S` dropped from the none reason | (t) | test_mutant_rows_fixtures[t] | KILLED (assert) | 1 failed in 1.15s |
| m13 | delimiter row `TABLE_DELIM.fullmatch` → `.startswith("\|")` | (u) | test_mutant_rows_fixtures[u] | KILLED (assert) | 1 failed in 1.09s |
| m14 | marker value `[1-9][0-9]*` → `[1-9]\d*` | (v2) | test_mutant_rows_fixtures[v2] | KILLED (assert) | 1 failed in 1.06s |
| m15 | first-cell split `(?<!\\)\|` → `\|` | (w) | test_mutant_rows_fixtures[w] | KILLED (assert) | 1 failed in 1.09s |
| m16 | site-local `MUTANT_ROWS_FROM - 1` | T3[FROM-1] | test_mutant_rows_cutoff_boundary[FROM-1] | KILLED (assert) | 1 failed in 1.26s |
| m17 | `elif unsure(step)` branch removed in the item 122 block | SE mutant05-shallow | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow] | KILLED (assert) | 1 failed in 1.01s |
| m18 | ROWS_LINE `[0-9]+` → `\d+` | (v3) | test_mutant_rows_fixtures[v3] | KILLED (assert) | 1 failed in 1.06s |

Runner output, whole:
```
BUILD exit 0 | 18 passed in 2.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-BUILD-_prywsin
m1 KILLED assert | test_mutant_rows_fixtures[b] | 1 failed in 1.07s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m1-nhidfz55
m2 KILLED assert | test_mutant_rows_fixtures[f] | 1 failed in 1.11s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m2-6vm4ypzo
m3 KILLED assert | test_mutant_rows_fixtures[d] | 1 failed in 1.05s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m3-1oakg80m
m4 KILLED assert | test_mutant_rows_fixtures[m] | 1 failed in 1.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m4-webjq7jj
m5 KILLED assert | test_mutant_rows_fixtures[n] | 1 failed in 1.11s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m5-80m5o9um
m6 KILLED assert | test_mutant_rows_fixtures[l] | 1 failed in 1.11s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m6-xh06jsyr
m7 KILLED assert | test_mutant_rows_fixtures[p] | 1 failed in 1.19s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m7-x2tze3gh
m8 KILLED assert | test_mutant_rows_fixtures[h] | 1 failed in 1.14s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m8-j4jqqnep
m9 KILLED assert | test_mutant_rows_cutoff_boundary[FROM] | 1 failed in 1.37s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m9-k6se22g2
m10 KILLED assert | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | 1 failed in 1.57s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m10-tvfw_71g
m11 KILLED assert | test_mutant_rows_fixtures[e] | 1 failed in 1.13s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m11-ejyy8ayz
m12 KILLED assert | test_mutant_rows_fixtures[t] | 1 failed in 1.15s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m12-0s26fnrh
m13 KILLED assert | test_mutant_rows_fixtures[u] | 1 failed in 1.09s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m13-w8abmy8m
m14 KILLED assert | test_mutant_rows_fixtures[v2] | 1 failed in 1.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m14-yq6dfxq3
m15 KILLED assert | test_mutant_rows_fixtures[w] | 1 failed in 1.09s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m15-pfil54gu
m16 KILLED assert | test_mutant_rows_cutoff_boundary[FROM-1] | 1 failed in 1.26s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m16-6df17z_e
m17 KILLED assert | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow] | 1 failed in 1.01s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m17-5miost3u
m18 KILLED assert | test_mutant_rows_fixtures[v3] | 1 failed in 1.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2/pyc-m18-8tmlt5or
RESTORED
ROWS 18 OK 18
```
None of the mutants is equivalent: 18 of 18 killed, all by assert.

## Test output (round 2, pasted)
Round 2 fixes 06 r1 (I3 FAIL, d60ef77). Base of this round: HEAD 1501b0c (main merged in; 123's build 12b9a91 also touches tests/test_pipeline_check.py, other lines). Only tests/test_pipeline_check.py changes: three T1 params in MR_CASES and the T1 docstring. scripts/check_pipeline.py is unchanged, so no plan step changes and nothing goes to I1.
- `x`: `Mutant rows: none (a)` + `Mutant rows: none (b)`, no ROWS line → `[MR_D]` (06 problem 1, rule d's "any other marker" half);
- `x2`: `Mutant rows: none (docs only)` + a count marker with its table, no ROWS line → `[MR_D]` (the same half, mixed markers);
- `y`: `Mutant rows: 2`, blank, `prose line`, a delimiter row, two `|` body rows, blank, fenced `ROWS 2` → `[_mr_e1(2)]` (06 problem 2, header must be a `|` line).

File counts (commands, from the repo root, before this section was written; against HEAD 1501b0c, which holds round 1's 7 files):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
1
```
1 file changed in this round, 0 new.

T1 alone (main checkout, after the edit): `28 passed in 2.30s`.

Full suite, from the repo root, `python3 -m pytest -q`, after the edit; failing lines and last line as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1263 passed, 1 skipped in 282.94s (0:04:42)
```
Round 2's `Suite:` line read `1 failed, 1263 passed, 1 skipped in 282.94s (0:04:42)`; the current one is in the round 3 section.

The one failure is expected and not a defect of this build (item 071): 122's I3 FAIL 06 is committed, and the test's only failing lines are `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122`; `INCOMPLETE: none`, `SKIPPED: none`. `python3 scripts/check_pipeline.py` in the main checkout: exit 1 with the same `I3 FAIL: 122` line, every other summary line `none` (RULE NOT SEEN only 083), `123: in progress (FULL: next 06)`.

Mutants, round 2. Scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/wt`, `git worktree add --detach` at HEAD 1501b0c, with the round-2 tests/test_pipeline_check.py copied in. Before the first mutant, `cmp` against the main checkout passed for all 7 built files (`item 122` line counts: check_pipeline.py 14, test_pipeline_check.py 23, the 5 template/agent files 1 each), and `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/orig/check_pipeline.py` equals the worktree's file. The runner `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/runner.py` (from round 1's, plus m19, m20, e1-e5) writes each mutant over scripts/check_pipeline.py, runs its named test(s) and restores the file from orig/. After the run, `cmp` orig vs worktree passed, and the worktree's `git status --porcelain` shows only ` M tests/test_pipeline_check.py`. Each run has a fresh pyc dir (RI-015); a check line from the same env:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-env-8nho6kge
```
The e rows run the whole tests/test_pipeline_check.py and tests/test_real_data_field.py with `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`. That test reads the worktree's own work/, where 122 is in I3 FAIL (item 071). The `BUILD-EQ` baseline row shows the same set passes unmutated. A first pass without the deselect was stopped after e3. It had marked e1-e3 KILLED by that one repo test only (`1 failed, 736 passed`), which says nothing about the mutant. Its output is kept in `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/mutants-aborted.txt`, and the file was restored and checked with `cmp` before the re-run. Below: one row per mutant; BUILD and BUILD-EQ are not rows; the count comes from the runner's `ROWS` line.

Mutant rows: 25

| Id | Mutant | Test run | Outcome |
|---|---|---|---|
| m1 | e2 `if len(body) != n:` → `==` | test_mutant_rows_fixtures[b] | KILLED (assert) |
| m2 | rule b `return [<no marker entry>]` → `return []` | test_mutant_rows_fixtures[f] | KILLED (assert) |
| m3 | h1 `if len(counts) != len(found):` → `if False:` | test_mutant_rows_fixtures[d] | KILLED (assert) |
| m4 | ROWS lines read from `state in ("in", "out")` | test_mutant_rows_fixtures[m] | KILLED (assert) |
| m5 | `ROWS_LINE.fullmatch` → `.search` | test_mutant_rows_fixtures[n] | KILLED (assert) |
| m6 | rule f `if twice:` → `if False:` | test_mutant_rows_fixtures[l] | KILLED (assert) |
| m7 | blank/EOF-after-body test removed (`if not table:` only) | test_mutant_rows_fixtures[p] | KILLED (assert) |
| m8 | rule d `if len(counts) < len(markers) and ...` → `if False:` | test_mutant_rows_fixtures[h] | KILLED (assert) |
| m9 | cutoff `>= MUTANT_ROWS_FROM` → `>` | test_mutant_rows_cutoff_boundary[FROM] | KILLED (assert) |
| m10 | gate removed: `seen, sha7 = None, ""` | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | KILLED (assert) |
| m11 | b/c early returns removed | test_mutant_rows_fixtures[e] | KILLED (assert) |
| m12 | `\S` dropped from the none reason | test_mutant_rows_fixtures[t] | KILLED (assert) |
| m13 | delimiter row `TABLE_DELIM.fullmatch` → `.startswith("\|")` | test_mutant_rows_fixtures[u] | KILLED (assert) |
| m14 | marker value `[1-9][0-9]*` → `[1-9]\d*` | test_mutant_rows_fixtures[v2] | KILLED (assert) |
| m15 | first-cell split `(?<!\\)\|` → `\|` | test_mutant_rows_fixtures[w] | KILLED (assert) |
| m16 | site-local `MUTANT_ROWS_FROM - 1` | test_mutant_rows_cutoff_boundary[FROM-1] | KILLED (assert) |
| m17 | `elif unsure(step)` branch removed in the item 122 block | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow] | KILLED (assert) |
| m18 | ROWS_LINE `[0-9]+` → `\d+` | test_mutant_rows_fixtures[v3] | KILLED (assert) |
| m19 | rule d `(len(markers) > 1 or found)` → `(found)` (06 r1 x6) | test_mutant_rows_fixtures[x], [x2] | KILLED (assert) |
| m20 | header `rows[k][0].startswith("\|")` dropped (06 r1 x7) | test_mutant_rows_fixtures[y] | KILLED (assert) |
| e1 | blank-skip loop `rows[k][1] == "out"` dropped | whole pipeline + real-data files | SURVIVED, EQUIVALENT |
| e2 | header `rows[k][1] == "out"` dropped | whole pipeline + real-data files | SURVIVED, EQUIVALENT |
| e3 | delimiter row `rows[k + 1][1] == "out"` dropped | whole pipeline + real-data files | SURVIVED, EQUIVALENT |
| e4 | body loop `rows[k][1] == "out"` dropped (06 r1 x8) | whole pipeline + real-data files | SURVIVED, EQUIVALENT |
| e5 | end-of-table `rows[k][1] == "out"` dropped | whole pipeline + real-data files | SURVIVED, EQUIVALENT |

Runner output, whole (exit 0):
```
BUILD exit 0 | 21 passed in 9.00s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-BUILD-h0_3mn67
BUILD-EQ exit 0 | 736 passed, 1 deselected in 234.88s (0:03:54) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-BUILD-EQ-kqhg01dk
m1 KILLED assert | test_mutant_rows_fixtures[b] | 1 failed in 1.45s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m1-9muzqrxk
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[b] - assert []...
m2 KILLED assert | test_mutant_rows_fixtures[f] | 1 failed in 1.56s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m2-21dbe3xb
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[f] - assert []...
m3 KILLED assert | test_mutant_rows_fixtures[d] | 1 failed in 2.05s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m3-jr5oevt9
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[d] - assert []...
m4 KILLED assert | test_mutant_rows_fixtures[m] | 1 failed in 1.31s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m4-_eher05n
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[m] - assert []...
m5 KILLED assert | test_mutant_rows_fixtures[n] | 1 failed in 1.75s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m5-y6laoxln
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[n] - assert []...
m6 KILLED assert | test_mutant_rows_fixtures[l] | 1 failed in 1.46s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m6-bg58y1hn
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[l] - Assertion...
m7 KILLED assert | test_mutant_rows_fixtures[p] | 1 failed in 1.34s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m7-5trlgeq4
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[p] - assert []...
m8 KILLED assert | test_mutant_rows_fixtures[h] | 1 failed in 1.31s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m8-hng_lakq
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[h] - assert ["...
m9 KILLED assert | test_mutant_rows_cutoff_boundary[FROM] | 1 failed in 8.74s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m9-04pu8ghe
    FAILED tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
m10 KILLED assert | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] | 1 failed in 2.44s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m10-115wx2zy
    FAILED tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
m11 KILLED assert | test_mutant_rows_fixtures[e] | 1 failed in 1.33s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m11-6_nezh1h
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[e] - assert ["...
m12 KILLED assert | test_mutant_rows_fixtures[t] | 1 failed in 1.61s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m12-vqf2zzze
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[t] - assert []...
m13 KILLED assert | test_mutant_rows_fixtures[u] | 1 failed in 1.53s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m13-rzarptdb
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[u] - assert ["...
m14 KILLED assert | test_mutant_rows_fixtures[v2] | 1 failed in 1.93s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m14-v8vbs98o
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2] - assert [...
m15 KILLED assert | test_mutant_rows_fixtures[w] | 1 failed in 1.68s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m15-hmdvnbvs
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[w] - Assertion...
m16 KILLED assert | test_mutant_rows_cutoff_boundary[FROM-1] | 1 failed in 2.01s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m16-63pxel_s
    FAILED tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM-1]
m17 KILLED assert | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow] | 1 failed in 1.86s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m17-o_xyq6ey
    FAILED tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
m18 KILLED assert | test_mutant_rows_fixtures[v3] | 1 failed in 1.47s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m18-xzfcgyh5
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3] - assert [...
m19 KILLED assert | test_mutant_rows_fixtures[x], test_mutant_rows_fixtures[x2] | 2 failed in 1.56s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m19-r5pub369
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[x] - assert []...
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2] - assert [...
m20 KILLED assert | test_mutant_rows_fixtures[y] | 1 failed in 1.44s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-m20-a2nvx3k6
    FAILED tests/test_pipeline_check.py::test_mutant_rows_fixtures[y] - assert []...
e1 SURVIVED EQUIVALENT assert | whole tests/test_pipeline_check.py + tests/test_real_data_field.py | 736 passed, 1 deselected in 212.59s (0:03:32) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-e1-90cflwnq
e2 SURVIVED EQUIVALENT assert | whole tests/test_pipeline_check.py + tests/test_real_data_field.py | 736 passed, 1 deselected in 211.59s (0:03:31) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-e2-cybvgicr
e3 SURVIVED EQUIVALENT assert | whole tests/test_pipeline_check.py + tests/test_real_data_field.py | 736 passed, 1 deselected in 199.11s (0:03:19) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-e3-3noppve9
e4 SURVIVED EQUIVALENT assert | whole tests/test_pipeline_check.py + tests/test_real_data_field.py | 736 passed, 1 deselected in 181.96s (0:03:01) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-e4-gm1ty49x
e5 SURVIVED EQUIVALENT assert | whole tests/test_pipeline_check.py + tests/test_real_data_field.py | 736 passed, 1 deselected in 178.24s (0:02:58) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx/pyc-e5-1nxvbj6m
RESTORED
ROWS 25 OK 20 EQUIV 5
```
20 of 20 non-equivalent mutants killed, all by assert. m19 and m20 are 06 r1's x6 and x7, now killed by x/x2 and y.

Equivalent mutants (e1-e5, 06 r1 x8 and the delimiter-row state check, plus the three other `== "out"` state tests of the table walk). Each survived the two whole test files. The reason comes from `_md_lines`: a line's state is "mark" only when it fullmatches FENCE_OPEN (` {0,3}` then 3+ backticks or tildes) or is the closer (` {0,3}` then the fence char), so a "mark" line never starts with `|` and is never blank. An "in" line comes only after a "mark" line. The walk starts at the marker (an "out" line). It steps one line at a time, and every step is guarded by `not strip()` (blank), `startswith("|")` or `TABLE_DELIM.fullmatch` (starts with `|`). A "mark" line fails all three, so the walk stops at it and never reaches an "in" line. So in e1 (blank skip), e2 (header), e3 (delimiter row), e4 (body) and e5 (end-of-table blank), `rows[..][1] == "out"` is always true whenever the other half of the conjunct is true. Dropping it changes no result. The checks stay in the code as documentation of the intent. No pin test is added, because no input can tell the mutant from the original.

## Test output (round 3, pasted)
Round 3 fixes A1's FAIL (logs/audit/2026-11-29-122.md, 07 at 4a16525): rule parts a ("out"), g ("stripped") and e ("or the end of the file") had no killing test. Base of this round: HEAD 4a16525. Only tests/test_pipeline_check.py changes (MR_CASES and the T1 docstring); scripts/check_pipeline.py is unchanged, so nothing goes to I1.
- `z1`: `x`, then a fence holding `Mutant rows: none (quoted)` → `[MR_NONE]` (A-mkstate);
- `z2`: `Mutant rows: 2`, blank, 2-row table, blank, a fence holding `    ROWS 2` (4 spaces) → `[]` (A-strip);
- `z3` / `z3b`: fenced `ROWS 2`, blank, `Mutant rows: 2`, blank, a 2-row table as the last lines, with and without a trailing newline → `[]` (A-eof);
- `z4`: `x`, `Mutant rows: 2`, blank, end of file → `[_mr_e1(2), _mr_h1(1, 0)]` (skip loop `k < len(rows)`, end test `not table`);
- `z5`: `Mutant rows: 2`, blank, `| S1 |` as the last line → `[_mr_e1(2), _mr_h1(1, 0)]` (header `k + 1 < len(rows)`);
- `z6`: a table whose delimiter row is `|---|---|---|x`, fenced `ROWS 2` → `[_mr_e1(2)]` (TABLE_DELIM `.fullmatch`, not `.match`).

z4-z6 are not in A1's list. I re-listed every conjunct of `mutant_rows_problems` and of the item 122 block of `incomplete()` myself: each operand of every `and`/`or`, each compare, each `if`/`while` test, each regex call and each `.strip()` in a test, one mutant each (ids below, one per conjunct). The first pass of this runner (`mut1.txt` in the scratch dir, before z4-z6 existed) ended `ROWS 52 KILLED 43 SURVIVED 9 (w1,w2,t1,t2,t4,t5,y2,x1,x3)`: w1, t1, t5 and x1 were real misses beyond A1's three, so I added z4-z6 and re-ran. That first-pass ROWS line is quoted here in prose; the table below is the second pass.

File counts (commands, from the repo root, before this section was written; against HEAD 4a16525):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
1
```
1 file changed in this round, 0 new.

T1 alone (main checkout, after the edit), `python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k mutant_rows_fixtures`: `35 passed, 670 deselected in 1.04s`.

Full suite, from the repo root, `python3 -m pytest -q`, after the edit; failing lines and last line as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1270 passed, 1 skipped in 165.95s (0:02:45)
```
Suite: 1 failed, 1270 passed, 1 skipped in 165.95s (0:02:45)

The one failure is expected and not a defect of this build (item 071): 122's A1 FAIL 07 is committed (4a16525). The test's only non-`complete`/`none` lines are `122: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))`, `A1 FAIL: 122`, the known `RULE NOT SEEN: 083` and the OPEN BRANCHES note; `INCOMPLETE: none`, `SKIPPED: none`, `I3 FAIL: none`. `python3 scripts/check_pipeline.py` in the main checkout: exit 1, same lines; 120, 121, 123 `complete (FULL)`. 1270 = round 2's 1263 + 7 new T1 params.

Mutants, round 3. Scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/wt`, `git worktree add --detach` at HEAD 4a16525, with the round-3 tests/test_pipeline_check.py copied in. Before the first mutant, `cmp` against the main checkout passed for all 7 built files (scripts/check_pipeline.py, tests/test_pipeline_check.py, templates/build-report.md, templates/verification.md, templates/build-plan.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md), and `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/orig/check_pipeline.py` equals the worktree's file. The runner `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/runner.py` asserts that the target equals orig/ and `git show HEAD:scripts/check_pipeline.py` (`pre:` line), that each mutation anchor occurs exactly once, runs an unmutated BASE row on the same selection (`tests/test_pipeline_check.py -k "mutant_rows or shallow_elif"`, 73 collected) and asserts it exits 0 with no failed id, asserts every row's collected total equals BASE's, and restores and `cmp`s the file after each row. So every failed id in a KILLED row passed in BASE. Each row has a fresh `pyc-<row>-` mkdtemp dir as PYTHONPYCACHEPREFIX with PYTHONDONTWRITEBYTECODE=1 and prints its env check (`ENV True <dir>`, RI-015). After both runs `cmp` orig vs worktree passed (`cmp-after OK`) and the worktree's `git status --porcelain` shows only ` M tests/test_pipeline_check.py`. Below: one row per mutant; BASE is not a row; the count comes from the runner's `ROWS` line. The table is generated from the runner output by `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/mktable.py`; the Failed cell shows the first 3 ids.

Mutant rows: 52

| Id | Conjunct mutated | Outcome | Failed (ids passing in BASE) |
|---|---|---|---|
| a1 | rule a marker `state == "out"` | KILLED | test_mutant_rows_fixtures[z1] |
| a2 | rule a marker `startswith("Mutant rows:")` | KILLED | test_shallow_elif_branch_goes_to_unchecked[timed05-shallow], test_shallow_elif_branch_goes_to_unchecked[timed05-nogit], test_shallow_elif_branch_goes_to_unchecked[batch05-shallow] (+56 more) |
| a3 | rule c value `.strip()` | KILLED | test_shallow_elif_branch_goes_to_unchecked[timed05-shallow], test_shallow_elif_branch_goes_to_unchecked[timed05-nogit], test_shallow_elif_branch_goes_to_unchecked[batch05-shallow] (+56 more) |
| b1 | rule b `if not markers` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] (+10 more) |
| c1 | rule c `MUTANT_ROWS_VALUE.fullmatch` | KILLED | test_mutant_rows_fixtures[v2] |
| c2 | rule c `if bad: return bad` | KILLED | test_mutant_rows_fixtures[o], test_mutant_rows_fixtures[t], test_mutant_rows_fixtures[v] (+2 more) |
| c3 | rule c count `[1-9][0-9]*` first digit | KILLED | test_mutant_rows_fixtures[o] |
| c4 | rule c none reason `\S` | KILLED | test_mutant_rows_fixtures[t] |
| c5 | rule c count `[0-9]` ASCII | KILLED | test_mutant_rows_fixtures[v2] |
| g1 | rule g `state == "in"` | KILLED | test_mutant_rows_fixtures[m] |
| g2 | rule g `line.strip()` | KILLED | test_mutant_rows_fixtures[z2] |
| g3 | rule g `ROWS_LINE.fullmatch` | KILLED | test_mutant_rows_fixtures[n] |
| g4 | rule g ROWS digits `[0-9]` ASCII | KILLED | test_mutant_rows_fixtures[v3] |
| n1 | counts filter `not v.startswith("none")` | KILLED | test_shallow_elif_branch_goes_to_unchecked[timed05-shallow], test_shallow_elif_branch_goes_to_unchecked[timed05-nogit], test_shallow_elif_branch_goes_to_unchecked[batch05-shallow] (+28 more) |
| d1 | rule d `len(counts) < len(markers)` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+16 more) |
| d2 | rule d `len(markers) > 1` | KILLED | test_mutant_rows_fixtures[x], test_mutant_rows_fixtures[x2] |
| d3 | rule d `found` | KILLED | test_mutant_rows_fixtures[h] |
| w1 | rule e skip `k < len(rows)` | KILLED | test_mutant_rows_fixtures[z4] |
| w2 | rule e skip `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 743 passed, 1 deselected in 169.52s (0:02:49)) | none |
| w3 | rule e skip `not rows[k][0].strip()` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+16 more) |
| t1 | rule e header `k + 1 < len(rows)` | KILLED | test_mutant_rows_fixtures[z4], test_mutant_rows_fixtures[z5] |
| t2 | rule e header `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 743 passed, 1 deselected in 181.36s (0:03:01)) | none |
| t3 | rule e header `startswith("\|")` | KILLED | test_mutant_rows_fixtures[y] |
| t4 | rule e delim `rows[k + 1][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 743 passed, 1 deselected in 184.38s (0:03:04)) | none |
| t5 | rule e delim `TABLE_DELIM.fullmatch` | KILLED | test_mutant_rows_fixtures[z6] |
| t6 | rule e `if table:` (body walk) | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+16 more) |
| y1 | rule e body `k < len(rows)` | KILLED | test_mutant_rows_fixtures[z3], test_mutant_rows_fixtures[z3b] |
| y2 | rule e body `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 743 passed, 1 deselected in 191.75s (0:03:11)) | none |
| y3 | rule e body `startswith("\|")` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+14 more) |
| x1 | rule e end `not table` | KILLED | test_mutant_rows_fixtures[z4] |
| x2 | rule e end `k == len(rows)` (A-eof) | KILLED | test_mutant_rows_fixtures[z3], test_mutant_rows_fixtures[z3b] |
| x3 | rule e end `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 743 passed, 1 deselected in 205.25s (0:03:25)) | none |
| x4 | rule e end `not rows[k][0].strip()` | KILLED | test_mutant_rows_fixtures[p] |
| x5 | rule e `continue` after e1 entry | KILLED | test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[u], test_mutant_rows_fixtures[y] (+3 more) |
| e2 | rule e2 `len(body) != n` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+16 more) |
| f1 | rule f split `(?<!\\)\\|` | KILLED | test_mutant_rows_fixtures[w] |
| f2 | rule f id `.strip()` | KILLED | test_mutant_rows_fixtures[l] |
| f3 | rule f `ids.count(x) > 1` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+16 more) |
| f4 | rule f `if twice` | KILLED | test_mutant_rows_fixtures[l] |
| h1 | rule h `len(counts) != len(found)` | KILLED | test_mutant_rows_fixtures[d], test_mutant_rows_fixtures[m], test_mutant_rows_fixtures[n] (+4 more) |
| h2 | rule h pair `n != r` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+16 more) |
| i1 | block cutoff `>= MUTANT_ROWS_FROM` | KILLED | test_mutant_rows_cutoff_boundary[FROM] |
| i2 | block cutoff site-local `MUTANT_ROWS_FROM` | KILLED | test_mutant_rows_cutoff_boundary[FROM-1] |
| i3 | block steps `("05", "06")` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit], test_mutant_rows_incomplete_05_06[06-f] |
| i4 | block `if not path.exists()` | KILLED | test_mutant_rows_absent_step_file_no_entry |
| i5 | block `if why` (unreadable) | KILLED | test_mutant_rows_unreadable_05_not_checked |
| i6 | block `if problems` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] |
| i7 | block gate `_rule_seen(...)` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] |
| i8 | block gate `seen is False` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] (+5 more) |
| i9 | block `elif unsure(step)` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] |
| i10 | block note `seen is None` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen] |
| i11 | block note `sha7` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit], test_mutant_rows_incomplete_05_06[05-b] (+2 more) |

Runner output, whole except that a row's FAILED lines are cut to the first 3 (the cut is marked; every line is in `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/mut.txt`):
```
pre: scripts/check_pipeline.py == orig == HEAD:scripts/check_pipeline.py
BASE exit 0 | 73 passed, 632 deselected in 3.75s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-BASE-1e9x_c47
a1 KILLED | 1 failed, 72 passed, 632 deselected in 3.81s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-a1-01jooh0p
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z1]
a2 KILLED | 59 failed, 14 passed, 632 deselected in 14.00s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-a2-yc36lodx
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    ... 56 more FAILED lines (whole list in mut.txt)
a3 KILLED | 59 failed, 14 passed, 632 deselected in 13.70s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-a3-eidch905
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    ... 56 more FAILED lines (whole list in mut.txt)
b1 KILLED | 13 failed, 60 passed, 632 deselected in 6.15s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-b1-sqx669oq
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    ... 10 more FAILED lines (whole list in mut.txt)
c1 KILLED | 1 failed, 72 passed, 632 deselected in 4.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-c1-014bdtpg
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
c2 KILLED | 5 failed, 68 passed, 632 deselected in 4.53s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-c2-zhkver6b
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v]
    ... 2 more FAILED lines (whole list in mut.txt)
c3 KILLED | 1 failed, 72 passed, 632 deselected in 3.83s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-c3-knjpsa8t
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
c4 KILLED | 1 failed, 72 passed, 632 deselected in 3.83s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-c4-eru0h2jk
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
c5 KILLED | 1 failed, 72 passed, 632 deselected in 3.83s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-c5-p409ojr1
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
g1 KILLED | 1 failed, 72 passed, 632 deselected in 3.87s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-g1-4rzpo1ls
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
g2 KILLED | 1 failed, 72 passed, 632 deselected in 3.78s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-g2-q9zm6nd_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
g3 KILLED | 1 failed, 72 passed, 632 deselected in 3.68s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-g3-73hi8qwy
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
g4 KILLED | 1 failed, 72 passed, 632 deselected in 3.90s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-g4-5oixk8nd
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
n1 KILLED | 31 failed, 42 passed, 632 deselected in 10.82s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-n1-7holf6qk
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    ... 28 more FAILED lines (whole list in mut.txt)
d1 KILLED | 19 failed, 54 passed, 632 deselected in 6.25s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-d1-90jacj8i
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 16 more FAILED lines (whole list in mut.txt)
d2 KILLED | 2 failed, 71 passed, 632 deselected in 3.88s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-d2-97kgyphw
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
d3 KILLED | 1 failed, 72 passed, 632 deselected in 3.68s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-d3-736p_g0e
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
w1 KILLED | 1 failed, 72 passed, 632 deselected in 3.63s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-w1-w08lsdma
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
w2 SURVIVED | 73 passed, 632 deselected in 3.58s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-w2-q_bziyug
w3 KILLED | 19 failed, 54 passed, 632 deselected in 6.73s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-w3-goa5fuc3
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 16 more FAILED lines (whole list in mut.txt)
t1 KILLED | 2 failed, 71 passed, 632 deselected in 4.07s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t1-izidzh0b
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
t2 SURVIVED | 73 passed, 632 deselected in 3.52s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t2-3hiw7clj
t3 KILLED | 1 failed, 72 passed, 632 deselected in 3.94s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t3-bvm89cry
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
t4 SURVIVED | 73 passed, 632 deselected in 3.48s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t4-s7vtpkuq
t5 KILLED | 1 failed, 72 passed, 632 deselected in 3.57s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t5-ba42gnvb
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
t6 KILLED | 19 failed, 54 passed, 632 deselected in 6.98s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t6-8wbkcxvo
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 16 more FAILED lines (whole list in mut.txt)
y1 KILLED | 2 failed, 71 passed, 632 deselected in 3.98s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-y1-3cr8gjvi
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
y2 SURVIVED | 73 passed, 632 deselected in 3.72s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-y2-swfa0jf2
y3 KILLED | 17 failed, 56 passed, 632 deselected in 6.84s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-y3-vg5_75u5
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 14 more FAILED lines (whole list in mut.txt)
x1 KILLED | 1 failed, 72 passed, 632 deselected in 3.59s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-x1-95_i2kmp
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
x2 KILLED | 2 failed, 71 passed, 632 deselected in 4.19s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-x2-8_gln4ki
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
x3 SURVIVED | 73 passed, 632 deselected in 3.64s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-x3-s51lglue
x4 KILLED | 1 failed, 72 passed, 632 deselected in 3.84s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-x4-m5o1999v
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
x5 KILLED | 6 failed, 67 passed, 632 deselected in 4.68s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-x5-o7tjop1y
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    ... 3 more FAILED lines (whole list in mut.txt)
e2 KILLED | 19 failed, 54 passed, 632 deselected in 7.22s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-e2-60218jyx
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 16 more FAILED lines (whole list in mut.txt)
f1 KILLED | 1 failed, 72 passed, 632 deselected in 4.36s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-f1-a7ufmivy
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
f2 KILLED | 1 failed, 72 passed, 632 deselected in 4.62s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-f2-2ii7jscl
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
f3 KILLED | 19 failed, 54 passed, 632 deselected in 8.07s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-f3-pe1nz_y_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 16 more FAILED lines (whole list in mut.txt)
f4 KILLED | 1 failed, 72 passed, 632 deselected in 4.86s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-f4-283bmp53
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
h1 KILLED | 7 failed, 66 passed, 632 deselected in 5.60s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-h1-maxgfo5y
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    ... 4 more FAILED lines (whole list in mut.txt)
h2 KILLED | 19 failed, 54 passed, 632 deselected in 7.58s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-h2-jonr0thy
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    ... 16 more FAILED lines (whole list in mut.txt)
i1 KILLED | 1 failed, 72 passed, 632 deselected in 3.84s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i1-m7ztrwa3
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
i2 KILLED | 1 failed, 72 passed, 632 deselected in 3.93s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i2-6_pacfkh
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM-1]
i3 KILLED | 3 failed, 70 passed, 632 deselected in 4.62s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i3-c53udzxa
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
i4 KILLED | 1 failed, 72 passed, 632 deselected in 4.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i4-1zffxr9j
    tests/test_pipeline_check.py::test_mutant_rows_absent_step_file_no_entry
i5 KILLED | 1 failed, 72 passed, 632 deselected in 4.41s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i5-hmtv_fid
    tests/test_pipeline_check.py::test_mutant_rows_unreadable_05_not_checked
i6 KILLED | 1 failed, 72 passed, 632 deselected in 4.00s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i6-1sqgzll8
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
i7 KILLED | 1 failed, 72 passed, 632 deselected in 4.13s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i7-4m61lhko
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
i8 KILLED | 8 failed, 65 passed, 632 deselected in 5.44s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i8-4azxf4tj
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    ... 5 more FAILED lines (whole list in mut.txt)
i9 KILLED | 2 failed, 71 passed, 632 deselected in 4.16s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i9-cpxoroea
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
i10 KILLED | 1 failed, 72 passed, 632 deselected in 3.60s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i10-2nymk5zh
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
i11 KILLED | 5 failed, 68 passed, 632 deselected in 4.72s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-i11-v7svcu6o
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    ... 2 more FAILED lines (whole list in mut.txt)
RESTORED True
ROWS 52 KILLED 47 SURVIVED 5 (w2,t2,t4,y2,x3)
```

The five survivors are e1-e5 of round 2 (w2 = e1, t2 = e2, t4 = e3, y2 = e4, x3 = e5), the `rows[..][1] == "out"` state tests A1 accepted as equivalent (logs/audit/2026-11-29-122.md Tests 3: the argument, and 0 of 200000 fuzz texts differing). They were re-run against the two whole test files with the same runner (`full` mode: BASE plus those five rows, `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`, which fails without any mutant while 122 is in A1 FAIL, item 071). These are extra runs of table rows, not new rows; its last line, `ROWS 5 KILLED 0 SURVIVED 5 (w2,t2,t4,y2,x3)`, is quoted here in prose so the file keeps one fenced ROWS line per marker. Output (`/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/mut-full.txt`), whole except that line:
```
pre: scripts/check_pipeline.py == orig == HEAD:scripts/check_pipeline.py
BASE exit 0 | 743 passed, 1 deselected in 164.10s (0:02:44) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-BASE-13r5ibwf
w2 SURVIVED | 743 passed, 1 deselected in 169.52s (0:02:49) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-w2-d8afa95w
t2 SURVIVED | 743 passed, 1 deselected in 181.36s (0:03:01) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t2-p9gmhz6m
t4 SURVIVED | 743 passed, 1 deselected in 184.38s (0:03:04) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-t4-dwmom9_0
y2 SURVIVED | 743 passed, 1 deselected in 191.75s (0:03:11) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-y2-ep0l84ha
x3 SURVIVED | 743 passed, 1 deselected in 205.25s (0:03:25) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa/pyc-x3-zgye6t15
RESTORED True
exit 0
```
Every non-equivalent conjunct has a killing test; A1's A-mkstate, A-strip and A-eof are a1, g2 and x2 here.

## Real-data effect (diff_reports output, pasted)
not required (scripts/check_pipeline.py, tests/test_pipeline_check.py, templates/build-plan.md, templates/build-report.md, templates/verification.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md: no TRIGGER file)

## Deviations from plan
1. Extra fixtures v2 (`Mutant rows: 1٣`) and v3 (fenced `ROWS ٣`), and mutant m18. The plan's m14 (`[0-9]` → `\d` in the marker value) gives `[1-9]\d*`. Under that regex the plan's (v) `٣` alone still fails at the first `[1-9]`, so (v) cannot kill m14. v2 does: Python's `int("1٣")` is 13. (v) is kept as planned. m18 is the same conjunct on ROWS_LINE (`[0-9]+` → `\d+`), killed by v3. So the runner's ROWS line says 18, not the plan's expected 17. The plan said the ROWS line decides.
2. Rule d returns its entry alone. The plan's fixture (h) wants "rule d entry" only, but without the return rule h would add `0 ... and 1 fenced ROWS`. The code returns `[d]` when d fires. m8 kills it.
3. Template order: the prose sentence comes before the `Mutant rows:` placeholder line, not after it. A filled marker can then be followed straight by its table, as rule e needs. A sentence under the marker would make a filled 05 fail rule e1.
4. T1 (s) is its own test, `test_mutant_rows_template_line_is_rule_c`, because it reads the template at run time. (q) is two params, q-a and q-f.
5. The module docstring's 088 cost sentence ("at most ... pairs per item") gains "11 from MUTANT_ROWS_FROM on". Without it the docstring would be wrong. This is a doc-only edit.
6. The SE test docstring (item 101) names Mutant rows in its list of branches.
7. Round 2 (06 r1): the plan's Compound checks line says "None is declared equivalent". Round 1 wrongly said none was equivalent, but I3's x8 is one. Round 2 states e1-e5 as equivalent, with the reason given in the round 2 test-output section. Every `== "out"` state test in the table walk can never be false when its other conjunct is true. No pin test is added because no input separates them. 06 r1's x6/x7 were real gaps in the fixtures, not in the code: x, x2 and y were added, and m19/m20 now fail them.
8. Round 3 (A1 FAIL): A1 named z1-z3. My own conjunct list (round 3 table, one row per conjunct) found four more untested parts in the first runner pass (w1, t1, t5, x1), so z4-z6 were added too. Tests only; the code is right on every new input (BASE passes). The five state tests stay EQUIVALENT as in round 2 (A1 accepted them).
The plan was not wrong elsewhere. Nothing was sent back to I1.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

## Feasibility numbers (measured)
- Cutoff 124: `python3 scripts/check_pipeline.py` → `INCOMPLETE: none`, exit 0. work/ has no ID >= 124.
- ROWS_LINE: T6 r2 passes on the real 115/05 line `ROWS 57 OK 57 DEVIATION -` (1 of 1 real ROWS lines).
- Table shape: T6 r1 on the real 114/05 → exactly [`05 'Mutant rows: 24' (marker 1), table has 23 body rows (item 122)`, `05 has 1 'Mutant rows:' count line(s) and 0 fenced ROWS line(s) (item 122)`]. This is the RI-006 occurrence, flagged. r2 on 115/05 → [].
- Fixture IDs: N0 had 159 failures, N1 had 4 (one was the repo test while 120 was in I3 FAIL), and the final run has 0.
- Limit (02 AGAINST 1): the check only shows that the marker, the table and the ROWS line agree. It does not prove the runner printed the ROWS line.

## Recurring issues checked
Recurring issues checked: RI-001, RI-014 (open/ESCALATED), plus RI-002, RI-006, RI-008, RI-009, RI-010, RI-012, RI-015, RI-016 (proposed)
- RI-001 (ESCALATED): every filter has a measured count: cutoff 124 (0 items, INCOMPLETE none), N0/N1 fixture census, T6 real replays.
- RI-014 (OPEN): no new git call. The gate reuses `_rule_seen`/`unsure`. The new `elif unsure` branch has shallow and no-git params (SE mutant05/mutant06), and m17 is killed.
- RI-002: no value is defaulted. Absent table, marker or ROWS line → an entry. Unreadable → not checked. Round 2: the fail-open of 06 r1 x6 (two `none` markers → `[]`) is now pinned by x/x2 (m19 killed).
- RI-006: this item. The mutant count in this 05 comes from the runner's `ROWS` line (the marker above the table). Round 2: `Mutant rows: 25` from `ROWS 25 OK 20 EQUIV 5`, the second ROWS line, paired with the second marker.
- RI-008: walrus `:=` and `re` only, so it runs on 3.10. `test_every_py_compiles_on_oldest_python` is in the passing suite.
- RI-009: mutants ran in a mkdtemp scratch worktree only (round 2: its own new dir i2-122-r2-pdlatfkx). No `git stash`.
- RI-010: the agent and template text is backed by the check and pinned (T7).
- RI-012: fullmatch only. Negatives: (n) `x ROWS 3`, (v)/(v2)/(v3) non-ASCII digits, (m) an "out" `ROWS 3`.
- RI-015: PYTHONDONTWRITEBYTECODE=1 + a fresh PYTHONPYCACHEPREFIX per mutant run (env lines above; round 3: one per row, BASE included).
- Round 3: RI-002 (A-mkstate fail-open) now pinned by z1 (a1 killed). RI-010 (hand-written conjunct list): round 3 lists one mutant per conjunct and found 4 more misses (w1, t1, t5, x1), now pinned by z4-z6. RI-016 (proposed): the BASE row runs the same selection, must exit 0 with no failed id, and every row must collect BASE's total, so a kill is only by ids that pass in BASE. RI-009: own new mkdtemp dir i2-122-r3-0r6erzxa, worktree inside it, no git stash, no probe in the main checkout. RI-006: `Mutant rows: 52` copied from the runner's `ROWS 52 KILLED 47 SURVIVED 5 (w2,t2,t4,y2,x3)`.

RI-006: guardrail built (122); GUARDED condition for occurrence 2: merged, and m1 fails fixture (b) on main.
RI-014: OPEN, unchanged (no new git call; new shallow branch tested).
RI-002: GUARDED; near miss 122 A-mkstate (A1 2026-11-29) fixed in round 3 by fixture z1 (mutant a1 killed).
RI-010: GUARDED; near miss 122 hand-written conjunct list: round 3 table has one mutant per conjunct, 4 further misses (w1, t1, t5, x1) found and pinned by z4-z6.
RI-016: proposed (2026-11-29-120); held in 122 round 3: BASE exit 0 on the same selection, kills only by ids passing in BASE.
