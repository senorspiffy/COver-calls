# 06 Verification - 124
Verdict: FAIL (round 1)
Sent back to: I1 I2
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra

Worktrees inside it (all `git worktree add --detach`): `wt` at 85cec31 (suite, my mutant runs A and B), `wtp` at 85cec31 plus one detached scratch commit f1bc004 (the u3/u8 probe test, on no branch), `wtc` at 799332b plus one detached scratch commit d31539f (the commit-order probe, on no branch). Pyc dir `pyc-mwr_o3ym` (mkdtemp, prefix `pyc-`). Runner dirs under `runs/`. I read I2's dir i2-124-r1-hcungi8u read-only (rows/A.json and B.json, copied into my `rows/` and re-checked: every anchor occurs once in its file at ab4effa). Nothing ran in the main checkout except check_handoff, check_pipeline (status, `--log`) and commit_step. No `git stash`. No history rewrite attempted.

## I1 audit (plan vs research)
04 follows 03 closely: Files 1-9 map to 03 steps 1-6, C1-C10 each give their reason (C1 122 loop limit, C5 template adjacency, C10 stricter fixture edits), and the Coverage table maps every R1-R12 / B1-B6 / Q1-Q4 part to a case. No unsourced addition found in the runner or check design. Three problems:

**F-1 (I1, blocking): the plan's commit order breaks an existing rule and writes that break into three agent files.** 03 Q2 says "I2 commits the build first, as 120 r2 did (120/06 L141)", and 04 copies it as Order step (5) "Commit the build", Mutants "Commit the build.", and MB_AGENT "Commit the build, then run mutants ...". It conflicts with run-item.md: "I2 commits each code change together with its 05 change" and "`check_pipeline.py` must not print an `UNTRACKED CHANGE:` entry". I1's fit check is where that conflict should have been caught, and it was not. The 120 precedent does not support the order as written: 120's code went in 4ed3a6e *together with* work/120/05 (r1). r2 then ran mutants on code that was already committed, so its commit was never a code-only commit. The result: ab4effa (code only) gives `UNTRACKED CHANGE: ab4effa ...` (my check_pipeline run below, and the failing repo test in my suite run). Because MB_AGENT is now in i2-builder.md, i3-verifier.md and a1-auditor.md, every later item that follows it will produce the same entry. I tested the fix in scratch (`wtc`): I cherry-picked ab4effa's tree onto 799332b together with a stub `work/124/05-build-report.md` in one commit (d31539f), and `check_pipeline.py` there prints `UNTRACKED CHANGE: none` and `124: in progress (FULL: next 06)`. So "commit the build together with a first 05, then run mutants at that sha" meets both 03 Q2 (strict `--ref`) and the 053 rule. Required: 04 corrects Order (5), the Mutants paragraph and MB_AGENT (and its `test_mutant_base_agent_texts` pin) to that wording, noting it as a C-correction to 03 Q2, and states what the 05 in the build commit must hold (at least the file, so `_open_at` and STEP_FILE see a step file of 124).

**F-2 (I1): u8's planned kill case cannot kill it.** 04 maps u8 (`got != f"True {prefix}"` -> `got not in ...`) to case (m), whose value is `False None`, which is not a substring. Measured: u8 SURVIVED in 05 and in my run A. This is not cosmetic. With u8, an empty env line (the child printed nothing, for example a crashed child) or a truncated `True` passes the RI-015 env check: a missing value read as a pass (RI-002 shape), and a text compare with no negative where the expected text contains the value (RI-012 rule in i3 step 3: no negative test means FAIL). A kill exists: my probe `test_p8_env_line_part_of_expected_is_error[empty|true-only]` (below) passes on the build and is KILLED by u8 (run P). Required: a planned case (m2) with `_env_line` returning `''` and `'True'` that expects `ENV ERROR (got '<v>')` and exit 2, mapped to u8. The same shape exists in the row env check (`if got != f"True {prefix}":` at the row, mutants.py L438). Plan a row-side twin (a row whose env line is `''` gives `ERROR (ENV ERROR (got ''))`) and a mutant for it.

**F-3 (I1, with I2's u3 claim): u3 is not equivalent; the plan's kill case (b) cannot kill it.** 04 maps u3 (BASE `rc != 0 or` dropped) to (b), which has 1 failed, so the remaining `failed != 0` still fires. 05 Deviation 3 calls u3 an EQUIVALENT candidate ("pytest exits 1 only when a test failed or errored"). That is refuted by measurement. Real pytest 1-file projects in `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/rc1`: (i) a conftest `pytest_sessionfinish` that sets `session.exitstatus = 1` gives `rc=1` with junit `errors="0" failures="0" tests="1"`. (ii) A test calling `pytest.exit('stop', returncode=1)` gives `rc=1`, junit `errors="0" failures="0"`, and the run stops early. With u3, the runner then prints `BASE exit 0 | ... ` for a BASE that exited 1 and did not run the whole selection. That is the 122 shape this item guards (RI-016: an aborted pass). My probe `test_p3_base_exit_1_with_0_failed_is_error` (fixture file with `pytest.exit(..., returncode=1)` between two passing tests) passes on the build and is KILLED by u3 (run P). Required: a planned case (b2) of that shape mapped to u3, and the EQUIVALENT text removed from 05.

## I2 audit (build vs plan)
I checked the build line by line against 04 Files 1-9 for the parts I could pin: the rule text (`git show ab4effa -- .claude templates`) is the plan's MB_AGENT, MB_SENTENCE and placeholder, in the planned places (after 122's sentence; `Mutant base:` placeholder directly above `Mutant rows:`). The runner's output lines, `_base_verdict` / `_row_verdict` order, `pytest_cmd` flags and `_child_env` match 04 Files 1. check_pipeline's `MUTANT_BASE_FROM = 131` and the 124 block after the 122 block match Files 3. The file count is 9 (`git show --stat ab4effa`: 2 new, 7 changed), as planned. `git diff --stat ab4effa 85cec31 -- . ':!work' ':!logs'` is empty, so 85cec31 has the same code as ab4effa. Connectivity re-checked: every mutants.py function is reached from `main`/`_run_all`; `mutant_base_problems` is called from `incomplete()`; the runner's BASE/ROWS lines are read by the check (`test_s_contract_with_check_pipeline` passes). Grep reasons in 05: ccbot/ unchanged (38 hits, none new). I accept them. Deviations 4-7 are measured and reasoned. I accept them (u23 killed by (r) in my run too).

I2 items for the next round:
- **F-4 (I2):** 05 Deviation 3's EQUIVALENT reasoning for u3 is wrong (F-3). Replace it with the measured kill once (b2) is built.
- **F-5 (I2):** rebuild per the corrected 04: MB_AGENT wording in i2/i3/a1 and its pin, cases (m2), its row twin and (b2), and re-run mutants with the build committed **together with** a first 05 (F-1), so the new build commit has no UNTRACKED CHANGE entry.
- Note (no change asked): 05 Deviation 1 reports that I2 tried `git update-ref HEAD 799332b ab4effa` in the shared checkout and the permission system refused it. Had it run after 9c4e3a6 (130 I3, 01:31), it would have dropped another item's commits. Without its old value guard (`ab4effa`) it would have dropped them in any case. Nothing was rewritten.

**The leftover `UNTRACKED CHANGE: ab4effa` entry is the person's decision.** ab4effa is in branch history, and a history rewrite is not allowed (refused). Clearing it needs either a recorded exception in check_pipeline (a rule-file change that needs the person's OK) or a rewrite before the PR that the person approves. A corrected round 2 can stop new entries, but it cannot remove this one. I did not try either.

## Tests re-run (output)
Full suite in `wt` at 85cec31 (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/pyc-mwr_o3ym python3 -m pytest -q -p no:cacheprovider`):
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1472 passed, 1 skipped in 270.47s (0:04:30)
```
The same counts as 05's `Suite:` line. The one failure lists `I3 FAIL: 122, 126` and `LOOP LIMIT: 122`, which are expected (other items), and `UNTRACKED CHANGE: ab4effa ...`, which is F-1.
Python >= 3.10: `tests/test_safety.py -k oldest` -> `1 passed, 8 deselected` (not skipped).

check_handoff (from the repo root):
```
$ python3 scripts/check_handoff.py 124
sources count (unique URLs in 01-research.md): 15
fact-check rows: 88
totals line: 88 rows -> 72 as-is, 15 fixed, 1 removed
PASS
(exit 0)
```

Env line (my pyc dir; the runner makes its own pyc dir per run, shown on its ENV lines):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/pyc-mwr_o3ym python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/pyc-mwr_o3ym
```

My run A (rows u1-u10, u23-u29, the 05 rows re-checked against ab4effa), from `wt`. Verdicts and FAILED ids are identical to 05's run A, line for line (only the ENV prefix paths differ):
Mutant base: 56 ids at ab4effa2e77b
Mutant rows: 17

| Id | Mutation (scripts/mutants.py) | My verdict | Judged |
|---|---|---|---|
| u1 | R3 hash compare -> if True | KILLED (d, e) | ok |
| u2 | --untracked-files=all dropped | KILLED (f) | ok |
| u3 | BASE rc != 0 dropped | SURVIVED | F-3: killable, test missing |
| u4 | passed < 1 -> if False | KILLED (c2) | ok |
| u5 | id-set compare -> if False | KILLED (g) | ok |
| u6 | any failed id kills | KILLED (h) | ok |
| u7 | rc not in (0, 1) -> if False | KILLED (i) | ok |
| u8 | env == -> in | SURVIVED | F-2: killable, test missing |
| u9 | restore re-hash -> if False | KILLED (l) | ok |
| u10 | PYTEST_ADDOPTS kept | KILLED (m) | ok |
| u23 | -p no:cacheprovider dropped | KILLED (r) | ok (05 Dev 4) |
| u24 | --porcelain dropped | KILLED (21 ids) | ok |
| u25 | --rootdir dropped | KILLED (r) | ok |
| u26 | row error count -> if False | KILLED (p) | ok |
| u27 | -rfE dropped | KILLED (r) | ok |
| u28 | status re-run after restore removed | KILLED (w) | ok |
| u29 | one pyc prefix for every run | KILLED (m) | ok |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref ab4effa2e77be221c66ca876605a6ca3b6e8011f --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/rows/A.json --paths tests/test_mutants.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs
REF ab4effa2e77be221c66ca876605a6ca3b6e8011f = ab4effa2e77be221c66ca876605a6ca3b6e8011f
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ab4effa2e77b:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == ab4effa2e77b:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == ab4effa2e77b:tests/conftest.py
FILE tests/test_mutants.py sha256 9d2b0239a4c160aa944def4f6c83a7e4b4b994a404e4c58c3c705e08651f40ef == ab4effa2e77b:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-base-qko3qypo
BASE exit 0 | 56 ids | ab4effa2e77b | 56 passed, 0 skipped
u1 KILLED | 2 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-0-g12ei_5n
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u2 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-1-2qlgotsx
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u3 SURVIVED | 0 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-2-lpopk1dn
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u4 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-3-jywpndl2
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u5 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-4-4t3p3ghp
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u6 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-5-3p40qkac
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u7 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-6-_u9fzc_f
    FAILED tests.test_mutants::test_i_p_row_errors[i]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u8 SURVIVED | 0 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-7-6c7kirwr
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u9 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-8-bxv4dwz2
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u10 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-9-m3b2i86a
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u23 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-10-q385zi6q
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u24 KILLED | 21 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-11-jyyicovy
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u25 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-12-bsi192ux
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u26 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-13-4xg9rjy8
    FAILED tests.test_mutants::test_i_p_row_errors[p]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u27 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-14-z6u9qohk
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u28 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-15-2lmnvgjq
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u29 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpn2kj7uvz/pyc-16-e3kzj8xi
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 17
(exit 0)
```

My run B (rows u11-u22). Verdicts and FAILED ids are identical to 05's run B:
Mutant base: 38 ids at ab4effa2e77b
Mutant rows: 12

| Id | Mutation (scripts/check_pipeline.py) | My verdict |
|---|---|---|
| u11 | BASE_LINE .fullmatch -> .search | KILLED (b9) |
| u12 | cutoff >= -> > | KILLED (boundary FROM) |
| u13 | B1 marker without out-state test | KILLED (b17) |
| u14 | B3 k_r >= 1 dropped | KILLED (b11) |
| u15 | B4 k_r == 0 dropped | KILLED (10 ids) |
| u16 | B4 k_b >= 1 dropped | KILLED (7 ids) |
| u17 | B5 nb >= 1 dropped | KILLED (7 ids) |
| u18 | B5 b >= 1 dropped | KILLED (7 ids) |
| u19 | B5 .strip() dropped | KILLED (b16) |
| u20 | B6 compares n only | KILLED (b6) |
| u21 | B6 compares sha only | KILLED (b5) |
| u22 | B1 early return removed | KILLED (b19, b3) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref ab4effa2e77be221c66ca876605a6ca3b6e8011f --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/rows/B.json --paths tests/test_pipeline_check.py -k mutant_base --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs
REF ab4effa2e77be221c66ca876605a6ca3b6e8011f = ab4effa2e77be221c66ca876605a6ca3b6e8011f
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ab4effa2e77b:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == ab4effa2e77b:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == ab4effa2e77b:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 2c50db0b745a8db81bcaa5700c7d7a6f754e4044becb5ffde485910ac51d065f == ab4effa2e77b:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k mutant_base
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-base-jtddrzkg
BASE exit 0 | 38 ids | ab4effa2e77b | 38 passed, 0 skipped
u11 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-0-epsyfugc
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u12 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-1-dqfcf2r9
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u13 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-2-cic_sier
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b17]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u14 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-3-9okpy6ee
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b11]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u15 KILLED | 10 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-4-oibkt05x
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b7]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b8]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u16 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-5-pdjifgs7
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b14]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u17 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-6-vq95tle_
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u18 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-7-jch5jd_k
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b12]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u19 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-8-clugq435
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u20 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-9-g1imo02u
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u21 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-10-ycmxfrxv
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u22 KILLED | 2 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmpw73u6raf/pyc-11-s85qetfn
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b19]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b3]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 12
(exit 0)
```

My run P (probe: u3 and u8 on the scratch commit f1bc004 = 85cec31 + `tests/test_i3_probe.py` only, so the runner checks that file's hash too). It shows that both survivors are killable with a small test. It is not a build commit:
Mutant base: 3 ids at f1bc004af8aa
Mutant rows: 2

| Id | Mutation (scripts/mutants.py) | Probe verdict |
|---|---|---|
| u3 | BASE rc != 0 dropped | KILLED (p3) |
| u8 | env == -> in | KILLED (p8 empty, true-only) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref f1bc004af8aa6b5a92e63ae13786e6203b41a5fa --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/rows/P.json --paths tests/test_i3_probe.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs
REF f1bc004af8aa6b5a92e63ae13786e6203b41a5fa = f1bc004af8aa6b5a92e63ae13786e6203b41a5fa
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f1bc004af8aa:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == f1bc004af8aa:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == f1bc004af8aa:tests/conftest.py
FILE tests/test_i3_probe.py sha256 66f3a8b2610c01afb63a2a4a42c0e0e2c51b3a4f79c3dfdc4847ae2e87b7d695 == f1bc004af8aa:tests/test_i3_probe.py
CLEAN 0 lines
SELECT tests/test_i3_probe.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmp6db5fusi/pyc-base-x3s9tm9v
BASE exit 0 | 3 ids | f1bc004af8aa | 3 passed, 0 skipped
u3 KILLED | 1 failed of 3 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmp6db5fusi/pyc-0-j9os0bcz
    FAILED tests.test_i3_probe::test_p3_base_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u8 KILLED | 2 failed of 3 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/runs/tmp6db5fusi/pyc-1-ab6ochzz
    FAILED tests.test_i3_probe::test_p8_env_line_part_of_expected_is_error[empty]
    FAILED tests.test_i3_probe::test_p8_env_line_part_of_expected_is_error[true-only]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 2
(exit 0)
```
The probe file (`/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra/wtp/tests/test_i3_probe.py`; on the build unmutated: `3 passed in 1.54s`):
```python
"""I3 124 r1 probes (scratch only): kill cases for u3 and u8."""
import pytest

import test_mutants as tm


@pytest.mark.parametrize("got", ["", "True"], ids=["empty", "true-only"])
def test_p8_env_line_part_of_expected_is_error(tmp_path, capsys, monkeypatch, got):
    root = tm._fixture(tmp_path)
    monkeypatch.setattr(tm.mutants, "_env_line", lambda env, wt, timeout: got)
    code, lines = tm._main(root, tmp_path, capsys, [tm._row("k1", "return 1", "return 2")])
    assert code == 2
    assert lines[-1] == f"ENV ERROR (got '{got}')", lines


def test_p3_base_exit_1_with_0_failed_is_error(tmp_path, capsys, monkeypatch):
    monkeypatch.setitem(tm.FILES, "tests/test_exit.py",
                        "import pytest\n\n\ndef test_ok():\n    assert True\n\n\n"
                        "def test_zz():\n    pytest.exit('stop', returncode=1)\n\n\ndef test_zzz():\n    assert True\n")
    root = tm._fixture(tmp_path)
    code, lines = tm._main(root, tmp_path, capsys, [tm._row("k1", "return 1", "return 2")],
                           paths=("tests/test_exit.py",))
    assert code == 2, lines
    assert any(l.startswith("BASE ERROR (exit 1, 0 failed") for l in lines), lines
    assert not any(l.startswith("BASE exit 0") for l in lines), lines
```

BUG guardrail (step 3): the guardrail for RI-016 is in place for the two recorded near misses. The 120 shape (a stale unmutated test file) gives `STALE:`, exit 2: case (d), and u1 is KILLED by (d, e). The 122 shape (a red id in the selection) gives `BASE ERROR`, exit 2: case (b). Both pass in my suite. The 122 shape where the pass *stops early with exit 1 and no failed id* is the hole u3 leaves open (F-3). RI-002 restore-a-default: no default was removed. The analogue is u8 (an empty env value read as a pass, F-2), which survives.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 799332b ab4effa`: .claude/agents/a1-auditor.md, i2-builder.md, i3-verifier.md, scripts/check_pipeline.py, scripts/mutants.py, templates/build-report.md, templates/verification.md, tests/test_mutants.py, tests/test_pipeline_check.py; no TRIGGER file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001 (ESCALATED: `MUTANT_BASE_FROM = 131` floor re-checked, `ls -d work/13*` -> only work/130; fixture counts 56/38 measured by my runs), RI-014 (OPEN: no new git path in the check; `git rev-parse --is-shallow-repository` false), RI-016 (OPEN, this item: guardrail holds for the 120 and 122 shapes; hole F-3 (u3) and F-2 (u8)), RI-002 (u8 empty value passes: F-2), RI-012 (env compare with no part-of-text negative: F-2; BASE_LINE fullmatch b9 negative present, u11 KILLED), RI-015 (env lines `True <pyc>` on every runner run and my own line pasted), RI-006 (all `Mutant rows:`/`Mutant base:` values copied from my fenced ROWS/BASE lines), RI-007 (F-1: code commit with no step file -> UNTRACKED CHANGE; repeat risk via MB_AGENT), RI-008 (oldest-Python test passed), RI-009 (own mkdtemp dir, worktrees inside it, no stash), RI-010 (I1 fit check missed the run-item conflict, F-1), RI-003, RI-004, RI-005, RI-011, RI-013 (not touched)

## Pipeline line (step 2)
check_pipeline line: `124: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`

Run after this file and the `--log` line (`02:11 | I3 | 124 | FAIL | sent to audit: no`) were written; exit 1. Other lines then: `I3 FAIL: 122, 124`, `INCOMPLETE: none`, `LOG TIME: none (...)`, `LOG BATCH: none (...)`, `STASH: none`, `UNTRACKED CHANGE: ab4effa ...` (F-1).

## Sent back / sent to Audit
FAIL, round 1. Sent back to I1 (F-1, F-2, F-3: correct 04's commit order and MB_AGENT wording, add kill cases (m2) plus its row twin and (b2)), then I2 (F-4, F-5: rebuild to the corrected plan, commit the build together with a first 05, re-run mutants). No 07 written. The existing `UNTRACKED CHANGE: ab4effa` entry stays until the person decides (exception or approved rewrite).
