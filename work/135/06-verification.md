# 06 Verification - 135
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i3-verifier.md` and `.claude/commands/run-item.md` read in this checkout. Every test, mutant, measure and lister run was made in my own scratch dir: the full suite in my detached worktree `<scratch>/wt` at 9ba1fad (build 6f2550c + full 05 + I2 log line; `git diff --stat 8960376 9ba1fad` lists logs/implementation/2026-12-01.md, tests/test_pipeline_check.py, work/135/05-build-report.md only), mutant runs by scripts/mutants.py in its own worktrees under `<scratch>/runs*`. `<scratch>` = the Scratch dir above. Nothing was run in the main checkout except check_handoff.py (read-only), mutants.py (which makes its own worktree), check_pipeline.py and the commit.

## I1 audit (plan vs research)
- 04 Files 1 carries 03 map steps 1-3: `texts` list in the existing loop; `added`/`guards` filters; `len(guards) == 8`; `all(endswith(("(item 117)", "(item 121)")))` over `added`; existing `items` asserts kept; new 4-id parametrized test after `test_added_pathspec_env_any_value_not_computed` with 03's docstring and body. 03's three corrections (F17 sub-claim measured first, F22 git parsing not cited, 02 AGAINST 3 over-refusal named as the person's choice R-6) are carried.
- Additions beyond 03, each sourced: C1 `len(added) == 9` uses 03's own dated count (9 of 13, map step 2 Feasibility) and adds row M-2251-prefix, derived; C2 compound-check rows come from the template duty (item 125); C3/R-7 (Windows empty value) is a residual only, sourced (bpo-39413 / cpython #83594). Extra research 2-4 are sourced (pytest reference, Python reference 6.2.3.2) or a rejected alternative. No unsourced addition.
- No rule the person follows (001) changes: test-only, no ccbot/ or config/ path.

## I2 audit (build vs plan)
- `git diff 8960376 6f2550c -- tests/` read line by line against 04 Files 1: `texts = []` / `texts.append(text)` in the loop; after the two kept `items` asserts, `added`, `guards`, `len(added) == 9`, `len(guards) == 8`, `all(...)` exactly as 04; docstring sentence as C1 ("every `ADDED:` line it prints (9 today) ends in ... tagged or not (item 135)."). New test: comment line, parametrize pairs and ids, no `@NO_GIT`, `_no_env121`, `setenv`, `_git` -> `_raise_git`, `== 1`, exact line, docstring word for word with 03 step 3 (no git-parsing claim). Placed right after `test_added_pathspec_env_any_value_not_computed`. Match.
- Only code file: tests/test_pipeline_check.py (`git diff --stat 8960376 6f2550c`: tests/test_pipeline_check.py 27 +-, work/135/05-build-report.md). No scripts/ edit: the FILE sha256 of scripts/check_pipeline.py is `0c17846e06b0...` at both 8960376 and 9ba1fad (runner lines below).
- Commit order (item 053): code + draft 05 in 6f2550c, full 05 + I2 log line in 9ba1fad. I2's mutants ran at 6f2550c; mine at 9ba1fad (tests/test_pipeline_check.py sha256 `5f8d239f8bd8...` at both, runner FILE lines).
- Connectivity re-done: the 4 new ids are collected (BASE 76 ids at 8960376 -> 80 at 9ba1fad, my two runner BASE lines below) and are the named killers of D-nonempty, D-notx, I-opts-notzero, I-ext-nonempty; `test_added_docstrings`'s new asserts are the only killers of MNEW-untagged, MNEW-items, I-tag-inside, I-item-in-text, I-tag-1117. Inputs: the AST of scripts/check_pipeline.py and the monkeypatched env; outputs: pytest pass/fail. No helper added.
- RI-001 counts re-measured with my own copy of the test's walk at 9ba1fad (`<scratch>/measure.py`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-iga102ld python3 <scratch>/measure.py scripts/check_pipeline.py
func 1 prints 13 added 9 guards 8
all tagged True
121-tagged: ['ADDED: not computed ( set) (item 121)', 'ADDED: not computed (path  is a glob or pathspec magic; give literal paths or directories) (item 121)']
```
  9 and 8 equal the numbers in the test and its docstring; the L2227-2228 text ends `(item 121)` (03 F17 sub-claim holds).
- Live re-measure of the new docstring's citation, in my worktree at 9ba1fad (HEAD differs from I2's 8960376, so the hash differs from 05's; the claim is 5 equal, non-empty):
```
$ git rev-parse --is-shallow-repository
false
$ git --version
git version 2.43.0
$ F="--no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 HEAD~5 HEAD -- scripts tests"
$ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS git diff $F | sha256sum
208457642500d2555485479051904231dcbfb92f51e6234a3cda266418f8c727  -
$ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS git diff $F | wc -c
2225
$ GIT_EXTERNAL_DIFF= git diff $F | sha256sum
208457642500d2555485479051904231dcbfb92f51e6234a3cda266418f8c727  -
$ GIT_EXTERNAL_DIFF=0 git diff $F | sha256sum
208457642500d2555485479051904231dcbfb92f51e6234a3cda266418f8c727  -
$ GIT_DIFF_OPTS= git diff $F | sha256sum
208457642500d2555485479051904231dcbfb92f51e6234a3cda266418f8c727  -
$ GIT_DIFF_OPTS=0 git diff $F | sha256sum
208457642500d2555485479051904231dcbfb92f51e6234a3cda266418f8c727  -
$ env | grep -c -e GIT_EXTERNAL_DIFF -e GIT_DIFF_OPTS; echo "grep exit $?"
0
grep exit 1
```
- 05 grep reasons: the missing-data grep is over ccbot/, which this item does not touch (`git diff --stat 8960376 9ba1fad -- ccbot/` empty, see stat above). The TODO grep reason holds (no TODO in the diff). Deviation note (guard mutants inserted after `paths = args[2:]` because the branch-read line occurs 3 times) accepted: I used the same anchor and counted it 1 by `src.count`.
- Data-hole edges: not applicable (no data window; test-only). Item 062: no simulator/replay. 001 rule text: not touched.
- RI-012 / item 059: no product code that classifies text was added or changed (the shipped check is `var in os.environ`). The new test asserts classify print texts by prefix/substring/suffix; my extra rows put the tag pattern inside other text: I-item-in-text (`... (nul path; see item 117)`), I-tag-inside (`... (item 117) (nul path)`), I-tag-1117 (`... (item 1117)`). All three KILLED at head; I-item-in-text SURVIVED at the parent (run 2), so the new suffix assert is the negative test.
- BUG step 3: not a BUG (EFFICIENCY). Request "Done looks like": MNEW-untagged, MNEW-items, D-nonempty, D-notx SURVIVE at the parent 8960376 (run 2) and are KILLED at 9ba1fad by `test_added_docstrings` and `test_added_diff_env_any_value_not_computed[*]` (run 1).
- check_handoff re-run (main checkout, read-only):
```
$ python3 scripts/check_handoff.py 135; echo "exit $?"
sources count (unique URLs in 01-research.md): 7
fact-check rows: 47
totals line: 47 rows -> 44 as-is, 3 fixed, 0 removed
PASS
exit 0
```

## Tests re-run (output)
Full suite at 9ba1fad, in my worktree `<scratch>/wt`:
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-4dw8h2gm python3 -m pytest -q -rfEs -p no:cacheprovider; echo "exit $?"
(assertion lines of the one failure that are not complete/LEGACY/none)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             131: in progress (FULL: next 06)
E             133: in progress (FULL: next 05)
E             134: in progress (FULL: next 05)
E             135: in progress (FULL: next 06)
E             136: in progress (FULL: next 05)
E             137: in progress (FULL: next 05)
E             138: in progress (FULL: next 05)
E             139: in progress (FULL: next 05)
E             OPEN BRANCHES (not merged into HEAD):
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
1 failed, 1563 passed, 1 skipped in 380.92s (0:06:20)
exit 1
```
Failing ids: {`tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`}, the same id as 05's build run (`1 failed, 1563 passed, 1 skipped`, same counts as mine). Its entries are the branch's pre-existing ones (122 I3 FAIL / LOOP LIMIT, 083 RULE NOT SEEN, ab4effa UNTRACKED CHANGE) plus items in progress; `INCOMPLETE: none` in this run, so 05's transient `INCOMPLETE: 135` was cleared by 9ba1fad. The one skip is `tests/test_calendar.py:110` (exchange_calendars not installed), so `test_every_py_compiles_on_oldest_python` ran and passed (`command -v python3.10 python3.11` -> `/usr/bin/python3.11` only, `Python 3.11.18`). Also:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-iga102ld python3.11 -m py_compile tests/test_pipeline_check.py; echo "py_compile exit $?"
py_compile exit 0
```

Lister (item 125), `--check` on 05, in my worktree (05 there is the committed 9ba1fad copy):
```
$ python3 -B scripts/conjuncts.py scripts/check_pipeline.py added_report --lines 2217-2220 --check work/135/05-build-report.md; echo "exit $?"
added_report/cmp@+20.1:not-in var in os.environ
NOT LISTED other-call 1
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
```
NOT LISTED: other-call 1 (the `print` at L2219) and int-constant 1 (`return 1` at L2220): none, pinned by the exact-output and `== 1` asserts of the 2 `"x"` ids and the 4 new ids (D-* rows below change only the condition and leave both untouched; c-notin shows those ids fail when the branch is wrongly taken/skipped). The same command with `--check` on this 06 is pasted at the end of this section.

Mutant run 1 (build evidence; own rows file `<scratch>/rows.json` from `<scratch>/mkrows.py`, own runner, at 9ba1fad which holds the build and 05; every anchor counted 1 in scripts/check_pipeline.py by `src.count` before the run: all 11 rows `anchor count 1`). Rows MNEW-untagged, MNEW-items, D-nonempty, D-notx (the request's four), c-notin (the lister key) repeat 04; I-tag-inside, I-item-in-text, I-tag-1117, M-2227-tag, I-opts-notzero, I-ext-nonempty are my own extra rows. Guard rows insert `if any(chr(0) in p for p in paths): print(<text>); return 1` after `paths = args[2:]`. Env line (item 107) first:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/pyc-ce3pffc3 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/pyc-ce3pffc3
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/pyc-ce3pffc3 python3 scripts/mutants.py --ref 9ba1fad --rows <scratch>/rows.json --paths tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths" --scratch <scratch>/runs; echo "exit $?"
REF 9ba1fad = 9ba1fad027eb2e5a7ddd4477a6a5af4af8c6693d
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 9ba1fad027eb:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == 9ba1fad027eb:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 9ba1fad027eb:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5f8d239f8bd85b1a93ae98a5a5897b644996d71a43eed20ac3011ef8563febdf == 9ba1fad027eb:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k test_added_ or census or research_handoff or repo_paths
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-base-tyys2sst
BASE exit 0 | 80 ids | 9ba1fad027eb | 80 passed, 0 skipped
MNEW-untagged KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-0-e5sfmdx0
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
MNEW-items KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-1-xqtlp6xp
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
I-tag-inside KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-2-riy0p8ap
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
I-item-in-text KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-3-5zkxhrpy
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
I-tag-1117 KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-4-0jangl8h
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
M-2227-tag KILLED | 8 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-5-h3muxwtt
    FAILED tests.test_pipeline_check::test_added_docstrings
    FAILED tests.test_pipeline_check::test_added_glob_after_literal_path_not_computed
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[bracket]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[bslash]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[exclude]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[qmark]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[star]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[top]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-nonempty KILLED | 2 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-6-1yo3ubd2
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-notx KILLED | 4 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-7-jz5u2835
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-zero]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
I-opts-notzero KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-8-bgazr0y_
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-zero]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
I-ext-nonempty KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-9-6137pqtf
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
c-notin KILLED | 34 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs/tmppx0fod3c/pyc-10-cgly578h
    FAILED tests.test_pipeline_check::test_added_branch_read_fails
    FAILED tests.test_pipeline_check::test_added_confirm_not_computed_line_counts
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_not_computed[GIT_DIFF_OPTS]
    FAILED tests.test_pipeline_check::test_added_diff_env_not_computed[GIT_EXTERNAL_DIFF]
    FAILED tests.test_pipeline_check::test_added_directory_path_counts
    FAILED tests.test_pipeline_check::test_added_empty_or_outside_path_not_computed[empty]
    FAILED tests.test_pipeline_check::test_added_empty_or_outside_path_not_computed[outside]
    FAILED tests.test_pipeline_check::test_added_glob_after_literal_path_not_computed
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[bracket]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[bslash]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[exclude]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[qmark]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[star]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[top]
    FAILED tests.test_pipeline_check::test_added_lists_main_when_head_behind
    FAILED tests.test_pipeline_check::test_added_new_line_counts_1
    FAILED tests.test_pipeline_check::test_added_no_open_branches
    FAILED tests.test_pipeline_check::test_added_path_matching_nothing_not_computed
    FAILED tests.test_pipeline_check::test_added_pathspec_env_any_value_not_computed[empty]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_any_value_not_computed[zero]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_GLOB_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_NOGLOB_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_real_path_args_pass_precheck[colon-inside]
    FAILED tests.test_pipeline_check::test_added_real_path_args_pass_precheck[scripts]
    FAILED tests.test_pipeline_check::test_added_real_path_args_pass_precheck[tests]
    FAILED tests.test_pipeline_check::test_added_shallow_not_computed
    FAILED tests.test_pipeline_check::test_added_single_branch_not_computed
    FAILED tests.test_pipeline_check::test_added_unrelated_history_not_computed
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 11
exit 0
```

Mutant base: 80 ids at 9ba1fad027eb
Mutant rows: 11

| Key or row | Runner id | Edit (scripts/check_pipeline.py) | Expected | Measured | Result |
|---|---|---|---|---|---|
| MNEW-untagged | MNEW-untagged | new guard `print("ADDED: not computed (nul path)")` | test_added_docstrings (04) | 1 of 80: test_added_docstrings | KILLED |
| MNEW-items | MNEW-items | new guard `... (nul path) (items 117, 130)` | test_added_docstrings (04) | 1 of 80: test_added_docstrings | KILLED |
| I-tag-inside (I3 extra) | I-tag-inside | new guard `ADDED: not computed (item 117) (nul path)` (tag not at end) | test_added_docstrings | 1 of 80: test_added_docstrings | KILLED |
| I-item-in-text (I3 extra, RI-012) | I-item-in-text | new guard `ADDED: not computed (nul path; see item 117)` | test_added_docstrings | 1 of 80: test_added_docstrings | KILLED |
| I-tag-1117 (I3 extra) | I-tag-1117 | new guard `... (nul path) (item 1117)` | test_added_docstrings | 1 of 80: test_added_docstrings | KILLED |
| M-2227-tag (I3 extra) | M-2227-tag | L2228 `"(item 121)"` -> `""` | test_added_docstrings + glob exact-output ids | 8 of 80: test_added_docstrings, glob_after_literal, 6 glob_or_magic ids | KILLED |
| D-nonempty | D-nonempty | L2218 -> `if os.environ.get(var):` | [ext-empty], [opts-empty] (04) | 2 of 80: the same | KILLED |
| D-notx | D-notx | L2218 -> `os.environ.get(var) not in (None, "", "0")` | all 4 new ids (04) | 4 of 80: the same | KILLED |
| I-opts-notzero (I3 extra) | I-opts-notzero | EXT by presence, OPTS by `get(var) not in (None, "0")` | [opts-zero] only | 1 of 80: [opts-zero] | KILLED |
| I-ext-nonempty (I3 extra) | I-ext-nonempty | EXT by `get(var)` truthiness, OPTS by presence | [ext-empty] only | 1 of 80: [ext-empty] | KILLED |
| added_report/cmp@+20.1:not-in | c-notin | L2218 `var in os.environ` -> `var not in os.environ` | `"x"` ids, new ids, every `_no_env121` test (04) | 34 of 80 (same list as 05's c-notin) | KILLED |

Every row that repeats 04 equals 04's derived result and 05's run (05's runner printed `ROWS 13` with the same verdicts and failed-id lists at 6f2550c). I-opts-notzero and I-ext-nonempty show each of the 4 ids is the sole killer of some single-variable, single-value rewrite, so none of the 4 ids is redundant (03 Self-check row 5 holds for both variables, not only GIT_DIFF_OPTS).

Mutant run 2 (would the new tests have caught the original gap; a before-the-build probe, not build evidence: 8960376 holds no 135 code, run 1 is the build evidence): the request's four rows plus I-item-in-text at the parent 8960376, from `<scratch>/rows_base.json` (subset of rows.json), own pyc dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/pyc-51ip8fkq python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/pyc-51ip8fkq
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/pyc-51ip8fkq python3 scripts/mutants.py --ref 8960376 --rows <scratch>/rows_base.json --paths tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths" --scratch <scratch>/runs-base2; echo "exit $?"
REF 8960376 = 8960376c19e7a378531c73c9d2d7218c5ca47748
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8960376c19e7:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == 8960376c19e7:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8960376c19e7:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 9a71a42fc20c4448af0ce26e7574b06f572fe58a606df5b98a3f77d4ab870ad2 == 8960376c19e7:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k test_added_ or census or research_handoff or repo_paths
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs-base2/tmpbehgxrpp/pyc-base-epjn75f1
BASE exit 0 | 76 ids | 8960376c19e7 | 76 passed, 0 skipped
MNEW-untagged SURVIVED | 0 failed of 76 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs-base2/tmpbehgxrpp/pyc-0-v8e5_y10
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
MNEW-items SURVIVED | 0 failed of 76 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs-base2/tmpbehgxrpp/pyc-1-d541grxa
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
I-item-in-text SURVIVED | 0 failed of 76 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs-base2/tmpbehgxrpp/pyc-2-ubvqsuyz
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-nonempty SURVIVED | 0 failed of 76 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs-base2/tmpbehgxrpp/pyc-3-7_bawg07
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-notx SURVIVED | 0 failed of 76 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-135-r1-g_xw13l9/runs-base2/tmpbehgxrpp/pyc-4-c0xpdg7z
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 5
exit 0
```

Mutant base: 76 ids at 8960376c19e7
Mutant rows: 5

| Key or row | Runner id | Edit (scripts/check_pipeline.py) | Expected | Measured | Result |
|---|---|---|---|---|---|
| MNEW-untagged (parent) | MNEW-untagged | as run 1 | SURVIVED (A1 127) | 0 of 76 | SURVIVED |
| MNEW-items (parent) | MNEW-items | as run 1 | SURVIVED (A1 127) | 0 of 76 | SURVIVED |
| I-item-in-text (parent) | I-item-in-text | as run 1 | SURVIVED (old regex needs `(item N)` at end) | 0 of 76 | SURVIVED |
| D-nonempty (parent) | D-nonempty | as run 1 | SURVIVED (A1 127) | 0 of 76 | SURVIVED |
| D-notx (parent) | D-notx | as run 1 | SURVIVED (A1 127) | 0 of 76 | SURVIVED |

Run 2 reproduces A1 127's survivors at the parent; run 1 kills them at the head. (An earlier identical run 2 with its output path-abbreviated by sed gave the same 5 SURVIVED; it is not used.)

Lister `--check` on this 06 (run after both tables were written):
```
$ python3 -B scripts/conjuncts.py scripts/check_pipeline.py added_report --lines 2217-2220 --check /home/claude/cover-calls/work/135/06-verification.md; echo "exit $?"
added_report/cmp@+20.1:not-in var in os.environ
NOT LISTED other-call 1
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 8960376 9ba1fad`: logs/implementation/2026-12-01.md, tests/test_pipeline_check.py, work/135/05-build-report.md; no TRIGGER file or TRIGGER_DIRS path)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001 (ESCALATED: every count here is printed by a command - 13/9/8 by my walk, 76/80 BASE ids and ROWS 11/5 by the runner, anchors by src.count, CONJUNCTS/CHECK by conjuncts.py, suite counts by pytest; none typed; the 9 and 8 in the test equal my measure), RI-014 (OPEN: the new ids stub git via `_raise_git` and need no clone depth; the live hash check ran outside any test on a non-shallow worktree, `--is-shallow-repository` -> `false`), RI-016 (OPEN: two scripts/mutants.py runs, each with sha256 per probed file vs the commit, BASE exit 0, same id count per row; Mutant base lines copied from the fenced BASE lines), RI-017 (OPEN: no shared log edited by hand; log line by `--log`, commit by commit_step.py; this file has no HTML comment). Also GUARDED entries touching this item: RI-002 (nothing defaulted; unreadable print texts are residuals R-1/R-2/R-4, not passes), RI-006/RI-010 (no typed totals; lister --check on 05 and 06), RI-007 (build committed with 05; mutants at 9ba1fad, which holds both), RI-008 (py_compile 3.11; oldest-Python test ran), RI-009 (own mkdtemp dir, worktree inside it, no git stash, main checkout untouched except this file, 07 and the log line), RI-012 (pattern-inside-text rows I-item-in-text, I-tag-inside, I-tag-1117 killed), RI-015 (env line `True <pyc dir>` above each mutant run; every run with both variables).

## Pipeline line (step 2)
check_pipeline line: `135: awaiting A1 (FULL)` (`python3 scripts/check_pipeline.py`, main checkout, after this file, 07 and the --log line were written; exit 1 from the branch's pre-existing entries)

## Sent back / sent to Audit
PASS round 1. Sent back to: none. Sent to Audit: yes (work/135/07-audit-task.md).

Follow-ups (not blocking, for A1/person): residuals R-1 to R-7 as in 04 Expected result; the person's alternative (read GIT_DIFF_OPTS the way git does, drop the GIT_EXTERNAL_DIFF guard under `--no-ext-diff`) needs its own item.
