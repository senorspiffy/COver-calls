# 04 Build plan - 140
Fit verdict: FIT WITH CHANGES

Fit check. Account fit: no trading path is touched. This item changes the mutant runner only (scripts/), with nothing under ccbot/ or config/, so the ~$3k account, the strategy rules (001) and the missing-data policy for ticker inputs are unaffected. Code fit: 03 builds on scripts/mutants.py as it is today (read 2026-12-08: L136-168 child env and pytest_cmd, L214-256 verdicts, L306-314 scratch, L383-398 BASE). It conflicts with no built code. Item 141 (same run) edits mutants.py after 140. 141 owns the import block (L39-43) and `sys.dont_write_bytecode`; this plan does not touch those lines (the `resource` import goes inside a function, C5 below). 141 rebases on 140's commit (03 Decision 7). No rule the person follows (001: slack, tolerance, cap) changes, and no agent or template text names `ulimit` or a `--scratch` mkdir (Grep over .claude/, templates/, scripts/ on 2026-12-08: only mutants.py L4, L21, L290), so no rule text needs a matching edit.

The changes below (C1-C7) keep 03's decisions and tighten them. No 03 decision is reversed.
- C1. The run record plugin is a real tracked file, `scripts/_mutants_rec.py`, that the runner copies into `<tmp>/plugin/`. It is not a source string written at run time. Why: tests/test_safety.py L55/L96 and test_every_py_compiles_on_oldest_python then cover it (RI-008), and scripts/conjuncts.py can walk its hook (Compound checks). The runner never imports the file, so no pyc is written under scripts/ (141's Done line). A missing plugin file gives `SETUP: run record plugin <path> not found`.
- C2. The memory hook is a plain `@pytest.hookimpl(tryfirst=True) def pytest_runtest_makereport(item, call)` that returns None. It is not a wrapper. `pytest_runtest_makereport` is firstresult, so returning None lets the builtin impl still make the report, and tryfirst guarantees the hook runs before that impl. The plugin never catches an exception. A failed record write (for example a second MemoryError while writing) then becomes a pytest INTERNALERROR (exit 3) or a crash, which gives `ERROR (pytest exit N)` / `ERROR (no junit result)`. That outcome is never KILLED. Every write opens the file in append mode and closes it (`with open(..., "a", encoding="utf-8")`), so a later kill loses no buffered line.
- C3. `MUTANTS_RECORD` is always assigned for each pytest child, never `setdefault`. PYTHONPATH gets the plugin dir prepended. Why: step 8 runs tests/test_mutants.py under the runner, so the inner runners inherit the outer child's MUTANTS_RECORD and PYTHONPATH. `_read_record` returns None on more than one `start` or more than one `collected` entry, so a record shared by two sessions fails closed. New test and mutant E1.
- C4. `--scratch` keeps 03's checks and order (resolve, inside-repo, not-a-dir, parent missing). The `mkdir` itself moves after the `--ref` and probed-file checks, just before the TemporaryDirectory, so a run that ends in any `SETUP:` line creates nothing. `SCRATCH created <path>` is still the first line of a run that gets past setup. New case `scratch_badref`, mutant S4.
- C5. The cap is checked in a top-level `_cap_problem(cap)`, with `import resource` inside it in a try. A failed import gives `SETUP: memory cap not supported (ImportError)` and getrlimit raising gives `SETUP: memory cap not supported (OSError)`. These are the 03 Missing inputs row. Tests make the import fail with `monkeypatch.setitem(sys.modules, "resource", None)`.
- C6. A deterministic test pins the collection compare. Fixture conftest: `@pytest.hookimpl(tryfirst=True) def pytest_runtest_protocol(item, nextitem): return True if item.name == "test_g" else None`. test_g is collected but never reported: BASE junit has 5 ids, `_base_verdict` is ok, and only the compare catches it. This kills C1 by a fixed test instead of only by a 6a measurement, and it is the "hook abort unseen" shape the request names. The 03 step 6a gate stays unchanged.
- C7. Step 6b (full-suite BASE) gets two inputs it lacked. `--timeout` is set to 3x the step 9 suite time, rounded up and stated in 05; the 600 s default is not used, because a timeout there would be a false stop. `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items` is added only if that same id fails in step 9's full suite at the same sha (the RI-018 / item 146 BASELINE_EXCLUDE entry). Before 6b, I2 runs a numpy-importing BASE, `--paths tests/test_data.py`, under the default cap and pastes it with `nproc` (information; see Extra research 1).

## Extra research (with sources)
1. Address-space cost of threads. man pthread_create(3): "if the RLIMIT_STACK soft resource limit at the time the program started has any value other than "unlimited", then it determines the default stack size of new threads", and a thread that cannot be made fails with "EAGAIN Insufficient resources to create another thread." (https://man7.org/linux/man-pages/man3/pthread_create.3.html). Each thread reserves its full stack as address space, and RLIMIT_AS caps address space (setrlimit(2), 03 row Y2). A library that starts one thread per core at import (OpenBLAS under numpy) can therefore hit a 3,072,000,000 B cap on a many-core host before any test allocates much. Ten test files import numpy or pandas (Grep `^import (numpy|pandas|scipy)` over tests/, ccbot/, scripts/, 2026-12-08; the result stopped at 10). All 8 measured BASE runs at the default cap (03 step 4 Feasibility) used tests/test_md_comments.py and tests/test_probe_guardrails.py. Neither is in that list. A related thread-start failure, with threads limited by the RLIMIT_NPROC limit rather than RLIMIT_AS, is in https://github.com/numpy/numpy/issues/14474 ("OpenBLAS blas_thread_init: pthread_create failed ... Resource temporarily unavailable"; workaround `OPENBLAS_NUM_THREADS=1`). The plan does not set OPENBLAS_NUM_THREADS: that would change the tested env and needs its own item. It adds the C7 numpy BASE so a cap failure shows up as a measured line. 6b still decides.
2. Hook ordering. pytest "Writing hook functions": in a firstresult hook, "the hook call only executes until the first of N registered functions returns a non-None result. The remaining hook functions will not be called in this case." `tryfirst`/`trylast` move an impl before or after the others (https://docs.pytest.org/en/stable/how-to/writing_hook_functions.html). This is the basis for C2 (tryfirst plus return None, so the builtin report is still made) and for C6 (a tryfirst protocol impl returning True stops the builtin run for one item).
3. Exec launcher and timeout. `os.execv` replaces the launcher process image in place, keeping the same pid, and rlimits are "preserved across execve(2)" (03 row Y2). The `subprocess.run(timeout=...)` kill (03 row Y7) therefore reaches pytest itself. The existing timeout tests (n, n2) pin this under the launcher with no change to their expected lines.
4. Nested caps (from 03 Decision 5 arithmetic). In step 8 the outer pytest child already runs under RLIMIT_AS = (3,072,000,000, 3,072,000,000). Inner runners read that as their inherited hard limit. Equal is allowed, so they run, and their children are capped again at the same value. Consequence: under step 8, test_cap's default case passes even with the launcher removed, because the cap is inherited. Only the `--mem-cap 2048000000` case kills L1. Both cases stay. 05 names the 2048000000 case as L1's killer.

## Files to create/change
1. `scripts/_mutants_rec.py` (new, about 30 lines). Docstring: "Run record plugin for scripts/mutants.py (item 140). Loaded only as `-p _mutants_rec` from a copy in the runner's temp dir; writes JSON lines to $MUTANTS_RECORD; never catches an exception." Contents: `import json, os, pytest`; `_write(obj)` opens `os.environ["MUTANTS_RECORD"]` with `"a", encoding="utf-8"` and writes `json.dumps(obj) + "\n"`; `pytest_configure(config)` writes `{"start": true}`; `pytest_collection_finish(session)` writes `{"collected": [i.nodeid for i in session.items]}`; `@pytest.hookimpl(tryfirst=True) pytest_runtest_makereport(item, call)` writes `{"memory": item.nodeid, "when": call.when}` when `call.excinfo is not None and isinstance(call.excinfo.value, MemoryError)`, and returns None. Python 3.10 syntax.
2. `scripts/mutants.py` (change; lines L39-43 untouched):
   - Constants: `DEFAULT_MEM_CAP = 3072000000`; `PLUGIN = Path(__file__).resolve().with_name("_mutants_rec.py")`; `LAUNCHER = "import os, resource, sys\nc = int(sys.argv[1])\nresource.setrlimit(resource.RLIMIT_AS, (c, c))\nos.execv(sys.argv[2], sys.argv[2:])\n"`. `RESERVED` gains `"SCRATCH"` and `"MEMORY"` (a row id `MEMORY` would start a line like the new MEMORY lines). This is a small addition to 03 step 2, which named SCRATCH only.
   - `pytest_cmd(wt, junit, paths, k, deselects, cap)` returns `[sys.executable, "-c", LAUNCHER, str(cap), sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-p", "_mutants_rec", "-rfE", f"--rootdir={wt}", f"--junit-xml={junit}", *paths, *k, *deselects]`, with no `-I` (RI-015). Both call sites pass `args.mem_cap`.
   - `_child_env(prefix, plugin_dir=None, record=None)`: as today; when plugin_dir is given, it sets `PYTHONPATH = plugin_dir + (os.pathsep + old if old else "")` and assigns `MUTANTS_RECORD = record` (C3). The env-line check runs with the same dict the pytest child gets. The module check keeps the plain env.
   - `_scratch_problem(arg, repo)` returns `(path, None)` or `(None, text)` in 03 Decision 6 order. `_make_scratch(path, arg)` returns `(created: bool, None)` or `(None, text)`: `mkdir(exist_ok=True)`, no parents and no parent_mode, and OSError gives `scratch <arg> cannot be created (<ErrorClass>)`.
   - `_cap_problem(cap)` returns None or a text: `--mem-cap <v> is not a positive byte count` when cap <= 0; `memory cap not supported (<ErrorClass>)` on import or getrlimit failure; `--mem-cap <cap> is above the inherited hard limit <hard>` when `hard != resource.RLIM_INFINITY and hard < cap`.
   - `_read_record(path)` returns None (missing, unreadable, any non-JSON or non-dict line, start count != 1, collected count != 1, collected not a list of str) or `{"collected": [...], "memory": [(nodeid, when), ...]}`.
   - `_base_record_verdict(record, base)` returns `(why, extra_lines)` or `(None, [])` after `_base_verdict` is ok. The order is: record None gives `no collection record`; then `{junit_key(n) for n in collected}` is compared with `set(base)`, where missing = collected minus junit and extra = junit minus collected, giving `ids differ from collection: -m +n` with `MISSING`/`EXTRA` lines.
   - `_row_verdict(rc, timed_out, results, base, timeout, record)`: 03 step 5 order. That is timeout, then memory (record not None and memory non-empty gives `ERROR (memory)`), then rc not in (0, 1), then no junit, then record None (`ERROR (no run record)`), then errors, IDS CHANGED and the kill logic as today. It returns a 5th value, the MEMORY ids as junit ids.
   - `main`: `--mem-cap` (`type=int`, default DEFAULT_MEM_CAP, help "RLIMIT_AS address space in bytes, not RAM, per pytest child"). Order: git, paths, rows, `_cap_problem`, PLUGIN exists, `_scratch_problem`, ref, probed files, `_make_scratch` (prints `SCRATCH created <resolved>` when made), TemporaryDirectory.
   - `_run_all`: copies PLUGIN to `tmp/"plugin"/"_mutants_rec.py"`, then makes a fresh `tmp/"rec-base.jsonl"` / `tmp/f"rec-{i}.jsonl"` per run. BASE order: timeout, then memory (`BASE ERROR (memory)` plus `    MEMORY <id>` lines; the MEMORY lines are an I1 addition to 03 Decision 3, same form as rows), then `_base_verdict`, then `_base_record_verdict`. Rows print `    MEMORY <id>` after the verdict line, as 03 step 5 says.
   - Docstring and usage per 03 step 7, plus: "--scratch is created only after every SETUP check passes" and "the plugin is copied from scripts/_mutants_rec.py".
3. `tests/test_mutants.py` (change): the tests listed below. `RESERVED_IDS` gains SCRATCH and MEMORY. `test_r_source_pins` is updated to the new exact command, and asserts `"-I" not in cmd` and `cmd[1:3] == ["-c", mutants.LAUNCHER]`.

Not changed: ccbot/, config/, templates/, .claude/, scripts/check_pipeline.py, scripts/probe_guardrails.py.

## Tests and checks
All runner cases build their own fixture repo (the existing `_fixture`) and assert exact lines and the exit code.
- Step 1: `test_g3_row_only_adds_ids_is_ids_changed[g3, g3f]` with the lines and exit 1 exactly as 03 step 1.
- Step 2 / C4: `test_o_setup_refusals` drops `scratch_nodir` and adds `scratch_file`, `scratch_noparent` (asserts `<tmp>/nope` absent), `scratch_in_missing` (asserts `<root>/newsub` absent) and `scratch_badref` (`--scratch <tmp>/new --ref nosuchref`, giving only `SETUP: ref nosuchref not found` with `<tmp>/new` absent). `test_scratch_created`: first line `SCRATCH created <resolved>`, then the k1 lines, exit 0, dir exists and is empty. `test_o_reserved_ids_refused[SCRATCH, MEMORY]` through the tuple.
- Step 3 / C6: `test_x_base_ids_differ_from_collection`: the conftest from C6, expecting head (with tests/conftest.py) + SELECT + ENV + `BASE ERROR (ids differ from collection: -1 +0)` + `MISSING tests.test_mod::test_g`, exit 2. `test_x2_no_collection_record`: `_read_record` monkeypatched to None on the 1st call, expecting `BASE ERROR (no collection record)`, exit 2. `test_read_record_shapes`: a unit test over 10 files (missing, empty, bad JSON line, list line, 0 starts, 2 starts, 0 collected, 2 collected, collected `[1]`, good with 2 memory entries) giving None 9 times and the dict once. Every existing BASE-ok case prints the same lines as today.
- Step 3 / C3: `test_m3_inherited_record_env_is_replaced`: monkeypatch.setenv `MUTANTS_RECORD=<tmp>/outer.jsonl` and `PYTHONPATH=<tmp>/elsewhere`. Expect the k1 + s1 lines of test_a, exit 0, with `<tmp>/outer.jsonl` not created.
- Step 4 / C5: `test_cap_in_child[default, 2048000000]`: fixture file `tests/test_cap.py` (`import resource` / `def test_cap(): assert resource.getrlimit(resource.RLIMIT_AS) == (<n>, <n>)`) run as BASE, expecting `BASE exit 0 | 1 ids | ...`. Setup cases in `test_o_setup_refusals`: `memcap0`, `memcap_neg`, `cap_unsupported` (sys.modules resource None), `cap_getrlimit_raises` (OSError), `cap_hard_below` (getrlimit gives `(x, 3071999999)`, with the exact text), `plugin_missing` (`mutants.PLUGIN` set to a nonexistent path). `test_cap_hard_limit_runs[equal, infinity]`: getrlimit faked to hard 3072000000 / RLIM_INFINITY, normal k1 run, exit 0.
- Step 5 / C2: `test_mem_row_is_error_not_killed`, exactly as 03 step 5. `test_mem_setup_phase`: row `return 3` changed to `raise MemoryError` (fixture fx), expecting `ERROR (memory) | 0 failed of 6 ids` + `    MEMORY tests.test_mod::test_fx`, exit 1. `test_mem_base`: added file with test_ok and `def test_m(): raise MemoryError`, expecting `BASE ERROR (memory)` + `    MEMORY tests.test_memb::test_m`, exit 2. `test_no_run_record_row`: `_read_record` None on the 2nd call, k1 gives `k1 ERROR (no run record) | 1 failed of 6 ids`, exit 1.
- Missing-cause rows stay pinned unchanged: b3r (no junit), i (exit 2), n (timeout).
- Step 6 (I2 measurements, pasted whole in 05): 6a shapes (i)-(iv) as 03, each pinned as measured in a new test. Gate as 03: if any of (i)-(iii) is not BASE ERROR, or none of (i)-(iii) needs the compare, or (b) prints any BASE ERROR, stop and send 03 back to R3. Do not raise the default cap. 6b per C7, with the numpy BASE line and `nproc` above it.
- Step 9: full suite `python3 -m pytest -q` (0 failed); `python3.11 -m py_compile scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py`; `find scripts tests -name '*.pyc' -newer <stamp>` prints nothing.
- Self-check of rule text (item 121), docstring clauses c1-c7 from 03 plus c8 "plugin copied; missing gives SETUP" (plugin_missing) and c9 "scratch created only after every SETUP check" (scratch_badref). I2 lists each clause with its fixture in 05.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Decision 1: collected ids from a run record plugin in BASE, not a 2nd collect process | Files 1, Files 2 `_run_all`/`_base_record_verdict`; plugin is a tracked file (C1). A1 confirms the departure from the request wording (03) |
| Decision 2: compare after `_base_verdict` ok; texts `ids differ from collection: -m +n` + MISSING/EXTRA, `no collection record`; exit 2 | Files 2 `_base_record_verdict`; tests test_x, test_x2 |
| Decision 3: MemoryError in any phase gives ERROR (memory) + MEMORY lines, never KILLED; BASE ERROR (memory); no-junit/negative rc keep old texts | Files 1 hook (C2), Files 2 `_row_verdict`/BASE order; tests mem_row, mem_setup_phase, mem_base; b3r, i, n unchanged. BASE MEMORY lines added (I1) |
| Decision 4: exec launcher per pytest child only, no preexec_fn, no `-I`, env/module children uncapped | Files 2 LAUNCHER, `pytest_cmd`; test_r_source_pins, test_cap_in_child |
| Decision 5: `--mem-cap` int, default 3072000000, <= 0 refused, inherited hard limit below cap refused, equal allowed | Files 2 `_cap_problem`, argparse; memcap0, memcap_neg, cap_hard_below, test_cap_hard_limit_runs[equal, infinity] |
| Decision 6: scratch order, last component only, texts, SCRATCH line, SCRATCH reserved | Files 2 `_scratch_problem`/`_make_scratch`; mkdir moved after ref/probed checks (C4); step 2 tests + scratch_badref |
| Decision 7: 140 built first; 141 rebases; 140 leaves the import lines alone | Fit check; `resource` imported inside `_cap_problem` (C5) and LAUNCHER, not at L39-43 |
| Step 1: g3, g3f cases | Tests step 1 |
| Step 2: scratch tests, RESERVED SCRATCH | Tests step 2 |
| Step 3: plugin, PYTHONPATH, MUTANTS_RECORD, hooks, compare, `_read_record`, test_r_source_pins | Files 1, 2; tests step 3 + C3 test |
| Step 4: cap launcher, flag, hard check, resource in try, test_cap, SETUP texts | Files 2; tests step 4 |
| Step 5: verdict order, mem test, BASE twin, no-run-record test | Files 2 `_row_verdict`; tests step 5 |
| Step 6a: abort shapes (i)-(iv) measured, gate | Tests step 6, unchanged gate; plus C6 deterministic hook case |
| Step 6b: full-suite BASE under default cap, gate | Tests step 6 with C7 timeout/deselect inputs and numpy BASE line |
| Step 7: docstring/usage clauses | Files 2 docstring; c1-c9 self-check |
| Step 8: mutants through scripts/mutants.py, Mutant base/rows fields | Guardrail tests, Mutant ids |
| Step 9: full suite, py_compile 3.11, no new pyc | Tests step 9 (adds scripts/_mutants_rec.py to py_compile) |
| Missing input: BASE run record | test_x2 (+ test_read_record_shapes) |
| Missing input: row run record | test_no_run_record_row |
| Missing input: MemoryError cause of no-junit / negative rc | b3r, i, n pinned unchanged |
| Missing input: inherited RLIMIT_AS unreadable | cap_unsupported, cap_getrlimit_raises |
| Missing input: `--mem-cap` not given | test_cap_in_child[default] |
| Missing input: `--scratch` parent | scratch_noparent |
| Missing input: ticker screen inputs | DROPPED: n/a, no screen or trade in this item (03) |
| Prevention guardrail (four guardrails, mutants each) | Steps 1-5 tests; Mutant ids below |
| Feasibility: default cap 8 of 8 BASE runs at 3,072,000,000 B (2026-12-01 to 12-06); full suite 0 measured | Guardrail tests Feasibility; 6b gate |

## Guardrail tests
- Feasibility: the default cap, 3,072,000,000 B, passed 8 of 8 BASE runs from 2026-12-01 to 2026-12-06 (03 step 4: test_md_comments.py and test_probe_guardrails.py, `ulimit -v 3000000`). test_cap_in_child[default] pins the value in the child. The full-suite count (0 measured) and the numpy BASE are the step 6b / C7 measurements, pasted with `nproc`. Any BASE ERROR there sends the item back to R3. Nobody raises the default by hand.
- Missing inputs: BASE record → test_x2; row record → test_no_run_record_row; record shapes → test_read_record_shapes; getrlimit unavailable → cap_unsupported, cap_getrlimit_raises; flag absent → test_cap_in_child[default]; scratch parent → scratch_noparent; plugin file → plugin_missing; inherited record env → test_m3_inherited_record_env_is_replaced.
- Compound checks: I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py <file> <function> and of the same command with --check work/140/05-build-report.md for each of: scripts/mutants.py::_row_verdict, scripts/mutants.py::_base_record_verdict, scripts/mutants.py::_scratch_problem, scripts/mutants.py::_cap_problem, scripts/mutants.py::_read_record, scripts/_mutants_rec.py::pytest_runtest_makereport. There is one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125).
- Info rows: 6a (i)-(iv) measured outputs support 03 Decision 2's compare-edge text ("abort before first test gives 0 passed first; mid-run gives MISSING; after last id, shape (iv)"). A measured result that contradicts that text is a Deviation that sends 03 back to R3 (item 119). The numpy BASE line is an info row for Extra research 1.
- Guard flags: none. This item adds no config-overriding flag tuple. `--mem-cap` is a value flag pinned by test_cap_in_child and the setup cases. RESERVED is pinned by test_reserved_tuple_is_the_planned_one.
- Mutant ids (hand rows, run with `python3 scripts/mutants.py --ref <build sha> --paths tests/test_mutants.py`, default cap, no outer ulimit): a1m, S1, S2, S3, S4, C1, C2, C3, L1, L2, L3, V1, M1, M2, R1, D1, E1, P1, U1, plus the conjunct-key rows. Definitions beyond 03: S4 mkdir moved back before the ref check (killed by scratch_badref); D1 duplicate-collected refusal dropped in `_read_record` (test_read_record_shapes); E1 `MUTANTS_RECORD` set with setdefault (test_m3); P1 hook limited to `call.when == "call"` (test_mem_setup_phase); U1 PLUGIN existence check dropped (plugin_missing). L1 is killed by test_cap_in_child[2048000000] only (Extra research 4). C3's result is pasted as measured. I2/I3 copy the count from the runner's ROWS line (item 122).

## Recurring issues checked
I read logs/recurring-issues.md first and checked this plan against each open or ESCALATED entry:
- RI-001 (ESCALATED): the only limit rule (the default cap) carries the dated 8-of-8 count. The unmeasured full-suite count is a gate, not a claim. C7 adds the numpy BASE because the measured runs never imported numpy. Nothing says "always".
- RI-014 (OPEN): every new case uses its own fixture repo. No new git command depends on clone depth.
- RI-016 (OPEN): the plan closes the four 140 near misses and adds C3/C6. Mutants run only through scripts/mutants.py.
- RI-017 (OPEN): this file has no HTML comment.
Also applied: RI-002 (every absent input blocks with a named text; the plugin never swallows an error, C2), RI-008 (plugin as a .py file under the 3.10/3.11 checks; no parent_mode), RI-009 (plugin, records and scratch creation under tmp or after every check, C4), RI-012 (no pytest text parsed), RI-015 (no `-I`; the plugin is copied, not imported, by the runner), RI-018 (C7 deselect only for the named known failure).

Log fields: FIT WITH CHANGES | 3 files planned

## Round 2 (2026-12-09, I1, after I3 FAIL round 1)
Input: work/140/06-verification.md (Verdict FAIL r1, sent back to I1 and I2: Problems 1-4 for I1, Problem 5 for I2). I re-read this 04's round 1 above and 05: the survivor bullets (L2520-L2530), NOT LISTED (L2532-L2538), the clause table (L2697-L2711) and Deviations (L2716-L2730). I also re-read these at the checkout: scripts/mutants.py (docstring L1-L43, `_child_env` L164-L174, `_cap_problem` L196-L208, `_scratch_problem` L211-L220, `_make_scratch` L223-L232, `_read_record` L235-L265, `_base_record_verdict` L275-L286, `_row_verdict` L359-L391, `main` L418-L489, `_run_all` L492-L639); scripts/_mutants_rec.py L1-L32; tests/test_mutants.py (`_fixture` L54, `_main` L99, `test_b2r_row_exit_1_with_0_failed_is_error` L213-L225, `test_o_setup_refusals` L495-L583, `test_scratch_created` L735-L744, `_RECORD_SHAPES`/`test_read_record_shapes` L799-L825, `test_m3` L829-L842, `test_cap_hard_limit_runs` L866-L877, the mem tests L881-L913); scripts/conjuncts.py (the `--check` rule L53-L63, `EQUIV_RE` L81); work/148/04 round 2 (the form of this section); and logs/recurring-issues.md. No shell. Scratch dir (made by the orchestrator with mkdtemp, 2026-12-09 02:02 UTC): /tmp/scratch/i1-140-r2-cm2jd707. I did not use it and wrote no files there.

Fit verdict (round 2): FIT WITH CHANGES. The scope is the same as round 1. Round 2 changes three files:
- tests/test_mutants.py: the new fixtures.
- scripts/_mutants_rec.py: the record path is read once, at pytest_configure (R2-C2).
- scripts/mutants.py: the docstring only. Clause c4b is dropped (R2-C3).

**No code line of scripts/mutants.py changes.** Every conjunct key of `_row_verdict`, `_base_record_verdict`, `_scratch_problem`, `_cap_problem` and `_read_record` therefore keeps its body-relative loc from 05 round 1, and so does every round 1 anchor. The body of `pytest_runtest_makereport` does not change either. Nothing under ccbot/ or config/ changes. The import block that item 141 owns (the `import`/`_spec` lines after the docstring) is not touched. No rule the person follows (001: slack, tolerance, cap) changes, so no rule text needs an update.

**Base for round 2.** I2 builds on the HEAD of daily-fixes/2026-12-08: ec5dd97 or later, which holds build 7a8f58d, 05 and I3's 06. 05 gets a round 2 run section in the 148/05 form: `## Test output (round 2, pasted)` with `### Round 2 build` under it (items 098, 133). It names that HEAD sha.

### Extra research (round 2)
5. **junitxml keeps a teardown error on the call's testcase.** pytest's `_pytest/junitxml.py`, `LogXML.pytest_runtest_logreport`, has the comment "A passing call with a teardown error creates separate terminal reports, but JUnit XML keeps one testcase". The error goes on through `reporter.append_error(report)`, with the message `failed on teardown with "<reason>"` (https://docs.pytest.org/en/stable/_modules/_pytest/junitxml.html, read 2026-12-09). For a yield fixture that raises MemoryError after its yield, the row's junit therefore holds the same 2 ids as BASE, and test_t has status `error` (read_junit ranks the `error` tag first). So the unmutated row prints `ERROR (memory) | 0 failed of 2 ids`. Under T1 (hook skips teardown), the record has no memory entry, and the row falls through to `ERROR (1 errors) | 0 failed of 2 ids`. These two lines differ, so T1 is KILLED (R2-C1 F6).
6. **Why sp05 survived.** The Python docs say "Paths of a same flavour are comparable and orderable" (https://docs.python.org/3/library/pathlib.html, General properties, read 2026-12-09). CPython orders same-flavour paths part by part. `path >= repo` is therefore True for a sibling whose last part sorts after `repo`, such as `<tmp>/zzz`. Every round 1 scratch fixture uses `afile`, `new`, `nope/sub` or `have`, and each of these sorts before `repo`, so none of them can tell `>=` from `==`. I2's mutant run is the measurement.
7. **rv16, rv18, rv22 and rv24 are not equivalent for every input.** 05 L2530 gives the reason "a pytest exit 0 never comes with a failed id". I3 accepted that note as written. A conftest `pytest_sessionfinish` that sets `session.exitstatus` can still return exit 0 with failed ids. The fixture repo already uses that hook to force exit 1 (test_b2r L216-L220, measured). The bar from 146 R2-C3 is that "the reason must hold for every input the code can get at that line". On the input "rc 0, test_f failed", rv16 (drop `rc == 1`) and rv18 (`rc <= 1`) print `KILLED`, where the build prints `ERROR (exit 0 with 1 failed)`. That is a false kill, the RI-016 harm, so a fixture pins it (R2-C1 F8). rv19, rv25 and rv29 (`rc >= 1`) do hold. The line is reached only with rc in {0, 1}: timeout returns first, `rc not in (0, 1)` returns at +9, and `_run` returns None only on a timeout. On {0, 1}, `rc >= 1` is `rc == 1`.
8. **E1 and the outer record (Problem 2).** At L15, `_write` reads `os.environ["MUTANTS_RECORD"]` on every write. I3's option is an autouse `monkeypatch.delenv("MUTANTS_RECORD")` in tests/test_mutants.py. That keeps each inner runner from inheriting the outer row's record. But in step 8 the outer pytest child is the process that runs those tests. With today's `_write`, a MemoryError report in that child during a test (setup or call, while the env var is deleted) would raise KeyError inside the plugin. The result would be an INTERNALERROR, so the row prints `ERROR (pytest exit 3)` instead of `ERROR (memory)`. That still fails closed, but the verdict is wrong. If `pytest_configure` reads the path once, the record cannot depend on what a test does to the environment (R2-C2).

### R2-C1: fixtures for 06 Problems 1 and 3, plus research 7
Every new test goes in tests/test_mutants.py, carries `@NO_GIT` unless it is a pure unit test, and uses only the existing helpers (`_fixture`, `_main`, `_setup_case`, `_head`, `_base`, `_expect`, `_row`, `FILES`, `P`, `HEX`, `SELECT`, `RESTORED`). The expected texts are derived by hand from the code lines named (item 119). I2 reports any measured difference as a Deviation and does not change the expected text to match.

| Id | Test | Build | Expected (unmutated) | Kills |
|---|---|---|---|---|
| F1 | `test_base_record_verdict_sides[same, missing, extra, both]` (unit, no git) | Call `mutants._base_record_verdict({"collected": C, "memory": []}, B)`, where B maps `(classname, name)` to `"passed"`. Ids: x = `tests/test_a.py::test_x`, y = `...::test_y`, z = `...::test_z`. same: C [x, y], B {x, y}. missing: C [x, y], B {x}. extra: C [x], B {x, z}. both: C [x, y], B {x, z} | same `(None, [])`; missing `("ids differ from collection: -1 +0", ["MISSING tests.test_a::test_y"])`; extra `("ids differ from collection: -0 +1", ["EXTRA tests.test_a::test_z"])`; both `("ids differ from collection: -1 +1", ["MISSING tests.test_a::test_y", "EXTRA tests.test_a::test_z"])` | br04 (`_base_record_verdict/opnd@+8.2:drop`, legs extra), new hand row br5 (EXTRA side `set(base) - collected` -> `collected - set(base)`, legs extra and both) |
| F2 | `test_scratch_existing_dir_used` | `have = tmp_path / "have"; have.mkdir()`; `_main(..., [_row("k1", "return 1", "return 2")], "--scratch", str(have))` | `_head(root) + [SELECT] + _base(root) + [k1 KILLED 1 failed of 6, "    FAILED tests.test_mod::test_f", RESTORED, "ROWS 1"]`, with **no** `SCRATCH created` line; exit 0; `have.is_dir()` and `list(have.iterdir()) == []` | sp10 (`_scratch_problem/opnd@+5.2:drop`: an existing dir is then refused as "not a directory"); also catches a `_make_scratch` that re-makes an existing dir and prints SCRATCH |
| F3 | `test_o_setup_refusals[scratch_root]` (new case) | `extra = ("--scratch", str(root))` | the one line `SETUP: scratch {root} is inside the repo`; exit 2; `_worktrees(root) == 1` | sp02 (`_scratch_problem/opnd@+3.1:drop`). Under sp02 the root passes `_scratch_problem`, and the TemporaryDirectory is made inside the repo. L476 then refuses with the tmp dir's own path (`.../repo/tmpXXXX`), so the exact-text assert fails |
| F4 | `test_scratch_created[new, zzz]` (the existing test, parametrized on the dir name; ids `new` and `zzz`) | `new = tmp_path / name` | as today for both ids: `SCRATCH created <resolved>` first, then the k1 lines; exit 0; the dir exists and is empty | sp05 (`_scratch_problem/cmp@+3.1:ge`: `<tmp>/zzz >= <tmp>/repo` is True, so the mutant refuses it as inside the repo; research 6) |
| F5 | `_RECORD_SHAPES["collectedstr"] = '{"start": true}\n{"collected": "tests/a.py::t"}\n'` (added to the existing dict; test_read_record_shapes asserts None for every name except `good`) | as test_read_record_shapes | None (14 shapes: 13 None, `good` the dict) | rr20 (`_read_record/opnd@+28.1:drop`: each character of a str is a str, so the all-str test passes and the mutant returns a dict) |
| F6 | `test_mem_teardown_phase` | `monkeypatch.setitem(FILES, "tests/test_memt.py", "import pytest\n\n\n@pytest.fixture\ndef td():\n    yield 1\n    pass  # td-end\n\n\ndef test_ok():\n    assert True\n\n\ndef test_t(td):\n    assert td == 1\n")`; `_main(root, tmp_path, capsys, [_row("td", "    pass  # td-end", "    raise MemoryError", file="tests/test_memt.py")], paths=("tests/test_memt.py",))` | `_head(root, ("tests/test_memt.py",)) + [re.escape("SELECT tests/test_memt.py")] + _base(root, n=2, passed=2, skipped=0) + [rf"td ERROR \(memory\) \| 0 failed of 2 ids \| ENV True {P}", re.escape("    MEMORY tests.test_memt::test_t"), f"RESTORED tests/test_memt\\.py sha256 {HEX}{{12}}", "ROWS 1"]`; exit 1 (research 5) | T1 (hook skips `call.when == "teardown"` -> `td ERROR (1 errors)`); closes docstring clause c3 for the teardown phase |
| F7 | `cap_hard_below` (existing case) and `test_cap_hard_limit_runs[equal, infinity]`, switched to a new helper `_fake_getrlimit(monkeypatch, hard)`. It returns `(1, hard)` only when its argument `== resource.RLIMIT_AS`, returns `(resource.RLIM_INFINITY, resource.RLIM_INFINITY)` for any other resource, and appends each argument to a list `asked` that it returns | the same builds as today | the same lines and exit codes as today, plus `asked == [resource.RLIMIT_AS]` in all three | cc1 (`getrlimit(RLIMIT_AS)` -> `RLIMIT_DATA`). In cap_hard_below the mutant gets RLIM_INFINITY, so there is no refusal and the run goes on (more than 1 line). The `asked` assert fails in all three |
| F8 | `test_row_exit_0_with_failed_is_error[k, nb]` (I1 addition, research 7) | `monkeypatch.setitem(FILES, "tests/conftest.py", "def pytest_sessionfinish(session, exitstatus):\n    session.exitstatus = 0  # hook-140\n")`. Row k: `_row("k1", "return 1", "return 2")` (test_f fails; it passed in BASE). Row nb: `_row("nb", "FLAG = False", "FLAG = True")` (test_flag runs and fails; it was skipped in BASE) | `_head(root, ("pkg/mod.py", "tests/conftest.py", "tests/test_mod.py", "tests/test_tab.py")) + [SELECT] + _base(root) + [rf"{rid} ERROR \(exit 0 with 1 failed\) \| 1 failed of 6 ids \| ENV True {P}", RESTORED, "ROWS 1"]`; exit 1. BASE is unchanged (exit 0, 5 passed, 1 skipped) | leg k: rv16 (`_row_verdict/opnd@+24.1:drop`) and rv18 (`cmp@+24.1:le`), both print KILLED. Leg nb: rv22 (`opnd@+26.1:drop`) and rv24 (`cmp@+26.1:le`), both print `ERROR (failed only ids not passed in BASE: tests.test_mod::test_flag)` |
| F9 | `test_plugin_record_path_fixed_at_configure` (unit, no git) | `src = (REPO / "scripts" / "_mutants_rec.py").read_text(encoding="utf-8")`; `ns = {"__name__": "_mutants_rec_t"}`; `exec(compile(src, str(REPO / "scripts" / "_mutants_rec.py"), "exec"), ns)`. This writes no pyc, unlike an import. Then, with A = `tmp_path / "a.jsonl"` and B = `tmp_path / "b.jsonl"`: setenv MUTANTS_RECORD=A; `ns["pytest_configure"](None)`; delenv MUTANTS_RECORD; `ns["pytest_collection_finish"](SimpleNamespace(items=[SimpleNamespace(nodeid="t.py::a")]))`; setenv MUTANTS_RECORD=B; `ns["pytest_runtest_makereport"](SimpleNamespace(nodeid="t.py::a"), SimpleNamespace(excinfo=SimpleNamespace(value=MemoryError()), when="teardown"))`; the same call with `excinfo=None, when="call"`; the same call with `excinfo=SimpleNamespace(value=ValueError())` | each makereport call returns None; `A.read_text().splitlines() == ['{"start": true}', '{"collected": ["t.py::a"]}', '{"memory": "t.py::a", "when": "teardown"}']`; `not B.exists()` | G1 (new hand row: `_write` reads `os.environ["MUTANTS_RECORD"]` again; KeyError at collection_finish), T1 (teardown leg), pm01-pm05 directly (no runner child needed) |

Notes on the table:
- F1 is a unit test, not a runner case. A real EXTRA junit id (an id pytest reports but never collected) would need a conftest that builds a `TestReport` through `_pytest.reports`, which is private pytest API. `_base_record_verdict` is a pure function of (record, base), so a unit test pins both sides of `missing or extra` without depending on pytest internals. Round 1's runner cases (test_x, 6a) still pin the MISSING side end to end.
- F4 changes one existing id: `test_scratch_created` becomes `test_scratch_created[new]` and `[zzz]`.
- F7's `asked` list also guards any future second `getrlimit` call in `_cap_problem`.
- F8 uses the conftest hook that test_b2r already uses with `= 1`. If I2 measures any exit other than 0 for leg k at the unmutated build (pytest 9.1.1), that is a finding to write back. It must not be re-pinned.

### R2-C2: a test shape that kills E1 through the runner (06 Problem 2)
1. **tests/test_mutants.py** gets a module-level autouse fixture:
   ```
   @pytest.fixture(autouse=True)
   def _no_inherited_record(monkeypatch):
       monkeypatch.delenv("MUTANTS_RECORD", raising=False)
   ```
   Its docstring says why: in step 8, this file runs inside a runner child whose MUTANTS_RECORD names the outer row's record, and an inner runner must never inherit it (C3). This is I3's suggested shape.
2. **scripts/_mutants_rec.py**: `pytest_configure` reads `os.environ["MUTANTS_RECORD"]` once into a module global `_PATH` (`global _PATH`), and `_write` opens `_PATH`. The docstring line "writes JSON lines to $MUTANTS_RECORD" becomes "writes JSON lines to the file $MUTANTS_RECORD names when pytest_configure runs (read once, so a test that changes the variable cannot move or break the record)". The plugin still never catches an exception. A missing variable at configure is still a KeyError, which is a crash, so the row is ERROR (fail closed, C2). F9 pins this.
3. **Trace under E1** (`env.setdefault("MUTANTS_RECORD", ...)`), with tests/test_mutants.py as the selection in step 8:
   - Every test except test_m3 starts with MUTANTS_RECORD deleted, so setdefault sets the inner record exactly as the build does, and these tests pass.
   - test_m3 sets `<tmp>/outer.jsonl`, and setdefault keeps it. The inner pytest sessions append to that file. The inner `_read_record(rec-base)` finds no file and prints `BASE ERROR (no collection record)`, and `outer.exists()` is True. So test_m3 fails.
   - No inner session writes to the outer row's record. Its path was fixed at the outer child's configure, and the inner env no longer carries it. The outer record therefore has 1 start and 1 collected line.
   - Expected row: `E1 KILLED | 1 failed of <N> ids` with `    FAILED tests.test_mutants::test_m3_inherited_record_env_is_replaced`.
4. **Unmutated build in step 8.** Round 1's inner runs already assigned their own record, so no round 1 KILLED row changes because of the fixture.

### R2-C3: docstring clauses c3 and c4b (06 Problem 3)
- c3 ("any recorded phase (setup, call, teardown)") stays as written. Teardown is now pinned by F6 through the runner and by F9 in the plugin. Setup and call stay pinned by test_mem_setup_phase and test_mem_row_is_error_not_killed.
- c4b is dropped (item 121). In the scripts/mutants.py docstring, "Each pytest child starts through an exec launcher that sets the limit and then execs pytest; the env-line and module-check children are not capped." becomes "Each pytest child starts through an exec launcher that sets the limit and then execs pytest." Reason: the clause states that something is not done, and no user of the runner relies on it. Pinning it would need a spy on `subprocess.run`, which every git call in the runner also goes through. The sentence that remains is pinned by test_r_source_pins (the launcher is in `pytest_cmd`) and test_cap_in_child. No code line changes.
- In 05, I2's clause table re-lists c1-c10 with c4b removed, c3's teardown leg set to F6/F9, and c10 ("MUTANTS_RECORD always assigned, never inherited") set to test_m3 with E1 KILLED through the runner. There is also a new c11, "the record file is fixed at pytest_configure" (plugin docstring), pinned by F9.

### R2-C4: S3, the equivalents, and the 05 form (06 Problem 4)
- **S3** (`mkdir(exist_ok=True)` -> `mkdir(parents=True, exist_ok=True)`) is recorded as equivalent. 03 step 2's expectation (KILLED by scratch_noparent) fit 03's draft, where the parent test sat next to the mkdir. Under 04 C4's split, `_scratch_problem` refuses a missing parent (`parent does not exist`, L218-L219) before `main` calls `_make_scratch` (L466-L467). `parents=True` therefore never has a missing parent to make, for any `--scratch` value. S3 is a plan id, not a conjunct key, so it is not an `equivalent:` line. It is a table row whose Outcome is the one the runner prints, followed by the sentence "S3 equivalent: the parent is checked in _scratch_problem before _make_scratch runs (04 round 2 R2-C4)" (item 119). This is a Deviation from 03 step 2's expectation, decided here. It needs no R3 change, because 03's rule (last component only, parent must exist) holds and is pinned by scratch_noparent.
- **Column-0 equivalents** in the round 2 run section, each on its own line, outside any fence, in the `EQUIV_RE` form (conjuncts.py L81). I2 may reword the reasons but must keep each key and a reason that holds for every input:
  - `equivalent: _cap_problem/cmp@+10.1:gt on Linux resource.RLIM_INFINITY is -1 (measured 05 r1) and a real getrlimit returns -1 or a non-negative int, so hard > -1 is the same test as hard != -1`
  - `equivalent: _row_verdict/cmp@+24.1:ge the line is reached only with rc in {0, 1} (timeout and rc not in (0, 1) return first; _run gives None only on timeout), and on {0, 1} rc >= 1 is rc == 1`
  - `equivalent: _row_verdict/cmp@+26.1:ge same reason as cmp@+24.1:ge (rc in {0, 1} at this line)`
  - `equivalent: _row_verdict/cmp@+28.1:ge same reason as cmp@+24.1:ge (rc in {0, 1} at this line)`
- No other key gets an `equivalent:` line. rv16, rv18, rv22 and rv24 are expected KILLED by F8 (research 7), and br04, sp02, sp05, sp10 and rr20 by F1-F5. If one of them survives, that is a finding: I2 stops and writes it back. It does not become an `equivalent:` line.
- **05 round 2 form** (Problem 5, for I2). `conjuncts.py --check` reads only the rows after the **last** `## Test output` heading (conjuncts.py L53-L57). The round 2 section must therefore hold the full mutant table, with one row per printed key for all six functions (83 keys at round 1; I2 copies the real count from `CONJUNCTS`), plus the four `equivalent:` lines above. Round 1's NOT LISTED reasons are repeated in that section, updated by br5 (the EXTRA-side binop now has a row), cc1 (now expected KILLED), and G1/T1 for `pytest_runtest_makereport` (T1 rows the `call.when` attribute, which round 1 did not row). `Mutant base:` and `Mutant rows:` are copied from the runner's BASE and ROWS lines (RI-006).

### Tests and checks (round 2; I2 runs each with the item-107 env line, RI-015)
1. `git diff dac02f1 <r2 build sha> -- scripts/mutants.py`: paste it. Compared with 7a8f58d, the only change is the c4b docstring sentence. Also paste `git diff 7a8f58d <r2 build sha> -- scripts/mutants.py | grep -c '^[-+][^-+]'`, which must equal the number of docstring lines changed and touch no line below the docstring. This shows that every round 1 anchor and key loc still holds.
2. `python3.11 -m py_compile scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py` exits 0 (RI-008). `find scripts tests -name '*.pyc' -newer <stamp>` prints nothing (F9 uses `exec(compile(...))`, not an import).
3. `python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py tests/test_safety.py`: all pass. Expected tests/test_mutants.py ids: round 1's 98, plus F1 4, F3 1, F4 +1 net, F2 1, F6 1, F8 2, F9 1 = 109. I2 copies the real figure.
4. Mutants: re-run the whole row set at the round 2 build sha through scripts/mutants.py: `--paths tests/test_mutants.py`, default cap, no outer `ulimit`, and chunks of at most 4 rows as in round 1 (05 Deviations 7). Rows: one per conjunct key, using round 1's anchors unchanged (each must occur once at the new sha); the plan ids a1m, S1-S4, C1-C3, L1, L2, M1, M2, R1, D1, E1, P1, U1; round 1's hand rows nr1, br1, br2, br3, cc1, rr24, rr25, pm05; and the new hand rows:
   - br5: in `_base_record_verdict`, `set(base) - collected` -> `collected - set(base)` on the `extra =` line.
   - T1: in `_mutants_rec.py`, `isinstance(call.excinfo.value, MemoryError):` -> `isinstance(call.excinfo.value, MemoryError) and call.when != "teardown":`.
   - G1: in `_mutants_rec.py` `_write`, `open(_PATH,` -> `open(os.environ["MUTANTS_RECORD"],`.

   Every run needs BASE exit 0 and the same ids on every row (RI-016). E1 must print KILLED (R2-C2). A row that prints ERROR is not a kill.
5. Compound checks: paste, whole and fenced, `conjuncts.py` for the six functions, each also with `--check work/140/05-build-report.md`. All six must exit 0 with the round 2 section in place.
6. Full suite: `python3 -m pytest -q -p no:cacheprovider`. Expected: round 1's 1735 passed + 11, plus the 1 skip. The only failure should be `test_repo_pipeline_has_no_skipped_items` (the known `I3 FAIL: 122` / `LOOP LIMIT: 122` lines, plus 140's own in-progress lines). Paste the pytest line as printed.
7. 6a/6b/numpy are not re-run. The runner's code lines do not change. The plugin change only moves where the path is read. The 6a shapes stay pinned as tests in check 3. I3 may re-run 6b.
8. `python3 scripts/check_pipeline.py`: paste the line for 140.

### Rule trace (round 2 additions)
| 03 rule or 06 finding | Plan line, or DROPPED: <reason> |
|---|---|
| Decision 2: `-m +n` with MISSING **and** EXTRA lines (06 P1, br04) | F1 (legs extra, both); br04, br5 |
| Decision 6: an existing `--scratch` dir is used, not refused, and gets no SCRATCH line (06 P1, sp10) | F2; sp10 |
| Decision 6: `--scratch` equal to the repo root is "inside the repo" (06 P1, sp02) | F3 scratch_root; sp02 |
| Decision 6: a sibling of the repo is not "inside", whatever it sorts to (06 P1, sp05) | F4 [zzz]; sp05 |
| Step 3: `_read_record` "collected not a list of str" (06 P1, rr20) | F5 collectedstr; rr20 |
| Decision 5: the inherited limit read is RLIMIT_AS (06 P1, cc1) | F7 `_fake_getrlimit` + `asked`; cc1 |
| Decision 3 / docstring c3: teardown phase (06 P3, T1) | F6 (runner), F9 (plugin); T1 |
| C3 / docstring c10: MUTANTS_RECORD never inherited, shown through the runner (06 P2, E1) | R2-C2 autouse delenv + test_m3; E1 KILLED |
| C2: the plugin's record cannot be moved or broken by a test's env (research 8; I1 addition) | R2-C2 step 2; F9; G1 |
| Docstring c4b "env-line and module-check children are not capped" (06 P3) | DROPPED: clause removed from the docstring (R2-C3); it states something that is not done, and nothing relies on it |
| 03 step 2: S3 KILLED by scratch_noparent (06 P4) | R2-C4: S3 equivalent under C4's split, with the reason; 03's rule unchanged and pinned by scratch_noparent |
| Kill logic (item 124 lines, listed keys): rc 0 with failed ids is never a kill (research 7; I1 addition) | F8 [k, nb]; rv16, rv18, rv22, rv24 |
| Equivalents I3 accepted: cp07, rv19, rv25, rv29 | R2-C4 column-0 `equivalent:` lines |
| 06 P5: every key re-run at the new sha, full table in the last run section | Tests and checks 4-5; R2-C4 05 form |
| Missing input: MUTANTS_RECORD absent from the test env | autouse fixture (every test runs with it absent); F9 delenv leg |
| Rule the person follows (001) | none changed; no rule text update |

### Guardrail tests (round 2; replaces the round 1 block where they differ)
- Feasibility: round 2 adds no filter or limit rule. The default cap's counts are unchanged: 8 of 8 (03), full-suite BASE 2 of 2 (05 Check 5, 06 6b), numpy BASE 1 of 1 (05 Check 4), all dated.
- Missing inputs, added to round 1's list:
  - MUTANTS_RECORD absent in a test (the autouse fixture) → every test in the file; set at configure and then removed → F9.
  - collected value not a list → F5.
  - an inherited limit for another resource → F7.
- Compound checks: as round 1, with R2-C4 (the round 2 run section holds every key row and the four `equivalent:` lines).
- Info rows: none new. Guard flags: none.
- Mutant ids: a1m, S1, S2, S3, S4, C1, C2, C3, L1, L2, L3, V1, M1, M2, R1, D1, E1, P1, U1, the hand rows nr1, br1, br2, br3, br5, cc1, rr24, rr25, pm05, T1 and G1, and the conjunct-key rows. I2/I3 copy the count from the runner's ROWS lines (item 122).

### Expected result (round 2)
- tests/test_mutants.py gains F1-F9 and the autouse fixture. scripts/_mutants_rec.py reads the record path once. The scripts/mutants.py docstring loses c4b. All new tests pass on the unmutated build.
- Mutants at the round 2 sha: BASE exit 0 in every run.
  - These are now KILLED: br04, br5, sp02, sp05, sp10, rr20, cc1, rv16, rv18, rv22, rv24, E1, T1 and G1.
  - S3 is recorded as equivalent, and cp07, rv19, rv25 and rv29 have column-0 `equivalent:` lines.
  - Every other row is KILLED, as in round 1.
- `conjuncts.py --check work/140/05-build-report.md` exits 0 for all six functions.
- Full suite: round 1's passed + 11. The only failure is the known test_repo_pipeline_has_no_skipped_items.
- No file under ccbot/ or config/ changes, and no code line of scripts/mutants.py changes.

### Recurring issues checked (round 2)
I re-read logs/recurring-issues.md on 2026-12-09 and checked this section against each OPEN or ESCALATED entry:
- RI-001 (ESCALATED): no new filter or window rule. Every expected count in F1-F9 is traced by hand from named code lines, or from the junitxml source (research 5). The cap's dated counts are unchanged.
- RI-007 (GUARDED since 2026-12-08, not open; checked anyway): this is a pipeline round. Nothing is committed by I1.
- RI-014 (OPEN): every new runner case builds its own fixture repo, and F1 and F9 are unit tests. No command depends on clone depth.
- RI-016 (OPEN): round 2 closes every 140-line survivor I3 named (br04, sp10, sp02/sp05, rr20, cc1, T1). It makes E1 killable through the runner and pins a false-kill path on the listed `_row_verdict` keys (F8). Mutants run only through scripts/mutants.py at the build sha.
- RI-017 (OPEN): this section adds no HTML comment.

Also checked (GUARDED):
- RI-002: F8 shows a forced exit 0 with failed ids is ERROR, never KILLED. F9 shows the record path is never re-read, and a missing variable still crashes (fail closed).
- RI-006: ROWS and BASE are copied, never typed.
- RI-008: py_compile 3.11; F9 uses `exec(compile())`, so no pyc is written.
- RI-012: no text matching is added.
- RI-015: the env line goes on every run.
- RI-018: the full suite's only failure is the known 122 line.

Sources (round 2):
- https://docs.pytest.org/en/stable/_modules/_pytest/junitxml.html (LogXML.pytest_runtest_logreport and append_error, read 2026-12-09)
- https://docs.python.org/3/library/pathlib.html (General properties: same-flavour paths are orderable, read 2026-12-09)
- work/140/06-verification.md Problems 1-5 (I3 measurements, chunks A-C)
- work/140/05-build-report.md L2503-L2530 (E1 direct probe, survivors)
- work/148/04-build-plan.md round 2 (the form) and 146 R2-C3 (the every-input bar for equivalents)

Log fields: FIT WITH CHANGES | 3 files planned

## Round 3 (2026-12-09, I1, after I3 FAIL round 2)
Input: work/140/06-verification.md round 2 (Verdict FAIL r2, sent back to I1 and I2: Problems 6-7 for I1, Problem 8 for I2). I re-read these at the checkout: scripts/mutants.py (docstring `--mem-cap` paragraph L31-L34, `_cap_problem` L196-L208); scripts/_mutants_rec.py L1-L38; tests/test_mutants.py (`_fake_getrlimit` L502-L512, `test_o_setup_refusals` L515-L609, `test_cap_hard_limit_runs` L925-L938, `test_plugin_record_path_fixed_at_configure` L1011-L1031); scripts/conjuncts.py (rules c and h, T1 L92-L93; `swap` turns `and` into `or`); work/140/05 round 2 (`_cap_problem` rows L4241-L4242 and L4347-L4591, the `_cap_problem` NOT LISTED reason L5803, the `equivalent:` lines L5794-L5797); and logs/recurring-issues.md. No shell. Scratch dir (made by the orchestrator with mkdtemp, 2026-12-09 03:46 UTC): /tmp/scratch/i1-140-r3-mk959883. I did not use it and wrote no files there. This is round 3, the last round allowed without a person-dated `Loop limit:` line (item 130). So the section fixes only Problems 6 and 7 and keeps everything that I3 verified in round 2.

Fit verdict (round 3): FIT WITH CHANGES. The scope is the same. Round 3 changes two files:
- scripts/mutants.py: one code line in `_cap_problem`, with one comment line added above it (R3-C1), and one clause in the `--mem-cap` docstring paragraph.
- tests/test_mutants.py: a new leg `[neg2]`, a new setup case `cap_hard_zero` (R3-C1), and a new unit test F10 (R3-C2).

scripts/_mutants_rec.py does not change. Nothing under ccbot/ or config/ changes. The import block that item 141 owns is not touched. Every conjunct key outside `_cap_problem` keeps its body-relative loc, because locs count from each function's own `def` line. No rule the person follows (001: slack, tolerance, cap) changes, so no rule text needs an update. Base: the HEAD of daily-fixes/2026-12-08, 8c9e25d or later, which holds round 2's build bf3e3bf, 05 and I3's round 2 06.

### Extra research (round 3)
9. **Why Python 3.11 reads -2.** CPython issue gh-137044 reports this exact input: a hard limit set to 18446744073709551614 (2^64-2) is read back by `resource.getrlimit` as -2. The report also notes that RLIM_INFINITY is typically the same as -1, so a check for -1 alone misses the other negative values (https://github.com/python/cpython/issues/137044, read 2026-12-09 through a mirror at https://dr.molodetz.nl/_proxy/https/github.com/python/cpython/issues/137044). The report names no fixed version. I3 measured the 3.11 and 3.13.18 behaviour on this host (06 round 2, Problem 6). The Linux `rlim_t` is unsigned, so a negative Python value can come only from RLIM_INFINITY or from a limit of 2^63 bytes or more read through a signed conversion. Both are above every cap a person can give here. The default cap is 3,072,000,000, and a `--mem-cap` of 2^63 or more is 8 EiB, which is not a real input. This plan makes no claim for such a cap (see R3-C1, last bullet).
10. **`hard >= 0` does not depend on the value of RLIM_INFINITY.** If a later Python reads RLIM_INFINITY as 2^64-1 instead of -1, then `hard < cap` is False for it, and the run still goes on. The old test `hard != resource.RLIM_INFINITY` was correct only for the single value -1.

### R3-C1: a negative hard limit counts as unlimited (06 Problem 6, option (a))
- **Code.** In `_cap_problem`, replace the line `    if hard != resource.RLIM_INFINITY and hard < cap:` with these two lines:
  ```
      # A negative hard limit is above any cap: RLIM_INFINITY is -1, and python3.11 reads 2**64-2 as -2 (140/06 r2).
      if hard >= 0 and hard < cap:
  ```
  The refusal text line below them does not change. No other line in the function changes. The `if` moves from +10 to +11.
- **Docstring.** In the `--mem-cap` paragraph, "not above the inherited hard limit (equal is allowed)" becomes "not above the inherited hard limit (equal is allowed; a negative hard limit, which is RLIM_INFINITY or a limit of 2**63 or more read by Python 3.11, counts as unlimited)". I2 reflows the paragraph, which may grow by one line. New docstring clause c12, pinned by `[infinity]`, `[neg2]` and cap_hard_zero.
- **Tests** (tests/test_mutants.py; expected texts derived by hand from L199-L208 at the new sha):
  - `test_cap_hard_limit_runs` gains a third leg, `[neg2]`, with `h = -2`. The params become `["equal", "infinity", "neg2"]`. Expected: the same lines and exit 0 as the other legs, plus `asked == [resource.RLIMIT_AS]`. At round 2's code this leg fails: -2 != -1 and -2 < cap, so the run stops with `SETUP: --mem-cap 3072000000 is above the inherited hard limit -2`. That is the bug, and I2 shows it in check 2.
  - `test_o_setup_refusals` gains the case `cap_hard_zero`: `asked = _fake_getrlimit(monkeypatch, 0)`, and `want = "SETUP: --mem-cap 3072000000 is above the inherited hard limit 0"`. The `asked` check at the end becomes `if case in ("cap_hard_below", "cap_hard_zero"):`. Reason: 0 is a real hard limit (it is below any cap), and only this case tells `hard >= 0` from `hard > 0`.
- **Expected `_cap_problem` keys at the new sha.** These are derived by hand from conjuncts.py rule c and T1 (`>=` gives gt and lt, `<` gives le and ge). I2 pastes the real output. If it differs, every printed key still gets a row, and the difference is a Deviation.
  ```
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
  ```
- **Expected killer for each key.** Traced by hand. "Inherited" means that in step 8 the inner runner reads the real hard limit 3,072,000,000 set by the outer child (Extra research 4).

| Key or hand row | Mutation | Expected killer |
|---|---|---|
| `_cap_problem/cmp@+3.1:lt`, `cmp@+3.1:gt` | as round 2 (V1, cp02) | as round 2: memcap0; most runner tests |
| `_cap_problem/and@+11.1:swap` | `and` -> `or` | `[infinity]` and `[neg2]` (-1 and -2 are below the cap, so the run is refused); every runner test (the inherited 3,072,000,000 is >= 0, so the run is refused) |
| `_cap_problem/opnd@+11.1:drop` | `if hard < cap:` | `[infinity]`, `[neg2]` |
| `_cap_problem/cmp@+11.1:gt` | `hard > 0` | cap_hard_zero (the run is not refused and prints more than 1 line) |
| `_cap_problem/cmp@+11.1:lt` | `hard < 0` | cap_hard_below (not refused), `[infinity]` and `[neg2]` (refused) |
| `_cap_problem/opnd@+11.2:drop` | `if hard >= 0:` | `[equal]`; every runner test (inherited) |
| `_cap_problem/cmp@+11.2:le` | `hard <= cap` | `[equal]`; every runner test (inherited) |
| `_cap_problem/cmp@+11.2:ge` | `hard >= cap` | cap_hard_below; every runner test (inherited) |
| Z1 (int-constant, new hand row) | `hard >= 0` -> `hard >= -1` | `[infinity]` |
| Z2 (int-constant, new hand row) | `hard >= 0` -> `hard >= 1` | cap_hard_zero |
| cc1 (unchanged line) | `getrlimit(resource.RLIMIT_AS)` -> `RLIMIT_DATA` | F7 `asked` asserts, now also in `[neg2]` and cap_hard_zero |

- **cp07 is retired.** Its key, `_cap_problem/cmp@+10.1:gt`, and its anchor no longer exist. The line `equivalent: _cap_problem/cmp@+10.1:gt ...` must **not** appear in the round 3 run section, because conjuncts.py would count it as UNKNOWN and exit 1. The input that broke it (hard -2) is now pinned by `[neg2]`. No `_cap_problem` key gets an `equivalent:` line. If one of the rows above survives, that is a finding: I2 stops and writes it back.
- **The `_cap_problem` NOT LISTED reason in 05 round 3:** other-call 2: cc1 (KILLED) and `type(e).__name__` (exact texts of cap_unsupported and cap_getrlimit_raises), as round 2. int-constant 2: the new `0` gets rows Z1 and Z2. The `0` of `cap <= 0` keeps round 2's reason.
- **Not claimed:** a `--mem-cap` of 2^63 or more is not a real input (research 9). With such a cap, the launcher's `setrlimit` decides, and no docstring clause or test speaks to it. This is the same as round 2.

### R3-C2: pin the missing-variable claim (06 Problem 7)
- **F10**, a new unit test with no git: `test_plugin_configure_without_record_env_raises(tmp_path, monkeypatch)`.
  - Build: exec the plugin source as F9 does (`exec(compile(...), ns)`, with `ns = {"__name__": "_mutants_rec_t"}`), then `monkeypatch.delenv("MUTANTS_RECORD", raising=False)` (the autouse fixture already removed it; the line is there so the test reads on its own), then `monkeypatch.chdir(tmp_path)`.
  - Expected: `with pytest.raises(KeyError): ns["pytest_configure"](None)`; then `ns["_PATH"] is None`; then `list(tmp_path.iterdir()) == []`.
  - It kills X1 (`_PATH = os.environ["MUTANTS_RECORD"]` -> `_PATH = os.environ.get("MUTANTS_RECORD", os.devnull)`), because nothing is raised. A default that is a relative file name would also fail the `iterdir` assert, since cwd is tmp_path.
- **The claim, reworded.** The R2-C2 step 2 sentence "A missing variable at configure is still a KeyError, which is a crash, so the row is ERROR (fail closed, C2). F9 pins this." is replaced by: "A missing variable at configure raises KeyError and writes nothing (F10). The runner always assigns the variable (C3; E1 KILLED), so this path is reached only when the plugin is loaded outside the runner. No runner verdict is claimed for it." The round 2 text above stays as history, and this sentence supersedes it. In 05 round 3, I2's RI-002 line and clause table use the new wording: clause c11 is pinned by F9, and the new clause c13, "a missing MUTANTS_RECORD at configure raises KeyError and writes nothing", is pinned by F10.
- X1 becomes a hand row in round 3.

### Tests and checks (round 3; I2 runs each with the item-107 env line, RI-015)
1. Paste `git diff bf3e3bf <r3 build sha> -- scripts/mutants.py scripts/_mutants_rec.py`. It must show only the docstring paragraph and the two `_cap_problem` lines. scripts/_mutants_rec.py has no diff.
2. The bug is shown caught:
   - (a) In a scratch worktree of the r3 sha, replace scripts/mutants.py with `git show bf3e3bf:scripts/mutants.py` and run `tests/test_mutants.py::test_cap_hard_limit_runs[neg2]`. Expected: 1 failed, with the `hard limit -2` refusal in the output.
   - (b) Repeat I3's real-limit probe at the r3 sha, with `prlimit --as=18446744073709551614:18446744073709551614`, on python3.11 and python3. Expected: `_cap_problem(3072000000)` gives `None` on both, and the hard limit reads `-2` and `18446744073709551614`.
   - Paste both whole.
3. Run `python3.11 -m py_compile scripts/mutants.py scripts/_mutants_rec.py tests/test_mutants.py`, which exits 0. Then `find scripts tests -name '*.pyc' -newer <stamp>` prints nothing.
4. Run `python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py tests/test_safety.py`: all pass. Expected tests/test_mutants.py ids: round 2's 109, plus `[neg2]`, cap_hard_zero and F10, which is 112. I2 copies the real figure.
5. Mutants: re-run the whole row set at the round 3 sha through scripts/mutants.py, as in round 2 check 4: `--paths tests/test_mutants.py`, default cap, no outer `ulimit`, chunks of at most 4 rows. A row carried over from bf3e3bf would be a result from other files (RI-016), so none is carried.
   - Rows: round 2's rows unchanged, except that the `_cap_problem` +10 rows (cp03-cp08, L3, cp10) get new anchors and keys on the new line per R3-C1. cp07 is dropped. V1 and cp02 are unchanged.
   - New hand rows: Z1, Z2 and X1.
   - Each anchor must occur once at the new sha. Every run needs BASE exit 0 and the same ids on every row.
   - Expected: every row is KILLED, except S3, rv19, rv25 and rv29, which survive as recorded equivalents. A row that prints ERROR is not a kill.
6. Compound checks: paste, whole and fenced, `conjuncts.py` for the six functions, each also with `--check work/140/05-build-report.md`. The 05 round 3 section is `## Test output (round 3, pasted)` with `### Round 3 build` under it. It holds the full key table for all six functions and exactly three `equivalent:` lines: the `_row_verdict` +24.1/+26.1/+28.1 `ge` lines, copied from round 2. All six checks must exit 0.
7. Full suite: `python3 -m pytest -q -p no:cacheprovider`. Expected: 1746 + 3 = 1749 passed and 1 skipped. The only failure is the known `test_repo_pipeline_has_no_skipped_items` (122 lines plus 140's own pending round). Paste the pytest line as printed.
8. 6a/6b/numpy are not re-run. The cap value and the launcher do not change. Only the refusal test for an inherited limit changes, and real runs here inherit RLIM_INFINITY or 3,072,000,000, which both rounds accept.
9. `python3 scripts/check_pipeline.py`: paste the line for 140.

### Rule trace (round 3 additions)
| 03 rule or 06 finding | Plan line, or DROPPED: <reason> |
|---|---|
| Decision 5: an inherited hard limit below the cap is refused, an equal or unlimited one runs (06 r2 P6: a 3.11 read of 2^64-2 as -2 was refused) | R3-C1 code line; `[neg2]` runs, cap_hard_zero and cap_hard_below are refused, `[equal]` and `[infinity]` run; docstring c12 |
| R2-C4 `equivalent: _cap_problem/cmp@+10.1:gt` (06 r2 P6) | DROPPED: the key no longer exists after R3-C1, and its input is pinned by `[neg2]` |
| R2-C2 step 2 claim: a missing MUTANTS_RECORD at configure fails closed (06 r2 P7, X1) | R3-C2 F10; claim reworded to what F10 pins (c13); X1 hand row |
| 06 r2 P8: re-run cp07's replacement keys and X1, full key table in the last run section | Tests and checks 5-6 |
| Missing input: inherited hard limit read as negative (unlimited, or 2^63 or more) | `[neg2]`, `[infinity]` |
| Missing input: MUTANTS_RECORD absent at configure | F10 |
| Rule the person follows (001) | none changed; no rule text update |

### Guardrail tests (round 3; adds to round 2's block)
- Feasibility: round 3 adds no filter or limit rule. The default cap and its dated counts are unchanged.
- Missing inputs: a negative hard limit → `[neg2]`; a zero hard limit → cap_hard_zero; MUTANTS_RECORD absent at configure → F10.
- Compound checks: as round 2, with the `_cap_problem` keys from R3-C1 and three `equivalent:` lines.
- Info rows: none. Guard flags: none.
- Mutant ids: round 2's list with cp07 removed, plus Z1, Z2 and X1. I2/I3 copy the count from the runner's ROWS lines (item 122).

### Expected result (round 3)
- `_cap_problem` refuses only a non-negative hard limit below the cap. On Python 3.11 under `prlimit --as=2^64-2`, `_cap_problem(3072000000)` is None.
- tests/test_mutants.py gains `[neg2]`, cap_hard_zero and F10. `[neg2]` fails on round 2's mutants.py.
- Every `_cap_problem` key row, Z1, Z2, X1 and cc1 is KILLED at the round 3 sha. The rest of the row set is as round 2. `conjuncts.py --check` on 05 exits 0 for all six functions, with three `equivalent:` lines.
- Full suite: 1749 passed and 1 skipped. The only failure is the known one.
- No file under ccbot/ or config/ changes. scripts/_mutants_rec.py does not change.

### Recurring issues checked (round 3)
I re-read logs/recurring-issues.md on 2026-12-09 and checked this section against each OPEN or ESCALATED entry:
- RI-001 (ESCALATED): no new filter or window rule. The one "always" claim in round 2, "a real getrlimit returns -1 or a non-negative int", is withdrawn. The new check does not depend on it, and its edge inputs (-2, -1, 0, cap-1, cap) are each a fixture.
- RI-014 (OPEN): the new legs use the existing fixture repo, and F10 is a unit test. No command depends on clone depth.
- RI-016 (OPEN): every row is re-run at the round 3 sha, and none is carried. The one non-holding equivalent (cp07) is gone, and the one unpinned fail-closed claim (X1) is pinned.
- RI-017 (OPEN): this section adds no HTML comment.

Also checked (GUARDED):
- RI-002: a negative hard limit is not missing data that gets turned into a value. Each value has one meaning: RLIM_INFINITY, or a real limit of 2^63 or more (research 9). An unreadable limit is still `memory cap not supported`. The X1 shape (a defaulted record path) is now killed by F10.
- RI-006: ROWS and BASE are copied, never typed.
- RI-007: nothing is committed by I1.
- RI-008: the bug is 3.11-only. Check 2(b) runs on python3.11, and py_compile runs on 3.11.
- RI-012: no text matching is added.
- RI-015: the env line goes on every run.
- RI-018: the only full-suite failure is the known 122 line.

Sources (round 3):
- https://github.com/python/cpython/issues/137044 (getrlimit reads 18446744073709551614 as -2; RLIM_INFINITY is typically -1), read 2026-12-09 through the mirror https://dr.molodetz.nl/_proxy/https/github.com/python/cpython/issues/137044
- work/140/06-verification.md round 2, Problems 6-8 (I3's prlimit measurement on 3.11 and 3.13.18, and the X1 probe)
- scripts/conjuncts.py rule c and T1 (the expected keys)

Log fields: FIT WITH CHANGES | 2 files planned
