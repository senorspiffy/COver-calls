# 05 Build report - 140
Scratch dir: /tmp/scratch/i2-140-r1-_6f5tkuq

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

## Connectivity check
- [x] every new function/rule is used: `_cap_problem`, `_scratch_problem`, `_make_scratch` are called in `main`; `_read_record` after every pytest run in `_run_all` (BASE and each row); `_memory_ids` in `_run_all` (BASE) and `_row_verdict`; `_base_record_verdict` in `_run_all` after `_base_verdict`; `DEFAULT_MEM_CAP` is the `--mem-cap` default; `PLUGIN` is checked in `main` and copied in `_run_all`; `LAUNCHER` is in `pytest_cmd`; the plugin file is loaded by every pytest child (`-p _mutants_rec`); `RESERVED`'s two new words are refused by `_load_rows`. Each is pinned by a named test (Test output).
- [x] every input has a source, every output has a consumer: inputs are `--mem-cap` (argparse, documented default), the inherited RLIMIT_AS (`resource.getrlimit`), `--scratch`, the plugin file and the record file each run writes; outputs are SETUP lines, `SCRATCH created`, `BASE ERROR (...)` with MISSING/EXTRA/MEMORY lines, row verdicts with MEMORY lines and the exit code, read by I2/I3/A1 and check_pipeline's BASE/ROWS parsers (`test_s_contract_with_check_pipeline` still passes).
- [x] every branch ends in a defined result: cap <= 0, import/getrlimit failure, hard limit below the cap, plugin missing, scratch inside repo / not a dir / parent missing / mkdir OSError, plugin copy OSError: each a SETUP line, exit 2, nothing created. BASE: timeout, memory, rc, no junit, counts, no record, ids differ: each a BASE ERROR line, exit 2. Row: timeout, memory, rc, no junit, no record, errors, IDS CHANGED, KILLED, failed-only-not-passed, exit 1 with 0 failed, SURVIVED, exit 0 with failed: each a verdict.
- [x] no leftover TODOs or unused files: `git diff -U0 HEAD -- scripts/mutants.py tests/test_mutants.py | grep -nE "^\+.*(: (float|int) = [0-9]|TODO|FIXME)"` printed nothing (exit 1); `grep -nE "TODO|FIXME|: (float|int) = [0-9]" scripts/_mutants_rec.py` printed nothing (exit 1).
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/ config/` printed nothing, so 0 new or changed hits there. The same grep on the three changed files prints one line, `scripts/_mutants_rec.py:30` (`call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)`): a phase with no exception has nothing to record, so no value is defaulted; an unwritable record raises (C2) and the run is an ERROR. No dataclass field. New `<`/`<=` tests: `cap <= 0` (argparse `type=int`, never NaN) and `hard < cap` (getrlimit ints); no float input reaches either.
- Missing inputs (04 Guardrail tests): BASE record -> `test_x2_no_collection_record`; row record -> `test_no_run_record_row`; record shapes -> `test_read_record_shapes`; getrlimit unavailable -> `cap_unsupported`, `cap_getrlimit_raises`; flag absent -> `test_cap_in_child[default]`; scratch parent -> `scratch_noparent`; plugin file -> `plugin_missing`; inherited record env -> `test_m3_inherited_record_env_is_replaced`. None is read as a pass.

## Test output (pasted, not summarized)
Build part written before the build commit; the measurements, mutants, full suite and log line follow the build commit (items 053/124).
