# 04 Build plan - 124
Fit verdict: FIT WITH CHANGES

Fit check. This item changes process and test tooling only (scripts/, tests/, templates/, .claude/agents/). No ccbot/ code, strategy rule, order path or config changes, so the ~$3k account limits and the 001 rules do not apply, and no rule text the person follows changes (i1 step 1a, last clause: nothing to update). It builds on code that already exists and does not conflict with it. It reuses `junit_key`, `read_junit` and `JunitError` from scripts/probe_guardrails.py, loaded by path, and leaves probe_guardrails.py unchanged. It adds a sibling check next to 122's `mutant_rows_problems` in `incomplete()`, using the same gate (`_rule_seen` + `unsure`). Steps 3, 5 and 6 edit RULE_PATHS files (scripts/check_pipeline.py, templates/, .claude/agents/), so they need the person's OK in PR review. The PR body quotes the new template and agent sentences. (Round 2: this fit check missed a conflict with run-item.md's "I2 commits each code change together with its 05 change"; see Round 2, R2-1.)

Changes to 03 (each one is binding on I2):
- C1 (03 step 0, precondition). 122 is at its loop limit this run (I3 FAIL r4, logs/implementation/2026-11-29.md `21:35 | I3 | 122 | FAIL`), and the orchestrator says to treat its current branch state as final. So 03's "start only after 122 has I3 PASS and A1 PASS" is replaced by: build on this branch's current 122 code (`MUTANT_ROWS_FROM = 124`, `mutant_rows_problems`, the `if int(item_dir.name) >= MUTANT_ROWS_FROM:` block in `incomplete()`, `_mutant_line` in tests). 05 names the HEAD sha it builds on. Build order today is 127, 129, 128, 130, then 124, then 125. 124 is built after 130, and 130's build makes the real-repo `check_pipeline.py` print `LOOP LIMIT: 122 (...)` and exit 1 (work/130/04 Expected result). So "exit as before" in step 8 means the same entries as just before 124's build. Find every place by its text or name, never by a line number in 03 or here.
- C2 (03 cases a, g, h and R9, id form). Runner id lines use the junit form `<classname>::<name>`, the same form probe_guardrails' `_bad_lines` prints (`tests.test_mod::test_f`), not the file node id `tests/test_mod.py::test_f`. Reason: pytest's default `junit_family` is xunit2, which drops the `file` and `line` attributes ("families["xunit2"] = families["_base"]", where _base lists only classname and name), so a node id cannot be rebuilt from junit, and the runner reads results from junit only (RI-012). Exact texts: (a) `    FAILED tests.test_mod::test_f`; (g) `MISSING tests.test_tab::test_t[2]`; (h) `ERROR (failed only ids not passed in BASE: tests.test_mod::test_flag)`.
- C3 (03 R1, an edge case R3 missed). G4 says `<rev>:<path>` paths starting with `./` or `../` are relative to the cwd. So a row `file` or a `--paths` entry that is absolute, has a `..` part or starts with `./` is refused: `SETUP: path <p> is not repo-relative`. A `--paths` entry for which `git ls-tree -r --name-only <sha> -- <p>` lists 0 files is refused: `SETUP: path <p> not in <sha12>`. `--scratch` that is given but is not an existing directory is refused: `SETUP: scratch <dir> is not a directory`. All three are added to case (o).
- C4 (03 R8, module check made concrete). A row file gets the module check when it ends in `.py` and every directory from the worktree root down to the file's directory has an `__init__.py` in the worktree. Its module is then the dotted path (ccbot/realtest.py → `ccbot.realtest`; fixture pkg/mod.py → `pkg.mod`). Any other row file gets no module check (scripts/*.py: scripts/ has no `__init__.py`, Glob 2026-11-29). The check runs once per file, on the unmutated file, before the first write, with the R5 env. A fixture `pkg/__init__.py` (empty) is added to the step-2 fixture.
- C5 (03 step 5, template placement). In both templates the order is: 122's sentence (unchanged), then 124's sentence, then the `Mutant base:` placeholder, then 122's `Mutant rows:` placeholder (unchanged). The template then shows `Mutant base:` directly above `Mutant rows:`, as the sentence asks. 03 placed 124's two lines above 122's sentence, so the placeholders were not adjacent. A test pins the adjacency.
- C6 (03 R5/R6, an edge case R3 missed). The junit XML files, every `pyc-` prefix dir and rows bookkeeping live in the runner's TemporaryDirectory, beside `wt/` and never inside it. Otherwise R4/R10 would see `?? <file>` and stop with DIRTY.
- C7 (03 Q4). `pyproject.toml` and `conftest.py` files are probed only when `git ls-tree -r --name-only <sha>` lists them, so the step-2 fixture, which has neither, is not `NOT IN COMMIT`.
- C8 (03 R10 why-text). `NOT RESTORED: <path> (sha256 <wt12> != blob <blob12>)` for a re-hash mismatch; `NOT RESTORED: <path> (git status: <first porcelain line>)` for a dirty status after restore; `NOT RESTORED: <path> (git status failed (<rc>))` for a failed status.
- C9 (03 Missing inputs, unreadable 05/06). Like 122's block, an unreadable file gives `<step> mutant base not checked (<why>; item 124)`, not 089's generic text. 03's last-but-one Missing-inputs row is read that way.
- C10 (existing fixtures; an edge case R3 missed, and the biggest risk in the build). `RH_ID = "150"`, item 151 (`_suite_item`) and every other fixture item at ID >= 131 build 05/06 through `_scratch_line` → `_mutant_line` (tests/test_pipeline_check.py L26-L35 today). Without a change, every such fixture gains `05 has no 'Mutant base:' line (item 124)` and many exact-match tests go red. So `_mutant_line(item)` also returns `Mutant base: none (fixture)\n` for items >= 131 (`none` base + `none` rows is check case b10 → []). `test_unfilled_template_suite_line_is_incomplete` gets the new template value entry appended to its expected string, built from the template line the same way as `mutant`. Any other red test whose fixture item is >= 131 and writes 05/06 by hand gets the good line from `_mutant_line`. Its expected value is never loosened, and 05 lists each one.
- C11 (compound checks and guard flags, 03 step 7). Mutant rows u13-u29 are added to 03's u1-u12 (list below), and so are check case b19 and runner cases (t)-(w). Two of the new rows are guard flags (`-p no:cacheprovider`, `--porcelain`). 125's conjunct lister is built after 124 today, so the conjunct list is written by hand (see Compound checks).

## Extra research (with sources)
1. `git worktree add` runs the post-checkout hook. githooks, post-checkout: "It is also run after git-clone, unless the --no-checkout (-n) option is used ... Likewise for git worktree add unless --no-checkout is used." This confirms cases (d) and (f): a fixture `.git/hooks/post-checkout` hook can change or add a file in the runner's new worktree, and the runner, which must check out the tree, cannot skip it. Hooks live in the common git dir, so a hook in the fixture's `.git/hooks` applies to the worktree. https://git-scm.com/docs/githooks
2. pytest junit ids. `_pytest/junitxml.py`: `junit_family` `default="xunit2"`; record_testreport sets `"file": location[0]` and `line`, then drops every attribute not in `families[self.family]["testcase"]`; `families["xunit2"] = families["_base"]` (classname, name). `mangle_test_address` builds classname by replacing `/` with `.` and removing `.py`, and adds `[params]` to the name. So the junit key is the only id the runner can print from junit (C2), and `junit_key` already matches it. https://docs.pytest.org/en/stable/_modules/_pytest/junitxml.html
3. Fixture isolation from the machine's git config. git-config ENVIRONMENT: "GIT_CONFIG_GLOBAL, GIT_CONFIG_SYSTEM: Take the configuration from the given files instead from global or system-level configuration." A global `core.hooksPath` or `status.showUntrackedFiles` on the build machine would otherwise stop the hook in (d)/(f) from running, or change (f). So the fixtures for (d), (e), (f) and (w) set `GIT_CONFIG_GLOBAL=<tmp>/empty.gitconfig` (an empty file) and `GIT_CONFIG_NOSYSTEM=1` with monkeypatch. The runner's own git calls inherit them. Their repo-local settings (`status.showUntrackedFiles=no`, `filter.x.smudge`) go in the fixture's `.git/config`. https://git-scm.com/docs/git-config
4. Repo facts re-read 2026-11-29 (Read/Grep/Glob): probe_guardrails.py `classify` L140-L159, `_child_env` L162-L165 (no PYTHONPYCACHEPREFIX), `worktree_clean` uses `--untracked-files=no` L199; check_pipeline.py `MUTANT_ROWS_FROM = 124` L486, `ROWS_LINE` L490, `RULE_PATHS` L562, `mutant_rows_problems` L1032-L1086, the 122 block in `incomplete()` L1287-L1304; tests/test_pipeline_check.py `_mutant_line` L26-L28, `test_unfilled_template_suite_line_is_incomplete` L3920-L3932, `RH_ID = "150"` L5380, `SE_CASES` L5632-L5635 (10 cases, `mutant05`/`mutant06` the last two), the 122 tests L6037-L6195, `SITE_ROWS` L6565-L6611 (18 rows today, as 03 says; it has moved from 03's L6637, and 127-130 may still change it, so I2 counts again at build time). Glob work/13*: only work/130 (request + 01-04), so the cutoff 131 is still above every item.

## Files to create/change
Nine files: two new, seven edited.

1. NEW scripts/mutants.py (03 step 1, R1-R12, with C2-C4, C6-C8). Python 3.10 syntax only (RI-008), no `hashlib.file_digest`.
   - Module docstring (R12): usage line `python3 scripts/mutants.py --ref <sha> --rows <rows.json> --paths <p> [<p> ...] [-k <expr>] [--deselect <nodeid>]... [--scratch <dir>] [--timeout 600] [--repo <root>]`; exit codes (0 every row KILLED or SURVIVED; 1 any row ERROR/ANCHOR MISSING/IDS CHANGED; 2 setup, STALE, NOT IN COMMIT, DIRTY, ENV ERROR before BASE, BASE ERROR, NOT RESTORED); "BASE runs once (no flake re-run)"; "a kill is a failed id that passed in BASE"; "results come from the exit code and junit only (RI-012)"; "one selection per run".
   - Load `junit_key`, `read_junit` and `JunitError` from `Path(__file__).resolve().parent / "probe_guardrails.py"` with importlib (spec_from_file_location). Do not copy them.
   - `RESERVED = ("BASE", "ROWS", "ENV", "FILE", "REF", "SELECT", "CLEAN", "STALE", "DIRTY", "SETUP", "STOPPED", "RESTORED")` and `ROW_ID = re.compile(r"[A-Za-z][A-Za-z0-9_.-]*")` (fullmatch).
   - Functions, each returning data and printing nothing, except `main`, which prints every line in the order of R2-R11:
     - `_git(repo, *args)` (subprocess, utf-8, errors="replace").
     - `_load_rows(path)` → (rows, setup_error_text or None): R1 row checks (JSON list, the 4 keys, id regex, reserved ids, duplicates, repo-relative file per C3).
     - `_probed_files(repo, sha, rows, paths)` → (sorted list or None, setup error): row files, the ls-tree lists of each `--paths` entry (C3: 0 files → error), and tracked `conftest.py`/`pyproject.toml` (C7).
     - `_blob(repo, sha, path)` → bytes or None (`git cat-file blob <sha>:<path>`, raw bytes).
     - `_git_status(wt)` → (rc, lines) from `git -C <wt> status --porcelain --untracked-files=all`.
     - `_child_env(prefix)` → os.environ minus PYTEST_ADDOPTS, plus PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX=prefix.
     - `_env_line(env, wt, timeout)` → the stripped stdout of `[sys.executable, "-c", "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"]` with that env and cwd=wt.
     - `pytest_cmd(wt, junit, paths, k, deselects)` → the exact list in R6, never with `-I`.
     - `_run(cmd, wt, env, timeout)` → (rc or None, timed_out, secs).
     - `_module_name(wt, file)` (C4) → dotted name or None.
     - `_module_file(wt, module, env, timeout)` → (ok, resolved path or error text), the probe pattern with the R5 env.
     - `_base_verdict(rc, timed_out, results, timeout)` → (ok, why) (R7).
     - `_row_verdict(rc, timed_out, results, base, timeout)` → (verdict text, K sorted, missing, extra) (R9, first match wins).
     - `_restore(path, original)` (writes bytes back).
     - `_restore_check(wt, repo, sha, file)` → why text or None (R10 + C8).
     - `main(argv=None)` → int.
   - Output lines, exact, in order: `SETUP: <why>` (R1, then exit 2) · `REF <ref> = <sha40>` · `FILE <path> sha256 <hex64> == <sha12>:<path>` per probed file, or `STALE: <path> sha256 <wt12> != <sha12>:<path> <blob12> (check core.autocrlf and filter config)` / `NOT IN COMMIT: <path>` (exit 2) · `CLEAN 0 lines`, or `DIRTY: <line>` per line (exit 2), or `SETUP: git status failed (<rc>)` (exit 2) · `SELECT <args>` · per pytest run `ENV True <prefix>`, or `ENV ERROR (got '<text>')` · `BASE exit 0 | <n> ids | <sha12> | <p> passed, <s> skipped`, or `BASE ERROR (<why>)` + `    FAILED <id>` / `    ERROR <id>` lines (exit 2) · per row `<id> <verdict> | <f> failed of <n> ids | ENV True <prefix>` + `    FAILED <id>` per id in K, + `MISSING <id>`/`EXTRA <id>` lines for IDS CHANGED · `RESTORED <path> sha256 <hex12>` or `NOT RESTORED: ...` + `STOPPED: <m> rows not run` (exit 2, no ROWS) · `ROWS <k>`. A row that never ran pytest (ANCHOR MISSING, compile or no-change ERROR, module ERROR) prints `<id> <verdict> | pytest not run`. For those rows ENV is not checked and no restore is needed, because nothing was written.
   - Worktree (R2): `tempfile.TemporaryDirectory(dir=<scratch or None>)`; scratch resolved and refused when equal to or inside the repo; `git worktree prune` first; `git worktree add --detach -q <tmp>/wt <sha>`; `worktree remove --force` + `prune` in `finally`. There is no option to use an existing worktree and no option to copy files in (03 Q2).
2. NEW tests/test_mutants.py (03 step 2, with C2-C4, C10 isolation, (t)-(w) added). Fixture repo in the test_probe_guardrails `_fixture` pattern (`_git` with `-c user.name=t -c user.email=t@t -c commit.gpgsign=false`; no pyproject, no .gitignore, on purpose). FILES: `pkg/__init__.py` (empty, C4); `pkg/mod.py` with `def f(): return 1`, `G = 1`, `FLAG = False`, `TABLE = (1, 2)`, `def h(): return 3`, `# marker`, and two `# dup` lines; tests/test_mod.py (test_f, test_g, test_flag skipped unless `mod.FLAG` and then `assert False`, test_fx whose fixture asserts `mod.h() == 3`); tests/test_tab.py `test_t` parametrized over `mod.TABLE`; tests/test_red.py (test_ok, test_bad); tests/test_slow.py. In-process `mutants.main([...])` with capsys; mutants.py loaded by path from `REPO / "scripts"`; `NO_GIT` skip mark. Each case asserts exact lines (fullmatch or `==`) and the exit code, as listed under Tests and checks.
3. EDIT scripts/check_pipeline.py (03 step 3, rules B1-B6, C9).
   - After `TABLE_DELIM`, the three constants with this exact source and a comment "Item 124 (RI-016): from this ID on 05 and 06 state each mutant run's BASE on a `Mutant base:` line equal to the runner's fenced `BASE exit 0` line; a numeric floor above every item in work/ on 2026-11-29 (work/ ends at 130, which is open). Used with .fullmatch only (RI-012)."
     ```
     MUTANT_BASE_FROM = 131
     MUTANT_BASE_VALUE = re.compile(r"([1-9][0-9]*) ids at ([0-9a-f]{12})|none \(.*\S.*\)")
     BASE_LINE = re.compile(r"BASE exit 0 \| ([1-9][0-9]*) ids \| ([0-9a-f]{12})(?: \| .*)?")
     ```
     If an item above 130 exists in work/ at build time, I2 sets the floor to max ID + 1, says so in 05, and changes the tests to match.
   - `mutant_base_problems(text, step)` right after `mutant_rows_problems`, implementing B1-B6 word for word from 03, with a docstring in 122's style. Entry texts are exactly 03's, `(item 124)` suffix.
   - In `incomplete()`, right after the 122 block, a block copied from its shape: `if int(item_dir.name) >= MUTANT_BASE_FROM:  # item 124: Mutant base line vs fenced BASE line`; unreadable → `f"{step} mutant base not checked ({why}; item 124)"`; gate `_rule_seen(item_dir, step, "MUTANT_BASE_FROM", env)` → not_seen tuple `(item_dir.name, step, sha7, "MUTANT_BASE_FROM", "124", "no Mutant base check")`; `elif unsure(step)` → unchecked; else missing.
   - Docstrings: a module docstring paragraph "Item 124 (RI-016): ..." after the Item 122 paragraph (L137 area), the `incomplete()` docstring list (add "Mutant base (05 and 06, item 124)"), and the 088 call-count sentence that ends "11 from MUTANT_ROWS_FROM on (05 and 06 MUTANT_ROWS_FROM, item 122; ...)": add "13 from MUTANT_BASE_FROM on (05 and 06 MUTANT_BASE_FROM, item 124)". If a test pins that count, I2 updates it to the measured value and says so in 05.
4. EDIT tests/test_pipeline_check.py (03 step 4, with C5, C9, C10).
   - C10 helper change (`_mutant_line`) and the template-test expected string.
   - `MB_CASES` b1-b19 through `mutant_base_problems`. b18 goes through `mutant_rows_problems`.
   - `test_mutant_base_incomplete_05_06` (05 b2 shape and 06 b2 shape through `_rh_inc`), `test_mutant_base_cutoff_boundary[FROM|FROM-1]` (items 131 and 130, with `cp.MUTANT_BASE_FROM == 131` and a loop asserting 130 >= every other cutoff, MUTANT_ROWS_FROM included), `test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen|G-seen]` (copy of the 122 gate test, whose rules text adds `MUTANT_ROWS_FROM = 124\n`, with `MUTANT_BASE_FROM = 131\n` only when seen; the fixture item for this test is 150, so `RULE NOT SEEN: 150 (05 added in <sha7> without MUTANT_BASE_FROM (124): judged by no Mutant base check; item 084)`), `test_mutant_base_unreadable_05_not_checked`, `test_mutant_base_absent_step_file_no_entry`, `test_mutant_base_no_anchor_env_is_strict`.
   - SE_CASES + `("mutantbase05", "05", _se_mbase("05"))`, `("mutantbase06", "06", _se_mbase("06"))` (drops the `Mutant base:` line → B1 no-marker entry), and `cp.MUTANT_BASE_FROM` added to the cutoff loop of `test_shallow_elif_branch_goes_to_unchecked`.
   - SITE_ROWS + 1: `("MUTANT_BASE@incomplete", "incomplete", "MUTANT_BASE_FROM", f"{_PC}::test_mutant_base_cutoff_boundary[FROM]", f"{_PC}::test_mutant_base_cutoff_boundary[FROM-1]")`, and its length assert = old + 1 (old counted at build time).
   - Template and agent text pins (item 082 pattern): `MB_TEMPLATE_LINE` once in each template, with no other line starting `Mutant base:`; the index of `MB_TEMPLATE_LINE` + 1 == the index of `MR_TEMPLATE_LINE` (C5); `MB_SENTENCE` once in each template; `MB_06_CLAUSE` once in verification.md and 0 times in build-report.md; `MB_AGENT` once in each of i2-builder.md, i3-verifier.md and a1-auditor.md; `mutant_base_problems` on each real template file gives exactly the B1 value entry for the placeholder.
5. EDIT templates/build-report.md (03 step 5, C5). Between 122's sentence line and the `Mutant rows:` placeholder line, insert two lines:
   - `Run mutants only with `python3 scripts/mutants.py` at the committed build sha; paste its whole output in the same fence as its `ROWS` line; put one `Mutant base:` line per run directly above that run's `Mutant rows:` marker, never between the marker and its table; copy n and the 12-hex sha from the fenced `BASE exit 0` line; a run that exits 2 is not evidence (item 124).`
   - `Mutant base: <n> ids at <sha12, from the runner's fenced BASE line>; or none (<reason>)`
6. EDIT templates/verification.md (C5). The same two lines in the same place. The sentence ends "... a run that exits 2 is not evidence; 05's BASE line is quoted in prose, never in a fence (item 124)."
7. EDIT .claude/agents/i2-builder.md: in step 2's long bullet, right after the 122 sentence that ends "when no mutant ran (item 122).", add `MB_AGENT`: "Commit the build, then run mutants with `scripts/mutants.py --ref <build sha>` (no hand-written runner); paste its output whole; copy BASE onto `Mutant base:` and ROWS onto `Mutant rows:` (item 124)." Find the place by that text. 128 edits step 4 of the same file, not this bullet. (Round 2: this MB_AGENT text is replaced in all three files, R2-1.)
8. EDIT .claude/agents/i3-verifier.md: the same sentence right after its 122 sentence (find by text).
9. EDIT .claude/agents/a1-auditor.md: the same sentence after the mutant/probe sentence at L38 today (find by the text "PYTHONPYCACHEPREFIX"). probe_guardrails.py stays A1's tool for RI probes. The sentence covers mutant runs only.

Not touched: scripts/probe_guardrails.py and tests/test_probe_guardrails.py (03 Q5; F-a stays a follow-up); scripts/conjuncts.py (item 125); logs/recurring-issues.md (item 036: 05 carries `RI-016: <status>`).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Order: (0) `git fetch origin`, `python3 scripts/check_pipeline.py`, paste the output (the baseline for the real-repo check at the end). (1) Build files 1-9. (2) The runner cases. (3) The check cases. (4) The full suite. (5) Commit the build. (6) Run mutants with scripts/mutants.py at that sha. (7) Run the real-repo checks. (8) `python3.11 -m py_compile scripts/mutants.py scripts/check_pipeline.py tests/test_mutants.py tests/test_pipeline_check.py` where python3.11 exists (RI-008). (Round 2: step (5) is replaced by R2-1: the build is committed together with 05, never alone.)

Runner cases (tests/test_mutants.py). Default selection `--paths tests/test_mod.py tests/test_tab.py` = 6 ids (5 passed, 1 skipped). S = the fixture's sha12.
- (a) rows k1 `return 1`→`return 2`, s1 `# marker`→`# changed`: `BASE exit 0 | 6 ids | S | 5 passed, 1 skipped`; `k1 KILLED | 1 failed of 6 ids | ENV True <p>` then `    FAILED tests.test_mod::test_f`; `s1 SURVIVED | 0 failed of 6 ids | ENV True <p>`; two `RESTORED pkg/mod.py sha256 <hex12>`; `ROWS 2`; exit 0; fixture repo bytes unchanged (`_hashes`), `git status --porcelain` empty, worktree count 1. Its `FILE` lines cover pkg/mod.py, tests/test_mod.py and tests/test_tab.py, and no other file (C7).
- (b) `--paths` + tests/test_red.py: `BASE ERROR (exit 1, 1 failed, 6 passed, 0 errors, 1 skipped)` + `    FAILED tests.test_red::test_bad`; no row line, no ROWS; exit 2.
- (c) `-k nosuch` → `BASE ERROR (pytest exit 5)`, exit 2. (c2) `-k test_flag` → `BASE ERROR (0 passed)`, exit 2.
- (d) post-checkout hook appends a line to tests/test_mod.py → `STALE: tests/test_mod.py sha256 ... (check core.autocrlf and filter config)`, no BASE line, exit 2 (120 shape).
- (e) `filter.x.smudge` (sed) + `pkg/mod.py filter=x` in `.git/info/attributes` → `STALE: pkg/mod.py ...`, exit 2. Skip when `shutil.which("sed")` is None.
- (f) `status.showUntrackedFiles=no` in the fixture config; the hook writes tests/test_extra.py → every FILE line passes, `DIRTY: ?? tests/test_extra.py`, exit 2. (f2) `_git_status` monkeypatched to (128, []) → `SETUP: git status failed (128)`, exit 2.
- (g) `TABLE = (1, 2)`→`TABLE = (1,)` → `g IDS CHANGED (-1 +0) | ...`, `MISSING tests.test_tab::test_t[2]`; exit 1; no KILLED.
- (h) `FLAG = False`→`FLAG = True` → `h ERROR (failed only ids not passed in BASE: tests.test_mod::test_flag) | ...`; exit 1.
- (i) `# marker`→`import nosuchmod_124` → `ERROR (pytest exit 2)`; exit 1.
- (j) anchors `nosuch` and `# dup` → `ANCHOR MISSING (count 0) | pytest not run`, `ANCHOR MISSING (count 2) | pytest not run`; exit 1.
- (k) `return 1`→`return (` → `ERROR (mutation does not compile: ...)`; exit 1. Also a row whose replacement equals its anchor → `ERROR (mutation does not change the file)`.
- (l) `_restore` monkeypatched to a no-op, two rows → `NOT RESTORED: pkg/mod.py (sha256 ... != blob ...)`, `STOPPED: 1 rows not run`, no ROWS, exit 2, worktree count 1.
- (m) outer `PYTEST_ADDOPTS="-k nosuch"` → BASE still 6 ids; every `ENV True <p>` line has a different p, and every p is outside the worktree. `_env_line` monkeypatched to return `False None` → `ENV ERROR (got 'False None')`, exit 2, no BASE line.
- (n) `return 1`→`__import__("time").sleep(10) or 1` with `--timeout 5` → `ERROR (timeout 5 s)`; exit 1. 05 prints the BASE seconds. If BASE times out at 5 s, I2 raises the timeout and the sleep together (sleep > timeout) and says so in 05. (n2) BASE-only timeout: rows.json `[]`, `--paths tests/test_slow.py`, `--timeout 1` → `BASE ERROR (timeout 1 s)`, exit 2.
- (o) setup refusals, each one `SETUP:` line, exit 2, no REF line after it, no worktree left: git missing (`shutil.which` monkeypatched), bad ref, scratch inside the repo, scratch not a directory (C3), rows.json unreadable, not a list, a row missing `anchor`, a duplicate id, id `1x`, each reserved id (parametrized over the literal 12-entry tuple, asserted equal to `mutants.RESERVED`), a row file not in the commit, a row file `../x` and `/abs` (C3), a `--paths` entry listing 0 files (C3), and no `--paths`.
- (p) `return 3`→`return 4` → `ERROR (1 errors)`; exit 1.
- (q) the `pkg.mod` check resolves to the worktree. `_module_file` monkeypatched to `(True, "/elsewhere/mod.py")` → `ERROR (code under test is /elsewhere/mod.py) | pytest not run`. A row on tests/test_mod.py (no `__init__.py` in tests/) runs with no module check (C4).
- (r) source pins: `"file_digest"` not in the mutants.py source; `"-I"` not in `pytest_cmd(...)`, whose list equals R6's exact list for a given input.
- (s) contract: (a)'s BASE line fullmatches `check_pipeline.BASE_LINE`, with groups (6, S). Its ROWS line fullmatches `check_pipeline.ROWS_LINE`, with group 1 = 2.
- (t) `_blob` monkeypatched to return None for tests/test_tab.py → `NOT IN COMMIT: tests/test_tab.py`, exit 2, no BASE (Missing input: blob).
- (u) `read_junit` (the name mutants.py uses) monkeypatched to raise JunitError on the first call → `BASE ERROR (no junit result)`, exit 2. (u2) raising only on the second call → the row is `ERROR (no junit result)`, exit 1.
- (v) the `--deselect tests/test_mod.py::test_g` selection: BASE `5 ids`, and `SELECT` shows `--deselect=tests/test_mod.py::test_g`.
- (w) row `G = 1`→`G = open("pkg/leak.txt", "w").close() or 1` → after the run, `NOT RESTORED: pkg/mod.py (git status: ?? pkg/leak.txt)`, then `STOPPED: <m> rows not run` when a second row follows; exit 2 (the R4 re-run in R10).
- (Round 2 adds (m2), (m2r), (b2), (b2r); see R2-2 and R2-3.)

Check cases (`mutant_base_problems`, S = `aaaaaaaaaaaa`, T = `bbbbbbbbbbbb`): b1-b18 exactly as 03 lists them. Add b19: `Mutant base: 0 ids at S`, `Mutant rows: 2` + 2-row table, and a fenced `BASE exit 0 | 6 ids | S | 5 passed, 1 skipped` + `ROWS 2` → only the B1 value entry (pins B1's "return those entries only"). Add b17i: `  Mutant base: 6 ids at S` (indented, outside a fence) → B1 no-marker entry (column 0). Plus: item 131 with b2 → `INCOMPLETE: 131 (05 has no 'Mutant base:' line (item 124))`; item 130 with b2 → `INCOMPLETE: none`; the gate → RULE NOT SEEN; unreadable 05 → `05 mutant base not checked (work/150/05-build-report.md unreadable; item 124)` and the UNREADABLE line; no 05/06 → no "Mutant base"/"mutant base" text; env "no git" → strict entry; SE mutantbase05/06 in shallow and nogit modes; the template and agent pins (file 4).

Full suite: `python3 -m pytest -q`. Expected: everything passes except failures that already existed before the build, named in 05 (today `test_repo_pipeline_has_no_skipped_items`, while 122 is in I3 FAIL and once 130 adds LOOP LIMIT). The suite gains the new ids, and 05 reports the count as printed.

Mutants (step 7). Commit the build. Run the main checkout's `python3 scripts/mutants.py --ref <build sha> --scratch <I2's mkdtemp dir>` twice, one selection per run (Round 2: "Commit the build." is replaced by R2-1):
- Run A: `--paths tests/test_mutants.py`, rows u1-u10, u23-u29.
- Run B: `--paths tests/test_pipeline_check.py -k mutant_base`, rows u11-u22.
Each run gets its own `Mutant base:` line, `Mutant rows:` marker, table and fenced output (124 >= MUTANT_ROWS_FROM, so 122's check applies to 124's 05/06; 124 < 131, so I3 pastes `mutant_base_problems` for 05 and 06, and both must be `[]`). If a row is ERROR or IDS CHANGED, 05 reports it as measured and does not re-label it. If a real-repo run stops with DIRTY (a test writing an untracked, non-ignored file into the worktree), that is a finding: 05 reports it, and the runner is not loosened.

Real repo after the build: `python3 scripts/check_pipeline.py` prints the same entries as the pre-build run in order step (0), with `INCOMPLETE:` unchanged and no `Mutant base` text. `pytest tests/test_probe_guardrails.py` passes, and that file is unchanged (`git diff --stat` shows no change to it or to probe_guardrails.py).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Fact-check fixes (E1, E6, G6, G9, P2, Q6, Q7, 02 rows) | Evidence only. They feed R4 `--untracked-files=all` (G9 → case f), R3 `cat-file blob` (G6), case (i) exit 2 (P2/Q7), and C1 (Q6: 122 still open) |
| Removed claim (flaky id in this repo) | DROPPED: removed in 03. The docstring states the general limit (R12), and a second BASE run is F-b |
| Decision Q1 one selection per run | Files 1 docstring; step 7 runs A and B; case (g) IDS CHANGED |
| Decision Q2 strict, `--ref` only | Files 1 worktree bullet (no existing-worktree option); MB_AGENT "Commit the build, then run" (Round 2: replaced, R2-1) |
| Decision Q3 sha256 vs raw blob, STALE names autocrlf/filter | Files 1 `_blob`, STALE text; cases (d), (e) |
| Decision Q4 probed files + status 0 lines | Files 1 `_probed_files` (C7); cases (a) FILE set, (f) |
| Decision Q5 reuse by path, probe unchanged | Files 1 import bullet; "Not touched" line; probe test unchanged |
| Decision Q6 check from 131, gated like 122 | Files 3, 4 |
| Decision Q7 import-error exit 2; compile refusal | Cases (i), (k) |
| Flakiness: BASE once, stated | Files 1 docstring (R12); 05 states it |
| Map 0 build order / re-read / 125 untouched | C1; "Not touched" (conjuncts.py); find by text |
| Map 1 / R1 setup refusals | Files 1 `_load_rows`, `_probed_files`, main; case (o) + C3 additions |
| R2 worktree | Files 1 worktree bullet; cases (a), (l), (o) worktree count 1 |
| R3 file check | `_blob`, FILE/STALE/NOT IN COMMIT lines; cases (a), (d), (e), (t) |
| R4 clean | `_git_status`; cases (f), (f2) |
| R5 env per run | `_child_env`, `_env_line`; case (m); C6 prefix outside wt (Round 2: + (m2), (m2r)) |
| R6 pytest command | `pytest_cmd`; cases (r), (v) |
| R7 BASE | `_base_verdict`; cases (a), (b), (c), (c2), (n2), (u) (Round 2: + (b2)) |
| R8 row pre-checks | cases (j), (k), (q); C4 |
| R9 verdict order | `_row_verdict`; cases (a), (g), (h), (i), (n), (p), (u2); C2 id form (Round 2: + (b2r)) |
| R10 restore | `_restore`, `_restore_check`; cases (l), (w); C8 |
| R11 ROWS + exit | case (a) exit 0; (g)-(k), (n), (p) exit 1; (s) |
| R12 docstring | Files 1 docstring bullet |
| Map 2 runner cases (a)-(s), (c2), (f2) | Tests and checks, runner cases; plus (n2), (t), (u), (u2), (v), (w) for missing inputs and R10 |
| Map 3 constants + B1-B6 + gate + docstring | Files 3 |
| Map 4 b1-b18, boundary, gate, SITE_ROWS | Files 4; check cases; b17i and b19 added (C11) |
| Map 5 templates | Files 5, 6 with C5 placement |
| Map 6 agent sentences | Files 7, 8, 9 |
| Map 7 own mutant run u1-u12 | Mutants step 7, runs A/B; u13-u29 added (C11) |
| Map 8 real-repo checks | Tests and checks, "Real repo after the build" (C1: "as before" = pre-build output) |
| Map 9 guardrail proof (d), (b); I3 pastes mutant_base_problems | Cases (d), (b); step 7 paragraph |
| Missing inputs table (13 rows) | Guardrail tests, Missing inputs |
| Self-check numbers (6 ids, 5 passed/1 skipped; 8 ids in b; 131 cutoff; SITE_ROWS old + 1) | Cases (a), (b); boundary test; SITE_ROWS bullet (18 rows today at L6565-L6611; I2 counts again) |
| Rule text vs fixtures (item 121) table | Each clause keeps its fixture: (d), (e), (f), (f2), (b), (c), (c2), (g), (h), (i), (l), (a), b18, b17, b16 |
| Follow-ups F-a to F-d | DROPPED: out of scope in 03, not opened |
| 03 "Notes for I1" (122, 125, 128, RULE_PATHS, own markers) | C1; Files 7 note on 128; fit-check paragraph; step 7 paragraph |

## Guardrail tests
- Feasibility: cutoff `MUTANT_BASE_FROM = 131`: 0 of 0 real 05/06 at ID >= 131 (Glob work/13*: only work/130, which has no 05/06; 2026-11-29), pinned by `test_mutant_base_cutoff_boundary[FROM|FROM-1]` (131 entry, 130 none) and by the real-repo run (no `Mutant base` entry). Anchor rule `count == 1`: 10 of 10 shipped probes (03, `test_shipped_probes_well_formed`), pinned by case (j) (counts 0 and 2). Common selection: 6 of 6 and 8 of 8 rows in A1's runs (03), pinned by case (g) (a changed id set is never a kill). Fixture selection size: 6 ids, pinned exactly by case (a)'s BASE line.
- Missing inputs: git binary → (o) which-monkeypatch; `--ref` → (o) bad ref; row file at commit → (o); blob → (t); git status → (f2); child env line → (m) (Round 2: empty and partial env line → (m2), (m2r)); BASE junit/result → (u), (c), (c2), (b), (n2); row junit → (u2); restore proof → (l), (w); `Mutant base:` line → b2, `test_mutant_base_incomplete_05_06`; fenced BASE line → b7, b8; unreadable 05/06 → `test_mutant_base_unreadable_05_not_checked`; `_rule_seen` anchor (shallow / no git) → SE mutantbase05/06 (shallow, nogit) and `test_mutant_base_no_anchor_env_is_strict`; absent 05/06 → `test_mutant_base_absent_step_file_no_entry`.
- Compound checks (hand list; 125 is not built yet):
  - `_base_verdict` (scripts/mutants.py, found by name): not timed out → (n2); rc == 0 → u3 (b) (Round 2: (b) cannot kill u3; the kill case is (b2), R2-3); junit read → (u); failed == 0 → EQUIVALENT candidate: pytest exits 1 whenever a test fails, so with rc == 0 the count is 0 (I2 runs the mutant once; if it survives, 05 names (b) as the pin and gives this reason); errors == 0 → EQUIVALENT candidate for the same reason (pytest exit 1 on an error); passed >= 1 → u4 (c2).
  - `_row_verdict`: timeout → (n); rc in (0, 1) → u7 (i); junit → (u2); errors → u26 (p); id set == BASE → u5 (g); K limited to BASE-passed → u6 (h); "exit 1 and K empty" → (h) (Round 2: the "exit 1 with 0 failed" branch → u31 (b2r), R2-3); "exit 0 and 0 failed" → SURVIVED in (a) s1. The `exit 0` half is an EQUIVALENT candidate, measured as above.
  - `_restore_check`: re-hash → u9 (l); status re-run → u28 (w).
  - `mutant_base_problems` (scripts/check_pipeline.py, found by name): B1 "out" state → u13 (b17); column 0 / `startswith` → b17i; B1 early return → u22 (b19); B3 `k_r >= 1` → u14 (b11); B3 `k_b != k_r` → b12; B4 `k_r == 0` → u15 (b1); B4 `k_b >= 1` → u16 (b10); B5 `nb >= 1` → u17 (b1); B5 `b >= 1` → u18 (b10); B5 strip → u19 (b16); B5 fullmatch → u11 (b9); B6 n → u21 (b5); B6 sha → u20 (b6); `incomplete()` cutoff `>=` → u12 (131 boundary); gate `seen is False` → the G-not-seen test.
- Info rows: none. This item adds no probe info row.
- Guard flags: in `_git_status`, `--porcelain` → u24, killed by (a): long-format `git status` on a clean worktree still prints lines, so the clean check reads DIRTY before BASE. `--untracked-files=all` → u2, with fixture (f) setting `status.showUntrackedFiles=no`; the u2 run itself is the leg without the flag. In `pytest_cmd`, `-p no:cacheprovider` → u23, killed by (a): the fixture has no .gitignore, so the `.pytest_cache/` BASE writes shows as `??` at the first restore check → NOT RESTORED. `--rootdir` (u25) and `-rfE` (u27) affect only output or rootdir discovery. Each is an EQUIVALENT candidate: I2 measures it, and a survivor is pinned by case (r)'s exact-list assert with the reason "results never come from pytest's text" in 05. `-q` is covered by the same exact-list assert. In `_child_env`, PYTEST_ADDOPTS removal → u10 (m); the per-run fresh prefix → u29 (m: distinct prefixes); env `==` → u8 (m) (Round 2: (m) cannot kill u8; the kill case is (m2), and the row twin u30 → (m2r), R2-2).
- Mutant ids: u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u23, u24, u25, u26, u27, u28, u29 (run A); u11, u12, u13, u14, u15, u16, u17, u18, u19, u20, u21, u22 (run B). Targets: u1 R3 hash compare removed → (d); u2 `--untracked-files=all` dropped → (f); u3 BASE rc test removed → (b); u4 BASE passed >= 1 removed → (c2); u5 id-set compare removed → (g); u6 any failed id kills → (h); u7 exit-not-in-(0,1) removed → (i); u8 env `==` → `in` → (m); u9 restore re-hash removed → (l); u10 PYTEST_ADDOPTS kept → (m); u11 BASE_LINE `.fullmatch` → `.search` → b9; u12 cutoff `>=` → `>` → 131 boundary; u13-u22 as in Compound checks; u23 `-p no:cacheprovider` dropped → (a); u24 `--porcelain` dropped → (a); u25 `--rootdir` dropped → measured; u26 row error-count check removed → (p); u27 `-rfE` dropped → measured; u28 status re-run after restore removed → (w); u29 one prefix reused for every run → (m). I2/I3 copy the counts from the runner's ROWS lines. (Round 2: u3 → (b2), u8 → (m2); u30, u31 added to run A, R2-4.)

## Expected result
- `python3 scripts/mutants.py ...` on a stale worktree file stops with `STALE: ...`, exit 2, and no BASE line (case d, the 120 shape). On a selection with a red test it stops with `BASE ERROR (exit 1, ...)`, exit 2, and runs no row (case b, the 122 shape). A changed id set is `IDS CHANGED`, never KILLED (g), and a kill needs a failed id that passed in BASE (h). This is the request's "Done looks like".
- From item 131 on, a 05/06 whose `Mutant base:` line is missing, malformed, or differs from the fenced `BASE exit 0` line is INCOMPLETE. Items 124-130 are not checked (RULE NOT SEEN never fires for them, because they are below the floor).
- The templates show `Mutant base:` directly above `Mutant rows:`. i2, i3 and a1 each say to use scripts/mutants.py at the committed build sha.
- The real repo's check_pipeline output is unchanged by this build. tests/test_probe_guardrails.py is unchanged and passes. Every existing fixture at ID >= 131 stays green through `_mutant_line` (C10).
- 124's own 05 has two runner runs (A, B), each with a `Mutant base:` line, a `Mutant rows:` marker and its table, and a fenced output whose ROWS line equals the marker. I3 pastes `mutant_base_problems` for 05 and 06, both `[]`.
- 05 line: `RI-016: guardrail built (124); GUARDED when merged and case (d) or (b) fails on main with R3 or R7 removed`.

## Recurring issues checked
- RI-001 (ESCALATED): every filter or window rule has a dated measured count (non-zero, or an explicit 0 of 0 for the cutoff) and a pinning test: cutoff 131 (0 of 0 real files, Glob 2026-11-29, highest ID 130; boundary test), anchor count (10 of 10; case j), selection (6/6, 8/8; case g), fixture BASE 6 ids (case a). The one design value (case (n)'s 5 s) is labelled with its fallback. SITE_ROWS: 18 rows today (Read), and I2 counts again after 127-130 are built.
- RI-014 (OPEN): no new git path in check_pipeline. The new block reuses `_rule_seen` + `unsure`, and the SE shallow/nogit cases pin it. The runner's git failures (status, cat-file, ls-tree, worktree add) are named SETUP/NOT IN COMMIT errors, never "none" or "clean" (f2, t, o).
- RI-016 (OPEN, this item): the guardrail is files 1-9. Cases (d) and (b) are the two near-miss shapes. The status line for 05 is in Expected result.
- RI-002 (GUARDED, checked): every absent input in Missing inputs is a named error or INCOMPLETE with a test; none becomes a pass or a kill.
- RI-006 (GUARDED, checked): no typed totals. Mutant ids only, and the counts come from ROWS/BASE lines.
- RI-010 (GUARDED, checked): the agent duty (files 7-9) is backed by the runner and the B-check, and pinned by text tests.
- RI-012 (GUARDED, checked): runner results come from exit code + junit. The env line uses `==`, and the regexes use fullmatch (b9 negative; C2 keeps ids in junit form, never parsed from text).
- RI-015 (GUARDED, checked): R5 sets both variables per run with a fresh prefix outside the worktree (C6), and `-I` is banned (r).
- RI-008 (GUARDED, checked): no `file_digest`, and py_compile on 3.11.
- RI-009 (GUARDED, checked): temp dir and worktree under `--scratch` or system tmp, refused inside the repo, removed in `finally`; worktree count 1 asserted.
- RI-003, RI-004, RI-005, RI-007, RI-011, RI-013 (GUARDED): not touched by this item (no calendar, no worked example, no hand-offs, Scope FULL through I1-I3, no branch-diff code, no realtest output).

Log fields: FIT WITH CHANGES | 9 files planned

## Round 2 (2026-11-30, I1, after 06 FAIL round 1)
Input: work/124/06-verification.md (Verdict: FAIL (round 1), Sent back to: I1 I2; F-1 to F-5). I1 re-read logs/recurring-issues.md, .claude/commands/run-item.md (L19: "I2 commits each code change together with its 05 change." and "`check_pipeline.py` must not print an `UNTRACKED CHANGE:` entry."), scripts/check_pipeline.py's UNTRACKED CHANGE rule text (L285-L293: a commit after the cutoff that changes CODE_PATHS "and changes no step file 01-06 of a work item that is open at the commit's first parent"), scripts/mutants.py as built (`_base_verdict` L214-L227, BASE env check L378-L381, row env check L437-L439, `_row_verdict` "exit 1 with 0 failed" L252-L253, `_probed_files` conftest probing L120), tests/test_mutants.py (`_fixture`, `_row`, `_main`, `_head`, `_base`, cases (b) and (m) at L146 and L297), tests/test_pipeline_check.py `MB_AGENT` L6256 and `test_mutant_base_agent_texts` L6439-L6443, and I2's r1 rows file A.json (read only, for the u8 anchor form). No shell. Scratch dir (given by the orchestrator): /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i1-124-r2-jj6o73_y (not used; no files written there).

Fit verdict (round 2): FIT WITH CHANGES. Same scope as round 1 (process and test tooling, no ccbot/, no rule the person follows). Round 2 corrects the commit order (a conflict with an existing rule that round 1's fit check missed), adds four kill cases and two mutant rows, and rewrites the agent sentence. scripts/mutants.py, scripts/check_pipeline.py and both templates do not change.

**Base for round 2.** I2 round 2 builds on this branch's current code: ab4effa (the round 1 build) and 85cec31 (same code, `git diff --stat ab4effa 85cec31 -- . ':!work' ':!logs'` empty, 06 I2 audit). It is not a fresh build. I2 edits the five files below on top of HEAD of daily-fixes/2026-11-29, and 05 names that HEAD sha.

**The leftover `UNTRACKED CHANGE: ab4effa ...` entry is the person's decision.** ab4effa is a code-only commit already in branch history. Clearing it needs either a recorded exception in check_pipeline.py (a RULE_PATHS change that needs the person's OK) or a history rewrite before the PR that the person approves. This plan plans **no history rewrite** (no reset, rebase, amend, `update-ref` or force-push) and **no exception edit**. Round 2 only stops new entries. 05 and 06 report the ab4effa entry as present before round 2 and unchanged by it, and the PR body asks the person to choose.

### R2-1 (F-1): commit order, and the agent sentence
C12 (a correction to 03 Q2, binding on I2): "I2 commits the build first, as 120 r2 did" is replaced by: **I2 commits the build together with a first 05 change in one commit, then runs mutants at that commit's sha.** 120 r1 did the same (4ed3a6e = code + work/120/05, 06 F-1). 03 Q2's strictness is kept: mutants still run only with `--ref <sha>` on committed files, and that sha is the build commit. This meets run-item.md L19 ("I2 commits each code change together with its 05 change") and the UNTRACKED CHANGE rule, because the commit changes a step file (05) of an item that is open at its first parent (124 has no 07). I3 measured this order in scratch: ab4effa's tree plus a stub 05 in one commit gives `UNTRACKED CHANGE: none` (06 F-1, commit d31539f).

What the 05 in the build commit must hold: work/124/05-build-report.md must be **changed** by that commit (05 exists already from round 1, so the file existing is not enough; diff-tree must list it). The change is at least a `## Round 2 build` heading (the ROUND_BUILD_HEADING form, item 098) with the HEAD sha it builds on and the list of files changed. The suite output may be in it too. The mutant results are added after the run, in a later commit.

Round 2 order (replaces round 1 Order step (5) and "Commit the build." in the Mutants paragraph):
1. `git fetch origin`; `python3 scripts/check_pipeline.py`; paste the output in 05 (baseline). It is expected to include `UNTRACKED CHANGE: ab4effa ...`.
2. Edit the five files (R2 files below).
3. `python3 -m pytest -q tests/test_mutants.py`, then the full suite.
4. Write the `## Round 2 build` part of 05: base sha, files changed, suite output.
5. Commit the five files and work/124/05-build-report.md **in one commit**, with explicit paths (no `git add -A`, no `git commit -a`). This commit carries no log line. No code-only commit at any point.
6. Run mutants A and B (R2-4) with `--ref <the sha from step 5>`.
7. Add the runner output, Mutant base/rows lines and tables to 05 under the round 2 heading. Then `--log I2` and `scripts/commit_step.py` for 05 and the log line (run-item L17).
8. Real-repo checks: `python3 scripts/check_pipeline.py`. It prints the same entries as step 1 and **no new UNTRACKED CHANGE entry** (the step 5 commit is not listed; ab4effa still is). `python3.11 -m py_compile tests/test_mutants.py tests/test_pipeline_check.py` where python3.11 exists.

New agent sentence (replaces MB_AGENT in i2-builder.md, i3-verifier.md and a1-auditor.md, in the same place, found by the old text "Commit the build, then run mutants"). It has to fit I3 and A1, who never commit a build, so it names the commit, not who commits:

`Run mutants only at a commit that holds both the build and its item's 05 (I2 commits each code change together with its 05 change, never code alone, so check_pipeline.py prints no UNTRACKED CHANGE: entry; item 053), with scripts/mutants.py --ref <that sha> (no hand-written runner); paste its output whole; copy BASE onto Mutant base: and ROWS onto Mutant rows: (item 124).`

In the files, the inline code spans are the same as round 1's: backticks around `check_pipeline.py`, `UNTRACKED CHANGE:`, `scripts/mutants.py --ref <that sha>`, `Mutant base:` and `Mutant rows:`. (This plan line has no backticks so the exact text stays readable.) The test constant `MB_AGENT` in tests/test_pipeline_check.py is set to the exact text as written in the files.

Pin test: `test_mutant_base_agent_texts[f]` (same 3 ids, so run B's id count does not change) asserts `count(MB_AGENT) == 1` and a new constant `MB_AGENT_OLD = "Commit the build, then run mutants"` with `count(MB_AGENT_OLD) == 0` in each of the three files. The old text is the round 1 wording that led to ab4effa, so its absence is pinned.

The template sentence (MB_SENTENCE, "at the committed build sha") stays as it is: under R2-1 the build commit is the commit holding code and 05, so the sentence is still true. Templates are not edited in round 2.

### R2-2 (F-2): env line that is part of the expected text
The env check is `got != f"True {prefix}"` in two places: before BASE (L379) and per row (L438). u8 (`!=` to `not in` at BASE) survived because case (m)'s value `False None` is not a substring of `True <prefix>`. An empty line (the child printed nothing) or a bare `True` is a substring, so with the mutant they pass (RI-002: a missing value read as a pass; RI-012: no negative test where the expected text contains the value).

- (m2) `test_m2_env_line_part_of_expected_stops_before_base[empty|true-only]`: `_env_line` monkeypatched to return `''` and `'True'`. Expected: `_head(root) + [SELECT, "ENV ERROR (got '')"]` (and `"ENV ERROR (got 'True')"`), exit 2, no BASE line. Kills u8 (I3 probe p8: KILLED, 06 run P).
- (m2r) `test_m2r_row_env_line_part_of_expected_is_row_error[empty|true-only]`: `_env_line` monkeypatched to a wrapper that calls the real `_env_line` on its first call (BASE) and returns `''` / `'True'` on later calls. One row k1 `return 1` to `return 2`. Expected: `_head(root) + [SELECT] + _base(root) + ["k1 ERROR (ENV ERROR (got '')) | pytest not run", "ROWS 1"]` (and `got 'True'`), exit 1. No RESTORED line, because nothing is written before the env check (mutants.py L433-L443).
- New mutant u30 (row twin of u8), file scripts/mutants.py, anchor `            if got != f"True {prefix}":\n                verdict = f"ERROR (ENV ERROR`, replacement `            if got not in f"True {prefix}":\n                verdict = f"ERROR (ENV ERROR`. Expected KILLED by (m2r). The anchor includes the next line, so its count is 1. u8's anchor is followed by `        _say(f"ENV ERROR`, so the two anchors do not overlap.

### R2-3 (F-3): BASE exit 1 with 0 failed
u3 (BASE `rc != 0 or` dropped) is not equivalent. pytest can exit 1 with no failed and no error test (06 rc1 runs: a conftest `pytest_sessionfinish` that sets `session.exitstatus = 1`; `pytest.exit('stop', returncode=1)`, which also stops the run early). With u3, such a BASE prints `BASE exit 0`, which is the 122 aborted-pass shape (RI-016). Case (b) has 1 failed id, so the remaining `failed != 0` still fires and (b) cannot kill u3.

- (b2) `test_b2_base_exit_1_with_0_failed_stops[exit|hook]`, two shapes, each added to FILES only inside the test (`monkeypatch.setitem(FILES, ...)` before `_fixture`), so no other case's FILE lines change:
  - exit: `tests/test_exit.py` = `test_ok` (passes), `test_zz` (calls `pytest.exit("stop", returncode=1)`), `test_zzz` (passes); `--paths tests/test_exit.py`; row k1 on pkg/mod.py. Expected: `_head(root, ("pkg/mod.py", "tests/test_exit.py")) + ["SELECT tests/test_exit.py", "ENV True <p>", "BASE ERROR (exit 1, 0 failed, 1 passed, 0 errors, 0 skipped)"]`, exit 2, no row line, no ROWS.
  - hook: `tests/conftest.py` = `def pytest_sessionfinish(session, exitstatus):\n    session.exitstatus = 1\n`; default PATHS; row k1. The runner probes the tracked conftest.py (C7, mutants.py L120), so the head is `_head(root, ("pkg/mod.py", "tests/conftest.py", "tests/test_mod.py", "tests/test_tab.py"))`. Expected: `... SELECT, "ENV True <p>", "BASE ERROR (exit 1, 0 failed, 5 passed, 0 errors, 1 skipped)"`, exit 2.
  - The counts in both expected lines come from I3's junit (exit shape: `failures="0" errors="0" tests="1"`) and from the 6-id default selection. If I2 measures other counts, the assertion uses the measured exact line, 05 says why, and `exit 1, 0 failed` with no `BASE exit 0` line is kept. Expected: both kill u3 (I3 probe p3, exit shape: KILLED).
- (b2r) `test_b2r_row_exit_1_with_0_failed_is_error`, an edge case found in this round: R9's "exit 1 and 0 failed" row branch (`_row_verdict` L252-L253, `ERROR (exit 1 with 0 failed)`) was mapped to (h), but (h) has a failed id, so no test reaches that branch. FILES gets (in the test only) `tests/conftest.py` = `def pytest_sessionfinish(session, exitstatus):\n    pass  # hook-124\n`. Row `b2r` on file `tests/conftest.py`, anchor `    pass  # hook-124`, replacement `    session.exitstatus = 1`. tests/ has no `__init__.py`, so there is no module check (C4). Expected: the 4-file head, SELECT, `_base(root)` (6 ids, 5 passed, 1 skipped), `b2r ERROR (exit 1 with 0 failed) | 0 failed of 6 ids | ENV True <p>`, `RESTORED tests/conftest.py sha256 <hex12>`, `ROWS 1`, exit 1. The id set is unchanged, because the hook runs after every test, so R9 reaches the rc == 1 branch.
- New mutant u31, file scripts/mutants.py, anchor `    if rc == 1:\n        return "ERROR (exit 1 with 0 failed)", [], [], []`, replacement `    if False:\n        return "ERROR (exit 1 with 0 failed)", [], [], []`. With it, (b2r) falls through to `SURVIVED`. Expected KILLED by (b2r).

### R2-4 (F-5 inputs for I2): mutant runs at the round 2 build sha
Both runs are repeated at the step 5 sha, because the sha changes and 05 must show BASE and ROWS for the code it ships.
- Run A: `--paths tests/test_mutants.py`, rows u1-u10, u23-u29 (round 1 anchors unchanged) plus u30, u31: 19 rows. Expected BASE ids: 56 + 7 = 63 (m2 x2, m2r x2, b2 x2, b2r x1). I2 copies the measured count from the BASE line, never this number. Expected: every row KILLED except the round 1 measured survivors that are not u3 or u8 (none in 06 run A). u3 is killed by (b2), u8 by (m2), u30 by (m2r), u31 by (b2r).
- Run B: `--paths tests/test_pipeline_check.py -k mutant_base`, rows u11-u22 unchanged: 12 rows. Expected BASE ids 38, unchanged, because the agent-text pin keeps its 3 ids. I2 copies the measured count.
- Each run gets its own `Mutant base:` line, `Mutant rows:` marker, table and fenced output under `## Round 2 build`. The round 1 runs stay in 05 as written (history), marked as round 1.

### R2-5 (F-4, for I2)
05 Deviation 3's EQUIVALENT reasoning for u3 ("pytest exits 1 only when a test failed or errored") is refuted by measurement (06 F-3). I2 replaces it in the round 2 part of 05 with the measured u3 kill by (b2), and does not repeat the claim. The other EQUIVALENT candidates in Compound checks (`failed == 0` and `errors == 0` given rc == 0; the row `exit 0` half) are the other direction (exit 0 with failures) and are unchanged.

### R2 extra research (with sources)
1. pytest's `wrap_session` (_pytest/main.py) calls `config.hook.pytest_sessionfinish(session=session, exitstatus=session.exitstatus)` in its `finally` block and ends with `return session.exitstatus`. On `exit.Exception`, "if excinfo.value.returncode is not None: exitstatus = excinfo.value.returncode". So a sessionfinish hook that sets `session.exitstatus`, or `pytest.exit(..., returncode=1)`, makes the process exit 1 while no test failed. This is the source reason behind I3's two rc1 measurements and the (b2) shapes. https://docs.pytest.org/en/stable/_modules/_pytest/main.html
2. pytest API reference: `pytest.exit(reason[, returncode=None])`, "returncode: Return code to be used when exiting pytest." So returncode=1 is a documented use, not a quirk. https://docs.pytest.org/en/stable/reference/reference.html
3. Repo: the UNTRACKED CHANGE rule (check_pipeline.py L285-L293) needs the commit to change a step file of an open item. 05 already exists, so "the build commit holds 05" has to mean "changes 05" (R2-1). This was an edge case in I3's fix wording ("at least the file").

### R2 files to change
Five files, all edits; nothing new:
1. tests/test_mutants.py: cases (m2), (m2r), (b2), (b2r) (R2-2, R2-3).
2. tests/test_pipeline_check.py: `MB_AGENT` set to the new sentence, `MB_AGENT_OLD` added, `test_mutant_base_agent_texts` asserts both (R2-1).
3. .claude/agents/i2-builder.md: MB_AGENT replaced (R2-1).
4. .claude/agents/i3-verifier.md: MB_AGENT replaced (R2-1).
5. .claude/agents/a1-auditor.md: MB_AGENT replaced (R2-1).

Not changed in round 2: scripts/mutants.py, scripts/check_pipeline.py, templates/build-report.md, templates/verification.md, scripts/probe_guardrails.py, .claude/commands/run-item.md. Files 3-5 are RULE_PATHS files and need the person's OK in PR review. The PR body quotes the new sentence. work/124/05 is a step file, not counted.

### R2 tests and checks
- `python3 -m pytest -q tests/test_mutants.py`: all pass, with 7 more ids than round 1 (the measured count goes in 05).
- `python3 -m pytest -q tests/test_pipeline_check.py -k mutant_base_agent`: 3 passed.
- Full suite: the same pre-existing failure as round 1 (`test_repo_pipeline_has_no_skipped_items`, listing I3 FAIL 122/124, LOOP LIMIT 122 and `UNTRACKED CHANGE: ab4effa ...`) and no other failure. The round 2 build commit must not add an UNTRACKED CHANGE entry to that list.
- Runs A and B as in R2-4. Each env line is pasted (RI-015).
- Real-repo check as in R2-1 step 8.

### R2 rule trace
| Rule (source) | Plan line, or DROPPED: <reason> |
|---|---|
| 06 F-1: commit the build together with a first 05, then run mutants | R2-1 C12; round 2 order steps 4-6; "changes 05" (R2 research 3) |
| run-item.md L19: I2 commits each code change together with its 05 change; no UNTRACKED CHANGE entry | R2-1 step 5 (one commit) and step 8 (no new entry) |
| 03 Q2: strict `--ref` on a committed sha | Kept: R2-1, `--ref <step 5 sha>` |
| 06 F-1: fix MB_AGENT in i2/i3/a1 and its pin | R2-1 new sentence; `MB_AGENT` / `MB_AGENT_OLD` pin, 3 ids |
| 06 F-2: (m2) `''` and `'True'` at BASE, kills u8 | R2-2 (m2) |
| 06 F-2: row-side twin (mutants.py L438) plus a mutant | R2-2 (m2r), u30 |
| 06 F-3: (b2) exit 1 with 0 failed, kills u3 | R2-3 (b2) exit and hook shapes |
| R9 "exit 1 and 0 failed" row branch (found this round) | R2-3 (b2r), u31 |
| 06 F-4: u3 EQUIVALENT text removed from 05 | R2-5 (I2) |
| 06 F-5: rebuild on current branch code, re-run mutants | Base paragraph (ab4effa/85cec31, not a fresh build); R2-4 |
| 06: leftover `UNTRACKED CHANGE: ab4effa` | The person's decision (exception or approved rewrite). No history rewrite and no exception edit planned |
| Filter or window rule counts | None new. Run A BASE ids 63 and rows 19 are expected values, measured by I2 from the BASE/ROWS lines; run B 38/12 unchanged |
| Optional inputs | Child env line empty or partial: (m2), (m2r). BASE pass cut short with exit 1: (b2) |
| Rule text the person follows | None changed (process text only; RULE_PATHS edits need the person's OK in PR review) |

### R2 guardrail tests
- Missing input: child env line empty or truncated → (m2) at BASE (exit 2) and (m2r) per row (row ERROR, exit 1). Pinned by u8 and u30.
- Aborted BASE pass (exit 1, 0 failed; the RI-016 122 shape) → (b2) exit and hook. Pinned by u3.
- Aborted row run with the id set unchanged → (b2r). Pinned by u31.
- Commit-order rule → `test_mutant_base_agent_texts` (new text once, old text 0 times in each of the 3 agent files), plus the real-repo check: no new UNTRACKED CHANGE entry (R2-1 step 8).

### R2 expected result
- u3, u8, u30 and u31 are KILLED in run A, and every round 1 KILLED row stays KILLED. Run B is as in round 1 (12 KILLED).
- The round 2 build commit changes work/124/05-build-report.md together with the code, and `check_pipeline.py` lists no UNTRACKED CHANGE entry for it. `UNTRACKED CHANGE: ab4effa ...` is still listed and is left for the person.
- i2-builder.md, i3-verifier.md and a1-auditor.md each hold the new sentence once and "Commit the build, then run mutants" 0 times.
- 05 line unchanged: `RI-016: guardrail built (124); GUARDED when merged and case (d) or (b) fails on main with R3 or R7 removed`. Round 2 adds: (b2) also fails with R7's rc check removed (u3).

Self-check (round 2): new runner ids 2 (m2) + 2 (m2r) + 2 (b2) + 1 (b2r) = 7, so 56 + 7 = 63. Run A rows 17 + 2 (u30, u31) = 19. Run B ids: the pin test keeps its 3 parametrized ids, so 38. Files: 2 test files + 3 agent files = 5.

Recurring issues checked (round 2, logs/recurring-issues.md read first):
- RI-001 (ESCALATED): no new filter or window rule. The new counts (63 ids, 19 rows) are expected values, and the measured BASE/ROWS lines are what count. Cutoff 131 unchanged (work/13* not re-globbed by I1 this round; I2 re-checks at build time, as in Files 3).
- RI-014 (OPEN): no new git path. The real-repo check is the same command.
- RI-016 (OPEN, this item): (b2) and (b2r) close the aborted-pass hole (u3, u31), and R2-1 makes sure the runner's sha is a commit that also passes the 053 rule.
- RI-002 (GUARDED, checked): the empty env value is now an error at both sites (m2, m2r). No default is added.
- RI-007 (GUARDED, checked): F-1 is this shape (a code commit with no step file). R2-1 fixes the order and the agent text, and plans no history rewrite. ab4effa is left for the person.
- RI-010 (GUARDED, checked): the fit-check miss (F-1) is recorded in the round 1 fit-check paragraph. The agent duty is pinned by text (new once, old 0 times). I typed no log line, and this file ends with the Log fields line.
- RI-012 (GUARDED, checked): (m2)/(m2r) are the negative tests for the env text compare where the expected text contains the value.
- RI-006 (GUARDED, checked): no typed totals for I2 to copy. Counts come from the runner lines.
- RI-015 (GUARDED, checked): unchanged. Runs paste `ENV True <pyc>` lines. I1 ran no mutant.
- RI-009 (GUARDED, checked): no stash, no worktree and no scratch file made by I1.
- RI-003, RI-004, RI-005, RI-008, RI-011, RI-013: not touched (py_compile for the two test files stays in R2-1 step 8).

Sources (round 2): https://docs.pytest.org/en/stable/_modules/_pytest/main.html, https://docs.pytest.org/en/stable/reference/reference.html

Log fields: FIT WITH CHANGES | 5 files planned
