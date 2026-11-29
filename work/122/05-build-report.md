# 05 Build report - 122
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-122-r1-1h6p_vc2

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
  - T1 `test_mutant_rows_fixtures` (25 params: a-p, q-a, q-f, r, t, u, v, v2, v3, w) + `test_mutant_rows_template_line_is_rule_c` (s);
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
Suite: 1252 passed, 1 skipped in 157.71s (0:02:37)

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

## Real-data effect (diff_reports output, pasted)
not required (scripts/check_pipeline.py, tests/test_pipeline_check.py, templates/build-plan.md, templates/build-report.md, templates/verification.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md: no TRIGGER file)

## Deviations from plan
1. Extra fixtures v2 (`Mutant rows: 1٣`) and v3 (fenced `ROWS ٣`), and mutant m18. The plan's m14 (`[0-9]` → `\d` in the marker value) gives `[1-9]\d*`. Under that regex the plan's (v) `٣` alone still fails at the first `[1-9]`, so (v) cannot kill m14. v2 does: Python's `int("1٣")` is 13. (v) is kept as planned. m18 is the same conjunct on ROWS_LINE (`[0-9]+` → `\d+`), killed by v3. So the runner's ROWS line says 18, not the plan's expected 17. The plan said the ROWS line decides.
2. Rule d returns its entry alone. The plan's fixture (h) wants "rule d entry" only, but without the return rule h would add `0 ... and 1 fenced ROWS`. The code returns `[d]` when d fires. m8 kills it.
3. Template order: the prose sentence comes before the `Mutant rows:` placeholder line, not after it. A filled marker can then be followed straight by its table, as rule e needs. A sentence under the marker would make a filled 05 fail rule e1.
4. T1 (s) is its own test, `test_mutant_rows_template_line_is_rule_c`, because it reads the template at run time. (q) is two params, q-a and q-f.
5. The module docstring's 088 cost sentence ("at most ... pairs per item") gains "11 from MUTANT_ROWS_FROM on". Without it the docstring would be wrong. This is a doc-only edit.
6. The SE test docstring (item 101) names Mutant rows in its list of branches.
The plan was not wrong elsewhere. Nothing was sent back to I1.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

## Feasibility numbers (measured)
- Cutoff 124: `python3 scripts/check_pipeline.py` → `INCOMPLETE: none`, exit 0. work/ has no ID >= 124.
- ROWS_LINE: T6 r2 passes on the real 115/05 line `ROWS 57 OK 57 DEVIATION -` (1 of 1 real ROWS lines).
- Table shape: T6 r1 on the real 114/05 → exactly [`05 'Mutant rows: 24' (marker 1), table has 23 body rows (item 122)`, `05 has 1 'Mutant rows:' count line(s) and 0 fenced ROWS line(s) (item 122)`]. This is the RI-006 occurrence, flagged. r2 on 115/05 → [].
- Fixture IDs: N0 had 159 failures, N1 had 4 (one was the repo test while 120 was in I3 FAIL), and the final run has 0.
- Limit (02 AGAINST 1): the check only shows that the marker, the table and the ROWS line agree. It does not prove the runner printed the ROWS line.

## Recurring issues checked
Recurring issues checked: RI-001, RI-014 (open/ESCALATED), plus RI-002, RI-006, RI-008, RI-009, RI-010, RI-012, RI-015
- RI-001 (ESCALATED): every filter has a measured count: cutoff 124 (0 items, INCOMPLETE none), N0/N1 fixture census, T6 real replays.
- RI-014 (OPEN): no new git call. The gate reuses `_rule_seen`/`unsure`. The new `elif unsure` branch has shallow and no-git params (SE mutant05/mutant06), and m17 is killed.
- RI-002: no value is defaulted. Absent table, marker or ROWS line → an entry. Unreadable → not checked.
- RI-006: this item. The mutant count in this 05 comes from the runner's `ROWS` line (the marker above the table).
- RI-008: walrus `:=` and `re` only, so it runs on 3.10. `test_every_py_compiles_on_oldest_python` is in the passing suite.
- RI-009: mutants ran in a mkdtemp scratch worktree only. No `git stash`.
- RI-010: the agent and template text is backed by the check and pinned (T7).
- RI-012: fullmatch only. Negatives: (n) `x ROWS 3`, (v)/(v2)/(v3) non-ASCII digits, (m) an "out" `ROWS 3`.
- RI-015: PYTHONDONTWRITEBYTECODE=1 + a fresh PYTHONPYCACHEPREFIX per mutant run (env lines above).

RI-006: guardrail built (122); GUARDED condition for occurrence 2: merged, and m1 fails fixture (b) on main.
RI-014: OPEN, unchanged (no new git call; new shallow branch tested).
