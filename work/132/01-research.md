# 01 Research brief - 132
## Question
How should two new cases in tests/test_mutants.py be written so that they kill A1's surviving rows on scripts/mutants.py (request 132; logs/audit/2026-11-30-124.md Findings and Follow-up 2)?
- a1: `if set(results) != set(base):` -> `if len(results) != len(base):` (scripts/mutants.py L242, `_row_verdict`)
- a5: `("conftest.py", "pyproject.toml")` -> `("conftest.py",)` (scripts/mutants.py L120, `_probed_files`)
Asked for: (g2) the row `def test_g():` -> `def test_g2():` on tests/test_mod.py gives `IDS CHANGED (-1 +1)`, exit 1; (d2) a fixture with a tracked pyproject.toml made stale by a post-checkout hook gives `STALE: pyproject.toml ...`, exit 2, no BASE.

Recurring issues read first: RI-016 (this item is its near miss, not counted), RI-012 (results from exit code and junit, never text substrings; the cases use `re.fullmatch` per line), RI-015 (no new bytecode concern: the cases run `mutants.main` in process like every other case), RI-001/RI-010 near miss 109 (expected output written without running it). The expected lines below come from reading the code at this checkout. They are NOT measured by me (no shell, item 072). I2 must run both cases unmutated and with a1/a5 before FIT.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Repo facts (code read at branch daily-fixes/2026-11-30):
- F1. `_row_verdict` checks the id set first: `if set(results) != set(base):` -> `IDS CHANGED (-{len(missing)} +{len(extra)})`, then prints `MISSING <id>` lines, then `EXTRA <id>` lines [scripts/mutants.py L242-245, L463-466, repo file].
- F2. The existing case (g) mutates `TABLE = (1, 2)` -> `TABLE = (1,)`, so the row has 5 ids against BASE's 6 and expects `g IDS CHANGED (-1 +0) | 0 failed of 5 ids` [tests/test_mutants.py L263-269, repo file]. Under a1 the lengths also differ (5 != 6), so the verdict, MISSING line and exit code are unchanged and (g) passes. That is why a1 survives [derived from L242 and L263-269; A1 measured `a1 SURVIVED | 0 failed of 63 ids`, logs/audit/2026-11-30-124.md L69, repo file].
- F3. The fixture test file holds exactly one `def test_g():` [tests/test_mutants.py L33, repo file], so the g2 anchor count is 1 and the row is not `ANCHOR MISSING` [scripts/mutants.py L412-414, repo file].
- F4. A row on `tests/test_mod.py` gets no module check: `_module_name` returns None unless every directory down to the file has an `__init__.py`, and the fixture has no `tests/__init__.py` [scripts/mutants.py L171-182; tests/test_mutants.py L27-40, repo files].
- F5. The probed files are the row files, every file under each `--paths` entry, and tracked `conftest.py` / `pyproject.toml` [scripts/mutants.py L98-121, repo file]. With the g2 row on tests/test_mod.py and the default PATHS (`tests/test_mod.py`, `tests/test_tab.py`), pkg/mod.py is NOT probed. So g2's head is `_head(root, ("tests/test_mod.py", "tests/test_tab.py"))`, not the default 3-file head. This is the same shape as 124 05 Deviation R2-b for (b2r) [work/124/05-build-report.md L788; tests/test_mutants.py L193, repo files].
- F6. BASE on the default PATHS is 6 ids, 5 passed, 1 skipped (`_base(root)` default) [tests/test_mutants.py L121-123, L131-138, repo file]. Junit keys for the fixture are `tests.test_mod::<name>` (case (a) expects `FAILED tests.test_mod::test_f`) [tests/test_mutants.py L137, repo file].
- F7. Under a1 with the g2 row: 6 == 6, so the id-set branch is skipped. No id failed, so `k` is empty and `base[(c, n)]` is never looked up (it is only read for failed ids, L247). rc 0 and no failed id -> `SURVIVED`, exit 0 [scripts/mutants.py L246-255, derived]. The g2 case expects `IDS CHANGED (-1 +1)` and exit 1, so it fails: a1 KILLED. A1's probe q1 (same row) measured `a1 KILLED | 1 failed of 3 ids` [logs/audit/2026-11-30-124.md L95-96, L102-103, repo file].
- F8. `files` is sorted before the hash loop, and the loop prints every file before it returns 2, so a STALE file in the middle is followed by the other FILE lines and no `CLEAN` line [scripts/mutants.py L121, L348-363, repo file].
- F9. Case (d) already uses the same mechanism (post-checkout hook in the fixture's `.git/hooks`, `_isolate` for global/system git config, STALE line at its sorted index, `head[:-1]` to drop CLEAN) [tests/test_mutants.py L68-80, L210-222, repo file].
- F10. The fixture has no pyproject.toml on purpose (C7): pyproject.toml and conftest.py are probed only when `git ls-tree` lists them, so the base fixture is not `NOT IN COMMIT` [work/124/04-build-plan.md L13; tests/test_mutants.py L4, repo files]. So d2 must add pyproject.toml only to its own fixture, with `monkeypatch.setitem(FILES, "pyproject.toml", ...)` as (b2) and (b2r) do for their extra files [tests/test_mutants.py L168, L174, L188, repo file].
- F11. Under a5 with the d2 fixture: pyproject.toml is not probed, so no STALE line. But the hook changed a tracked file, so `git status --porcelain --untracked-files=all` prints a line for it and the runner prints `DIRTY: <line>` and returns 2 [scripts/mutants.py L364-371, repo file; Y-column `M` = "work tree changed since index", https://git-scm.com/docs/git-status]. So under a5 the exit is still 2 and there is still no BASE line. A d2 test that checks only "exit 2, no BASE" does NOT kill a5. It must assert the `STALE: pyproject.toml ...` line (the full line list with `_expect`, as (d) does). The exact a5 output (`DIRTY:  M pyproject.toml`, two spaces) is my reading of the code, not measured: UNVERIFIED until I2 runs a5. A1's probe q5 measured `a5 KILLED | 1 failed of 3 ids` [logs/audit/2026-11-30-124.md L97-98, repo file].

External facts:
- X1. "Before Git invokes a hook, it changes its working directory to either $GIT_DIR in a bare repository or the root of the working tree in a non-bare repository." So a hook body `echo ... >> pyproject.toml` writes the worktree's root file [https://git-scm.com/docs/githooks].
- X2. post-checkout "is also run after git-clone, unless the --no-checkout (-n) option is used ... Likewise for git worktree add unless --no-checkout is used." The runner calls `git worktree add --detach -q <wt> <sha>` with no `--no-checkout` (scripts/mutants.py L332, repo file), so the fixture hook runs on the runner's worktree [https://git-scm.com/docs/githooks].
- X3. "By default the hooks directory is $GIT_DIR/hooks, but that can be changed via the core.hooksPath configuration variable", and hooks without the executable bit are ignored. Hence `_isolate` (empty GIT_CONFIG_GLOBAL, GIT_CONFIG_NOSYSTEM=1) and `chmod(0o755)` in `_hook` are needed for d2, as for (d) [https://git-scm.com/docs/githooks; tests/test_mutants.py L68-80, repo file].
- X4. Python strings "compare lexicographically using the numerical Unicode code points ... of their characters". `pkg/mod.py` < `pyproject.toml` (`k` 107 < `y` 121) < `tests/...`, so in d2 the STALE line is the second file line, right after `FILE pkg/mod.py ...` [https://docs.python.org/3/reference/expressions.html].
- X5. pytest treats a pyproject.toml as its config file when it "contains a [tool.pytest] or [tool.pytest.ini_options] table", and since 9.0 "a pyproject.toml file will be considered the configfile if no other match was found ... even if it does not contain a [tool.pytest] table", and the config file's directory becomes the rootdir [https://docs.pytest.org/en/stable/reference/customize.html]. In d2 pytest never runs (STALE stops before BASE), so this does not change d2's result. It is a reason (my inference, UNVERIFIED as C7's original reason) to keep pyproject.toml out of the shared FILES and in d2 only.

## Numbers used (show the math)
g2 (row `def test_g():` -> `def test_g2():`, file tests/test_mod.py, default PATHS):
- BASE ids: test_f, test_g, test_flag (skipped), test_fx, test_t[1], test_t[2] = 6 ids, 5 passed, 1 skipped (F6).
- Row ids: test_g gone, test_g2 added = 6 - 1 + 1 = 6 ids. missing = {tests.test_mod::test_g} (1), extra = {tests.test_mod::test_g2} (1) -> `IDS CHANGED (-1 +1)`; test_g2 asserts `mod.G == 1`, still true -> 0 failed.
- Expected lines (patterns as in the file's helpers; derived, not measured):
  `_head(root, ("tests/test_mod.py", "tests/test_tab.py"))` + `[SELECT]` + `_base(root)` +
  `g2 IDS CHANGED \(-1 \+1\) \| 0 failed of 6 ids \| ENV True {P}`,
  `MISSING tests.test_mod::test_g`, `EXTRA tests.test_mod::test_g2`,
  `RESTORED tests/test_mod\.py sha256 {HEX}{12}`, `ROWS 1`; exit 1.
- Under a1: len 6 == len 6 -> `g2 SURVIVED | 0 failed of 6 ids`, no MISSING/EXTRA, exit 0 (F7) -> the case fails -> a1 KILLED.

d2 (fixture plus tracked pyproject.toml, hook `echo "# stale" >> pyproject.toml`, row k1 `return 1` -> `return 2` on pkg/mod.py, default PATHS):
- Probed files sorted: pkg/mod.py, pyproject.toml, tests/test_mod.py, tests/test_tab.py (4 files; X4).
- Expected lines: `head = _head(root, ("pkg/mod.py", "pyproject.toml", "tests/test_mod.py", "tests/test_tab.py"))`; `head[2]` (index 0 is REF, 1 is pkg/mod.py) = `STALE: pyproject\.toml sha256 {HEX}{12} != {s}:pyproject\.toml {HEX}{12} \(check core\.autocrlf and filter config\)`; `_expect(lines, head[:-1])` (no CLEAN, no ENV, no BASE); exit 2. Also `assert not any(ln.startswith("BASE") for ln in lines)`.
- Under a5: 3 probed files all FILE, then `DIRTY: ...` (F11); the STALE line is absent and the line count differs -> `_expect` fails -> a5 KILLED. Exit code alone (2 in both) would not kill it.

Mutant table for 05 (I2), anchors exactly as A1 ran them (A1 measured count 1 each, no ANCHOR MISSING; logs/audit/2026-11-30-124.md L52, L56, L69, L76):
- a1: file scripts/mutants.py, anchor `if set(results) != set(base):`, replacement `if len(results) != len(base):`; expected KILLED by `test_g2...`.
- a5: file scripts/mutants.py, anchor `("conftest.py", "pyproject.toml")`, replacement `("conftest.py",)`; expected KILLED by `test_d2...`.
- tests/test_mutants.py BASE id count after the change: 63 at 8634ca6 + 2 new non-parametrized cases = 65 only if nothing else was added since 8634ca6. Not checked at this branch's HEAD: UNVERIFIED; I2 copies it from the BASE line.

## Fit for a ~$3k account
Tooling only (tests/test_mutants.py; scripts/mutants.py unchanged). No ccbot/, config/, strategy, broker or order path. The $3k limits (100-share lots under ~$30, assignment and early exercise, dividends, short-term taxes, commissions, bid/ask and open interest) are not affected. No strategy numbers in this item.

## Open questions
1. Should d2 also assert the `DIRTY` line is absent, or is the full `_expect` line list enough? (`_expect` already fails on any extra line.) For R3.
2. pyproject.toml content for d2: any small valid TOML works because pytest never runs (X5). A neutral body such as a `[project]` table with a name avoids any pytest table. R3 to fix the exact text.
3. The a5-mutant output (`DIRTY:  M pyproject.toml`) and both expected line lists are derived from code, not run: I2 must run g2 and d2 unmutated (pass) and with a1/a5 (fail) with `scripts/mutants.py` at the build commit, per the MB_AGENT sentence (RI-016, RI-015 env line).
4. Same class, not in this request: modules the tests load by path (scripts/probe_guardrails.py, scripts/check_pipeline.py) are still not hashed (124 05 Deviation 6, 07 point 7). Out of scope here; noted only.
