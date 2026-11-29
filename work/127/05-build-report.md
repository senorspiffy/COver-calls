# 05 Build report - 127
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs

Base: branch daily-fixes/2026-11-29. 04 was written at 5a6bf6a; HEAD at the build start was c927330 and moved during the build to dc2e41e (commits c927330, a79a318, 134f6cd, 6d028a3, 0794e9b, dc2e41e: R3/I1 steps of 124, 125, 128, 129, 130; each changes only `work/<its ID>/` and one `logs/` file, `git log --stat`). So the code base is the same as 04's. git version 2.43.0. One worktree `wt` inside the scratch dir (`git worktree add --detach` at a79a318 plus this build's two files, sha256 equal to the main checkout; removed after the mutant run). No `git stash`, no checkout switch, no other item's file touched.

## Changes made (file: what changed)
- scripts/check_pipeline.py: `added_report` docstring only (04 Files 1): "prints one `ADDED: ... not computed (...) (item 117)` line, exit 1:" became "prints one `ADDED: ... not computed (...) (item 117 or 121)` line, exit 1:". Not re-wrapped (the pin is whitespace-normalised and the repo has no line limit). No executable line changed.
- tests/test_pipeline_check.py (04 Files 2a-2d):
  - 2a: constant `A127` right after `U117` (03 step 2 text, word for word).
  - 2b: `test_added_docstrings` adds the `A127` assert and C1: `ast.parse` of scripts/check_pipeline.py (read by path from `REPO`), the top-level `added_report` FunctionDef, every `print(...)` call's first argument (JoinedStr parts or a plain Constant, str constants joined), `re.findall(r"\(item (\d+)\)$", text)`; asserts at least 8 matches and the set `{"117", "121"}`. Docstring = 04's text.
  - 2c: `test_added_real_path_args_pass_precheck` parametrize `["scripts", "tests", "a:b.txt"], ids=["scripts", "tests", "colon-inside"]`, body unchanged, docstring = 03 step 3 text.
  - 2d: new `test_added_pathspec_env_any_value_not_computed` (`zero`, `empty`) right after `test_added_pathspec_env_table_matches_tuple`, under `# Item 127: "any value" pin for the pathspec env loop (RI-012, A1 E-2).`; body and docstring = 03 step 4.

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
2
$ git diff --stat HEAD
 scripts/check_pipeline.py    |  2 +-
 tests/test_pipeline_check.py | 39 ++++++++++++++++++++++++++++++++++++---
 2 files changed, 37 insertions(+), 4 deletions(-)
$ git diff --stat HEAD -- ccbot/ config/ | wc -l
0
```

## Connectivity check
- [x] every new function/rule is used: `A127` is read by `test_added_docstrings`; the C1 walk runs in that test; the two new ids and `[colon-inside]` are collected by the full suite and the `test_added_` selection. The docstring text is the one A127 pins.
- [x] every input has a source, every output has a consumer: the C1 walk reads scripts/check_pipeline.py from `REPO` (conftest); the env test's value comes from its parametrize; each assert failure is a named test failure.
- [x] every branch ends in a defined result: an env variable set to `0` or `""` gives the named line and exit 1 (pinned); `a:b.txt` reaches the branch read (pinned); a stripped `__doc__` makes `None.split()` raise, so the test errors and never passes; an empty AST walk fails `len(items) >= 8`; a missing `added_report` fails `len(func) == 1`.
- [x] no leftover TODOs or unused files: added-lines grep below (exit 1, no hit); 0 new files.

Missing-data policy:
```
$ grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l
38
$ git diff -U0 HEAD -- scripts tests | grep -E "^\+" | grep -nE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)|: float = 0|TODO|FIXME"; echo "added-lines grep exit $?"
added-lines grep exit 1
```
All 38 ccbot/ hits are existing; ccbot/ is not changed, so 0 new or changed hits. No new dataclass field, no new numeric `>`/`<` test (the `len(items) >= 8` floor is on a list length, never NaN).

## Test output (pasted, not summarized)
### Step 1: pre-build selection (main checkout, HEAD c927330, before any edit)
```
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths" 2>&1 | tail -2
.                                                                        [100%]
73 passed, 648 deselected in 6.35s
```

### Step 2: measurements (main checkout, before the edit)
```
$ git ls-files | grep -c ":"
0
$ env | grep -c PATHSPECS
0
$ git ls-files -- ":(top)scripts" | wc -l   (unset)
7
$ GIT_LITERAL_PATHSPECS=0 git ls-files -- ":(top)scripts" | wc -l
7
$ GIT_LITERAL_PATHSPECS= git ls-files -- ":(top)scripts" | wc -l
7
$ GIT_LITERAL_PATHSPECS=1 git ls-files -- ":(top)scripts" | wc -l
0
git version 2.43.0
```
As 04 expects: n = 7 for unset, `=0` and `=` (empty), 0 for `=1`. So the step 4 docstring clause "which git itself reads as off" holds on the runner's git; no Deviation, 03 is not sent back. Tracked names with any `:`: 0. Runner env: 0 pathspec variables.

C1 feasibility (the print sites the new assert walks, measured on the build with the same AST walk):
```
[(2028, []), (2046, ['117']), (2050, ['117']), (2053, ['117']), (2065, ['117']), (2076, []), (2033, ['117']), (2037, ['121']), (2041, ['121']), (2058, ['117']), (2061, ['117']), (2071, []), (2078, [])]
matched 9 set ['117', '121']
```
9 of 13 `print` calls end in `(item N)`, the set is {117, 121}: matches I1's count of 9 (8 guards plus L2065 "0 open branches"). L2028 is `print(ADDED_USAGE, ...)` (a Name, no text) and L2071/2076/2078 are the ref lines, as 04 Extra research 2 says.

### Step 3: after the build
```
$ git diff -U0 HEAD -- scripts/check_pipeline.py | grep -E '^[-+][^-+]'
-    no git run. Each guard that can't be met prints one `ADDED: ... not computed (...) (item 117)` line, exit 1:
+    no git run. Each guard that can't be met prints one `ADDED: ... not computed (...) (item 117 or 121)` line, exit 1:
$ grep -c "(item 117)\` line" scripts/check_pipeline.py
0
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py::test_git_call_census 2>&1 | tail -1
1 passed in 0.12s
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider tests/test_pipeline_check.py -k "docstrings or real_path or any_value" -v
tests/test_pipeline_check.py::test_added_docstrings PASSED               [ 16%]
tests/test_pipeline_check.py::test_added_pathspec_env_any_value_not_computed[zero] PASSED [ 33%]
tests/test_pipeline_check.py::test_added_pathspec_env_any_value_not_computed[empty] PASSED [ 50%]
tests/test_pipeline_check.py::test_added_real_path_args_pass_precheck[scripts] PASSED [ 66%]
tests/test_pipeline_check.py::test_added_real_path_args_pass_precheck[tests] PASSED [ 83%]
tests/test_pipeline_check.py::test_added_real_path_args_pass_precheck[colon-inside] PASSED [100%]
====================== 6 passed, 718 deselected in 0.90s =======================
```
`git diff --stat HEAD` (above) names only the 2 files; the scripts hunk is the docstring line only. Census passes unchanged (0 new `_git`/`_git_ok` sites). `[scripts]` and `[tests]` keep their names. The unmutated `[empty]` pass is the measured proof that `monkeypatch.setenv(var, "")` leaves the name in `os.environ` (04 Extra research 4).

### Step 4: full suite and py_compile (main checkout, build applied)
```
$ python3 -m pytest -q 2>&1 | tail -15
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0

tests/test_pipeline_check.py:245: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1289 passed, 1 skipped in 132.91s (0:02:12)
```
Suite: 1 failed, 1289 passed, 1 skipped in 132.91s (0:02:12)

The one failure is `test_repo_pipeline_has_no_skipped_items`: `python3 scripts/check_pipeline.py` exits 1, and its only failing lines are `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122`. 122 was sent back by I3 and its 06 is committed, so this is expected under item 071, not a defect of this build. The other non-complete lines are `in progress` for 124-130 (127 itself: `next 05`) and the standing `RULE NOT SEEN: 083`, `LOG TIME`/`LOG BATCH` not-checked notes.
```
$ python3 scripts/check_pipeline.py > cp_build.txt; echo "exit $?"
exit 1
$ grep -n "I3 FAIL" cp_build.txt
122:122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
139:I3 FAIL: 122
$ python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py
py_compile exit 0
```

### Step 5: mutant table (scratch worktree `wt`, same selection)
Runner: `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/mut.py`, run as `python3 -I mut.py <wt> /home/claude/cover-calls <pyc dir>`. Before any row it checks sha256 of both build files in `wt` against the main checkout (RI-016). BASE is the unmutated build and must exit 0 with no failure, or the runner stops. Each mutant asserts its replaced text occurs exactly once, runs `--collect-only` and then `python3 -m pytest -q -p no:cacheprovider -rf tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths"` with `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` (mkdtemp) per run, and prints the `True <pyc dir>` env line (RI-015). It asserts the collected ids equal BASE's, counts a kill only for ids that pass in BASE, compares the kills with the plan's set, restores the file and re-checks sha256. A first attempt had two runner bugs: a doubled `-q` on `--collect-only` printed no ids, so BASE showed `collected 0` and MDOC (which did fail `test_added_docstrings`, `1 failed, 75 passed`) was scored DEVIATION because no BASE id existed to count it against; then the MNEW anchor matched 3 sites and the runner stopped on its count assert. I fixed the runner, not the build, and re-ran every row. Whole output of the run:
```
files: worktree = main checkout build for scripts/check_pipeline.py, tests/test_pipeline_check.py
== BASE (unmutated build)
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/BASE-tl3rn9fs
  exit 0; collected 76; 76 passed, 648 deselected in 8.53s
== MDOC (scripts/check_pipeline.py): docstring back to (item 117)` line
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/MDOC-dpvch6dn
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.28s
    FAILED test_added_docstrings
  OK; restored: True
== MNEW (scripts/check_pipeline.py): new guard printing (item 130) before the branch read
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/MNEW-i8j1nx5z
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.47s
    FAILED test_added_docstrings
  OK; restored: True
== I-colon-anywhere (scripts/check_pipeline.py): p.startswith(":") -> ":" in p
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/I-colon-anywhere-zb657id3
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 10.44s
    FAILED test_added_real_path_args_pass_precheck[colon-inside]
  OK; restored: True
== colon-p1 (scripts/check_pipeline.py): add or ":" in p[1:]
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/colon-p1-_gx6p2en
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.53s
    FAILED test_added_real_path_args_pass_precheck[colon-inside]
  OK; restored: True
== A-truthy (scripts/check_pipeline.py): env test -> get(var) not in (None, "", "0")
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/A-truthy-gamiqw92
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 8.77s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
  OK; restored: True
== A-nonempty (scripts/check_pipeline.py): env test -> os.environ.get(var)
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/A-nonempty-9nu0dynf
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.44s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
  OK; restored: True
== A-notzero (scripts/check_pipeline.py): env test -> get(var) not in (None, "0")
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/A-notzero-7xmr5liv
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 9.06s
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
  OK; restored: True
== A-gitbool (scripts/check_pipeline.py): env test -> git true words only
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/A-gitbool-vrt_z2sj
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 10.01s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
  OK; restored: True
== MG-colon (scripts/check_pipeline.py): drop p.startswith(":") or
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/MG-colon-2g6w1f1h
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 9.32s
    FAILED test_added_glob_or_magic_path_not_computed[exclude]
    FAILED test_added_glob_or_magic_path_not_computed[top]
  OK; restored: True
== MG-dir (scripts/check_pipeline.py): add or "." not in p
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/MG-dir-blpeyus3
  exit 1; collected 76 (= BASE); 4 failed, 72 passed, 648 deselected in 9.26s
    FAILED test_added_directory_path_counts
    FAILED test_added_empty_or_outside_path_not_computed[empty]
    FAILED test_added_real_path_args_pass_precheck[scripts]
    FAILED test_added_real_path_args_pass_precheck[tests]
  OK; restored: True
== MP-icase (scripts/check_pipeline.py): drop GIT_ICASE_PATHSPECS from _PATHSPEC_ENV
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-127-r1-1h8c93xs/pyc/MP-icase-ya2vzz0u
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 9.41s
    FAILED test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]
    FAILED test_added_pathspec_env_table_matches_tuple
  OK; restored: True
ROWS 11 OK 11 DEVIATION 0
runner exit 0
```
Mutant rows: 11

| Mutant | Edit (scripts/check_pipeline.py) | Expected (04) | Failed vs BASE | Result |
|---|---|---|---|---|
| MDOC | docstring back to "(item 117)` line" | `test_added_docstrings` | `test_added_docstrings` | killed |
| MNEW | new guard `if paths == ["\0"]:` printing `(item 130)`, return 1, before the branch read | `test_added_docstrings` | `test_added_docstrings` | killed |
| I-colon-anywhere | `p.startswith(":")` to `":" in p` | `[colon-inside]` | `[colon-inside]` | killed |
| colon-p1 | `or ":" in p[1:]` added | `[colon-inside]` | `[colon-inside]` | killed |
| A-truthy | env test to `os.environ.get(var) not in (None, "", "0")` | `[zero]`, `[empty]` | `[zero]`, `[empty]` | killed |
| A-nonempty | env test to `os.environ.get(var)` | `[empty]` | `[empty]` | killed |
| A-notzero | env test to `os.environ.get(var) not in (None, "0")` | `[zero]` | `[zero]` | killed |
| A-gitbool | env test to `(os.environ.get(var) or "").lower() in ("1", "true", "yes", "on")` | `[zero]`, `[empty]` | `[zero]`, `[empty]` | killed |
| MG-colon | `p.startswith(":") or ` dropped | glob_or_magic `[top]`, `[exclude]` | `[top]`, `[exclude]` | killed |
| MG-dir | `or "." not in p` added | `test_added_directory_path_counts`, `[scripts]`, `[tests]`, `empty_or_outside[empty]` (121/05) | same 4 | killed |
| MP-icase | `GIT_ICASE_PATHSPECS` dropped from `_PATHSPEC_ENV` | `env_not_computed[GIT_ICASE_PATHSPECS]`, table test | same 2 | killed |

All 11 rows are killed and each failing set equals 04's set; there are no survivors. BASE collected 76 = the step 1 count 73 + 3 (both from pytest's lines), and every row collected the same 76 ids. A1's E-1 survivor (I-colon-anywhere) and E-2 survivor (A-truthy) are now killed by named tests. `[colon-inside]` survives MG-dir as expected (`a:b.txt` has a `.`). MG-dir's 4th id `empty_or_outside[empty]` is 121's recorded extra kill (121/05), not new; 04 lists MG-dir under "121's ... re-run" without restating its ids.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: scripts/check_pipeline.py, tests/test_pipeline_check.py; no ccbot/realtest.py or TRIGGER file)

## Deviations from plan
- None in the build. The edits are the plan's text word for word.
- `A127` sits right after `U117` (04 2a allowed either place).
- The C1 walk asserts `len(func) == 1` before walking, so a renamed or duplicated `added_report` fails instead of crashing on `[0]`. This is a guard, not a change in behaviour.
- HEAD moved 5a6bf6a, c927330 to dc2e41e during the build (other items' R3/I1 steps, work/ and logs/ only). Not caused by 127.
- The mutant runner was fixed once before its scored run (see Step 5); the build files did not change between runs (sha256 check).

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113). This item changes no RULE_PATH file (scripts/check_pipeline.py docstring only, and a test file).

## Recurring issues checked (item 013)
Read logs/recurring-issues.md first. Checked every ESCALATED/OPEN entry (RI-001, RI-014, RI-016) and the GUARDED entries this item touches.
RI-001: ESCALATED, unchanged (the docstring's "117 or 121" count is now pinned by C1, measured 9 of 9; the colon and env filters measured above)
RI-002: GUARDED, held (no value defaulted; `0`/`""` fail closed with a named line; a stripped docstring errors the test)
RI-004: GUARDED, held (each mutant's failure set re-derived from L2036/L2040 and matched in the run)
RI-005: GUARDED, held (03 Self-check rows 3-6 and 8 re-run: 73 + 3 = 76 collected)
RI-006: GUARDED, held (counts from pytest lines, `grep -c` and the runner's `ROWS 11`; no typed totals)
RI-008: GUARDED, held (`python3.11 -m py_compile` exit 0)
RI-009: GUARDED, held (own mkdtemp dir, worktree inside it, no git stash, no other item's file touched)
RI-010: GUARDED, held (every new text has a pin and a killed mutant: MDOC, MNEW)
RI-012: GUARDED, held (colon-inside is the embedded-pattern negative for the pre-check)
RI-014: OPEN, unchanged (new ids stub git; C1 reads a file; no new git call, census unchanged)
RI-015: GUARDED, held (`True <pyc dir>` env line pasted for BASE and all 11 mutants)
RI-016: OPEN, unchanged (this runner checks sha256 against the build, a BASE row with exit 0 and the same collected ids per row; the shared runner is item 124)
RI-003, RI-007, RI-011, RI-013: checked, not touched.
