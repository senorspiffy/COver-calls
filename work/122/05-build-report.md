# 05 Build report - 122
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r2-pdlatfkx
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r3-0r6erzxa
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc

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
- Round 4 (06 r3 FAIL, to I2): tests/test_pipeline_check.py only. MR_CASES gains z7-z12 (06 r3's six: r1, r3, r4, r5, r8, r9) and z13-z22 (other regex and rule parts from my round 4 list: 15 had no killing test, measured; z14 is a direct shape for v-f, already killed by t); the T1 docstring names them. scripts/check_pipeline.py and every other file unchanged. Round 4 is past the 3-loop limit: per the orchestrator's task message, the person allowed it (decision card, 2026-11-29 20:25 UTC: "Allow round 4"); I did not see the card myself.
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
- Round 4: no new function, rule or file; the 16 new MR_CASES entries are read by T1's parametrize (51 params, in the suite); `git diff -U0 tests/test_pipeline_check.py` added lines have 0 hits for the missing-data grep patterns or TODO. The runner, probe and table generator stay in the round 4 scratch dir.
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
Round 3's `Suite:` line read `1 failed, 1270 passed, 1 skipped in 165.95s (0:02:45)`; the current one is in the round 4 section.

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

## Test output (round 4, pasted)
Round 4 fixes 06 r3's FAIL (34cf3d4, "Problem found (FAIL, to I2, round 4)"): I3's mutants r1, r3, r4, r5, r8 and r9 had no killing test. This round is past the 3-loop limit; per the orchestrator's task message the person allowed it (decision card, 2026-11-29 20:25 UTC: "Allow round 4"). Base of this round: HEAD 34cf3d4. Only tests/test_pipeline_check.py changes (MR_CASES and the T1 docstring); scripts/check_pipeline.py is unchanged, so nothing goes to I1. Every expected list below is what the unmutated module returns (probe `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/probe.py`, run on the worktree's module before the edit; it matches 06 r3's unmutated results for the six shapes). The code is right on each shape, so no fixture showed the code wrong.

06 r3's six (each `_mr(2)` is marker 2, a blank line, a 2-row table and a blank line):
- `z7` (r1): `_mr(2)` + a fence holding `ROWS 2x` → `[_mr_h1(1, 0)]` (ROWS_LINE tail; RI-012 negative with the pattern followed by other text);
- `z8` (r3): delimiter row `|:---|---:|:---:|`, fenced `ROWS 2` → `[]`;
- `z9` (r4): delimiter row `|---|---|---| ` (trailing space), fenced `ROWS 2` → `[]`;
- `z10` (r5): delimiter row `||||`, fenced `ROWS 2` → `[_mr_e1(2)]`;
- `z11` (r8): `_mr(2)` + fenced `ROWS 02` → `[]` (04 C3 int compare);
- `z12` (r9): `x` then `  Mutant rows: 2` (indented) only → `[MR_NONE]` (rule a column 0).

My own round 4 list. I re-read `mutant_rows_problems`, its three regexes and the item 122 block of `incomplete()` at 34cf3d4 and listed every part that 03/04 state as a rule, now including each regex atom and quantifier, each `.strip()` variant, the slice, the walk offsets and the sort. There is no separate marker regex: the marker is `line.startswith("Mutant rows:")` at column 0 plus the slice `line[len("Mutant rows:"):].strip()` checked by MUTANT_ROWS_VALUE. The parts, with the mutant ids that cover them (table below):
- MUTANT_ROWS_VALUE `[1-9][0-9]*|none \(.*\S.*\)`: `[1-9]` c3; `[0-9]` ASCII c5; `*` v-c (z13, 3-digit count), v-d; count alternative v-k; none alternative v-l; space after `none` v-e; `\(` v-f (z14); `\)` r2; leading `.*` v-i and trailing `.*` v-j (z15); `\S` c4; `.fullmatch` c1.
- ROWS_LINE `ROWS ([0-9]+)(?: .*)?`: space after `ROWS` R-a; `[0-9]` ASCII g4; `+` R-c (z18, `ROWS  2`), R-d; tail `(?: .*)?` → `.*` r1 (z7); tail dropped R-f; tail `?` dropped R-g; tail `.*` → `.+` R-h (EQUIVALENT, below); `.fullmatch` g3; `line.strip()` g2 (dropped), g2b (`.lstrip()`, z19 `ROWS 2<tab>`), g2c (`.rstrip()`); `state == "in"` g1; `int(...)` compare r8 (z11).
- TABLE_DELIM `\|(?:\s*:?-+:?\s*\|)+\s*`: leading `\|` D-a; cell leading `\s*` D-b (z16 spaced), D-b2 (` *`, z17 tab); first `:?` D-c, second `:?` D-f, both r3 (z8); `-+` r5 (`-*`, z10), D-e (`-`); cell trailing `\s*` D-g (z16), D-g2 (z17); cell `\|` D-h; group `+` D-i; trailing `\s*` r4 (z9), D-j2 (z17); `.fullmatch` t5.
- Marker (rule a, c): `state == "out"` a1; `startswith("Mutant rows:")` a2; column 0 r9 (z12); value `.strip()` a3 (dropped), a3b (`.lstrip()`, z20 marker with a trailing space), a3c (`.rstrip()`); slice `len("Mutant rows:")` s1.
- Rules b, c, d: b1; c2; n1; d1, d2, d3, r10 (`> 1` → `> 2`).
- Rule e: walk start `k = j + 1` k1 (z21, a table right under its marker); skip loop w1, w2 (EQUIVALENT), w3; header t1, t2 (EQUIVALENT), t3; delimiter t4 (EQUIVALENT), t5; `if table` t6; body start `k += 2` k2; body loop y1, y2 (EQUIVALENT), y3; end test x1, x2, x3 (EQUIVALENT), x4; `continue` x5; ordinal `enumerate(counts, 1)` r11.
- Rules e2, f: e2; split f1; first cell `[1]` r12; id `.strip()` f2; `ids.count(x) > 1` f3; `if twice` f4; `sorted` f5 (z22, two repeated ids).
- Rule h: h1; pair `n != r` h2; file-order pairing h3.
- Block in `incomplete()`: cutoff i1, i2; steps i3; `path.exists()` i4; `if why` i5; `continue` after the unreadable entry r13; `if problems` i6; gate i7, i8; `elif unsure` i9; sha7 note i10, i11.

Not mutated, with the reason: the `k += 1` steps inside the three walk loops (removing one makes the loop never end, so the mutant hangs rather than giving a result; any fixture with a blank line, a header or a body row reaches it, so no test could pass under it), and the entry message texts (each is asserted whole by the `_mr_*` helpers in every T1 fixture that expects it).

Equivalent mutants (6). w2, t2, t4, y2, x3 are round 2's e1-e5; the reason is in the round 2 section (a "mark" line never starts with `|` and is never blank, so the walk stops at it and never reaches an "in" line; the state test is true whenever its other half is). R-h is new: ROWS_LINE is only used on `line.strip()`, so a stripped line never ends in a space; the tail `(?: .*)?` and `(?: .+)?` differ only on a tail of exactly one space at the end of the line, which `.strip()` has removed. No input can tell them apart, so no pin test is added. All six survived both whole test files (runner `full` pass below).

File counts (commands, from the repo root, before this section was written; against HEAD 34cf3d4):
```
$ git status --porcelain --no-renames -uall -- . ':!work' ':!logs'; echo "git exit $?"
 M tests/test_pipeline_check.py
git exit 0
$ git status --porcelain --no-renames -uall -- . ':!work' ':!logs' | grep -c .
1
```
1 file changed in this round (tests/test_pipeline_check.py, made by this round), 0 new.

T1 alone (worktree, after the edit), `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k mutant_rows_fixtures`: `51 passed, 670 deselected in 0.73s` (35 + 16 new).

Full suite, from the repo root, `python3 -m pytest -q`, after the edit; failing lines and last line as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1286 passed, 1 skipped in 116.99s (0:01:56)
```
Suite: 1 failed, 1286 passed, 1 skipped in 116.99s (0:01:56)

The one failure is expected and not a defect of this build (item 071): 122's I3 FAIL 06 is committed (34cf3d4). The assertion output's only non-`complete`/`none` item lines are `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122`; `A1 FAIL: none`, `INCOMPLETE: none`, `UNREADABLE: none`, `SKIPPED: none`, `STASH: none`. `python3 scripts/check_pipeline.py` in the main checkout: exit 1, the same lines, plus the known `RULE NOT SEEN: 083`. 1286 = round 3's 1270 + 16 new T1 params.

Mutants, round 4. Scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/wt`, `git worktree add --detach` at HEAD 34cf3d4, with the round-4 tests/test_pipeline_check.py copied in. Before the first mutant, `cmp` against the main checkout passed for all 7 built files (scripts/check_pipeline.py, tests/test_pipeline_check.py, templates/build-report.md, templates/verification.md, templates/build-plan.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md), and the worktree's `git status --porcelain` showed only ` M tests/test_pipeline_check.py`. The runner `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/runner.py` (round 3's runner copied into this dir, with the 45 new rows and multi-part replacements for r8) asserts that the target equals `orig/` and `git show HEAD:scripts/check_pipeline.py` (`pre:` line), that each replacement anchor occurs exactly once and each mutant changes the file, and that ids are unique. It runs an unmutated BASE row on the same selection (`tests/test_pipeline_check.py -k "mutant_rows or shallow_elif or unreadable"`, 118 collected; `unreadable` is new so that I3's r13 is killed here, not only in whole files), asserts BASE exits 0 with no failed id, asserts every row collects BASE's total, and restores and `cmp`s the file after each row. So every failed id in a KILLED row passed in BASE (RI-016). Each row has a fresh `pyc-<row>-` mkdtemp dir as PYTHONPYCACHEPREFIX with PYTHONDONTWRITEBYTECODE=1 and prints its env check. The table is generated from the runner output by `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/mktable.py`; the Failed cell shows the first 3 ids. BASE is not a row; the count comes from the runner's `ROWS` line.

RI-015 env line, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-p9lbjdi_
```

Mutant rows: 97

| Id | Conjunct mutated | Outcome | Failed (ids passing in BASE) |
|---|---|---|---|
| a1 | rule a marker `state == "out"` | KILLED | test_mutant_rows_fixtures[z1] |
| a2 | rule a marker `startswith("Mutant rows:")` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+72 more) |
| a3 | rule c value `.strip()` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+73 more) |
| b1 | rule b `if not markers` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] (+11 more) |
| c1 | rule c `MUTANT_ROWS_VALUE.fullmatch` | KILLED | test_mutant_rows_fixtures[v2] |
| c2 | rule c `if bad: return bad` | KILLED | test_mutant_rows_fixtures[o], test_mutant_rows_fixtures[t], test_mutant_rows_fixtures[v] (+3 more) |
| c3 | rule c count `[1-9][0-9]*` first digit | KILLED | test_mutant_rows_fixtures[o] |
| c4 | rule c none reason `\S` | KILLED | test_mutant_rows_fixtures[t] |
| c5 | rule c count `[0-9]` ASCII | KILLED | test_mutant_rows_fixtures[v2] |
| g1 | rule g `state == "in"` | KILLED | test_mutant_rows_fixtures[m] |
| g2 | rule g `line.strip()` | KILLED | test_mutant_rows_fixtures[z2], test_mutant_rows_fixtures[z19] |
| g3 | rule g `ROWS_LINE.fullmatch` | KILLED | test_mutant_rows_fixtures[n], test_mutant_rows_fixtures[z7] |
| g4 | rule g ROWS digits `[0-9]` ASCII | KILLED | test_mutant_rows_fixtures[v3] |
| n1 | counts filter `not v.startswith("none")` | KILLED | test_batch_unreadable_log_file_makes_every_item_not_computable, test_unreadable_06, test_unreadable_07 (+35 more) |
| d1 | rule d `len(counts) < len(markers)` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+27 more) |
| d2 | rule d `len(markers) > 1` | KILLED | test_mutant_rows_fixtures[x], test_mutant_rows_fixtures[x2] |
| d3 | rule d `found` | KILLED | test_mutant_rows_fixtures[h] |
| w1 | rule e skip `k < len(rows)` | KILLED | test_mutant_rows_fixtures[z4] |
| w2 | rule e skip `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 108.52s (0:01:48)) | none |
| w3 | rule e skip `not rows[k][0].strip()` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| t1 | rule e header `k + 1 < len(rows)` | KILLED | test_mutant_rows_fixtures[z4], test_mutant_rows_fixtures[z5] |
| t2 | rule e header `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 109.25s (0:01:49)) | none |
| t3 | rule e header `startswith("\|")` | KILLED | test_mutant_rows_fixtures[y] |
| t4 | rule e delim `rows[k + 1][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 116.72s (0:01:56)) | none |
| t5 | rule e delim `TABLE_DELIM.fullmatch` | KILLED | test_mutant_rows_fixtures[z6] |
| t6 | rule e `if table:` (body walk) | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| y1 | rule e body `k < len(rows)` | KILLED | test_mutant_rows_fixtures[z3], test_mutant_rows_fixtures[z3b] |
| y2 | rule e body `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 113.71s (0:01:53)) | none |
| y3 | rule e body `startswith("\|")` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+26 more) |
| x1 | rule e end `not table` | KILLED | test_mutant_rows_fixtures[z4] |
| x2 | rule e end `k == len(rows)` (A-eof) | KILLED | test_mutant_rows_fixtures[z3], test_mutant_rows_fixtures[z3b] |
| x3 | rule e end `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 116.06s (0:01:56)) | none |
| x4 | rule e end `not rows[k][0].strip()` | KILLED | test_mutant_rows_fixtures[p] |
| x5 | rule e `continue` after e1 entry | KILLED | test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[u], test_mutant_rows_fixtures[y] (+4 more) |
| e2 | rule e2 `len(body) != n` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| f1 | rule f split `(?<!\\)\\|` | KILLED | test_mutant_rows_fixtures[w] |
| f2 | rule f id `.strip()` | KILLED | test_mutant_rows_fixtures[l], test_mutant_rows_fixtures[z22] |
| f3 | rule f `ids.count(x) > 1` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+27 more) |
| f4 | rule f `if twice` | KILLED | test_mutant_rows_fixtures[l], test_mutant_rows_fixtures[z22] |
| h1 | rule h `len(counts) != len(found)` | KILLED | test_mutant_rows_fixtures[d], test_mutant_rows_fixtures[m], test_mutant_rows_fixtures[n] (+6 more) |
| h2 | rule h pair `n != r` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+27 more) |
| i1 | block cutoff `>= MUTANT_ROWS_FROM` | KILLED | test_mutant_rows_cutoff_boundary[FROM] |
| i2 | block cutoff site-local `MUTANT_ROWS_FROM` | KILLED | test_mutant_rows_cutoff_boundary[FROM-1] |
| i3 | block steps `("05", "06")` | KILLED | test_unreadable_06, test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit] (+1 more) |
| i4 | block `if not path.exists()` | KILLED | test_unreadable_log_exits_1_alone, test_unreadable_log_directory, test_unreadable_06 (+5 more) |
| i5 | block `if why` (unreadable) | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_unreadable_05_round_headings_not_checked (+2 more) |
| i6 | block `if problems` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] |
| i7 | block gate `_rule_seen(...)` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] |
| i8 | block gate `seen is False` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] (+5 more) |
| i9 | block `elif unsure(step)` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] |
| i10 | block note `seen is None` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen] |
| i11 | block note `sha7` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit], test_mutant_rows_incomplete_05_06[05-b] (+2 more) |
| r1 | ROWS_LINE tail `(?: .*)?` -> `.*` | KILLED | test_mutant_rows_fixtures[z7] |
| R-a | ROWS_LINE literal space after `ROWS` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| R-c | ROWS_LINE digits `+` -> `*` | KILLED | test_mutant_rows_fixtures[z18] |
| R-d | ROWS_LINE digits `+` dropped | KILLED | test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c], test_mutant_rows_fixtures[j] (+5 more) |
| R-f | ROWS_LINE tail dropped | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+8 more) |
| R-g | ROWS_LINE tail `?` dropped (tail required) | KILLED | test_mutant_rows_fixtures[h], test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[k] (+17 more) |
| R-h | ROWS_LINE tail `.*` -> `.+` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 112.92s (0:01:52)) | none |
| r8 | rule h int compare: ROWS value kept as text | KILLED | test_mutant_rows_fixtures[z11] |
| g2b | rule g `line.strip()` -> `.lstrip()` | KILLED | test_mutant_rows_fixtures[z19] |
| g2c | rule g `line.strip()` -> `.rstrip()` | KILLED | test_mutant_rows_fixtures[z2] |
| v-c | MUTANT_ROWS_VALUE `[0-9]*` -> `[0-9]?` | KILLED | test_mutant_rows_fixtures[z13] |
| v-d | MUTANT_ROWS_VALUE `[0-9]*` dropped | KILLED | test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c], test_mutant_rows_fixtures[d] (+6 more) |
| v-e | MUTANT_ROWS_VALUE space after `none` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+29 more) |
| v-f | MUTANT_ROWS_VALUE `\(` dropped | KILLED | test_mutant_rows_fixtures[t], test_mutant_rows_fixtures[z14] |
| r2 | MUTANT_ROWS_VALUE `\)` dropped | KILLED | test_mutant_rows_fixtures[t] |
| v-i | MUTANT_ROWS_VALUE leading `.*` of the reason | KILLED | test_mutant_rows_fixtures[z15] |
| v-j | MUTANT_ROWS_VALUE trailing `.*` of the reason | KILLED | test_mutant_rows_fixtures[z15] |
| v-k | MUTANT_ROWS_VALUE count alternative dropped | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+37 more) |
| v-l | MUTANT_ROWS_VALUE none alternative dropped | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+29 more) |
| a3b | rule c value `.strip()` -> `.lstrip()` | KILLED | test_mutant_rows_fixtures[z20] |
| a3c | rule c value `.strip()` -> `.rstrip()` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+73 more) |
| s1 | rule c value slice `len("Mutant rows:")` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+73 more) |
| r9 | rule a column 0: `line.startswith` -> `line.lstrip().startswith` | KILLED | test_mutant_rows_fixtures[z12] |
| D-a | TABLE_DELIM leading `\\|` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| D-b | TABLE_DELIM cell leading `\s*` dropped | KILLED | test_mutant_rows_fixtures[z16], test_mutant_rows_fixtures[z17] |
| D-b2 | TABLE_DELIM cell leading `\s*` -> ` *` | KILLED | test_mutant_rows_fixtures[z17] |
| D-c | TABLE_DELIM first `:?` dropped | KILLED | test_mutant_rows_fixtures[z8] |
| r5 | TABLE_DELIM `-+` -> `-*` | KILLED | test_mutant_rows_fixtures[z10] |
| D-e | TABLE_DELIM `-+` -> `-` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| D-f | TABLE_DELIM second `:?` dropped | KILLED | test_mutant_rows_fixtures[z8] |
| r3 | TABLE_DELIM both `:?` dropped | KILLED | test_mutant_rows_fixtures[z8] |
| D-g | TABLE_DELIM cell trailing `\s*` dropped | KILLED | test_mutant_rows_fixtures[z16], test_mutant_rows_fixtures[z17] |
| D-g2 | TABLE_DELIM cell trailing `\s*` -> ` *` | KILLED | test_mutant_rows_fixtures[z17] |
| D-h | TABLE_DELIM cell closing `\\|` dropped | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| D-i | TABLE_DELIM cell group `+` -> `?` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| r4 | TABLE_DELIM trailing `\s*` dropped | KILLED | test_mutant_rows_fixtures[z9], test_mutant_rows_fixtures[z17] |
| D-j2 | TABLE_DELIM trailing `\s*` -> ` *` | KILLED | test_mutant_rows_fixtures[z17] |
| k1 | rule e walk start `k = j + 1` (0 blank lines allowed) | KILLED | test_mutant_rows_fixtures[z21] |
| k2 | rule e body start `k += 2` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| f5 | rule f repeated ids `sorted` | KILLED | test_mutant_rows_fixtures[z22] |
| r10 | rule d `len(markers) > 1` -> `> 2` | KILLED | test_mutant_rows_fixtures[x], test_mutant_rows_fixtures[x2] |
| r11 | marker ordinal `enumerate(counts, 1)` -> `0` | KILLED | test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[l] (+10 more) |
| r12 | rule f first cell `[1]` -> `[-2]` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| h3 | rule h pairing in file order | KILLED | test_mutant_rows_fixtures[j], test_mutant_rows_fixtures[k], test_mutant_rows_fixtures[r] |
| r13 | block `continue` after the unreadable entry -> `body = ""` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check |

Runner output, whole:
```
pre: scripts/check_pipeline.py == orig == HEAD:scripts/check_pipeline.py
BASE exit 0 | 118 passed, 603 deselected in 13.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-BASE-pnw01aug
a1 KILLED | 1 failed, 117 passed, 603 deselected in 9.03s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-a1-ng_to4uy
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z1]
a2 KILLED | 75 failed, 43 passed, 603 deselected in 18.42s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-a2-myj0lcw6
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[e]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[f]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-f]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z1]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z12]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_template_line_is_rule_c
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_no_anchor_env_is_strict
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
a3 KILLED | 76 failed, 42 passed, 603 deselected in 15.34s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-a3-qso802su
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z14]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_template_line_is_rule_c
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
b1 KILLED | 14 failed, 104 passed, 603 deselected in 7.53s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-b1-3qa5nykn
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[e]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[f]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-f]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z1]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z12]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_no_anchor_env_is_strict
c1 KILLED | 1 failed, 117 passed, 603 deselected in 6.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-c1-9ulexs8t
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
c2 KILLED | 6 failed, 112 passed, 603 deselected in 6.60s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-c2-rgg62bt5
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z14]
    tests/test_pipeline_check.py::test_mutant_rows_template_line_is_rule_c
c3 KILLED | 1 failed, 117 passed, 603 deselected in 5.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-c3-pqg36xjq
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
c4 KILLED | 1 failed, 117 passed, 603 deselected in 6.16s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-c4-7m1fuch3
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
c5 KILLED | 1 failed, 117 passed, 603 deselected in 6.57s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-c5-icyo1mpo
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
g1 KILLED | 1 failed, 117 passed, 603 deselected in 6.09s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g1-8jjl4nfa
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
g2 KILLED | 2 failed, 116 passed, 603 deselected in 6.41s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g2-to_clhfk
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
g3 KILLED | 2 failed, 116 passed, 603 deselected in 6.61s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g3-v5kts8uf
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
g4 KILLED | 1 failed, 117 passed, 603 deselected in 6.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g4-v59n141k
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
n1 KILLED | 38 failed, 80 passed, 603 deselected in 13.28s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-n1-32s1zkga
    tests/test_pipeline_check.py::test_batch_unreadable_log_file_makes_every_item_not_computable
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_07
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_unreadable_05_round_headings_not_checked
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_scratch_dir_unreadable_05_not_checked
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_unreadable_05_not_checked
    tests/test_pipeline_check.py::test_mutant_rows_no_anchor_env_is_strict
d1 KILLED | 30 failed, 88 passed, 603 deselected in 8.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-d1-efj6q5ep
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
d2 KILLED | 2 failed, 116 passed, 603 deselected in 6.31s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-d2-8f6vep75
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
d3 KILLED | 1 failed, 117 passed, 603 deselected in 6.39s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-d3-hdu9nlla
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
w1 KILLED | 1 failed, 117 passed, 603 deselected in 6.50s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-w1-5m1vk4fn
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
w2 SURVIVED | 118 passed, 603 deselected in 6.20s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-w2-042st90y
w3 KILLED | 31 failed, 87 passed, 603 deselected in 9.51s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-w3-h0zcycpn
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
t1 KILLED | 2 failed, 116 passed, 603 deselected in 6.31s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t1-q6mx85ub
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
t2 SURVIVED | 118 passed, 603 deselected in 5.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t2-hfsqqh98
t3 KILLED | 1 failed, 117 passed, 603 deselected in 6.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t3-hyu284uh
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
t4 SURVIVED | 118 passed, 603 deselected in 6.13s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t4-qvrt0c_1
t5 KILLED | 1 failed, 117 passed, 603 deselected in 6.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t5-4zwlpjsh
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
t6 KILLED | 31 failed, 87 passed, 603 deselected in 10.06s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t6-dyi7z368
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
y1 KILLED | 2 failed, 116 passed, 603 deselected in 6.34s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-y1-u7a0whbg
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
y2 SURVIVED | 118 passed, 603 deselected in 6.20s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-y2-cg6lhq0l
y3 KILLED | 29 failed, 89 passed, 603 deselected in 9.99s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-y3-7v0iwpdv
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
x1 KILLED | 1 failed, 117 passed, 603 deselected in 6.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-x1-3mu16iia
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
x2 KILLED | 2 failed, 116 passed, 603 deselected in 6.93s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-x2-n9ktllk5
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
x3 SURVIVED | 118 passed, 603 deselected in 6.80s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-x3-lvbx991h
x4 KILLED | 1 failed, 117 passed, 603 deselected in 6.40s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-x4-w1q4u7tm
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
x5 KILLED | 7 failed, 111 passed, 603 deselected in 6.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-x5-lobftppg
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
e2 KILLED | 31 failed, 87 passed, 603 deselected in 9.60s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-e2-xcgsib3_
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
f1 KILLED | 1 failed, 117 passed, 603 deselected in 6.48s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-f1-7imdz5p3
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
f2 KILLED | 2 failed, 116 passed, 603 deselected in 6.69s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-f2-jwg9_z54
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
f3 KILLED | 30 failed, 88 passed, 603 deselected in 9.19s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-f3-e5_dyahf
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
f4 KILLED | 2 failed, 116 passed, 603 deselected in 6.55s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-f4-56bgywzw
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
h1 KILLED | 9 failed, 109 passed, 603 deselected in 7.29s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-h1-6f0n7_0w
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
h2 KILLED | 30 failed, 88 passed, 603 deselected in 9.95s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-h2-9agss3td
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
i1 KILLED | 1 failed, 117 passed, 603 deselected in 5.93s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i1-f2cfq0xm
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
i2 KILLED | 1 failed, 117 passed, 603 deselected in 5.82s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i2-b8mk5i6b
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM-1]
i3 KILLED | 4 failed, 114 passed, 603 deselected in 6.87s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i3-il98ujqd
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
i4 KILLED | 8 failed, 110 passed, 603 deselected in 7.43s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i4-5lf9bbsm
    tests/test_pipeline_check.py::test_unreadable_log_exits_1_alone
    tests/test_pipeline_check.py::test_unreadable_log_directory
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_request
    tests/test_pipeline_check.py::test_unreadable_log_consumers_say_not_checked
    tests/test_pipeline_check.py::test_unreadable_cleared_between_runs
    tests/test_pipeline_check.py::test_unreadable_printed_before_inbox_early_return
    tests/test_pipeline_check.py::test_mutant_rows_absent_step_file_no_entry
i5 KILLED | 5 failed, 113 passed, 603 deselected in 7.30s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i5-nd_hmeca
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_unreadable_05_round_headings_not_checked
    tests/test_pipeline_check.py::test_scratch_dir_unreadable_05_not_checked
    tests/test_pipeline_check.py::test_mutant_rows_unreadable_05_not_checked
i6 KILLED | 1 failed, 117 passed, 603 deselected in 6.14s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i6-_478l3d6
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
i7 KILLED | 1 failed, 117 passed, 603 deselected in 5.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i7-p2kd2cdb
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
i8 KILLED | 8 failed, 110 passed, 603 deselected in 7.28s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i8-4gv0mjra
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_no_anchor_env_is_strict
i9 KILLED | 2 failed, 116 passed, 603 deselected in 6.72s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i9-w8ckehs3
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
i10 KILLED | 1 failed, 117 passed, 603 deselected in 6.22s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i10-qs8u28_3
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
i11 KILLED | 5 failed, 113 passed, 603 deselected in 7.02s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-i11-uv6hrmn3
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
r1 KILLED | 1 failed, 117 passed, 603 deselected in 6.29s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r1-qhlxovo9
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
R-a KILLED | 31 failed, 87 passed, 603 deselected in 9.73s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-a-apvg4ls_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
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
R-c KILLED | 1 failed, 117 passed, 603 deselected in 6.13s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-c-wm9qlkok
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
R-d KILLED | 8 failed, 110 passed, 603 deselected in 6.78s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-d-csotj9r_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
R-f KILLED | 11 failed, 107 passed, 603 deselected in 7.01s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-f-ci92r1j_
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
R-g KILLED | 20 failed, 98 passed, 603 deselected in 7.75s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-g-q6e6l8ys
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
R-h SURVIVED | 118 passed, 603 deselected in 6.09s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-h-pshh3jq3
r8 KILLED | 1 failed, 117 passed, 603 deselected in 5.97s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r8-9814vvyy
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
g2b KILLED | 1 failed, 117 passed, 603 deselected in 6.74s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g2b-zz6015tb
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
g2c KILLED | 1 failed, 117 passed, 603 deselected in 5.97s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g2c-ai0j7_y_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
v-c KILLED | 1 failed, 117 passed, 603 deselected in 6.44s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-c-t0uy8x8r
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
v-d KILLED | 9 failed, 109 passed, 603 deselected in 7.20s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-d-soco98da
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
v-e KILLED | 32 failed, 86 passed, 603 deselected in 10.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-e-_yji94tp
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
v-f KILLED | 2 failed, 116 passed, 603 deselected in 6.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-f-o6bfpvlb
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z14]
r2 KILLED | 1 failed, 117 passed, 603 deselected in 6.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r2-jyui8k17
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
v-i KILLED | 1 failed, 117 passed, 603 deselected in 5.94s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-i-lndfuif7
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
v-j KILLED | 1 failed, 117 passed, 603 deselected in 6.10s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-j-cjtfo1ic
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
v-k KILLED | 40 failed, 78 passed, 603 deselected in 10.02s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-k-agam4jre
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
v-l KILLED | 32 failed, 86 passed, 603 deselected in 9.80s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-l-ycl2p762
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
a3b KILLED | 1 failed, 117 passed, 603 deselected in 6.17s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-a3b-ze4h5qo1
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
a3c KILLED | 76 failed, 42 passed, 603 deselected in 14.63s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-a3c-9jcnu9ob
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z14]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_template_line_is_rule_c
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
s1 KILLED | 76 failed, 42 passed, 603 deselected in 15.05s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-s1-chwt7ptt
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[batch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[suite05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[rh06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[scratch06-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[timed05alt-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow]
    tests/test_pipeline_check.py::test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[c]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[d]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[g]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[h]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[m]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[n]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[o]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[q-a]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[v3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[w]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z2]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z3b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z7]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z11]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z13]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z14]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z15]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z18]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z19]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z20]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_template_line_is_rule_c
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[06-f]
    tests/test_pipeline_check.py::test_mutant_rows_cutoff_boundary[FROM]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen]
    tests/test_pipeline_check.py::test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
r9 KILLED | 1 failed, 117 passed, 603 deselected in 6.52s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r9-8swv6jrr
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z12]
D-a KILLED | 31 failed, 87 passed, 603 deselected in 9.57s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-a-czm7itqk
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
D-b KILLED | 2 failed, 116 passed, 603 deselected in 6.59s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-b-x4gi7mq3
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
D-b2 KILLED | 1 failed, 117 passed, 603 deselected in 6.16s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-b2-na8lus4p
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
D-c KILLED | 1 failed, 117 passed, 603 deselected in 6.56s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-c-ar1il91t
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
r5 KILLED | 1 failed, 117 passed, 603 deselected in 6.55s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r5-528spnpt
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
D-e KILLED | 31 failed, 87 passed, 603 deselected in 9.84s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-e-s1lvv4vy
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
D-f KILLED | 1 failed, 117 passed, 603 deselected in 6.25s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-f-f6dp4y1h
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
r3 KILLED | 1 failed, 117 passed, 603 deselected in 6.14s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r3-_ktirjxf
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z8]
D-g KILLED | 2 failed, 116 passed, 603 deselected in 6.46s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-g-q6qrrdqt
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z16]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
D-g2 KILLED | 1 failed, 117 passed, 603 deselected in 6.27s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-g2-wqagaqhu
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
D-h KILLED | 31 failed, 87 passed, 603 deselected in 9.55s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-h-mgnvlu9z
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
D-i KILLED | 31 failed, 87 passed, 603 deselected in 9.61s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-i-xux4t0bf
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
r4 KILLED | 2 failed, 116 passed, 603 deselected in 6.53s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r4-056c7p7d
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z9]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
D-j2 KILLED | 1 failed, 117 passed, 603 deselected in 6.19s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-j2-wu5fnwn4
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z17]
k1 KILLED | 1 failed, 117 passed, 603 deselected in 6.22s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-k1-dpx77om7
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z21]
k2 KILLED | 31 failed, 87 passed, 603 deselected in 9.50s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-k2-3_ong67q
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
f5 KILLED | 1 failed, 117 passed, 603 deselected in 6.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-f5-fn16huc_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
r10 KILLED | 2 failed, 116 passed, 603 deselected in 6.19s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r10-ddmmd85e
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[x2]
r11 KILLED | 13 failed, 105 passed, 603 deselected in 7.07s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r11-t9lpsp9_
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[b]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[i]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[l]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[p]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[u]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[y]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z4]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z5]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z6]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z10]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
r12 KILLED | 31 failed, 87 passed, 603 deselected in 9.00s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r12-a0wpiksz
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
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[z22]
    tests/test_pipeline_check.py::test_mutant_rows_incomplete_05_06[05-b]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r1-114]
    tests/test_pipeline_check.py::test_mutant_rows_real_replays[r2-115]
h3 KILLED | 3 failed, 115 passed, 603 deselected in 6.26s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-h3-9u6mb2ww
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[j]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[k]
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[r]
r13 KILLED | 2 failed, 116 passed, 603 deselected in 6.17s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r13-yths8_1q
    tests/test_pipeline_check.py::test_unreadable_06
    tests/test_pipeline_check.py::test_unreadable_05_at_suite_check
RESTORED True
ROWS 97 KILLED 91 SURVIVED 6 (w2,t2,t4,y2,x3,R-h)
exit 0
```

Survivors against both whole test files (`runner.py <wt> <scratch> full w2,t2,t4,y2,x3,R-h`: tests/test_pipeline_check.py and tests/test_real_data_field.py, `test_repo_pipeline_has_no_skipped_items` deselected because it reads the worktree's own work/, where 122 is in I3 FAIL). These are re-runs, not new rows; the output is pasted whole except its last-but-one line, quoted here in prose so that this 05 keeps one fenced ROWS line per marker: `ROWS 6 KILLED 0 SURVIVED 6 (w2,t2,t4,y2,x3,R-h)`.
```
pre: scripts/check_pipeline.py == orig == HEAD:scripts/check_pipeline.py
BASE exit 0 | 759 passed, 1 deselected in 107.13s (0:01:47) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-BASE-77_hdeul
w2 SURVIVED | 759 passed, 1 deselected in 108.52s (0:01:48) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-w2-iw4idj68
t2 SURVIVED | 759 passed, 1 deselected in 109.25s (0:01:49) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t2-4jtcated
t4 SURVIVED | 759 passed, 1 deselected in 116.72s (0:01:56) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-t4-q6brs425
y2 SURVIVED | 759 passed, 1 deselected in 113.71s (0:01:53) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-y2-hw4__ulr
x3 SURVIVED | 759 passed, 1 deselected in 116.06s (0:01:56) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-x3-97fbgoq3
R-h SURVIVED | 759 passed, 1 deselected in 112.92s (0:01:52) | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-h-pmixx10q
RESTORED True
exit 0
```
Pre-fixture measurement (`mut-pre`): the 22 new mutants that my list or 06 r3 named as possibly untested, run against round 3's tests (in the scratch worktree, tests/test_pipeline_check.py restored with `git checkout HEAD -- tests/test_pipeline_check.py`, then the round 4 file copied back and `cmp`ed with the main checkout; runner `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/runner_pre.py`, the same runner with the id filter allowed outside `full`). These are not rows of the table above; its ROWS line is quoted here in prose: `ROWS 22 KILLED 1 SURVIVED 21 (r1,R-c,r8,g2b,v-c,v-i,v-j,a3b,r9,D-b,D-b2,D-c,r5,D-f,r3,D-g,D-g2,r4,D-j2,k1,f5)`. 21 survived; v-f was already killed by fixture t (`none ()` matches `none .*\S.*\)` with `(` as the `\S`). Output except that line:
```
pre: scripts/check_pipeline.py == orig == HEAD:scripts/check_pipeline.py
BASE exit 0 | 102 passed, 603 deselected in 8.74s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-BASE-86u08uup
r1 SURVIVED | 102 passed, 603 deselected in 8.77s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r1-1kgw50lz
R-c SURVIVED | 102 passed, 603 deselected in 8.89s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-R-c-t_80ehvc
r8 SURVIVED | 102 passed, 603 deselected in 5.94s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r8-cftpfjwk
g2b SURVIVED | 102 passed, 603 deselected in 5.92s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-g2b-f2mpnbnl
v-c SURVIVED | 102 passed, 603 deselected in 5.84s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-c-piheu_8x
v-f KILLED | 1 failed, 101 passed, 603 deselected in 6.29s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-f-h9szy_7e
    tests/test_pipeline_check.py::test_mutant_rows_fixtures[t]
v-i SURVIVED | 102 passed, 603 deselected in 6.05s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-i-opdnyyfo
v-j SURVIVED | 102 passed, 603 deselected in 6.20s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-v-j-sxiepb56
a3b SURVIVED | 102 passed, 603 deselected in 6.29s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-a3b-yrijrulv
r9 SURVIVED | 102 passed, 603 deselected in 5.99s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r9-ms5__tea
D-b SURVIVED | 102 passed, 603 deselected in 5.69s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-b-ujsat1zi
D-b2 SURVIVED | 102 passed, 603 deselected in 6.04s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-b2-6edg09sj
D-c SURVIVED | 102 passed, 603 deselected in 6.08s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-c-xapiyoe8
r5 SURVIVED | 102 passed, 603 deselected in 6.46s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r5-oubpd4c3
D-f SURVIVED | 102 passed, 603 deselected in 6.29s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-f-a0u0408n
r3 SURVIVED | 102 passed, 603 deselected in 6.13s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r3-x2cmsax9
D-g SURVIVED | 102 passed, 603 deselected in 6.30s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-g-l9135bq_
D-g2 SURVIVED | 102 passed, 603 deselected in 6.11s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-g2-yhwtn8oo
r4 SURVIVED | 102 passed, 603 deselected in 6.15s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-r4-oyews1g3
D-j2 SURVIVED | 102 passed, 603 deselected in 6.46s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-D-j2-3llby9lk
k1 SURVIVED | 102 passed, 603 deselected in 6.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-k1-70gdt5nu
f5 SURVIVED | 102 passed, 603 deselected in 6.18s | ENV True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r4-xf_dtcbc/pyc-f5-t6_b_b_k
RESTORED True
exit 0
```

Every non-equivalent part in the list above has a killing test, each by ids that pass in BASE; 06 r3's r1, r3, r4, r5, r8, r9 are killed by z7, z8 (r3; z9 and z17 also kill r4), z9, z10, z11 and z12. r13 is now killed in the targeted selection (`test_unreadable_06`, `test_unreadable_05_at_suite_check`).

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
9. Round 4 (06 r3 FAIL, past the 3-loop limit with the person's OK as relayed by the orchestrator): I3 named r1, r3, r4, r5, r8, r9; z7-z12 kill them. My own list, now with every regex atom and quantifier, found 15 more parts with no killing test before this round's fixtures (v-c, v-i, v-j, R-c, g2b, a3b, D-b, D-b2, D-c, D-f, D-g, D-g2, D-j2, k1, f5; measured, `mut-pre` run in the round 4 section); z13 and z15-z22 kill them. z14 adds a direct shape for v-f, which round 3's fixture t already killed. R-h is a sixth equivalent (reason in the round 4 section). The selection gains `unreadable`, so r13 is killed in the targeted run. Tests only; the code is right on every new input (BASE passes).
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
- Round 4: RI-002: 06 r3's two fail-open shapes are now pinned: r1 (`ROWS 2x` paired as ROWS 2) by z7, r5 (`||||` accepted as a delimiter) by z10; no value defaulted (a malformed ROWS line or delimiter gives an entry). RI-006: `Mutant rows: 97` copied from the runner's fenced `ROWS 97 KILLED 91 SURVIVED 6 (w2,t2,t4,y2,x3,R-h)`; the survivor re-run's `ROWS 6 ...` is quoted in prose, not fenced; file count from the `--no-renames` command (`git exit 0`, 1). RI-009: own new mkdtemp dir i2-122-r4-xf_dtcbc, worktree inside it, round 3's runner read and copied in (nothing written to the round 3 dir), no `git stash`, no probe in the main checkout. RI-010: the conjunct list now covers regex atoms and quantifiers, `.strip()` variants, the slice, walk offsets, the sort and the int compare; every part has a kill or a stated equivalence. RI-012: z7 is the suffix negative for ROWS_LINE (prefix negative (n) exists); z14 a malformed `none` value. RI-015: fresh PYTHONPYCACHEPREFIX per row, `ENV True` on every row, BASE included. RI-016 (proposed): BASE exit 0 on the same selection, every row collects BASE's total, kills only by ids passing in BASE. RI-001: cutoff 124 unchanged, `INCOMPLETE: none`. RI-014: no new git call. RI-008: `test_every_py_compiles_on_oldest_python` is in the suite run (passed).
- Round 3: RI-002 (A-mkstate fail-open) now pinned by z1 (a1 killed). RI-010 (hand-written conjunct list): round 3 lists one mutant per conjunct and found 4 more misses (w1, t1, t5, x1), now pinned by z4-z6. RI-016 (proposed): the BASE row runs the same selection, must exit 0 with no failed id, and every row must collect BASE's total, so a kill is only by ids that pass in BASE. RI-009: own new mkdtemp dir i2-122-r3-0r6erzxa, worktree inside it, no git stash, no probe in the main checkout. RI-006: `Mutant rows: 52` copied from the runner's `ROWS 52 KILLED 47 SURVIVED 5 (w2,t2,t4,y2,x3)`.

RI-006: guardrail built (122); GUARDED condition for occurrence 2: merged, and m1 fails fixture (b) on main.
RI-014: OPEN, unchanged (no new git call; new shallow branch tested).
RI-002: GUARDED; near miss 122 A-mkstate (A1 2026-11-29) fixed in round 3 by fixture z1 (mutant a1 killed); near misses 122 r1 (`ROWS 2x`) and r5 (`||||`) (06 r3) fixed in round 4 by z7 and z10.
RI-010: GUARDED; near miss 122 hand-written conjunct list: round 3 table has one mutant per conjunct, 4 further misses (w1, t1, t5, x1) found and pinned by z4-z6; round 4 (06 r3) adds regex parts, int compare and column 0: r1, r3, r4, r5, r8, r9 and 15 more pinned by z7-z22 (97 rows, 91 killed, 6 equivalent).
RI-016: proposed (2026-11-29-120); held in 122 rounds 3 and 4: BASE exit 0 on the same selection, kills only by ids passing in BASE.
