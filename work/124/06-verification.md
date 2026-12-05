# 06 Verification - 124
Verdict: PASS (round 2; earlier rounds: FAIL r1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r1-usiylpra
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq

Round 1 (dir i3-124-r1-usiylpra): worktrees inside it (all `git worktree add --detach`): `wt` at 85cec31 (suite, my mutant runs A and B), `wtp` at 85cec31 plus one detached scratch commit f1bc004 (the u3/u8 probe test, on no branch), `wtc` at 799332b plus one detached scratch commit d31539f (the commit-order probe, on no branch). Pyc dir `pyc-mwr_o3ym` (mkdtemp, prefix `pyc-`). Runner dirs under `runs/`. I read I2's dir i2-124-r1-hcungi8u read-only (rows/A.json and B.json, copied into my `rows/` and re-checked: every anchor occurs once in its file at ab4effa). Nothing ran in the main checkout except check_handoff, check_pipeline (status, `--log`) and commit_step. No `git stash`. No history rewrite attempted.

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

## Tests re-run (round 2)
Round 2 checks I1 r2 (04 `## Round 2`, 089fbb3) and I2 r2 (build 8634ca6, results feb0925) against round 1's F-1 to F-5. Scratch dir `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq` (new, mkdtemp prefix `i3-124-r2-`). Worktrees inside it (both `git worktree add --detach` at 8634ca6): `wt` (suite; the runner script copy I ran, byte-equal to the commit's, as its own `FILE scripts/mutants.py` line shows) and `wtp` (one untracked probe file `tests/test_i3_probe_r2.py`, never committed; R2-a probe). Pyc dir `pyc-j9mvqui1` (mkdtemp, prefix `pyc-`). Runner `--scratch` is `runs/` there (empty after the runs; `git worktree list | grep -c i3-124-r2` = 2, my two). Rows: `rows/A.json` and `rows/B.json` copied read-only from I2's i2-124-r2-f0c0pqw1/rows (every anchor counted once in its file at 8634ca6 before the runs), `rows/C.json` my own 4 probe rows. In the main checkout I ran only check_handoff, check_pipeline (status, `--log`) and commit_step. No `git stash`. HEAD moved during my round to 4d9976b (125 r2, another item); `git diff --stat 8634ca6 HEAD` touches no file of this item (only logs, work/124/05, work/125, tests/test_conjuncts.py).

### I1 audit, round 2 (04 `## Round 2`)
04 r2 answers each F with a planned, sourced change and adds nothing unsourced. R2-1 (F-1) replaces 03 Q2's "commit the build first" with C12, "commit the build together with a first 05 change in one commit, then run mutants at that sha", cites run-item L19 and the UNTRACKED CHANGE rule, and sharpens my round 1 wording ("at least the file") to "05 must be changed by that commit" (R2 research 3, correct: 05 already existed, and the 053 rule reads the commit's diff). The new MB_AGENT sentence names the commit, not who commits, so it fits I3/A1; the pin adds `MB_AGENT_OLD` with count 0. R2-2 (F-2) plans (m2) and the row twin (m2r) plus u30, R2-3 (F-3) plans (b2) in two shapes (exit, hook), and adds (b2r) plus u31 for a row branch (`ERROR (exit 1 with 0 failed)`) that round 1 mapped to (h), which never reaches it: a real edge case that I1 found, not me. The pytest sources (wrap_session, `pytest.exit` returncode) back the two rc-1 shapes. The R2 rule trace maps every F to a plan line. The fit-check miss is recorded in the round 1 fit paragraph. No problem found.

### I2 audit, round 2 (8634ca6 vs 04 R2)
`git diff --stat 8634ca6^ 8634ca6` lists the 5 planned files plus work/124/05-build-report.md, in one commit (F-1, C12 met): the three agent files change only the one MB_AGENT sentence (word diff: "Commit the build, then run" -> the R2-1 sentence, `<build sha>` -> `<that sha>`), each file now holds it once (`grep -c` 1 in i2, i3, a1; 0 in the others); tests/test_pipeline_check.py sets `MB_AGENT` to that text and adds `MB_AGENT_OLD` with the count-0 assert; tests/test_mutants.py adds (b2) exit/hook, (b2r), (m2) empty/true-only and (m2r) empty/true-only, each extra fixture file through `monkeypatch.setitem(FILES, ...)` in its own test. scripts/mutants.py, check_pipeline.py and templates are unchanged (`git diff --stat 8634ca6^ 8634ca6 -- scripts templates` empty), as planned. Connectivity: the 7 new ids are collected in my BASE (63 = 56 + 7), and each is the kill of its planned row in my run A.

Real repo, F-1: my check_pipeline run (main checkout, HEAD 4d9976b) lists `UNTRACKED CHANGE: ab4effa ...` only; 8634ca6 is not listed, and the suite at 8634ca6 (below) lists the same single entry. So round 2 added no new entry. ab4effa's entry is unchanged and is the person's decision (no new entry; not a FAIL reason, as agreed).

Deviations R2-a to R2-e, judged:
- R2-b (b2r head is 3 files, since the only row is on tests/conftest.py), R2-c (`### Round 2 build` inside a `##` read section, so ROUND_BUILD_HEADING gives no INCOMPLETE entry; check_pipeline confirms), R2-d (HEAD moved, other item) and R2-e (ab4effa left) are measured and correct. Accepted.
- R2-a (`read_junit` counts a nameless `<testcase>` as a passed id `('', '')`): **follow-up, not a blocker for 124.** In the (b2) exit shape the nameless element only changes the count in an error line (`2 passed`), and BASE is still refused on rc 1. I measured the shape where it matters: probe `test_r2a_base_exit_0_aborted` (`wtp`, a fixture test calling `pytest.exit('stop', returncode=0)` between two passing tests) gives, unmutated, `BASE exit 0 | 2 ids | ... | 2 passed, 0 skipped`, then `k1 SURVIVED`, `ROWS 1`, exit 0. test_zzz never ran and one of the "2 passed" is the nameless element. So an aborted pass with exit 0 is read as a good BASE (RI-016 / RI-002 shape). Why not a blocker: it needs a test that calls `pytest.exit(..., returncode=0)` explicitly (`git grep -n "pytest.exit" -- tests/` lists only (b2)'s returncode=1 fixture; `pytest.exit` with no returncode exits 2, `sys.exit(0)` in a test is a failed test, `os._exit(0)` writes no junit and gives `no junit result`), so no tracked test can produce it. It is outside 04's mapped shapes, and the fix belongs in `read_junit` (scripts/probe_guardrails.py, shared with probe_guardrails; not a file of this item). Recommended new item (A1): `read_junit` refuses a `<testcase>` with no name or classname (named JunitError), pinned by the probe shape above giving `BASE ERROR`, and the same for rows.

05 Deviation 3's u3 EQUIVALENT reasoning is withdrawn and points to the measured (b2) kill (F-4 met).

Full suite in `wt` at 8634ca6 (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/pyc-j9mvqui1 python3 -m pytest -q -p no:cacheprovider`):
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1533 passed, 1 skipped in 272.02s (0:04:32)
```
Same counts as 05's `Suite:` line (1 failed, 1533 passed, 1 skipped). The one failure lists `I3 FAIL: 122, 124`, `LOOP LIMIT: 122` (items sent back, item 071), `INCOMPLETE: 124 (05 Suite line does not equal the last I2 log tests field ...)` (at 8634ca6 the r2 `--log I2` line did not exist yet; gone at HEAD: `INCOMPLETE: none`) and `UNTRACKED CHANGE: ab4effa ...` only (round 1, the person's decision). None is a defect of this build.
Python >= 3.10: `tests/test_safety.py -k oldest` -> `1 passed, 8 deselected in 0.20s` (python3.11 on PATH; not skipped).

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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/pyc-j9mvqui1 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/pyc-j9mvqui1
```

My run A (I2's 19 rows, u1-u10, u23-u31). Row and FAILED lines (ENV paths dropped) are identical to 05's round 2 run A: `diff` of the 71 lines prints nothing.
Mutant base: 63 ids at 8634ca677660
Mutant rows: 19

| Id | Mutation (scripts/mutants.py) | My verdict |
|---|---|---|
| u1 | R3 hash compare -> if True | KILLED (d, e) |
| u2 | --untracked-files=all dropped | KILLED (f) |
| u3 | BASE rc != 0 dropped | KILLED (b2 exit, b2 hook) |
| u4 | passed < 1 -> if False | KILLED (c2) |
| u5 | id-set compare -> if False | KILLED (g) |
| u6 | any failed id kills | KILLED (h) |
| u7 | rc not in (0, 1) -> if False | KILLED (i) |
| u8 | BASE env != -> not in | KILLED (m2 empty, m2 true-only) |
| u9 | restore re-hash -> if False | KILLED (l) |
| u10 | PYTEST_ADDOPTS kept | KILLED (m) |
| u23 | -p no:cacheprovider dropped | KILLED (r) |
| u24 | --porcelain dropped | KILLED (28 ids) |
| u25 | --rootdir dropped | KILLED (r) |
| u26 | row error count -> if False | KILLED (p) |
| u27 | -rfE dropped | KILLED (r) |
| u28 | status re-run after restore removed | KILLED (w) |
| u29 | one pyc prefix for every run | KILLED (m) |
| u30 | row env != -> not in | KILLED (m2r empty, m2r true-only) |
| u31 | row `if rc == 1:` -> `if False:` | KILLED (b2r) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref 8634ca67766076475da71d376d4b7dc55be39cb5 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/rows/A.json --paths tests/test_mutants.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs
REF 8634ca67766076475da71d376d4b7dc55be39cb5 = 8634ca67766076475da71d376d4b7dc55be39cb5
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8634ca677660:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 8634ca677660:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8634ca677660:tests/conftest.py
FILE tests/test_mutants.py sha256 734fb068fb2fab6c9e293d9d6f50538dc32fc297b32c9c4effcb0e05036c0156 == 8634ca677660:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-base-u4j1xlxi
BASE exit 0 | 63 ids | 8634ca677660 | 63 passed, 0 skipped
u1 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-0-a8gn71gh
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-1-rdvpfymj
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u3 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-2-w_p7823y
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-3-4_mww2hv
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u5 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-4-9s03jsny
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u6 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-5-njuk198w
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u7 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-6-jpv1ggp_
    FAILED tests.test_mutants::test_i_p_row_errors[i]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u8 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-7-90fhjhe1
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[empty]
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[true-only]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u9 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-8-6mn39r9y
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u10 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-9-yl6t2l63
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u23 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-10-eqmaw4wh
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u24 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-11-d_9mdd52
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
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
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[empty]
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[true-only]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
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
u25 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-12-lph5irmp
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u26 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-13-zu7bfu53
    FAILED tests.test_mutants::test_i_p_row_errors[p]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u27 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-14-yuntiiar
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u28 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-15-0p8k1hij
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u29 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-16-hskp6mmj
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u30 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-17-l7bxy5i_
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u31 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpt0pzpxle/pyc-18-sq2fa0o6
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 19
(exit 0)
```

My run B (I2's 12 rows, u11-u22). Identical to 05's round 2 run B (`diff` of the 54 row and FAILED lines prints nothing):
Mutant base: 38 ids at 8634ca677660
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
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref 8634ca67766076475da71d376d4b7dc55be39cb5 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/rows/B.json --paths tests/test_pipeline_check.py -k mutant_base --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs
REF 8634ca67766076475da71d376d4b7dc55be39cb5 = 8634ca67766076475da71d376d4b7dc55be39cb5
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8634ca677660:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == 8634ca677660:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8634ca677660:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 9a71a42fc20c4448af0ce26e7574b06f572fe58a606df5b98a3f77d4ab870ad2 == 8634ca677660:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k mutant_base
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-base-fw53wucx
BASE exit 0 | 38 ids | 8634ca677660 | 38 passed, 0 skipped
u11 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-0-1hcd5cle
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u12 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-1-_q1h7x0y
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u13 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-2-j5szcw_b
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b17]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u14 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-3-tdjerjh0
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b11]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u15 KILLED | 10 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-4-y7lgwfhd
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
u16 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-5-cqr47jso
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b14]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u17 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-6-qia82hx4
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u18 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-7-6cpenvl2
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b12]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u19 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-8-idw07984
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u20 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-9-hu9_zu_i
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u21 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-10-xjwcj68m
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u22 KILLED | 2 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmp4ycxll_n/pyc-11-f1rmr18y
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b19]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b3]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 12
(exit 0)
```

My run C (my own probes, not in 04: other ways to break the two round 2 code paths). p4/p5 are the RI-002 "put back a default" shape for the env checks (an empty env line let through); p7 weakens BASE's rc test instead of dropping it; p9 turns the row's exit-1-with-0-failed branch into a SURVIVED (the 122 shape read as a pass). All 4 are killed by the round 2 cases:
Mutant base: 63 ids at 8634ca677660
Mutant rows: 4

| Id | Mutation (scripts/mutants.py) | My verdict |
|---|---|---|
| p4 | row env `if got != ...` -> `if got and got != ...` | KILLED (m2r empty) |
| p5 | BASE env `if got != ...` -> `if got and got != ...` | KILLED (m2 empty) |
| p7 | BASE `rc != 0 or` -> `rc > 1 or` | KILLED (b2 exit, b2 hook) |
| p9 | row `exit 1 with 0 failed` branch returns SURVIVED | KILLED (b2r) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref 8634ca67766076475da71d376d4b7dc55be39cb5 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/rows/C.json --paths tests/test_mutants.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs
REF 8634ca67766076475da71d376d4b7dc55be39cb5 = 8634ca67766076475da71d376d4b7dc55be39cb5
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8634ca677660:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 8634ca677660:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8634ca677660:tests/conftest.py
FILE tests/test_mutants.py sha256 734fb068fb2fab6c9e293d9d6f50538dc32fc297b32c9c4effcb0e05036c0156 == 8634ca677660:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpo5bhyrv0/pyc-base-iy65yskw
BASE exit 0 | 63 ids | 8634ca677660 | 63 passed, 0 skipped
p4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpo5bhyrv0/pyc-0-fk3kyme_
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
p5 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpo5bhyrv0/pyc-1-t6u1bnku
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[empty]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
p7 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpo5bhyrv0/pyc-2-takdfihl
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
p9 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-124-r2-phhvv8fq/runs/tmpo5bhyrv0/pyc-3-dkxsfhe_
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 4
(exit 0)
```

R2-a probe file (`wtp/tests/test_i3_probe_r2.py`, untracked, scratch only) and its unmutated output (REF/FILE lines of the fixture repo dropped by my grep; the test prints the runner's lines):
```python
"""I3 124 r2 probe (scratch only): R2-a, an aborted BASE pass with pytest.exit(returncode=0)."""
import test_mutants as tm


def test_r2a_base_exit_0_aborted(tmp_path, capsys, monkeypatch):
    monkeypatch.setitem(tm.FILES, "tests/test_exit.py",
                        "import pytest\n\n\ndef test_ok():\n    assert True\n\n\n"
                        "def test_zz():\n    pytest.exit('stop', returncode=0)\n\n\ndef test_zzz():\n    assert True\n")
    root = tm._fixture(tmp_path)
    code, lines = tm._main(root, tmp_path, capsys, [tm._row("k1", "return 1", "return 2")],
                           paths=("tests/test_exit.py",))
    print("CODE", code)
    for ln in lines:
        print("LINE", ln)
```
```
CODE 0
LINE REF 7a7b6f3eec80b2730e1b7f3899da4d31374c0cea = 7a7b6f3eec80b2730e1b7f3899da4d31374c0cea
LINE FILE pkg/mod.py sha256 e231f509d27431ed5800302bb4f9422e09d59098154cb877d6738ff1eac210c8 == 7a7b6f3eec80:pkg/mod.py
LINE FILE tests/test_exit.py sha256 d8af227cefd089a94eb5408b15dc5462113de19dcf7f580f9035e8dbe856e3a8 == 7a7b6f3eec80:tests/test_exit.py
LINE CLEAN 0 lines
LINE SELECT tests/test_exit.py
LINE ENV True /tmp/tmpe1wavx_s/pyc-base-yyr_1v95
LINE BASE exit 0 | 2 ids | 7a7b6f3eec80 | 2 passed, 0 skipped
LINE k1 SURVIVED | 0 failed of 2 ids | ENV True /tmp/tmpe1wavx_s/pyc-0-1x8unidz
LINE RESTORED pkg/mod.py sha256 e231f509d274
LINE ROWS 1
.
1 passed in 7.36s
```

BUG guardrail (step 3), round 2: the fix and its guardrail are in place, and the guardrail catches both recorded near misses. 120's shape (a stale unmutated test file) gives `STALE:`, exit 2 (case (d)); u1 is KILLED by (d, e). 122's shape (an aborted or red BASE) gives `BASE ERROR`, exit 2: with a red id (case (b)) and now also with exit 1 and 0 failed ids (case (b2), the hole of round 1's F-3); u3 and p7 are KILLED by (b2). Its row twin (b2r) kills u31 and p9. RI-002 put-back-a-default: no default was removed in the build. The analogues (an empty env line let through) are p4/p5, plus u8/u30; all are KILLED by (m2)/(m2r). RI-012: the env compare now has part-of-text negatives (`''`, `'True'`) at both sites. The remaining exit-0 aborted-pass shape (R2-a) is a follow-up (above).

## Real-data effect (diff_reports output, pasted)
Round 2: not required (`git diff --stat 8634ca6^ 8634ca6`: .claude/agents/a1-auditor.md, i2-builder.md, i3-verifier.md, tests/test_mutants.py, tests/test_pipeline_check.py, work/124/05-build-report.md; no TRIGGER file). Round 1: not required (`git diff --stat 799332b ab4effa`: .claude/agents/a1-auditor.md, i2-builder.md, i3-verifier.md, scripts/check_pipeline.py, scripts/mutants.py, templates/build-report.md, templates/verification.md, tests/test_mutants.py, tests/test_pipeline_check.py; no TRIGGER file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001 (ESCALATED: no new filter or window; `ls -d work/13*` -> only work/130, so `MUTANT_BASE_FROM = 131` stands; counts 63/19, 38/12, 63/4 copied from my own fenced BASE/ROWS lines), RI-014 (OPEN: no new git path in round 2; `git rev-parse --is-shallow-repository` false), RI-016 (OPEN, this item: guardrail holds for the 120 shape (d) and both 122 shapes (b), (b2); u3/u8/u30/u31 and my p4/p5/p7/p9 KILLED; exit-0 aborted pass via nameless junit testcase is a follow-up, R2-a), RI-002 (empty env value now an error at BASE and per row, p4/p5 put-back-default probes KILLED; R2-a nameless testcase counted as passed: follow-up), RI-012 (env compare part-of-text negatives (m2)/(m2r) present and killing), RI-015 (`True <pyc>` ENV line on every runner run, my own line pasted), RI-006 (Mutant base/rows values copied from my fenced lines), RI-007 (8634ca6 holds 05; no new UNTRACKED CHANGE, ab4effa left for the person), RI-008 (oldest-Python test passed, python3.11), RI-009 (own mkdtemp dir, both worktrees inside it, no stash, I2's dir read only), RI-010 (agent sentence pinned: new once, old 0 times), RI-003, RI-004, RI-005, RI-011, RI-013 (not touched). Round 1: RI-001 (ESCALATED: `MUTANT_BASE_FROM = 131` floor re-checked, `ls -d work/13*` -> only work/130; fixture counts 56/38 measured by my runs), RI-014 (OPEN: no new git path in the check; `git rev-parse --is-shallow-repository` false), RI-016 (OPEN, this item: guardrail holds for the 120 and 122 shapes; hole F-3 (u3) and F-2 (u8)), RI-002 (u8 empty value passes: F-2), RI-012 (env compare with no part-of-text negative: F-2; BASE_LINE fullmatch b9 negative present, u11 KILLED), RI-015 (env lines `True <pyc>` on every runner run and my own line pasted), RI-006 (all `Mutant rows:`/`Mutant base:` values copied from my fenced ROWS/BASE lines), RI-007 (F-1: code commit with no step file -> UNTRACKED CHANGE; repeat risk via MB_AGENT), RI-008 (oldest-Python test passed), RI-009 (own mkdtemp dir, worktrees inside it, no stash), RI-010 (I1 fit check missed the run-item conflict, F-1), RI-003, RI-004, RI-005, RI-011, RI-013 (not touched)

## Pipeline line (step 2)
check_pipeline line: `124: awaiting A1 (FULL)`

Round 2: run in the main checkout (HEAD 4d9976b) after this file, 07 and the `--log` line (`03:45 | I3 | 124 | PASS | sent to audit: yes`) were written; exit 1. Other lines then: `AWAITING A1: 124, 125`, `I3 FAIL: 122`, `LOOP LIMIT: 122 (...)`, `INCOMPLETE: none`, `LOG TIME: none (...)`, `LOG BATCH: none (...)`, `STASH: none`, `UNCOMMITTED STEP: none`, `SKIPPED: none`, `UNTRACKED CHANGE: ab4effa ...` only (round 1's entry, the person's decision; 8634ca6 not listed). The exit 1 comes from 122 (another item) and ab4effa.

Round 1's line was `124: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`, run after this file and the `--log` line (`02:11 | I3 | 124 | FAIL | sent to audit: no`) were written; exit 1. Other lines then: `I3 FAIL: 122, 124`, `INCOMPLETE: none`, `LOG TIME: none (...)`, `LOG BATCH: none (...)`, `STASH: none`, `UNTRACKED CHANGE: ab4effa ...` (F-1).

## Sent back / sent to Audit
Round 2: PASS. Sent to Audit: yes (work/124/07-audit-task.md). F-1 to F-5 of round 1 are fixed: the build commit 8634ca6 holds the 5 files and 05 (no new UNTRACKED CHANGE entry), the agent sentence is the R2-1 text (pinned, old text 0 times), and (m2), (m2r), (b2), (b2r) kill u8, u30, u3, u31 plus my probes p4, p5, p7, p9. Nothing is sent back. Open for the person / A1, not FAIL reasons: `UNTRACKED CHANGE: ab4effa ...` (round 1's code-only commit, unchanged; an exception or an approved rewrite before the PR), and R2-a (exit-0 aborted pass read as a good BASE through a nameless junit testcase; follow-up item proposed). Compound checks (item 125's conjuncts sentence): not applicable to 124; its 04 Compound checks are a hand list written before scripts/conjuncts.py existed (05 round 2 says the same), so there is no `<file> <function>` target to `--check`.

Round 1: FAIL, round 1. Sent back to I1 (F-1, F-2, F-3: correct 04's commit order and MB_AGENT wording, add kill cases (m2) plus its row twin and (b2)), then I2 (F-4, F-5: rebuild to the corrected plan, commit the build together with a first 05, re-run mutants). No 07 written. The existing `UNTRACKED CHANGE: ab4effa` entry stays until the person decides (exception or approved rewrite).
