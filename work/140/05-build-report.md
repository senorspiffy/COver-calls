# 05 Build report - 140
Scratch dir: /tmp/scratch/i2-140-r1-_6f5tkuq
Scratch dir: /tmp/scratch/i2-140-r2-44ankbbm
Scratch dir: /tmp/scratch/i2-140-r3-4d4wunxw

Round 1 (I2, 2026-12-08/09 UTC). Built from work/140/04-build-plan.md (FIT WITH CHANGES, C1-C7). Base: dac02f1 (branch daily-fixes/2026-12-08). Nothing under ccbot/ or config/ changes; the import block of scripts/mutants.py (L39-43, owned by 141) is untouched.

## Changes made (file: what changed)
- `scripts/_mutants_rec.py` (new, 32 lines, C1/C2): the run record plugin. `_write(obj)` appends one JSON line to `$MUTANTS_RECORD` (`open(..., "a", encoding="utf-8")`, closed per write); `pytest_configure` writes `{"start": true}`; `pytest_collection_finish` writes `{"collected": [nodeids]}`; `@pytest.hookimpl(tryfirst=True) pytest_runtest_makereport(item, call)` writes `{"memory": nodeid, "when": phase}` for a MemoryError of any phase and returns None. No try/except.
- `scripts/mutants.py`:
  - Docstring and usage (03 step 7, 04 Files 2): `[--mem-cap 3072000000]`; exit 1 adds `ERROR (memory)` / `ERROR (no run record)`; exit 2 adds the cap SETUP texts, `BASE ERROR (memory)`, the two collection texts; the c2 sentence "BASE ids must equal the ids pytest collected in that same run (run record plugin, not stdout)"; a run-record paragraph (plugin copied from scripts/_mutants_rec.py, missing file is a SETUP line, MUTANTS_RECORD always assigned); a --mem-cap paragraph; the --scratch sentence ("created if missing (last component only ...), never inside the repo, and only after every SETUP check passes"; `SCRATCH created <path>` first).
  - Constants: `RESERVED` gains `"SCRATCH"`, `"MEMORY"`; `DEFAULT_MEM_CAP = 3072000000`; `PLUGIN`; `LAUNCHER` (the 04 text, byte for byte).
  - `_child_env(prefix, plugin_dir=None, record=None)`: with plugin_dir, PYTHONPATH = plugin_dir + old, `MUTANTS_RECORD = record` assigned (C3).
  - `pytest_cmd(..., cap)`: the 04 command (launcher first, `-p _mutants_rec`, no `-I`).
  - New `_cap_problem`, `_scratch_problem`, `_make_scratch`, `_read_record`, `_memory_ids`, `_base_record_verdict`.
  - `_row_verdict(..., record)`: order timeout, memory, rc, junit, run record, errors, IDS CHANGED, kill logic; returns a 5th value (MEMORY ids).
  - `main`: `--mem-cap` (int, default DEFAULT_MEM_CAP, the 04 help text); order git, paths, rows, `_cap_problem`, PLUGIN exists, `_scratch_problem`, ref, probed files, `_make_scratch` (prints `SCRATCH created <resolved>`), TemporaryDirectory.
  - `_run_all`: copies PLUGIN to `<tmp>/plugin/_mutants_rec.py`; fresh `rec-base.jsonl` / `rec-<i>.jsonl` per run; the env-line check gets the same env dict as the pytest child; BASE order timeout, memory (`BASE ERROR (memory)` + `    MEMORY <id>`), `_base_verdict`, `_base_record_verdict` (`MISSING`/`EXTRA` lines); rows print `    MEMORY <id>` after the verdict line.
- `tests/test_mutants.py`: `import sys`; `RESERVED_IDS` gains SCRATCH, MEMORY; `test_o_setup_refusals` drops `scratch_nodir`, adds `scratch_file`, `scratch_noparent`, `scratch_in_missing`, `scratch_badref`, `memcap0`, `memcap_neg`, `cap_unsupported`, `cap_getrlimit_raises`, `cap_hard_below`, `plugin_missing`, and asserts the named path is absent; `test_r_source_pins` pins the new command, `"-I" not in cmd` and `cmd[1:3] == ["-c", mutants.LAUNCHER]`; new `test_g3_row_only_adds_ids_is_ids_changed[g3, g3f]`, `test_scratch_created`, `test_x_base_ids_differ_from_collection`, `test_x2_no_collection_record`, `test_no_run_record_row`, `test_read_record_shapes`, `test_m3_inherited_record_env_is_replaced`, `test_cap_in_child[default, 2048000000]`, `test_cap_hard_limit_runs[equal, infinity]`, `test_mem_row_is_error_not_killed`, `test_mem_setup_phase`, `test_mem_base`, `test_6a_abort_shapes[i, ii, iii, iv]` (pinned as measured, see Test output).
- No other file outside work/ and logs/.

Changed-file count (item 123/128), at the build, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/mutants.py
 M tests/test_mutants.py
?? scripts/_mutants_rec.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
All three listed paths are this round's. Log field: `3 files changed`.

After the build commit 7a8f58d (before the log line), the same commands print no path, so nothing else outside work/ and logs/ changed in this round:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
The log field stays the build count, `3 files changed` (the three paths above, committed in 7a8f58d).

## Connectivity check
- [x] every new function/rule is used: `_cap_problem`, `_scratch_problem`, `_make_scratch` are called in `main`; `_read_record` after every pytest run in `_run_all` (BASE and each row); `_memory_ids` in `_run_all` (BASE) and `_row_verdict`; `_base_record_verdict` in `_run_all` after `_base_verdict`; `DEFAULT_MEM_CAP` is the `--mem-cap` default; `PLUGIN` is checked in `main` and copied in `_run_all`; `LAUNCHER` is in `pytest_cmd`; the plugin file is loaded by every pytest child (`-p _mutants_rec`); `RESERVED`'s two new words are refused by `_load_rows`. Each is pinned by a named test (Test output).
- [x] every input has a source, every output has a consumer: inputs are `--mem-cap` (argparse, documented default), the inherited RLIMIT_AS (`resource.getrlimit`), `--scratch`, the plugin file and the record file each run writes; outputs are SETUP lines, `SCRATCH created`, `BASE ERROR (...)` with MISSING/EXTRA/MEMORY lines, row verdicts with MEMORY lines and the exit code, read by I2/I3/A1 and check_pipeline's BASE/ROWS parsers (`test_s_contract_with_check_pipeline` still passes).
- [x] every branch ends in a defined result: cap <= 0, import/getrlimit failure, hard limit below the cap, plugin missing, scratch inside repo / not a dir / parent missing / mkdir OSError, plugin copy OSError: each a SETUP line, exit 2, nothing created. BASE: timeout, memory, rc, no junit, counts, no record, ids differ: each a BASE ERROR line, exit 2. Row: timeout, memory, rc, no junit, no record, errors, IDS CHANGED, KILLED, failed-only-not-passed, exit 1 with 0 failed, SURVIVED, exit 0 with failed: each a verdict.
- [x] no leftover TODOs or unused files: `git diff -U0 HEAD -- scripts/mutants.py tests/test_mutants.py | grep -nE "^\+.*(: (float|int) = [0-9]|TODO|FIXME)"` printed nothing (exit 1); `grep -nE "TODO|FIXME|: (float|int) = [0-9]" scripts/_mutants_rec.py` printed nothing (exit 1).
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/ config/` printed nothing, so 0 new or changed hits there. The same grep on the three changed files prints one line, `scripts/_mutants_rec.py:30` (`call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)`): a phase with no exception has nothing to record, so no value is defaulted; an unwritable record raises (C2) and the run is an ERROR. No dataclass field. New `<`/`<=` tests: `cap <= 0` (argparse `type=int`, never NaN) and `hard < cap` (getrlimit ints); no float input reaches either.
- Missing inputs (04 Guardrail tests): BASE record -> `test_x2_no_collection_record`; row record -> `test_no_run_record_row`; record shapes -> `test_read_record_shapes`; getrlimit unavailable -> `cap_unsupported`, `cap_getrlimit_raises`; flag absent -> `test_cap_in_child[default]`; scratch parent -> `scratch_noparent`; plugin file -> `plugin_missing`; inherited record env -> `test_m3_inherited_record_env_is_replaced`. None is read as a pass.

## Test output (pasted, not summarized)
Build part written before the build commit; the measurements, mutants, full suite and log line follow the build commit (items 053/124).

Environment (RI-015, item 107). One command ran without the guard: at 23:56 UTC, before any test run, `python3 -m py_compile scripts/mutants.py` wrote `scripts/__pycache__/mutants.cpython-313.pyc` (an ignored path; `scripts/__pycache__/check_pipeline.cpython-313.pyc`, 23:14, was already there and is not mine). I deleted that one file, made a new pyc dir with the mkdtemp command and touched `/tmp/scratch/i2-140-r1-_6f5tkuq/stamp` (23:56:13). Every later python3/pytest/mutants/conjuncts command carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw
```

Check 1 (test file, before the build commit; same files as 7a8f58d):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 -m pytest -q -p no:cacheprovider tests/test_safety.py tests/test_mutants.py
107 passed in 83.77s (0:01:23)
$ (in a scratch worktree of dac02f1, /tmp/scratch/i2-140-r1-_6f5tkuq/wt-base, removed afterwards) PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 -m pytest -q -p no:cacheprovider --collect-only tests/test_mutants.py | tail -1
68 tests collected in 0.07s
$ (same worktree) ... --collect-only tests | tail -1
1707 tests collected in 3.25s
```
tests/test_mutants.py: 68 -> 98 ids (+30: g3 2, setup refusals -1 +10, reserved ids +2, scratch_created 1, x 1, x2 1, no_run_record_row 1, read_record_shapes 1, m3 1, cap_in_child 2, cap_hard_limit_runs 2, mem_row 1, mem_setup_phase 1, mem_base 1, 6a 4). Whole suite 1707 -> 1737 (= 1735 passed + 1 failed + 1 skipped below).

Check 2 (step 9, RI-008, RI-015): py_compile under 3.11 and no new pyc in the source tree.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3.11 -m py_compile scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py; echo "exit $?"
exit 0
$ find scripts tests -name '*.pyc' -newer /tmp/scratch/i2-140-r1-_6f5tkuq/stamp; echo "find exit $?"
find exit 0
```
(`find` printed no path.) Versions: `python3 --version` Python 3.13.18, `python3.11 --version` Python 3.11.18, `python3 -m pytest --version` pytest 9.1.1.

Check 3 (step 6a, abort shapes through `mutants.main`, I2 measurement; the scratch script `/tmp/scratch/i2-140-r1-_6f5tkuq/gen/shapes.py` builds one fixture repo per shape (tests/test_ab.py: test_1, test_2, test_3; `pytest.exit("s", returncode=0)`) and runs `main` with rows `[]`, `--paths tests/test_ab.py`). Whole output, each line prefixed `6a: ` so that check_pipeline's fenced BASE/ROWS pairing (items 122/124) reads only the mutant runs:
```
6a: --- shape (i)
6a: REF HEAD = 069ffa167b91e3ed628c5c01fdba21bc123d0272
6a: FILE tests/test_ab.py sha256 abb8bd7fb47e44c1cc94c1972cf98e1710f5fef3f5b3f38af592396eb1e365b4 == 069ffa167b91:tests/test_ab.py
6a: CLEAN 0 lines
6a: SELECT tests/test_ab.py
6a: ENV True /tmp/tmpgg94gk7s/pyc-base-1uev75oc
6a: BASE ERROR (ids differ from collection: -2 +0)
6a: MISSING tests.test_ab::test_2
6a: MISSING tests.test_ab::test_3
6a: exit 2
6a: --- shape (ii)
6a: REF HEAD = a1714dbde72e9befb77531f8fb34bdcbc3d93d25
6a: FILE tests/test_ab.py sha256 a8bd96826ec2c55bd2adecb4a170966614c0fad25a39d150668052f670204272 == a1714dbde72e:tests/test_ab.py
6a: CLEAN 0 lines
6a: SELECT tests/test_ab.py
6a: ENV True /tmp/tmpjv12vksf/pyc-base-jivnia1i
6a: BASE ERROR (ids differ from collection: -1 +0)
6a: MISSING tests.test_ab::test_3
6a: exit 2
6a: --- shape (iii)
6a: REF HEAD = afd6aa2132b2c0da8ecb68200e0250a3981b0dd9
6a: FILE tests/conftest.py sha256 3f5d3325bed07ac17eff9784c3aac9deace3811dd45496e05b4ff6e3e54cb1e9 == afd6aa2132b2:tests/conftest.py
6a: FILE tests/test_ab.py sha256 a60b71320bd7b70d2afc641f975513831b63933cec47fbf8fc39304a9707d623 == afd6aa2132b2:tests/test_ab.py
6a: CLEAN 0 lines
6a: SELECT tests/test_ab.py
6a: ENV True /tmp/tmp3tw_s9wf/pyc-base-2pt3_ang
6a: BASE ERROR (ids differ from collection: -2 +0)
6a: MISSING tests.test_ab::test_2
6a: MISSING tests.test_ab::test_3
6a: exit 2
6a: --- shape (iv)
6a: REF HEAD = a984b53e45d7116b3e4535468da25a640a0de940
6a: FILE tests/test_ab.py sha256 365c125cb17d29877a09f806870846934b0c8b81d19851dc32964c1d369e54de == a984b53e45d7:tests/test_ab.py
6a: CLEAN 0 lines
6a: SELECT tests/test_ab.py
6a: ENV True /tmp/tmp7ifyszct/pyc-base-wa3__vz1
6a: BASE exit 0 | 3 ids | a984b53e45d7 | 3 passed, 0 skipped
6a: ROWS 0
6a: exit 0
```
Gate (03 step 6a): (i), (ii) and (iii) are each `BASE ERROR` with exit 2, and each needs the collection compare: `_base_verdict` was ok in all three (the junit ids that remain all passed), so without the compare each would print `BASE exit 0` (C1 below is KILLED by test_6a_abort_shapes[i], [ii], [iii] and test_x). (iv): 3 collected, 3 in junit, `BASE exit 0`, so it is a named known pass (every id is in junit). The gate holds; nothing goes back to R3. Each shape is pinned as measured in `test_6a_abort_shapes[i, ii, iii, iv]`. Info row (item 119): 03 Decision 2's compare-edge text says "an abort before the first test leaves 0 junit ids, so today's `0 passed` comes first; a mid-run abort gives MISSING ids; after the last id, shape 6a(iv)". Measured: no shape aborted before the first test (test_1 always ran), so the `0 passed` edge was not exercised; mid-run aborts (i)-(iii) give MISSING ids; (iv) is after the last id. No measured result contradicts the text.

Check 4 (C7 / Extra research 1, information): numpy/pandas-importing BASE under the default cap, at the build commit, prefixed `np: `:
```
np: $ nproc
np: 4
np: $ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/empty.json --paths tests/test_data.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-np; echo "mutants exit $?"
np: SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-np
np: REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
np: FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
np: FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
np: FILE tests/test_data.py sha256 66bbb60ad7b473034cff2f596b56ceeb2416b883f5f84728f9c2cd164f0b8b6f == 7a8f58d0fd2c:tests/test_data.py
np: CLEAN 0 lines
np: SELECT tests/test_data.py
np: ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-np/tmpudm_1iro/pyc-base-gua2ap0d
np: BASE exit 0 | 13 ids | 7a8f58d0fd2c | 13 passed, 0 skipped
np: ROWS 0
np: mutants exit 0
```
(`/tmp/scratch/i2-140-r1-_6f5tkuq/gen/empty.json` holds `[]`; tests/test_data.py imports pandas at L6, which imports numpy.) The numpy/pandas import ran under RLIMIT_AS 3,072,000,000 B on a 4-core host: info row for Extra research 1, no failure. A host with more cores was not measured.

Check 5 (step 6b, full-suite BASE under the default cap, C7 inputs). `--timeout` = 3 x the step 9 suite time (285.74 s, Check 6) = 857.22, rounded up to 858 s. `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items` is added because that same id failed in Check 6's full suite at the same sha (RI-018 / item 146 BASELINE_EXCLUDE). Run 00:09:04 to 00:13:47 UTC; whole output, prefixed `6b: `:
```
6b: $ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/empty.json --paths tests --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items --timeout 858 --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-full; echo "mutants exit $?"
6b: SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-full
6b: REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
6b: FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
6b: FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
6b: FILE tests/conjuncts_fixture_122.py sha256 a809abf6135ba64662716f233639096b0e558f77132cec51e2601e509fc907e0 == 7a8f58d0fd2c:tests/conjuncts_fixture_122.py
6b: FILE tests/conjuncts_fixture_122_05.md sha256 e8abc468f747fe6d7d746e5a88f379168642d6ea5edbd71fe73416f6c6832864 == 7a8f58d0fd2c:tests/conjuncts_fixture_122_05.md
6b: FILE tests/helpers.py sha256 8d9c1abe7fa2cb3aef9037d743981d43adae85f52b484e62abc4b253c3888678 == 7a8f58d0fd2c:tests/helpers.py
6b: FILE tests/md_comment_fixture_8c9d8b3_recurring_issues.md sha256 9fdf2ecae3e99fb7f98b55a51b61080d45d93c4ce6c2213769a7d81be2dad55d == 7a8f58d0fd2c:tests/md_comment_fixture_8c9d8b3_recurring_issues.md
6b: FILE tests/test_agent_tools.py sha256 025a4afe9e28d8d71bae84a75eb05c0dce4be13fb489f5aa199b73403be638c6 == 7a8f58d0fd2c:tests/test_agent_tools.py
6b: FILE tests/test_backtest.py sha256 3ed3cd49fda5733f32663d9e604756c56a5e3b256b8b78648f5c2615a6c38b4c == 7a8f58d0fd2c:tests/test_backtest.py
6b: FILE tests/test_broker.py sha256 c53fa2379d285da62b946fc5bdb400547f3baba57960a8815678ec5d08c4ff5f == 7a8f58d0fd2c:tests/test_broker.py
6b: FILE tests/test_budget_paper.py sha256 8182118196f4a20037ee9bbacc121bea4e5095c1166069b6234dc06a91688dee == 7a8f58d0fd2c:tests/test_budget_paper.py
6b: FILE tests/test_calendar.py sha256 2e3eafca2b28a5ab2a320d763a5e320f7742b511fc72adb9fc601bfc27164079 == 7a8f58d0fd2c:tests/test_calendar.py
6b: FILE tests/test_cli.py sha256 34a483cf4dd42b0ca24d522621ecf4143e03bf42db58809f176eb5604ebdbb04 == 7a8f58d0fd2c:tests/test_cli.py
6b: FILE tests/test_commit_step.py sha256 b9b2dc9303fa19b2568053d03d8d8027b464baf8ed7e7c6741a134dafc34b80e == 7a8f58d0fd2c:tests/test_commit_step.py
6b: FILE tests/test_conjuncts.py sha256 7d14a4751e9573288a7e427319723e3b650c64df3cd4ab70858948048a91cfa6 == 7a8f58d0fd2c:tests/test_conjuncts.py
6b: FILE tests/test_costs.py sha256 91eeee1b89e5aab906550db72f98ea877652e23545a00d448066bc204dfc9995 == 7a8f58d0fd2c:tests/test_costs.py
6b: FILE tests/test_data.py sha256 66bbb60ad7b473034cff2f596b56ceeb2416b883f5f84728f9c2cd164f0b8b6f == 7a8f58d0fd2c:tests/test_data.py
6b: FILE tests/test_diff_reports.py sha256 98ea6b0a156d8b6214b5bb3b5a0ba79fad5fca9427b6a971cf34e635102333b9 == 7a8f58d0fd2c:tests/test_diff_reports.py
6b: FILE tests/test_held_quote.py sha256 23f847d7d3187603076d28b27691f24cc0c8880af9f54504f22ce19db7edc5a2 == 7a8f58d0fd2c:tests/test_held_quote.py
6b: FILE tests/test_md_comments.py sha256 d96ff63fce5e42183d7c0ad47fdb6184dd625c091f3b5230c1c5eb2eb15f3148 == 7a8f58d0fd2c:tests/test_md_comments.py
6b: FILE tests/test_missing_inputs.py sha256 10d1c4523b47584f42b03f9b568d407667753d5e967614d57441e7a3fd3dfb32 == 7a8f58d0fd2c:tests/test_missing_inputs.py
6b: FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
6b: FILE tests/test_paper.py sha256 8262607fcebafa786263d4d0244fd78348aac9fb7bc557748ed869e402ad382a == 7a8f58d0fd2c:tests/test_paper.py
6b: FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == 7a8f58d0fd2c:tests/test_pipeline_check.py
6b: FILE tests/test_portfolio.py sha256 f4d319e9f3aa3f7eaefc79c86a4ca7ecc50b4e9cf87a03d27645100eadf450c0 == 7a8f58d0fd2c:tests/test_portfolio.py
6b: FILE tests/test_practice.py sha256 88ea5c2b4a28cfcadf520b0fef797e7d0caa6a07f7638f9fd0592d5f943de39f == 7a8f58d0fd2c:tests/test_practice.py
6b: FILE tests/test_pricing.py sha256 f39662cdc86bb837a033df57da1782f9fd1368dbde301a9ac757a275fea82fa8 == 7a8f58d0fd2c:tests/test_pricing.py
6b: FILE tests/test_probe_guardrails.py sha256 afd1474bd16ba3173dbadb05cebe3bc22d0afb979e9837a4c5482593da994a22 == 7a8f58d0fd2c:tests/test_probe_guardrails.py
6b: FILE tests/test_real_data_field.py sha256 569d3c56a03a992fafccd14fe185c202245686d9f503141f6e5c92ac4a323c8b == 7a8f58d0fd2c:tests/test_real_data_field.py
6b: FILE tests/test_realtest.py sha256 a3bc928bc52bebd7a4eed361fff89a265908d47757cd8cfb3e42465c3b5ae3f7 == 7a8f58d0fd2c:tests/test_realtest.py
6b: FILE tests/test_recap_check.py sha256 fb97444103c224def45b49e462a7ff626ede1d7aa463e78454609bb74570efc7 == 7a8f58d0fd2c:tests/test_recap_check.py
6b: FILE tests/test_report.py sha256 2db21863fd77ea7d4c10d81fc0b0911732ac2f1a3af41bf0c2b740d8ef6237eb == 7a8f58d0fd2c:tests/test_report.py
6b: FILE tests/test_safety.py sha256 27cbd080b8654ee9e10da9f2dfc5520a9a5a25c112e142e301227a71cd72ff85 == 7a8f58d0fd2c:tests/test_safety.py
6b: FILE tests/test_screen_bot.py sha256 d62864eea2d99abec50e9f33f4964bc9e563792de1d4c1773ac25f9dca579def == 7a8f58d0fd2c:tests/test_screen_bot.py
6b: FILE tests/test_stale_bytecode.py sha256 0f4aae23186643b47d001885c21924586d516c5f07623bf457fc30ece8e8d61b == 7a8f58d0fd2c:tests/test_stale_bytecode.py
6b: FILE tests/test_variants.py sha256 666ffc4bebbdc33bd8cb0e4a6efab22120127fab8f4c4b8a2b84637194fd36ff == 7a8f58d0fd2c:tests/test_variants.py
6b: FILE tests/test_walkforward.py sha256 40cbec1b29b73e000d39f175b51ba46d93a05a691c09c981ba67b8d2142d33cb == 7a8f58d0fd2c:tests/test_walkforward.py
6b: FILE tests/test_webull_sandbox.py sha256 d25ee63a16a0bea8b49db997da0e5128f6948d8e7c39b93b49c410755d1aafa8 == 7a8f58d0fd2c:tests/test_webull_sandbox.py
6b: CLEAN 0 lines
6b: SELECT tests --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
6b: ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-full/tmpuzvpvimq/pyc-base-ymteyx93
6b: BASE exit 0 | 1736 ids | 7a8f58d0fd2c | 1735 passed, 1 skipped
6b: ROWS 0
6b: mutants exit 0
```
Gate (03 step 6b): `BASE exit 0 | 1736 ids`, no BASE ERROR, exit 0, under the default cap with no outer `ulimit`. 1736 = 1737 collected - 1 deselected; 1735 passed + 1 skipped. The full-suite count, 0 measured before, is now 1 of 1 at 3,072,000,000 B (2026-12-09, 4 cores). The default stays; nothing goes back to R3.

Check 6 (step 9, full suite), from the repo root at the build commit 7a8f58d (the checkout held no other change; 00:03:06 to 00:07:53 UTC). Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 -m pytest -q`; tail of the output (the dot lines above carry one `s` and one `F`):
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1735 passed, 1 skipped in 285.74s (0:04:45)
```
Round 1's `Suite:` line (moved into this fence in round 2, item 082):
```
Suite: 1 failed, 1735 passed, 1 skipped in 285.74s (0:04:45)
```

The one failure is `test_repo_pipeline_has_no_skipped_items`; its message is check_pipeline's listing, whose failing lines are `I3 FAIL: 122` and `LOOP LIMIT: 122` (person-parked item 122, item 071: expected, not a defect of this build; the same id fails on main, RI-018) and `INCOMPLETE: 140 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))`, which is this item's own in-progress state at the build commit (this 05 adds the markers; the I2 log line is written after it). tests/test_mutants.py, tests/test_safety.py (the plugin is under its L55/L96 checks and test_every_py_compiles_on_oldest_python) pass.

Compound checks (04 Guardrail tests): conjunct keys of the six named functions, at the build commit 7a8f58d (the files are byte-equal in the checkout: `git show 7a8f58d:scripts/mutants.py | cmp - scripts/mutants.py` and the same for scripts/_mutants_rec.py printed nothing, exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/conjuncts.py scripts/mutants.py _row_verdict; echo "exit $?"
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
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict; echo "exit $?"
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
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem; echo "exit $?"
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
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/conjuncts.py scripts/mutants.py _cap_problem; echo "exit $?"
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
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/conjuncts.py scripts/mutants.py _read_record; echo "exit $?"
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
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport; echo "exit $?"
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
exit 0
```
Every printed key (30 + 4 + 12 + 10 + 23 + 4 = 83) has one row in the tables below (first cell = the key); none is covered by an `equivalent:` line. The `--check` output is in the check block after the tables.

Bytecode guard for the mutant runs (item 107), the pyc dir every chunk command used:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw
```

Mutants (step 8). Run at the build commit 7a8f58d (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (byte-equal to 7a8f58d, above), default cap, no outer `ulimit`, selection tests/test_mutants.py only (`--paths`). Rows file `/tmp/scratch/i2-140-r1-_6f5tkuq/gen/rows.json` and cell file `/tmp/scratch/i2-140-r1-_6f5tkuq/gen/meta.json`, written by `/tmp/scratch/i2-140-r1-_6f5tkuq/gen/gen_rows.py 7a8f58d /tmp/scratch/i2-140-r1-_6f5tkuq/gen 4`, which exits 1 unless each anchor occurs exactly once in its file at 7a8f58d (it printed `rows 108 chunks 27`). Rows: one per conjunct key (83; plan ids V1 and L3 are the rows of keys `_cap_problem/cmp@+3.1:lt` and `_cap_problem/cmp@+10.2:le`, the same mutations), the other plan ids a1m, S1-S4, C1-C3, L1, L2, M1, M2, R1, D1, E1, P1, U1 (17), and 8 NOT LISTED hand rows (nr1, br1, br2, br3, cc1, rr24, rr25, pm05). The container's worker restarts kill a command that runs longer than about 10 minutes, so the rows ran as 27 runner runs of at most 4 rows (chunk-01 alone, chunks 02-03 two at a time, then three at a time with `/tmp/scratch/i2-140-r1-_6f5tkuq/gen/run_chunk.sh NN`), each with its own BASE, so each run has its own `Mutant base:` / `Mutant rows:` pair and table. Every run's BASE is `98 ids | 7a8f58d0fd2c | 98 passed`. The Outcome and Failed cells are copied from the runner lines by `/tmp/scratch/i2-140-r1-_6f5tkuq/gen/mktable.py`.

Chunk 01 (00:15:14 to 00:21:50 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-01.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01/tmpdcbuz6l5/pyc-base-ai4abmll
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv01 KILLED | 25 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01/tmpdcbuz6l5/pyc-0-oizprurb
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv02 KILLED | 24 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01/tmpdcbuz6l5/pyc-1-6ks1lv7s
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv03 KILLED | 22 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01/tmpdcbuz6l5/pyc-2-6r3c8exz
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv04 KILLED | 21 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-01/tmpdcbuz6l5/pyc-3-uhvt8j6y
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/test@+4.1:negate | rv01 | `if timed_out:` -> `if not timed_out:` | KILLED | 25 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/test@+7.1:negate | rv02 | `if memory:` -> `if not memory:` | KILLED | 24 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+9.1:in | rv03 | `rc not in (0, 1)` -> `in` | KILLED | 22 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+11.1:is-not | rv04 | `results is None` -> `is not None` | KILLED | 21 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |

Chunk 02 (00:21:54 to 00:28:21 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-02.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02/tmp5q74wo21/pyc-base-9eg935ub
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv05 KILLED | 19 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02/tmp5q74wo21/pyc-0-fccllgrc
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv06 KILLED | 18 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02/tmp5q74wo21/pyc-1-f99nj8om
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv07 KILLED | 17 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02/tmp5q74wo21/pyc-2-7vql3la4
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv08 KILLED | 3 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-02/tmp5q74wo21/pyc-3-fp1k75cu
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+13.1:is-not | rv05 | `record is None` -> `is not None` | KILLED | 19 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/test@+16.1:negate | rv06 | `if errors:` -> `if not errors:` | KILLED | 18 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+18.1:eq | rv07 | `set(results) != set(base)` -> `==` | KILLED | 17 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+18.1:lt | rv08 | `set(results) != set(base)` -> `<` | KILLED | test_g2_same_count_other_ids_is_ids_changed, test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |

Chunk 03 (00:21:54 to 00:28:21 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-03.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03/tmpivnk21yo/pyc-base-tb1bncey
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv09 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03/tmpivnk21yo/pyc-0-dxqpkbl1
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 1eacb04144db
rv10 KILLED | 11 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03/tmpivnk21yo/pyc-1-ktivxtn9
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 1eacb04144db
rv11 KILLED | 11 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03/tmpivnk21yo/pyc-2-jwuztioy
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 1eacb04144db
rv12 KILLED | 11 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-03/tmpivnk21yo/pyc-3-8vvcoabn
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+18.1:gt | rv09 | `set(results) != set(base)` -> `>` | KILLED | test_g2_same_count_other_ids_is_ids_changed, test_g_changed_id_set_is_never_killed |
| _row_verdict/and@+23.1:swap | rv10 | k comprehension `and` -> `or` | KILLED | 11 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/opnd@+23.1:drop | rv11 | drop `s == "failed"` | KILLED | 11 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+23.1:ne | rv12 | `s == "failed"` -> `!=` | KILLED | 11 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |

Chunk 04 (00:28:58 to 00:35:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-04.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04/tmprbfaoy4_/pyc-base-r34sy9hm
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv13 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04/tmprbfaoy4_/pyc-0-iph07qkp
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 1eacb04144db
rv14 KILLED | 11 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04/tmprbfaoy4_/pyc-1-x_ldto3t
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 1eacb04144db
rv15 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04/tmprbfaoy4_/pyc-2-z1po50n4
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 1eacb04144db
rv16 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-04/tmprbfaoy4_/pyc-3-72htmdkc
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/opnd@+23.2:drop | rv13 | drop `base[(c, n)] == "passed"` | KILLED | test_h_failed_id_not_passed_in_base_is_not_a_kill |
| _row_verdict/cmp@+23.2:ne | rv14 | `base[(c, n)] == "passed"` -> `!=` | KILLED | 11 ids, first test_a_killed_and_survived_exit_0, test_cap_hard_limit_runs[equal] |
| _row_verdict/and@+24.1:swap | rv15 | `rc == 1 and k` -> `or` | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_h_failed_id_not_passed_in_base_is_not_a_kill |
| _row_verdict/opnd@+24.1:drop | rv16 | drop `rc == 1` (KILLED line) | SURVIVED | none |

Chunk 05 (00:28:58 to 00:35:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-05.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05/tmphzw475s5/pyc-base-0pfdluwq
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv17 KILLED | 10 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05/tmphzw475s5/pyc-0-_rbedmsj
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 1eacb04144db
rv18 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05/tmphzw475s5/pyc-1-4biu_wpp
RESTORED scripts/mutants.py sha256 1eacb04144db
rv19 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05/tmphzw475s5/pyc-2-jn6g75b0
RESTORED scripts/mutants.py sha256 1eacb04144db
rv20 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-05/tmphzw475s5/pyc-3-3ny_qxk5
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+24.1:ne | rv17 | `rc == 1` -> `!=` (KILLED line) | KILLED | 10 ids, first test_a_killed_and_survived_exit_0, test_cap_hard_limit_runs[equal] |
| _row_verdict/cmp@+24.1:le | rv18 | `rc == 1` -> `<=` (KILLED line) | SURVIVED | none |
| _row_verdict/cmp@+24.1:ge | rv19 | `rc == 1` -> `>=` (KILLED line) | SURVIVED | none |
| _row_verdict/opnd@+24.2:drop | rv20 | drop `k` (KILLED line) | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_h_failed_id_not_passed_in_base_is_not_a_kill |

Chunk 06 (00:28:58 to 00:35:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-06.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06/tmpen5f89op/pyc-base-y_4w_jme
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv21 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06/tmpen5f89op/pyc-0-9rfqoe2a
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 1eacb04144db
rv22 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06/tmpen5f89op/pyc-1-jr3c09qb
RESTORED scripts/mutants.py sha256 1eacb04144db
rv23 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06/tmpen5f89op/pyc-2-ouc7g7e8
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 1eacb04144db
rv24 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-06/tmpen5f89op/pyc-3-4p3keida
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/and@+26.1:swap | rv21 | `rc == 1 and failed` -> `or` | KILLED | test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/opnd@+26.1:drop | rv22 | drop `rc == 1` (failed-only line) | SURVIVED | none |
| _row_verdict/cmp@+26.1:ne | rv23 | `rc == 1` -> `!=` (failed-only line) | KILLED | test_h_failed_id_not_passed_in_base_is_not_a_kill |
| _row_verdict/cmp@+26.1:le | rv24 | `rc == 1` -> `<=` (failed-only line) | SURVIVED | none |

Chunk 07 (00:36:33 to 00:43:18 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-07.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07/tmp9trxjczb/pyc-base-43mr_e7z
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv25 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07/tmp9trxjczb/pyc-0-pjhrh_ef
RESTORED scripts/mutants.py sha256 1eacb04144db
rv26 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07/tmp9trxjczb/pyc-1-76zgv6mm
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 1eacb04144db
rv27 KILLED | 6 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07/tmp9trxjczb/pyc-2-8ezpgiyp
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
rv28 KILLED | 5 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-07/tmp9trxjczb/pyc-3-bv31fqev
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+26.1:ge | rv25 | `rc == 1` -> `>=` (failed-only line) | SURVIVED | none |
| _row_verdict/opnd@+26.2:drop | rv26 | drop `failed` (failed-only line) | KILLED | test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+28.1:ne | rv27 | `rc == 1` -> `!=` (exit-1-0-failed line) | KILLED | 6 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+28.1:le | rv28 | `rc == 1` -> `<=` (exit-1-0-failed line) | KILLED | 5 ids, first test_a_killed_and_survived_exit_0, test_m3_inherited_record_env_is_replaced |

Chunk 08 (00:36:33 to 00:42:48 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-08.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08/tmpchd8xh9h/pyc-base-8diiuh1h
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rv29 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08/tmpchd8xh9h/pyc-0-ywihvxw4
RESTORED scripts/mutants.py sha256 1eacb04144db
rv30 KILLED | 5 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08/tmpchd8xh9h/pyc-1-rt9wyevu
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 1eacb04144db
br01 KILLED | 36 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08/tmpchd8xh9h/pyc-2-0b20ue4g
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
br02 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-08/tmpchd8xh9h/pyc-3-q8jkabnx
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+28.1:ge | rv29 | `rc == 1` -> `>=` (exit-1-0-failed line) | SURVIVED | none |
| _row_verdict/not@+30.1:drop | rv30 | `if not failed:` -> `if failed:` | KILLED | 5 ids, first test_a_killed_and_survived_exit_0, test_m3_inherited_record_env_is_replaced |
| _base_record_verdict/cmp@+3.1:is-not | br01 | `record is None` -> `is not None` | KILLED | 36 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _base_record_verdict/or@+8.1:swap | br02 | `missing or extra` -> `and` | KILLED | 4 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 09 (00:36:33 to 00:43:18 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-09.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09/tmpewrzufb9/pyc-base-t1wjcoye
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
br03 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09/tmpewrzufb9/pyc-0-fn5opl3v
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
br04 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09/tmpewrzufb9/pyc-1-n1y8q3mv
RESTORED scripts/mutants.py sha256 1eacb04144db
sp01 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09/tmpewrzufb9/pyc-2-vh1dk9q3
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
RESTORED scripts/mutants.py sha256 1eacb04144db
sp02 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-09/tmpewrzufb9/pyc-3-m26_2r72
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _base_record_verdict/opnd@+8.1:drop | br03 | drop `missing` | KILLED | 4 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _base_record_verdict/opnd@+8.2:drop | br04 | drop `extra` | SURVIVED | none |
| _scratch_problem/or@+3.1:swap | sp01 | `path == repo or repo in path.parents` -> `and` | KILLED | test_o_setup_refusals[scratch_in], test_o_setup_refusals[scratch_in_missing] |
| _scratch_problem/opnd@+3.1:drop | sp02 | drop `path == repo` | SURVIVED | none |

Chunk 10 (00:43:55 to 00:50:39 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-10.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10/tmp3x5qyrqs/pyc-base-q2k99ibj
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
sp03 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10/tmp3x5qyrqs/pyc-0-dhy4ouwe
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
sp04 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10/tmp3x5qyrqs/pyc-1-wqg74qld
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
sp05 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10/tmp3x5qyrqs/pyc-2-i_k91hkw
RESTORED scripts/mutants.py sha256 1eacb04144db
sp06 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-10/tmp3x5qyrqs/pyc-3-9uo9f7_d
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/cmp@+3.1:ne | sp03 | `path == repo` -> `!=` | KILLED | 4 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/cmp@+3.1:le | sp04 | `path == repo` -> `<=` | KILLED | 4 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/cmp@+3.1:ge | sp05 | `path == repo` -> `>=` | SURVIVED | none |
| _scratch_problem/opnd@+3.2:drop | sp06 | drop `repo in path.parents` | KILLED | test_o_setup_refusals[scratch_in], test_o_setup_refusals[scratch_in_missing] |

Chunk 11 (00:43:55 to 00:50:38 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-11.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11/tmp0r4peknk/pyc-base-gh7n8o19
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
sp07 KILLED | 6 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11/tmp0r4peknk/pyc-0-st_jqght
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
sp08 KILLED | 3 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11/tmp0r4peknk/pyc-1-b8lowg9z
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
sp09 KILLED | 3 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11/tmp0r4peknk/pyc-2-lqwp_g4n
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
sp10 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-11/tmp0r4peknk/pyc-3-wa4ykrvx
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/cmp@+3.2:not-in | sp07 | `repo in path.parents` -> `not in` | KILLED | 6 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/and@+5.1:swap | sp08 | `exists() and not is_dir()` -> `or` | KILLED | test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent], test_scratch_created |
| _scratch_problem/opnd@+5.1:drop | sp09 | drop `path.exists()` | KILLED | test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent], test_scratch_created |
| _scratch_problem/opnd@+5.2:drop | sp10 | drop `not path.is_dir()` | SURVIVED | none |

Chunk 12 (00:43:55 to 00:49:27 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-12.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12/tmpoqc2pjcz/pyc-base-cke5sldz
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
sp11 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12/tmpoqc2pjcz/pyc-0-ru_n1w2t
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
RESTORED scripts/mutants.py sha256 1eacb04144db
sp12 KILLED | 3 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12/tmpoqc2pjcz/pyc-1-vg64p701
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
V1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12/tmpoqc2pjcz/pyc-2-bwoh1lic
    FAILED tests.test_mutants::test_o_setup_refusals[memcap0]
RESTORED scripts/mutants.py sha256 1eacb04144db
cp02 KILLED | 69 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-12/tmpoqc2pjcz/pyc-3-_qg9hwzi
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
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_o_setup_refusals[cap_getrlimit_raises]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_unsupported]
    FAILED tests.test_mutants::test_o_setup_refusals[memcap0]
    FAILED tests.test_mutants::test_o_setup_refusals[memcap_neg]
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
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/not@+5.1:drop | sp11 | `not path.is_dir()` -> `path.is_dir()` | KILLED | test_o_setup_refusals[scratch_file] |
| _scratch_problem/not@+7.1:drop | sp12 | `not path.parent.is_dir()` -> `path.parent.is_dir()` | KILLED | test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent], test_scratch_created |
| _cap_problem/cmp@+3.1:lt | V1 | `cap <= 0` -> `<` (plan V1: 0 accepted) | KILLED | test_o_setup_refusals[memcap0] |
| _cap_problem/cmp@+3.1:gt | cp02 | `cap <= 0` -> `>` | KILLED | 69 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 13 (00:50:46 to 00:56:17 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-13.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13/tmpgl066d3r/pyc-base-s60mdba5
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
cp03 KILLED | 64 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13/tmpgl066d3r/pyc-0-ti02gguy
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
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
cp04 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13/tmpgl066d3r/pyc-1-gtbde1cc
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
RESTORED scripts/mutants.py sha256 1eacb04144db
cp05 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13/tmpgl066d3r/pyc-2-f12_110r
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 1eacb04144db
cp06 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-13/tmpgl066d3r/pyc-3-i0v5bg_m
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _cap_problem/and@+10.1:swap | cp03 | `and` -> `or` (hard-limit line) | KILLED | 64 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/opnd@+10.1:drop | cp04 | drop `hard != RLIM_INFINITY` | KILLED | test_cap_hard_limit_runs[infinity] |
| _cap_problem/cmp@+10.1:eq | cp05 | `hard != RLIM_INFINITY` -> `==` | KILLED | test_cap_hard_limit_runs[infinity], test_o_setup_refusals[cap_hard_below] |
| _cap_problem/cmp@+10.1:lt | cp06 | `hard != RLIM_INFINITY` -> `<` | KILLED | test_o_setup_refusals[cap_hard_below] |

Chunk 14 (00:50:46 to 00:53:56 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-14.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14/tmpxxc4vo58/pyc-base-_7po20s7
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
cp07 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14/tmpxxc4vo58/pyc-0-1n5hkl28
RESTORED scripts/mutants.py sha256 1eacb04144db
cp08 KILLED | 63 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14/tmpxxc4vo58/pyc-1-geod6rnq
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
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
L3 KILLED | 62 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14/tmpxxc4vo58/pyc-2-7mieu8rs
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
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
cp10 KILLED | 64 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-14/tmpxxc4vo58/pyc-3-v068v0b4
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
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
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
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _cap_problem/cmp@+10.1:gt | cp07 | `hard != RLIM_INFINITY` -> `>` | SURVIVED | none |
| _cap_problem/opnd@+10.2:drop | cp08 | drop `hard < cap` | KILLED | 63 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+10.2:le | L3 | `hard < cap` -> `<=` (plan L3) | KILLED | 62 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+10.2:ge | cp10 | `hard < cap` -> `>=` | KILLED | 64 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 15 (00:50:46 to 00:55:58 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-15.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15/tmpklr2bwif/pyc-base-6wqai9oe
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rr01 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15/tmpklr2bwif/pyc-0-vgvb30sh
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
rr02 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15/tmpklr2bwif/pyc-1-90z9g2o9
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
rr03 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15/tmpklr2bwif/pyc-2-0hzevr8k
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
rr04 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-15/tmpklr2bwif/pyc-3-yx8rf5dz
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/not@+14.1:drop | rr01 | `not isinstance(obj, dict)` -> `isinstance` | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+16.1:not-in | rr02 | `"start" in obj` -> `not in` | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+18.1:not-in | rr03 | `"collected" in obj` -> `not in` | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+20.1:not-in | rr04 | `"memory" in obj` -> `not in` | KILLED | 4 ids, first test_mem_base, test_mem_row_is_error_not_killed |

Chunk 16 (00:56:46 to 01:03:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-16.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16/tmptprjsdkq/pyc-base-3vv66rhl
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rr05 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16/tmptprjsdkq/pyc-0-fwb7qkiy
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr06 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16/tmptprjsdkq/pyc-1-z8wxiodz
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr07 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16/tmptprjsdkq/pyc-2-ssewbqo3
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr08 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-16/tmptprjsdkq/pyc-3-f3rjemml
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/or@+21.1:swap | rr05 | memory-entry check `or` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+21.1:drop | rr06 | drop `not isinstance(obj["memory"], str)` | KILLED | test_read_record_shapes |
| _read_record/not@+21.1:drop | rr07 | drop the `not` of the memory str check | KILLED | 4 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| _read_record/opnd@+21.2:drop | rr08 | drop `not isinstance(obj.get("when"), str)` | KILLED | test_read_record_shapes |

Chunk 17 (00:56:46 to 01:02:57 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-17.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17/tmpqn8is_cs/pyc-base-1t7lu_53
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rr09 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17/tmpqn8is_cs/pyc-0-cr8pkgch
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr10 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17/tmpqn8is_cs/pyc-1-h9w1vdx3
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr11 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17/tmpqn8is_cs/pyc-2-bzx4dohf
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr12 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-17/tmpqn8is_cs/pyc-3-76hau65x
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/not@+21.2:drop | rr09 | drop the `not` of the when str check | KILLED | 4 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| _read_record/or@+26.1:swap | rr10 | `starts != 1 or len(collected) != 1` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+26.1:drop | rr11 | drop `starts != 1` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.1:eq | rr12 | `starts != 1` -> `==` | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 18 (00:56:46 to 01:02:52 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-18.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18/tmp58a44kug/pyc-base-z_uovlux
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rr13 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18/tmp58a44kug/pyc-0-pphfuk6q
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr14 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18/tmp58a44kug/pyc-1-iqqv6f4z
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr15 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18/tmp58a44kug/pyc-2-d79rq7fy
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr16 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-18/tmp58a44kug/pyc-3-f6othr1l
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+26.1:lt | rr13 | `starts != 1` -> `<` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.1:gt | rr14 | `starts != 1` -> `>` | KILLED | test_read_record_shapes |
| _read_record/opnd@+26.2:drop | rr15 | drop `len(collected) != 1` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.2:eq | rr16 | `len(collected) != 1` -> `==` | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 19 (01:04:29 to 01:11:10 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-19.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19/tmp20cv_6qn/pyc-base-9zhfjvz3
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rr17 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19/tmp20cv_6qn/pyc-0-47679jea
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr18 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19/tmp20cv_6qn/pyc-1-84xk4482
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr19 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19/tmp20cv_6qn/pyc-2-nv52ur5e
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr20 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-19/tmp20cv_6qn/pyc-3-5phc03v3
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+26.2:lt | rr17 | `len(collected) != 1` -> `<` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.2:gt | rr18 | `len(collected) != 1` -> `>` | KILLED | test_read_record_shapes |
| _read_record/or@+28.1:swap | rr19 | collected check `or` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+28.1:drop | rr20 | drop `not isinstance(collected[0], list)` | SURVIVED | none |

Chunk 20 (01:04:29 to 01:09:34 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-20.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/_mutants_rec.py sha256 860c733d1e1506e9b0c584c02666d0fd293f93f38eb409449271c6a7e490d8af == 7a8f58d0fd2c:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20/tmpp9c365bv/pyc-base-ewl5a7op
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
rr21 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20/tmpp9c365bv/pyc-0-7uox4wff
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
rr22 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20/tmpp9c365bv/pyc-1-57649naa
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
rr23 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20/tmpp9c365bv/pyc-2-8e5h1qc_
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
pm01 KILLED | 44 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-20/tmpp9c365bv/pyc-3-_70bbe76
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/not@+28.1:drop | rr21 | drop the `not` of the list check | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/opnd@+28.2:drop | rr22 | drop `not all(isinstance(n, str) ...)` | KILLED | test_read_record_shapes |
| _read_record/not@+28.2:drop | rr23 | drop the `not` of the all-str check | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/and@+2.1:swap | pm01 | `and` -> `or` | KILLED | 44 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 21 (01:04:29 to 01:09:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-21.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/_mutants_rec.py sha256 860c733d1e1506e9b0c584c02666d0fd293f93f38eb409449271c6a7e490d8af == 7a8f58d0fd2c:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21/tmpoli24v57/pyc-base-ojolw_79
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
pm02 KILLED | 44 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21/tmpoli24v57/pyc-0-vn3q8kat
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
pm03 KILLED | 43 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21/tmpoli24v57/pyc-1-ji90fn3z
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
pm04 KILLED | 33 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21/tmpoli24v57/pyc-2-w494r5ft
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
a1m KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-21/tmpoli24v57/pyc-3-6ssxccwn
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| pytest_runtest_makereport/opnd@+2.1:drop | pm02 | drop `call.excinfo is not None` | KILLED | 44 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/cmp@+2.1:is | pm03 | `is not None` -> `is None` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/opnd@+2.2:drop | pm04 | drop `isinstance(..., MemoryError)` | KILLED | 33 ids, first test_a_killed_and_survived_exit_0, test_b2_base_exit_1_with_0_failed_stops[hook] |
| a1m | a1m | `if set(results) != set(base):` -> `if set(base) - set(results):` (132 A1 a1m) | KILLED | test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |

Chunk 22 (01:12:23 to 01:19:03 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-22.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22/tmpgic2j7iy/pyc-base-52rqk5zg
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
S1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22/tmpgic2j7iy/pyc-0-rutfe623
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
S2 KILLED | 3 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22/tmpgic2j7iy/pyc-1-njr0y9vh
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
S3 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22/tmpgic2j7iy/pyc-2-twdqf8h9
RESTORED scripts/mutants.py sha256 1eacb04144db
S4 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-22/tmpgic2j7iy/pyc-3-8jazhkfc
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_scratch_created
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| S1 | S1 | mkdir dropped, the old `is not a directory` refusal restored (_make_scratch) | KILLED | test_scratch_created |
| S2 | S2 | mkdir before the inside-repo check (_scratch_problem) | KILLED | test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_in_missing], test_scratch_created |
| S3 | S3 | `mkdir(exist_ok=True)` -> `parents=True` | SURVIVED | none |
| S4 | S4 | mkdir moved back before the ref check (main) | KILLED | test_o_setup_refusals[scratch_badref], test_scratch_created |

Chunk 23 (01:12:23 to 01:19:03 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-23.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/_mutants_rec.py sha256 860c733d1e1506e9b0c584c02666d0fd293f93f38eb409449271c6a7e490d8af == 7a8f58d0fd2c:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23/tmpkbsr8f__/pyc-base-4oehxwrb
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
C1 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23/tmpkbsr8f__/pyc-0-k3ciydmb
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
C2 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23/tmpkbsr8f__/pyc-1-5z1cleje
    FAILED tests.test_mutants::test_x2_no_collection_record
RESTORED scripts/mutants.py sha256 1eacb04144db
C3 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23/tmpkbsr8f__/pyc-2-bdp3xotv
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
L1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-23/tmpkbsr8f__/pyc-3-p23nv951
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| C1 | C1 | collection compare disabled (`if missing or extra:` -> `if False:`) | KILLED | 4 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| C2 | C2 | record None accepted in `_base_record_verdict` | KILLED | test_x2_no_collection_record |
| C3 | C3 | plugin hook renamed to `pytest_collection_modifyitems` | KILLED | test_v_deselect |
| L1 | L1 | LAUNCHER's setrlimit dropped (`pass`) | KILLED | test_cap_in_child[2048000000] |

Chunk 24 (01:12:23 to 01:19:03 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-24.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24/tmpkjcmicvo/pyc-base-b04xxxd3
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
L2 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24/tmpkjcmicvo/pyc-0-dcp8tjdt
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 1eacb04144db
M1 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24/tmpkjcmicvo/pyc-1-ud8g5tk_
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
RESTORED scripts/mutants.py sha256 1eacb04144db
M2 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24/tmpkjcmicvo/pyc-2-sqjm5k04
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
RESTORED scripts/mutants.py sha256 1eacb04144db
R1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-24/tmpkjcmicvo/pyc-3-sbtjxbfa
    FAILED tests.test_mutants::test_no_run_record_row
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| L2 | L2 | hard-limit check dropped | KILLED | test_o_setup_refusals[cap_hard_below] |
| M1 | M1 | memory branch dropped (`if memory:` -> `if False:`) | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase |
| M2 | M2 | memory branch moved after the KILLED branch | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase |
| R1 | R1 | no-run-record branch dropped | KILLED | test_no_run_record_row |

Chunk 25 (01:20:09 to 01:26:18 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-25.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25 --timeout 300`, mutants exit 1. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/_mutants_rec.py sha256 860c733d1e1506e9b0c584c02666d0fd293f93f38eb409449271c6a7e490d8af == 7a8f58d0fd2c:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25/tmpf03a6u29/pyc-base-f4nj79y9
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
D1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25/tmpf03a6u29/pyc-0-kr7learb
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
E1 ERROR (no run record) | 36 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25/tmpf03a6u29/pyc-1-aw3zdhws
RESTORED scripts/mutants.py sha256 1eacb04144db
P1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25/tmpf03a6u29/pyc-2-_klmq_1d
    FAILED tests.test_mutants::test_mem_setup_phase
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
U1 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-25/tmpf03a6u29/pyc-3-0_h445ij
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 1
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| D1 | D1 | duplicate-collected refusal dropped (`len(collected) != 1` -> `not collected`) | KILLED | test_read_record_shapes |
| E1 | E1 | `MUTANTS_RECORD` set with setdefault | ERROR (no run record) | none |
| P1 | P1 | hook limited to `call.when == "call"` | KILLED | test_mem_setup_phase |
| U1 | U1 | PLUGIN existence check dropped | KILLED | test_o_setup_refusals[plugin_missing] |

Chunk 26 (01:20:09 to 01:25:49 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-26.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26/tmprin17ltn/pyc-base-24xfft_v
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
nr1 KILLED | 2 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26/tmprin17ltn/pyc-0-v53xo5ic
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
RESTORED scripts/mutants.py sha256 1eacb04144db
br1 KILLED | 35 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26/tmprin17ltn/pyc-1-0qza8h4g
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
br2 KILLED | 35 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26/tmprin17ltn/pyc-2-6s6zyxgr
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
br3 KILLED | 4 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-26/tmprin17ltn/pyc-3-u5epoiie
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| nr1 | nr1 | _row_verdict other-call: `_memory_ids(record)` -> `[]` | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase |
| br1 | br1 | _base_record_verdict other-call: `junit_key(n)` -> `(n, n)` | KILLED | 35 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| br2 | br2 | _base_record_verdict subscript: `record["collected"]` -> `[1:]` | KILLED | 35 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| br3 | br3 | _base_record_verdict binop: `collected - set(base)` -> `set(base) - collected` | KILLED | 4 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 27 (01:20:09 to 01:26:17 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw python3 scripts/mutants.py --ref 7a8f58d --rows /tmp/scratch/i2-140-r1-_6f5tkuq/gen/chunk-27.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27
REF 7a8f58d = 7a8f58d0fd2c45ba5f004dedbfd44bdb17b0eb76
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7a8f58d0fd2c:pyproject.toml
FILE scripts/_mutants_rec.py sha256 860c733d1e1506e9b0c584c02666d0fd293f93f38eb409449271c6a7e490d8af == 7a8f58d0fd2c:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 1eacb04144db4970d1eff5dbf74a349cc81096f702cb900a737602d101b5eae2 == 7a8f58d0fd2c:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7a8f58d0fd2c:tests/conftest.py
FILE tests/test_mutants.py sha256 444f47b5b687411e8fce0953b43c5ce6676129fbe74cb906d9b51b5deb2ff0d0 == 7a8f58d0fd2c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27/tmphv9s5lk2/pyc-base-q18l0705
BASE exit 0 | 98 ids | 7a8f58d0fd2c | 98 passed, 0 skipped
cc1 SURVIVED | 0 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27/tmphv9s5lk2/pyc-0-5pgt6s8x
RESTORED scripts/mutants.py sha256 1eacb04144db
rr24 KILLED | 37 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27/tmphv9s5lk2/pyc-1-9k83rolk
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 1eacb04144db
rr25 KILLED | 1 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27/tmphv9s5lk2/pyc-2-thfg282r
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 1eacb04144db
pm05 KILLED | 3 failed of 98 ids | ENV True /tmp/scratch/i2-140-r1-_6f5tkuq/mut-27/tmphv9s5lk2/pyc-3-eya67yyk
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
RESTORED scripts/_mutants_rec.py sha256 860c733d1e15
ROWS 4
mutants exit 0
```

Mutant base: 98 ids at 7a8f58d0fd2c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| cc1 | cc1 | _cap_problem other-call: `getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA` | SURVIVED | none |
| rr24 | rr24 | _read_record augassign: `starts += 1` -> `+= 2` | KILLED | 37 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| rr25 | rr25 | _read_record other-call/subscript: `obj["when"]` -> `"call"` | KILLED | test_read_record_shapes |
| pm05 | pm05 | pytest_runtest_makereport other-call: `_write(...)` dropped | KILLED | test_mem_base, test_mem_row_is_error_not_killed, test_mem_setup_phase |

Outcomes (counted from the 27 tables' Outcome cells): 108 rows, 92 KILLED, 15 SURVIVED, 1 ERROR. Every run exited 0 except chunk 25 (exit 1, the E1 ERROR row); every BASE was `98 ids`, and no row was IDS CHANGED.

Plan ids (04 Mutant ids, 03 steps 1-5), result and killer as measured:
- a1m KILLED by test_g3_row_only_adds_ids_is_ids_changed[g3] and [g3f] (132 A1 F1 closed).
- S1 KILLED (test_scratch_created); S2 KILLED (scratch_in_missing and others); S4 KILLED (scratch_badref, test_scratch_created). S3 SURVIVED: see survivors.
- C1 KILLED by test_6a_abort_shapes[i], [ii], [iii] and test_x_base_ids_differ_from_collection; C2 KILLED (test_x2_no_collection_record); C3 KILLED by test_v_deselect (measured, as 03 step 3 expected).
- L1 KILLED by test_cap_in_child[2048000000] only (as Extra research 4 says: [default] holds by inheritance under step 8); L2 KILLED (cap_hard_below); L3 KILLED (62 ids: every inner run under the outer 3,072,000,000 hard limit is refused with `<=`, plus test_cap_hard_limit_runs[equal]).
- V1 KILLED (memcap0). M1, M2 KILLED (test_mem_row_is_error_not_killed, test_mem_setup_phase). R1 KILLED (test_no_run_record_row). D1 KILLED (test_read_record_shapes). P1 KILLED by test_mem_setup_phase. U1 KILLED (plugin_missing).
- E1: `ERROR (no run record) | 36 failed of 98 ids`, not KILLED. Cause: E1 makes the inner runners keep the inherited MUTANTS_RECORD, which inside step 8 is the outer row's own record file, so the inner pytest sessions append their `start` and `collected` lines to it and the outer `_read_record` refuses it (C3's "a record shared by two sessions fails closed", working on the outer run). The runner cannot show the killer through itself. Direct probe in a scratch worktree of 7a8f58d with only E1 applied (`/tmp/scratch/i2-140-r1-_6f5tkuq/wt-e1`, removed afterwards; MUTANTS_RECORD unset as a top-level run has it):
```
$ git worktree add --detach -q /tmp/scratch/i2-140-r1-_6f5tkuq/wt-e1 7a8f58d   # then the E1 replacement applied with a python3 -I -c edit; git diff --stat:
 scripts/mutants.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
$ (in /tmp/scratch/i2-140-r1-_6f5tkuq/wt-e1) env -u MUTANTS_RECORD PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-0ctksdzw timeout 300 python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py -k "test_m3 or test_a_killed" 2>&1 | tail -4
tests/test_mutants.py:118: AssertionError
=========================== short test summary info ============================
FAILED tests/test_mutants.py::test_m3_inherited_record_env_is_replaced - Asse...
1 failed, 1 passed, 96 deselected in 4.78s
```
test_m3 fails under E1 and test_a passes, so the planned killer holds; the runner row stays ERROR, which is not counted as KILLED (I3/A1 judge). The `python3 -I -c` edit ran without the two pyc variables (it imports only the standard library and wrote no file under the repo); I made a new pyc dir `/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q` for every later command (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q
```

Survivors (a survivor is a finding, not a pass):
- Gaps on lines item 140 added (no fixture kills them; written back to I1, see Deviations "Findings"):
  - `_base_record_verdict/opnd@+8.2:drop` (br04): no fixture has a junit id that pytest did not collect (an EXTRA id), so `if missing:` alone passes every test. A conftest that adds a junit testcase for an id not in `session.items` (for example a `pytest_runtest_logreport` of a synthetic report) would kill it; not measured.
  - `_scratch_problem/opnd@+5.2:drop` (sp10): no fixture runs with an existing `--scratch` directory (the usual agent call, a mkdtemp dir plus an existing subdir). Under sp10 an existing dir is refused as "not a directory". A case `--scratch <tmp>` (existing, empty) expecting the normal run with no SCRATCH line would kill it.
  - `_scratch_problem/opnd@+3.1:drop` (sp02) and `_scratch_problem/cmp@+3.1:ge` (sp05): no fixture passes `--scratch` equal to the repo root, and every fixture scratch path (`afile`, `new`, `nope/sub`) sorts before `repo` in the same tmp dir, so `path >= repo` is never True there. A `--scratch <root>` case and a sibling that sorts after `repo` (e.g. `<tmp>/zz`) would kill them. The inside-the-repo condition is the same as 124's (moved from `main`); 124's tests had the same gap.
  - `_read_record/opnd@+28.1:drop` (rr20): 04's 10 shapes have no `collected` value that is not a list; a str value (`{"collected": "tests/a.py::t"}`) passes the all-str test, so dropping the list test passes. A shape `collected "x"` would kill it.
  - cc1 (`getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA`): the cap tests fake `getrlimit` with a lambda that ignores its argument, and here RLIMIT_DATA and RLIMIT_AS are both unlimited outside step 8 and RLIMIT_DATA is unlimited inside it, so nothing pins which limit `_cap_problem` reads. A fake that returns the low hard limit only for `resource.RLIMIT_AS` would kill it.
- Equivalent on lines item 140 added:
  - `_cap_problem/cmp@+10.1:gt` (cp07, `hard > RLIM_INFINITY`): `resource.RLIM_INFINITY` is `-1` here (measured: `python3 -c 'import resource; print(resource.RLIM_INFINITY, ...)'` printed `-1 (-1, -1) (-1, -1)`), and getrlimit returns -1 or a non-negative int, so `hard > -1` equals `hard != -1` for every value it can return.
  - S3 (`mkdir(parents=True, exist_ok=True)`): under 04's order the parent is checked in `_scratch_problem` (`parent does not exist`, scratch_noparent) before `_make_scratch` runs, so `parents=True` never has a missing parent to make. 03 step 2 expected S3 KILLED by scratch_noparent; that held for 03's draft where the parent test sat next to the mkdir, not for 04 C4's split (a Deviation for I1/R3, item 119).
- On unchanged kill-logic lines of `_row_verdict` (item 124; only the return tuple grew a 5th value): rv16 (drop `rc == 1` on the KILLED line), rv18 (`<=`), rv19 (`>=`), rv22 (drop `rc == 1` on the failed-only line), rv24 (`<=`), rv25 (`>=`), rv29 (`>=` on the exit-1-0-failed line). These lines are reached only with `rc in (0, 1)` (the `rc not in (0, 1)` branch above returns first), so `rc <= 1` is always True and `rc >= 1` is `rc == 1`; and a pytest exit 0 never comes with a failed id, so `k`/`failed` non-empty already implies rc 1. Pre-existing since item 124, not changed by 140.

NOT LISTED kinds with n > 0 (items 114, 125):
- `_row_verdict` other-call 17: nr1 (`_memory_ids(record)` -> `[]`, KILLED), the only new call; the other 16 (`_counts`, `set` x6, `sorted` x3, `len` x2, `_ids`, `results.items`, `join`, the f-string calls) are on item 124 lines; none: unchanged lines. subscript 2 (`_counts(results)["error"]`, `base[(c, n)]`), binop 2 (the two set differences), int-constant 5 (`(0, 1)` and the three `1`s of `rc == 1`, which are the cmp rows rv17-rv19, rv23-rv25, rv27-rv29): none: unchanged lines.
- `_base_record_verdict` other-call 7: br1 (`junit_key(n)` -> `(n, n)`, KILLED); `sorted` x2, `set(base)` x2, `len` x2 not rowed (the `len` texts are pinned by the exact lines `-1 +0` / `-2 +0` of test_x and 6a). subscript 1: br2 (`record["collected"]` -> `[1:]`, KILLED). binop 3: br3 (`collected - set(base)` swapped, KILLED); `set(base) - collected` (the EXTRA side) not rowed, same gap as br04; the list `+` not rowed (the MISSING lines are pinned by test_x and 6a).
- `_scratch_problem` other-call 5: `path.exists()`, `path.is_dir()`, `path.parent.is_dir()` are mutated by the key rows sp08-sp12; `Path(arg)` and `.resolve()` not rowed (every fixture passes an absolute, non-symlinked path, so dropping `resolve` would show only on a relative or symlinked `--scratch`).
- `_cap_problem` other-call 2: cc1 (SURVIVED, above); `type(e).__name__` is pinned by the exact texts of cap_unsupported and cap_getrlimit_raises. int-constant 1 (the `0` of `cap <= 0`): V1 and cp02 mutate that compare; the constant itself not rowed (`cap <= 1` would differ only for `--mem-cap 1`, which no fixture uses).
- `_read_record` other-call 14, subscript 7, augassign 1, int-constant 7: rr24 (augassign `starts += 1` -> `+= 2`, KILLED) and rr25 (`obj["when"]` -> `"call"` in the `memory.append` call, KILLED); the `isinstance`/`all` calls are the key rows rr05-rr09, rr19-rr23; the `1`s are the cmp rows rr12-rr18; `json.loads`, `read_text`, `splitlines`, `collected.append`, `obj.get`, `obj["collected"]`, `obj["memory"]`, `collected[0]` and the initial `0` not rowed (each change makes test_read_record_shapes' good shape differ or crash, not measured).
- `pytest_runtest_makereport` other-call 2: pm05 (`_write(...)` -> `pass`, KILLED); `isinstance` is the key row pm04 (KILLED).

Check block (`conjuncts.py --check`, item 125), run on this 05 with the tables above in place:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/05-build-report.md; echo "exit $?"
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
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/05-build-report.md; echo "exit $?"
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
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/05-build-report.md; echo "exit $?"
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
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/05-build-report.md; echo "exit $?"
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
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/05-build-report.md; echo "exit $?"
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
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-tb1ri4_q python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/05-build-report.md; echo "exit $?"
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

Bytecode guard for the commands after the check-block paste (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r1-_6f5tkuq/pyc-_5hwo88a python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r1-_6f5tkuq/pyc-_5hwo88a
```

Rule text vs fixtures (item 121), the docstring clauses of scripts/mutants.py at 7a8f58d:
| Clause | Fixture outcomes it speaks about | Result |
|---|---|---|
| c1 "A row's id set must equal BASE's, else IDS CHANGED" | g (-1 +0), g2 (-1 +1), g3 (-0 +1), g3f (-0 +1, 1 failed); a1m KILLED | holds |
| c2 "BASE ids must equal the ids pytest collected in that same run (run record plugin, not stdout), else BASE ERROR" | test_x (-1 +0), 6a (i)-(iii), test_x2 (no collection record); every existing BASE-ok case prints its old line (6 = 6, test_v 5 = 5) | holds |
| c3 "A MemoryError in any recorded phase (setup, call, teardown) is ERROR (memory) / BASE ERROR (memory), never KILLED, with one MEMORY line per id" | test_mem_row_is_error_not_killed (call), test_mem_setup_phase (setup), test_mem_base (BASE) | holds for setup and call; silent for teardown (no fixture raises MemoryError in a teardown; the hook does not look at the phase and P1 shows the setup phase is pinned). Named for I1, see Findings |
| c4 "--mem-cap: RLIMIT_AS bytes per pytest child, default 3072000000, > 0, not above the inherited hard limit (equal is allowed)" | test_cap_in_child[default, 2048000000], memcap0, memcap_neg, cap_hard_below, test_cap_hard_limit_runs[equal, infinity] | holds |
| c4b "the env-line and module-check children are not capped" | none | silent: no fixture reads the limit in those children (named, Findings) |
| c4c "There is no 'no cap' value; an unreadable limit is SETUP: memory cap not supported (<Error>)" | cap_unsupported (`ModuleNotFoundError`), cap_getrlimit_raises (`OSError`) | holds |
| c5 "--scratch is created if missing (last component only, its parent must exist), never inside the repo; SCRATCH created first" | test_scratch_created, scratch_noparent, scratch_in_missing, scratch_in, scratch_file | holds (S3 equivalent, above) |
| c6 "exit 1 also for ERROR (memory) and ERROR (no run record)" | mem_row, mem_setup_phase, no_run_record_row: exit 1 each | holds |
| c7 "exit 2 also for the --mem-cap and memory cap texts, BASE ERROR (memory), the two collection texts" | memcap0, memcap_neg, cap_*, mem_base, test_x, test_x2, 6a (i)-(iii): exit 2 each | holds |
| c8 "the plugin is copied from scripts/_mutants_rec.py ...; a missing file is a SETUP line" | plugin_missing; every runner case loads the copy (test_m3: the inherited env does not reach it) | holds |
| c9 "--scratch is created only after every SETUP check passes" | scratch_badref (bad ref, `<tmp>/new` absent), scratch_in_missing; S4 KILLED | holds |
| c10 "MUTANTS_RECORD (always assigned, never inherited)" | test_m3 (direct probe under E1: fails) | holds |

## Test output (round 2, pasted)

### Round 2 build
Send-back: work/140/06-verification.md round 1 (I3 FAIL, 2164229), Problems 1-5; plan: work/140/04-build-plan.md `## Round 2 (2026-12-09, I1, after I3 FAIL round 1)` (I1, FIT WITH CHANGES, 98faf72). Branch daily-fixes/2026-12-08, HEAD at round 2 start `98faf72ec074d23f1289964f0bec6b5b987353f4` (98faf72; holds build 7a8f58d, round 1 05, I3's 06 and I1's round 2 plan). Scratch dir (mkdtemp, prefix `i2-140-r2-`): `/tmp/scratch/i2-140-r2-44ankbbm`. Nothing under ccbot/ or config/ changes; the import block of scripts/mutants.py (141's lines) is untouched.

Changes (exactly 04 round 2; expected texts are 04's, written as the plan gives them, none adjusted):
- `scripts/mutants.py` (R2-C3): docstring only. The c4b sentence "...then execs pytest; the env-line and module-check children are not capped." becomes "...then execs pytest." (the paragraph is re-wrapped to the same 3 lines, so no code line moves).
- `scripts/_mutants_rec.py` (R2-C2 step 2): module global `_PATH = None`; `pytest_configure` does `global _PATH` / `_PATH = os.environ["MUTANTS_RECORD"]` before its write; `_write` opens `_PATH`. Docstring: "writes JSON lines to the file $MUTANTS_RECORD names when pytest_configure runs (read once, so a test that changes the variable cannot move or break the record)". No try/except; a missing variable at configure is still a KeyError (fail closed); `_write` before configure would be `open(None)`, a TypeError (fail closed).
- `tests/test_mutants.py`:
  - R2-C2 step 1: module-level autouse fixture `_no_inherited_record` (`monkeypatch.delenv("MUTANTS_RECORD", raising=False)`) with the why in its docstring.
  - F1 `test_base_record_verdict_sides[same, missing, extra, both]` (unit, no git; base built with `mutants.junit_key`).
  - F2 `test_scratch_existing_dir_used`.
  - F3 `test_o_setup_refusals[scratch_root]`.
  - F4 `test_scratch_created` parametrized on `name` (`[new]`, `[zzz]`).
  - F5 `_RECORD_SHAPES["collectedstr"]`.
  - F6 `test_mem_teardown_phase`.
  - F7 helper `_fake_getrlimit(monkeypatch, hard)` (answers `(1, hard)` only for RLIMIT_AS, unlimited for others, returns `asked`), used by `cap_hard_below` and `test_cap_hard_limit_runs[equal, infinity]`, each asserting `asked == [resource.RLIMIT_AS]`.
  - F8 `test_row_exit_0_with_failed_is_error[k, nb]`.
  - F9 `test_plugin_record_path_fixed_at_configure` (unit, `exec(compile(...))`, no import, no pyc); imports `SimpleNamespace`.

File listing (items 123/128), from the repo root before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/_mutants_rec.py
 M scripts/mutants.py
 M tests/test_mutants.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
$ git diff --stat
 scripts/_mutants_rec.py |   9 +++-
 scripts/mutants.py      |   4 +-
 tests/test_mutants.py   | 132 +++++++++++++++++++++++++++++++++++++++++++++---
 3 files changed, 134 insertions(+), 11 deletions(-)
```
All three listed paths are this round's; no listed path from another item. Log field: `3 files changed`.

Environment (RI-015, item 107). The pyc dir was made with the mkdtemp command (prefix `pyc-`) inside this round's scratch dir before any test ran, and `/tmp/scratch/i2-140-r2-44ankbbm/stamp` touched (02:10:10 UTC). One edit command (a `python3 -` heredoc using only pathlib, the c4b docstring edit) ran before I exported the two variables; it imports no repo module, and `find` below shows no new pyc. Every later python3/pytest/mutants/conjuncts command carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw
```

Check 1 (04 round 2 check 1: no code line of scripts/mutants.py changes), before the build commit, against the checkout (re-run at the build sha below):
```
$ git diff 7a8f58d -- scripts/mutants.py
diff --git a/scripts/mutants.py b/scripts/mutants.py
index 3ebda98..3f681bc 100644
--- a/scripts/mutants.py
+++ b/scripts/mutants.py
@@ -30,8 +30,8 @@ MemoryError".
 
 --mem-cap: RLIMIT_AS address space in bytes (not RAM) per pytest child, default 3072000000 (= `ulimit -v
 3000000`), > 0, not above the inherited hard limit (equal is allowed). Each pytest child starts through an
-exec launcher that sets the limit and then execs pytest; the env-line and module-check children are not
-capped. There is no "no cap" value; an unreadable limit is `SETUP: memory cap not supported (<Error>)`.
+exec launcher that sets the limit and then execs pytest. There is no "no cap" value; an unreadable limit is
+`SETUP: memory cap not supported (<Error>)`.
 
 --scratch is created if missing (last component only, its parent must exist), never inside the repo, and
 only after every SETUP check passes; the run then prints `SCRATCH created <path>` first.
$ git diff 7a8f58d -- scripts/mutants.py | grep -c '^[-+][^-+]'
4
```
4 = 2 docstring lines removed + 2 added, all inside the docstring (L30-L37 hunk); the line count of the file is unchanged, so every round 1 anchor and body-relative key loc holds.

Check 2 (RI-008, RI-015):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3.11 -m py_compile scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py; echo "exit $?"
exit 0
$ find scripts tests -name '*.pyc' -newer /tmp/scratch/i2-140-r2-44ankbbm/stamp; echo "find exit $?"
find exit 0
```
(`find` printed no path.)

Check 3 (04 round 2 check 3; 04 expects 109 ids in tests/test_mutants.py):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py tests/test_safety.py
........................................................................ [ 61%]
..............................................                           [100%]
118 passed in 82.32s (0:01:22)
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 -m pytest -q -p no:cacheprovider --collect-only tests/test_mutants.py | tail -1
109 tests collected in 0.09s
```
tests/test_mutants.py 98 -> 109 (+11: F1 4, F2 1, F3 1, F4 +1 net, F6 1, F8 2, F9 1; F5 and F7 add no id), as 04 expects; tests/test_safety.py 9. F8 leg k at the unmutated build exits 0 with test_f failed, as 04 states (the test passes; no finding).

Connectivity (round 2): no new function in scripts/; the plugin's new `_PATH` global is set in `pytest_configure` and read in `_write`, the only writer; the autouse fixture and `_fake_getrlimit` are used (every test / cap_hard_below and test_cap_hard_limit_runs). Missing-data grep: `grep -rnE "<pattern>" ccbot/ | wc -l` printed `38`, `git diff --stat HEAD -- ccbot/ config/` printed nothing (0 new or changed hits under ccbot/); the same pattern plus `: (float|int) = [0-9]|TODO|FIXME` on the added lines of scripts/ and tests/ (`git diff -U0 HEAD -- scripts tests | grep '^+' | grep -nE ...`) printed nothing (exit 1). `_PATH = None` is not a numeric default: an unset path makes `open(None)` raise (fail closed, never a defaulted record). No new `<`/`>` test.

### Round 2 mutants, suite and checks
Build commit: `bf3e3bf0e54f57de79425aeaa5cca84f61b5348b` (bf3e3bf; code + this 05's round 2 build part, items 053/124). Every command below ran at that commit, with the checkout clean outside work/ and logs/.

Check 1 at the build sha (04 round 2 check 1). `git diff dac02f1 bf3e3bf -- scripts/mutants.py` (the whole item 140 change to the runner, round 1 plus round 2), pasted whole:
```
$ git diff dac02f1 bf3e3bf -- scripts/mutants.py
diff --git a/scripts/mutants.py b/scripts/mutants.py
index 1fa13a2..3f681bc 100644
--- a/scripts/mutants.py
+++ b/scripts/mutants.py
@@ -1,27 +1,46 @@
 """Run mutant rows on a fresh detached worktree of one committed sha, against one test selection (item 124).
 
     python3 scripts/mutants.py --ref <sha> --rows <rows.json> --paths <p> [<p> ...] [-k <expr>]
-        [--deselect <nodeid>]... [--scratch <dir>] [--timeout 600] [--repo <root>]
+        [--deselect <nodeid>]... [--scratch <dir>] [--timeout 600] [--mem-cap 3072000000] [--repo <root>]
 
 rows.json is a JSON list of {"id", "file", "anchor", "replacement"}: each row replaces the one exact
 occurrence of `anchor` in `file` (repo-relative) with `replacement`.
 
-Exit codes: 0 every row KILLED or SURVIVED; 1 any row ERROR, ANCHOR MISSING or IDS CHANGED; 2 setup
-(a `SETUP:` line), STALE, NOT IN COMMIT, DIRTY, ENV ERROR before BASE, BASE ERROR, NOT RESTORED. A run
+Exit codes: 0 every row KILLED or SURVIVED; 1 any row ERROR (also `ERROR (memory)` and `ERROR (no run
+record)`), ANCHOR MISSING or IDS CHANGED; 2 setup (a `SETUP:` line, also the --mem-cap and memory cap
+texts), STALE, NOT IN COMMIT, DIRTY, ENV ERROR before BASE, BASE ERROR (also `BASE ERROR (memory)`, `BASE
+ERROR (ids differ from collection: -<m> +<n>)` and `BASE ERROR (no collection record)`), NOT RESTORED. A run
 that exits 2 is not evidence.
 
 One selection per run: BASE runs the unmutated worktree once on the selection (no flake re-run), and every
-row runs that same selection. BASE is not a row. A row's id set must equal BASE's, else IDS CHANGED. A kill
-is a failed id that passed in BASE. Results come from the exit code and junit only (RI-012), never from
-pytest's text output. Before BASE every probed file (each row file, every file under each --paths entry,
-tracked conftest.py and pyproject.toml) must hash equal to its blob at the sha, and `git status --porcelain
+row runs that same selection. BASE is not a row. A row's id set must equal BASE's, else IDS CHANGED. BASE
+ids must equal the ids pytest collected in that same run (run record plugin, not stdout), else BASE ERROR.
+A kill is a failed id that passed in BASE. A MemoryError in any recorded phase (setup, call, teardown) is
+`ERROR (memory)` for a row and `BASE ERROR (memory)` for BASE, never KILLED, with one `    MEMORY <id>` line
+per id. Results come from the exit code, junit and the run record only (RI-012), never from pytest's text
+output. Before BASE every probed file (each row file, every file under each --paths entry, tracked
+conftest.py and pyproject.toml) must hash equal to its blob at the sha, and `git status --porcelain
 --untracked-files=all` must print 0 lines; the same is re-checked after each restore (items 120, 122).
 
-The repo's working files are never opened for writing: the worktree, the junit files and every `pyc-`
-prefix dir live in a TemporaryDirectory under --scratch (or the system temp dir), never in the repo, removed
-in `finally` (RI-009). Each pytest run gets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and
-the child's own `sys` line must print `True <prefix>` (RI-015). Known limit: BASE runs once, so a flaky id
-can still give a false kill or a false IDS CHANGED.
+Run record (item 140): the plugin is copied from scripts/_mutants_rec.py into the temp dir (a missing file
+is a SETUP line) and loaded as `-p _mutants_rec`; each pytest run writes a fresh record file named by
+MUTANTS_RECORD (always assigned, never inherited). A missing or malformed record is `BASE ERROR (no
+collection record)` for BASE and `ERROR (no run record)` for a row, never "all collected" or "no
+MemoryError".
+
+--mem-cap: RLIMIT_AS address space in bytes (not RAM) per pytest child, default 3072000000 (= `ulimit -v
+3000000`), > 0, not above the inherited hard limit (equal is allowed). Each pytest child starts through an
+exec launcher that sets the limit and then execs pytest. There is no "no cap" value; an unreadable limit is
+`SETUP: memory cap not supported (<Error>)`.
+
+--scratch is created if missing (last component only, its parent must exist), never inside the repo, and
+only after every SETUP check passes; the run then prints `SCRATCH created <path>` first.
+
+The repo's working files are never opened for writing: the worktree, the junit files, the plugin copy, the
+record files and every `pyc-` prefix dir live in a TemporaryDirectory under --scratch (or the system temp
+dir), never in the repo, removed in `finally` (RI-009). Each pytest run gets PYTHONDONTWRITEBYTECODE=1 and a
+fresh PYTHONPYCACHEPREFIX, and the child's own `sys` line must print `True <prefix>` (RI-015). Known limit:
+BASE runs once, so a flaky id can still give a false kill or a false IDS CHANGED.
 """
 import argparse
 import hashlib
@@ -44,10 +63,19 @@ junit_key, read_junit, JunitError = _pg.junit_key, _pg.read_junit, _pg.JunitErro
 
 # Words a runner line can start with; no row id may be one of them (BASE and ROWS lines stay unique).
 RESERVED = ("BASE", "ROWS", "ENV", "FILE", "REF", "SELECT", "CLEAN", "STALE", "DIRTY", "SETUP", "STOPPED",
-            "RESTORED")
+            "RESTORED", "SCRATCH", "MEMORY")
 ROW_ID = re.compile(r"[A-Za-z][A-Za-z0-9_.-]*")          # .fullmatch only
 KEYS = ("id", "file", "anchor", "replacement")
 STALE_HINT = "(check core.autocrlf and filter config)"
+# Item 140: RLIMIT_AS bytes per pytest child (= `ulimit -v 3000000`; 8 of 8 BASE runs passed at this value,
+# 2026-12-01 to 2026-12-06, work/140/03 step 4).
+DEFAULT_MEM_CAP = 3072000000
+# The run record plugin (item 140): copied into the run's temp dir, never imported by the runner.
+PLUGIN = Path(__file__).resolve().with_name("_mutants_rec.py")
+# The exec launcher (item 140, 03 Decision 4): argv = [cap, python, -m, pytest, ...]; sets RLIMIT_AS, then
+# replaces itself with pytest (same pid, the limit is kept across execve and the run timeout reaches pytest).
+LAUNCHER = ("import os, resource, sys\nc = int(sys.argv[1])\nresource.setrlimit(resource.RLIMIT_AS, (c, c))\n"
+            "os.execv(sys.argv[2], sys.argv[2:])\n")
 
 
 def _git(repo, *args):
@@ -133,10 +161,16 @@ def _git_status(wt):
     return r.returncode, [ln for ln in r.stdout.splitlines() if ln]
 
 
-def _child_env(prefix):
+def _child_env(prefix, plugin_dir=None, record=None):
+    """The child env. With plugin_dir (a pytest run and its env-line check, item 140 C3): plugin_dir is
+    prepended to PYTHONPATH and MUTANTS_RECORD is always assigned `record`, never inherited."""
     env = {k: v for k, v in os.environ.items() if k != "PYTEST_ADDOPTS"}
     env["PYTHONDONTWRITEBYTECODE"] = "1"
     env["PYTHONPYCACHEPREFIX"] = str(prefix)
+    if plugin_dir is not None:
+        old = env.get("PYTHONPATH")
+        env["PYTHONPATH"] = str(plugin_dir) + (os.pathsep + old if old else "")
+        env["MUTANTS_RECORD"] = str(record)
     return env
 
 
@@ -151,10 +185,105 @@ def _env_line(env, wt, timeout):
     return r.stdout.strip()
 
 
-def pytest_cmd(wt, junit, paths, k, deselects):
-    """The exact pytest command (R6); never with `-I` (it would drop PYTHON* and the cwd from sys.path)."""
-    return [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rfE", f"--rootdir={wt}",
-            f"--junit-xml={junit}", *paths, *(["-k", k] if k else []), *[f"--deselect={d}" for d in deselects]]
+def pytest_cmd(wt, junit, paths, k, deselects, cap):
+    """The exact pytest command (R6), started through LAUNCHER with RLIMIT_AS = cap (item 140); never with `-I`
+    (it would drop PYTHON* and the cwd from sys.path)."""
+    return [sys.executable, "-c", LAUNCHER, str(cap), sys.executable, "-m", "pytest", "-q", "-p",
+            "no:cacheprovider", "-p", "_mutants_rec", "-rfE", f"--rootdir={wt}", f"--junit-xml={junit}", *paths,
+            *(["-k", k] if k else []), *[f"--deselect={d}" for d in deselects]]
+
+
+def _cap_problem(cap):
+    """None when `cap` can be set as RLIMIT_AS for the pytest children, else the `SETUP:` text (item 140 C5).
+    `resource` is imported here, in a try: no import line at module level (141 owns those)."""
+    if cap <= 0:
+        return f"--mem-cap {cap} is not a positive byte count"
+    try:
+        import resource
+        _soft, hard = resource.getrlimit(resource.RLIMIT_AS)
+    except (ImportError, OSError) as e:
+        return f"memory cap not supported ({type(e).__name__})"
+    if hard != resource.RLIM_INFINITY and hard < cap:
+        return f"--mem-cap {cap} is above the inherited hard limit {hard}"
+    return None
+
+
+def _scratch_problem(arg, repo):
+    """(resolved path, None) or (None, `SETUP:` text), in 03 Decision 6 order; creates nothing."""
+    path = Path(arg).resolve()
+    if path == repo or repo in path.parents:
+        return None, f"scratch {path} is inside the repo"
+    if path.exists() and not path.is_dir():
+        return None, f"scratch {arg} is not a directory"
+    if not path.parent.is_dir():
+        return None, f"scratch {arg} parent does not exist"
+    return path, None
+
+
+def _make_scratch(path, arg):
+    """(True, None) when the last component was made, (False, None) when it existed, (None, `SETUP:` text)
+    on an OSError. No `parents`, no `parent_mode` (RI-008). Called only after every SETUP check (C4)."""
+    if path.is_dir():
+        return False, None
+    try:
+        path.mkdir(exist_ok=True)
+    except OSError as e:
+        return None, f"scratch {arg} cannot be created ({type(e).__name__})"
+    return True, None
+
+
+def _read_record(path):
+    """{"collected": [nodeid, ...], "memory": [(nodeid, when), ...]} from one run record file, else None:
+    missing, unreadable, a line that is not a JSON object of a known kind, a start count or a collected count
+    other than 1, a collected value that is not a list of str, or a memory entry whose ids are not str."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError):
+        return None
+    starts, collected, memory = 0, [], []
+    for line in text.splitlines():
+        try:
+            obj = json.loads(line)
+        except ValueError:
+            return None
+        if not isinstance(obj, dict):
+            return None
+        if "start" in obj:
+            starts += 1
+        elif "collected" in obj:
+            collected.append(obj["collected"])
+        elif "memory" in obj:
+            if not isinstance(obj["memory"], str) or not isinstance(obj.get("when"), str):
+                return None
+            memory.append((obj["memory"], obj["when"]))
+        else:
+            return None
+    if starts != 1 or len(collected) != 1:
+        return None
+    if not isinstance(collected[0], list) or not all(isinstance(n, str) for n in collected[0]):
+        return None
+    return {"collected": collected[0], "memory": memory}
+
+
+def _memory_ids(record):
+    """The sorted junit ids of the record's MemoryError entries ([] when the record is None)."""
+    if record is None:
+        return []
+    return sorted({"::".join(junit_key(n)) for n, _when in record["memory"]})
+
+
+def _base_record_verdict(record, base):
+    """(why, lines) when BASE's junit ids differ from the ids pytest collected in that run, else (None, [])
+    (item 140, 03 Decision 2). Runs only after _base_verdict is ok."""
+    if record is None:
+        return "no collection record", []
+    collected = {junit_key(n) for n in record["collected"]}
+    missing = sorted(f"{c}::{n}" for c, n in collected - set(base))
+    extra = sorted(f"{c}::{n}" for c, n in set(base) - collected)
+    if missing or extra:
+        return (f"ids differ from collection: -{len(missing)} +{len(extra)}",
+                [f"MISSING {m}" for m in missing] + [f"EXTRA {x}" for x in extra])
+    return None, []
 
 
 def _run(cmd, wt, env, timeout):
@@ -227,33 +356,39 @@ def _base_verdict(rc, timed_out, results, timeout):
     return True, None
 
 
-def _row_verdict(rc, timed_out, results, base, timeout):
-    """(verdict, K, missing, extra) for one row run (R9, first match wins). K = ids passed in BASE and failed
-    in the row (sorted); missing/extra = ids only in BASE / only in the row (IDS CHANGED)."""
+def _row_verdict(rc, timed_out, results, base, timeout, record):
+    """(verdict, K, missing, extra, memory) for one row run (R9, first match wins; item 140 order: timeout,
+    memory, pytest exit, junit, run record). K = ids passed in BASE and failed in the row (sorted);
+    missing/extra = ids only in BASE / only in the row (IDS CHANGED); memory = the MemoryError ids."""
     if timed_out:
-        return f"ERROR (timeout {timeout} s)", [], [], []
+        return f"ERROR (timeout {timeout} s)", [], [], [], []
+    memory = _memory_ids(record)
+    if memory:
+        return "ERROR (memory)", [], [], [], memory
     if rc not in (0, 1):
-        return f"ERROR (pytest exit {rc})", [], [], []
+        return f"ERROR (pytest exit {rc})", [], [], [], []
     if results is None:
-        return "ERROR (no junit result)", [], [], []
+        return "ERROR (no junit result)", [], [], [], []
+    if record is None:
+        return "ERROR (no run record)", [], [], [], []
     errors = _counts(results)["error"]
     if errors:
-        return f"ERROR ({errors} errors)", [], [], []
+        return f"ERROR ({errors} errors)", [], [], [], []
     if set(results) != set(base):
         missing = sorted(f"{c}::{n}" for c, n in set(base) - set(results))
         extra = sorted(f"{c}::{n}" for c, n in set(results) - set(base))
-        return f"IDS CHANGED (-{len(missing)} +{len(extra)})", [], missing, extra
+        return f"IDS CHANGED (-{len(missing)} +{len(extra)})", [], missing, extra, []
     failed = _ids(results, "failed")
     k = sorted(f"{c}::{n}" for (c, n), s in results.items() if s == "failed" and base[(c, n)] == "passed")
     if rc == 1 and k:
-        return "KILLED", k, [], []
+        return "KILLED", k, [], [], []
     if rc == 1 and failed:
-        return f"ERROR (failed only ids not passed in BASE: {', '.join(failed)})", [], [], []
+        return f"ERROR (failed only ids not passed in BASE: {', '.join(failed)})", [], [], [], []
     if rc == 1:
-        return "ERROR (exit 1 with 0 failed)", [], [], []
+        return "ERROR (exit 1 with 0 failed)", [], [], [], []
     if not failed:
-        return "SURVIVED", [], [], []
-    return f"ERROR (exit 0 with {len(failed)} failed)", [], [], []
+        return "SURVIVED", [], [], [], []
+    return f"ERROR (exit 0 with {len(failed)} failed)", [], [], [], []
 
 
 def _restore(path, original):
@@ -289,6 +424,8 @@ def main(argv=None):
     ap.add_argument("--deselect", action="append", default=[])
     ap.add_argument("--scratch", default=None)
     ap.add_argument("--timeout", type=int, default=600)
+    ap.add_argument("--mem-cap", type=int, default=DEFAULT_MEM_CAP,
+                    help="RLIMIT_AS address space in bytes, not RAM, per pytest child")
     ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[1]))
     args = ap.parse_args(argv)
     repo = Path(args.repo).resolve()
@@ -303,14 +440,18 @@ def main(argv=None):
     if why:
         _say(f"SETUP: {why}")
         return 2
+    why = _cap_problem(args.mem_cap)
+    if why:
+        _say(f"SETUP: {why}")
+        return 2
+    if not PLUGIN.is_file():
+        _say(f"SETUP: run record plugin {PLUGIN} not found")
+        return 2
     scratch = None
     if args.scratch is not None:
-        scratch = Path(args.scratch).resolve()
-        if not scratch.is_dir():
-            _say(f"SETUP: scratch {args.scratch} is not a directory")
-            return 2
-        if scratch == repo or repo in scratch.parents:
-            _say(f"SETUP: scratch {scratch} is inside the repo")
+        scratch, why = _scratch_problem(args.scratch, repo)
+        if why:
+            _say(f"SETUP: {why}")
             return 2
     _git(repo, "worktree", "prune")
     rev = _git(repo, "rev-parse", "--verify", "-q", args.ref + "^{commit}")
@@ -322,6 +463,13 @@ def main(argv=None):
     if why:
         _say(f"SETUP: {why}")
         return 2
+    if scratch is not None:                                 # C4: created only after every SETUP check
+        made, why = _make_scratch(scratch, args.scratch)
+        if why:
+            _say(f"SETUP: {why}")
+            return 2
+        if made:
+            _say(f"SCRATCH created {scratch}")
 
     with tempfile.TemporaryDirectory(dir=scratch) as tmp_name:
         tmp = Path(tmp_name).resolve()
@@ -373,27 +521,49 @@ def _run_all(args, repo, sha, files, rows, tmp, wt):
     select = [*args.paths, *(["-k", args.k] if args.k else []), *[f"--deselect={d}" for d in args.deselect]]
     _say(f"SELECT {' '.join(select)}")
 
+    plugin_dir = tmp / "plugin"                             # item 140: the run record plugin, alone in its dir
+    try:
+        plugin_dir.mkdir()
+        shutil.copyfile(PLUGIN, plugin_dir / "_mutants_rec.py")
+    except OSError as e:
+        _say(f"SETUP: run record plugin {PLUGIN} cannot be copied ({type(e).__name__})")
+        return 2
     prefix = tempfile.mkdtemp(prefix="pyc-base-", dir=tmp)  # R5, C6: beside wt, never inside it
-    env = _child_env(prefix)
+    rec = tmp / "rec-base.jsonl"
+    env = _child_env(prefix, plugin_dir, rec)
     got = _env_line(env, wt, args.timeout)
     if got != f"True {prefix}":
         _say(f"ENV ERROR (got '{got}')")
         return 2
     _say(f"ENV True {prefix}")
     junit = tmp / "base.xml"
-    rc, timed_out, _secs = _run(pytest_cmd(wt, junit, args.paths, args.k, args.deselect), wt, env, args.timeout)
+    rc, timed_out, _secs = _run(pytest_cmd(wt, junit, args.paths, args.k, args.deselect, args.mem_cap), wt, env,
+                                args.timeout)
     base = None
     if not timed_out and rc in (0, 1):
         try:
             base = read_junit(junit)
         except JunitError:
             base = None
+    record = _read_record(rec)
+    memory = _memory_ids(record)
+    if not timed_out and memory:                            # item 140: after timeout, before _base_verdict
+        _say("BASE ERROR (memory)")
+        for m in memory:
+            _say(f"    MEMORY {m}")
+        return 2
     ok, why = _base_verdict(rc, timed_out, base, args.timeout)
     if not ok:
         _say(f"BASE ERROR ({why})")
         for ln in _bad_lines(base):
             _say(ln)
         return 2
+    why, lines = _base_record_verdict(record, base)
+    if why:
+        _say(f"BASE ERROR ({why})")
+        for ln in lines:
+            _say(ln)
+        return 2
     n = _counts(base)
     _say(f"BASE exit 0 | {len(base)} ids | {sha12} | {n['passed']} passed, {n['skipped']} skipped")
 
@@ -433,7 +603,8 @@ def _run_all(args, repo, sha, files, rows, tmp, wt):
         prefix = None
         if verdict is None:
             prefix = tempfile.mkdtemp(prefix=f"pyc-{i}-", dir=tmp)
-            env = _child_env(prefix)
+            rec = tmp / f"rec-{i}.jsonl"
+            env = _child_env(prefix, plugin_dir, rec)
             got = _env_line(env, wt, args.timeout)
             if got != f"True {prefix}":
                 verdict = f"ERROR (ENV ERROR (got '{got}'))"
@@ -444,8 +615,8 @@ def _run_all(args, repo, sha, files, rows, tmp, wt):
         junit = tmp / f"row-{i}.xml"
         try:
             path.write_bytes(mutated.encode("utf-8"))
-            rc, timed_out, _secs = _run(pytest_cmd(wt, junit, args.paths, args.k, args.deselect), wt, env,
-                                        args.timeout)
+            rc, timed_out, _secs = _run(pytest_cmd(wt, junit, args.paths, args.k, args.deselect, args.mem_cap),
+                                        wt, env, args.timeout)
         finally:
             _restore(path, original)
         results = None
@@ -454,12 +625,15 @@ def _run_all(args, repo, sha, files, rows, tmp, wt):
                 results = read_junit(junit)
             except JunitError:
                 results = None
-        verdict, killed, missing, extra = _row_verdict(rc, timed_out, results, base, args.timeout)
+        record = _read_record(rec)
+        verdict, killed, missing, extra, memory = _row_verdict(rc, timed_out, results, base, args.timeout, record)
         counts = (f"{_counts(results)['failed']} failed of {len(results)} ids" if results is not None
                   else "counts n/a")
         _say(f"{rid} {verdict} | {counts} | ENV True {prefix}")
         for k in killed:
             _say(f"    FAILED {k}")
+        for m in memory:
+            _say(f"    MEMORY {m}")
         for m in missing:
             _say(f"MISSING {m}")
         for x in extra:
```
Against round 1's build 7a8f58d, the only change to scripts/mutants.py is the c4b docstring sentence (4 changed lines, all in the docstring hunk shown in the build part above), and the checkout's runner files equal the build commit:
```
$ git diff 7a8f58d bf3e3bf -- scripts/mutants.py | grep -c '^[-+][^-+]'
4
$ git diff --stat 7a8f58d bf3e3bf -- ccbot config scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py
 scripts/_mutants_rec.py |   9 +++-
 scripts/mutants.py      |   4 +-
 tests/test_mutants.py   | 132 +++++++++++++++++++++++++++++++++++++++++++++---
 3 files changed, 134 insertions(+), 11 deletions(-)
$ git diff --stat bf3e3bf -- scripts/mutants.py scripts/_mutants_rec.py scripts/conjuncts.py tests/test_mutants.py; echo "diff exit $?"
diff exit 0
```

Bytecode guard for every command of this part (item 107; the same pyc dir as the build part, no command since then ran without both variables):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw
```

Compound checks (04 round 2 check 5). The lister's output for the six functions at bf3e3bf, whole:
```
$ python3 scripts/conjuncts.py scripts/mutants.py _row_verdict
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
exit 0
$ python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict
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
exit 0
$ python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem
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
exit 0
$ python3 scripts/conjuncts.py scripts/mutants.py _cap_problem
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
exit 0
$ python3 scripts/conjuncts.py scripts/mutants.py _read_record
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
exit 0
$ python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport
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
exit 0
```
The keys and counts equal round 1's (30 + 4 + 12 + 10 + 23 + 4 = 83 keys; no code line under a key changed). Every printed key has one row in the tables below (first cell = the key); four keys also have a column-0 `equivalent:` line after the tables. The `--check` output is in the check block after the tables.

Mutants (04 round 2 check 4). Run at the build commit bf3e3bf with `scripts/mutants.py` from the checkout (byte-equal to bf3e3bf, Check 1), default cap, no outer `ulimit`, selection tests/test_mutants.py only (`--paths`). Rows file `/tmp/scratch/i2-140-r2-44ankbbm/gen/rows.json` and cell file `/tmp/scratch/i2-140-r2-44ankbbm/gen/meta.json`, written by `/tmp/scratch/i2-140-r2-44ankbbm/gen/gen_rows.py bf3e3bf /tmp/scratch/i2-140-r2-44ankbbm/gen 4` (round 1's generator copied into this round's scratch dir, plus the three round 2 hand rows br5, T1, G1), which exits 1 unless each anchor occurs exactly once in its file at bf3e3bf (it printed `rows 111 chunks 28`, exit 0). Rows: one per conjunct key (83; plan ids V1 and L3 are the rows of keys `_cap_problem/cmp@+3.1:lt` and `_cap_problem/cmp@+10.2:le`), the other plan ids a1m, S1-S4, C1-C3, L1, L2, M1, M2, R1, D1, E1, P1, U1 (17), round 1's NOT LISTED hand rows nr1, br1, br2, br3, cc1, rr24, rr25, pm05 (8), and the round 2 hand rows br5, T1, G1 (3). The worker restarts kill a command over about 10 minutes, so the rows ran as 28 runner runs of at most 4 rows, three at a time (`/tmp/scratch/i2-140-r2-44ankbbm/gen/run_chunk.sh NN`; chunk 28 ran next to the full suite), each with its own BASE, so each run has its own `Mutant base:` / `Mutant rows:` pair and table. The Outcome and Failed cells are copied from the runner lines by `/tmp/scratch/i2-140-r2-44ankbbm/gen/mktable.py` (round 1's table maker, pyc dir and ref changed). Every run's BASE is `109 ids | bf3e3bf0e54f | 109 passed`, every run printed `mutants exit 0`.

Chunk 01 (02:14:33 to 02:21:40 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-01.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-01 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-01
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-01/tmp61lwa8th/pyc-base-ad0l_rj7
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv01 KILLED | 30 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-01/tmp61lwa8th/pyc-0-6n17cvzn
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv02 KILLED | 29 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-01/tmp61lwa8th/pyc-1-tcdg1uyh
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv03 KILLED | 26 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-01/tmp61lwa8th/pyc-2-3gzengit
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv04 KILLED | 25 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-01/tmp61lwa8th/pyc-3-r82mm5mc
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/test@+4.1:negate | rv01 | `if timed_out:` -> `if not timed_out:` | KILLED | 30 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/test@+7.1:negate | rv02 | `if memory:` -> `if not memory:` | KILLED | 29 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+9.1:in | rv03 | `rc not in (0, 1)` -> `in` | KILLED | 26 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+11.1:is-not | rv04 | `results is None` -> `is not None` | KILLED | 25 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |

Chunk 02 (02:14:33 to 02:21:42 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-02.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-02 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-02
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-02/tmp_d8ll2_m/pyc-base-g8hswwei
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv05 KILLED | 23 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-02/tmp_d8ll2_m/pyc-0-5nsu_yxm
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv06 KILLED | 22 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-02/tmp_d8ll2_m/pyc-1-rmkrgr_e
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv07 KILLED | 21 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-02/tmp_d8ll2_m/pyc-2-rohh9y9l
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv08 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-02/tmp_d8ll2_m/pyc-3-z104v558
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+13.1:is-not | rv05 | `record is None` -> `is not None` | KILLED | 23 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/test@+16.1:negate | rv06 | `if errors:` -> `if not errors:` | KILLED | 22 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+18.1:eq | rv07 | `set(results) != set(base)` -> `==` | KILLED | 21 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+18.1:lt | rv08 | `set(results) != set(base)` -> `<` | KILLED | test_g2_same_count_other_ids_is_ids_changed, test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |

Chunk 03 (02:14:33 to 02:21:41 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-03.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-03 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-03
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-03/tmp5dbd6ihl/pyc-base-hj2gi56i
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv09 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-03/tmp5dbd6ihl/pyc-0-ksh3pcdu
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 6579cb115c90
rv10 KILLED | 13 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-03/tmp5dbd6ihl/pyc-1-w5e2fbm0
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 6579cb115c90
rv11 KILLED | 13 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-03/tmp5dbd6ihl/pyc-2-3e3xfq_4
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 6579cb115c90
rv12 KILLED | 13 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-03/tmp5dbd6ihl/pyc-3-c72tlfen
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+18.1:gt | rv09 | `set(results) != set(base)` -> `>` | KILLED | test_g2_same_count_other_ids_is_ids_changed, test_g_changed_id_set_is_never_killed |
| _row_verdict/and@+23.1:swap | rv10 | k comprehension `and` -> `or` | KILLED | 13 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/opnd@+23.1:drop | rv11 | drop `s == "failed"` | KILLED | 13 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+23.1:ne | rv12 | `s == "failed"` -> `!=` | KILLED | 13 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |

Chunk 04 (02:21:49 to 02:28:57 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-04.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-04 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-04
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-04/tmp8jh6zk9o/pyc-base-pf_u0p51
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv13 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-04/tmp8jh6zk9o/pyc-0-hrt_12x5
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 6579cb115c90
rv14 KILLED | 13 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-04/tmp8jh6zk9o/pyc-1-w2dr62_8
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 6579cb115c90
rv15 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-04/tmp8jh6zk9o/pyc-2-n7f4dymv
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv16 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-04/tmp8jh6zk9o/pyc-3-yn2j1mhy
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/opnd@+23.2:drop | rv13 | drop `base[(c, n)] == "passed"` | KILLED | test_h_failed_id_not_passed_in_base_is_not_a_kill |
| _row_verdict/cmp@+23.2:ne | rv14 | `base[(c, n)] == "passed"` -> `!=` | KILLED | 13 ids, first test_a_killed_and_survived_exit_0, test_cap_hard_limit_runs[equal] |
| _row_verdict/and@+24.1:swap | rv15 | `rc == 1 and k` -> `or` | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_h_failed_id_not_passed_in_base_is_not_a_kill, test_row_exit_0_with_failed_is_error[k] |
| _row_verdict/opnd@+24.1:drop | rv16 | drop `rc == 1` (KILLED line) | KILLED | test_row_exit_0_with_failed_is_error[k] |

Chunk 05 (02:21:49 to 02:28:56 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-05.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-05 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-05
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-05/tmpmzngtwam/pyc-base-tldmbs5o
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv17 KILLED | 13 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-05/tmpmzngtwam/pyc-0-2smlpobz
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 6579cb115c90
rv18 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-05/tmpmzngtwam/pyc-1-t9o2f7yc
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv19 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-05/tmpmzngtwam/pyc-2-9v23b3_4
RESTORED scripts/mutants.py sha256 6579cb115c90
rv20 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-05/tmpmzngtwam/pyc-3-42s9ikt_
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+24.1:ne | rv17 | `rc == 1` -> `!=` (KILLED line) | KILLED | 13 ids, first test_a_killed_and_survived_exit_0, test_cap_hard_limit_runs[equal] |
| _row_verdict/cmp@+24.1:le | rv18 | `rc == 1` -> `<=` (KILLED line) | KILLED | test_row_exit_0_with_failed_is_error[k] |
| _row_verdict/cmp@+24.1:ge | rv19 | `rc == 1` -> `>=` (KILLED line) | SURVIVED | none |
| _row_verdict/opnd@+24.2:drop | rv20 | drop `k` (KILLED line) | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_h_failed_id_not_passed_in_base_is_not_a_kill |

Chunk 06 (02:21:49 to 02:28:58 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-06.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-06 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-06
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-06/tmpd_a64eyj/pyc-base-ryuwahwf
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv21 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-06/tmpd_a64eyj/pyc-0-2ivug9yw
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv22 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-06/tmpd_a64eyj/pyc-1-8602o6e2
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv23 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-06/tmpd_a64eyj/pyc-2-enoixorm
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 6579cb115c90
rv24 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-06/tmpd_a64eyj/pyc-3-81y7fkg9
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/and@+26.1:swap | rv21 | `rc == 1 and failed` -> `or` | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| _row_verdict/opnd@+26.1:drop | rv22 | drop `rc == 1` (failed-only line) | KILLED | test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| _row_verdict/cmp@+26.1:ne | rv23 | `rc == 1` -> `!=` (failed-only line) | KILLED | test_h_failed_id_not_passed_in_base_is_not_a_kill, test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| _row_verdict/cmp@+26.1:le | rv24 | `rc == 1` -> `<=` (failed-only line) | KILLED | test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |

Chunk 07 (02:29:02 to 02:36:13 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-07.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-07 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-07
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-07/tmpqxsgsh4u/pyc-base-pzjt6rlg
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv25 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-07/tmpqxsgsh4u/pyc-0-a5540rtw
RESTORED scripts/mutants.py sha256 6579cb115c90
rv26 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-07/tmpqxsgsh4u/pyc-1-ihe0z1tv
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 6579cb115c90
rv27 KILLED | 8 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-07/tmpqxsgsh4u/pyc-2-zq3d_jj6
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
rv28 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-07/tmpqxsgsh4u/pyc-3-4ziq2ro2
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+26.1:ge | rv25 | `rc == 1` -> `>=` (failed-only line) | SURVIVED | none |
| _row_verdict/opnd@+26.2:drop | rv26 | drop `failed` (failed-only line) | KILLED | test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+28.1:ne | rv27 | `rc == 1` -> `!=` (exit-1-0-failed line) | KILLED | 8 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+28.1:le | rv28 | `rc == 1` -> `<=` (exit-1-0-failed line) | KILLED | 7 ids, first test_a_killed_and_survived_exit_0, test_m3_inherited_record_env_is_replaced |

Chunk 08 (02:29:02 to 02:35:39 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-08.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-08 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-08
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-08/tmpfdx9a1h1/pyc-base-3nkh39ng
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rv29 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-08/tmpfdx9a1h1/pyc-0-1vug_x3d
RESTORED scripts/mutants.py sha256 6579cb115c90
rv30 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-08/tmpfdx9a1h1/pyc-1-wqny06h9
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 6579cb115c90
br01 KILLED | 45 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-08/tmpfdx9a1h1/pyc-2-no5y5awt
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_base_record_verdict_sides[same]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
br02 KILLED | 6 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-08/tmpfdx9a1h1/pyc-3-eb39_i4q
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+28.1:ge | rv29 | `rc == 1` -> `>=` (exit-1-0-failed line) | SURVIVED | none |
| _row_verdict/not@+30.1:drop | rv30 | `if not failed:` -> `if failed:` | KILLED | 7 ids, first test_a_killed_and_survived_exit_0, test_m3_inherited_record_env_is_replaced |
| _base_record_verdict/cmp@+3.1:is-not | br01 | `record is None` -> `is not None` | KILLED | 45 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _base_record_verdict/or@+8.1:swap | br02 | `missing or extra` -> `and` | KILLED | 6 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 09 (02:29:02 to 02:36:12 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-09.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-09 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-09
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-09/tmpdfgfc6h7/pyc-base-wun3pmrl
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
br03 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-09/tmpdfgfc6h7/pyc-0-yh3b18so
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
br04 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-09/tmpdfgfc6h7/pyc-1-01xowb8c
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
RESTORED scripts/mutants.py sha256 6579cb115c90
sp01 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-09/tmpdfgfc6h7/pyc-2-bgtmxget
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
RESTORED scripts/mutants.py sha256 6579cb115c90
sp02 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-09/tmpdfgfc6h7/pyc-3-2kg25ms3
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _base_record_verdict/opnd@+8.1:drop | br03 | drop `missing` | KILLED | 5 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _base_record_verdict/opnd@+8.2:drop | br04 | drop `extra` | KILLED | test_base_record_verdict_sides[extra] |
| _scratch_problem/or@+3.1:swap | sp01 | `path == repo or repo in path.parents` -> `and` | KILLED | test_o_setup_refusals[scratch_in], test_o_setup_refusals[scratch_in_missing], test_o_setup_refusals[scratch_root] |
| _scratch_problem/opnd@+3.1:drop | sp02 | drop `path == repo` | KILLED | test_o_setup_refusals[scratch_root] |

Chunk 10 (02:36:16 to 02:43:21 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-10.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-10 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-10
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-10/tmpsh2t4ra6/pyc-base-ovcb4zfp
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
sp03 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-10/tmpsh2t4ra6/pyc-0-80225bvf
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
sp04 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-10/tmpsh2t4ra6/pyc-1-hnrvkpop
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
sp05 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-10/tmpsh2t4ra6/pyc-2-xo4kynvy
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 6579cb115c90
sp06 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-10/tmpsh2t4ra6/pyc-3-fmupvn4i
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/cmp@+3.1:ne | sp03 | `path == repo` -> `!=` | KILLED | 7 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/cmp@+3.1:le | sp04 | `path == repo` -> `<=` | KILLED | 5 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/cmp@+3.1:ge | sp05 | `path == repo` -> `>=` | KILLED | test_scratch_created[zzz] |
| _scratch_problem/opnd@+3.2:drop | sp06 | drop `repo in path.parents` | KILLED | test_o_setup_refusals[scratch_in], test_o_setup_refusals[scratch_in_missing] |

Chunk 11 (02:36:16 to 02:43:14 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-11.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-11 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-11
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-11/tmp2a_webhc/pyc-base-6wssvtpg
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
sp07 KILLED | 8 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-11/tmp2a_webhc/pyc-0-q0rd0ar1
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
sp08 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-11/tmp2a_webhc/pyc-1-o4e4y89c
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
sp09 KILLED | 4 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-11/tmp2a_webhc/pyc-2-roqqkk4h
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 6579cb115c90
sp10 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-11/tmp2a_webhc/pyc-3-wb73i08y
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/cmp@+3.2:not-in | sp07 | `repo in path.parents` -> `not in` | KILLED | 8 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/and@+5.1:swap | sp08 | `exists() and not is_dir()` -> `or` | KILLED | 5 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent] |
| _scratch_problem/opnd@+5.1:drop | sp09 | drop `path.exists()` | KILLED | 4 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent] |
| _scratch_problem/opnd@+5.2:drop | sp10 | drop `not path.is_dir()` | KILLED | test_scratch_existing_dir_used |

Chunk 12 (02:36:16 to 02:42:07 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-12.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-12 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-12
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-12/tmppxji2uq6/pyc-base-a0uzx7zx
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
sp11 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-12/tmppxji2uq6/pyc-0-k8a6xeqm
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
sp12 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-12/tmppxji2uq6/pyc-1-6bwxcwch
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
V1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-12/tmppxji2uq6/pyc-2-tm1w0b8m
    FAILED tests.test_mutants::test_o_setup_refusals[memcap0]
RESTORED scripts/mutants.py sha256 6579cb115c90
cp02 KILLED | 75 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-12/tmppxji2uq6/pyc-3-39c9voik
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
    FAILED tests.test_mutants::test_o_setup_refusals[cap_getrlimit_raises]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_unsupported]
    FAILED tests.test_mutants::test_o_setup_refusals[memcap0]
    FAILED tests.test_mutants::test_o_setup_refusals[memcap_neg]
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
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/not@+5.1:drop | sp11 | `not path.is_dir()` -> `path.is_dir()` | KILLED | test_o_setup_refusals[scratch_file], test_scratch_existing_dir_used |
| _scratch_problem/not@+7.1:drop | sp12 | `not path.parent.is_dir()` -> `path.parent.is_dir()` | KILLED | 5 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent] |
| _cap_problem/cmp@+3.1:lt | V1 | `cap <= 0` -> `<` (plan V1: 0 accepted) | KILLED | test_o_setup_refusals[memcap0] |
| _cap_problem/cmp@+3.1:gt | cp02 | `cap <= 0` -> `>` | KILLED | 75 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 13 (02:43:24 to 02:49:17 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-13.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-13 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-13
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-13/tmpxce8kjhz/pyc-base-8qaj7pc4
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
cp03 KILLED | 70 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-13/tmpxce8kjhz/pyc-0-6lkm7b3e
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
RESTORED scripts/mutants.py sha256 6579cb115c90
cp04 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-13/tmpxce8kjhz/pyc-1-6acbzqc0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
RESTORED scripts/mutants.py sha256 6579cb115c90
cp05 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-13/tmpxce8kjhz/pyc-2-faf703v0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 6579cb115c90
cp06 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-13/tmpxce8kjhz/pyc-3-3zuqde9w
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _cap_problem/and@+10.1:swap | cp03 | `and` -> `or` (hard-limit line) | KILLED | 70 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/opnd@+10.1:drop | cp04 | drop `hard != RLIM_INFINITY` | KILLED | test_cap_hard_limit_runs[infinity] |
| _cap_problem/cmp@+10.1:eq | cp05 | `hard != RLIM_INFINITY` -> `==` | KILLED | test_cap_hard_limit_runs[infinity], test_o_setup_refusals[cap_hard_below] |
| _cap_problem/cmp@+10.1:lt | cp06 | `hard != RLIM_INFINITY` -> `<` | KILLED | test_o_setup_refusals[cap_hard_below] |

Chunk 14 (02:43:24 to 02:46:45 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-14.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-14 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-14
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-14/tmpck4a_v6u/pyc-base-luz0o_dc
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
cp07 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-14/tmpck4a_v6u/pyc-0-tdbgjel6
RESTORED scripts/mutants.py sha256 6579cb115c90
cp08 KILLED | 69 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-14/tmpck4a_v6u/pyc-1-equyhnuz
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
RESTORED scripts/mutants.py sha256 6579cb115c90
L3 KILLED | 68 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-14/tmpck4a_v6u/pyc-2-owz5rylb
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
RESTORED scripts/mutants.py sha256 6579cb115c90
cp10 KILLED | 70 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-14/tmpck4a_v6u/pyc-3-68auozym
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
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _cap_problem/cmp@+10.1:gt | cp07 | `hard != RLIM_INFINITY` -> `>` | SURVIVED | none |
| _cap_problem/opnd@+10.2:drop | cp08 | drop `hard < cap` | KILLED | 69 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+10.2:le | L3 | `hard < cap` -> `<=` (plan L3) | KILLED | 68 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+10.2:ge | cp10 | `hard < cap` -> `>=` | KILLED | 70 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 15 (02:43:24 to 02:48:48 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-15.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-15 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-15
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-15/tmp9iufjzpc/pyc-base-mbg0xtmb
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rr01 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-15/tmp9iufjzpc/pyc-0-oqr6oe0j
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
rr02 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-15/tmp9iufjzpc/pyc-1-_cucl_gd
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
rr03 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-15/tmp9iufjzpc/pyc-2-8n_s7aru
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
rr04 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-15/tmp9iufjzpc/pyc-3-gi4swke9
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/not@+14.1:drop | rr01 | `not isinstance(obj, dict)` -> `isinstance` | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+16.1:not-in | rr02 | `"start" in obj` -> `not in` | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+18.1:not-in | rr03 | `"collected" in obj` -> `not in` | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+20.1:not-in | rr04 | `"memory" in obj` -> `not in` | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |

Chunk 16 (02:49:21 to 02:56:34 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-16.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-16 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-16
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-16/tmp3d23kvo5/pyc-base-j6mwlegy
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rr05 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-16/tmp3d23kvo5/pyc-0-0yyzr89b
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr06 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-16/tmp3d23kvo5/pyc-1-kp6b9bkz
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr07 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-16/tmp3d23kvo5/pyc-2-9c4mrqt3
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr08 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-16/tmp3d23kvo5/pyc-3-0d8rrd4k
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/or@+21.1:swap | rr05 | memory-entry check `or` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+21.1:drop | rr06 | drop `not isinstance(obj["memory"], str)` | KILLED | test_read_record_shapes |
| _read_record/not@+21.1:drop | rr07 | drop the `not` of the memory str check | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| _read_record/opnd@+21.2:drop | rr08 | drop `not isinstance(obj.get("when"), str)` | KILLED | test_read_record_shapes |

Chunk 17 (02:49:21 to 02:56:01 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-17.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-17 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-17
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-17/tmpubmfaxz8/pyc-base-4vjo7uhj
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rr09 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-17/tmpubmfaxz8/pyc-0-6no0p_ab
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr10 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-17/tmpubmfaxz8/pyc-1-bk5us5zw
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr11 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-17/tmpubmfaxz8/pyc-2-6n0wy82_
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr12 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-17/tmpubmfaxz8/pyc-3-8uiu75gf
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/not@+21.2:drop | rr09 | drop the `not` of the when str check | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| _read_record/or@+26.1:swap | rr10 | `starts != 1 or len(collected) != 1` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+26.1:drop | rr11 | drop `starts != 1` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.1:eq | rr12 | `starts != 1` -> `==` | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 18 (02:49:21 to 02:56:01 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-18.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-18 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-18
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-18/tmpdil_j6ao/pyc-base-7nc7fls8
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rr13 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-18/tmpdil_j6ao/pyc-0-hhonucvq
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr14 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-18/tmpdil_j6ao/pyc-1-pohhv2ak
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr15 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-18/tmpdil_j6ao/pyc-2-yahupgct
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr16 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-18/tmpdil_j6ao/pyc-3-3ac65rli
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+26.1:lt | rr13 | `starts != 1` -> `<` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.1:gt | rr14 | `starts != 1` -> `>` | KILLED | test_read_record_shapes |
| _read_record/opnd@+26.2:drop | rr15 | drop `len(collected) != 1` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.2:eq | rr16 | `len(collected) != 1` -> `==` | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 19 (02:56:37 to 03:03:50 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-19.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-19 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-19
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-19/tmppk065sd9/pyc-base-mzur3idr
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rr17 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-19/tmppk065sd9/pyc-0-2hv1gwqj
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr18 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-19/tmppk065sd9/pyc-1-_ydenotg
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr19 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-19/tmppk065sd9/pyc-2-rf4x0n_k
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr20 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-19/tmppk065sd9/pyc-3-8ne83z2m
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+26.2:lt | rr17 | `len(collected) != 1` -> `<` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.2:gt | rr18 | `len(collected) != 1` -> `>` | KILLED | test_read_record_shapes |
| _read_record/or@+28.1:swap | rr19 | collected check `or` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+28.1:drop | rr20 | drop `not isinstance(collected[0], list)` | KILLED | test_read_record_shapes |

Chunk 20 (02:56:37 to 03:02:06 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-20.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-20 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-20
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == bf3e3bf0e54f:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-20/tmpg68v8edj/pyc-base-4ywcirz4
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
rr21 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-20/tmpg68v8edj/pyc-0-nzvt61sk
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
rr22 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-20/tmpg68v8edj/pyc-1-wr2vxack
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
rr23 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-20/tmpg68v8edj/pyc-2-ir83rm5l
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
pm01 KILLED | 50 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-20/tmpg68v8edj/pyc-3-9ylqv150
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/not@+28.1:drop | rr21 | drop the `not` of the list check | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/opnd@+28.2:drop | rr22 | drop `not all(isinstance(n, str) ...)` | KILLED | test_read_record_shapes |
| _read_record/not@+28.2:drop | rr23 | drop the `not` of the all-str check | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/and@+2.1:swap | pm01 | `and` -> `or` | KILLED | 50 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 21 (02:56:37 to 03:02:07 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-21.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-21 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-21
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == bf3e3bf0e54f:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-21/tmpquui0tmp/pyc-base-r4l02kbb
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
pm02 KILLED | 50 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-21/tmpquui0tmp/pyc-0-fc_0wzmz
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
pm03 KILLED | 50 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-21/tmpquui0tmp/pyc-1-ue0aftkw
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
pm04 KILLED | 38 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-21/tmpquui0tmp/pyc-2-149gjzct
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
a1m KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-21/tmpquui0tmp/pyc-3-3po8jv5d
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| pytest_runtest_makereport/opnd@+2.1:drop | pm02 | drop `call.excinfo is not None` | KILLED | 50 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/cmp@+2.1:is | pm03 | `is not None` -> `is None` | KILLED | 50 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/opnd@+2.2:drop | pm04 | drop `isinstance(..., MemoryError)` | KILLED | 38 ids, first test_a_killed_and_survived_exit_0, test_b2_base_exit_1_with_0_failed_stops[hook] |
| a1m | a1m | `if set(results) != set(base):` -> `if set(base) - set(results):` (132 A1 a1m) | KILLED | test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |

Chunk 22 (03:03:53 to 03:11:09 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-22.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-22 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-22
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-22/tmpmsgwiu5q/pyc-base-f3gk3s4g
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
S1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-22/tmpmsgwiu5q/pyc-0-0opotyyu
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 6579cb115c90
S2 KILLED | 4 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-22/tmpmsgwiu5q/pyc-1-hlt1jaye
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 6579cb115c90
S3 SURVIVED | 0 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-22/tmpmsgwiu5q/pyc-2-vmdrwr0x
RESTORED scripts/mutants.py sha256 6579cb115c90
S4 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-22/tmpmsgwiu5q/pyc-3-br9w99ih
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| S1 | S1 | mkdir dropped, the old `is not a directory` refusal restored (_make_scratch) | KILLED | test_scratch_created[new], test_scratch_created[zzz], test_scratch_existing_dir_used |
| S2 | S2 | mkdir before the inside-repo check (_scratch_problem) | KILLED | 4 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_in_missing] |
| S3 | S3 | `mkdir(exist_ok=True)` -> `parents=True` | SURVIVED | none |
| S4 | S4 | mkdir moved back before the ref check (main) | KILLED | test_o_setup_refusals[scratch_badref], test_scratch_created[new], test_scratch_created[zzz] |

Chunk 23 (03:03:53 to 03:11:13 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-23.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-23 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-23
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == bf3e3bf0e54f:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-23/tmpszg3443e/pyc-base-ixi40pbo
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
C1 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-23/tmpszg3443e/pyc-0-cl1_s7dk
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
C2 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-23/tmpszg3443e/pyc-1-tt00pjm8
    FAILED tests.test_mutants::test_x2_no_collection_record
RESTORED scripts/mutants.py sha256 6579cb115c90
C3 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-23/tmpszg3443e/pyc-2-6_vna2dt
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
L1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-23/tmpszg3443e/pyc-3-hdai7c71
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| C1 | C1 | collection compare disabled (`if missing or extra:` -> `if False:`) | KILLED | 7 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| C2 | C2 | record None accepted in `_base_record_verdict` | KILLED | test_x2_no_collection_record |
| C3 | C3 | plugin hook renamed to `pytest_collection_modifyitems` | KILLED | test_plugin_record_path_fixed_at_configure, test_v_deselect |
| L1 | L1 | LAUNCHER's setrlimit dropped (`pass`) | KILLED | test_cap_in_child[2048000000] |

Chunk 24 (03:03:53 to 03:11:09 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-24.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-24 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-24
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-24/tmpsclk16j2/pyc-base-gzcpopjo
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
L2 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-24/tmpsclk16j2/pyc-0-wmbwbefc
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 6579cb115c90
M1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-24/tmpsclk16j2/pyc-1-7ebo4x3m
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 6579cb115c90
M2 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-24/tmpsclk16j2/pyc-2-ml7regt0
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 6579cb115c90
R1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-24/tmpsclk16j2/pyc-3-6r8xvl2t
    FAILED tests.test_mutants::test_no_run_record_row
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| L2 | L2 | hard-limit check dropped | KILLED | test_o_setup_refusals[cap_hard_below] |
| M1 | M1 | memory branch dropped (`if memory:` -> `if False:`) | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |
| M2 | M2 | memory branch moved after the KILLED branch | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |
| R1 | R1 | no-run-record branch dropped | KILLED | test_no_run_record_row |

Chunk 25 (03:11:17 to 03:18:34 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-25.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-25 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-25
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == bf3e3bf0e54f:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-25/tmpdaqumceq/pyc-base-8ozzhijj
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
D1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-25/tmpdaqumceq/pyc-0-f2yyik1r
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
E1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-25/tmpdaqumceq/pyc-1-slttxut0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
RESTORED scripts/mutants.py sha256 6579cb115c90
P1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-25/tmpdaqumceq/pyc-2-0occ40g6
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
U1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-25/tmpdaqumceq/pyc-3-lyr3p89t
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| D1 | D1 | duplicate-collected refusal dropped (`len(collected) != 1` -> `not collected`) | KILLED | test_read_record_shapes |
| E1 | E1 | `MUTANTS_RECORD` set with setdefault | KILLED | test_m3_inherited_record_env_is_replaced |
| P1 | P1 | hook limited to `call.when == "call"` | KILLED | test_mem_setup_phase, test_mem_teardown_phase, test_plugin_record_path_fixed_at_configure |
| U1 | U1 | PLUGIN existence check dropped | KILLED | test_o_setup_refusals[plugin_missing] |

Chunk 26 (03:11:17 to 03:17:22 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-26.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-26 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-26
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-26/tmp2q0qjsm4/pyc-base-6pvlz6w0
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
nr1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-26/tmp2q0qjsm4/pyc-0-1e00nfdm
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 6579cb115c90
br1 KILLED | 44 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-26/tmp2q0qjsm4/pyc-1-3ueeao77
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_base_record_verdict_sides[same]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
br2 KILLED | 44 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-26/tmp2q0qjsm4/pyc-2-gou3w9ks
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_base_record_verdict_sides[same]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
br3 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-26/tmp2q0qjsm4/pyc-3-1g_o4e98
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| nr1 | nr1 | _row_verdict other-call: `_memory_ids(record)` -> `[]` | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |
| br1 | br1 | _base_record_verdict other-call: `junit_key(n)` -> `(n, n)` | KILLED | 44 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| br2 | br2 | _base_record_verdict subscript: `record["collected"]` -> `[1:]` | KILLED | 44 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| br3 | br3 | _base_record_verdict binop: `collected - set(base)` -> `set(base) - collected` | KILLED | 7 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 27 (03:11:17 to 03:17:57 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-27.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-27 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-27
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == bf3e3bf0e54f:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-27/tmpc2yrtrd0/pyc-base-urqbkmfb
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
cc1 KILLED | 3 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-27/tmpc2yrtrd0/pyc-0-nbxjbtry
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
RESTORED scripts/mutants.py sha256 6579cb115c90
rr24 KILLED | 42 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-27/tmpc2yrtrd0/pyc-1-b0ry21ra
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
rr25 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-27/tmpc2yrtrd0/pyc-2-bjka1k3v
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 6579cb115c90
pm05 KILLED | 5 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-27/tmpc2yrtrd0/pyc-3-uk5st4px
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
ROWS 4
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| cc1 | cc1 | _cap_problem other-call: `getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA` | KILLED | test_cap_hard_limit_runs[equal], test_cap_hard_limit_runs[infinity], test_o_setup_refusals[cap_hard_below] |
| rr24 | rr24 | _read_record augassign: `starts += 1` -> `+= 2` | KILLED | 42 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| rr25 | rr25 | _read_record other-call/subscript: `obj["when"]` -> `"call"` | KILLED | test_read_record_shapes |
| pm05 | pm05 | pytest_runtest_makereport other-call: `_write(...)` dropped | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |

Chunk 28 (03:18:39 to 03:24:29 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/mutants.py --ref bf3e3bf --rows /tmp/scratch/i2-140-r2-44ankbbm/gen/chunk-28.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r2-44ankbbm/mut-28 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r2-44ankbbm/mut-28
REF bf3e3bf = bf3e3bf0e54f57de79425aeaa5cca84f61b5348b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bf3e3bf0e54f:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == bf3e3bf0e54f:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 6579cb115c90961af47b9251ffdd0ed25734016798855421ae840155895f7b3c == bf3e3bf0e54f:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bf3e3bf0e54f:tests/conftest.py
FILE tests/test_mutants.py sha256 69ef289c411ac57301829eda8f06e6b10dcc05448806a0a09d08cfb7fe694d42 == bf3e3bf0e54f:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-28/tmpf4l91zxx/pyc-base-ztltm3fd
BASE exit 0 | 109 ids | bf3e3bf0e54f | 109 passed, 0 skipped
br5 KILLED | 7 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-28/tmpf4l91zxx/pyc-0-26n89bgv
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 6579cb115c90
T1 KILLED | 2 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-28/tmpf4l91zxx/pyc-1-sjbthut6
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
G1 KILLED | 1 failed of 109 ids | ENV True /tmp/scratch/i2-140-r2-44ankbbm/mut-28/tmpf4l91zxx/pyc-2-k3bu4e2w
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
ROWS 3
mutants exit 0
```

Mutant base: 109 ids at bf3e3bf0e54f
Mutant rows: 3

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| br5 | br5 | _base_record_verdict EXTRA side: `set(base) - collected` -> `collected - set(base)` | KILLED | 7 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| T1 | T1 | hook skips `call.when == "teardown"` | KILLED | test_mem_teardown_phase, test_plugin_record_path_fixed_at_configure |
| G1 | G1 | `_write` reads `os.environ["MUTANTS_RECORD"]` again (`open(_PATH,` -> `open(os.environ[...],`) | KILLED | test_plugin_record_path_fixed_at_configure |

Outcomes (counted from the 28 tables' Outcome cells, `grep -hc "KILLED |"` over the 28 outputs = 106): 111 rows, 106 KILLED, 5 SURVIVED, 0 ERROR, 0 IDS CHANGED. Every BASE was `109 ids`.

Round 2 targets (04 round 2 Expected result), as measured:
- br04 KILLED by test_base_record_verdict_sides[extra]; br5 KILLED by test_base_record_verdict_sides[missing, extra, both], test_x and test_6a_abort_shapes[i, ii, iii] (with the sides swapped the MISSING ids print as EXTRA).
- sp02 KILLED by test_o_setup_refusals[scratch_root]; sp05 KILLED by test_scratch_created[zzz]; sp10 KILLED by test_scratch_existing_dir_used.
- rr20 KILLED by test_read_record_shapes (collectedstr).
- cc1 KILLED by test_o_setup_refusals[cap_hard_below] and test_cap_hard_limit_runs[equal, infinity] (the `asked` assert).
- rv16, rv18 KILLED by test_row_exit_0_with_failed_is_error[k]; rv22, rv24 KILLED by [k] and [nb].
- E1 KILLED through the runner: `E1 KILLED | 1 failed of 109 ids` with `    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced` (chunk 25), as 04 R2-C2 step 3 traced.
- T1 KILLED by test_mem_teardown_phase and test_plugin_record_path_fixed_at_configure; G1 KILLED by test_plugin_record_path_fixed_at_configure.
- P1 now also fails test_mem_teardown_phase and F9; every round 1 KILLED row is still KILLED.

Survivors (5), each an equivalent with a reason that holds for every input (04 round 2 R2-C4):
- rv19, rv25, rv29 (`rc >= 1` on the KILLED, failed-only and exit-1-0-failed lines) and cp07 (`hard > RLIM_INFINITY`): the four column-0 `equivalent:` lines below.
- S3 (`mkdir(exist_ok=True)` -> `parents=True`) SURVIVED. S3 equivalent: the parent is checked in _scratch_problem before _make_scratch runs (04 round 2 R2-C4). For every `--scratch` value, `_scratch_problem` returns `parent does not exist` (L218-L219) when the parent is missing, and `main` calls `_make_scratch` (L466-L467) only after it returned a path, so `parents=True` never has a parent to make. 03's rule (last component only, parent must exist) holds and is pinned by scratch_noparent.

equivalent: _cap_problem/cmp@+10.1:gt on Linux resource.RLIM_INFINITY is -1 (measured 05 r1) and a real getrlimit returns -1 or a non-negative int, so hard > -1 is the same test as hard != -1
equivalent: _row_verdict/cmp@+24.1:ge the line is reached only with rc in {0, 1} (timeout and rc not in (0, 1) return first; _run gives None only on timeout), and on {0, 1} rc >= 1 is rc == 1
equivalent: _row_verdict/cmp@+26.1:ge same reason as cmp@+24.1:ge (rc in {0, 1} at this line)
equivalent: _row_verdict/cmp@+28.1:ge same reason as cmp@+24.1:ge (rc in {0, 1} at this line)

NOT LISTED kinds with n > 0 (items 114, 125), repeated from round 1 and updated for round 2:
- `_row_verdict` other-call 17: nr1 (`_memory_ids(record)` -> `[]`, KILLED), the only call item 140 added; the other 16 (`_counts`, `set` x6, `sorted` x3, `len` x2, `_ids`, `results.items`, `join`, the f-string calls) are on item 124 lines; none: unchanged lines. subscript 2 (`_counts(results)["error"]`, `base[(c, n)]`), binop 2 (the two set differences), int-constant 5 (`(0, 1)` and the three `1`s of `rc == 1`, which are the cmp rows rv17-rv19, rv23-rv25, rv27-rv29): none: unchanged item 124 lines.
- `_base_record_verdict` other-call 7: br1 (`junit_key(n)` -> `(n, n)`, KILLED); `sorted` x2, `set(base)` x2, `len` x2 not rowed (the `len` texts are pinned by the exact `-1 +0` / `-0 +1` / `-1 +1` of F1, test_x and 6a). subscript 1: br2 (`record["collected"]` -> `[1:]`, KILLED). binop 3: br3 (MISSING side swapped, KILLED) and br5 (EXTRA side `set(base) - collected` -> `collected - set(base)`, KILLED, round 2); the list `+` not rowed (F1's [both] leg pins MISSING before EXTRA in one list).
- `_scratch_problem` other-call 5: `path.exists()`, `path.is_dir()`, `path.parent.is_dir()` are mutated by the key rows sp08-sp12; `Path(arg)` and `.resolve()` not rowed (every fixture passes an absolute, non-symlinked path, so dropping `resolve` would show only on a relative or symlinked `--scratch`).
- `_cap_problem` other-call 2: cc1 (`getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA`, KILLED in round 2 by F7); `type(e).__name__` is pinned by the exact texts of cap_unsupported and cap_getrlimit_raises. int-constant 1 (the `0` of `cap <= 0`): V1 and cp02 mutate that compare; the constant itself not rowed (`cap <= 1` would differ only for `--mem-cap 1`, which no fixture uses).
- `_read_record` other-call 14, subscript 7, augassign 1, int-constant 7: rr24 (augassign `starts += 1` -> `+= 2`, KILLED) and rr25 (`obj["when"]` -> `"call"` in the `memory.append` call, KILLED); the `isinstance`/`all` calls are the key rows rr05-rr09, rr19-rr23; the `1`s are the cmp rows rr12-rr18; `json.loads`, `read_text`, `splitlines`, `collected.append`, `obj.get`, `obj["collected"]`, `obj["memory"]`, `collected[0]` and the initial `0` not rowed (each change makes test_read_record_shapes' good shape differ or crash, not measured).
- `pytest_runtest_makereport` other-call 2: pm05 (`_write(...)` -> `pass`, KILLED); `isinstance` is the key row pm04 (KILLED). Not a NOT LISTED kind but rowed in round 2: the `call.when` attribute written into the record, T1 (teardown skipped, KILLED). The plugin's `_write` path (outside this function) is G1 (KILLED).

Check block (`conjuncts.py --check`, item 125), run on this 05 with the tables and `equivalent:` lines above in place:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/05-build-report.md; echo "exit $?"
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

Rule text vs fixtures (item 121), the docstring clauses of scripts/mutants.py and scripts/_mutants_rec.py at bf3e3bf (04 round 2 R2-C3: c4b removed, c3 teardown leg added, c10 shown through the runner, new c11):
| Clause | Fixture outcomes it speaks about | Result |
|---|---|---|
| c1 "A row's id set must equal BASE's, else IDS CHANGED" | g (-1 +0), g2 (-1 +1), g3 (-0 +1), g3f (-0 +1, 1 failed); a1m KILLED | holds |
| c2 "BASE ids must equal the ids pytest collected in that same run (run record plugin, not stdout), else BASE ERROR" | test_x (-1 +0), 6a (i)-(iii), test_x2 (no collection record), test_base_record_verdict_sides[missing, extra, both] (both sides of the compare); br04, br5, C1 KILLED | holds |
| c3 "A MemoryError in any recorded phase (setup, call, teardown) is ERROR (memory) / BASE ERROR (memory), never KILLED, with one MEMORY line per id" | test_mem_row_is_error_not_killed (call), test_mem_setup_phase (setup), test_mem_teardown_phase (teardown, through the runner), test_plugin_record_path_fixed_at_configure (teardown, in the plugin), test_mem_base (BASE); T1, P1 KILLED | holds |
| c4 "--mem-cap: RLIMIT_AS bytes per pytest child, default 3072000000, > 0, not above the inherited hard limit (equal is allowed)" | test_cap_in_child[default, 2048000000], memcap0, memcap_neg, cap_hard_below, test_cap_hard_limit_runs[equal, infinity] (each asserting `asked == [RLIMIT_AS]`); cc1, L1, L2, L3, V1 KILLED | holds |
| c4a "Each pytest child starts through an exec launcher that sets the limit and then execs pytest" | test_r_source_pins (`cmd[1:3] == ["-c", mutants.LAUNCHER]`), test_cap_in_child; L1 KILLED | holds |
| c4c "There is no 'no cap' value; an unreadable limit is SETUP: memory cap not supported (<Error>)" | cap_unsupported (`ModuleNotFoundError`), cap_getrlimit_raises (`OSError`) | holds |
| c5 "--scratch is created if missing (last component only, its parent must exist), never inside the repo; SCRATCH created first" | test_scratch_created[new, zzz], test_scratch_existing_dir_used (existing dir: used, no SCRATCH line), scratch_noparent, scratch_in_missing, scratch_in, scratch_root, scratch_file; sp02, sp05, sp10 KILLED | holds (S3 equivalent, above) |
| c6 "exit 1 also for ERROR (memory) and ERROR (no run record)" | mem_row, mem_setup_phase, mem_teardown_phase, no_run_record_row: exit 1 each | holds |
| c7 "exit 2 also for the --mem-cap and memory cap texts, BASE ERROR (memory), the two collection texts" | memcap0, memcap_neg, cap_*, mem_base, test_x, test_x2, 6a (i)-(iii): exit 2 each | holds |
| c8 "the plugin is copied from scripts/_mutants_rec.py ...; a missing file is a SETUP line" | plugin_missing; every runner case loads the copy; U1 KILLED | holds |
| c9 "--scratch is created only after every SETUP check passes" | scratch_badref (bad ref, `<tmp>/new` absent), scratch_in_missing; S4 KILLED | holds |
| c10 "MUTANTS_RECORD (always assigned, never inherited)" | test_m3 under the autouse `_no_inherited_record` fixture; E1 KILLED through the runner (chunk 25) | holds |
| c11 (plugin docstring) "writes JSON lines to the file $MUTANTS_RECORD names when pytest_configure runs (read once, so a test that changes the variable cannot move or break the record)" | test_plugin_record_path_fixed_at_configure (delenv after configure, a second path set before makereport: record complete in A, B absent); G1 KILLED | holds |

Full suite (04 round 2 check 6), from the repo root at the build commit bf3e3bf (03:18:39 to 03:23:29 UTC, next to mutant chunk 28). Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 -m pytest -q`; tail of the output (the dot lines above carry one `s` and one `F`):
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1746 passed, 1 skipped in 288.62s (0:04:48)
```
```
Suite: 1 failed, 1746 passed, 1 skipped in 288.62s (0:04:48)
```

The one failure is `test_repo_pipeline_has_no_skipped_items` (item 071, RI-018). Its failing lines are `I3 FAIL: 122, 140` (122 parked by the person; 140 is this item, sent back by I3 round 1 and waiting for round 2's 06), `LOOP LIMIT: 122` (another item) and `INCOMPLETE: 140 (05 has no 'Suite:' line (item 082))` (this 05 at the build commit had round 1's `Suite:` line moved into a fence and this round's not yet written; the line above adds it). None is a defect of this build. 1746 passed = round 1's 1735 + 11, as 04 expects.


File listing after the build commit bf3e3bf (items 118/123/128), before the 05 commit and the log line: no path outside work/ and logs/ is changed, so nothing besides the three build files changed in this round; the log field stays the build count, `3 files changed` (the three paths listed in the build part, committed in bf3e3bf):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```

Pipeline check (04 round 2 check 8), after this section and before my `--log` line:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r2-44ankbbm/pyc-8thteenw python3 scripts/check_pipeline.py; echo "exit $?"
140: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
I3 FAIL: 122, 140
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 140 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1746 passed, 1 skipped in 288.62s (0:04:48)' vs '1 failed, 1735 passed, 1 skipped in 285.74s (0:04:45)')
UNTRACKED CHANGE: none
UNCOMMITTED STEP: none
STASH: none
exit 1
```
(Lines for 140 and the summary lines that name it, plus UNTRACKED CHANGE / UNCOMMITTED STEP / STASH, grepped from the whole output.) `I3 FAIL: 140` stays until I3 writes a PASS round (item 071). The INCOMPLETE entry is the round 2 `Suite:` line waiting for this round's I2 log line, written next by `--log`; it clears then.

## Test output (round 3, pasted)

### Round 3 build
Send-back: work/140/06-verification.md round 2 (I3 FAIL, bad1e0a), Problems 6-8; plan: work/140/04-build-plan.md `## Round 3 (2026-12-09, I1, after I3 FAIL round 2)` (I1, FIT WITH CHANGES, faad586). Branch daily-fixes/2026-12-08, HEAD at round 3 start `faad586f32bdf36bb48b0d554fee36eabb2920d4` (holds round 2's build bf3e3bf, its 05, I3's round 2 06 and I1's round 3 plan). Scratch dir (mkdtemp, prefix `i2-140-r3-`): `/tmp/scratch/i2-140-r3-4d4wunxw`. Nothing under ccbot/ or config/ changes; scripts/_mutants_rec.py does not change; the import block of scripts/mutants.py (141's lines) is untouched.

Changes (exactly 04 round 3; expected texts are 04's, none adjusted):
- `scripts/mutants.py` (R3-C1): in `_cap_problem`, `    if hard != resource.RLIM_INFINITY and hard < cap:` is replaced by the comment line and `    if hard >= 0 and hard < cap:` as 04 gives them (the `if` moves from +10 to +11). Docstring `--mem-cap` paragraph: "(equal is allowed)" becomes "(equal is allowed; a negative hard limit, which is RLIM_INFINITY or a limit of 2**63 or more read by Python 3.11, counts as unlimited)", reflowed; the paragraph grows from 4 to 5 lines (new clause c12).
- `tests/test_mutants.py`:
  - R3-C1: `test_cap_hard_limit_runs` gains leg `[neg2]` (`h = -2`; params `["equal", "infinity", "neg2"]`, same expected lines, exit 0, `asked == [resource.RLIMIT_AS]`); `test_o_setup_refusals` gains case `cap_hard_zero` (`_fake_getrlimit(monkeypatch, 0)`, want `SETUP: --mem-cap 3072000000 is above the inherited hard limit 0`), and the `asked` check reads `if case in ("cap_hard_below", "cap_hard_zero"):`.
  - R3-C2: F10 `test_plugin_configure_without_record_env_raises(tmp_path, monkeypatch)` as 04 writes it (exec of the plugin source, `delenv(..., raising=False)`, `chdir(tmp_path)`, `pytest.raises(KeyError)`, `_PATH is None`, `tmp_path` empty).

File listing (items 123/128), from the repo root before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/mutants.py
 M tests/test_mutants.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
$ git diff --stat
 scripts/mutants.py    | 10 ++++++----
 tests/test_mutants.py | 29 ++++++++++++++++++++++++-----
 2 files changed, 30 insertions(+), 9 deletions(-)
```
Both listed paths are this round's; no listed path from another item. Log field: `2 files changed`.

Environment (RI-015, item 107). The pyc dir was made with the mkdtemp command (prefix `pyc-`) inside this round's scratch dir and `/tmp/scratch/i2-140-r3-4d4wunxw/stamp` touched (03:53:25 UTC) before any edit or test. The two edit commands (`python3 -` heredocs using only pathlib, the mutants.py and test_mutants.py edits) ran without the variables; they import no repo module, and `find` below shows no new pyc. Every python3/pytest/mutants/conjuncts command on repo code carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2
```

Check 1 (04 round 3 check 1), before the build commit, against the checkout (re-run at the build sha below):
```
$ git diff bf3e3bf -- scripts/mutants.py scripts/_mutants_rec.py
diff --git a/scripts/mutants.py b/scripts/mutants.py
index 3f681bc..b9051e6 100644
--- a/scripts/mutants.py
+++ b/scripts/mutants.py
@@ -29,9 +29,10 @@ collection record)` for BASE and `ERROR (no run record)` for a row, never "all c
 MemoryError".
 
 --mem-cap: RLIMIT_AS address space in bytes (not RAM) per pytest child, default 3072000000 (= `ulimit -v
-3000000`), > 0, not above the inherited hard limit (equal is allowed). Each pytest child starts through an
-exec launcher that sets the limit and then execs pytest. There is no "no cap" value; an unreadable limit is
-`SETUP: memory cap not supported (<Error>)`.
+3000000`), > 0, not above the inherited hard limit (equal is allowed; a negative hard limit, which is
+RLIM_INFINITY or a limit of 2**63 or more read by Python 3.11, counts as unlimited). Each pytest child
+starts through an exec launcher that sets the limit and then execs pytest. There is no "no cap" value; an
+unreadable limit is `SETUP: memory cap not supported (<Error>)`.
 
 --scratch is created if missing (last component only, its parent must exist), never inside the repo, and
 only after every SETUP check passes; the run then prints `SCRATCH created <path>` first.
@@ -203,7 +204,8 @@ def _cap_problem(cap):
         _soft, hard = resource.getrlimit(resource.RLIMIT_AS)
     except (ImportError, OSError) as e:
         return f"memory cap not supported ({type(e).__name__})"
-    if hard != resource.RLIM_INFINITY and hard < cap:
+    # A negative hard limit is above any cap: RLIM_INFINITY is -1, and python3.11 reads 2**64-2 as -2 (140/06 r2).
+    if hard >= 0 and hard < cap:
         return f"--mem-cap {cap} is above the inherited hard limit {hard}"
     return None
 
```
Only the docstring paragraph and the two `_cap_problem` lines; `scripts/_mutants_rec.py` has no diff.

Check 3 (RI-008, RI-015):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3.11 -m py_compile scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py; echo "exit $?"
exit 0
$ find scripts tests -name '*.pyc' -newer /tmp/scratch/i2-140-r3-4d4wunxw/stamp; echo "find exit $?"
find exit 0
```
(`find` printed no path.)

Check 4 (04 round 3 check 4; 04 expects 112 ids in tests/test_mutants.py):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py tests/test_safety.py
........................................................................ [ 59%]
.................................................                        [100%]
121 passed in 91.30s (0:01:31)
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 -m pytest -q -p no:cacheprovider --collect-only tests/test_mutants.py | tail -1
112 tests collected in 0.09s
```
tests/test_mutants.py 109 -> 112 (`[neg2]`, `cap_hard_zero`, F10), as 04 expects; tests/test_safety.py 9.

Connectivity (round 3): no new function; `cap_hard_zero` and `[neg2]` are parametrize legs of existing tests, F10 is collected (112). Every branch of `_cap_problem` still ends in a SETUP text or None: `cap <= 0`, import/getrlimit failure, a non-negative hard limit below the cap (refused), a negative or equal-or-above hard limit (runs). Missing-data grep: `grep -rnE "<pattern>" ccbot/ | wc -l` printed `38`, `git diff --stat HEAD -- ccbot/ config/` printed nothing (0 new or changed hits under ccbot/); the same pattern plus `: (float|int) = [0-9]|TODO|FIXME` on the added lines of scripts/ and tests/ (`git diff -U0 HEAD -- scripts tests | grep '^+' | grep -nE ...`) printed nothing (exit 1). New compare `hard >= 0 and hard < cap`: both sides are ints from `resource.getrlimit` (never NaN, never None); an unreadable limit is still `memory cap not supported`. No dataclass field.

### Round 3 mutants, suite and checks
Build commit: `b21b5cf4635669987672f6655548984473fc40bb` (b21b5cf; code + this 05's round 3 build part, items 053/124). Every command below ran at that commit, with the checkout clean outside work/ and logs/.

Restart (2026-12-09): a container restart cut off the first I2 round 3 run during mutant chunk 28 (started 05:18:42 UTC; it printed T1, G1 and Z1 and stopped before Z2, `ROWS` and `mutants exit`). Chunks 01-27 and 29 had finished (each with `mutants exit 0`). I resumed in the same round 3 scratch dir: removed the runner's left-over worktree `/tmp/scratch/i2-140-r3-4d4wunxw/mut-28/tmpvilx33g1/wt` with `git worktree remove --force` and `git worktree prune`, made a new pyc dir with the mkdtemp command (prefix `pyc-`, `/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m`) and re-ran chunk 28 whole into a new `--scratch` (`/tmp/scratch/i2-140-r3-4d4wunxw/mut-28r`). The cut-off output is kept below with a `cut: ` prefix on each line (so its BASE line is not read as a run, item 124); its three rows agree with the re-run. No result of the cut-off run is used in a table.
```
cut: START 05:18:42
cut: SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-28
cut: REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
cut: FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
cut: FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
cut: FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
cut: FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
cut: FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
cut: CLEAN 0 lines
cut: SELECT tests/test_mutants.py
cut: ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28/tmpvilx33g1/pyc-base-2h_j7t44
cut: BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
cut: T1 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28/tmpvilx33g1/pyc-0-bxw738ch
cut:     FAILED tests.test_mutants::test_mem_teardown_phase
cut:     FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
cut: RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
cut: G1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28/tmpvilx33g1/pyc-1-xmcgb8bs
cut:     FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
cut: RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
cut: Z1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28/tmpvilx33g1/pyc-2-s_x32otw
cut:     FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
cut: RESTORED scripts/mutants.py sha256 932cf0080d75
```
Every command after the restart carried the new pyc dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m
```
Chunks 01-27 and 29 ran before the restart under `/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2` (its env line is in the build part above; no command ran without both variables in between).

Check 1 at the build sha (04 round 3 check 1), pasted whole; it equals the pre-commit diff in the build part:
```
$ git diff bf3e3bf b21b5cf -- scripts/mutants.py scripts/_mutants_rec.py
diff --git a/scripts/mutants.py b/scripts/mutants.py
index 3f681bc..b9051e6 100644
--- a/scripts/mutants.py
+++ b/scripts/mutants.py
@@ -29,9 +29,10 @@ collection record)` for BASE and `ERROR (no run record)` for a row, never "all c
 MemoryError".
 
 --mem-cap: RLIMIT_AS address space in bytes (not RAM) per pytest child, default 3072000000 (= `ulimit -v
-3000000`), > 0, not above the inherited hard limit (equal is allowed). Each pytest child starts through an
-exec launcher that sets the limit and then execs pytest. There is no "no cap" value; an unreadable limit is
-`SETUP: memory cap not supported (<Error>)`.
+3000000`), > 0, not above the inherited hard limit (equal is allowed; a negative hard limit, which is
+RLIM_INFINITY or a limit of 2**63 or more read by Python 3.11, counts as unlimited). Each pytest child
+starts through an exec launcher that sets the limit and then execs pytest. There is no "no cap" value; an
+unreadable limit is `SETUP: memory cap not supported (<Error>)`.
 
 --scratch is created if missing (last component only, its parent must exist), never inside the repo, and
 only after every SETUP check passes; the run then prints `SCRATCH created <path>` first.
@@ -203,7 +204,8 @@ def _cap_problem(cap):
         _soft, hard = resource.getrlimit(resource.RLIMIT_AS)
     except (ImportError, OSError) as e:
         return f"memory cap not supported ({type(e).__name__})"
-    if hard != resource.RLIM_INFINITY and hard < cap:
+    # A negative hard limit is above any cap: RLIM_INFINITY is -1, and python3.11 reads 2**64-2 as -2 (140/06 r2).
+    if hard >= 0 and hard < cap:
         return f"--mem-cap {cap} is above the inherited hard limit {hard}"
     return None
 
diff exit 0
```

Check 2 (04 round 3 check 2), the bug shown caught.
(a) In a scratch worktree of b21b5cf (`git worktree add --detach /tmp/scratch/i2-140-r3-4d4wunxw/chk2-mbn6lozf/wt b21b5cf`, worktree removed after), scripts/mutants.py replaced by `git show bf3e3bf:scripts/mutants.py`:
```
$ git -C /tmp/scratch/i2-140-r3-4d4wunxw/chk2-mbn6lozf/wt status --porcelain
 M scripts/mutants.py
$ cd /tmp/scratch/i2-140-r3-4d4wunxw/chk2-mbn6lozf/wt && PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 -m pytest -q -p no:cacheprovider 'tests/test_mutants.py::test_cap_hard_limit_runs[neg2]' 2>&1 | tee /tmp/scratch/i2-140-r3-4d4wunxw/out/chk2a.txt | tail -40; echo "pytest exit ${PIPESTATUS[0]}"
F                                                                        [100%]
=================================== FAILURES ===================================
________________________ test_cap_hard_limit_runs[neg2] ________________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-494/test_cap_hard_limit_runs_neg2_0')
capsys = <_pytest.capture.CaptureFixture object at 0x7f7cbbf80440>
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f7cbbb5cfc0>
hard = 'neg2'

    @NO_GIT
    @pytest.mark.parametrize("hard", ["equal", "infinity", "neg2"])
    def test_cap_hard_limit_runs(tmp_path, capsys, monkeypatch, hard):
        """Decision 5: an inherited hard limit equal to the cap, or unlimited, runs (139/146 `ulimit -v 3000000`).
        Round 3 `neg2`: python3.11 reads a hard limit of 2**64-2 as -2 (140/06 r2); a negative limit is unlimited."""
        import resource
        h = {"equal": 3072000000, "infinity": resource.RLIM_INFINITY, "neg2": -2}[hard]
        asked = _fake_getrlimit(monkeypatch, h)
        root = _fixture(tmp_path)
        code, lines = _main(root, tmp_path, capsys, [_row("k1", "return 1", "return 2")])
>       _expect(lines, _head(root) + [SELECT] + _base(root) + [
            rf"k1 KILLED \| 1 failed of 6 ids \| ENV True {P}", re.escape("    FAILED tests.test_mod::test_f"),
            RESTORED, "ROWS 1"])

tests/test_mutants.py:939: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

lines = ['SETUP: --mem-cap 3072000000 is above the inherited hard limit -2']
patterns = ['REF\\ 9eafc2228dd579529666581c2d19777e824044bf\\ =\\ 9eafc2228dd579529666581c2d19777e824044bf', 'FILE pkg/mod\\.py s...]{64} == 9eafc2228dd5:tests/test_tab\\.py', 'CLEAN 0 lines', 'SELECT\\ tests/test_mod\\.py\\ tests/test_tab\\.py', ...]

    def _expect(lines, patterns):
>       assert len(lines) == len(patterns), "\n".join(lines)
E       AssertionError: SETUP: --mem-cap 3072000000 is above the inherited hard limit -2
E       assert 1 == 12
E        +  where 1 = len(['SETUP: --mem-cap 3072000000 is above the inherited hard limit -2'])
E        +  and   12 = len(['REF\\ 9eafc2228dd579529666581c2d19777e824044bf\\ =\\ 9eafc2228dd579529666581c2d19777e824044bf', 'FILE pkg/mod\\.py s...]{64} == 9eafc2228dd5:tests/test_tab\\.py', 'CLEAN 0 lines', 'SELECT\\ tests/test_mod\\.py\\ tests/test_tab\\.py', ...])

tests/test_mutants.py:126: AssertionError
=========================== short test summary info ============================
FAILED tests/test_mutants.py::test_cap_hard_limit_runs[neg2] - AssertionError...
1 failed in 2.25s
pytest exit 1
```
1 failed, with the `hard limit -2` refusal, as 04 expects.
(b) I3's real-limit probe at b21b5cf (same worktree after `git checkout HEAD -- scripts/mutants.py`; status printed nothing and the file's sha256 begins `932cf0080d7513e0`, equal to the checkout's):
```
$ for py in python3.11 python3; do echo "$py ($($py -c 'import sys;print(sys.version.split()[0])')): $(PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m prlimit --as=18446744073709551614:18446744073709551614 $py -c "import sys,resource; sys.path.insert(0,'/tmp/scratch/i2-140-r3-4d4wunxw/chk2-mbn6lozf/wt/scripts'); import mutants; print(resource.getrlimit(resource.RLIMIT_AS)[1], resource.RLIM_INFINITY, repr(mutants._cap_problem(3072000000)))" 2>&1 | tail -1)"; done
python3.11 (3.11.18): -2 -1 None
python3 (3.13.18): 18446744073709551614 -1 None
```
`_cap_problem(3072000000)` is None on both; the hard limit reads -2 on 3.11 and 18446744073709551614 on 3.13, as 04 expects.

Compound checks (04 round 3 check 6). The lister's output for the six functions at b21b5cf, whole:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _row_verdict; echo "exit $?"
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
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict; echo "exit $?"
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
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem; echo "exit $?"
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
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _cap_problem; echo "exit $?"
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
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _read_record; echo "exit $?"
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
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport; echo "exit $?"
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
exit 0
```
Keys: 30 + 4 + 12 + 9 + 23 + 4 = 82. The `_cap_problem` keys and NOT LISTED counts equal 04 R3-C1's expected block line for line; the other five functions print the same keys as round 2. Every printed key has one row in the tables below (first cell = the key); three keys also have a column-0 `equivalent:` line after the tables. The `--check` output is in the check block after the tables.

Mutants (04 round 3 check 5). Run at the build commit b21b5cf with `scripts/mutants.py` from the checkout (byte-equal to b21b5cf: every run's FILE lines say `== b21b5cf46356`), default cap, no outer `ulimit`, selection tests/test_mutants.py only (`--paths`). Rows file `/tmp/scratch/i2-140-r3-4d4wunxw/gen/rows.json` and cell file `/tmp/scratch/i2-140-r3-4d4wunxw/gen/meta.json`, written by `/tmp/scratch/i2-140-r3-4d4wunxw/gen/gen_rows.py b21b5cf /tmp/scratch/i2-140-r3-4d4wunxw/gen 4` (round 2's generator copied into this round's dir: the `_cap_problem` rows moved to the +11 line, cp07 dropped, Z1, Z2 and X1 added), which exits 1 unless each anchor occurs exactly once in its file at b21b5cf. Rows: one per conjunct key (82; plan ids V1 and L3 are the rows of keys `_cap_problem/cmp@+3.1:lt` and `_cap_problem/cmp@+11.2:le`), the plan ids a1m, S1-S4, C1-C3, L1, L2, M1, M2, R1, D1, E1, P1, U1 (17), the hand rows nr1, br1, br2, br3, cc1, rr24, rr25, pm05 (8), br5, T1, G1 (3) and the round 3 hand rows Z1, Z2, X1 (3): 113 rows, none carried from bf3e3bf (RI-016). They ran as 29 runner runs of at most 4 rows (`/tmp/scratch/i2-140-r3-4d4wunxw/gen/run_chunk.sh NN`; chunk 28 re-run after the restart by `/tmp/scratch/i2-140-r3-4d4wunxw/gen/run_chunk_r.sh 28`, the same command with the new pyc dir and scratch), each with its own BASE, so each run has its own `Mutant base:` / `Mutant rows:` pair and table. The Outcome and Failed cells are copied from the runner lines by `/tmp/scratch/i2-140-r3-4d4wunxw/gen/mktable3.py` (round 2's table maker; only the chunk 28 command text differs). Every run's BASE is `112 ids | b21b5cf46356 | 112 passed, 0 skipped`, every run printed `mutants exit 0`.

Chunk 01 (03:56:55 to 04:04:13 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-01.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-01 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-01
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-01/tmp_11691pp/pyc-base-wdtmix_q
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv01 KILLED | 31 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-01/tmp_11691pp/pyc-0-zxtctpes
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv02 KILLED | 30 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-01/tmp_11691pp/pyc-1-m9ln5z39
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv03 KILLED | 27 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-01/tmp_11691pp/pyc-2-wt_jibr5
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv04 KILLED | 26 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-01/tmp_11691pp/pyc-3-1zquaebi
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/test@+4.1:negate | rv01 | `if timed_out:` -> `if not timed_out:` | KILLED | 31 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/test@+7.1:negate | rv02 | `if memory:` -> `if not memory:` | KILLED | 30 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+9.1:in | rv03 | `rc not in (0, 1)` -> `in` | KILLED | 27 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+11.1:is-not | rv04 | `results is None` -> `is not None` | KILLED | 26 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |

Chunk 02 (04:04:13 to 04:11:11 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-02.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-02 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-02
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-02/tmpfcw75emo/pyc-base-g4bsrv2t
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv05 KILLED | 24 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-02/tmpfcw75emo/pyc-0-1fq8_z6a
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv06 KILLED | 23 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-02/tmpfcw75emo/pyc-1-wgwxwuwx
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv07 KILLED | 22 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-02/tmpfcw75emo/pyc-2-dn8z8hv2
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv08 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-02/tmpfcw75emo/pyc-3-lay8pzg6
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+13.1:is-not | rv05 | `record is None` -> `is not None` | KILLED | 24 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/test@+16.1:negate | rv06 | `if errors:` -> `if not errors:` | KILLED | 23 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+18.1:eq | rv07 | `set(results) != set(base)` -> `==` | KILLED | 22 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+18.1:lt | rv08 | `set(results) != set(base)` -> `<` | KILLED | test_g2_same_count_other_ids_is_ids_changed, test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |

Chunk 03 (04:11:11 to 04:18:22 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-03.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-03 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-03
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-03/tmp6fz0a_np/pyc-base-6mj0pd42
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv09 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-03/tmp6fz0a_np/pyc-0-9ib6pps0
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 932cf0080d75
rv10 KILLED | 14 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-03/tmp6fz0a_np/pyc-1-jtjm_1w8
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 932cf0080d75
rv11 KILLED | 14 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-03/tmp6fz0a_np/pyc-2-ihcd0xs7
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 932cf0080d75
rv12 KILLED | 14 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-03/tmp6fz0a_np/pyc-3-5fjg86_1
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+18.1:gt | rv09 | `set(results) != set(base)` -> `>` | KILLED | test_g2_same_count_other_ids_is_ids_changed, test_g_changed_id_set_is_never_killed |
| _row_verdict/and@+23.1:swap | rv10 | k comprehension `and` -> `or` | KILLED | 14 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/opnd@+23.1:drop | rv11 | drop `s == "failed"` | KILLED | 14 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+23.1:ne | rv12 | `s == "failed"` -> `!=` | KILLED | 14 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |

Chunk 04 (04:18:35 to 04:26:06 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-04.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-04 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-04
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-04/tmpj9fiqzbb/pyc-base-b55y2d0z
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv13 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-04/tmpj9fiqzbb/pyc-0-7ia6tmcx
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 932cf0080d75
rv14 KILLED | 14 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-04/tmpj9fiqzbb/pyc-1-3ckaaltl
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 932cf0080d75
rv15 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-04/tmpj9fiqzbb/pyc-2-lmyi6zrl
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 932cf0080d75
rv16 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-04/tmpj9fiqzbb/pyc-3-lfmsv1dn
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/opnd@+23.2:drop | rv13 | drop `base[(c, n)] == "passed"` | KILLED | test_h_failed_id_not_passed_in_base_is_not_a_kill |
| _row_verdict/cmp@+23.2:ne | rv14 | `base[(c, n)] == "passed"` -> `!=` | KILLED | 14 ids, first test_a_killed_and_survived_exit_0, test_cap_hard_limit_runs[equal] |
| _row_verdict/and@+24.1:swap | rv15 | `rc == 1 and k` -> `or` | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_h_failed_id_not_passed_in_base_is_not_a_kill, test_row_exit_0_with_failed_is_error[k] |
| _row_verdict/opnd@+24.1:drop | rv16 | drop `rc == 1` (KILLED line) | KILLED | test_row_exit_0_with_failed_is_error[k] |

Chunk 05 (04:18:35 to 04:26:06 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-05.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-05 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-05
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-05/tmptfob5_s_/pyc-base-6br4yc4o
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv17 KILLED | 14 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-05/tmptfob5_s_/pyc-0-pg0jljsm
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/mutants.py sha256 932cf0080d75
rv18 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-05/tmptfob5_s_/pyc-1-v1bmtzag
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
RESTORED scripts/mutants.py sha256 932cf0080d75
rv19 SURVIVED | 0 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-05/tmptfob5_s_/pyc-2-959797fn
RESTORED scripts/mutants.py sha256 932cf0080d75
rv20 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-05/tmptfob5_s_/pyc-3-fhidqeia
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+24.1:ne | rv17 | `rc == 1` -> `!=` (KILLED line) | KILLED | 14 ids, first test_a_killed_and_survived_exit_0, test_cap_hard_limit_runs[equal] |
| _row_verdict/cmp@+24.1:le | rv18 | `rc == 1` -> `<=` (KILLED line) | KILLED | test_row_exit_0_with_failed_is_error[k] |
| _row_verdict/cmp@+24.1:ge | rv19 | `rc == 1` -> `>=` (KILLED line) | SURVIVED | none |
| _row_verdict/opnd@+24.2:drop | rv20 | drop `k` (KILLED line) | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_h_failed_id_not_passed_in_base_is_not_a_kill |

Chunk 06 (04:18:35 to 04:26:06 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-06.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-06 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-06
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-06/tmp_57pbvie/pyc-base-jmlk47t5
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv21 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-06/tmp_57pbvie/pyc-0-w49muz0o
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 932cf0080d75
rv22 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-06/tmp_57pbvie/pyc-1-0hy_acvm
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 932cf0080d75
rv23 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-06/tmp_57pbvie/pyc-2-enisaspi
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 932cf0080d75
rv24 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-06/tmp_57pbvie/pyc-3-jfxkmqit
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/and@+26.1:swap | rv21 | `rc == 1 and failed` -> `or` | KILLED | test_b2r_row_exit_1_with_0_failed_is_error, test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| _row_verdict/opnd@+26.1:drop | rv22 | drop `rc == 1` (failed-only line) | KILLED | test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| _row_verdict/cmp@+26.1:ne | rv23 | `rc == 1` -> `!=` (failed-only line) | KILLED | test_h_failed_id_not_passed_in_base_is_not_a_kill, test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |
| _row_verdict/cmp@+26.1:le | rv24 | `rc == 1` -> `<=` (failed-only line) | KILLED | test_row_exit_0_with_failed_is_error[k], test_row_exit_0_with_failed_is_error[nb] |

Chunk 07 (04:26:10 to 04:33:38 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-07.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-07 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-07
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-07/tmpf1kxvsrn/pyc-base-e1bb_8yb
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv25 SURVIVED | 0 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-07/tmpf1kxvsrn/pyc-0-an668qq1
RESTORED scripts/mutants.py sha256 932cf0080d75
rv26 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-07/tmpf1kxvsrn/pyc-1-rdg51quu
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 932cf0080d75
rv27 KILLED | 8 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-07/tmpf1kxvsrn/pyc-2-y66at4tt
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
rv28 KILLED | 7 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-07/tmpf1kxvsrn/pyc-3-nqw2b9nw
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+26.1:ge | rv25 | `rc == 1` -> `>=` (failed-only line) | SURVIVED | none |
| _row_verdict/opnd@+26.2:drop | rv26 | drop `failed` (failed-only line) | KILLED | test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+28.1:ne | rv27 | `rc == 1` -> `!=` (exit-1-0-failed line) | KILLED | 8 ids, first test_a_killed_and_survived_exit_0, test_b2r_row_exit_1_with_0_failed_is_error |
| _row_verdict/cmp@+28.1:le | rv28 | `rc == 1` -> `<=` (exit-1-0-failed line) | KILLED | 7 ids, first test_a_killed_and_survived_exit_0, test_m3_inherited_record_env_is_replaced |

Chunk 08 (04:26:10 to 04:33:09 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-08.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-08 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-08
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-08/tmpf52p_vrp/pyc-base-f6dasv20
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rv29 SURVIVED | 0 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-08/tmpf52p_vrp/pyc-0-prtt80pb
RESTORED scripts/mutants.py sha256 932cf0080d75
rv30 KILLED | 7 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-08/tmpf52p_vrp/pyc-1-xv39yrrn
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 932cf0080d75
br01 KILLED | 46 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-08/tmpf52p_vrp/pyc-2-s7vift3z
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_base_record_verdict_sides[same]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
br02 KILLED | 6 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-08/tmpf52p_vrp/pyc-3-tr81p7at
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _row_verdict/cmp@+28.1:ge | rv29 | `rc == 1` -> `>=` (exit-1-0-failed line) | SURVIVED | none |
| _row_verdict/not@+30.1:drop | rv30 | `if not failed:` -> `if failed:` | KILLED | 7 ids, first test_a_killed_and_survived_exit_0, test_m3_inherited_record_env_is_replaced |
| _base_record_verdict/cmp@+3.1:is-not | br01 | `record is None` -> `is not None` | KILLED | 46 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _base_record_verdict/or@+8.1:swap | br02 | `missing or extra` -> `and` | KILLED | 6 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 09 (04:26:10 to 04:33:37 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-09.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-09 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-09
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-09/tmp4ci69aka/pyc-base-j6hmi22d
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
br03 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-09/tmp4ci69aka/pyc-0-jvvpjbc1
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
br04 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-09/tmp4ci69aka/pyc-1-_5apfe80
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
RESTORED scripts/mutants.py sha256 932cf0080d75
sp01 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-09/tmp4ci69aka/pyc-2-355zeolr
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
RESTORED scripts/mutants.py sha256 932cf0080d75
sp02 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-09/tmp4ci69aka/pyc-3-40pw0ljb
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _base_record_verdict/opnd@+8.1:drop | br03 | drop `missing` | KILLED | 5 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _base_record_verdict/opnd@+8.2:drop | br04 | drop `extra` | KILLED | test_base_record_verdict_sides[extra] |
| _scratch_problem/or@+3.1:swap | sp01 | `path == repo or repo in path.parents` -> `and` | KILLED | test_o_setup_refusals[scratch_in], test_o_setup_refusals[scratch_in_missing], test_o_setup_refusals[scratch_root] |
| _scratch_problem/opnd@+3.1:drop | sp02 | drop `path == repo` | KILLED | test_o_setup_refusals[scratch_root] |

Chunk 10 (04:33:42 to 04:41:11 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-10.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-10 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-10
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-10/tmpta_kgr0_/pyc-base-nbtfqq27
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
sp03 KILLED | 7 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-10/tmpta_kgr0_/pyc-0-dymd6bgx
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_root]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
sp04 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-10/tmpta_kgr0_/pyc-1-hcraf7xt
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
sp05 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-10/tmpta_kgr0_/pyc-2-ql6m0sf6
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 932cf0080d75
sp06 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-10/tmpta_kgr0_/pyc-3-iderwr2i
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/cmp@+3.1:ne | sp03 | `path == repo` -> `!=` | KILLED | 7 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/cmp@+3.1:le | sp04 | `path == repo` -> `<=` | KILLED | 5 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/cmp@+3.1:ge | sp05 | `path == repo` -> `>=` | KILLED | test_scratch_created[zzz] |
| _scratch_problem/opnd@+3.2:drop | sp06 | drop `repo in path.parents` | KILLED | test_o_setup_refusals[scratch_in], test_o_setup_refusals[scratch_in_missing] |

Chunk 11 (04:33:42 to 04:41:11 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-11.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-11 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-11
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-11/tmpit3sycry/pyc-base-gm4i0n75
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
sp07 KILLED | 8 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-11/tmpit3sycry/pyc-0-5a3cyenr
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
sp08 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-11/tmpit3sycry/pyc-1-dxucar10
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
sp09 KILLED | 4 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-11/tmpit3sycry/pyc-2-qozfn93h
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 932cf0080d75
sp10 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-11/tmpit3sycry/pyc-3-pv1icyyz
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/cmp@+3.2:not-in | sp07 | `repo in path.parents` -> `not in` | KILLED | 8 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_file] |
| _scratch_problem/and@+5.1:swap | sp08 | `exists() and not is_dir()` -> `or` | KILLED | 5 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent] |
| _scratch_problem/opnd@+5.1:drop | sp09 | drop `path.exists()` | KILLED | 4 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent] |
| _scratch_problem/opnd@+5.2:drop | sp10 | drop `not path.is_dir()` | KILLED | test_scratch_existing_dir_used |

Chunk 12 (04:33:42 to 04:39:46 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-12.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-12 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-12
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-12/tmpwurl38o4/pyc-base-b5ywpldp
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
sp11 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-12/tmpwurl38o4/pyc-0-8c8xp1mv
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_file]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
sp12 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-12/tmpwurl38o4/pyc-1-_u_h950o
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_noparent]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
V1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-12/tmpwurl38o4/pyc-2-nollfhgx
    FAILED tests.test_mutants::test_o_setup_refusals[memcap0]
RESTORED scripts/mutants.py sha256 932cf0080d75
cp02 KILLED | 77 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-12/tmpwurl38o4/pyc-3-_42dj5wv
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
    FAILED tests.test_mutants::test_o_setup_refusals[cap_getrlimit_raises]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_unsupported]
    FAILED tests.test_mutants::test_o_setup_refusals[memcap0]
    FAILED tests.test_mutants::test_o_setup_refusals[memcap_neg]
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
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _scratch_problem/not@+5.1:drop | sp11 | `not path.is_dir()` -> `path.is_dir()` | KILLED | test_o_setup_refusals[scratch_file], test_scratch_existing_dir_used |
| _scratch_problem/not@+7.1:drop | sp12 | `not path.parent.is_dir()` -> `path.parent.is_dir()` | KILLED | 5 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_noparent] |
| _cap_problem/cmp@+3.1:lt | V1 | `cap <= 0` -> `<` (plan V1: 0 accepted) | KILLED | test_o_setup_refusals[memcap0] |
| _cap_problem/cmp@+3.1:gt | cp02 | `cap <= 0` -> `>` | KILLED | 77 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 13 (04:41:14 to 04:47:26 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-13.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-13 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-13
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-13/tmpo7a7a_1s/pyc-base-az2b1n41
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
cp03 KILLED | 71 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-13/tmpo7a7a_1s/pyc-0-yt0tgi0_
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
cp04 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-13/tmpo7a7a_1s/pyc-1-nx82e5md
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
RESTORED scripts/mutants.py sha256 932cf0080d75
cp05 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-13/tmpo7a7a_1s/pyc-2-k7mag9jd
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
cp06 KILLED | 4 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-13/tmpo7a7a_1s/pyc-3-0_l3l965
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _cap_problem/and@+11.1:swap | cp03 | `and` -> `or` (hard-limit line) | KILLED | 71 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/opnd@+11.1:drop | cp04 | drop `hard >= 0` | KILLED | test_cap_hard_limit_runs[infinity], test_cap_hard_limit_runs[neg2] |
| _cap_problem/cmp@+11.1:gt | cp05 | `hard >= 0` -> `>` | KILLED | test_o_setup_refusals[cap_hard_zero] |
| _cap_problem/cmp@+11.1:lt | cp06 | `hard >= 0` -> `<` | KILLED | 4 ids, first test_cap_hard_limit_runs[infinity], test_cap_hard_limit_runs[neg2] |

Chunk 14 (04:41:14 to 04:44:17 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-14.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-14 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-14
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-14/tmp6puiwx_1/pyc-base-ibi19pdo
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
cp08 KILLED | 69 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-14/tmp6puiwx_1/pyc-0-5h7f6l7x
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
L3 KILLED | 68 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-14/tmp6puiwx_1/pyc-1-2j51zydj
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
cp10 KILLED | 71 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-14/tmp6puiwx_1/pyc-2-p2400wp6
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
rr01 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-14/tmp6puiwx_1/pyc-3-uoxgpuji
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _cap_problem/opnd@+11.2:drop | cp08 | drop `hard < cap` | KILLED | 69 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+11.2:le | L3 | `hard < cap` -> `<=` (plan L3) | KILLED | 68 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _cap_problem/cmp@+11.2:ge | cp10 | `hard < cap` -> `>=` | KILLED | 71 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/not@+14.1:drop | rr01 | `not isinstance(obj, dict)` -> `isinstance` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 15 (04:41:14 to 04:47:40 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-15.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-15 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-15
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-15/tmpe6d_32sg/pyc-base-5gmy9kza
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr02 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-15/tmpe6d_32sg/pyc-0-r3mxfmja
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
rr03 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-15/tmpe6d_32sg/pyc-1-a5lz56yl
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
rr04 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-15/tmpe6d_32sg/pyc-2-nopyx1x7
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr05 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-15/tmpe6d_32sg/pyc-3-ydnc0k38
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+16.1:not-in | rr02 | `"start" in obj` -> `not in` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+18.1:not-in | rr03 | `"collected" in obj` -> `not in` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+20.1:not-in | rr04 | `"memory" in obj` -> `not in` | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| _read_record/or@+21.1:swap | rr05 | memory-entry check `or` -> `and` | KILLED | test_read_record_shapes |

Chunk 16 (04:47:46 to 04:55:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-16.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-16 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-16
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-16/tmpwidoqpfp/pyc-base-g5ir415o
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr06 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-16/tmpwidoqpfp/pyc-0-guspfp1d
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr07 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-16/tmpwidoqpfp/pyc-1-wwkdpu2b
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr08 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-16/tmpwidoqpfp/pyc-2-bi1lumdz
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr09 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-16/tmpwidoqpfp/pyc-3-eq7rbtb1
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/opnd@+21.1:drop | rr06 | drop `not isinstance(obj["memory"], str)` | KILLED | test_read_record_shapes |
| _read_record/not@+21.1:drop | rr07 | drop the `not` of the memory str check | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| _read_record/opnd@+21.2:drop | rr08 | drop `not isinstance(obj.get("when"), str)` | KILLED | test_read_record_shapes |
| _read_record/not@+21.2:drop | rr09 | drop the `not` of the when str check | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |

Chunk 17 (04:47:46 to 04:54:59 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-17.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-17 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-17
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-17/tmpsuhv_ao7/pyc-base-z766ctr7
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr10 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-17/tmpsuhv_ao7/pyc-0-ydugfz_o
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr11 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-17/tmpsuhv_ao7/pyc-1-yr31pt_q
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr12 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-17/tmpsuhv_ao7/pyc-2-jv8idbsh
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
rr13 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-17/tmpsuhv_ao7/pyc-3-afosqt9t
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/or@+26.1:swap | rr10 | `starts != 1 or len(collected) != 1` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+26.1:drop | rr11 | drop `starts != 1` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.1:eq | rr12 | `starts != 1` -> `==` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+26.1:lt | rr13 | `starts != 1` -> `<` | KILLED | test_read_record_shapes |

Chunk 18 (04:47:46 to 04:55:00 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-18.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-18 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-18
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-18/tmp1x_e1udn/pyc-base-8e546do7
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr14 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-18/tmp1x_e1udn/pyc-0-sa886ag7
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr15 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-18/tmp1x_e1udn/pyc-1-ie1apq3i
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr16 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-18/tmp1x_e1udn/pyc-2-cahyf846
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
rr17 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-18/tmp1x_e1udn/pyc-3-tnqu_uux
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+26.1:gt | rr14 | `starts != 1` -> `>` | KILLED | test_read_record_shapes |
| _read_record/opnd@+26.2:drop | rr15 | drop `len(collected) != 1` | KILLED | test_read_record_shapes |
| _read_record/cmp@+26.2:eq | rr16 | `len(collected) != 1` -> `==` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| _read_record/cmp@+26.2:lt | rr17 | `len(collected) != 1` -> `<` | KILLED | test_read_record_shapes |

Chunk 19 (04:55:38 to 05:02:54 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-19.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-19 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-19
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-19/tmpnt23rjie/pyc-base-rllh6ipm
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr18 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-19/tmpnt23rjie/pyc-0-uf8s6fu7
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr19 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-19/tmpnt23rjie/pyc-1-zp5xifyg
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr20 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-19/tmpnt23rjie/pyc-2-e4d04kl_
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr21 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-19/tmpnt23rjie/pyc-3-j70dqgsx
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/cmp@+26.2:gt | rr18 | `len(collected) != 1` -> `>` | KILLED | test_read_record_shapes |
| _read_record/or@+28.1:swap | rr19 | collected check `or` -> `and` | KILLED | test_read_record_shapes |
| _read_record/opnd@+28.1:drop | rr20 | drop `not isinstance(collected[0], list)` | KILLED | test_read_record_shapes |
| _read_record/not@+28.1:drop | rr21 | drop the `not` of the list check | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 20 (04:55:38 to 05:01:41 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-20.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-20 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-20
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-20/tmp3g0g2i0c/pyc-base-697zsox6
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr22 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-20/tmp3g0g2i0c/pyc-0-340zs3k9
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
rr23 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-20/tmp3g0g2i0c/pyc-1-sflmuz2a
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
pm01 KILLED | 51 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-20/tmp3g0g2i0c/pyc-2-r3gwkzem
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
pm02 KILLED | 51 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-20/tmp3g0g2i0c/pyc-3-qysruesj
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _read_record/opnd@+28.2:drop | rr22 | drop `not all(isinstance(n, str) ...)` | KILLED | test_read_record_shapes |
| _read_record/not@+28.2:drop | rr23 | drop the `not` of the all-str check | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/and@+2.1:swap | pm01 | `and` -> `or` | KILLED | 51 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/opnd@+2.1:drop | pm02 | drop `call.excinfo is not None` | KILLED | 51 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 21 (04:55:38 to 05:02:16 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-21.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-21 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-21
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-21/tmpqviwqhp8/pyc-base-fmr_0rw1
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
pm03 KILLED | 51 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-21/tmpqviwqhp8/pyc-0-iy5ujc8p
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
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x2_no_collection_record
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
pm04 KILLED | 39 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-21/tmpqviwqhp8/pyc-1-ud1kier9
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
a1m KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-21/tmpqviwqhp8/pyc-2-b6iyfdh0
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
RESTORED scripts/mutants.py sha256 932cf0080d75
S1 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-21/tmpqviwqhp8/pyc-3-v9q4olvv
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| pytest_runtest_makereport/cmp@+2.1:is | pm03 | `is not None` -> `is None` | KILLED | 51 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| pytest_runtest_makereport/opnd@+2.2:drop | pm04 | drop `isinstance(..., MemoryError)` | KILLED | 39 ids, first test_a_killed_and_survived_exit_0, test_b2_base_exit_1_with_0_failed_stops[hook] |
| a1m | a1m | `if set(results) != set(base):` -> `if set(base) - set(results):` (132 A1 a1m) | KILLED | test_g3_row_only_adds_ids_is_ids_changed[g3], test_g3_row_only_adds_ids_is_ids_changed[g3f] |
| S1 | S1 | mkdir dropped, the old `is not a directory` refusal restored (_make_scratch) | KILLED | test_scratch_created[new], test_scratch_created[zzz], test_scratch_existing_dir_used |

Chunk 22 (05:02:57 to 05:10:43 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-22.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-22 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-22
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-22/tmpd8hgtnse/pyc-base-kkykaii6
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
S2 KILLED | 4 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-22/tmpd8hgtnse/pyc-0-mueih033
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_in_missing]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 932cf0080d75
S3 SURVIVED | 0 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-22/tmpd8hgtnse/pyc-1-azduy3r7
RESTORED scripts/mutants.py sha256 932cf0080d75
S4 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-22/tmpd8hgtnse/pyc-2-7i58azk7
    FAILED tests.test_mutants::test_o_setup_refusals[scratch_badref]
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
RESTORED scripts/mutants.py sha256 932cf0080d75
C1 KILLED | 7 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-22/tmpd8hgtnse/pyc-3-kqharue_
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| S2 | S2 | mkdir before the inside-repo check (_scratch_problem) | KILLED | 4 ids, first test_o_setup_refusals[scratch_badref], test_o_setup_refusals[scratch_in_missing] |
| S3 | S3 | `mkdir(exist_ok=True)` -> `parents=True` | SURVIVED | none |
| S4 | S4 | mkdir moved back before the ref check (main) | KILLED | test_o_setup_refusals[scratch_badref], test_scratch_created[new], test_scratch_created[zzz] |
| C1 | C1 | collection compare disabled (`if missing or extra:` -> `if False:`) | KILLED | 7 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 23 (05:02:57 to 05:10:44 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-23.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-23 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-23
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-23/tmp28jywzyq/pyc-base-gwryu76b
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
C2 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-23/tmp28jywzyq/pyc-0-m3wnwken
    FAILED tests.test_mutants::test_x2_no_collection_record
RESTORED scripts/mutants.py sha256 932cf0080d75
C3 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-23/tmp28jywzyq/pyc-1-_nfowszb
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
    FAILED tests.test_mutants::test_v_deselect
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
L1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-23/tmp28jywzyq/pyc-2-tk3x_82i
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
RESTORED scripts/mutants.py sha256 932cf0080d75
L2 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-23/tmp28jywzyq/pyc-3-u9gj3rcn
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| C2 | C2 | record None accepted in `_base_record_verdict` | KILLED | test_x2_no_collection_record |
| C3 | C3 | plugin hook renamed to `pytest_collection_modifyitems` | KILLED | test_plugin_record_path_fixed_at_configure, test_v_deselect |
| L1 | L1 | LAUNCHER's setrlimit dropped (`pass`) | KILLED | test_cap_in_child[2048000000] |
| L2 | L2 | hard-limit check dropped | KILLED | test_o_setup_refusals[cap_hard_below], test_o_setup_refusals[cap_hard_zero] |

Chunk 24 (05:02:57 to 05:10:43 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-24.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-24 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-24
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-24/tmpa4ch4yxp/pyc-base-aptxqnk8
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
M1 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-24/tmpa4ch4yxp/pyc-0-y4w4p1uf
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 932cf0080d75
M2 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-24/tmpa4ch4yxp/pyc-1-nct7qnm2
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 932cf0080d75
R1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-24/tmpa4ch4yxp/pyc-2-9tmfnp33
    FAILED tests.test_mutants::test_no_run_record_row
RESTORED scripts/mutants.py sha256 932cf0080d75
D1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-24/tmpa4ch4yxp/pyc-3-pu3psfrg
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| M1 | M1 | memory branch dropped (`if memory:` -> `if False:`) | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |
| M2 | M2 | memory branch moved after the KILLED branch | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |
| R1 | R1 | no-run-record branch dropped | KILLED | test_no_run_record_row |
| D1 | D1 | duplicate-collected refusal dropped (`len(collected) != 1` -> `not collected`) | KILLED | test_read_record_shapes |

Chunk 25 (05:10:47 to 05:18:36 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-25.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-25 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-25
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-25/tmp_iwg78zs/pyc-base-1e4gpur3
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
E1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-25/tmp_iwg78zs/pyc-0-khxlw9eb
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
RESTORED scripts/mutants.py sha256 932cf0080d75
P1 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-25/tmp_iwg78zs/pyc-1-p4hnu6xd
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
U1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-25/tmp_iwg78zs/pyc-2-h12w0a_f
    FAILED tests.test_mutants::test_o_setup_refusals[plugin_missing]
RESTORED scripts/mutants.py sha256 932cf0080d75
nr1 KILLED | 3 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-25/tmp_iwg78zs/pyc-3-zp85va1t
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| E1 | E1 | `MUTANTS_RECORD` set with setdefault | KILLED | test_m3_inherited_record_env_is_replaced |
| P1 | P1 | hook limited to `call.when == "call"` | KILLED | test_mem_setup_phase, test_mem_teardown_phase, test_plugin_record_path_fixed_at_configure |
| U1 | U1 | PLUGIN existence check dropped | KILLED | test_o_setup_refusals[plugin_missing] |
| nr1 | nr1 | _row_verdict other-call: `_memory_ids(record)` -> `[]` | KILLED | test_mem_row_is_error_not_killed, test_mem_setup_phase, test_mem_teardown_phase |

Chunk 26 (05:10:47 to 05:17:30 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-26.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-26 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-26
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-26/tmpk6ka9dw3/pyc-base-waz8ygo2
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
br1 KILLED | 45 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-26/tmpk6ka9dw3/pyc-0-jwfn_cep
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_base_record_verdict_sides[same]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
br2 KILLED | 45 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-26/tmpk6ka9dw3/pyc-1-49ycdya9
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_base_record_verdict_sides[same]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
br3 KILLED | 7 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-26/tmpk6ka9dw3/pyc-2-tc1v3oxl
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
cc1 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-26/tmpk6ka9dw3/pyc-3-rniekepx
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_below]
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| br1 | br1 | _base_record_verdict other-call: `junit_key(n)` -> `(n, n)` | KILLED | 45 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| br2 | br2 | _base_record_verdict subscript: `record["collected"]` -> `[1:]` | KILLED | 45 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| br3 | br3 | _base_record_verdict binop: `collected - set(base)` -> `set(base) - collected` | KILLED | 7 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| cc1 | cc1 | _cap_problem other-call: `getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA` | KILLED | 5 ids, first test_cap_hard_limit_runs[equal], test_cap_hard_limit_runs[infinity] |

Chunk 27 (05:10:47 to 05:18:01 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-27.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-27 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-27
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-27/tmp3h7efx0n/pyc-base-j1_hjq49
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
rr24 KILLED | 43 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-27/tmp3h7efx0n/pyc-0-gye24r82
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iv]
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_cap_hard_limit_runs[equal]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
    FAILED tests.test_mutants::test_cap_hard_limit_runs[neg2]
    FAILED tests.test_mutants::test_cap_in_child[2048000000]
    FAILED tests.test_mutants::test_cap_in_child[default]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3]
    FAILED tests.test_mutants::test_g3_row_only_adds_ids_is_ids_changed[g3f]
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_no_run_record_row
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_read_record_shapes
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[k]
    FAILED tests.test_mutants::test_row_exit_0_with_failed_is_error[nb]
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_scratch_created[new]
    FAILED tests.test_mutants::test_scratch_created[zzz]
    FAILED tests.test_mutants::test_scratch_existing_dir_used
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
rr25 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-27/tmp3h7efx0n/pyc-1-babvaozz
    FAILED tests.test_mutants::test_read_record_shapes
RESTORED scripts/mutants.py sha256 932cf0080d75
pm05 KILLED | 5 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-27/tmp3h7efx0n/pyc-2-l7rc3w5z
    FAILED tests.test_mutants::test_mem_base
    FAILED tests.test_mutants::test_mem_row_is_error_not_killed
    FAILED tests.test_mutants::test_mem_setup_phase
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
br5 KILLED | 7 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-27/tmp3h7efx0n/pyc-3-lfdtnsxu
    FAILED tests.test_mutants::test_6a_abort_shapes[i]
    FAILED tests.test_mutants::test_6a_abort_shapes[ii]
    FAILED tests.test_mutants::test_6a_abort_shapes[iii]
    FAILED tests.test_mutants::test_base_record_verdict_sides[both]
    FAILED tests.test_mutants::test_base_record_verdict_sides[extra]
    FAILED tests.test_mutants::test_base_record_verdict_sides[missing]
    FAILED tests.test_mutants::test_x_base_ids_differ_from_collection
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| rr24 | rr24 | _read_record augassign: `starts += 1` -> `+= 2` | KILLED | 43 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |
| rr25 | rr25 | _read_record other-call/subscript: `obj["when"]` -> `"call"` | KILLED | test_read_record_shapes |
| pm05 | pm05 | pytest_runtest_makereport other-call: `_write(...)` dropped | KILLED | 5 ids, first test_mem_base, test_mem_row_is_error_not_killed |
| br5 | br5 | _base_record_verdict EXTRA side: `set(base) - collected` -> `collected - set(base)` | KILLED | 7 ids, first test_6a_abort_shapes[i], test_6a_abort_shapes[ii] |

Chunk 28 (05:26:40 to 05:34:26 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-28.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE scripts/mutants.py sha256 932cf0080d7513e011d898efaea9fa935cc9e98a41709ff7f4bbf2c7edb6878b == b21b5cf46356:scripts/mutants.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r/tmpiqaexnz_/pyc-base-rsodt2hc
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
T1 KILLED | 2 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r/tmpiqaexnz_/pyc-0-muw30pu_
    FAILED tests.test_mutants::test_mem_teardown_phase
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
G1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r/tmpiqaexnz_/pyc-1-117yj75k
    FAILED tests.test_mutants::test_plugin_record_path_fixed_at_configure
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
Z1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r/tmpiqaexnz_/pyc-2-zyv7ljsz
    FAILED tests.test_mutants::test_cap_hard_limit_runs[infinity]
RESTORED scripts/mutants.py sha256 932cf0080d75
Z2 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-28r/tmpiqaexnz_/pyc-3-dm7b220n
    FAILED tests.test_mutants::test_o_setup_refusals[cap_hard_zero]
RESTORED scripts/mutants.py sha256 932cf0080d75
ROWS 4
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| T1 | T1 | hook skips `call.when == "teardown"` | KILLED | test_mem_teardown_phase, test_plugin_record_path_fixed_at_configure |
| G1 | G1 | `_write` reads `os.environ["MUTANTS_RECORD"]` again (`open(_PATH,` -> `open(os.environ[...],`) | KILLED | test_plugin_record_path_fixed_at_configure |
| Z1 | Z1 | _cap_problem int-constant: `hard >= 0` -> `hard >= -1` | KILLED | test_cap_hard_limit_runs[infinity] |
| Z2 | Z2 | _cap_problem int-constant: `hard >= 0` -> `hard >= 1` | KILLED | test_o_setup_refusals[cap_hard_zero] |

Chunk 29 (05:18:42 to 05:21:52 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-e826d5i2 python3 scripts/mutants.py --ref b21b5cf --rows /tmp/scratch/i2-140-r3-4d4wunxw/gen/chunk-29.json --paths tests/test_mutants.py --scratch /tmp/scratch/i2-140-r3-4d4wunxw/mut-29 --timeout 300`, mutants exit 0. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-140-r3-4d4wunxw/mut-29
REF b21b5cf = b21b5cf4635669987672f6655548984473fc40bb
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b21b5cf46356:pyproject.toml
FILE scripts/_mutants_rec.py sha256 d647be6d8911e7055eaf5c667d78383cc0417379c43fc2f089966ce083fe5c0c == b21b5cf46356:scripts/_mutants_rec.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b21b5cf46356:tests/conftest.py
FILE tests/test_mutants.py sha256 24c03d785d9326699d3e23bd2acdd3cda135478d9fa43e648d697e6dd1664ee8 == b21b5cf46356:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-29/tmpqbmfrh6f/pyc-base-y28pp85n
BASE exit 0 | 112 ids | b21b5cf46356 | 112 passed, 0 skipped
X1 KILLED | 1 failed of 112 ids | ENV True /tmp/scratch/i2-140-r3-4d4wunxw/mut-29/tmpqbmfrh6f/pyc-0-0kphriz5
    FAILED tests.test_mutants::test_plugin_configure_without_record_env_raises
RESTORED scripts/_mutants_rec.py sha256 d647be6d8911
ROWS 1
mutants exit 0
```

Mutant base: 112 ids at b21b5cf46356
Mutant rows: 1

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| X1 | X1 | plugin configure: `os.environ["MUTANTS_RECORD"]` -> `.get("MUTANTS_RECORD", os.devnull)` | KILLED | test_plugin_configure_without_record_env_raises |

Outcomes (counted from the 29 tables' Outcome cells, `grep -hc "KILLED |"` over the 29 outputs summed = 109): 113 rows, 109 KILLED, 4 SURVIVED, 0 ERROR, 0 IDS CHANGED. Every BASE was `112 ids`.

Round 3 targets (04 round 3 Expected result), as measured:
- `_cap_problem` +11 rows: cp03 (`and` -> `or`) KILLED (71 failed, incl. [infinity], [neg2]); cp04 (drop `hard >= 0`) KILLED by test_cap_hard_limit_runs[infinity], [neg2]; cp05 (`hard > 0`) KILLED by test_o_setup_refusals[cap_hard_zero]; cp06 (`hard < 0`) KILLED by [infinity], [neg2], [cap_hard_below], [cap_hard_zero]; cp08, L3, cp10 KILLED (69, 68, 71 failed: every runner test, inherited limit). V1 KILLED by [memcap0]; cp02 KILLED (77 failed).
- Z1 (`hard >= -1`) KILLED by test_cap_hard_limit_runs[infinity]; Z2 (`hard >= 1`) KILLED by test_o_setup_refusals[cap_hard_zero] (chunk 28 re-run).
- cc1 KILLED by test_cap_hard_limit_runs[equal, infinity, neg2] and test_o_setup_refusals[cap_hard_below, cap_hard_zero].
- X1 KILLED by test_plugin_configure_without_record_env_raises (F10), chunk 29.
- E1 KILLED through the runner (test_m3, chunk 25); T1 and G1 KILLED as in round 2 (chunk 28 re-run).
- No `_cap_problem` key survived; cp07's key no longer exists.

Survivors (4), each a recorded equivalent (04 round 3 check 5):
- rv19, rv25, rv29 (`rc >= 1` on the KILLED, failed-only and exit-1-0-failed lines): the three column-0 `equivalent:` lines below, copied from round 2.
- S3 (`mkdir(exist_ok=True)` -> `parents=True`) SURVIVED. S3 equivalent: the parent is checked in _scratch_problem before _make_scratch runs (04 round 2 R2-C4). For every `--scratch` value, `_scratch_problem` returns `parent does not exist` when the parent is missing, and `main` calls `_make_scratch` only after it returned a path, so `parents=True` never has a parent to make. 03's rule (last component only, parent must exist) holds and is pinned by scratch_noparent.

equivalent: _row_verdict/cmp@+24.1:ge the line is reached only with rc in {0, 1} (timeout and rc not in (0, 1) return first; _run gives None only on timeout), and on {0, 1} rc >= 1 is rc == 1
equivalent: _row_verdict/cmp@+26.1:ge same reason as cmp@+24.1:ge (rc in {0, 1} at this line)
equivalent: _row_verdict/cmp@+28.1:ge same reason as cmp@+24.1:ge (rc in {0, 1} at this line)

NOT LISTED kinds with n > 0 (items 114, 125), as round 2 except `_cap_problem`:
- `_row_verdict` other-call 17: nr1 (`_memory_ids(record)` -> `[]`, KILLED), the only call item 140 added; the other 16 (`_counts`, `set` x6, `sorted` x3, `len` x2, `_ids`, `results.items`, `join`, the f-string calls) are on item 124 lines; none: unchanged lines. subscript 2 (`_counts(results)["error"]`, `base[(c, n)]`), binop 2 (the two set differences), int-constant 5 (`(0, 1)` and the three `1`s of `rc == 1`, which are the cmp rows rv17-rv19, rv23-rv25, rv27-rv29): none: unchanged item 124 lines.
- `_base_record_verdict` other-call 7: br1 (`junit_key(n)` -> `(n, n)`, KILLED); `sorted` x2, `set(base)` x2, `len` x2 not rowed (the `len` texts are pinned by the exact `-1 +0` / `-0 +1` / `-1 +1` of F1, test_x and 6a). subscript 1: br2 (`record["collected"]` -> `[1:]`, KILLED). binop 3: br3 (MISSING side swapped, KILLED) and br5 (EXTRA side swapped, KILLED); the list `+` not rowed (F1's [both] leg pins MISSING before EXTRA in one list).
- `_scratch_problem` other-call 5: `path.exists()`, `path.is_dir()`, `path.parent.is_dir()` are mutated by the key rows sp08-sp12; `Path(arg)` and `.resolve()` not rowed (every fixture passes an absolute, non-symlinked path, so dropping `resolve` would show only on a relative or symlinked `--scratch`).
- `_cap_problem` other-call 2: cc1 (`getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA`, KILLED) and `type(e).__name__` (pinned by the exact texts of cap_unsupported and cap_getrlimit_raises), as round 2. int-constant 2: the new `0` of `hard >= 0` has rows Z1 (`-1`) and Z2 (`1`), both KILLED; the `0` of `cap <= 0` keeps round 2's reason (V1 and cp02 mutate that compare; `cap <= 1` would differ only for `--mem-cap 1`, which no fixture uses).
- `_read_record` other-call 14, subscript 7, augassign 1, int-constant 7: rr24 (augassign `starts += 1` -> `+= 2`, KILLED) and rr25 (`obj["when"]` -> `"call"`, KILLED); the `isinstance`/`all` calls are the key rows rr05-rr09, rr19-rr23; the `1`s are the cmp rows rr12-rr18; `json.loads`, `read_text`, `splitlines`, `collected.append`, `obj.get`, `obj["collected"]`, `obj["memory"]`, `collected[0]` and the initial `0` not rowed (each change makes test_read_record_shapes' good shape differ or crash, not measured).
- `pytest_runtest_makereport` other-call 2: pm05 (`_write(...)` -> `pass`, KILLED); `isinstance` is the key row pm04 (KILLED). Rowed besides: T1 (teardown skipped, KILLED); the plugin's `_write` path G1 (KILLED) and its configure read X1 (KILLED, round 3).

Check block (`conjuncts.py --check`, item 125), run on this 05 with the tables and `equivalent:` lines above in place:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _base_record_verdict --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _scratch_problem --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _cap_problem --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/mutants.py _read_record --check work/140/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/conjuncts.py scripts/_mutants_rec.py pytest_runtest_makereport --check work/140/05-build-report.md; echo "exit $?"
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

Rule text vs fixtures (item 121), the docstring clauses of scripts/mutants.py and scripts/_mutants_rec.py at b21b5cf (04 round 3: c4 widened by c12, new claim c13 per R3-C2; c11 is pinned by F9; the other rows as round 2):
| Clause | Fixture outcomes it speaks about | Result |
|---|---|---|
| c1 "A row's id set must equal BASE's, else IDS CHANGED" | g (-1 +0), g2 (-1 +1), g3 (-0 +1), g3f (-0 +1, 1 failed); a1m KILLED | holds |
| c2 "BASE ids must equal the ids pytest collected in that same run (run record plugin, not stdout), else BASE ERROR" | test_x (-1 +0), 6a (i)-(iii), test_x2 (no collection record), test_base_record_verdict_sides[missing, extra, both] (both sides of the compare); br04, br5, C1 KILLED | holds |
| c3 "A MemoryError in any recorded phase (setup, call, teardown) is ERROR (memory) / BASE ERROR (memory), never KILLED, with one MEMORY line per id" | test_mem_row_is_error_not_killed (call), test_mem_setup_phase (setup), test_mem_teardown_phase (teardown, through the runner), test_plugin_record_path_fixed_at_configure (teardown, in the plugin), test_mem_base (BASE); T1, P1 KILLED | holds |
| c4 "--mem-cap: RLIMIT_AS bytes per pytest child, default 3072000000, > 0, not above the inherited hard limit (equal is allowed; ...)" | test_cap_in_child[default, 2048000000], memcap0, memcap_neg, cap_hard_below, cap_hard_zero, test_cap_hard_limit_runs[equal, infinity, neg2] (each asserting `asked == [RLIMIT_AS]`); cc1, L1, L2, L3, V1, cp02-cp06, cp08, cp10 KILLED | holds |
| c12 (round 3) "a negative hard limit, which is RLIM_INFINITY or a limit of 2**63 or more read by Python 3.11, counts as unlimited" | test_cap_hard_limit_runs[infinity] (-1) and [neg2] (-2) run; cap_hard_zero (0) and cap_hard_below (cap-1) are refused; [equal] runs; Check 2(a): [neg2] fails on round 2's mutants.py; Check 2(b): python3.11 under prlimit 2**64-2 reads -2 and gets None; cp04, cp06, Z1, Z2 KILLED | holds |
| c4a "Each pytest child starts through an exec launcher that sets the limit and then execs pytest" | test_r_source_pins (`cmd[1:3] == ["-c", mutants.LAUNCHER]`), test_cap_in_child; L1 KILLED | holds |
| c4c "There is no 'no cap' value; an unreadable limit is SETUP: memory cap not supported (<Error>)" | cap_unsupported (`ModuleNotFoundError`), cap_getrlimit_raises (`OSError`) | holds |
| c5 "--scratch is created if missing (last component only, its parent must exist), never inside the repo; SCRATCH created first" | test_scratch_created[new, zzz], test_scratch_existing_dir_used (existing dir: used, no SCRATCH line), scratch_noparent, scratch_in_missing, scratch_in, scratch_root, scratch_file; sp02, sp05, sp10 KILLED | holds (S3 equivalent, above) |
| c6 "exit 1 also for ERROR (memory) and ERROR (no run record)" | mem_row, mem_setup_phase, mem_teardown_phase, no_run_record_row: exit 1 each | holds |
| c7 "exit 2 also for the --mem-cap and memory cap texts, BASE ERROR (memory), the two collection texts" | memcap0, memcap_neg, cap_*, mem_base, test_x, test_x2, 6a (i)-(iii): exit 2 each | holds |
| c8 "the plugin is copied from scripts/_mutants_rec.py ...; a missing file is a SETUP line" | plugin_missing; every runner case loads the copy; U1 KILLED | holds |
| c9 "--scratch is created only after every SETUP check passes" | scratch_badref (bad ref, `<tmp>/new` absent), scratch_in_missing; S4 KILLED | holds |
| c10 "MUTANTS_RECORD (always assigned, never inherited)" | test_m3 under the autouse `_no_inherited_record` fixture; E1 KILLED through the runner (chunk 25) | holds |
| c11 (plugin docstring) "writes JSON lines to the file $MUTANTS_RECORD names when pytest_configure runs (read once, so a test that changes the variable cannot move or break the record)" | test_plugin_record_path_fixed_at_configure (delenv after configure, a second path set before makereport: record complete in A, B absent); G1 KILLED | holds |
| c13 (round 3, 04 R3-C2 claim, not docstring text) "a missing MUTANTS_RECORD at configure raises KeyError and writes nothing"; the runner always assigns the variable (c10), so this path is reached only when the plugin is loaded outside the runner; no runner verdict is claimed for it | test_plugin_configure_without_record_env_raises (F10: `pytest.raises(KeyError)`, `_PATH is None`, tmp_path empty); X1 KILLED | holds |

Full suite (04 round 3 check 7), from the repo root at the build commit b21b5cf (05:35:25 to 05:40:35 UTC, run alone, after mutant chunk 28 finished). Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 -m pytest -q`; tail of the output (the dot lines above carry one `s` and one `F`):
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1749 passed, 1 skipped in 309.15s (0:05:09)
```
Suite: 1 failed, 1749 passed, 1 skipped in 309.15s (0:05:09)

The one failure is `test_repo_pipeline_has_no_skipped_items` (item 071, RI-018). Its failing lines are `I3 FAIL: 122, 140` (122 parked by the person; 140 is this item, sent back by I3 round 2 and waiting for round 3's 06), `LOOP LIMIT: 122` (another item) and `INCOMPLETE: 140 (05 has no 'Suite:' line (item 082))` (this 05 at the build commit had round 2's `Suite:` line in a fence and this round's not yet written; the line above adds it). None is a defect of this build. 1749 passed = round 2's 1746 + 3, as 04 expects.

File listing after the build commit b21b5cf (items 118/123/128), run from work/ (the `:/` magic selects from the root), before the 05 commit and the log line: no path outside work/ and logs/ is changed now; this round's changed paths are the two listed in the build part (`2`, committed in b21b5cf), so the log field is `2 files changed`. No listed path is from another item.
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```

Pipeline check (04 round 3 check 9), after this section and before my `--log` line:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-140-r3-4d4wunxw/pyc-2jnan_4m python3 scripts/check_pipeline.py; echo "exit $?"
140: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
I3 FAIL: 122, 140
INCOMPLETE: 140 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1749 passed, 1 skipped in 309.15s (0:05:09)' vs '1 failed, 1746 passed, 1 skipped in 288.62s (0:04:48)')
exit 1
```
(Lines for 140 and the summary lines that name it, plus UNTRACKED CHANGE / UNCOMMITTED STEP / STASH, grepped from the whole output.) `I3 FAIL: 140` stays until I3 writes a PASS round (item 071). The INCOMPLETE entry is the round 3 `Suite:` line waiting for this round's I2 log line, written next by `--log`; it clears then.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat dac02f1 7a8f58d` lists scripts/_mutants_rec.py, scripts/mutants.py, tests/test_mutants.py, work/140/05-build-report.md; no TRIGGER file).
Round 2: not required (`git diff --stat 7a8f58d bf3e3bf -- ccbot config scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py` lists scripts/_mutants_rec.py, scripts/mutants.py, tests/test_mutants.py; no TRIGGER file or TRIGGER_DIRS path).
Round 3: not required (`git diff --stat bf3e3bf b21b5cf -- ccbot config scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py` lists scripts/mutants.py and tests/test_mutants.py only, 2 files; no TRIGGER file or TRIGGER_DIRS path; 04 round 3 check 8: 6a/6b/numpy not re-run).

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

1. `cap_unsupported` text. 04 (C5, Tests step 4) expects `SETUP: memory cap not supported (ImportError)`. With `sys.modules["resource"] = None`, `import resource` raises `ModuleNotFoundError` (an ImportError subclass), and the code prints `type(e).__name__` as 03's `<ErrorClass>`; measured `SETUP: memory cap not supported (ModuleNotFoundError)` (the first test run, 1 failed). Pinned as measured; the code is as planned. A real missing module also raises ModuleNotFoundError.
2. `_read_record` refuses three shapes 04 does not list, failing closed: a JSON object of no known kind (no `start`/`collected`/`memory` key), a `memory` entry whose node id is not a str, and one whose `when` is not a str (a non-str id would crash `junit_key` later). test_read_record_shapes therefore has 13 files (12 give None, `good` gives the dict) instead of 10. Their rows rr04-rr09 are KILLED.
3. `_run_all` guards the plugin copy: an OSError gives `SETUP: run record plugin <path> cannot be copied (<Error>)`, exit 2. 04 names only the existence check in `main`; without the guard a copy failure would be a traceback (exit 1, read as a row ERROR). No fixture reaches it (the file is checked in `main` just before); a silent branch, named here.
4. `_memory_ids(record)` is a small helper 04 does not name; it holds the one memory-id conversion used by `_row_verdict` and the BASE branch.
5. test_mem_setup_phase mutates fixture fx's `    return 3` in tests/test_mod.py (04: "row `return 3` changed to `raise MemoryError` (fixture fx)"); the line is as 04 states.
6. The 6a, numpy and 6b runner outputs are pasted whole with a line prefix (`6a: `, `np: `, `6b: `), because check_pipeline pairs every fenced `BASE exit 0 | ...` and `ROWS <n>` line with a `Mutant base:` / `Mutant rows:` marker (items 122/124) and `Mutant rows: 0` is not an allowed value.
7. Mutants ran as 27 runs of at most 4 rows (the environment kills commands over about 10 minutes; 4 rows plus BASE took 6-7 minutes), each with its own marker pair and table.
8. Measured against 03/04 expectations (item 119): S3 is not KILLED (equivalent under 04 C4's order, above); E1 is `ERROR (no run record)` through the runner, not KILLED (its killer test_m3 fails in the direct probe). Both go to I1/R3 to decide; I changed no code or test for them.
9. Findings for I1 (gaps on 140 lines, not fixed, no test added beyond 04): br04 (no EXTRA-id fixture), sp10 (no existing-`--scratch` fixture), sp02/sp05 (no `--scratch` = repo root, no sibling after `repo`), rr20 (no non-list `collected` shape), cc1 (getrlimit fakes ignore the resource), c3 teardown phase and c4b (uncapped env/module children) silent.
10. One command ran without the pyc variables at 23:56 (`python3 -m py_compile scripts/mutants.py`, wrote and I deleted `scripts/__pycache__/mutants.cpython-313.pyc`, before any test); one more in the E1 probe (`python3 -I -c` text edit), and one `python3 -I -` that pasted the check block into this file (standard library only). A new pyc dir was made after each: `pyc-tb1ri4_q` after the probe, `pyc-_5hwo88a` after the paste, used for every later command (`True /tmp/scratch/i2-140-r1-_6f5tkuq/pyc-_5hwo88a`, pasted under the check block).

No other deviation: C1-C7 are built as written; `ulimit` was not used anywhere.

Round 2 (I2, 2026-12-09), against 04 round 2:
11. No expected text was changed to fit a measurement: every F1-F9 expectation passed at the unmutated build as 04 wrote it (Check 3), including F8 leg k at exit 0 (pytest 9.1.1).
12. `_mutants_rec.py`: 04 R2-C2 names "a module global `_PATH`" without a start value; I wrote `_PATH = None` at module level so the `global` has a definition. A `_write` before `pytest_configure` is then `open(None)`, a TypeError, which fails closed (C2); no value is defaulted.
13. Two new test lines were wrapped to stay under 120 columns (the `test_o_setup_refusals` case list and one F6 expected line); content as 04.
14. The clause table labels the launcher sentence that remains after c4b's removal as c4a, so it has its own row (pinned by test_r_source_pins and test_cap_in_child, as R2-C3 says).
15. Mutants ran as 28 runs of at most 4 rows, three at a time; chunk 28 (3 rows) ran next to the full suite. Every run's BASE and `mutants exit 0` are pasted.
16. 6a, numpy and 6b were not re-run (04 round 2 check 7).
17. One `python3 -` heredoc (the c4b docstring edit, pathlib only) ran before I exported the pyc variables; it imports no repo module, and `find scripts tests -name '*.pyc' -newer <stamp>` printed nothing (Check 2).
No finding for I1: br04, br5, sp02, sp05, sp10, rr20, cc1, rv16, rv18, rv22, rv24, E1, T1 and G1 are KILLED; the only survivors are the five equivalents 04 round 2 names.

Round 3 (I2, 2026-12-09), against 04 round 3:
18. No expected text was changed to fit a measurement: `[neg2]`, `cap_hard_zero` and F10 passed at the build as 04 wrote them (Check 4), and the `_cap_problem` keys equal 04's expected block.
19. Container restart during mutant chunk 28 (see `### Round 3 mutants, suite and checks`). Chunk 28 was re-run whole under a new pyc dir (`pyc-2jnan_4m`) and a new `--scratch` (`mut-28r`); the cut-off output is pasted with a `cut: ` prefix and no table row uses it. The runner's left-over worktree was removed with `git worktree remove --force` and `git worktree prune`; the main checkout stayed clean (status printed nothing before and after).
20. Mutants ran as 29 runs of at most 4 rows (113 rows); the full suite ran alone after chunk 28.
21. Check 2(b) prints `RLIM_INFINITY` as a third value next to I3's two, to show it is -1 on both interpreters; the command is otherwise I3's form with the worktree's scripts/ on sys.path.
No finding for I1: every `_cap_problem` key row, Z1, Z2, X1 and cc1 is KILLED at b21b5cf; the only survivors are rv19, rv25, rv29 and S3, the four equivalents 04 round 3 names.

## Recurring issues checked
I read logs/recurring-issues.md first and checked this build against each open or ESCALATED entry:
- RI-001 (ESCALATED): the one limit rule (the default cap) now has two more measured counts: full-suite BASE 1 of 1 (`BASE exit 0 | 1736 ids`, 4 cores, Check 5) and the numpy BASE 1 of 1 (Check 4), dated 2026-12-09; no "always" in the docstring (it states the default and how it was measured in the constant's comment).
- RI-014 (OPEN): every new case builds its own fixture repo (`_fixture`), and the 6a/E1 measurements use fresh repos or a detached worktree; no command depends on clone depth.
- RI-016 (OPEN): the four 140 near misses are closed by tests (a1m KILLED; C1 KILLED by 6a and test_x; S1/S2/S4 KILLED; M1/M2 KILLED, mem rows ERROR (memory), never KILLED). Mutants ran only through scripts/mutants.py at the build sha, with each run's whole output pasted.
- RI-017 (OPEN): this file has no HTML comment.
Also applied: RI-002 (no value defaulted: each missing record, rlimit or plugin blocks with a named text; the plugin never catches an exception), RI-008 (py_compile 3.11; no `parent_mode`; `resource` imported in a function), RI-009 (every scratch path made by mkdtemp under /tmp/scratch; worktrees `git worktree add --detach` inside it and removed; no `git stash`), RI-012 (no pytest text parsed), RI-015 (pyc guard on every run, `True <dir>` pasted; `find` printed no new pyc), RI-018 (6b deselect only for the named known failure).

RI-016: guardrail built (140: g3/g3f, run record collection compare, MemoryError verdict, `--mem-cap` launcher, `--scratch` creation); a1m, C1, S1/S2/S4, M1/M2, L1-L3 KILLED; open gaps br04, sp10, sp02/sp05, rr20, cc1 named for I1; A1 decides.

Round 2 (I2, 2026-12-09). I re-read logs/recurring-issues.md before building and checked this round against each OPEN or ESCALATED entry:
- RI-001 (ESCALATED): no new filter or limit rule; the default cap's dated counts are unchanged (03 8 of 8, full-suite BASE 1 of 1, numpy BASE 1 of 1). Every round 2 expected count (109 ids, 1746 passed, 83 keys, 111 rows) is a measured number pasted above.
- RI-014 (OPEN): every new runner case builds its own fixture repo (`_fixture`); F1 and F9 are unit tests; no command depends on clone depth.
- RI-016 (OPEN): every 140-line survivor I3 named is now KILLED through scripts/mutants.py at the build sha bf3e3bf (br04, sp02, sp05, sp10, rr20, cc1, T1), E1 is KILLED through the runner, and the false-kill path on rv16/rv18/rv22/rv24 is pinned by F8. Mutants ran only through scripts/mutants.py, 28 runs, each BASE `109 ids` and pasted whole.
- RI-017 (OPEN): this round adds no HTML comment to this file.
Also checked (GUARDED): RI-002 (F8: a forced exit 0 with a failed id is ERROR, never KILLED; F9: the record path is read once and a missing variable still crashes; `_PATH = None` is not a numeric default), RI-006 (every `Mutant base:` / `Mutant rows:` copied from the runner's BASE and ROWS lines by mktable.py; totals from grep), RI-007 (code committed with its 05, bf3e3bf), RI-008 (py_compile 3.11 exit 0; F9 uses `exec(compile())`, no import), RI-009 (all paths under my mkdtemp dir `/tmp/scratch/i2-140-r2-44ankbbm`; the runner's worktrees live in its TemporaryDirectory under `--scratch`; no `git stash`; round 1's scratch dir was only read, to copy gen_rows.py and mktable.py into mine), RI-012 (no text matching added), RI-015 (both pyc variables on every run; `True <dir>` pasted; `find` printed no pyc), RI-018 (the suite's only failure is the known test_repo_pipeline_has_no_skipped_items, with `I3 FAIL: 122, 140` / `LOOP LIMIT: 122` / this item's in-progress INCOMPLETE line).

RI-016: guardrail built (140 round 2: every key on 140's lines KILLED or column-0 equivalent at bf3e3bf; E1, T1, G1 KILLED through the runner); A1 decides.

Round 3 (I2, 2026-12-09, resumed after a container restart). I re-read logs/recurring-issues.md and checked this round against each OPEN or ESCALATED entry (RI-001, RI-014, RI-016, RI-017):
- RI-001 (ESCALATED): no new filter or limit rule; the default cap and its dated counts are unchanged. Every round 3 count (112 ids, 1749 passed, 82 keys, 113 rows, 109 KILLED) is a measured number pasted above. The withdrawn "a real getrlimit returns -1 or a non-negative int" claim is not used; its edge inputs -2, -1, 0, cap-1 and cap are each a fixture.
- RI-014 (OPEN): `[neg2]` and `cap_hard_zero` use the existing fixture repo (`_fixture`); F10 is a unit test with no git. No command depends on clone depth.
- RI-016 (OPEN): all 113 rows re-ran through scripts/mutants.py at b21b5cf (FILE lines `== b21b5cf46356` in every run, 29 BASE lines `112 ids`); none carried from bf3e3bf. cp07 is gone with its key; X1 (I3's probe) is KILLED by F10. The cut-off chunk 28 was re-run whole, not merged with its partial output.
- RI-017 (OPEN): this round adds no HTML comment to this file.
Also checked (GUARDED): RI-002 (a negative hard limit is not missing data turned into a value; an unreadable limit is still `memory cap not supported`; the claim now reads as 04 R3-C2: a missing MUTANTS_RECORD at configure raises KeyError and writes nothing (F10, c13); the runner always assigns it (c10, E1 KILLED), so no runner verdict is claimed for that path; c11 is pinned by F9), RI-006 (every `Mutant base:` / `Mutant rows:` copied from BASE/ROWS by mktable3.py; totals from grep), RI-007 (code committed with its 05 build part, b21b5cf; this part committed by commit_step), RI-008 (py_compile 3.11 exit 0; Check 2(b) on python3.11), RI-009 (every path under my mkdtemp dir `/tmp/scratch/i2-140-r3-4d4wunxw`, the same I2 round 3 dir; check 2 worktree via `git worktree add --detach` inside it and removed; no `git stash`), RI-012 (no text matching added), RI-015 (both pyc variables on every run; `True <dir>` pasted for both pyc dirs), RI-018 (the suite's only failure is the known test_repo_pipeline_has_no_skipped_items with `I3 FAIL: 122, 140` / `LOOP LIMIT: 122` / this item's in-progress INCOMPLETE line).

RI-016: guardrail built (140 round 3: every key on 140's lines KILLED or column-0 equivalent at b21b5cf; `_cap_problem` +11 keys, Z1, Z2, X1, cc1 KILLED; cp07 retired); A1 decides.
