# 04 Build plan - 146
Fit verdict: FIT WITH CHANGES

Fit check. This is tooling only: no ticker, screen, order or sizing effect, so the ~$3k account and the 001 strategy rules are untouched. No rule the person follows changes (no slack, tolerance or cap). Existing code: the change is local to scripts/probe_guardrails.py (L173-183 run_pytest, L242-264 _baseline, L267-322 _run_probe, L325-411 main/_probe_all) and its test file. scripts/mutants.py imports only junit_key, read_junit and JunitError from it (scripts/mutants.py L39-43), and all three stay unchanged, so there is no conflict. Option (a) from 03 is kept. These are the changes to 03 (details are in the sections below):
- C1. Two missing-input cases had no absent-case test in 03's map. One is an excluded id that matches nothing in the file (03 Missing inputs row 4, "Nothing to deselect"). The other is pytest's prefix matching on 9.1.1. I add fixtures k7 (prefix) and k8 (no match). The orchestrator measured pytest 9.1.1 on 2026-12-05, but 03 relied on 9.0.x source. These two fixtures measure both behaviours on the installed version and do not assume them.
- C2. The `target excluded` check uses pytest's own rule, `target.startswith(id)`, not equality. A parametrized or longer-named target that a prefix deselects then gets the named reason, not `target not found`. Fixture k7 and mutant M5 pin this.
- C3. The pin test also asserts the file-part count from 03's Feasibility (5 of 10 shipped probes use tests/test_pipeline_check.py), and that no PROBES target starts with an excluded id (prefix, not only equality).
- C4. New test ids go from 7 to 9 (k1-k8 plus the pin), so step 5's suite arithmetic changes.

## Extra research (with sources)
1. I checked the pytest changelog from 9.0 to 9.1.1 for changes to --deselect and junit ([changelog](https://pytest.org/en/latest/changelog.html), read 2026-12-05). The 9.0.1 to 9.1.1 notes have no entry for `--deselect` or `pytest_collection_modifyitems`. 9.1.0 #14004 says "node-based matching instead of string prefix matching", but the full entry is about fixture registration (`FixtureDef` baseid / `nodeid` strings) and testpaths conftest scoping, not deselection. 9.1.0 #3850 says the `tests` attribute of `<testsuite>` "now always matches the number of `<testcase>` elements"; we read `<testcase>` only, so nothing changes for us. 9.2.0 (2026-10-27, newer than the installed 9.1.1) #14758 moves node ids to an internal `NodeId` dataclass, and says the public `nodeid: str` "stays fully backward compatible"; #9614 is a docs note that `session.items` excludes deselected tests. Conclusion: no documented change to `--deselect` prefix matching or silent no-match on 9.1.1. The entry text does not prove the behaviour, though, so C1's fixtures k7 and k8 measure it. If a later pytest drops prefix matching, k7 fails loudly (test_live runs and the baseline is dirty). It never fails silently. Release note page: [release 9.1.1](https://docs.pytest.org/en/stable/announce/release-9.1.1.html).
2. Edge case R3 missed (C1). With an excluded id that names no test, 03's `excluded id ran` check finds nothing. Under 9.0.x that is silent, and the baseline line says `deselected <id>`. Fixture k8 pins today's behaviour: pytest exits 0, the probe runs and HOLDS, and the line says only what was passed. The shipped dict is protected by the pin's `def <name>(` exactly-once check (step 2). A renamed live test at a later ref would show as `excluded id ran` (k6) if the deselect missed it. If the name changes and the old id matches nothing, that is k8, and the new name's failure makes the baseline dirty (ERROR), so it still fails closed.
3. Edge case (C2). pytest deselects by `nodeid.startswith(prefix)` (03 F15, 02 FOR 1, 9.0.x source). A target `...::test_live[1]`, or `...::test_live` under a shorter id, would be deselected and then reported as `target not found`, which is still an ERROR but the wrong reason. Using the same startswith rule names it `target excluded`.

## Files to create/change
1. scripts/probe_guardrails.py (change). Planned text. I2 builds it as written here, and any change of wording is a Deviation in 05, because the mutant anchors below are copied from these lines.
   - Module docstring: after the "Results come from pytest's exit code..." sentence, add 03 step 1g's sentence word for word: "Ids in BASELINE_EXCLUDE whose file part is the probe's test file are deselected in both the baseline and the mutant run and named on the baseline line; an excluded target, or an excluded id that still runs, is an ERROR; any other baseline failure is an ERROR (RI-018, item 146)."
   - After `RECORDED`, add:
     ```
     # Item 146 (RI-018): node ids deselected from a probe's baseline and mutant runs, applied only when the
     # part before the first `::` is the probe's test_file. Pinned whole by test_baseline_exclude_shipped.
     BASELINE_EXCLUDE = {
         "tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items":
             "reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and"
             " refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and"
             " LOOP LIMIT: 122; RI-018, item 146",
     }


     def applied_ids(exclude, test_file):
         """Item 146: the ids in `exclude` whose part before the first `::` is test_file exactly."""
         return [i for i in exclude if i.split("::", 1)[0] == test_file]
     ```
   - `run_pytest(wt, test_file, junit, timeout, deselect=())`: after the `cmd = [...]` statement, add the line `    cmd += [f"--deselect={i}" for i in deselect]`. Add to the docstring: "`deselect` ids go on the command line as --deselect=<id> (item 146; PYTEST_ADDOPTS stays stripped)."
   - `_baseline(wt, scratch, n, test_file, timeout, exclude)`:
     - `ids = applied_ids(exclude, test_file)` is the first line.
     - The run becomes `rc, timed_out, secs = run_pytest(wt, test_file, junit, timeout, deselect=ids)`.
     - Under the existing `if rc != 0 or bad:` add `else:` with these lines: `ran = [i for i in ids if junit_key(i) in results]` and `if ran:` / `problem = f"excluded id ran: {ran[0]}"`.
     - Before the print: `named = "".join(f"; deselected {i} ({exclude[i]})" for i in ids)`.
     - The print becomes `f"baseline {test_file}: {shown}{named}; {secs:.1f} s"`. With no applied id the line is byte-identical to today, so the existing `out.count("baseline tests/test_mod.py:") == 1` assertion is unaffected.
   - `_run_probe(p, wt, scratch, sha, n, timeout, baselines, modules, exclude)`:
     - After `tf = p["test_file"]`, add `ids = applied_ids(exclude, tf)`.
     - Pass `exclude` to `_baseline`.
     - After `base, problem = baselines[tf]`, add `if problem is None and any(p["target"].startswith(i) for i in ids):` / `problem = "target excluded"`. The existing `if problem is None:` target-status block follows unchanged.
     - The mutant run becomes `rc, timed_out, _ = run_pytest(wt, tf, junit, timeout, deselect=ids)`.
   - `main(argv=None, probes=PROBES, exclude=BASELINE_EXCLUDE)` passes `exclude` to `_probe_all(probes, args, wt, scratch, sha, t_start, exclude)`, which passes it to `_run_probe`.
   - Unchanged: `classify`, `read_junit`, `junit_key`, `JunitError`, `_counts`, `_bad_lines`, `_recorded_marker`, PROBES.
2. tests/test_probe_guardrails.py (change).
   - FILES gains `tests/test_known.py` and `tests/test_known_bad.py`, exactly as 03 step 2 lists them. Both import `from pkg import mod`.
     - test_known: `test_ok` and `test_also` assert `mod.f() == 1`; `test_live` does `assert False`.
     - test_known_bad: `test_ok` asserts `mod.f() == 1`; `test_live` and `test_bad` do `assert False`.
   - Effect on existing tests: they do not glob FILES, and `test_mixed_run_reports_every_probe` names its files, so adding the two files changes none of them. `_hashes` covers all files, and that still holds.
   - Helper `_main_x(root, capsys, probes, exclude)` calls `pg.main(["--repo", str(root)], probes=probes, exclude=exclude)` and returns `(code, out)`. Existing `_main` is unchanged, so the shipped dict applies there. It does not apply to any fixture file, because none is tests/test_pipeline_check.py.
   - New `test_baseline_exclude_cases`, parametrized with ids k1-k8 (one `main()` call per case, 03 FOR 2 fix 2), plus `test_baseline_exclude_shipped`. Exact expectations are in Tests and checks.

Not changed (out of scope, 03 Not in scope): scripts/mutants.py, tests/test_pipeline_check.py, scripts/check_pipeline.py, logs/recurring-issues.md, anything under ccbot/, config/, .claude/ or templates/.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Fixture cases. The default probe is `_probe(...)`: file pkg/mod.py, anchor `return 1`, replacement `return 2`. Each case asserts its substrings in `out` or in `_line(out, <id>)`, and its exit code.

| Case | Probe | exclude | Expected |
|---|---|---|---|
| k1 | test_file tests/test_known.py, target tests/test_known.py::test_ok | {"tests/test_known.py::test_live": "fixture"} | out has `baseline tests/test_known.py: 0 failed, 2 passed, 0 errors, 0 skipped; deselected tests/test_known.py::test_live (fixture); `. Probe line has `2 failed, 0 passed, 0 errors, 0 skipped` and `HOLDS`. `test_known::test_live` not in out. Exit 0 |
| k2 | as k1 | {"tests/test_mod.py::test_live": "other file"} | Line has `ERROR (baseline: exit 1, 1 failed, 2 passed, 0 errors, 0 skipped)`. The baseline line has no `deselected`. Exit 1 |
| k3 | test_file tests/test_known_bad.py, target ::test_ok | {"tests/test_known_bad.py::test_live": "fixture"} | `ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)`. `    FAILED tests.test_known_bad::test_bad` is in out; `FAILED tests.test_known_bad::test_live` is not. Exit 1 |
| k4 | test_file tests/test_known.py, target tests/test_known.py::test_live | as k1 | `ERROR (baseline: target excluded)` and `pytest not run`. Exit 1 |
| k5 | test_file tests/test_red.py, target tests/test_red.py::test_bad | {"tests/test_red.py::test_ok": "fixture"} | `ERROR (baseline: exit 1, 1 failed, 0 passed, 0 errors, 0 skipped)`. Exit 1 |
| k6 | default `_probe` (tests/test_mod.py, target test_f) | {"tests/test_mod.py::test_g": "fixture"}. `monkeypatch.setattr(pg, "run_pytest", wrapper)`; the wrapper is `def wrapper(wt, test_file, junit, timeout, deselect=()): return real(wt, test_file, junit, timeout)`, with `real` captured before patching | `ERROR (baseline: excluded id ran: tests/test_mod.py::test_g)`. Exit 1 |
| k7 (C1/C2, prefix on installed pytest) | test_file tests/test_known.py, target tests/test_known.py::test_live | {"tests/test_known.py::test_li": "prefix"} | out has `baseline tests/test_known.py: 0 failed, 2 passed, 0 errors, 0 skipped; deselected tests/test_known.py::test_li (prefix); `. Line has `ERROR (baseline: target excluded)`. Exit 1 |
| k8 (C1, unmatched id on installed pytest) | default `_probe` | {"tests/test_mod.py::test_nosuch": "absent"} | out has `baseline tests/test_mod.py: 0 failed, 2 passed, 0 errors, 0 skipped; deselected tests/test_mod.py::test_nosuch (absent); `. Probe line has `1 failed, 1 passed` and `HOLDS`. Exit 0 |

Each case also asserts `_worktrees(root) == 1`.

Fixture traces (Self-check; k1-k6 are 03's):
- k7: deselect prefix `::test_li` drops test_live (prefix match), so 3 - 1 = 2 run and both pass, rc 0. The dirty check passes. `junit_key("tests/test_known.py::test_li")` = ("tests.test_known", "test_li"), which is not in the results, so nothing ran that was excluded. The target `...::test_live` starts with `...::test_li`, so the result is `target excluded`.
- k8: no test matches, so all 2 run and pass, rc 0. ("tests.test_mod", "test_nosuch") is not in the results. The target test_f passed, so the probe runs. Under `return 2`, test_f fails and test_g passes: 1 failed, 1 passed, HOLDS, exit 0.

`test_baseline_exclude_shipped` (git-free) asserts:
- `pg.BASELINE_EXCLUDE == {"tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items": <exact reason string>}`, whole-value equality (RI-012).
- For each id:
  - `(REPO / file).is_file()`.
  - `text.count(f"def {name}(") == 1`.
  - `re.findall(r"def " + re.escape(name) + r"\w", text) == []`.
  - `not any(p["target"].startswith(i) for p in pg.PROBES)`.
  - `"RI-018" in reason and "146" in reason`.
- `sum(p["test_file"] == "tests/test_pipeline_check.py" for p in pg.PROBES) == 5` (C3; 03 Feasibility).
- `pg.applied_ids(pg.BASELINE_EXCLUDE, "tests/test_pipeline_check.py") == [the id]` and `pg.applied_ids(pg.BASELINE_EXCLUDE, "tests/test_mod.py") == []`.

Checks I2 runs and pastes in 05 (each with the env line, RI-015):
1. `python3 -m pytest --version`. The orchestrator measured 9.1.1 on 2026-12-05; I2 pastes its own reading.
2. `python3 -B -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py`: all pass. Expected: the existing count + 9.
3. Mutants (03 step 3): `scripts/mutants.py --ref <build sha> --paths tests/test_probe_guardrails.py --rows <rows.json>`. BASE must exit 0 with the same ids on every row (RI-016). Paste the `Mutant base:` and `Mutant rows:` lines, copying the count from the ROWS line and not typing it. Row anchors are copied from the built lines in Files 1:

| Row | Anchor | Replacement | Expected killed by |
|---|---|---|---|
| M1 | `    cmd += [f"--deselect={i}" for i in deselect]` | `    cmd += []` | k1 (baseline dirty), k7 |
| M2 | `return [i for i in exclude if i.split("::", 1)[0] == test_file]` | `return list(exclude)` | k2 (line gains `deselected`) |
| M3 | `rc, timed_out, _ = run_pytest(wt, tf, junit, timeout, deselect=ids)` | `rc, timed_out, _ = run_pytest(wt, tf, junit, timeout)` | k1 (3 failed, not 2) |
| M4 | `if problem is None and any(p["target"].startswith(i) for i in ids):` | `if False:` | k4 (`target not found`), k7 |
| M5 | `any(p["target"].startswith(i) for i in ids)` | `p["target"] in ids` | k7 (`target not found`) |
| M6 | `        if rc != 0 or bad:` | `        if False:` | k3, k2, k5, existing f and s3 |
| M7 | `            if ran:` | `            if False:` | k6 (probe runs and HOLDS) |
| M8 | `BASELINE_EXCLUDE = {\n` | `BASELINE_EXCLUDE = {\n    "tests/test_mod.py::test_x": "x",\n` | pin |
| M9 | `named = "".join(f"; deselected {i} ({exclude[i]})" for i in ids)` | `named = ""` | k1, k7, k8 |
| M10 | `rc, timed_out, secs = run_pytest(wt, test_file, junit, timeout, deselect=ids)` | `rc, timed_out, secs = run_pytest(wt, test_file, junit, timeout)` | k1 (baseline dirty) |

If an anchor is not unique at the build sha, I2 lengthens it and records the change in 05. A survivor is a finding, not a pass.

4. The Done line (03 step 4), on a full clone (paste `git rev-parse --is-shallow-repository` = false, RI-014): `python3 scripts/probe_guardrails.py --ref origin/main`. Paste the `ref` line, the tests/test_pipeline_check.py baseline line and the TOTAL line.
5. Full suite: `python3 -B -m pytest -q -p no:cacheprovider`. Expected: passed = parent passed + 9. The only allowed failure is test_repo_pipeline_has_no_skipped_items (already failing on the parent). tests/test_mutants.py passes. Paste the pytest line as printed.
6. `python3 scripts/check_pipeline.py`: paste the line for 146.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1a BASELINE_EXCLUDE constant with reason (live state, refs/stash, not a target, 122, RI-018, 146) | Files 1, BASELINE_EXCLUDE; pinned by test_baseline_exclude_shipped (whole equality) |
| Step 1b run_pytest `deselect=()`, one `--deselect=<id>` per id, PYTEST_ADDOPTS stays stripped | Files 1, run_pytest; k1, M1; existing test_child_env_disables_bytecode_writes unchanged |
| Step 1c file-part filter, exact string, no path rewriting; same ids to baseline and mutant run | Files 1, applied_ids, used in _baseline and _run_probe; k2 and M2 (filter), k1 and M3/M10 (both runs) |
| Step 1d baseline line `; deselected <id> (<reason>)` per id, none when none apply | Files 1, `named`; k1, k7, k8 (present), k2 (absent), M9 |
| Step 1e order: timeout/exit/no junit -> dirty -> excluded id ran -> target excluded -> target not found/status | Files 1 _baseline (else-branch after dirty) and _run_probe (target excluded before status); k3, k6, k4, existing e/s2; M6, M7, M4 |
| Step 1e `target excluded` (changed, C2: startswith, pytest's rule) | Files 1 _run_probe; k4, k7; M4, M5 |
| Step 1f main(..., exclude=BASELINE_EXCLUDE) passes the dict down | Files 1 main/_probe_all/_run_probe; `_main_x` in every k case |
| Step 1g docstring sentence | Files 1, docstring, word for word from 03; every clause is matched to a fixture in 03 Self-check rows "New docstring clause" (k1, k2, k4, k6, k3) |
| Step 1: classify/read_junit/junit_key/JunitError unchanged (mutants.py imports) | Files 1 "Unchanged"; check 5 (tests/test_mutants.py passes) |
| Step 2 FILES test_known.py, test_known_bad.py | Files 2 |
| Step 2 k1-k6 | Tests and checks, fixture table k1-k6 |
| Step 2 pin (equality, exists, def once, no `\w` longer name, not a target, reason has RI-018 and 146) | test_baseline_exclude_shipped; "not a target" widened to startswith (C3) |
| Step 2 existing tests unchanged; f and s3 still pass | Files 2 (the shipped dict does not apply to fixture files); check 2 |
| Step 2 count "7 new test ids" | Changed (C4): 9 (k1-k8 + pin); check 2 and check 5 use 9 |
| Step 3 mutants M1-M7 of 03 | Tests and checks 3. Mapping 03 -> 04: M1 -> M1 (and M10 at the baseline call site), M2 -> M2, M3 -> M3, M4 -> M4, M5 -> M6, M6 -> M7, M7 -> M8. Added M5 (startswith) and M9 (named line). The anchors are written out above, from the planned lines |
| Step 4 Done line on a full clone, pasted ref/baseline/TOTAL, pytest version | Tests and checks 1 and 4 |
| Step 5 full suite, only the pre-existing failure, tests/test_mutants.py passes | Tests and checks 5 (+9) |
| Missing inputs: baseline junit absent -> `no junit result` | Unchanged code path; existing test_classify_missing_or_bad_junit and the baseline `l` case (pytest exit 4) |
| Missing inputs: entry for another file -> not applied | k2 |
| Missing inputs: excluded id not matched but runs -> `excluded id ran` | k6 |
| Missing inputs: excluded id absent at ref -> `deselected <id>` only, no pass claimed | k8 (added, C1) |
| Missing inputs: target is excluded -> `target excluded` | k4, k7 |
| Missing inputs: shallow clone | Check 4 pastes is-shallow = false |
| Missing inputs: pytest version not recorded | Check 1; k7/k8 decide the behaviour on whatever version runs |
| Not in scope: scripts/mutants.py `BASELINE_EXCLUDE` reuse; option (c) parked state | DROPPED: out of scope per 03 and the orchestrator (person's rule against self-made follow-ups; A1 may note it for the person) |
| Rule the person follows (001 slack/tolerance/cap) | none changed; no rule text update needed |

## Guardrail tests
- Feasibility: file-part filter applies to 5 of 10 shipped probes (03, PROBES L63-99, cf59d3b) → test_baseline_exclude_shipped `sum(...) == 5`. Excluded id matches exactly 1 def → the pin's `count == 1` and the `\w` findall. 0 of 10 targets excluded → the pin's startswith check. 818 -> 817 at the probed ref → measured in check 4 (paste).
- Missing inputs: other-file entry → k2; excluded id that runs → k6; excluded id that matches nothing → k8; excluded target → k4, k7; missing junit → existing classify and `l` tests; shallow clone → check 4 flag paste.
- Compound checks: scripts/probe_guardrails.py::_baseline, ::applied_ids and ::_run_probe → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py scripts/probe_guardrails.py <function> and of the same command with --check 05. Each printed key gets one mutant row (first cell = the key) with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125). The hand rows M1-M10 above are kept in addition.
- Info rows: `(live differs)` on any of the 5 tests/test_pipeline_check.py probes in check 4 is information (item 082). Their recorded failed counts are from 078/082 and need not match. The text it supports: 03 step 4 last sentence. Any measured baseline line that differs from 03 step 4's predicted text (other than the sha and the passed count on a moved ref) is a Deviation that goes back to R3 (item 119).
- Guard flags: none. No tuple of flags or overrides is added.
- Mutant ids: M1, M2, M3, M4, M5, M6, M7, M8, M9, M10, plus the conjuncts.py key rows. I2/I3 copy the count from the runner's ROWS line.

## Expected result
- tests/test_probe_guardrails.py: all pass, with 9 new ids (k1-k8, pin).
- Every hand mutant M1-M10 is KILLED with BASE exit 0 and the same ids on every row.
- `python3 scripts/probe_guardrails.py --ref origin/main` (full clone, at cf59d3b) prints `baseline tests/test_pipeline_check.py: 0 failed, 817 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's ...)` and `TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error`, exit 0. If origin/main moved, the passed count is that ref's count minus 1, with 0 failed.
- Full suite: parent passed + 9; the only failure is test_repo_pipeline_has_no_skipped_items (pre-existing, 122 parked). That failure still shows in the full suite and in check_pipeline. Only the probe baseline deselects it, so A1 still sees 122's state.

## Recurring issues checked
Checked against every open or ESCALATED entry in logs/recurring-issues.md (read 2026-12-05):
- RI-001 (ESCALATED): every filter has a dated non-zero count with a pinning test (Guardrail tests, Feasibility). The file-part filter count of 5 is now pinned in a test, not only stated (C3).
- RI-014 (OPEN): check 4 requires a full clone with the flag pasted. Fixtures use fresh `git init` repos.
- RI-016 (OPEN): check 3 runs through mutants.py on tests/test_probe_guardrails.py only. That file does not include the live test, so a clean BASE is reachable. Same ids on every row; a kill counts only on an id that passed in BASE. Within probe_guardrails itself, the same deselect goes to both runs (M3, M10).
- RI-017 (OPEN): this file has no HTML comments; no edit to logs/recurring-issues.md, templates/ or .claude/.
- RI-018 (OPEN): this item. Guardrail = Files 1-2 plus the mutants. A1 decides GUARDED.
- Also checked (GUARDED):
  - RI-002: unknowns are named ERRORs and never read as passes (k4, k6, k7). k8 states only what was passed.
  - RI-006: mutant count is copied from the ROWS line, not typed.
  - RI-007: FULL scope; I1 writes no code.
  - RI-009: probe edits stay in the TemporaryDirectory worktree; `_worktrees == 1` in every k case.
  - RI-010: the log line goes through `--log`, as below.
  - RI-012: whole-dict equality; ran-check by junit key, not text.
  - RI-015: env line per run in checks 2-5.

Log fields: FIT WITH CHANGES | 2 files planned
