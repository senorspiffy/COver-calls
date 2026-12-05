# 05 Build report - 121
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n

Base: 509fbc5 (121's I1 plan) at the start; HEAD moved during the build to ffb51f0 (120's I3 FAIL 06 at 3f19f62 and 120's round-2 05 at ffb51f0; both change only work/120 and logs, `git show --stat`), so the code base is the same. Branch daily-fixes/2026-11-28. git version 2.43.0. Worktrees inside the scratch dir: `base` (detached, 509fbc5 for the before run, then ffb51f0 for the check_pipeline compare) and `wt` (detached 509fbc5 plus this build's four files, for mutants). No `git stash`, no checkout switch in the main checkout, no work/120 file touched.

## Changes made (file: what changed)
- scripts/check_pipeline.py: module usage line = U-117 (03 step 4); `ADDED_USAGE` = 03 step 4 text (split over two string literals, same value); new `_PATHSPEC_ENV` tuple next to `_ADDED_FLAGS` (04 C3; `_ADDED_FLAGS` unchanged); `added_hits` docstring D-117 sentence = 03 step 3; `added_report`: after the GIT_EXTERNAL_DIFF / GIT_DIFF_OPTS loop (unchanged) a loop over `_PATHSPEC_ENV` printing `ADDED: not computed (<var> set) (item 121)`, exit 1, then the literal-path pre-check (leading `:` or any of `*?[\`) printing `ADDED: not computed (path <p> is a glob or pathspec magic; give literal paths or directories) (item 121)`, exit 1, both before the branch read; docstring says `<literal path or directory>...` and lists the two new guards (item 121). `added_k`, `_added_lines`, the ls-tree loop and the ref print unchanged.
- tests/test_pipeline_check.py: 117 constants only (`T117_TEMPLATE_LINE`, `D117`, `U117`, `USAGE117`, word for word from 03 steps 2-4; test bodies unchanged). New block `# Item 121: T-117 wording, literal-path pre-check, pathspec env refusal.` appended after 120's `test_added_flag_rule_template_line`: `PATHSPEC_ENV_IDS`, `R121_TEMPLATE_LINE`, helpers `_glob121` (the expected glob line, see Deviations), `_at121`, `_no_env121`, `_raise_git`, and the 10 tests listed under Expected result in 04.
- templates/build-plan.md: the T-117 line (found by text, line 7) replaced by T-117 from 03 step 2. RULE_PATHS: needs the person's OK in PR review.
- templates/research-handoff.md: R-121 (03 step 8) on its own line right after the "Re-derive every numeric threshold..." line in `## Self-check`, before the table header. RULE_PATHS: needs the person's OK in PR review.
- Old T-117 copies in work/115/04, 116/04, 118/04 and 120/04 left as history: they predate 121 (OQ1).

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
4
$ git diff --stat HEAD
 scripts/check_pipeline.py     |  31 +++++---
 templates/build-plan.md       |   2 +-
 templates/research-handoff.md |   1 +
 tests/test_pipeline_check.py  | 170 +++++++++++++++++++++++++++++++++++++++---
 4 files changed, 185 insertions(+), 19 deletions(-)
$ git diff --stat HEAD -- ccbot/ config/ .claude/ | wc -l
0
```

## Connectivity check
- [x] every new function/rule is used: `_PATHSPEC_ENV` is read by `added_report` and by `_at121`, `_no_env121` and the table test; the pre-check is in `added_report` (reached from `main` via `--added`); `_glob121`, `_at121`, `_no_env121`, `_raise_git` are called by the new tests; `PATHSPEC_ENV_IDS` parametrizes the env test and the table test; `R121_TEMPLATE_LINE` by `test_research_handoff_rule_vs_fixtures_line`. T-117 is read by I1 when writing 04 (pinned by `test_added_rule_template_line`); R-121 is read by R3 at Self-check (pinned by the new test).
- [x] every input has a source, every output has a consumer: path args and env come from the CLI caller; each new guard prints one stdout line read by the agent running `--added` and sets exit 1.
- [x] every branch ends in a defined result: env var set -> named line, exit 1; glob/magic path -> named line, exit 1; empty or outside path -> `git ls-tree failed (exit 128)` line, exit 1 (measured below); literal file or directory -> the unchanged 117 path. No silent 0.
- [x] no leftover TODOs or unused files (grep of added lines for TODO/FIXME: exit 1, no hit; 0 new files).

Missing-data policy: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` -> 38, all existing; ccbot/ is not changed (`git diff --stat HEAD -- ccbot/` empty), so 0 new or changed hits. The same pattern plus `: float = 0` over this build's added lines in scripts/ and tests/: `git diff -U0 HEAD -- scripts tests | grep -E "^\+" | grep -nE "...|: float = 0|TODO|FIXME"` -> exit 1, no hit. No new dataclass field; no new `>`/`<` numeric test (the new checks are string tests: `in os.environ`, `startswith`, `in p`).

## Test output (pasted, not summarized)
### Step 1 pre-measure (main checkout before any edit, HEAD 509fbc5)
```
$ git --version
git version 2.43.0
$ git ls-files | grep -c '[][*?\\]'
0
$ git ls-files | grep -c '^:'
0
$ git grep -c PATHSPECS -- ':!work'; echo "grep exit $?"
grep exit 1
$ env | grep -c PATHSPECS
0
$ grep -c "k = 0 only when every base gives 0" templates/build-plan.md
1
```
`git grep -c` printed nothing and exit 1: 0 files outside work/ name a pathspec variable (as 03 step 6). Runner env: 0.

Research 2 (outside path) and the empty path, in a scratch clone `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/repo` (bare origin + clone, one commit with calls.txt, as `_calls_repo`):
```
--- outside
fatal: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/outside.txt: '/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/outside.txt' is outside repository at '/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/repo'
exit 128
--- empty
fatal: empty string is not a valid pathspec. please use . instead if you meant to match all paths
exit 128
```
Both die non-zero (128), so the `[outside]` id keeps 04's expected prefix `ADDED: not computed (git ls-tree failed (exit ` and the plan is unchanged; no k line printed (not a live hole).

### Step 2 template grep after the edit
```
$ grep -c "k = 0 only when every base gives 0" templates/build-plan.md
0
```

### Step 3 targeted run, before (worktree base at 509fbc5) and after (main checkout)
```
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths"    (before)
.....................................................                    [100%]
53 passed, 566 deselected in 7.72s
$ (same command, after)
73 passed, 566 deselected in 5.27s
```
New ids (listed, not a typed total): `test_added_glob_or_magic_path_not_computed[star, qmark, bracket, bslash, top, exclude]`, `test_added_glob_after_literal_path_not_computed`, `test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS, GIT_GLOB_PATHSPECS, GIT_NOGLOB_PATHSPECS, GIT_ICASE_PATHSPECS]`, `test_added_pathspec_env_table_matches_tuple`, `test_added_directory_path_counts`, `test_added_confirm_not_computed_line_counts`, `test_added_empty_or_outside_path_not_computed[empty, outside]`, `test_added_real_path_args_pass_precheck[scripts, tests]`, `test_repo_paths_have_no_pathspec_trigger`, `test_research_handoff_rule_vs_fixtures_line`. All pass. The existing 117 and 120 tests pass with only the constants updated.

Feasibility numbers (04 Guardrail tests): real path args passing the pre-check: `scripts` and `tests` both reach the branch read (`test_added_real_path_args_pass_precheck[scripts]`, `[tests]` pass); tracked repo paths with a trigger: 0 (`git ls-files | grep -c` above, and `test_repo_paths_have_no_pathspec_trigger` passes); pathspec variables in the runner env: 0; repo files outside work/ that set one: 0.

### Step 4 mutants, scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/wt`
Run by `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/scripts/mut.py /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/wt /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/orig /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc`: each mutant edits one file in the worktree (which holds this build's four files, copied from the main checkout; `cmp` after the runs: main = orig = wt for all four), runs `python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths" -rf` with `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` (mkdtemp) per mutant (RI-015 env line), then restores from the copy and checks sha256. Whole output:
```
== MT (templates/build-plan.md)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MT-t14b5ufk
  1 failed, 72 passed, 566 deselected in 14.48s
  FAILED test_added_rule_template_line - assert 0...
  restored: True 3f234e0a9f98
== MD (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MD-_nox6bia
  1 failed, 72 passed, 566 deselected in 9.90s
  FAILED test_added_docstrings - assert "Line-bas...
  restored: True b8e69fc5096b
== MU1 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MU1-j8p_ifoy
  1 failed, 72 passed, 566 deselected in 9.31s
  FAILED test_added_usage_errors_exit_2 - Asserti...
  restored: True b8e69fc5096b
== MU2 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MU2-1zae0569
  1 failed, 72 passed, 566 deselected in 9.54s
  FAILED test_added_docstrings - assert "python3 ...
  restored: True b8e69fc5096b
== MG-star (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-star-s6tp6toz
  2 failed, 71 passed, 566 deselected in 10.22s
  FAILED test_added_glob_after_literal_path_not_computed - 
  FAILED test_added_glob_or_magic_path_not_computed[star] - 
  restored: True b8e69fc5096b
== MG-qmark (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-qmark-53ey9_d5
  1 failed, 72 passed, 566 deselected in 10.65s
  FAILED test_added_glob_or_magic_path_not_computed[qmark] - 
  restored: True b8e69fc5096b
== MG-bracket (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-bracket-erxdz8g0
  1 failed, 72 passed, 566 deselected in 10.39s
  FAILED test_added_glob_or_magic_path_not_computed[bracket] - 
  restored: True b8e69fc5096b
== MG-bslash (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-bslash-xrqmdsxl
  1 failed, 72 passed, 566 deselected in 10.78s
  FAILED test_added_glob_or_magic_path_not_computed[bslash] - 
  restored: True b8e69fc5096b
== MG-colon (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-colon-_cclllo_
  2 failed, 71 passed, 566 deselected in 10.95s
  FAILED test_added_glob_or_magic_path_not_computed[exclude] - 
  FAILED test_added_glob_or_magic_path_not_computed[top] - 
  restored: True b8e69fc5096b
== MG-first (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-first-6i19nv4a
  1 failed, 72 passed, 566 deselected in 10.51s
  FAILED test_added_glob_after_literal_path_not_computed - 
  restored: True b8e69fc5096b
== MG-none (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-none-m4a64mi3
  7 failed, 66 passed, 566 deselected in 12.15s
  FAILED test_added_glob_after_literal_path_not_computed - 
  FAILED test_added_glob_or_magic_path_not_computed[bracket] - 
  FAILED test_added_glob_or_magic_path_not_computed[bslash] - 
  FAILED test_added_glob_or_magic_path_not_computed[exclude] - 
  FAILED test_added_glob_or_magic_path_not_computed[qmark] - 
  FAILED test_added_glob_or_magic_path_not_computed[star] - 
  FAILED test_added_glob_or_magic_path_not_computed[top] - 
  restored: True b8e69fc5096b
== MG-dir (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MG-dir-xxku0lli
  4 failed, 69 passed, 566 deselected in 10.37s
  FAILED test_added_directory_path_counts - Asser...
  FAILED test_added_empty_or_outside_path_not_computed[empty] - 
  FAILED test_added_real_path_args_pass_precheck[scripts] - 
  FAILED test_added_real_path_args_pass_precheck[tests] - 
  restored: True b8e69fc5096b
== MP-literal (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MP-literal-m1lrfpjm
  2 failed, 71 passed, 566 deselected in 10.20s
  FAILED test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS] - 
  FAILED test_added_pathspec_env_table_matches_tuple - 
  restored: True b8e69fc5096b
== MP-glob (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MP-glob-lq0rq877
  2 failed, 71 passed, 566 deselected in 10.43s
  FAILED test_added_pathspec_env_not_computed[GIT_GLOB_PATHSPECS] - 
  FAILED test_added_pathspec_env_table_matches_tuple - 
  restored: True b8e69fc5096b
== MP-noglob (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MP-noglob-gdbio0iw
  2 failed, 71 passed, 566 deselected in 10.11s
  FAILED test_added_pathspec_env_not_computed[GIT_NOGLOB_PATHSPECS] - 
  FAILED test_added_pathspec_env_table_matches_tuple - 
  restored: True b8e69fc5096b
== MP-icase (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MP-icase-o12uoqm8
  2 failed, 71 passed, 566 deselected in 10.28s
  FAILED test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS] - 
  FAILED test_added_pathspec_env_table_matches_tuple - 
  restored: True b8e69fc5096b
== MC1 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MC1-8xu5odmk
  1 failed, 72 passed, 566 deselected in 10.09s
  FAILED test_added_confirm_not_computed_line_counts - 
  restored: True b8e69fc5096b
== MC2 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MC2-sbj5y5ry
  1 failed, 72 passed, 566 deselected in 9.68s
  FAILED test_added_confirm_not_computed_line_counts - 
  restored: True b8e69fc5096b
== MR (templates/research-handoff.md)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/MR-wtwrdscz
  1 failed, 72 passed, 566 deselected in 10.39s
  FAILED test_research_handoff_rule_vs_fixtures_line - 
  restored: True 921724f3d1c3
== ME (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/ME-ybj094mk
  7 failed, 66 passed, 566 deselected in 11.82s
  FAILED test_added_glob_after_literal_path_not_computed - 
  FAILED test_added_glob_or_magic_path_not_computed[bracket] - 
  FAILED test_added_glob_or_magic_path_not_computed[bslash] - 
  FAILED test_added_glob_or_magic_path_not_computed[exclude] - 
  FAILED test_added_glob_or_magic_path_not_computed[qmark] - 
  FAILED test_added_glob_or_magic_path_not_computed[star] - 
  FAILED test_added_glob_or_magic_path_not_computed[top] - 
  restored: True b8e69fc5096b
== M1 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/M1-h1kuigrv
  15 failed, 58 passed, 566 deselected in 11.15s
  FAILED test_added_confirm_not_computed[conflict] - 
  FAILED test_added_confirm_not_computed[fail] - ...
  FAILED test_added_confirm_not_computed[no-git] - 
  FAILED test_added_confirm_not_computed[no-tree] - 
  FAILED test_added_confirm_not_computed[tree-diff] - 
  FAILED test_added_criss_cross_merge_tree_decides[cc2] - 
  FAILED test_added_criss_cross_merge_tree_decides[cc] - 
  FAILED test_added_flag_color[color.diff] - Asse...
  FAILED test_added_flag_color[color.ui] - Assert...
  FAILED test_added_flag_ext_diff[attr] - Asserti...
  FAILED test_added_flag_ext_diff[external] - Ass...
  FAILED test_added_flag_noprefix - AssertionErro...
  FAILED test_added_flag_textconv - AssertionErro...
  FAILED test_added_new_line_counts_1 - assert (N...
  FAILED test_added_old_text_counts_0 - Assertion...
  restored: True b8e69fc5096b
== M12 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/M12-czt7_nr5
  5 failed, 68 passed, 566 deselected in 9.92s
  FAILED test_added_confirm_not_computed[conflict] - 
  FAILED test_added_confirm_not_computed[fail] - ...
  FAILED test_added_confirm_not_computed[no-git] - 
  FAILED test_added_confirm_not_computed[no-tree] - 
  FAILED test_added_confirm_not_computed[tree-diff] - 
  restored: True b8e69fc5096b
== X1 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/X1-ejmse4_m
  1 failed, 72 passed, 566 deselected in 9.57s
  FAILED test_added_diff_header_inside_added_line_counts - 
  restored: True b8e69fc5096b
== A-nocolor (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/A-nocolor-326x5a7m
  3 failed, 70 passed, 566 deselected in 8.42s
  FAILED test_added_flag_color[color.diff] - Asse...
  FAILED test_added_flag_color[color.ui] - Assert...
  FAILED test_added_flag_table_matches_tuple - As...
  restored: True b8e69fc5096b
== A-noext (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/A-noext-xhb6_4e5
  3 failed, 70 passed, 566 deselected in 8.66s
  FAILED test_added_flag_ext_diff[attr] - Asserti...
  FAILED test_added_flag_ext_diff[external] - Ass...
  FAILED test_added_flag_table_matches_tuple - As...
  restored: True b8e69fc5096b
== A-notextconv (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/A-notextconv-asq16b4v
  2 failed, 71 passed, 566 deselected in 8.61s
  FAILED test_added_flag_table_matches_tuple - As...
  FAILED test_added_flag_textconv - AssertionErro...
  restored: True b8e69fc5096b
== M4 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/M4-t8kitrm3
  2 failed, 71 passed, 566 deselected in 9.02s
  FAILED test_added_flag_table_matches_tuple - As...
  FAILED test_added_rename_counts_with_no_renames - 
  restored: True b8e69fc5096b
== A-noprefix (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/A-noprefix-xs5qohnc
  2 failed, 71 passed, 566 deselected in 8.23s
  FAILED test_added_flag_noprefix - AssertionErro...
  FAILED test_added_flag_table_matches_tuple - As...
  restored: True b8e69fc5096b
== A-U0 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/A-U0-l0_3vmup
  1 failed, 72 passed, 566 deselected in 8.04s
  FAILED test_added_flag_table_matches_tuple - As...
  restored: True b8e69fc5096b
== A-add (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-121-r1-uybgbf0n/pyc/A-add-7maudw74
  1 failed, 72 passed, 566 deselected in 8.23s
  FAILED test_added_flag_table_matches_tuple - As...
  restored: True b8e69fc5096b
```
Every mutant was killed. Against 04's expected ids:
- MT, MD, MU1, MU2, MG-qmark, MG-bracket, MG-bslash, MG-colon, MG-first, MG-none, MP-literal/glob/noglob/icase, MC1, MC2, MR, ME: exactly the expected ids.
- MG-star: expected `[star]`; also kills `test_added_glob_after_literal_path_not_computed`, because that test's second path is `*.txt` (a `*` trigger). Expected from the fixture, not a defect.
- MG-dir: expected `test_added_directory_path_counts`, `real_path_args[scripts]`, `[tests]`; also kills `test_added_empty_or_outside_path_not_computed[empty]`, because `''` has no `.` and the mutant refuses it with the glob line instead of reaching ls-tree. `[outside]` (`.../outside.txt`) survives MG-dir, as it has a `.`. Explained, not a gap.
- ME: the 7 glob ids fail by `AssertionError` from `_raise_git` (the pre-check now runs after the branch read, which calls `_git` through `_git_ok`), not by the output assert.
- MG-* and MP-* (Compound checks, 04): each assertion failure comes after the line is missing and `_git` raises (`AssertionError: git run: ...`), recorded as assert-by-`_raise_git`.
- Re-runs on the combined head (RI-009): M1 and M12 (117) killed; M1 now also fails 120's six flag fixtures (they call `added_k` on real repos), 15 ids. X1 (117 r2) killed by `test_added_diff_header_inside_added_line_counts`. 120's A-nocolor, A-noext, A-notextconv, M4, A-noprefix: their own fixture ids plus `test_added_flag_table_matches_tuple`; A-U0 and A-add: table test only, as 120's EQUIVALENT row for -U0 and its table rule say.

### Step 5 census and py_compile
```
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py::test_git_call_census
1 passed in 0.13s
$ python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py && echo py311 ok
py311 ok
```
`test_git_call_census` asserts `sum(seen.values()) == 56` and passes unchanged: 121 adds no `_git`/`_git_ok` call site.

### Step 6 check_handoff and check_pipeline
```
$ python3 scripts/check_handoff.py --all    (main checkout with the build; worktree base at ffb51f0 without it)
build handoff exit 0
base handoff exit 0
$ diff ch_base.txt ch_build.txt && echo same
same
$ python3 scripts/check_pipeline.py    (base worktree at ffb51f0 -> cp_base.txt; main checkout with the build -> cp_build.txt)
base exit 1
$ diff cp_base.txt cp_build.txt; echo diff exit $?
diff exit 0
$ grep -nE "^12[01]|INCOMPLETE|FAIL|SKIPPED|LOG|ORPHAN|UNTRACKED" cp_build.txt
120:120: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
121:121: in progress (FULL: next 05)
132:I3 FAIL: 120
133:A1 FAIL: none
134:INCOMPLETE: none
138:UNTRACKED CHANGE: none
143:ORPHAN LOG: none
146:SKIPPED: none
```
(The two LOG TIME / LOG BATCH lines are the standing `not checked` notes for 048/083 and the older items, identical in base and build.) check_pipeline exits 1 only because of `I3 FAIL: 120`: 120's I3 round 1 FAIL (06 committed at 3f19f62) is awaiting its next I3 round. Expected under item 071, not a defect of this build; base and build outputs are identical. No new INCOMPLETE.

### Full suite (main checkout, build applied, HEAD ffb51f0)
```
$ python3 -m pytest -q 2>&1 | tail -4
tests/test_pipeline_check.py:239: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1204 passed, 1 skipped in 148.16s (0:02:28)
```
Suite: 1 failed, 1204 passed, 1 skipped in 148.16s (0:02:28)

The one failure is `test_repo_pipeline_has_no_skipped_items`, which fails because `check_pipeline.py` exits 1, and its only failing line is `I3 FAIL: 120` (above). It names item 120, which was sent back. Expected under item 071 while 120 is in I3 FAIL; not a defect of 121.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: scripts/check_pipeline.py, templates/build-plan.md, templates/research-handoff.md, tests/test_pipeline_check.py; no ccbot/realtest.py or TRIGGER file)

## Deviations from plan
- `_glob121(p)` is a small test helper not named in 04: it builds the exact step 5 line for path `p` once instead of in two tests. No behaviour.
- `R121_TEMPLATE_LINE` is a test constant holding R-121 (03 step 8, word for word), used by `test_research_handoff_rule_vs_fixtures_line`.
- `test_added_real_path_args_pass_precheck` also patches `_git` to `_raise_git` and `_git_ok` raises for any call other than `branch`, so the test proves no other git call runs before the branch read.
- The `ADDED_USAGE` string is written as two adjacent literals (line length); its value is 03 step 4's text, pinned by `test_added_usage_errors_exit_2` (killed by MU1).
- Extra kills (MG-star, MG-dir, M1 on the combined head) are explained under Step 4. No missing kill.
- HEAD moved from 509fbc5 to ffb51f0 during the build (120's I3 FAIL and its round-2 05, work/120 and logs only). Not caused by 121.
- No measurement contradicted the plan or T-117, D-117, U-117.

## Recurring issues checked
Read logs/recurring-issues.md first. Checked: RI-001 (ESCALATED), RI-014 (OPEN), and the GUARDED entries this item touches (RI-002, 004, 005, 006, 008, 009, 010, 011, 012, 015).
RI-001: ESCALATED, unchanged (step 5 filter measured: 0 tracked paths refused, both real args pass, pinned by two tests; step 6 runner env measured 0)
RI-002: GUARDED, held (glob/magic, pathspec env, empty and outside paths each end in `not computed`, exit 1, never k = 0; MG-*/MP-*/ME killed)
RI-004: GUARDED, held (7a and 7b expected lines built from the code's f-strings and passing)
RI-005: GUARDED, held (03 Self-check rows re-run: 7b prints `k = 1 ... per base 0, 1; confirm not computed ...`, exit 0)
RI-006: GUARDED, held (counts from pytest's own lines and `grep -c`; ids listed, no typed total)
RI-008: GUARDED, held (`python3.11 -m py_compile` ok)
RI-009: GUARDED, held (own mkdtemp dir, worktrees inside it, no git stash; 120's work/ files untouched; 117/120 mutants re-run on the combined head)
RI-010: GUARDED, held (every new or changed text has a pin test and a killed mutant: MT, MD, MU1, MU2, MR)
RI-011: GUARDED, unchanged (multi-base code unchanged; T-117 clauses hold on cc/cc2)
RI-012: GUARDED, held (pre-check tests characters of the argument, not error text)
RI-014: OPEN, unchanged (no new git call; census 56)
RI-015: GUARDED, held (env line `True <pyc dir>` pasted for each of 30 mutants)

## Rule text for your review (item 121)
For the PR body. Old and new texts:
- T-117 (templates/build-plan.md, Tests and checks), old: "A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117)."
- T-117, new: "A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121)."
- D-117 (`added_hits` docstring), old: "Line-based: a call written over two or more lines is not seen, so a 0 means no added line matches the pattern, not that the branch adds no caller of any shape (item 117)." New: "Line-based: a call written over two or more lines is not seen, so a 0 for a base means no added line in that base's diff matches the pattern, not that the branch adds no caller of any shape (items 117, 121)."
- U-117 (module usage line), old: "python3 scripts/check_pipeline.py --added '<regex>' -- <path>...   (lines each open branch added since its merge base with HEAD, item 117)". New: "python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...   (lines each open branch added since its merge base with HEAD; no globs or pathspec magic, items 117, 121)".
- ADDED_USAGE, old: "--added usage: python3 scripts/check_pipeline.py --added '<regex>' -- <path>... (item 117)". New: "--added usage: python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>... (no globs or pathspec magic; items 117, 121)".
- R-121 (new, templates/research-handoff.md `## Self-check`): "Rule text vs fixtures: for each clause of a rule text (template line, docstring, usage line), list every fixture outcome it speaks about and mark it holds, fails or silent; a clause that fails is fixed before READY, and a clause no fixture speaks about gets one (item 121)."
- The clause-by-clause check of T-117 against the fixtures is 03's Self-check table (work/121/03-handoff.md `## Self-check`, rows "T-117 clause ..."): every clause holds on its fixtures; the old text fails on cc.
- OQ3 for the person: should a ref line whose confirm is `not computed (...)` mean "keep" instead of counting with its k? That would be a code change (exit 1 on such a line), outside 121.

RI-001: ESCALATED, unchanged (121's one filter measured and pinned)
RI-002: GUARDED, held (no new silent-0 path; MG-*/MP-*/ME killed)
RI-014: OPEN, unchanged (no new git call)
RI-015: GUARDED, held (30 env lines pasted)
