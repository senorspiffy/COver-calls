# 06 Verification - 140
Verdict: PASS (round 3; earlier rounds: FAIL round 1, FAIL round 2)
Sent back to: none
Scratch dir: /tmp/scratch/i3-140-r1-s7587rvk
Scratch dir: /tmp/scratch/i3-140-r2-b535n68_
Scratch dir: /tmp/scratch/i3-140-r3-hjct_sx3

Round 1 (I3, 2026-12-09 UTC). Inputs: work/140/request.md, 01-05, logs/recurring-issues.md, templates/verification.md. Head checked: ec5dd97 (build 7a8f58d + I2's 05 and log line; `git diff --stat 7a8f58d ec5dd97` lists only work/140/05-build-report.md and logs/implementation/2026-12-09.md). My worktree: `/tmp/scratch/i3-140-r1-s7587rvk/wt` (`git worktree add --detach` of ec5dd97).

## I1 audit (plan vs research)
- 04 follows 03 (READY; check_handoff PASS below). Decisions 1-7 and steps 1-9 each have a Rule trace line; no 03 decision is reversed. C1-C7 tighten 03 and each carries a reason or a cited source (Extra research 1-4: pthread_create(3), numpy#14474, pytest hook docs, execve/rlimit row Y2 of 03). The two I1 additions (RESERVED `MEMORY`; `MEMORY` lines under `BASE ERROR (memory)`) are labelled as I1 additions with a reason. No unsourced addition.
- Problem 1 (I1): the test list does not give a killing fixture to every conjunct key on the new lines, which 04's own Compound checks line requires ("one mutant row per printed key ..., each with the fixture it fails (assert or crash), or a column-0 equivalent"). The keys and plan rows with no killer are: `_base_record_verdict/opnd@+8.2:drop` (br04: no EXTRA-id fixture), `_scratch_problem/opnd@+5.2:drop` (sp10: no existing `--scratch` dir fixture), `_scratch_problem/opnd@+3.1:drop` and `/cmp@+3.1:ge` (sp02/sp05: no `--scratch` = repo root, no sibling sorting after `repo`), `_read_record/opnd@+28.1:drop` (rr20: no non-list `collected` shape), hand row cc1 (getrlimit fakes ignore which limit is asked for). I re-ran 5 of these 6 and all survive (tables below). These are not equivalent mutants. They are gaps on code item 140 added.
- Problem 2 (I1): plan mutant E1 (`MUTANTS_RECORD` via setdefault, "killed by test_m3") cannot be shown KILLED through `scripts/mutants.py`. Under step 8 the outer row's MUTANTS_RECORD is inherited by the inner runners, so the outer record gets two `start` lines and the row is `ERROR (no run record)`. My run gives the same result (chunk C). A run that ends in ERROR is not a kill. The plan needs a test shape that kills E1 through the runner. One option: an autouse fixture in tests/test_mutants.py that does `monkeypatch.delenv("MUTANTS_RECORD", raising=False)`, so only test_m3's own setenv reaches the inner runner. Then under E1 test_m3 fails while the outer record stays single-session. I1 chooses the shape.
- Problem 3 (I1): docstring clause c3 says "any recorded phase (setup, call, teardown)", but no fixture raises MemoryError in teardown. My probe T1 (hook skips `call.when == "teardown"`) SURVIVES (chunk C). Add a teardown fixture (for example a yield fixture that raises MemoryError after the yield), or narrow the clause. The same applies to c4b ("the env-line and module-check children are not capped"), which no fixture checks. Either pin it, for example with a test that asserts `pytest_cmd` alone holds LAUNCHER and the env-line command does not, or drop it from the docstring (item 121).
- Problem 4 (I1, record only): 03 step 2 expected S3 (`parents=True`) KILLED by scratch_noparent. Under 04 C4's split the parent check runs in `_scratch_problem` before `_make_scratch`, so S3 is equivalent (I2's reasoning holds). The plan should state this as an equivalent row with that reason (item 119), not leave it as a 03 expectation that fails.

## I2 audit (build vs plan)
- Line by line against 04 Files 1-3: `scripts/_mutants_rec.py` matches Files 1 (32 lines, append+close per write, tryfirst makereport, returns None, no try/except). `scripts/mutants.py` (diff dac02f1..7a8f58d): constants, RESERVED (+SCRATCH, MEMORY), LAUNCHER byte for byte, `_child_env` assigns MUTANTS_RECORD (C3), `pytest_cmd` without `-I`, `_cap_problem` (import inside a try, C5), `_scratch_problem`/`_make_scratch` (no parents, no parent_mode; mkdir after ref and probed-file checks, C4), `_read_record`, `_base_record_verdict`, `_row_verdict` order (timeout, memory, rc, junit, record, errors, IDS CHANGED, kill logic), the `main` order and `_run_all` BASE order. Each matches the plan. The import block (L39-43, 141's lines) is unchanged. Deviations 1-5 in 05 are small and stated: ModuleNotFoundError text, 3 extra fail-closed record shapes, the plugin-copy OSError guard, the `_memory_ids` helper, and fixture fx. I accept them.
- Connectivity check re-done: each new function has a caller (grep in the worktree: `_cap_problem`, `_scratch_problem`, `_make_scratch` in `main`; `_read_record` after BASE and after each row; `_base_record_verdict` after `_base_verdict`; `_memory_ids` in BASE and `_row_verdict`; PLUGIN checked in `main` and copied in `_run_all`; LAUNCHER only in `pytest_cmd`). The plugin is loaded by every pytest child (`-p _mutants_rec` plus PYTHONPATH). The `SCRATCH created` lines in my own runs below show the mkdir path is live.
- Grep reasons in 05: the missing-data grep hit on `scripts/_mutants_rec.py:30` (`call.excinfo is not None and ...`) is a guard, not a default. No ccbot/ or config/ file changed (`git diff --stat dac02f1 ec5dd97 -- ccbot config` is empty). Agreed.
- Data-hole edges: the only "data" is the run record. Before the first line (missing or empty file) and after the last line (no `collected` line, a second `start`) are pinned by test_read_record_shapes (missing, empty, 0/2 starts, 0/2 collected). The gap is a non-list `collected` value (rr20), Problem 1.
- RI-012 / item 059: no new code classifies by matching text. Verdicts come from rc, junit and JSON keys of the record (`"start" in obj` is dict-key membership on a parsed object, not a substring match). No negative in-text test needed.
- Item 062: not a simulator or replay. N/A.
- 001 rule text: no rule the person follows changes (scripts/ only), so no rule text change is needed.
- Problem 5 (I2): build per a revised 04 (Problems 1-3). Then re-run the mutants through the runner at the new build sha: every key on 140's new lines KILLED or column-0 equivalent with a reason, E1 KILLED, a teardown row KILLED. I2's existing equivalence notes are accepted as written: cp07 (RLIM_INFINITY is -1), S3, and rv16/18/19/22/24/25/29 on unchanged item-124 lines, which are reached only with rc in (0, 1).

## Tests re-run (output)
Bytecode guard (item 107). Every python3/pytest/mutants/conjuncts command below carried both variables. One `python3 -I -` command that wrote the rows JSON files and this 06 read only the standard library and ran without them. It wrote nothing under the repo except this file.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30
```

Targeted tests (worktree of ec5dd97):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py tests/test_safety.py
107 passed in 80.70s (0:01:20)
```
Python >= 3.10 (items 027, 032): `python3.10` is not on PATH and `/usr/bin/python3.11` is. `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran (not skipped) with 3.11: `1 passed in 0.18s`. It covers the new scripts/_mutants_rec.py.

Full suite (worktree of ec5dd97, 01:33:29 to 01:38:18 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1735 passed, 1 skipped in 287.86s (0:04:47)
```
The one failure's listing names only `I3 FAIL: 122` and `LOOP LIMIT: 122` (person-parked 122, RI-018 known line), with `INCOMPLETE: none`. It is the same id and count as 05 (`1 failed, 1735 passed, 1 skipped`).

check_handoff (03 exists):
```
$ python3 scripts/check_handoff.py 140
sources count (unique URLs in 01-research.md): 13
fact-check rows: 77
totals line: 77 rows -> 63 as-is, 4 fixed, 10 removed
PASS
```

BUG guardrails, each shown to catch the original error (step 3; probes in my worktree, restored with `git checkout HEAD -- scripts/mutants.py`, `git status --short` empty after each):
- a1m (row only adds ids, 132 A1 F1): KILLED by test_g3[g3] and [g3f] through the runner (chunk A).
- Hook/setup abort unseen (131 I3): collection compare disabled (`if missing or extra:` -> `if False:`), direct probe: `4 failed, 1 passed, 93 deselected` (test_x_base_ids_differ_from_collection, test_6a_abort_shapes[i], [ii], [iii] fail).
- Missing --scratch (132 A1 F2): each of my runner calls below passed a `--scratch` that did not exist and printed `SCRATCH created <path>` (base dac02f1 refuses a missing dir with `SETUP: scratch <arg> is not a directory`, read from `git diff dac02f1 7a8f58d -- scripts/mutants.py`). S1 KILLED in 05.
- Memory (139): M1 (memory branch dropped) KILLED through the runner by test_mem_row_is_error_not_killed and test_mem_setup_phase (chunk C). The request's "a row hitting the memory cap is ERROR, not KILLED" holds for setup and call.
- RI-002 (default put back): `_base_record_verdict` with a missing record returning `None, []` (the record treated as "all collected"), direct probe: `FAILED tests/test_mutants.py::test_x2_no_collection_record`, `1 failed, 2 passed, 95 deselected`.
- RI-001 (feasibility re-run): the default cap's measured claim, full-suite BASE at 3,072,000,000 B, my own run at ec5dd97 (`nproc` = 4, 01:54:46 to 01:59:31 UTC), prefixed `6b: ` as in 05 because it has no rows. The number the constant's comment cites ("8 of 8 BASE runs", 03 step 4) is not contradicted, and the full suite is now 2 of 2 (05 and this run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/mutants.py --ref ec5dd97 --rows /tmp/scratch/i3-140-r1-s7587rvk/gen/rows-empty.json --paths tests --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items --scratch /tmp/scratch/i3-140-r1-s7587rvk/mut-6b --timeout 570
6b: SCRATCH created /tmp/scratch/i3-140-r1-s7587rvk/mut-6b
6b: REF ec5dd97 = ec5dd97d55c5155b9dc23b83ff49aec775eac54d
6b: FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ec5dd97d55c5:pyproject.toml
6b: FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == ec5dd97d55c5:tests/conftest.py
6b: FILE tests/conjuncts_fixture_122.py sha256 a809abf6135ba64662716f233639096b0e558f77132cec51e2601e509fc907e0 == ec5dd97d55c5:tests/conjuncts_fixture_122.py
6b: FILE tests/conjuncts_fixture_122_05.md sha256 e8abc468f747fe6d7d746e5a88f379168642d6ea5edbd71fe73416f6c6832864 == ec5dd97d55c5:tests/conjuncts_fixture_122_05.md
6b: FILE tests/helpers.py sha256 8d9c1abe7fa2cb3aef9037d743981d43adae85f52b484e62abc4b253c3888678 == ec5dd97d55c5:tests/helpers.py
6b: FILE tests/md_comment_fixture_8c9d8b3_recurring_issues.md sha256 9fdf2ecae3e99fb7f98b55a51b61080d45d93c4ce6c2213769a7d81be2dad55d == ec5dd97d55c5:tests/md_comment_fixture_8c9d8b3_recurring_issues.md
6b: FILE tests/test_agent_tools.py sha256 025a4afe9e28d8d71bae84a75eb05c0dce4be13fb489f5aa199b73403be638c6 == ec5dd97d55c5:tests/test_agent_tools.py
6b: FILE tests/test_backtest.py sha256 3ed3cd49fda5733f32663d9e604756c56a5e3b256b8b78648f5c2615a6c38b4c == ec5dd97d55c5:tests/test_backtest.py
6b: FILE tests/test_broker.py sha256 c53fa2379d285da62b946fc5bdb400547f3baba57960a8815678ec5d08c4ff5f == ec5dd97d55c5:tests/test_broker.py
6b: FILE tests/test_budget_paper.py sha256 8182118196f4a20037ee9bbacc121bea4e5095c1166069b6234dc06a91688dee == ec5dd97d55c5:tests/test_budget_paper.py
6b: FILE tests/test_calendar.py sha256 2e3eafca2b28a5ab2a320d763a5e320f7742b511fc72adb9fc601bfc27164079 == ec5dd97d55c5:tests/test_calendar.py
6b: FILE tests/test_cli.py sha256 34a483cf4dd42b0ca24d522621ecf4143e03bf42db58809f176eb5604ebdbb04 == ec5dd97d55c5:tests/test_cli.py
6b: FILE tests/test_commit_step.py sha256 b9b2dc9303fa19b2568053d03d8d8027b464baf8ed7e7c6741a134dafc34b80e == ec5dd97d55c5:tests/test_commit_step.py
6b: FILE tests/test_conjuncts.py sha256 7d14a4751e9573288a7e427319723e3b650c64df3cd4ab70858948048a91cfa6 == ec5dd97d55c5:tests/test_conjuncts.py
6b: FILE tests/test_costs.py sha256 91eeee1b89e5aab906550db72f98ea877652e23545a00d448066bc204dfc9995 == ec5dd97d55c5:tests/test_costs.py
6b: FILE tests/test_data.py sha256 66bbb60ad7b473034cff2f596b56ceeb2416b883f5f84728f9c2cd164f0b8b6f == ec5dd97d55c5:tests/test_data.py
6b: FILE tests/test_diff_reports.py sha256 98ea6b0a156d8b6214b5bb3b5a0ba79fad5fca9427b6a971cf34e635102333b9 == ec5dd97d55c5:tests/test_diff_reports.py
6b: FILE tests/test_held_quote.py sha256 23f847d7d3187603076d28b27691f24cc0c8880af9f54504f22ce19db7edc5a2 == ec5dd97d55c5:tests/test_held_quote.py
6b: FILE tests/test_md_comments.py sha256 d96ff63fce5e42183d7c0ad47fdb6184dd625c091f3b5230c1c5eb2eb15f3148 == ec5dd97d55c5:tests/test_md_comments.py
6b: FILE tests/test_missing_inputs.py sha256 10d1c4523b47584f42b03f9b568d407667753d5e967614d57441e7a3fd3dfb32 == ec5dd97d55c5:tests/test_missing_inputs.py
6b: FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == ec5dd97d55c5:tests/test_mutants.py
6b: FILE tests/test_paper.py sha256 8262607fcebafa786263d4d0244fd78348aac9fb7bc557748ed869e402ad382a == ec5dd97d55c5:tests/test_paper.py
6b: FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == ec5dd97d55c5:tests/test_pipeline_check.py
6b: FILE tests/test_portfolio.py sha256 f4d319e9f3aa3f7eaefc79c86a4ca7ecc50b4e9cf87a03d27645100eadf450c0 == ec5dd97d55c5:tests/test_portfolio.py
6b: FILE tests/test_practice.py sha256 88ea5c2b4a28cfcadf520b0fef797e7d0caa6a07f7638f9fd0592d5f943de39f == ec5dd97d55c5:tests/test_practice.py
6b: FILE tests/test_pricing.py sha256 f39662cdc86bb837a033df57da1782f9fd1368dbde301a9ac757a275fea82fa8 == ec5dd97d55c5:tests/test_pricing.py
6b: FILE tests/test_probe_guardrails.py sha256 afd1474bd16ba3173dbadb05cebe3bc22d0afb979e9837a4c5482593da994a22 == ec5dd97d55c5:tests/test_probe_guardrails.py
6b: FILE tests/test_real_data_field.py sha256 569d3c56a03a992fafccd14fe185c202245686d9f503141f6e5c92ac4a323c8b == ec5dd97d55c5:tests/test_real_data_field.py
6b: FILE tests/test_realtest.py sha256 a3bc928bc52bebd7a4eed361fff89a265908d47757cd8cfb3e42465c3b5ae3f7 == ec5dd97d55c5:tests/test_realtest.py
6b: FILE tests/test_recap_check.py sha256 fb97444103c224def45b49e462a7ff626ede1d7aa463e78454609bb74570efc7 == ec5dd97d55c5:tests/test_recap_check.py
6b: FILE tests/test_report.py sha256 2db21863fd77ea7d4c10d81fc0b0911732ac2f1a3af41bf0c2b740d8ef6237eb == ec5dd97d55c5:tests/test_report.py
6b: FILE tests/test_safety.py sha256 27cbd080b8654ee9e10da9f2dfc5520a9a5a25c112e142e301227a71cd72ff85 == ec5dd97d55c5:tests/test_safety.py
6b: FILE tests/test_screen_bot.py sha256 d62864eea2d99abec50e9f33f4964bc9e563792de1d4c1773ac25f9dca579def == ec5dd97d55c5:tests/test_screen_bot.py
6b: FILE tests/test_stale_bytecode.py sha256 0f4aae23186643b47d001885c21924586d516c5f07623bf457fc30ece8e8d61b == ec5dd97d55c5:tests/test_stale_bytecode.py
6b: FILE tests/test_variants.py sha256 666ffc4bebbdc33bd8cb0e4a6efab22120127fab8f4c4b8a2b84637194fd36ff == ec5dd97d55c5:tests/test_variants.py
6b: FILE tests/test_walkforward.py sha256 40cbec1b29b73e000d39f175b51ba46d93a05a691c09c981ba67b8d2142d33cb == ec5dd97d55c5:tests/test_walkforward.py
6b: FILE tests/test_webull_sandbox.py sha256 d25ee63a16a0bea8b49db997da0e5128f6948d8e7c39b93b49c410755d1aafa8 == ec5dd97d55c5:tests/test_webull_sandbox.py
6b: CLEAN 0 lines
6b: SELECT tests --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
6b: ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-6b/tmp6wdy19gh/pyc-base-5slzl9vd
6b: BASE exit 0 | 1736 ids | ec5dd97d55c5 | 1735 passed, 1 skipped
6b: ROWS 0
6b: mutants exit 0
```
(37 `FILE` lines omitted from this paste, all `==`; full output in `/tmp/scratch/i3-140-r1-s7587rvk/gen/out-6b.txt`.)

Mutants (my own runner, three runs at ec5dd97, which holds both the build and 05). Rows: the plan ids a1m, E1, M1, the 05 survivors on 140 lines sp10, br04, sp02, rr20, cc1, and my own probe T1 (teardown). Rows files `/tmp/scratch/i3-140-r1-s7587rvk/gen/chunk-A.json`, `chunk-B.json`, `chunk-C.json`. 05's runs are quoted in prose only: 27 runs, each `BASE exit 0 | 98 ids | 7a8f58d0fd2c`, outcomes 108 rows, 92 KILLED, 15 SURVIVED, 1 ERROR.

Chunk A (01:38:50 to 01:44:07 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/mutants.py --ref ec5dd97 --rows /tmp/scratch/i3-140-r1-s7587rvk/gen/chunk-A.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r1-s7587rvk/mut-A --timeout 300
SCRATCH created /tmp/scratch/i3-140-r1-s7587rvk/mut-A
REF ec5dd97 = ec5dd97d55c5155b9dc23b83ff49aec775eac54d
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ec5dd97d55c5:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == ec5dd97d55c5:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == ec5dd97d55c5:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == ec5dd97d55c5:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-A/tmp48jm2jeg/pyc-base-yfzw5xc7
BASE exit 0 | 98 ids | ec5dd97d55c5 | 98 passed, 0 skipped
a1m KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-A/tmp48jm2jeg/pyc-0-p0zeu2fh
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 1eacb04144db
sp10 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-A/tmp48jm2jeg/pyc-1-j1woi1f6
RESTORED scripts/mutants.py sha256 1eacb04144db
br04 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-A/tmp48jm2jeg/pyc-2-3zm2yrzc
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 3
mutants exit 0
```

Mutant base: 98 ids at ec5dd97d55c5
Mutant rows: 3

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| a1m | a1m | `if set(results) != set(base):` -> `if set(base) - set(results):` | KILLED | test_g3_row_only_adds_ids_is_ids_changed[g3], [g3f] |
| _scratch_problem/opnd@+5.2:drop | sp10 | `path.exists() and not path.is_dir()` -> `path.exists()` | SURVIVED | none |
| _base_record_verdict/opnd@+8.2:drop | br04 | `missing or extra` -> `missing` | SURVIVED | none |

Chunk B (01:44:10 to 01:49:20 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/mutants.py --ref ec5dd97 --rows /tmp/scratch/i3-140-r1-s7587rvk/gen/chunk-B.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r1-s7587rvk/mut-B --timeout 300
SCRATCH created /tmp/scratch/i3-140-r1-s7587rvk/mut-B
REF ec5dd97 = ec5dd97d55c5155b9dc23b83ff49aec775eac54d
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ec5dd97d55c5:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == ec5dd97d55c5:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == ec5dd97d55c5:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == ec5dd97d55c5:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-B/tmpc6y7ygga/pyc-base-kql3z04y
BASE exit 0 | 98 ids | ec5dd97d55c5 | 98 passed, 0 skipped
sp02 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-B/tmpc6y7ygga/pyc-0-r5969te8
RESTORED scripts/mutants.py sha256 1eacb04144db
rr20 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-B/tmpc6y7ygga/pyc-1-pdw8lhz9
RESTORED scripts/mutants.py sha256 1eacb04144db
cc1 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-B/tmpc6y7ygga/pyc-2-exq37cgv
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 3
mutants exit 0
```

Mutant base: 98 ids at ec5dd97d55c5
Mutant rows: 3

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| _scratch_problem/opnd@+3.1:drop | sp02 | `path == repo or repo in path.parents` -> `repo in path.parents` | SURVIVED | none |
| _read_record/opnd@+28.1:drop | rr20 | drop `not isinstance(collected[0], list)` | SURVIVED | none |
| cc1 | cc1 | `getrlimit(resource.RLIMIT_AS)` -> `RLIMIT_DATA` | SURVIVED | none |

Chunk C (01:49:23 to 01:54:08 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/mutants.py --ref ec5dd97 --rows /tmp/scratch/i3-140-r1-s7587rvk/gen/chunk-C.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r1-s7587rvk/mut-C --timeout 300
SCRATCH created /tmp/scratch/i3-140-r1-s7587rvk/mut-C
REF ec5dd97 = ec5dd97d55c5155b9dc23b83ff49aec775eac54d
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ec5dd97d55c5:pyproject.toml
FILE scripts/_mutants_rec.py sha256 860c733d1e1506e9b0c584c02666d0fd293f93f38eb409449271c6a7e490d8af == ec5dd97d55c5:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == ec5dd97d55c5:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == ec5dd97d55c5:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == ec5dd97d55c5:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-C/tmp_qq_q7l7/pyc-base-qf2ug03v
BASE exit 0 | 98 ids | ec5dd97d55c5 | 98 passed, 0 skipped
E1 ERROR (no run record) | 36 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-C/tmp_qq_q7l7/pyc-0-qrjh8aqe
RESTORED scripts/mutants.py sha256 1eacb04144db
T1 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-C/tmp_qq_q7l7/pyc-1-w4f1f1f4
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
M1 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i3-140-r1-s7587rvk/mut-C/tmp_qq_q7l7/pyc-2-vu72fjlx
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 3
mutants exit 1
```

Mutant base: 98 ids at ec5dd97d55c5
Mutant rows: 3

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| E1 | E1 | `env["MUTANTS_RECORD"] = str(record)` -> `env.setdefault(...)` | ERROR (no run record) | none |
| T1 | T1 | hook skips `call.when == "teardown"` (scripts/_mutants_rec.py) | SURVIVED | none |
| M1 | M1 | `if memory:` -> `if False:` (`_row_verdict`) | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase |

Results agree with 05 for a1m, sp10, br04, sp02, rr20, cc1, E1 and M1. sp05 is not re-run: it is the same gap as sp02 (no sibling path that sorts after `repo`).

Compound checks (04): conjuncts.py `--check` on 05, re-run by me, whole output. All six exit 0:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/05-build-report.md; echo "exit $?"
_row_verdict/test@+4.1:negate timed_out
_row_verdict/test@+7.1:negate memory
_row_verdict/cmp@+9.1:in rc not in (0, 1)
_row_verdict/cmp@+11.1:is-not results is None
_row_verdict/cmp@+13.1:is-not record is None
_row_verdict/test@+16.1:negate errors
_row_verdict/cmp@+18.1:eq set(results) != set(base)
_row_verdict/cmp@+18.1:lt set(results) != set(base)
_row_verdict/cmp@+18.1:gt set(results) != set(base)
_row_verdict/and@+23.1:swap s == "failed" and base[(c, n)] == "passed"
_row_verdict/opnd@+23.1:drop s == "failed"
_row_verdict/cmp@+23.1:ne s == "failed"
_row_verdict/opnd@+23.2:drop base[(c, n)] == "passed"
_row_verdict/cmp@+23.2:ne base[(c, n)] == "passed"
_row_verdict/and@+24.1:swap rc == 1 and k
_row_verdict/opnd@+24.1:drop rc == 1
_row_verdict/cmp@+24.1:ne rc == 1
_row_verdict/cmp@+24.1:le rc == 1
_row_verdict/cmp@+24.1:ge rc == 1
_row_verdict/opnd@+24.2:drop k
_row_verdict/and@+26.1:swap rc == 1 and failed
_row_verdict/opnd@+26.1:drop rc == 1
_row_verdict/cmp@+26.1:ne rc == 1
_row_verdict/cmp@+26.1:le rc == 1
_row_verdict/cmp@+26.1:ge rc == 1
_row_verdict/opnd@+26.2:drop failed
_row_verdict/cmp@+28.1:ne rc == 1
_row_verdict/cmp@+28.1:le rc == 1
_row_verdict/cmp@+28.1:ge rc == 1
_row_verdict/not@+30.1:drop not failed
NOT LISTED other-call 17
NOT LISTED subscript 2
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 30
CHECK 30 of 30 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/05-build-report.md; echo "exit $?"
_base_record_verdict/cmp@+3.1:is-not record is None
_base_record_verdict/or@+8.1:swap missing or extra
_base_record_verdict/opnd@+8.1:drop missing
_base_record_verdict/opnd@+8.2:drop extra
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 3
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/05-build-report.md; echo "exit $?"
_scratch_problem/or@+3.1:swap path == repo or repo in path.parents
_scratch_problem/opnd@+3.1:drop path == repo
_scratch_problem/cmp@+3.1:ne path == repo
_scratch_problem/cmp@+3.1:le path == repo
_scratch_problem/cmp@+3.1:ge path == repo
_scratch_problem/opnd@+3.2:drop repo in path.parents
_scratch_problem/cmp@+3.2:not-in repo in path.parents
_scratch_problem/and@+5.1:swap path.exists() and not path.is_dir()
_scratch_problem/opnd@+5.1:drop path.exists()
_scratch_problem/opnd@+5.2:drop not path.is_dir()
_scratch_problem/not@+5.1:drop not path.is_dir()
_scratch_problem/not@+7.1:drop not path.parent.is_dir()
NOT LISTED other-call 5
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/05-build-report.md; echo "exit $?"
_cap_problem/cmp@+3.1:lt cap <= 0
_cap_problem/cmp@+3.1:gt cap <= 0
_cap_problem/and@+10.1:swap hard != resource.RLIM_INFINITY and hard < cap
_cap_problem/opnd@+10.1:drop hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:eq hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:lt hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:gt hard != resource.RLIM_INFINITY
_cap_problem/opnd@+10.2:drop hard < cap
_cap_problem/cmp@+10.2:le hard < cap
_cap_problem/cmp@+10.2:ge hard < cap
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 10
CHECK 10 of 10 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/05-build-report.md; echo "exit $?"
_read_record/not@+14.1:drop not isinstance(obj, dict)
_read_record/cmp@+16.1:not-in "start" in obj
_read_record/cmp@+18.1:not-in "collected" in obj
_read_record/cmp@+20.1:not-in "memory" in obj
_read_record/or@+21.1:swap not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str)
_read_record/opnd@+21.1:drop not isinstance(obj["memory"], str)
_read_record/not@+21.1:drop not isinstance(obj["memory"], str)
_read_record/opnd@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/not@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/or@+26.1:swap starts != 1 or len(collected) != 1
_read_record/opnd@+26.1:drop starts != 1
_read_record/cmp@+26.1:eq starts != 1
_read_record/cmp@+26.1:lt starts != 1
_read_record/cmp@+26.1:gt starts != 1
_read_record/opnd@+26.2:drop len(collected) != 1
_read_record/cmp@+26.2:eq len(collected) != 1
_read_record/cmp@+26.2:lt len(collected) != 1
_read_record/cmp@+26.2:gt len(collected) != 1
_read_record/or@+28.1:swap not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0])
_read_record/opnd@+28.1:drop not isinstance(collected[0], list)
_read_record/not@+28.1:drop not isinstance(collected[0], list)
_read_record/opnd@+28.2:drop not all(isinstance(n, str) for n in collected[0])
_read_record/not@+28.2:drop not all(isinstance(n, str) for n in collected[0])
NOT LISTED other-call 14
NOT LISTED subscript 7
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 7
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/05-build-report.md; echo "exit $?"
pytest_runtest_makereport/and@+2.1:swap call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)
pytest_runtest_makereport/opnd@+2.1:drop call.excinfo is not None
pytest_runtest_makereport/cmp@+2.1:is call.excinfo is not None
pytest_runtest_makereport/opnd@+2.2:drop isinstance(call.excinfo.value, MemoryError)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
```
conjuncts.py `--check` on this 06, run after the file was written, whole output. Each exits 1 because this round re-runs only the survivors and the plan ids that matter to the verdict (9 rows), not every key. 05 holds the full key coverage, with all six checks at exit 0 above. The 06 coverage is complete only when the next round's I3 re-runs every key:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/06-verification.md; echo "exit $?"
_row_verdict/test@+4.1:negate timed_out
_row_verdict/test@+7.1:negate memory
_row_verdict/cmp@+9.1:in rc not in (0, 1)
_row_verdict/cmp@+11.1:is-not results is None
_row_verdict/cmp@+13.1:is-not record is None
_row_verdict/test@+16.1:negate errors
_row_verdict/cmp@+18.1:eq set(results) != set(base)
_row_verdict/cmp@+18.1:lt set(results) != set(base)
_row_verdict/cmp@+18.1:gt set(results) != set(base)
_row_verdict/and@+23.1:swap s == "failed" and base[(c, n)] == "passed"
_row_verdict/opnd@+23.1:drop s == "failed"
_row_verdict/cmp@+23.1:ne s == "failed"
_row_verdict/opnd@+23.2:drop base[(c, n)] == "passed"
_row_verdict/cmp@+23.2:ne base[(c, n)] == "passed"
_row_verdict/and@+24.1:swap rc == 1 and k
_row_verdict/opnd@+24.1:drop rc == 1
_row_verdict/cmp@+24.1:ne rc == 1
_row_verdict/cmp@+24.1:le rc == 1
_row_verdict/cmp@+24.1:ge rc == 1
_row_verdict/opnd@+24.2:drop k
_row_verdict/and@+26.1:swap rc == 1 and failed
_row_verdict/opnd@+26.1:drop rc == 1
_row_verdict/cmp@+26.1:ne rc == 1
_row_verdict/cmp@+26.1:le rc == 1
_row_verdict/cmp@+26.1:ge rc == 1
_row_verdict/opnd@+26.2:drop failed
_row_verdict/cmp@+28.1:ne rc == 1
_row_verdict/cmp@+28.1:le rc == 1
_row_verdict/cmp@+28.1:ge rc == 1
_row_verdict/not@+30.1:drop not failed
NOT LISTED other-call 17
NOT LISTED subscript 2
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 30
MISSING _row_verdict/test@+4.1:negate
MISSING _row_verdict/test@+7.1:negate
MISSING _row_verdict/cmp@+9.1:in
MISSING _row_verdict/cmp@+11.1:is-not
MISSING _row_verdict/cmp@+13.1:is-not
MISSING _row_verdict/test@+16.1:negate
MISSING _row_verdict/cmp@+18.1:eq
MISSING _row_verdict/cmp@+18.1:lt
MISSING _row_verdict/cmp@+18.1:gt
MISSING _row_verdict/and@+23.1:swap
MISSING _row_verdict/opnd@+23.1:drop
MISSING _row_verdict/cmp@+23.1:ne
MISSING _row_verdict/opnd@+23.2:drop
MISSING _row_verdict/cmp@+23.2:ne
MISSING _row_verdict/and@+24.1:swap
MISSING _row_verdict/opnd@+24.1:drop
MISSING _row_verdict/cmp@+24.1:ne
MISSING _row_verdict/cmp@+24.1:le
MISSING _row_verdict/cmp@+24.1:ge
MISSING _row_verdict/opnd@+24.2:drop
MISSING _row_verdict/and@+26.1:swap
MISSING _row_verdict/opnd@+26.1:drop
MISSING _row_verdict/cmp@+26.1:ne
MISSING _row_verdict/cmp@+26.1:le
MISSING _row_verdict/cmp@+26.1:ge
MISSING _row_verdict/opnd@+26.2:drop
MISSING _row_verdict/cmp@+28.1:ne
MISSING _row_verdict/cmp@+28.1:le
MISSING _row_verdict/cmp@+28.1:ge
MISSING _row_verdict/not@+30.1:drop
CHECK 0 of 30 listed covered, 30 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/06-verification.md; echo "exit $?"
_base_record_verdict/cmp@+3.1:is-not record is None
_base_record_verdict/or@+8.1:swap missing or extra
_base_record_verdict/opnd@+8.1:drop missing
_base_record_verdict/opnd@+8.2:drop extra
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 3
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
MISSING _base_record_verdict/cmp@+3.1:is-not
MISSING _base_record_verdict/or@+8.1:swap
MISSING _base_record_verdict/opnd@+8.1:drop
CHECK 1 of 4 listed covered, 3 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/06-verification.md; echo "exit $?"
_scratch_problem/or@+3.1:swap path == repo or repo in path.parents
_scratch_problem/opnd@+3.1:drop path == repo
_scratch_problem/cmp@+3.1:ne path == repo
_scratch_problem/cmp@+3.1:le path == repo
_scratch_problem/cmp@+3.1:ge path == repo
_scratch_problem/opnd@+3.2:drop repo in path.parents
_scratch_problem/cmp@+3.2:not-in repo in path.parents
_scratch_problem/and@+5.1:swap path.exists() and not path.is_dir()
_scratch_problem/opnd@+5.1:drop path.exists()
_scratch_problem/opnd@+5.2:drop not path.is_dir()
_scratch_problem/not@+5.1:drop not path.is_dir()
_scratch_problem/not@+7.1:drop not path.parent.is_dir()
NOT LISTED other-call 5
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
MISSING _scratch_problem/or@+3.1:swap
MISSING _scratch_problem/cmp@+3.1:ne
MISSING _scratch_problem/cmp@+3.1:le
MISSING _scratch_problem/cmp@+3.1:ge
MISSING _scratch_problem/opnd@+3.2:drop
MISSING _scratch_problem/cmp@+3.2:not-in
MISSING _scratch_problem/and@+5.1:swap
MISSING _scratch_problem/opnd@+5.1:drop
MISSING _scratch_problem/not@+5.1:drop
MISSING _scratch_problem/not@+7.1:drop
CHECK 2 of 12 listed covered, 10 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/06-verification.md; echo "exit $?"
_cap_problem/cmp@+3.1:lt cap <= 0
_cap_problem/cmp@+3.1:gt cap <= 0
_cap_problem/and@+10.1:swap hard != resource.RLIM_INFINITY and hard < cap
_cap_problem/opnd@+10.1:drop hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:eq hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:lt hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:gt hard != resource.RLIM_INFINITY
_cap_problem/opnd@+10.2:drop hard < cap
_cap_problem/cmp@+10.2:le hard < cap
_cap_problem/cmp@+10.2:ge hard < cap
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 10
MISSING _cap_problem/cmp@+3.1:lt
MISSING _cap_problem/cmp@+3.1:gt
MISSING _cap_problem/and@+10.1:swap
MISSING _cap_problem/opnd@+10.1:drop
MISSING _cap_problem/cmp@+10.1:eq
MISSING _cap_problem/cmp@+10.1:lt
MISSING _cap_problem/cmp@+10.1:gt
MISSING _cap_problem/opnd@+10.2:drop
MISSING _cap_problem/cmp@+10.2:le
MISSING _cap_problem/cmp@+10.2:ge
CHECK 0 of 10 listed covered, 10 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/06-verification.md; echo "exit $?"
_read_record/not@+14.1:drop not isinstance(obj, dict)
_read_record/cmp@+16.1:not-in "start" in obj
_read_record/cmp@+18.1:not-in "collected" in obj
_read_record/cmp@+20.1:not-in "memory" in obj
_read_record/or@+21.1:swap not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str)
_read_record/opnd@+21.1:drop not isinstance(obj["memory"], str)
_read_record/not@+21.1:drop not isinstance(obj["memory"], str)
_read_record/opnd@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/not@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/or@+26.1:swap starts != 1 or len(collected) != 1
_read_record/opnd@+26.1:drop starts != 1
_read_record/cmp@+26.1:eq starts != 1
_read_record/cmp@+26.1:lt starts != 1
_read_record/cmp@+26.1:gt starts != 1
_read_record/opnd@+26.2:drop len(collected) != 1
_read_record/cmp@+26.2:eq len(collected) != 1
_read_record/cmp@+26.2:lt len(collected) != 1
_read_record/cmp@+26.2:gt len(collected) != 1
_read_record/or@+28.1:swap not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0])
_read_record/opnd@+28.1:drop not isinstance(collected[0], list)
_read_record/not@+28.1:drop not isinstance(collected[0], list)
_read_record/opnd@+28.2:drop not all(isinstance(n, str) for n in collected[0])
_read_record/not@+28.2:drop not all(isinstance(n, str) for n in collected[0])
NOT LISTED other-call 14
NOT LISTED subscript 7
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 7
CONJUNCTS 23
MISSING _read_record/not@+14.1:drop
MISSING _read_record/cmp@+16.1:not-in
MISSING _read_record/cmp@+18.1:not-in
MISSING _read_record/cmp@+20.1:not-in
MISSING _read_record/or@+21.1:swap
MISSING _read_record/opnd@+21.1:drop
MISSING _read_record/not@+21.1:drop
MISSING _read_record/opnd@+21.2:drop
MISSING _read_record/not@+21.2:drop
MISSING _read_record/or@+26.1:swap
MISSING _read_record/opnd@+26.1:drop
MISSING _read_record/cmp@+26.1:eq
MISSING _read_record/cmp@+26.1:lt
MISSING _read_record/cmp@+26.1:gt
MISSING _read_record/opnd@+26.2:drop
MISSING _read_record/cmp@+26.2:eq
MISSING _read_record/cmp@+26.2:lt
MISSING _read_record/cmp@+26.2:gt
MISSING _read_record/or@+28.1:swap
MISSING _read_record/not@+28.1:drop
MISSING _read_record/opnd@+28.2:drop
MISSING _read_record/not@+28.2:drop
CHECK 1 of 23 listed covered, 22 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r1-s7587rvk/pyc-pf9yel30 python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/06-verification.md; echo "exit $?"
pytest_runtest_makereport/and@+2.1:swap call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)
pytest_runtest_makereport/opnd@+2.1:drop call.excinfo is not None
pytest_runtest_makereport/cmp@+2.1:is call.excinfo is not None
pytest_runtest_makereport/opnd@+2.2:drop isinstance(call.excinfo.value, MemoryError)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
MISSING pytest_runtest_makereport/and@+2.1:swap
MISSING pytest_runtest_makereport/opnd@+2.1:drop
MISSING pytest_runtest_makereport/cmp@+2.1:is
MISSING pytest_runtest_makereport/opnd@+2.2:drop
CHECK 0 of 4 listed covered, 4 missing, 0 unknown
exit 1
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat dac02f1 ec5dd97`: logs/implementation/2026-12-09.md, scripts/_mutants_rec.py, scripts/mutants.py, tests/test_mutants.py, work/140/05-build-report.md; no TRIGGER file or TRIGGER_DIRS path)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (also RI-002, RI-008, RI-009, RI-012, RI-015, RI-018)
- RI-001 (ESCALATED): I re-ran the feasibility measurement (full-suite BASE at the default cap, `BASE exit 0 | 1736 ids`). The constant's comment cites "8 of 8", and the measurements are consistent with it. No "always" claim.
- RI-014 (OPEN): every new test builds its own fixture repo. My runs use a detached worktree and fixture repos, and no result depends on clone depth.
- RI-016 (OPEN): the four near misses that 140 targets are closed (a1m, C1, scratch, M1 shown above), but new survivors on 140's own lines (br04, sp10, sp02/sp05, rr20, cc1, T1) and E1 not KILLED repeat the same pattern: a guardrail row with no killing fixture. This is why the verdict is FAIL.
- RI-017 (OPEN): this 06 holds no HTML comment. I left out the template's comment blocks, so there is no comment opener to leave unclosed.
- Also: RI-002 (probe above, killed), RI-008 (3.11 compile test ran), RI-009 (all paths under my mkdtemp dir; worktree inside it; no git stash), RI-012 (no text matching), RI-015 (env guard on every run, `True <dir>` pasted), RI-018 (the only suite failure is the known 122 line; the 6b deselect is that one id).

## Pipeline line (step 2)
check_pipeline line: `140: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`

Run after this 06 and my `--log` line (`02:01 | I3 | 140 | FAIL | sent to audit: no`) were written; check_pipeline exit 1 (`I3 FAIL: 122, 140`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`), expected in a FAIL round.

## Sent back / sent to Audit
FAIL, round 1. No 07.
- To I1 (revise 04): Problems 1-4. Add a killing fixture for each 140-line survivor: an EXTRA junit id (br04); an existing empty `--scratch` dir run with no SCRATCH line (sp10); `--scratch` = repo root and a sibling that sorts after `repo` (sp02, sp05); `{"collected": "x"}` shape (rr20); a getrlimit fake that answers only for `resource.RLIMIT_AS` (cc1). Add a test shape that kills E1 through the runner (Problem 2) and a teardown MemoryError fixture (T1, c3). Pin c4b or drop it from the docstring. State S3 as equivalent.
- To I2 (rebuild): Problem 5. Build the revised 04, then run every key row again through `scripts/mutants.py` at the new sha.

Round 2 (I3, 2026-12-09 UTC).
Inputs: work/140/request.md, 03, 04 `## Round 2 (2026-12-09, I1, after I3 FAIL round 1)`, 05 `## Test output (round 2, pasted)` (build bf3e3bf), logs/recurring-issues.md, templates/verification.md. Head checked: 8c9e25d (build bf3e3bf + I2's round 2 05 and log line; `git diff --stat bf3e3bf 8c9e25d` lists only logs/implementation/2026-12-09.md and work/140/05-build-report.md). My worktree: `/tmp/scratch/i3-140-r2-b535n68_/wt` (`git worktree add --detach` of 8c9e25d). Every mutant ran at 8c9e25d, which holds both the build and 05.

## I1 audit (round 2)
- 04 round 2 answers 06 round 1 Problems 1-4 one by one. Its Rule trace maps each to a plan line, and no 03 decision is reversed. F1-F7 add a killing fixture for each 140-line survivor I named. R2-C2 (autouse delenv plus the path read once at configure) gives E1 a shape that kills it through the runner. F6/F9 pin the teardown phase. c4b is dropped from the docstring with a reason (item 121). S3 is recorded as equivalent with the C4-order reason.
- F8 and F9/G1 go beyond my asks. Both are labelled I1 additions, and each has a source:
  - F8 (research 7): rc 0 with failed ids must never be KILLED. The source is the 146 R2-C3 every-input bar plus the conftest `pytest_sessionfinish` shape that test_b2r already uses. This was a real hole in the equivalence notes I accepted in round 1 (rv16/rv18/rv22/rv24). I traced the build by hand at L383-L391: rc 0 with k non-empty falls through to `ERROR (exit 0 with 1 failed)`. Under rv16/rv18 it is `KILLED`, which is a false kill. F8 kills all four (my chunks D, E). Accepted.
  - F9 (research 8) pins the plugin reading the record path once. Accepted.
- Problem 6 (I1): one of the four column-0 equivalent reasons (R2-C4) does not hold for every input. `equivalent: _cap_problem/cmp@+10.1:gt` rests on "a real getrlimit returns -1 or a non-negative int". That is true on Python 3.13 but false on Python 3.11, which the project supports (>= 3.10). On 3.11 a hard RLIMIT_AS above 2^63-1 (not infinity) reads as a negative int. Measured with `prlimit --as=18446744073709551614:18446744073709551614` (paste under Tests re-run (round 2)):
  - python3.11 reads the hard limit as `-2`, and python3.13 reads `18446744073709551614`.
  - The build's `_cap_problem(3072000000)` under 3.11 returns `'--mem-cap 3072000000 is above the inherited hard limit -2'`, which means exit 2.
  - cp07 (`hard > RLIM_INFINITY`) returns None, so the run goes on.

  So cp07 is not equivalent, and no fixture kills it. The build's answer is also the wrong one: such a limit is above every cap, yet the build refuses it with a negative number in the text. The refusal is fail-closed, so no false evidence comes out. I1 chooses one of these:
  - (a) Change the code so that any negative hard limit counts as unlimited. RLIM_INFINITY is -1, and on 3.10/3.11 a value of 2^63 or more reads negative, so either way the limit is above the cap. Add a fixture with a fake getrlimit `(1, -2)` that runs. This is my preference.
  - (b) Keep the code and pin the refusal with a fixture.

  Either way the `equivalent:` line goes, or gets a reason that holds on 3.10/3.11.
- Problem 7 (I1): 04 R2-C2 step 2 says "A missing variable at configure is still a KeyError, which is a crash, so the row is ERROR (fail closed, C2). F9 pins this." F9 does not pin it. F9 always sets MUTANTS_RECORD before `pytest_configure`. My probe X1 (`_PATH = os.environ["MUTANTS_RECORD"]` -> `os.environ.get("MUTANTS_RECORD", os.devnull)`, a defaulted value, RI-002 shape) SURVIVED through the runner (chunk B). 05 repeats the claim in its RI-002 line ("F9: ... a missing variable still crashes"). I1 chooses one of these:
  - Add an F9 leg: with MUTANTS_RECORD unset, `pytest_configure(None)` raises KeyError and writes no file. That kills X1.
  - Withdraw the claim from 04/05.

  An unpinned fail-closed claim on the record path is the RI-002/RI-016 pattern this item exists to close. I prefer the leg.
- No other unsourced addition.

## I2 audit (round 2)
- Line by line against 04 round 2:
  - `git diff ec5dd97 bf3e3bf -- scripts/_mutants_rec.py tests/test_mutants.py` matches R2-C1 F1-F9 and R2-C2 steps 1-2: the autouse `_no_inherited_record`; `_fake_getrlimit` with `asked`; the `scratch_root` case; `[new, zzz]`; `test_scratch_existing_dir_used`; `collectedstr`; `test_base_record_verdict_sides`; `test_mem_teardown_phase`; `test_row_exit_0_with_failed_is_error[k, nb]`; and `test_plugin_record_path_fixed_at_configure` via `exec(compile())`.
  - `_PATH` is set in `pytest_configure` and used in `_write`.
  - scripts/mutants.py changes only the c4b docstring sentence: 4 changed lines inside the docstring (05 Check 1). No code line moves, so every round 1 key loc holds, which `conjuncts.py` confirms below (same keys and locs as round 1).
- Deviations 11-17 are small and stated. `_PATH = None` (Dev. 12): a `_write` before configure is `open(None)`, a TypeError, so it fails closed. I accept them.
- Connectivity: `_PATH` has one writer (`pytest_configure`) and one reader (`_write`). The autouse fixture applies to every test in the file. `_fake_getrlimit` is called by cap_hard_below and both test_cap_hard_limit_runs legs. No new function in scripts/.
- Grep reasons in 05: 0 changed hits under ccbot/ and config/ (`git diff --stat dac02f1 8c9e25d -- ccbot config` is empty), and no numeric default in the added scripts/tests lines. `_PATH = None` is not a value used in place of the missing one. Agreed. X1 above is my own probe of the same input, not a grep miss.
- Data-hole edges of the run record: before the first line (missing/empty file, 0 starts) and after the last line (no collected, two collected, second start) are pinned as in round 1. The round 1 gap (a non-list `collected`, rr20) is now pinned by `collectedstr` and KILLED (chunk C).
- RI-012 / item 059: no new text matching. Item 062: N/A. 001 rule text: no rule the person follows changes.
- 05's mutant results agree with mine on every row I re-ran: 23 rows of I2's 111, same outcome and same failed ids. The equivalence reasons I checked:
  - rv19, rv25, rv29 hold. L368 returns for every rc not in (0, 1). `_run` gives None only with `timed_out` True, which L363 returns first. On {0, 1}, `rc >= 1` is `rc == 1`.
  - S3 holds. `_scratch_problem` L218 refuses a missing parent before `main` L466 calls `_make_scratch`. Only a parent deleted between the two calls (a race, not an input) would differ.
  - cp07 does not hold (Problem 6).
- Problem 8 (I2): build the revised 04 (Problems 6-7). Then re-run, through scripts/mutants.py at the new sha, cp07 and every key of a changed `_cap_problem` line, plus X1 (or I1's equivalent of it). The last `## Test output` section must again hold the full key table, so that `conjuncts.py --check` on 05 exits 0.

## Tests re-run (round 2)
Scratch dir for this round: `/tmp/scratch/i3-140-r2-b535n68_` (mkdtemp, prefix `i3-140-r2-`). The pyc dir was made by the same mkdtemp command, prefix `pyc-`, inside it. Every python3/pytest/mutants/conjuncts/check command below carried both variables. Two `python3 -I -` heredocs (stdlib json only) that wrote my rows files from I2's (read-only) row files also carried them.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368
```

Full suite (worktree of 8c9e25d, 03:28:36 to 03:33:44 UTC, run beside mutant chunks A-C):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1746 passed, 1 skipped in 306.90s (0:05:06)
```
These are the same counts as 05 (`1 failed, 1746 passed, 1 skipped`), with 1735 + 11 new ids. The one failure's listing names `I3 FAIL: 122, 140` and `LOOP LIMIT: 122`, with `INCOMPLETE: none` and `UNTRACKED CHANGE: none`. That is the known 122 line (RI-018) plus this item's own pending I3 round.

Python >= 3.10 (items 027, 032): `python3.10` is not on PATH, and `python3.11` is. The compile test ran (not skipped):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 -m pytest -q -p no:cacheprovider -rs tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed in 0.21s
```

check_handoff (03 exists):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/check_handoff.py 140; echo "exit $?"
sources count (unique URLs in 01-research.md): 13
fact-check rows: 77
totals line: 77 rows -> 63 as-is, 4 fixed, 10 removed
PASS
exit 0
```

Problem 6 measurement (cp07 vs the build on Python 3.11 and 3.13). I made scratch copies of scripts/ at 8c9e25d: `orig`, and `mut` with the cp07 line. The repo was not touched.
```
$ diff /tmp/scratch/i3-140-r2-b535n68_/cp07/orig/mutants.py /tmp/scratch/i3-140-r2-b535n68_/cp07/mut/mutants.py
206c206
<     if hard != resource.RLIM_INFINITY and hard < cap:
---
>     if hard > resource.RLIM_INFINITY and hard < cap:
$ for v in orig mut; do for py in python3.11 python3; do echo "$v $py: $(PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 prlimit --as=18446744073709551614:18446744073709551614 $py -c "import sys,resource; sys.path.insert(0,'/tmp/scratch/i3-140-r2-b535n68_/cp07/$v'); import mutants; print(resource.getrlimit(resource.RLIMIT_AS)[1], repr(mutants._cap_problem(3072000000)))" 2>&1 | tail -1)"; done; done
orig python3.11: -2 '--mem-cap 3072000000 is above the inherited hard limit -2'
orig python3: 18446744073709551614 None
mut python3.11: -2 None
mut python3: 18446744073709551614 None
```
(`python3` is 3.13.18. `RLIM_INFINITY` is -1 on both.)

Mutants: my own runner, six runs of 4 rows at 8c9e25d, `--paths tests/test_mutants.py`, default cap, no `ulimit`. The rows are:
- the 5 survivors: rv19, rv25, rv29, cp07, S3;
- the 14 rows that 04 round 2 expected to become KILLED: br04, br5, sp02, sp05, sp10, rr20, cc1, rv16, rv18, rv22, rv24, E1, T1, G1;
- the request's guardrail rows a1m, C1, S1, M1;
- my own probe X1 (Problem 7).

The row texts are copied unchanged from I2's rows files, plus X1. The rows files are `/tmp/scratch/i3-140-r2-b535n68_/gen/chunk-A.json` to `chunk-F.json`. A-C ran in parallel from 03:28:55 to 03:36:12 UTC, and D-F from 03:36:20 to 03:43:34 UTC. 05's runs are quoted in prose only: 28 runs, each `BASE exit 0 | 109 ids | bf3e3bf0e54f`, with 111 rows, 106 KILLED and 5 SURVIVED.

Chunk A (03:28:55 to 03:36:12 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/mutants.py --ref 8c9e25d --rows /tmp/scratch/i3-140-r2-b535n68_/gen/chunk-A.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r2-b535n68_/mut-A --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r2-b535n68_/mut-A
REF 8c9e25d = 8c9e25d462cd50ea87018579a9a504ea81a3c8a4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8c9e25d462cd:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == 8c9e25d462cd:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8c9e25d462cd:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == 8c9e25d462cd:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-A/tmpkx68ry2x/pyc-base-fzpk0_fq
BASE exit 0 | 109 ids | 8c9e25d462cd | 109 passed, 0 skipped
rv19 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-A/tmpkx68ry2x/pyc-0-mc8ts8qc
RESTORED scripts/mutants.py sha256 6579cb115c90
rv25 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-A/tmpkx68ry2x/pyc-1-m85k4lzm
RESTORED scripts/mutants.py sha256 6579cb115c90
rv29 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-A/tmpkx68ry2x/pyc-2-x88591o4
RESTORED scripts/mutants.py sha256 6579cb115c90
cp07 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-A/tmpkx68ry2x/pyc-3-lp870kne
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants rc 0
```

Mutant base: 109 ids at 8c9e25d462cd
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| _row_verdict/cmp@+24.1:ge | rv19 | `rc == 1` -> `>=` (KILLED line) | SURVIVED | none |
| _row_verdict/cmp@+26.1:ge | rv25 | `rc == 1` -> `>=` (failed-only line) | SURVIVED | none |
| _row_verdict/cmp@+28.1:ge | rv29 | `rc == 1` -> `>=` (exit-1-0-failed line) | SURVIVED | none |
| _cap_problem/cmp@+10.1:gt | cp07 | `hard != RLIM_INFINITY` -> `>` | SURVIVED | none |

Chunk B (03:28:55 to 03:36:12 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/mutants.py --ref 8c9e25d --rows /tmp/scratch/i3-140-r2-b535n68_/gen/chunk-B.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r2-b535n68_/mut-B --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r2-b535n68_/mut-B
REF 8c9e25d = 8c9e25d462cd50ea87018579a9a504ea81a3c8a4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8c9e25d462cd:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == 8c9e25d462cd:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == 8c9e25d462cd:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8c9e25d462cd:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == 8c9e25d462cd:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-B/tmpu5t0sypa/pyc-base-f68x835u
BASE exit 0 | 109 ids | 8c9e25d462cd | 109 passed, 0 skipped
S3 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-B/tmpu5t0sypa/pyc-0-o3v03baf
RESTORED scripts/mutants.py sha256 6579cb115c90
X1 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-B/tmpu5t0sypa/pyc-1-_hfq9szm
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
br04 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-B/tmpu5t0sypa/pyc-2-i_7qmsu0
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
RESTORED scripts/mutants.py sha256 6579cb115c90
br5 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-B/tmpu5t0sypa/pyc-3-5u_p2_a9
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants rc 0
```

Mutant base: 109 ids at 8c9e25d462cd
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| S3 | S3 | `mkdir(exist_ok=True)` -> `parents=True` | SURVIVED | none |
| X1 | X1 | I3 probe (RI-002 shape): `_PATH = os.environ["MUTANTS_RECORD"]` -> `os.environ.get("MUTANTS_RECORD", os.devnull)` (scripts/_mutants_rec.py) | SURVIVED | none |
| _base_record_verdict/opnd@+8.2:drop | br04 | drop `extra` | KILLED | test_base_record_verdict_sides[extra] |
| br5 | br5 | _base_record_verdict EXTRA side: `set(base) - collected` -> `collected - set(base)` | KILLED | test_6a_abort_shapes[i], test_6a_abort_shapes[ii], test_6a_abort_shapes[iii], test_base_record_verdict_sides[both], test_base_record_verdict_sides[extra], test_base_record_verdict_sides[missing], test_x_base_ids_differ_from_collection |

Chunk C (03:28:55 to 03:36:12 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/mutants.py --ref 8c9e25d --rows /tmp/scratch/i3-140-r2-b535n68_/gen/chunk-C.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r2-b535n68_/mut-C --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r2-b535n68_/mut-C
REF 8c9e25d = 8c9e25d462cd50ea87018579a9a504ea81a3c8a4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8c9e25d462cd:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == 8c9e25d462cd:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8c9e25d462cd:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == 8c9e25d462cd:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-C/tmpqask_kc7/pyc-base-qcqidr1u
BASE exit 0 | 109 ids | 8c9e25d462cd | 109 passed, 0 skipped
sp02 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-C/tmpqask_kc7/pyc-0-5tl9jx4u
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
RESTORED scripts/mutants.py sha256 6579cb115c90
sp05 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-C/tmpqask_kc7/pyc-1-wsdx_cx1
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 6579cb115c90
sp10 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-C/tmpqask_kc7/pyc-2-7t23coyz
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
rr20 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-C/tmpqask_kc7/pyc-3-j8bo9vq0
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants rc 0
```

Mutant base: 109 ids at 8c9e25d462cd
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| _scratch_problem/opnd@+3.1:drop | sp02 | drop `path == repo` | KILLED | test_o_setup_refusals[scratch_root] |
| _scratch_problem/cmp@+3.1:ge | sp05 | `path == repo` -> `>=` | KILLED | test_scratch_created[zzz] |
| _scratch_problem/opnd@+5.2:drop | sp10 | drop `not path.is_dir()` | KILLED | test_scratch_existing_dir_used |
| _read_record/opnd@+28.1:drop | rr20 | drop `not isinstance(collected[0], list)` | KILLED | test_read_record_shapes |

Chunk D (03:36:20 to 03:43:34 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/mutants.py --ref 8c9e25d --rows /tmp/scratch/i3-140-r2-b535n68_/gen/chunk-D.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r2-b535n68_/mut-D --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r2-b535n68_/mut-D
REF 8c9e25d = 8c9e25d462cd50ea87018579a9a504ea81a3c8a4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8c9e25d462cd:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == 8c9e25d462cd:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8c9e25d462cd:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == 8c9e25d462cd:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-D/tmpxsp1qs8p/pyc-base-2a5i4756
BASE exit 0 | 109 ids | 8c9e25d462cd | 109 passed, 0 skipped
cc1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-D/tmpxsp1qs8p/pyc-0-9jxq4d0d
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv16 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-D/tmpxsp1qs8p/pyc-1-mi674kcf
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv18 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-D/tmpxsp1qs8p/pyc-2-mzu8bbb5
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv22 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-D/tmpxsp1qs8p/pyc-3-t4dj2tgt
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants rc 0
```

Mutant base: 109 ids at 8c9e25d462cd
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| cc1 | cc1 | _cap_problem other-call: `getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA` | KILLED | test_cap_hard_limit_runs[equal], test_cap_hard_limit_runs[infinity], test_o_setup_refusals[cap_hard_below] |
| _row_verdict/opnd@+24.1:drop | rv16 | drop `rc == 1` (KILLED line) | KILLED | test_row_exit_0_with_failed_is_error[k] |
| _row_verdict/cmp@+24.1:le | rv18 | `rc == 1` -> `<=` (KILLED line) | KILLED | test_row_exit_0_with_failed_is_error[k] |
| _row_verdict/opnd@+26.1:drop | rv22 | drop `rc == 1` (failed-only line) | KILLED | test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |

Chunk E (03:36:20 to 03:43:27 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/mutants.py --ref 8c9e25d --rows /tmp/scratch/i3-140-r2-b535n68_/gen/chunk-E.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r2-b535n68_/mut-E --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r2-b535n68_/mut-E
REF 8c9e25d = 8c9e25d462cd50ea87018579a9a504ea81a3c8a4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8c9e25d462cd:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == 8c9e25d462cd:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == 8c9e25d462cd:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8c9e25d462cd:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == 8c9e25d462cd:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-E/tmp3ph9mn1c/pyc-base-xe4_ei97
BASE exit 0 | 109 ids | 8c9e25d462cd | 109 passed, 0 skipped
rv24 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-E/tmp3ph9mn1c/pyc-0-tv4869u2
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 6579cb115c90
E1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-E/tmp3ph9mn1c/pyc-1-d9g39g2w
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
RESTORED scripts/mutants.py sha256 6579cb115c90
T1 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-E/tmp3ph9mn1c/pyc-2-roxw2lid
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
G1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-E/tmp3ph9mn1c/pyc-3-v3ex29d_
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
ROWS 4
mutants rc 0
```

Mutant base: 109 ids at 8c9e25d462cd
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| _row_verdict/cmp@+26.1:le | rv24 | `rc == 1` -> `<=` (failed-only line) | KILLED | test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| E1 | E1 | `MUTANTS_RECORD` set with setdefault | KILLED | test_m3_inherited_record_env_is_replaced |
| T1 | T1 | hook skips `call.when == "teardown"` | KILLED | test_mem_teardown_phase, test_plugin_record_path_fixed_at_configure |
| G1 | G1 | `_write` reads `os.environ["MUTANTS_RECORD"]` again (`open(_PATH,` -> `open(os.environ[...],`) | KILLED | test_plugin_record_path_fixed_at_configure |

Chunk F (03:36:20 to 03:43:27 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/mutants.py --ref 8c9e25d --rows /tmp/scratch/i3-140-r2-b535n68_/gen/chunk-F.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r2-b535n68_/mut-F --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r2-b535n68_/mut-F
REF 8c9e25d = 8c9e25d462cd50ea87018579a9a504ea81a3c8a4
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8c9e25d462cd:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == 8c9e25d462cd:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8c9e25d462cd:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == 8c9e25d462cd:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-F/tmp1w3qgjvm/pyc-base-opwglxw8
BASE exit 0 | 109 ids | 8c9e25d462cd | 109 passed, 0 skipped
a1m KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-F/tmp1w3qgjvm/pyc-0-it_i94al
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 6579cb115c90
C1 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-F/tmp1w3qgjvm/pyc-1-f3526x6x
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
S1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-F/tmp1w3qgjvm/pyc-2-kocse2fy
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
M1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i3-140-r2-b535n68_/mut-F/tmp1w3qgjvm/pyc-3-s0zczdv4
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants rc 0
```

Mutant base: 109 ids at 8c9e25d462cd
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| a1m | a1m | `if set(results) != set(base):` -> `if set(base) - set(results):` (132 A1 a1m) | KILLED | test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |
| C1 | C1 | collection compare disabled (`if missing or extra:` -> `if False:`) | KILLED | test_6a_abort_shapes[i], test_6a_abort_shapes[ii], test_6a_abort_shapes[iii], test_base_record_verdict_sides[both], test_base_record_verdict_sides[extra], test_base_record_verdict_sides[missing], test_x_base_ids_differ_from_collection |
| S1 | S1 | mkdir dropped, the old `is not a directory` refusal restored (_make_scratch) | KILLED | test_scratch_created[new], test_scratch_created[zzz], test_scratch_existing_dir_used |
| M1 | M1 | memory branch dropped (`if memory:` -> `if False:`) | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |

Results: 24 rows in 6 runs. Every BASE is `109 ids`, and every run exited 0. 18 KILLED and 6 SURVIVED (rv19, rv25, rv29, cp07, S3, X1). On the 23 rows that 05 also ran, the outcome and the failed ids equal 05's. The survivors:
- rv19, rv25, rv29 and S3 are equivalent for the reasons checked above.
- cp07 is not equivalent (Problem 6).
- X1 is unpinned (Problem 7).

The bug guardrails still catch the original errors at 8c9e25d: a1m (132 A1 F1), C1 (131 I3 hook/setup abort), S1 (132 A1 F2 missing --scratch) and M1 (139 memory) are all KILLED above. The request's "a row hitting the memory cap is ERROR, not KILLED" now holds for setup, call and teardown (M1 also fails test_mem_teardown_phase).

RI-002 (default put back, scratch worktree via the runner, never the repo): X1 above. A missing MUTANTS_RECORD defaulted to os.devnull fails 0 of 109 tests (Problem 7). Round 1's probe on `_base_record_verdict` (1 failed) is on a line that did not change.

RI-001 (feasibility): round 2 adds no filter, window or limit rule. The default cap's numbers are unchanged: 03 "8 of 8", plus full-suite BASE 2 of 2 (05 r1 Check 5, my round 1 6b). My full suite above ran under no outer cap and is not a cap measurement. Problem 6 is about reading the inherited limit, not about the default's value.

Compound checks (04): conjuncts.py `--check` on 05, re-run by me, whole output. All six exit 0. The cp07 key counts as covered only through the `equivalent:` line that Problem 6 disputes:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/05-build-report.md; echo "exit $?"
_row_verdict/test@+4.1:negate timed_out
_row_verdict/test@+7.1:negate memory
_row_verdict/cmp@+9.1:in rc not in (0, 1)
_row_verdict/cmp@+11.1:is-not results is None
_row_verdict/cmp@+13.1:is-not record is None
_row_verdict/test@+16.1:negate errors
_row_verdict/cmp@+18.1:eq set(results) != set(base)
_row_verdict/cmp@+18.1:lt set(results) != set(base)
_row_verdict/cmp@+18.1:gt set(results) != set(base)
_row_verdict/and@+23.1:swap s == "failed" and base[(c, n)] == "passed"
_row_verdict/opnd@+23.1:drop s == "failed"
_row_verdict/cmp@+23.1:ne s == "failed"
_row_verdict/opnd@+23.2:drop base[(c, n)] == "passed"
_row_verdict/cmp@+23.2:ne base[(c, n)] == "passed"
_row_verdict/and@+24.1:swap rc == 1 and k
_row_verdict/opnd@+24.1:drop rc == 1
_row_verdict/cmp@+24.1:ne rc == 1
_row_verdict/cmp@+24.1:le rc == 1
_row_verdict/cmp@+24.1:ge rc == 1
_row_verdict/opnd@+24.2:drop k
_row_verdict/and@+26.1:swap rc == 1 and failed
_row_verdict/opnd@+26.1:drop rc == 1
_row_verdict/cmp@+26.1:ne rc == 1
_row_verdict/cmp@+26.1:le rc == 1
_row_verdict/cmp@+26.1:ge rc == 1
_row_verdict/opnd@+26.2:drop failed
_row_verdict/cmp@+28.1:ne rc == 1
_row_verdict/cmp@+28.1:le rc == 1
_row_verdict/cmp@+28.1:ge rc == 1
_row_verdict/not@+30.1:drop not failed
NOT LISTED other-call 17
NOT LISTED subscript 2
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 30
CHECK 30 of 30 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/05-build-report.md; echo "exit $?"
_base_record_verdict/cmp@+3.1:is-not record is None
_base_record_verdict/or@+8.1:swap missing or extra
_base_record_verdict/opnd@+8.1:drop missing
_base_record_verdict/opnd@+8.2:drop extra
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 3
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/05-build-report.md; echo "exit $?"
_scratch_problem/or@+3.1:swap path == repo or repo in path.parents
_scratch_problem/opnd@+3.1:drop path == repo
_scratch_problem/cmp@+3.1:ne path == repo
_scratch_problem/cmp@+3.1:le path == repo
_scratch_problem/cmp@+3.1:ge path == repo
_scratch_problem/opnd@+3.2:drop repo in path.parents
_scratch_problem/cmp@+3.2:not-in repo in path.parents
_scratch_problem/and@+5.1:swap path.exists() and not path.is_dir()
_scratch_problem/opnd@+5.1:drop path.exists()
_scratch_problem/opnd@+5.2:drop not path.is_dir()
_scratch_problem/not@+5.1:drop not path.is_dir()
_scratch_problem/not@+7.1:drop not path.parent.is_dir()
NOT LISTED other-call 5
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/05-build-report.md; echo "exit $?"
_cap_problem/cmp@+3.1:lt cap <= 0
_cap_problem/cmp@+3.1:gt cap <= 0
_cap_problem/and@+10.1:swap hard != resource.RLIM_INFINITY and hard < cap
_cap_problem/opnd@+10.1:drop hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:eq hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:lt hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:gt hard != resource.RLIM_INFINITY
_cap_problem/opnd@+10.2:drop hard < cap
_cap_problem/cmp@+10.2:le hard < cap
_cap_problem/cmp@+10.2:ge hard < cap
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 10
CHECK 10 of 10 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/05-build-report.md; echo "exit $?"
_read_record/not@+14.1:drop not isinstance(obj, dict)
_read_record/cmp@+16.1:not-in "start" in obj
_read_record/cmp@+18.1:not-in "collected" in obj
_read_record/cmp@+20.1:not-in "memory" in obj
_read_record/or@+21.1:swap not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str)
_read_record/opnd@+21.1:drop not isinstance(obj["memory"], str)
_read_record/not@+21.1:drop not isinstance(obj["memory"], str)
_read_record/opnd@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/not@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/or@+26.1:swap starts != 1 or len(collected) != 1
_read_record/opnd@+26.1:drop starts != 1
_read_record/cmp@+26.1:eq starts != 1
_read_record/cmp@+26.1:lt starts != 1
_read_record/cmp@+26.1:gt starts != 1
_read_record/opnd@+26.2:drop len(collected) != 1
_read_record/cmp@+26.2:eq len(collected) != 1
_read_record/cmp@+26.2:lt len(collected) != 1
_read_record/cmp@+26.2:gt len(collected) != 1
_read_record/or@+28.1:swap not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0])
_read_record/opnd@+28.1:drop not isinstance(collected[0], list)
_read_record/not@+28.1:drop not isinstance(collected[0], list)
_read_record/opnd@+28.2:drop not all(isinstance(n, str) for n in collected[0])
_read_record/not@+28.2:drop not all(isinstance(n, str) for n in collected[0])
NOT LISTED other-call 14
NOT LISTED subscript 7
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 7
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/05-build-report.md; echo "exit $?"
pytest_runtest_makereport/and@+2.1:swap call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)
pytest_runtest_makereport/opnd@+2.1:drop call.excinfo is not None
pytest_runtest_makereport/cmp@+2.1:is call.excinfo is not None
pytest_runtest_makereport/opnd@+2.2:drop isinstance(call.excinfo.value, MemoryError)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
```
conjuncts.py `--check` on this 06, run after this file was written, whole output. This round re-runs the survivors and a sample of the newly KILLED rows (24 rows), not every key, so a check that exits 1 here lists the keys I did not re-run. 05 holds the full key coverage, and its six checks exit 0 above.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_row_verdict/test@+4.1:negate timed_out
_row_verdict/test@+7.1:negate memory
_row_verdict/cmp@+9.1:in rc not in (0, 1)
_row_verdict/cmp@+11.1:is-not results is None
_row_verdict/cmp@+13.1:is-not record is None
_row_verdict/test@+16.1:negate errors
_row_verdict/cmp@+18.1:eq set(results) != set(base)
_row_verdict/cmp@+18.1:lt set(results) != set(base)
_row_verdict/cmp@+18.1:gt set(results) != set(base)
_row_verdict/and@+23.1:swap s == "failed" and base[(c, n)] == "passed"
_row_verdict/opnd@+23.1:drop s == "failed"
_row_verdict/cmp@+23.1:ne s == "failed"
_row_verdict/opnd@+23.2:drop base[(c, n)] == "passed"
_row_verdict/cmp@+23.2:ne base[(c, n)] == "passed"
_row_verdict/and@+24.1:swap rc == 1 and k
_row_verdict/opnd@+24.1:drop rc == 1
_row_verdict/cmp@+24.1:ne rc == 1
_row_verdict/cmp@+24.1:le rc == 1
_row_verdict/cmp@+24.1:ge rc == 1
_row_verdict/opnd@+24.2:drop k
_row_verdict/and@+26.1:swap rc == 1 and failed
_row_verdict/opnd@+26.1:drop rc == 1
_row_verdict/cmp@+26.1:ne rc == 1
_row_verdict/cmp@+26.1:le rc == 1
_row_verdict/cmp@+26.1:ge rc == 1
_row_verdict/opnd@+26.2:drop failed
_row_verdict/cmp@+28.1:ne rc == 1
_row_verdict/cmp@+28.1:le rc == 1
_row_verdict/cmp@+28.1:ge rc == 1
_row_verdict/not@+30.1:drop not failed
NOT LISTED other-call 17
NOT LISTED subscript 2
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 30
MISSING _row_verdict/test@+4.1:negate
MISSING _row_verdict/test@+7.1:negate
MISSING _row_verdict/cmp@+9.1:in
MISSING _row_verdict/cmp@+11.1:is-not
MISSING _row_verdict/cmp@+13.1:is-not
MISSING _row_verdict/test@+16.1:negate
MISSING _row_verdict/cmp@+18.1:eq
MISSING _row_verdict/cmp@+18.1:lt
MISSING _row_verdict/cmp@+18.1:gt
MISSING _row_verdict/and@+23.1:swap
MISSING _row_verdict/opnd@+23.1:drop
MISSING _row_verdict/cmp@+23.1:ne
MISSING _row_verdict/opnd@+23.2:drop
MISSING _row_verdict/cmp@+23.2:ne
MISSING _row_verdict/and@+24.1:swap
MISSING _row_verdict/cmp@+24.1:ne
MISSING _row_verdict/opnd@+24.2:drop
MISSING _row_verdict/and@+26.1:swap
MISSING _row_verdict/cmp@+26.1:ne
MISSING _row_verdict/opnd@+26.2:drop
MISSING _row_verdict/cmp@+28.1:ne
MISSING _row_verdict/cmp@+28.1:le
MISSING _row_verdict/not@+30.1:drop
CHECK 7 of 30 listed covered, 23 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_base_record_verdict/cmp@+3.1:is-not record is None
_base_record_verdict/or@+8.1:swap missing or extra
_base_record_verdict/opnd@+8.1:drop missing
_base_record_verdict/opnd@+8.2:drop extra
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 3
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
MISSING _base_record_verdict/cmp@+3.1:is-not
MISSING _base_record_verdict/or@+8.1:swap
MISSING _base_record_verdict/opnd@+8.1:drop
CHECK 1 of 4 listed covered, 3 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_scratch_problem/or@+3.1:swap path == repo or repo in path.parents
_scratch_problem/opnd@+3.1:drop path == repo
_scratch_problem/cmp@+3.1:ne path == repo
_scratch_problem/cmp@+3.1:le path == repo
_scratch_problem/cmp@+3.1:ge path == repo
_scratch_problem/opnd@+3.2:drop repo in path.parents
_scratch_problem/cmp@+3.2:not-in repo in path.parents
_scratch_problem/and@+5.1:swap path.exists() and not path.is_dir()
_scratch_problem/opnd@+5.1:drop path.exists()
_scratch_problem/opnd@+5.2:drop not path.is_dir()
_scratch_problem/not@+5.1:drop not path.is_dir()
_scratch_problem/not@+7.1:drop not path.parent.is_dir()
NOT LISTED other-call 5
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
MISSING _scratch_problem/or@+3.1:swap
MISSING _scratch_problem/cmp@+3.1:ne
MISSING _scratch_problem/cmp@+3.1:le
MISSING _scratch_problem/opnd@+3.2:drop
MISSING _scratch_problem/cmp@+3.2:not-in
MISSING _scratch_problem/and@+5.1:swap
MISSING _scratch_problem/opnd@+5.1:drop
MISSING _scratch_problem/not@+5.1:drop
MISSING _scratch_problem/not@+7.1:drop
CHECK 3 of 12 listed covered, 9 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_cap_problem/cmp@+3.1:lt cap <= 0
_cap_problem/cmp@+3.1:gt cap <= 0
_cap_problem/and@+10.1:swap hard != resource.RLIM_INFINITY and hard < cap
_cap_problem/opnd@+10.1:drop hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:eq hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:lt hard != resource.RLIM_INFINITY
_cap_problem/cmp@+10.1:gt hard != resource.RLIM_INFINITY
_cap_problem/opnd@+10.2:drop hard < cap
_cap_problem/cmp@+10.2:le hard < cap
_cap_problem/cmp@+10.2:ge hard < cap
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 10
MISSING _cap_problem/cmp@+3.1:lt
MISSING _cap_problem/cmp@+3.1:gt
MISSING _cap_problem/and@+10.1:swap
MISSING _cap_problem/opnd@+10.1:drop
MISSING _cap_problem/cmp@+10.1:eq
MISSING _cap_problem/cmp@+10.1:lt
MISSING _cap_problem/opnd@+10.2:drop
MISSING _cap_problem/cmp@+10.2:le
MISSING _cap_problem/cmp@+10.2:ge
CHECK 1 of 10 listed covered, 9 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/mutants.py _read_record --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_read_record/not@+14.1:drop not isinstance(obj, dict)
_read_record/cmp@+16.1:not-in "start" in obj
_read_record/cmp@+18.1:not-in "collected" in obj
_read_record/cmp@+20.1:not-in "memory" in obj
_read_record/or@+21.1:swap not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str)
_read_record/opnd@+21.1:drop not isinstance(obj["memory"], str)
_read_record/not@+21.1:drop not isinstance(obj["memory"], str)
_read_record/opnd@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/not@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/or@+26.1:swap starts != 1 or len(collected) != 1
_read_record/opnd@+26.1:drop starts != 1
_read_record/cmp@+26.1:eq starts != 1
_read_record/cmp@+26.1:lt starts != 1
_read_record/cmp@+26.1:gt starts != 1
_read_record/opnd@+26.2:drop len(collected) != 1
_read_record/cmp@+26.2:eq len(collected) != 1
_read_record/cmp@+26.2:lt len(collected) != 1
_read_record/cmp@+26.2:gt len(collected) != 1
_read_record/or@+28.1:swap not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0])
_read_record/opnd@+28.1:drop not isinstance(collected[0], list)
_read_record/not@+28.1:drop not isinstance(collected[0], list)
_read_record/opnd@+28.2:drop not all(isinstance(n, str) for n in collected[0])
_read_record/not@+28.2:drop not all(isinstance(n, str) for n in collected[0])
NOT LISTED other-call 14
NOT LISTED subscript 7
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 7
CONJUNCTS 23
MISSING _read_record/not@+14.1:drop
MISSING _read_record/cmp@+16.1:not-in
MISSING _read_record/cmp@+18.1:not-in
MISSING _read_record/cmp@+20.1:not-in
MISSING _read_record/or@+21.1:swap
MISSING _read_record/opnd@+21.1:drop
MISSING _read_record/not@+21.1:drop
MISSING _read_record/opnd@+21.2:drop
MISSING _read_record/not@+21.2:drop
MISSING _read_record/or@+26.1:swap
MISSING _read_record/opnd@+26.1:drop
MISSING _read_record/cmp@+26.1:eq
MISSING _read_record/cmp@+26.1:lt
MISSING _read_record/cmp@+26.1:gt
MISSING _read_record/opnd@+26.2:drop
MISSING _read_record/cmp@+26.2:eq
MISSING _read_record/cmp@+26.2:lt
MISSING _read_record/cmp@+26.2:gt
MISSING _read_record/or@+28.1:swap
MISSING _read_record/not@+28.1:drop
MISSING _read_record/opnd@+28.2:drop
MISSING _read_record/not@+28.2:drop
CHECK 1 of 23 listed covered, 22 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r2-b535n68_/pyc-dh8a6368 python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
pytest_runtest_makereport/and@+2.1:swap call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)
pytest_runtest_makereport/opnd@+2.1:drop call.excinfo is not None
pytest_runtest_makereport/cmp@+2.1:is call.excinfo is not None
pytest_runtest_makereport/opnd@+2.2:drop isinstance(call.excinfo.value, MemoryError)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
MISSING pytest_runtest_makereport/and@+2.1:swap
MISSING pytest_runtest_makereport/opnd@+2.1:drop
MISSING pytest_runtest_makereport/cmp@+2.1:is
MISSING pytest_runtest_makereport/opnd@+2.2:drop
CHECK 0 of 4 listed covered, 4 missing, 0 unknown
exit 1
```

## Real-data effect (round 2)
not required (`git diff --stat dac02f1 8c9e25d -- ccbot config` is empty; `git diff --stat ec5dd97 bf3e3bf` lists scripts/_mutants_rec.py, scripts/mutants.py, tests/test_mutants.py and work/ and logs/ files only; no TRIGGER file or TRIGGER_DIRS path)

## Recurring issues checked (round 2)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (also RI-002, RI-006, RI-007, RI-008, RI-009, RI-012, RI-015, RI-018)
- RI-001 (ESCALATED): no new filter or limit rule. The cap's dated counts are unchanged (above). The one "always"-type claim checked is cp07's "a real getrlimit returns -1 or a non-negative int", and it fails on 3.11 (Problem 6).
- RI-014 (OPEN): every new test builds its own fixture repo or is a unit test. My runs use a detached worktree, and no result depends on clone depth.
- RI-016 (OPEN): every 140-line survivor I named in round 1 is now KILLED through the runner (br04, sp02, sp05, sp10, rr20, cc1, T1), and so are E1, G1 and br5. Two gaps remain of the same kind: an equivalent reason that does not hold for every input (cp07, Problem 6) and an unpinned fail-closed claim (X1, Problem 7). This is why the verdict is FAIL.
- RI-017 (OPEN): this round adds no HTML comment to this file.
- Also:
  - RI-002: the X1 probe above.
  - RI-006: every `Mutant base:` / `Mutant rows:` line is generated from the runner's fenced BASE/ROWS lines by a script, not typed.
  - RI-007: nothing committed except this 06 and my log line via commit_step.py.
  - RI-008: the 3.11 compile test ran, and the 3.11 measurement found Problem 6.
  - RI-009: everything is under my mkdtemp dir, with the worktree inside it, and no git stash. I2's scratch dir was only read, to copy row texts.
  - RI-012: no text matching added.
  - RI-015: both variables on every run, with `True <dir>` pasted.
  - RI-018: the only suite failure is the known 122 line plus this item's pending round.

## Pipeline line (round 2)
check_pipeline line: `140: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`

Run after this 06 and my `--log` line were written (`03:45 | I3 | 140 | FAIL | sent to audit: no`). check_pipeline exits 1, with `I3 FAIL: 122, 140`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `UNCOMMITTED STEP: none`, `STASH: none` and `SKIPPED: none`. That is expected in a FAIL round.

## Sent back / sent to Audit (round 2)
FAIL, round 2. No 07.
- To I1 (revise 04):
  - Problem 6: cp07 is not equivalent on Python 3.11 (measured). Either treat any negative hard limit as unlimited, with a fake-getrlimit `(1, -2)` fixture that runs (my preference), or pin the refusal with a fixture. Then drop the `equivalent: _cap_problem/cmp@+10.1:gt` line, or give it a reason that holds on 3.10/3.11.
  - Problem 7: add an F9 leg (MUTANTS_RECORD unset -> `pytest_configure(None)` raises KeyError and writes no file) that kills X1, or withdraw the "F9 pins this" claim from 04 R2-C2 and 05's RI-002 line.
- To I2 (rebuild): Problem 8. Build the revised 04. Re-run cp07, the keys of any changed `_cap_problem` line and X1 through scripts/mutants.py at the new sha. Keep the full key table in the last `## Test output` section, so that `conjuncts.py --check` on 05 still exits 0.
- Everything else in round 2 is verified and needs no change: F1-F9, the autouse fixture, the plugin path read once, c4b dropped, S3/rv19/rv25/rv29 equivalent, E1/T1/G1 KILLED, the suite at 1746 passed.

Round 3 (I3, 2026-12-09 UTC).
Inputs: work/140/request.md, 03, 04 `## Round 3 (2026-12-09, I1, after I3 FAIL round 2)` (faad586), 05 `## Test output (round 3, pasted)` (build b21b5cf, 05 and I2 log line 82ef7d6), logs/recurring-issues.md, templates/verification.md. Head checked: 82ef7d6. `git diff --stat b21b5cf 82ef7d6` lists only logs/implementation/2026-12-09.md and work/140/05-build-report.md, so 82ef7d6 holds the build and its 05 (item 053). My worktrees: `/tmp/scratch/i3-140-r3-hjct_sx3/wt` (suite, compile test, conjuncts) and `/tmp/scratch/i3-140-r3-hjct_sx3/wt2` (the [neg2] probe), both `git worktree add --detach` of 82ef7d6. No git stash anywhere.

## I1 audit (round 3)
- 04 round 3 answers 06 round 2 Problems 6 and 7 and nothing else, as a last-round section should. Its Rule trace maps P6 to R3-C1, P7 to R3-C2 and P8 to checks 5-6. No 03 decision is reversed: Decision 5 (a hard limit below the cap is refused, equal or unlimited runs) is kept, and R3-C1 only makes "unlimited" cover every negative read.
- R3-C1 is my round 2 option (a). Its source is my own measurement (06 round 2) plus CPython gh-137044, which I1 read through a mirror. I do not rely on the mirror: I measured the same thing again below (3.11 reads -2). Research 10 (`hard >= 0` does not depend on the value of RLIM_INFINITY) is reasoning, and it is correct: for an RLIM_INFINITY of 2^64-1, `hard < cap` is False.
- `cap_hard_zero` is an I1 addition with a reason (only it tells `>= 0` from `> 0`), and Z1/Z2 are the int-constant rows for the new `0`. Both are sourced in the plan. No unsourced addition.
- R3-C2 is the F10 leg I asked for. The claim is reworded to what F10 pins (c13): "no runner verdict is claimed". That is exact. Under the runner the variable is always assigned (c10, E1 KILLED).
- The "Not claimed" bullet (a `--mem-cap` of 2^63 or more) is a stated limit, not a gap. Such a cap is 8 EiB, and the request does not ask for it.

## I2 audit (round 3)
- Line by line against 04 round 3. `git diff bf3e3bf b21b5cf -- scripts/ tests/`:
  - scripts/mutants.py: the docstring clause and the comment plus `if hard >= 0 and hard < cap:`, byte for byte as R3-C1.
  - tests/test_mutants.py: `cap_hard_zero` (fake 0, the exact want text, the `asked` check widened), `[neg2]` (`h = -2` via the dict), and F10 as R3-C2 (exec, delenv, chdir, `pytest.raises(KeyError)`, `_PATH is None`, empty tmp_path).
  - scripts/_mutants_rec.py: no diff. Nothing under ccbot/ or config/ (`git diff --stat dac02f1 82ef7d6 -- ccbot config` is empty).
- Deviations 18-21 are stated and small. Dev. 19 (the container restart) is handled correctly: chunk 28 was re-run whole under a new pyc dir and a new `--scratch`, and the cut-off lines carry a `cut: ` prefix, so no table uses them. I counted the runner lines in 05's round 3 section myself (`grep` over L6089-L9038, `cut:` lines excluded): 109 KILLED and 4 SURVIVED (rv19, rv25, rv29, S3), 29 `BASE exit 0 | 112 ids | b21b5cf46356` lines, ROWS summing to 113 over 29 runs, and 29 `mutants exit 0`. This matches 05's totals.
- Connectivity: no new function. The two legs and the new case are parametrize ids of existing tests, and F10 is collected (112 ids in every BASE). `_cap_problem` is still called once in `main`.
- Grep reasons in 05: 0 changed hits under ccbot/. The new compare reads ints from getrlimit, and an unreadable limit is still the `memory cap not supported` refusal. Agreed: a negative hard limit is a real value with one meaning (unlimited, or 2^63 or more), not missing data.
- Data-hole edges for the one input that changed (the inherited hard limit):
  - below every real value: -2 and -1 run (`[neg2]`, `[infinity]`);
  - the lower edge of the real range: 0 is refused (`cap_hard_zero`);
  - the cap edge: cap-1 is refused (`cap_hard_below`) and cap runs (`[equal]`).
  Each of these is also measured directly below for both the build and round 2's code.
- RI-012 / item 059: no text matching added. Item 062: N/A. 001 rule text: no rule the person follows changes.
- 05's `conjuncts.py --check` blocks are equal to mine, compared with `cmp` after dropping the command lines.

## Tests re-run (round 3)
Bytecode guard (item 107). Every python3/pytest/mutants/conjuncts/check command below carried both variables. A few commands ran without them, and none imports repo code: the two mkdtemp calls, two `python3 -I` text edits of my own compose script, and the probe's `prlimit`/`git archive` shell. No command ran on a mutated file without the variables.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w
```

Full suite (worktree `/tmp/scratch/i3-140-r3-hjct_sx3/wt` of 82ef7d6, 05:44:13 to 05:49:10 UTC, run next to mutant chunk A):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1749 passed, 1 skipped in 296.30s (0:04:56)
```
These counts equal 05's `Suite:` line (1749 = 1746 + `[neg2]`, `cap_hard_zero` and F10). The one failure's listing names `I3 FAIL: 122, 140` and `LOOP LIMIT: 122`, with `INCOMPLETE: none` and `UNTRACKED CHANGE: none`. That is the known 122 line (RI-018) plus this item's pending I3 round, which this 06 closes.

Python >= 3.10 (items 027, 032): `python3.10` is not on PATH, and `/usr/bin/python3.11` is. The compile test ran (not skipped):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 -m pytest -q -p no:cacheprovider -rs tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed in 0.22s
```

check_handoff (03 exists):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/check_handoff.py 140; echo "exit $?"
sources count (unique URLs in 01-research.md): 13
fact-check rows: 77
totals line: 77 rows -> 63 as-is, 4 fixed, 10 removed
PASS
exit 0
```

Problem 6 re-probe (the cp07 shape). Scratch copies of scripts/ by `git archive`: `build` = b21b5cf, `r2` = bf3e3bf. The repo was not touched. First the real limit under `prlimit --as=2^64-2`, then the fake getrlimit `(1, h)` on python3.11 at the edges:
```
$ for v in build r2; do for py in python3.11 python3; do echo "$v $py: $(PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w prlimit --as=18446744073709551614:18446744073709551614 $py -c "import sys,resource; sys.path.insert(0,'/tmp/scratch/i3-140-r3-hjct_sx3/probe/$v/scripts'); import mutants; print(sys.version.split()[0], resource.RLIM_INFINITY, resource.getrlimit(resource.RLIMIT_AS)[1], repr(mutants._cap_problem(3072000000)))" 2>&1 | tail -1)"; done; done; for v in build r2; do for h in -2 -1 0 3071999999 3072000000; do echo "$v fake(1,$h): $(PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3.11 -c "import sys,resource; sys.path.insert(0,'/tmp/scratch/i3-140-r3-hjct_sx3/probe/$v/scripts'); import mutants; resource.getrlimit=lambda r:(1,$h); print(repr(mutants._cap_problem(3072000000)))" 2>&1 | tail -1)"; done; done; find /tmp/scratch/i3-140-r3-hjct_sx3/probe -name '*.pyc'
build python3.11: 3.11.18 -1 -2 None
build python3: 3.13.18 -1 18446744073709551614 None
r2 python3.11: 3.11.18 -1 -2 '--mem-cap 3072000000 is above the inherited hard limit -2'
r2 python3: 3.13.18 -1 18446744073709551614 None
build fake(1,-2): None
build fake(1,-1): None
build fake(1,0): '--mem-cap 3072000000 is above the inherited hard limit 0'
build fake(1,3071999999): '--mem-cap 3072000000 is above the inherited hard limit 3071999999'
build fake(1,3072000000): None
r2 fake(1,-2): '--mem-cap 3072000000 is above the inherited hard limit -2'
r2 fake(1,-1): None
r2 fake(1,0): '--mem-cap 3072000000 is above the inherited hard limit 0'
r2 fake(1,3071999999): '--mem-cap 3072000000 is above the inherited hard limit 3071999999'
r2 fake(1,3072000000): None
```
The bug is fixed: on python3.11, under a real hard limit of 2^64-2 (read as -2), the build lets the run go on. The `(1, -2)` fake gives None, and the other edges are unchanged from round 2.

The guardrail catches the original error (step 3): in `/tmp/scratch/i3-140-r3-hjct_sx3/wt2` I put round 2's scripts/mutants.py back, ran the tests, then restored the file.
```
$ cd /tmp/scratch/i3-140-r3-hjct_sx3/wt2 && git show bf3e3bf:scripts/mutants.py > scripts/mutants.py && git status --short && PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 -m pytest -q -p no:cacheprovider 'tests/test_mutants.py::test_cap_hard_limit_runs' 'tests/test_mutants.py::test_o_setup_refusals[cap_hard_zero]' 2>&1 | grep -E "^E  .*SETUP|passed|failed"; git checkout HEAD -- scripts/mutants.py && git status --short && echo restored-clean
 M scripts/mutants.py
            rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
E       AssertionError: SETUP: --mem-cap 3072000000 is above the inherited hard limit -2
E        +  where 1 = len(['SETUP: --mem-cap 3072000000 is above the inherited hard limit -2'])
1 failed, 3 passed in 5.48s
restored-clean
```
The same thing through the runner is row q1 in chunk C (KILLED by `[neg2]` alone).

Mutants: my own runner, three runs of 4 rows at 82ef7d6 (it holds build b21b5cf and its 05), `--paths tests/test_mutants.py`, default cap, no `ulimit`. I wrote the rows myself in `/tmp/scratch/i3-140-r3-hjct_sx3/gen/chunk-A.json` to `chunk-C.json` (each anchor occurs once at 82ef7d6, checked with `git show | grep -c -F`):
- my X1 probe (Problem 7, also the RI-002 default put back);
- Z1 and Z2;
- all 7 `_cap_problem` +11 keys;
- cc1;
- q1, which puts back the round 2 line, the original bug.
05's own runs are quoted in prose only: 29 runs, each `BASE exit 0 | 112 ids | b21b5cf46356`, 113 rows, 109 KILLED and 4 SURVIVED. A and B ran in parallel, then C.

Chunk A (05:45:01 to 05:52:54 UTC), run from the main checkout at 82ef7d6:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/mutants.py --ref 82ef7d6 --rows /tmp/scratch/i3-140-r3-hjct_sx3/gen/chunk-A.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r3-hjct_sx3/mut-A --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r3-hjct_sx3/mut-A
REF 82ef7d6 = 82ef7d615c55689b81781951459a3f0794ea1469
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 82ef7d615c55:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == 82ef7d615c55:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == 82ef7d615c55:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 82ef7d615c55:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == 82ef7d615c55:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-A/tmpmtakw7k7/pyc-base-rqicartp
BASE exit 0 | 112 ids | 82ef7d615c55 | 112 passed, 0 skipped
X1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-A/tmpmtakw7k7/pyc-0-9je4exs6
    FAILED tests.test_mutants::test_plugin_configure_without_record_env_raises
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
Z1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-A/tmpmtakw7k7/pyc-1-u9lyt8ec
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
RESTORED scripts/mutants.py sha256 932cf0080d75
Z2 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-A/tmpmtakw7k7/pyc-2-svko_h0u
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
cp05 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-A/tmpmtakw7k7/pyc-3-4jwd665s
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants rc 0
```

Mutant base: 112 ids at 82ef7d615c55
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| X1 | X1 | plugin configure: `os.environ["MUTANTS_RECORD"]` -> `.get("MUTANTS_RECORD", os.devnull)` (RI-002 default put back) | KILLED | test_plugin_configure_without_record_env_raises |
| Z1 | Z1 | _cap_problem int-constant: `hard >= 0` -> `hard >= -1` | KILLED | test_cap_hard_limit_runs[infinity] |
| Z2 | Z2 | _cap_problem int-constant: `hard >= 0` -> `hard >= 1` | KILLED | test_o_setup_refusals[cap_hard_zero] |
| _cap_problem/cmp@+11.1:gt | cp05 | `_cap_problem/cmp@+11.1:gt`: `hard >= 0` -> `hard > 0` | KILLED | test_o_setup_refusals[cap_hard_zero] |

Chunk B (05:49:17 to 05:55:27 UTC), run from the main checkout at 82ef7d6:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/mutants.py --ref 82ef7d6 --rows /tmp/scratch/i3-140-r3-hjct_sx3/gen/chunk-B.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r3-hjct_sx3/mut-B --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r3-hjct_sx3/mut-B
REF 82ef7d6 = 82ef7d615c55689b81781951459a3f0794ea1469
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 82ef7d615c55:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == 82ef7d615c55:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 82ef7d615c55:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == 82ef7d615c55:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-B/tmpnz8bo586/pyc-base-1sxuf7ra
BASE exit 0 | 112 ids | 82ef7d615c55 | 112 passed, 0 skipped
cp04 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-B/tmpnz8bo586/pyc-0-_cr40sh2
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
RESTORED scripts/mutants.py sha256 932cf0080d75
cp06 KILLED | 4 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-B/tmpnz8bo586/pyc-1-x5211zdu
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
cp03 KILLED | 71 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-B/tmpnz8bo586/pyc-2-6iroi1xx
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
    FAILED tests.test_mutants::test_f2_git_status_failure_is_never_clean
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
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
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_o_setup_refusals[notincommit]
    FAILED tests.test_mutants::test_o_setup_refusals[pathdot]
    FAILED tests.test_mutants::test_o_setup_refusals[pathempty]
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[ref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
cc1 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-B/tmpnz8bo586/pyc-3-kd43gp3e
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants rc 0
```

Mutant base: 112 ids at 82ef7d615c55
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| _cap_problem/opnd@+11.1:drop | cp04 | `_cap_problem/opnd@+11.1:drop`: `if hard < cap:` | KILLED | test_cap_hard_limit_runs[infinity], test_cap_hard_limit_runs[neg2] |
| _cap_problem/cmp@+11.1:lt | cp06 | `_cap_problem/cmp@+11.1:lt`: `hard >= 0` -> `hard < 0` | KILLED | test_cap_hard_limit_runs[infinity], test_cap_hard_limit_runs[neg2], test_o_setup_refusals[cap_hard_below], test_o_setup_refusals[cap_hard_zero] |
| _cap_problem/and@+11.1:swap | cp03 | `_cap_problem/and@+11.1:swap`: `and` -> `or` | KILLED | 71 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| cc1 | cc1 | _cap_problem other-call: `getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA` | KILLED | test_cap_hard_limit_runs[equal], test_cap_hard_limit_runs[infinity], test_cap_hard_limit_runs[neg2], test_o_setup_refusals[cap_hard_below], test_o_setup_refusals[cap_hard_zero] |

Chunk C (05:55:08 to 05:58:35 UTC), run from the main checkout at 82ef7d6:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/mutants.py --ref 82ef7d6 --rows /tmp/scratch/i3-140-r3-hjct_sx3/gen/chunk-C.json --paths tests/test_mutants.py --scratch /tmp/scratch/i3-140-r3-hjct_sx3/mut-C --timeout 420; echo "mutants rc $?"
SCRATCH created /tmp/scratch/i3-140-r3-hjct_sx3/mut-C
REF 82ef7d6 = 82ef7d615c55689b81781951459a3f0794ea1469
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 82ef7d615c55:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == 82ef7d615c55:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 82ef7d615c55:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == 82ef7d615c55:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-C/tmpom6k8pol/pyc-base-h5w2iy7g
BASE exit 0 | 112 ids | 82ef7d615c55 | 112 passed, 0 skipped
q1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-C/tmpom6k8pol/pyc-0-ghbip4n_
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
RESTORED scripts/mutants.py sha256 932cf0080d75
L3 KILLED | 68 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-C/tmpom6k8pol/pyc-1-tjcis8nc
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
    FAILED tests.test_mutants::test_f2_git_status_failure_is_never_clean
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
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
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_o_setup_refusals[notincommit]
    FAILED tests.test_mutants::test_o_setup_refusals[pathdot]
    FAILED tests.test_mutants::test_o_setup_refusals[pathempty]
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[ref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
cp10 KILLED | 71 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-C/tmpom6k8pol/pyc-2-f6b8zhs6
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
    FAILED tests.test_mutants::test_f2_git_status_failure_is_never_clean
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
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
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
    FAILED tests.test_mutants::test_o_setup_refusals[notincommit]
    FAILED tests.test_mutants::test_o_setup_refusals[pathdot]
    FAILED tests.test_mutants::test_o_setup_refusals[pathempty]
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[ref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
cp08 KILLED | 69 failed of 112 ids | ENV True /tmp/scratch/i3-140-r3-hjct_sx3/mut-C/tmpom6k8pol/pyc-3-apzh1p7r
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
    FAILED tests.test_mutants::test_f2_git_status_failure_is_never_clean
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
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
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_o_setup_refusals[notincommit]
    FAILED tests.test_mutants::test_o_setup_refusals[pathdot]
    FAILED tests.test_mutants::test_o_setup_refusals[pathempty]
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[ref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants rc 0
```

Mutant base: 112 ids at 82ef7d615c55
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed |
|---|---|---|---|---|
| q1 | q1 | my probe: round 2's line put back (`hard != resource.RLIM_INFINITY and hard < cap`), the original bug | KILLED | test_cap_hard_limit_runs[neg2] |
| _cap_problem/cmp@+11.2:le | L3 | `_cap_problem/cmp@+11.2:le`: `hard < cap` -> `hard <= cap` | KILLED | 68 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+11.2:ge | cp10 | `_cap_problem/cmp@+11.2:ge`: `hard < cap` -> `hard >= cap` | KILLED | 71 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/opnd@+11.2:drop | cp08 | `_cap_problem/opnd@+11.2:drop`: `if hard >= 0:` | KILLED | 69 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Results: 12 rows in 3 runs, all KILLED. Every BASE is `112 ids | 82ef7d615c55`, and every run exited 0. The 11 rows that 05 also ran (X1, Z1, Z2, cp03-cp06, cp08, cp10, L3, cc1) have the same outcome and the same failed ids, or the same count (cp03 71, L3 68, cp08 69, cp10 71). q1 is my own row. No `_cap_problem` key survives, and the cp07 key no longer exists. The other survivors in 05 (rv19, rv25, rv29, S3) are on lines round 3 did not touch, and I checked their reasons in round 2.

Compound checks (item 125): `conjuncts.py --check` on 05, for each of the six targets in 04. All six exit 0, and they match 05's pasted block:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/05-build-report.md; echo "exit $?"
_row_verdict/test@+4.1:negate timed_out
_row_verdict/test@+7.1:negate memory
_row_verdict/cmp@+9.1:in rc not in (0, 1)
_row_verdict/cmp@+11.1:is-not results is None
_row_verdict/cmp@+13.1:is-not record is None
_row_verdict/test@+16.1:negate errors
_row_verdict/cmp@+18.1:eq set(results) != set(base)
_row_verdict/cmp@+18.1:lt set(results) != set(base)
_row_verdict/cmp@+18.1:gt set(results) != set(base)
_row_verdict/and@+23.1:swap s == "failed" and base[(c, n)] == "passed"
_row_verdict/opnd@+23.1:drop s == "failed"
_row_verdict/cmp@+23.1:ne s == "failed"
_row_verdict/opnd@+23.2:drop base[(c, n)] == "passed"
_row_verdict/cmp@+23.2:ne base[(c, n)] == "passed"
_row_verdict/and@+24.1:swap rc == 1 and k
_row_verdict/opnd@+24.1:drop rc == 1
_row_verdict/cmp@+24.1:ne rc == 1
_row_verdict/cmp@+24.1:le rc == 1
_row_verdict/cmp@+24.1:ge rc == 1
_row_verdict/opnd@+24.2:drop k
_row_verdict/and@+26.1:swap rc == 1 and failed
_row_verdict/opnd@+26.1:drop rc == 1
_row_verdict/cmp@+26.1:ne rc == 1
_row_verdict/cmp@+26.1:le rc == 1
_row_verdict/cmp@+26.1:ge rc == 1
_row_verdict/opnd@+26.2:drop failed
_row_verdict/cmp@+28.1:ne rc == 1
_row_verdict/cmp@+28.1:le rc == 1
_row_verdict/cmp@+28.1:ge rc == 1
_row_verdict/not@+30.1:drop not failed
NOT LISTED other-call 17
NOT LISTED subscript 2
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 30
CHECK 30 of 30 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/05-build-report.md; echo "exit $?"
_base_record_verdict/cmp@+3.1:is-not record is None
_base_record_verdict/or@+8.1:swap missing or extra
_base_record_verdict/opnd@+8.1:drop missing
_base_record_verdict/opnd@+8.2:drop extra
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 3
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/05-build-report.md; echo "exit $?"
_scratch_problem/or@+3.1:swap path == repo or repo in path.parents
_scratch_problem/opnd@+3.1:drop path == repo
_scratch_problem/cmp@+3.1:ne path == repo
_scratch_problem/cmp@+3.1:le path == repo
_scratch_problem/cmp@+3.1:ge path == repo
_scratch_problem/opnd@+3.2:drop repo in path.parents
_scratch_problem/cmp@+3.2:not-in repo in path.parents
_scratch_problem/and@+5.1:swap path.exists() and not path.is_dir()
_scratch_problem/opnd@+5.1:drop path.exists()
_scratch_problem/opnd@+5.2:drop not path.is_dir()
_scratch_problem/not@+5.1:drop not path.is_dir()
_scratch_problem/not@+7.1:drop not path.parent.is_dir()
NOT LISTED other-call 5
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/05-build-report.md; echo "exit $?"
_cap_problem/cmp@+3.1:lt cap <= 0
_cap_problem/cmp@+3.1:gt cap <= 0
_cap_problem/and@+11.1:swap hard >= 0 and hard < cap
_cap_problem/opnd@+11.1:drop hard >= 0
_cap_problem/cmp@+11.1:gt hard >= 0
_cap_problem/cmp@+11.1:lt hard >= 0
_cap_problem/opnd@+11.2:drop hard < cap
_cap_problem/cmp@+11.2:le hard < cap
_cap_problem/cmp@+11.2:ge hard < cap
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 9
CHECK 9 of 9 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/05-build-report.md; echo "exit $?"
_read_record/not@+14.1:drop not isinstance(obj, dict)
_read_record/cmp@+16.1:not-in "start" in obj
_read_record/cmp@+18.1:not-in "collected" in obj
_read_record/cmp@+20.1:not-in "memory" in obj
_read_record/or@+21.1:swap not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str)
_read_record/opnd@+21.1:drop not isinstance(obj["memory"], str)
_read_record/not@+21.1:drop not isinstance(obj["memory"], str)
_read_record/opnd@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/not@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/or@+26.1:swap starts != 1 or len(collected) != 1
_read_record/opnd@+26.1:drop starts != 1
_read_record/cmp@+26.1:eq starts != 1
_read_record/cmp@+26.1:lt starts != 1
_read_record/cmp@+26.1:gt starts != 1
_read_record/opnd@+26.2:drop len(collected) != 1
_read_record/cmp@+26.2:eq len(collected) != 1
_read_record/cmp@+26.2:lt len(collected) != 1
_read_record/cmp@+26.2:gt len(collected) != 1
_read_record/or@+28.1:swap not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0])
_read_record/opnd@+28.1:drop not isinstance(collected[0], list)
_read_record/not@+28.1:drop not isinstance(collected[0], list)
_read_record/opnd@+28.2:drop not all(isinstance(n, str) for n in collected[0])
_read_record/not@+28.2:drop not all(isinstance(n, str) for n in collected[0])
NOT LISTED other-call 14
NOT LISTED subscript 7
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 7
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/05-build-report.md; echo "exit $?"
pytest_runtest_makereport/and@+2.1:swap call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)
pytest_runtest_makereport/opnd@+2.1:drop call.excinfo is not None
pytest_runtest_makereport/cmp@+2.1:is call.excinfo is not None
pytest_runtest_makereport/opnd@+2.2:drop isinstance(call.excinfo.value, MemoryError)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
```

`conjuncts.py --check` on this 06 (my own rows only), run after the text above was written. It exits 1 by design: my runner re-ran 12 rows, not the 82-key table, which lives in 05. The two `_cap_problem` keys it misses are `cmp@+3.1:lt` and `cmp@+3.1:gt`, on the `cap <= 0` line that round 3 did not change. 05 has both KILLED (V1, cp02).
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_row_verdict/test@+4.1:negate timed_out
_row_verdict/test@+7.1:negate memory
_row_verdict/cmp@+9.1:in rc not in (0, 1)
_row_verdict/cmp@+11.1:is-not results is None
_row_verdict/cmp@+13.1:is-not record is None
_row_verdict/test@+16.1:negate errors
_row_verdict/cmp@+18.1:eq set(results) != set(base)
_row_verdict/cmp@+18.1:lt set(results) != set(base)
_row_verdict/cmp@+18.1:gt set(results) != set(base)
_row_verdict/and@+23.1:swap s == "failed" and base[(c, n)] == "passed"
_row_verdict/opnd@+23.1:drop s == "failed"
_row_verdict/cmp@+23.1:ne s == "failed"
_row_verdict/opnd@+23.2:drop base[(c, n)] == "passed"
_row_verdict/cmp@+23.2:ne base[(c, n)] == "passed"
_row_verdict/and@+24.1:swap rc == 1 and k
_row_verdict/opnd@+24.1:drop rc == 1
_row_verdict/cmp@+24.1:ne rc == 1
_row_verdict/cmp@+24.1:le rc == 1
_row_verdict/cmp@+24.1:ge rc == 1
_row_verdict/opnd@+24.2:drop k
_row_verdict/and@+26.1:swap rc == 1 and failed
_row_verdict/opnd@+26.1:drop rc == 1
_row_verdict/cmp@+26.1:ne rc == 1
_row_verdict/cmp@+26.1:le rc == 1
_row_verdict/cmp@+26.1:ge rc == 1
_row_verdict/opnd@+26.2:drop failed
_row_verdict/cmp@+28.1:ne rc == 1
_row_verdict/cmp@+28.1:le rc == 1
_row_verdict/cmp@+28.1:ge rc == 1
_row_verdict/not@+30.1:drop not failed
NOT LISTED other-call 17
NOT LISTED subscript 2
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 30
MISSING _row_verdict/test@+4.1:negate
MISSING _row_verdict/test@+7.1:negate
MISSING _row_verdict/cmp@+9.1:in
MISSING _row_verdict/cmp@+11.1:is-not
MISSING _row_verdict/cmp@+13.1:is-not
MISSING _row_verdict/test@+16.1:negate
MISSING _row_verdict/cmp@+18.1:eq
MISSING _row_verdict/cmp@+18.1:lt
MISSING _row_verdict/cmp@+18.1:gt
MISSING _row_verdict/and@+23.1:swap
MISSING _row_verdict/opnd@+23.1:drop
MISSING _row_verdict/cmp@+23.1:ne
MISSING _row_verdict/opnd@+23.2:drop
MISSING _row_verdict/cmp@+23.2:ne
MISSING _row_verdict/and@+24.1:swap
MISSING _row_verdict/opnd@+24.1:drop
MISSING _row_verdict/cmp@+24.1:ne
MISSING _row_verdict/cmp@+24.1:le
MISSING _row_verdict/cmp@+24.1:ge
MISSING _row_verdict/opnd@+24.2:drop
MISSING _row_verdict/and@+26.1:swap
MISSING _row_verdict/opnd@+26.1:drop
MISSING _row_verdict/cmp@+26.1:ne
MISSING _row_verdict/cmp@+26.1:le
MISSING _row_verdict/cmp@+26.1:ge
MISSING _row_verdict/opnd@+26.2:drop
MISSING _row_verdict/cmp@+28.1:ne
MISSING _row_verdict/cmp@+28.1:le
MISSING _row_verdict/cmp@+28.1:ge
MISSING _row_verdict/not@+30.1:drop
CHECK 0 of 30 listed covered, 30 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_base_record_verdict/cmp@+3.1:is-not record is None
_base_record_verdict/or@+8.1:swap missing or extra
_base_record_verdict/opnd@+8.1:drop missing
_base_record_verdict/opnd@+8.2:drop extra
NOT LISTED other-call 7
NOT LISTED subscript 1
NOT LISTED binop 3
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
MISSING _base_record_verdict/cmp@+3.1:is-not
MISSING _base_record_verdict/or@+8.1:swap
MISSING _base_record_verdict/opnd@+8.1:drop
MISSING _base_record_verdict/opnd@+8.2:drop
CHECK 0 of 4 listed covered, 4 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_scratch_problem/or@+3.1:swap path == repo or repo in path.parents
_scratch_problem/opnd@+3.1:drop path == repo
_scratch_problem/cmp@+3.1:ne path == repo
_scratch_problem/cmp@+3.1:le path == repo
_scratch_problem/cmp@+3.1:ge path == repo
_scratch_problem/opnd@+3.2:drop repo in path.parents
_scratch_problem/cmp@+3.2:not-in repo in path.parents
_scratch_problem/and@+5.1:swap path.exists() and not path.is_dir()
_scratch_problem/opnd@+5.1:drop path.exists()
_scratch_problem/opnd@+5.2:drop not path.is_dir()
_scratch_problem/not@+5.1:drop not path.is_dir()
_scratch_problem/not@+7.1:drop not path.parent.is_dir()
NOT LISTED other-call 5
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
MISSING _scratch_problem/or@+3.1:swap
MISSING _scratch_problem/opnd@+3.1:drop
MISSING _scratch_problem/cmp@+3.1:ne
MISSING _scratch_problem/cmp@+3.1:le
MISSING _scratch_problem/cmp@+3.1:ge
MISSING _scratch_problem/opnd@+3.2:drop
MISSING _scratch_problem/cmp@+3.2:not-in
MISSING _scratch_problem/and@+5.1:swap
MISSING _scratch_problem/opnd@+5.1:drop
MISSING _scratch_problem/opnd@+5.2:drop
MISSING _scratch_problem/not@+5.1:drop
MISSING _scratch_problem/not@+7.1:drop
CHECK 0 of 12 listed covered, 12 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_cap_problem/cmp@+3.1:lt cap <= 0
_cap_problem/cmp@+3.1:gt cap <= 0
_cap_problem/and@+11.1:swap hard >= 0 and hard < cap
_cap_problem/opnd@+11.1:drop hard >= 0
_cap_problem/cmp@+11.1:gt hard >= 0
_cap_problem/cmp@+11.1:lt hard >= 0
_cap_problem/opnd@+11.2:drop hard < cap
_cap_problem/cmp@+11.2:le hard < cap
_cap_problem/cmp@+11.2:ge hard < cap
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 9
MISSING _cap_problem/cmp@+3.1:lt
MISSING _cap_problem/cmp@+3.1:gt
CHECK 7 of 9 listed covered, 2 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/mutants.py _read_record --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
_read_record/not@+14.1:drop not isinstance(obj, dict)
_read_record/cmp@+16.1:not-in "start" in obj
_read_record/cmp@+18.1:not-in "collected" in obj
_read_record/cmp@+20.1:not-in "memory" in obj
_read_record/or@+21.1:swap not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str)
_read_record/opnd@+21.1:drop not isinstance(obj["memory"], str)
_read_record/not@+21.1:drop not isinstance(obj["memory"], str)
_read_record/opnd@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/not@+21.2:drop not isinstance(obj.get("when"), str)
_read_record/or@+26.1:swap starts != 1 or len(collected) != 1
_read_record/opnd@+26.1:drop starts != 1
_read_record/cmp@+26.1:eq starts != 1
_read_record/cmp@+26.1:lt starts != 1
_read_record/cmp@+26.1:gt starts != 1
_read_record/opnd@+26.2:drop len(collected) != 1
_read_record/cmp@+26.2:eq len(collected) != 1
_read_record/cmp@+26.2:lt len(collected) != 1
_read_record/cmp@+26.2:gt len(collected) != 1
_read_record/or@+28.1:swap not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0])
_read_record/opnd@+28.1:drop not isinstance(collected[0], list)
_read_record/not@+28.1:drop not isinstance(collected[0], list)
_read_record/opnd@+28.2:drop not all(isinstance(n, str) for n in collected[0])
_read_record/not@+28.2:drop not all(isinstance(n, str) for n in collected[0])
NOT LISTED other-call 14
NOT LISTED subscript 7
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 7
CONJUNCTS 23
MISSING _read_record/not@+14.1:drop
MISSING _read_record/cmp@+16.1:not-in
MISSING _read_record/cmp@+18.1:not-in
MISSING _read_record/cmp@+20.1:not-in
MISSING _read_record/or@+21.1:swap
MISSING _read_record/opnd@+21.1:drop
MISSING _read_record/not@+21.1:drop
MISSING _read_record/opnd@+21.2:drop
MISSING _read_record/not@+21.2:drop
MISSING _read_record/or@+26.1:swap
MISSING _read_record/opnd@+26.1:drop
MISSING _read_record/cmp@+26.1:eq
MISSING _read_record/cmp@+26.1:lt
MISSING _read_record/cmp@+26.1:gt
MISSING _read_record/opnd@+26.2:drop
MISSING _read_record/cmp@+26.2:eq
MISSING _read_record/cmp@+26.2:lt
MISSING _read_record/cmp@+26.2:gt
MISSING _read_record/or@+28.1:swap
MISSING _read_record/opnd@+28.1:drop
MISSING _read_record/not@+28.1:drop
MISSING _read_record/opnd@+28.2:drop
MISSING _read_record/not@+28.2:drop
CHECK 0 of 23 listed covered, 23 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check /home/claude/cover-calls/work/140/06-verification.md; echo "exit $?"
pytest_runtest_makereport/and@+2.1:swap call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)
pytest_runtest_makereport/opnd@+2.1:drop call.excinfo is not None
pytest_runtest_makereport/cmp@+2.1:is call.excinfo is not None
pytest_runtest_makereport/opnd@+2.2:drop isinstance(call.excinfo.value, MemoryError)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
MISSING pytest_runtest_makereport/and@+2.1:swap
MISSING pytest_runtest_makereport/opnd@+2.1:drop
MISSING pytest_runtest_makereport/cmp@+2.1:is
MISSING pytest_runtest_makereport/opnd@+2.2:drop
CHECK 0 of 4 listed covered, 4 missing, 0 unknown
exit 1
```

## Real-data effect (round 3)
not required. `git diff --stat bf3e3bf b21b5cf` lists scripts/mutants.py, tests/test_mutants.py, work/140/04-build-plan.md, work/140/05-build-report.md, work/140/06-verification.md and logs/implementation/2026-12-09.md. None is a TRIGGER file or a TRIGGER_DIRS path, and `git diff --stat dac02f1 82ef7d6 -- ccbot config` is empty.

## Recurring issues checked (round 3)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (also RI-002, RI-006, RI-007, RI-008, RI-009, RI-012, RI-015, RI-018)
- RI-001 (ESCALATED): no new filter or limit rule. The default cap's value and its dated counts are unchanged. The one "always" claim from round 2 ("getrlimit returns -1 or a non-negative int") is withdrawn. Its edge inputs (-2, -1, 0, cap-1, cap) are each measured above on the build, and each has a fixture.
- RI-014 (OPEN): `[neg2]` and `cap_hard_zero` use the per-test fixture repo, and F10 is a unit test. No result here depends on clone depth.
- RI-016 (OPEN): my rows ran only through scripts/mutants.py at 82ef7d6 (FILE lines equal to 82ef7d6, `CLEAN 0 lines`). 05's 113 rows all ran at b21b5cf, and I counted them from its runner lines. The round 2 gaps of this kind are closed: cp07 is gone with its key, and its input is pinned by `[neg2]` (q1 KILLED); X1 is KILLED by F10.
- RI-017 (OPEN): this round adds no HTML comment to this file.
- Also:
  - RI-002: X1 is the default put back (`os.environ.get(..., os.devnull)`), run through the runner, and it is KILLED.
  - RI-006: `Mutant base:`/`Mutant rows:` and the table cells are generated by a script from the runner output, not typed.
  - RI-007: only this 06, 07 and my log line are committed, via commit_step.py.
  - RI-008: the 3.11 compile test ran, and the 3.11 prlimit probe passes on the build.
  - RI-009: every path is under my mkdtemp dir, with both worktrees inside it, and no git stash. I2's scratch was only read.
  - RI-012: no text matching added.
  - RI-015: both variables on every repo-code run, with `True <dir>` pasted.
  - RI-018: the only suite failure is the known 122 line plus this item's pending round.

## Pipeline line (round 3)
check_pipeline line: `140: awaiting A1 (FULL)`

I ran it after this 06, 07 and my `--log` line were written. The output is pasted under the last heading.

## Sent back / sent to Audit (round 3)
PASS, round 3. Sent to Audit: work/140/07-audit-task.md.

Round 2's Problems 6-8 are closed:
- P6: R3-C1 is built. On python3.11, a real hard limit of 2^64-2 now runs. `[neg2]` fails on round 2's code, both directly and as runner row q1. Every `_cap_problem` key is KILLED.
- P7: F10 kills X1 through the runner.
- P8: 05's last run section holds the full key table, and `conjuncts.py --check` on 05 exits 0 for all six targets.

Nothing is sent back.

check_pipeline output (item lines and summary lines, grepped from the whole output), run after this 06, 07 and the `06:00 | I3 | 140 | PASS | sent to audit: yes` log line:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-140-r3-hjct_sx3/pyc-67yga65w python3 scripts/check_pipeline.py; echo "exit $?"
140: awaiting A1 (FULL)
AWAITING A1: 140
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
UNTRACKED CHANGE: none
UNCOMMITTED STEP: none
STASH: none
SKIPPED: none
exit 1
```
Exit 1 comes only from 122: `I3 FAIL: 122` and `LOOP LIMIT: 122`, the known person-parked item (RI-018). 140 is `awaiting A1 (FULL)`.
