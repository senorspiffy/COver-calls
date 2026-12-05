# 01 Research brief - 146
## Question
`scripts/probe_guardrails.py --ref origin/main` (cf59d3b, 2026-12-05) gives `10 probes, 5 hold, 0 not held, 0 anchor missing, 5 error`. All 5 errors are probes whose `test_file` is `tests/test_pipeline_check.py`. They error because that file's baseline has one failure, `test_repo_pipeline_has_no_skipped_items`, which fails on a known line the person accepted (item 122 parked, 2026-12-05). There are three ways to fix this:
- (a) deselect the live-repo test by node id from the probe's baseline and mutant runs;
- (b) judge the baseline on the probe's target test only;
- (c) teach the live-repo test about person-parked items.

For each option, which one keeps the rules "a probe never HOLDs when its own target fails at baseline" and "an unknown baseline failure is still an ERROR", and what is its false-HOLD risk?

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Repo facts (file and line, read 2026-12-05 on branch daily-fixes/2026-12-05; no command was run):
1. `_baseline` sets a problem when `rc != 0` or there is any failed or errored testcase in the test file (scripts/probe_guardrails.py L256-259). `_run_probe` then returns `ERROR (baseline: <problem>)` for every probe on that file, before it checks the target (L306-314). Root cause confirmed as stated in work/146/request.md L14.
2. The target is checked only when the baseline has no problem. It must be `passed` at baseline, otherwise the result is `target not found` or `target <status>` and becomes an ERROR (L307-312). This is the "failing target at baseline never HOLDs" rule, and any fix must keep it.
3. `classify` gives HOLDS when the target is `failed` in the mutant run. It does not look at other failed tests (L159-163). It gives ERROR when any testcase is `error` (L156-158). So "unknown extra failure under mutation" today means: extra *failures* are listed but ignored, and extra *errors* are an ERROR.
4. 5 of the 10 PROBES use `tests/test_pipeline_check.py`: RI-007-064-work-py, RI-009-037-clash-line, RI-010-049-rules-line, RI-011-052-merge-tree, RI-006-082-suite (scripts/probe_guardrails.py L63-99). All 5 mutate `scripts/check_pipeline.py`. None of them targets `test_repo_pipeline_has_no_skipped_items` (also pinned by tests/test_probe_guardrails.py L299-309).
5. `test_repo_pipeline_has_no_skipped_items` (tests/test_pipeline_check.py L229-259) runs `REPO/scripts/check_pipeline.py` on a detached worktree of REPO's HEAD. It asserts `code == 0`, `"I3 FAIL: none"`, `"LOOP LIMIT: none"` and others. In a probe run, REPO is the probe worktree, so the test reads the probed commit's real work/ and logs/ state. While the 5 probes run, it also runs the *mutated* check_pipeline.py.
6. The same test calls `git stash list` on REPO (L238-245, "item 097: the HEAD worktree shares refs/stash"). In a probe worktree, its result therefore also depends on the stash of the person's main checkout, which is a second environment input besides main's pipeline state.
7. work/122/request.md L17-18: `## Parked (person, 2026-12-05)`: "`I3 FAIL: 122` and `LOOP LIMIT: 122` are known lines: not errors, not to be asked about again."
8. check_pipeline.py's state list (docstring L24-42) and its LOOP LIMIT rule (L44-59) have no "parked" state. L48-49 say a loop-limit line "is written only from the person's own words … a format check, not proof of who wrote it". Whether any code outside the docstring reads `## Parked` is UNVERIFIED: I could not grep, so I read only L1-150 of check_pipeline.py.
9. RI-016's guardrail (124, scripts/mutants.py) requires a BASE row that exits 0, and a kill counts only on an id that passed in BASE (logs/recurring-issues.md RI-016, L178-181). Today's probe baseline rule follows the same principle.
10. Existing probe tests: tests/test_probe_guardrails.py. Fixture probe `f` (test_red.py, target test_ok passes, test_bad fails) asserts `ERROR (baseline:` with `1 failed` (L117, L135). This pins today's whole-file rule, and options (a) and (b) both change how it is read. Fixture `s3` (strict XPASS gives a failed baseline, L166) also pins whole-file judging.

pytest behaviour:
11. pytest can deselect a test with `--deselect=item`, for example `--deselect=tests/foobar/test_foobar_01.py::test_a`, and "allows multiple `--deselect` options" [https://docs.pytest.org/en/stable/example/pythoncollection.html]
12. `-k` "will run tests whose *keywords* match the given expression (case-insensitive)". A test's keywords include its own name, its file and class names, and marker names. In the docs example, `-k 'MyClass and not method'` matches `TestMyClass` by part of its name [https://docs.pytest.org/en/stable/how-to/usage.html]. So `-k` is not an exact node-id match.
13. Exit code 0 means "All tests were collected and passed successfully", and 1 means "Tests were collected and run but some of the tests failed" [https://docs.pytest.org/en/stable/reference/exit-codes.html]
14. A deselected test writes no `<testcase>` to the junit XML. UNVERIFIED (not found in the docs read).
15. A `--deselect` node id that matches no collected test is silently ignored, with no error and no exit-code change. UNVERIFIED (not found in the docs read). If this is true, a renamed live-repo test would stop being deselected without anyone noticing. That fails loudly (the baseline goes back to ERROR), not open.

Option analysis (inference from findings 1-15; my reasoning, not measured):
16. **(a) Deselect by exact node id** (a named constant, e.g. `{node id: reason}`, passed as `--deselect` to both the baseline and the mutant run, and printed on the baseline line).
    - False-HOLD risk: none added. Target-at-baseline (finding 2) and `classify` (finding 3) are unchanged. Every other test in the file must still be clean, so an unknown baseline failure is still an ERROR.
    - If a probe ever targets an excluded id, the result is `target not found`, which is an ERROR (fails closed).
    - Cost: during probes, the live-repo test gives no information, but it is a state check, not a mutation detector. The full suite and A1's daily `check_pipeline.py` still run it.
    - Use `--deselect`, not `-k`, because of finding 12.
    - Guard against a stale id (finding 15): before the run, check that the excluded test's `def <name>(` exists in the test file. `test_shipped_probes_well_formed` already does this for targets (tests/test_probe_guardrails.py L289-291).
    - Matches the request's "or names each skipped baseline test" (request L19).
17. **(b) Judge the baseline on the target only** (allow any other baseline failure and name it).
    - False-HOLD risk: low for the target itself, because the target must still pass at baseline and fail under the mutant.
    - It breaks the request's rule "an unknown baseline failure must still be an ERROR" (request L7). Any new red test in the same file would be accepted silently, apart from a printed line.
    - It moves away from the RI-016 BASE rule (finding 9).
    - If paired with "no new failure besides target", it is order- and state-dependent: the live-repo test also fails under every check_pipeline mutant (finding 5), so "new failure" must be computed as mutant-failed minus baseline-failed per id.
    - It also loosens fixtures `f`/`s3` (finding 10) from ERROR to a run probe.
    - Safe only with a list of known ids, and then it is effectively (a) without deselection.
18. **(c) Teach the live test about `## Parked (person, <date>)`**.
    - No change to probe logic, so no false-HOLD risk in the probe.
    - It changes the RI-007 guardrail (check_pipeline/live test): any request.md with that heading would hide its item from `I3 FAIL` and `LOOP LIMIT`, and the heading is a format check, not proof the person wrote it (finding 8; same weakness noted for waivers in RI-012/105).
    - It does not remove the root cause. The next unrelated live-state failure blinds the same 5 probes again: a new SKIPPED item, an INCOMPLETE line, or a stash entry in the person's checkout (finding 6). That happens on exactly the days when main is red.
    - It is a policy change to the pipeline rules (person-facing). It is better as its own item if wanted.
19. Lowest-risk choice that meets every line of the request: (a). It keeps (1) the whole-file clean baseline for every test except a short, named, existence-checked exclusion list and (2) target-at-baseline. (c) can be offered to the person separately. It is not needed for 146.

## Numbers used (show the math)
- Probes on tests/test_pipeline_check.py: 5 of 10 (PROBES entries 5, 6, 7, 8, 10, L63-99). The other 5 (test_realtest x2, test_diff_reports, test_missing_inputs, test_webull_sandbox) held: 5 hold + 5 error = 10 (orchestrator's TOTAL line).
- Baseline of tests/test_pipeline_check.py at cf59d3b: 1 failed + 817 passed + 0 errors + 0 skipped = 818 testcases (orchestrator measurement).
- Expected baseline under (a) if nothing else changed: 818 - 1 deselected = 817, all passed, so `_baseline` has no problem. This is a prediction, not measured: whether the 5 probes then HOLD needs I2's run.
- Full suite on main: 1 failed + 1663 passed + 1 skipped = 1665 (orchestrator). The only failure is the same test.

## Fit for a ~$3k account
Tooling only: no trade, ticker, premium, tax or commission effect. Relevance: these probes are the daily evidence that guardrails RI-006/007/009/010/011 still hold on main. While 5 are ERROR, those guardrails are unchecked, not failed.

## Open questions
- Is `test_repo_pipeline_has_no_skipped_items` the only test in tests/test_pipeline_check.py that reads the live repo state, so it can fail on main's work/ or logs/ content? Tests that only read REPO's code or git metadata, such as `test_no_tracked_pycache` at L267-270, do not count. I read L1-519 only, so this is UNVERIFIED. I1 should grep for `REPO` in that file before fixing the exclusion list.
- Findings 14 and 15 (junit output for deselected tests, and an unmatched `--deselect`) are UNVERIFIED. I2 can measure both in the scratch fixture.
- How should the fixture tests read the exclusion list: as a `main(..., exclude=...)` parameter like `probes=`, or as a module constant that is monkeypatched? This is I1's call.
- Whether check_pipeline should get a person-parked state (option c) is the person's decision, not part of 146.
- Scratch dir /tmp/sp/r1-146-r1-c300jvni was not used: R1 has no shell.
