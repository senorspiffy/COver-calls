# 01 Research brief - 141
## Question
request.md (BUG, FULL, RI-015 near misses) names three ways bytecode is still written outside the item-107 env guard. Each of the three gets a guardrail:
- (A) `python3 -I` drops PYTHONDONTWRITEBYTECODE and PYTHONPYCACHEPREFIX (131 A1 F1). Guardrail: the i2/i3/a1 agent texts require `-B -X pycache_prefix=<dir>` on every `-I` command, pinned by a test.
- (B) scripts/mutants.py loads probe_guardrails.py on import and writes its pyc (137 A1 F1). Guardrail: `sys.dont_write_bytecode = True` before the load, plus a test that a run leaves no new pyc.
- (C) tests/conftest.py `no_child_bytecode` is autouse but function-scoped, so a session or module fixture that spawns a child misses it (137 A1 F2). Guardrail: a static test.

Also given as evidence: 133 I2 ran `py_compile` without the guard and wrote a pyc.

This brief asks:
- Which Python and pytest behaviours does each guardrail rest on?
- What does the code look like now, after 140?
- Where could each guardrail fail open or have side effects?

Prior work read first:
- logs/recurring-issues.md: RI-015 in full, plus RI-008 and RI-016.
- work/107, 126, 131, 133, 137 and 140 (request, 01, 03, 05/06 and 07 where relevant).
- logs/audit/2026-12-01-131.md L183-195 and logs/audit/2026-12-01-137.md L147-182.
- tests/conftest.py, tests/test_stale_bytecode.py, tests/test_pipeline_check.py L5799-5829 and L6273-6283/L6489-6492.
- scripts/mutants.py and scripts/_mutants_rec.py at the main checkout (post-140), read 2026-12-09.
- .claude/agents/i2-builder.md, i3-verifier.md, a1-auditor.md and .claude/commands/run-item.md.

Scratch dir: /tmp/scratch/r1-141-r1-sv2_jy8p (given by the orchestrator; not used, because R1 has no shell).

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### Python: what each flag and variable does
- Y1. `-B`: "If given, Python won't try to write `.pyc` files on the import of source modules." [https://docs.python.org/3/using/cmdline.html]
- Y2. PYTHONDONTWRITEBYTECODE: "If this is set to a non-empty string, Python won't try to write `.pyc` files on the import of source modules. This is equivalent to specifying the `-B` option." [https://docs.python.org/3/using/cmdline.html]
- Y3. `-I`: "Run Python in isolated mode. This also implies `-E`, `-P` and `-s` options. In isolated mode, Python ... ignores all `PYTHON*` environment variables". `-E`: "Ignore all `PYTHON*` environment variables". [https://docs.python.org/3/using/cmdline.html] So under `-I` or `-E`, both item-107 variables are ignored. The repo already pins this: `_child_flag(None, "-I") == "False"` and `-E` gives the same (tests/test_stale_bytecode.py L93-94) [repo file].
- Y4. `-X pycache_prefix=PATH` "enables writing `.pyc` files to a parallel tree rooted at the given directory instead of to the code tree"; added in 3.8. PYTHONPYCACHEPREFIX "is equivalent to specifying the `-X pycache_prefix=PATH` option" [https://docs.python.org/3/using/cmdline.html]. 3.8 is below the project's `>=3.10` (RI-008), so this is fine.
- Y5. The cmdline page does not say whether `-X` options apply under `-I` [https://docs.python.org/3/using/cmdline.html]. `sys.pycache_prefix` "is initially set based on the value of the `-X` `pycache_prefix=PATH` command-line option or the `PYTHONPYCACHEPREFIX` environment variable (command-line takes precedence)" [https://docs.python.org/3/library/sys.html]. Measured in the repo: under `-I`, the env-only form prints `False None`, and `python3 -I -B -X pycache_prefix=<pyc dir>` prints `True <pyc dir>` [logs/audit/2026-12-01-131.md L183-184, repo file]. On Python 3.10/3.11 this is UNVERIFIED (131 A1 measured 3.13 only).
- Y6. `sys.pycache_prefix`: Python writes .pyc files "to (and read them from)" the prefix tree; "Any `__pycache__` directories in the source code tree will be ignored" [https://docs.python.org/3/library/sys.html]. So the prefix, not `-B`, is the part that stops a stale in-tree pyc being read (RI-015 root cause).
- Y7. `sys.dont_write_bytecode` is "initially set ... depending on the `-B` command line option and the `PYTHONDONTWRITEBYTECODE` environment variable, but you can set it yourself to control bytecode file generation" [https://docs.python.org/3/library/sys.html]. So setting it at run time is documented (guardrail B).
- Y8. The docs say nothing about assigning `sys.pycache_prefix` at run time. The entry speaks only of its initial value [https://docs.python.org/3/library/sys.html]. CPython's `cache_from_source` reads `sys.pycache_prefix` at call time (`if sys.pycache_prefix is not None:`) [https://raw.githubusercontent.com/python/cpython/main/Lib/importlib/_bootstrap_external.py]. Whether that holds on every supported version is UNVERIFIED: that is main-branch source, not 3.10-3.13. Do not build on it.

### Python: what an `exec_module` load reads and writes
- Y9. scripts/mutants.py L59-63 (post-140) does `spec_from_file_location("probe_guardrails", <scripts>/probe_guardrails.py)`, `module_from_spec` and `_spec.loader.exec_module(_pg)` at module level, before `main()` [repo file]. The request and 140's 03/04 name this block as "L39-43", the pre-140 lines. 140 left it untouched and noted "141 owns those" (scripts/mutants.py L199; work/140/04-build-plan.md L64) [repo files].
- Y10. `spec_from_file_location` fills the spec "by making use of loader APIs"; SourceLoader's optional methods "allow the loader to work with source and bytecode files" [https://docs.python.org/3/library/importlib.html]. In CPython `SourceLoader.get_code` reads an existing pyc (`data = self.get_data(bytecode_path)`, `_validate_timestamp_pyc(data, source_mtime, st['size'], ...)`). It writes only `if (not sys.dont_write_bytecode and bytecode_path is not None and source_mtime is not None)` [https://raw.githubusercontent.com/python/cpython/main/Lib/importlib/_bootstrap_external.py]. Consequence: `sys.dont_write_bytecode = True` before `exec_module` stops the write (request's Done line). The runner process still reads a matching stale `scripts/__pycache__/probe_guardrails.*.pyc` if one exists (same root cause as RI-015).
- Y11. Inference (not run): a load that neither reads nor writes bytecode is `compile(source_text, path, "exec")` and then `exec` into the `module_from_spec` module. The builtin `compile` is what tests/test_safety.py L123-127 already uses so that it leaves no pyc [repo file]. Whether this beats the request's one-line form is for R2/R3. Its cost is that `junit_key`/`read_junit` come from a hand-built module, which tests/test_mutants.py may pin indirectly (UNVERIFIED, not grepped per test).
- Y12. Python "always recompiles and does not store the result for the module that's loaded directly from the command line" [https://docs.python.org/3/tutorial/modules.html] (re-cited from work/137/01 finding 13). So `python3 scripts/mutants.py` writes no mutants pyc, only the probe_guardrails pyc. That matches 137 A1's measurement: `mutants.py --help` unguarded leaves `scripts/__pycache__/probe_guardrails.cpython-313.pyc` [logs/audit/2026-12-01-137.md L147-166, repo file].

### Side effect of guardrail B inside the pytest process
- Y13. tests/test_mutants.py L21 loads scripts/mutants.py in process (`spec_from_file_location("mutants", ...)`) at test-module import, that is, during collection [repo file].
- Y14. pytest's assertion rewriter reads `write = not sys.dont_write_bytecode` in `exec_module` for each rewritten module, and `sys.pycache_prefix` in `get_cache_dir` [https://raw.githubusercontent.com/pytest-dev/pytest/main/src/_pytest/assertion/rewrite.py]. Inference: a module-level `sys.dont_write_bytecode = True` in mutants.py that is never put back stays True for the rest of the pytest session. Every test module imported after tests/test_mutants.py would then be rewritten without writing its pyc. The suite's behaviour would depend on collection order. Writing less is fail-safe, but nothing pins it. Saving the old value and restoring it in `try/finally` around `exec_module` keeps the change local. Checked on pytest main source only; 9.1.1 is UNVERIFIED.

### py_compile (133 I2 near miss)
- Y15. `py_compile.compile` writes to `cfile`, which "defaults to the PEP 3147/PEP 488 path" [https://docs.python.org/3/library/py_compile.html]. Its source computes `cfile = importlib.util.cache_from_source(file)` and writes with `_write_atomic`. It never references `dont_write_bytecode` [https://raw.githubusercontent.com/python/cpython/main/Lib/py_compile.py]. So `-B` and PYTHONDONTWRITEBYTECODE do not stop `python3 -m py_compile` (its purpose is to write the pyc). Only a pycache prefix moves the write, through `cache_from_source` (Y8). An agent rule that says "`-B`" alone would not have stopped 133's slip.
- Y16. The repo's own 3.10/3.11 check, `test_every_py_compiles_on_oldest_python`, uses builtin `compile(...)`, not py_compile [tests/test_safety.py L114-127, repo file]. RI-008's status line still says "I3 step 2 runs `python3.11 -m py_compile`" [logs/recurring-issues.md L113-115]. i3-verifier.md step 2 now names the test instead [.claude/agents/i3-verifier.md L13]. A manual 3.11 compile check can use the same `-c "compile(open(f).read(), f, 'exec')"` form and write nothing.

### Guardrail A: agent text as it stands
- Y17. The `-I` rule already exists once, only in run-item.md, inside item 138's ENV_FACT_RULE: "`-I` and `-E` make Python ignore every `PYTHON*` variable ... so a run under either keeps both variables on the command ..., adds `-B -X pycache_prefix=<pyc dir>`, and prints the item-107 check line under the same flags." It is pinned by `test_env_fact_rule_in_run_item` (exactly one whole line) [.claude/commands/run-item.md L23; tests/test_pipeline_check.py L6273-6283, L6489-6492, repo files].
- Y18. i2-builder.md, i3-verifier.md and a1-auditor.md contain no `pycache_prefix=<` and no `` `-I` `` (grep count 0; 1 in run-item.md) [repo files]. The item-107 BYTECODE sentence is pinned once in each of SCRATCH_FILES = run-item.md, i2, i3 and a1 by `test_bytecode_sentence_same_in_four_files` [tests/test_pipeline_check.py L5799-5829, repo file].
- Y19. Inference: if the `-I` clause is added to BYTECODE itself, run-item.md holds it twice (once in BYTECODE, once in ENV_FACT_RULE). The BYTECODE constant and its four-file pin would change. A separate `-I` sentence pinned in i2/i3/a1 (or in all four files, with ENV_FACT_RULE trimmed) avoids that. R2/R3 choose.
- Y20. A pin of agent text cannot show that a manual command followed it. All three 2026-11-30/12-01 near misses were manual commands (RI-015 L172). Text pins are the request's chosen guardrail, but the limit should be named in 05/06.

### Guardrail C: fixture scope
- Y21. pytest: "Higher-scoped fixtures are executed first ... those of higher-scopes (such as `session`) are executed before lower-scoped fixtures". "Autouse fixtures are executed first within their scope" [https://docs.pytest.org/en/stable/reference/fixtures.html]. So a session or module fixture is set up before the function-scoped `no_child_bytecode`. Any child it spawns at setup misses the variable (137 A1 F2 mechanism).
- Y22. Scopes are `function`, `class`, `module`, `package`, `session`. `scope` can be a callable ("dynamic scope", added 5.2) [https://docs.pytest.org/en/stable/how-to/fixtures.html]. A static check must treat a non-literal `scope=` as wider than function (fail closed).
- Y23. "it is fine for fixtures to use 'broader' scoped fixtures but not the other way round" [https://docs.pytest.org/en/stable/how-to/fixtures.html]. monkeypatch changes "will be undone after the requesting test function or fixture has finished" [https://docs.pytest.org/en/stable/how-to/monkeypatch.html]. `pytest.MonkeyPatch` "Can now also be used directly as `pytest.MonkeyPatch()`, for when the fixture is not available", and `MonkeyPatch.context()` is "Useful in situations where it is desired to undo some patches before the test ends" [https://docs.pytest.org/en/stable/reference/reference.html]. So a session-scoped autouse fixture can set the variable with `pytest.MonkeyPatch.context()` and need not request the function-scoped `monkeypatch`. The reference page lists no explicit scope for `monkeypatch`. Its function scope comes from the "undone after the requesting test function" text and is otherwise UNVERIFIED.
- Y24. Repo census (grep `scope=` in tests/, 2026-12-09): 6 wider fixtures. Two are session (conftest.py L37 `runs`, L52 `synth_a`) and four are module (test_realtest.py L71 `data_root`, L544 `bac`; test_report.py L13 `quick`, L86 `infeasible_csv`). No `class`/`package` scope and no callable scope. None of the six bodies calls subprocess or os.system/exec/spawn (bodies read) [repo files]. This matches 137/07 point 5: "0 of 6 wider fixtures spawn today". The count is from grep output; I1 should re-derive it with the test's own AST walk (RI-006).
- Y25. Inference: a static AST test over fixture bodies sees only direct calls. A wider fixture that calls a helper, or ccbot code, which then spawns is invisible to it. With 0 spawning fixtures today, the test passes without ever having been shown to fail, so it needs a synthetic positive case (a source string or temp file with a session fixture calling `subprocess.run` without the helper) that it flags. Also, "the child env helper" does not exist in tests/: the only env helpers are scripts/probe_guardrails.py `_child_env`, scripts/mutants.py `_child_env` and tests/test_stale_bytecode.py `_env` (which strips the variable on purpose) [repo files]. I1 must name or create the helper the rule points to.
- Y26. Alternative to C, or an addition to it: make the bytecode setting session-wide with a session-scoped autouse fixture using `pytest.MonkeyPatch.context()` (Y21, Y23). That covers indirect spawns by construction. Risks:
  - The setting runs after any session fixture that a plugin or another conftest orders first. Y21 orders autouse first only "within their scope", so that ordering is UNVERIFIED across conftests.
  - test_probe_guardrails.py L327 `monkeypatch.delenv("PYTHONDONTWRITEBYTECODE")` must still delete and restore. Function monkeypatch restores to the session value, which is UNVERIFIED (not run).
  - test_conftest_sets_no_bytecode_without_outer_env (tests/test_stale_bytecode.py L97-108) pins that conftest, not the outer env, sets the variable, and must still pass.

### Other unguarded writers outside pytest (scope note, not in the request)
- Y27. Scripts that import a repo module when run as a script also write a pyc when run without the guard:
  - commit_step.py L50-51 `from check_pipeline import LOG_LINE`, at module level, on every commit_step run.
  - check_handoff.py L62-63 and conjuncts.py L127-128 `import check_pipeline`.
  - recap_check.py L32 `from ccbot import expiries` (into ccbot/__pycache__).
  - make_synthetic.py L2.

  [repo files; mechanism Y10, Y12]. Guardrail B covers mutants.py only. Whether the Done line ("a mutants.py run leaves no new .pyc under scripts/") should widen to these, or they go to a follow-up item, is for R2/R3. commit_step.py runs in every step, so its check_pipeline pyc is the commonest stray (inference, not measured).

## Numbers used (show the math)
- Wider-scoped fixtures: conftest.py 2 (session) + test_realtest.py 2 (module) + test_report.py 2 (module) = 6. Spawning: 0 of 6 (Y24).
- Agent files holding a `-I` rule today: run-item.md 1, i2 0, i3 0, a1 0. That is 1 of 4 SCRATCH_FILES (Y17, Y18).
- Near misses in the request: 131 A1 (`-I`), 137 A1 (mutants.py import), 133 I2 (py_compile) = 3, all counted as "near miss, not counted" under RI-015 (Occurrences: 0) [logs/recurring-issues.md L172-176]. Date note: the request says "2026-11-30". The A1 evidence files are dated 2026-12-01 (logs/audit/2026-12-01-131.md, -137.md), on the daily-fixes/2026-11-30 run.

## Fit for a ~$3k account
This is tooling and process text only: scripts/mutants.py, tests/conftest.py, tests/ and .claude/agents/*.md. No ccbot/, config/, broker, order, premium, assignment, dividend, tax, commission or liquidity path changes, so the $3k limits do not apply. The benefit is indirect. The mutant kills that back the bot's fail-closed guardrails (RI-002 and others) cannot come from stale bytecode (RI-015).

## Open questions
1. Guardrail B form (Y10, Y11, Y14):
   - (a) The request's `sys.dont_write_bytecode = True` before `exec_module`. It stops the write but still reads a stale pyc.
   - (b) (a) with the old value restored in `try/finally`, so the pytest process in tests/test_mutants.py is not changed for later imports.
   - (c) A bytecode-free load using builtin `compile` + `exec`.

   Which one? Whichever is chosen, the test must strip both PYTHONDONTWRITEBYTECODE and PYTHONPYCACHEPREFIX from the child env (the conftest fixture sets the first; an outer prefix would move the pyc out of the tree), or it passes for the wrong reason. It should also run in a temp copy of scripts/ so that the repo's scripts/__pycache__ is never written. Should it also cover `python3 -I scripts/mutants.py --help` (the env plays no part there)?
2. Guardrail A placement (Y17-Y19): extend BYTECODE in all 4 files, or add a separate pinned `-I` sentence in i2/i3/a1? In the second case, is run-item's ENV_FACT_RULE kept as is? Should the sentence also say that `-B` does not stop `python3 -m py_compile` (Y15) and point to the builtin-compile form (Y16)?
3. Guardrail C (Y24-Y26): a static AST test (it misses indirect spawns and needs a synthetic positive case), a session-scoped autouse fixture, or both? Which helper does the static rule require (none exists in tests/)?
4. Scope of the Done line (Y27): only mutants.py, or also commit_step.py, check_handoff.py, conjuncts.py and recap_check.py, which also write pyc when run unguarded?
5. RI-008: should the RI-015/RI-008 text that says "`python3.11 -m py_compile`" be updated, since py_compile writes regardless of `-B` (Y15, Y16)? That goes to A1 on main, because fix branches don't edit logs/recurring-issues.md (item 036).
