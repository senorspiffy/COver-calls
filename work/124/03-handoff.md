# 03 Research hand-off - 124
Status: READY
## Fact check
R3 has no shell (tools: Read, Write, Glob, Grep, WebSearch, WebFetch). Repo facts were re-read with Read (line numbers as Read printed them) and Grep on branch daily-fixes/2026-11-29. Every external URL in 01 and 02 was re-fetched with WebFetch on 2026-11-29; non-English quotes were checked against the original-language text WebFetch returned. The editable-install point uses the orchestrator's measurement (2026-11-29 23:34 UTC: `pip show ccbot` gives "Package(s) not found"; `import ccbot` from /tmp gives ModuleNotFoundError; from the repo root it imports the repo's ccbot/__init__.py).

| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 E1: in 120 r1, 9 of 11 rows printed `44 passed, 566 deselected` with no FAILED line, M4 printed `1 failed, 43 passed`, and only M-pin and M-id ran 53 | work/120/05-build-report.md L218-L220; work/120/06-verification.md L28-L30 | WRONG | Fixed: 8 rows printed `44 passed` (A-nocolor, A-noext, A-notextconv, A-noprefix, A-U0, A-add, M-T120, M-T120b; 05 L218). M4 printed `1 failed, 43 passed` (L219), so 9 rows ran 44 ids. 8 + 1 + 2 = 11. 06 L28 also says "9 of the 11" but names only 8 |
| 01 E1: the cause was I2's `mut.py` writing and restoring from `orig/<file>` while the worktree's test file stayed the pre-build copy until the 10th mutant | 120/06 L32 | VERIFIED | |
| 01 E2: in 120 r2 the pre-check covered 3 shas, 7 `def test_added_flag_` functions and an unmutated 53 | 120/06 L140-L145 | VERIFIED | L142 |
| 01 E3: 122 r2's first e-row pass was stopped after e3, which had been marked KILLED by `test_repo_pipeline_has_no_skipped_items` alone (`1 failed, 736 passed`). It was fixed with `--deselect` plus BUILD-EQ | work/122/05-build-report.md L173, L207-L208 | VERIFIED | |
| 01 E4: 122 r2 m-rows ran their own named tests. The only baselines were BUILD (21 ids) and BUILD-EQ (736) | 122/05 L177-L211 | VERIFIED | |
| 01 E5: 122 r2 ran at 1501b0c with the round-2 test file copied in, and porcelain showed ` M tests/test_pipeline_check.py` | 122/05 L169 | VERIFIED | |
| 01 E6: A1's runners for 120 and 122 "already did (a)-(d)" and compared totals, not id sets | logs/audit/2026-11-29-120.md L10-L13; logs/audit/2026-11-29-122.md L10-L13, L64-L65 | WRONG | Fixed: A1 did (a) and (b) (`git show HEAD:<file>` compare; 122's runner prints `pre: ... == HEAD:...`), (c) a BASE row, and only the total-count half of (d). Neither runner compared id sets or limited kills to ids that passed in BASE |
| 01 E7: probe_guardrails has worktree add/remove/prune (L339-L354), anchor count (L273-L275), compile check (L279-L283), exit code + junit (L9, L123-L159), junit_key (L111-L117), baseline errors (L237-L259, L299-L309), worktree_clean (L197-L201, L375-L376), PYTEST_ADDOPTS dropped (L162-L165) | scripts/probe_guardrails.py (Read) | VERIFIED | |
| 01 E8: baseline errors are pinned: target not found, pytest exit 4, exit 1 with 1 failed, timeout 1 s | tests/test_probe_guardrails.py L134, L135, L137, L166, L182 | VERIFIED | |
| 01 E9: (i) no id-set compare (classify L140-L159); (ii) no hash; (iii) `_child_env` has no PYTHONPYCACHEPREFIX | probe_guardrails.py L140-L165; no `hashlib` import (L13-L23) | VERIFIED | |
| 01 E10: `requires-python = ">=3.10"` | pyproject.toml L9 | VERIFIED | |
| 01 E11: no .gitattributes; .gitignore lists `__pycache__/` and `.pytest_cache/` | Glob `**/.gitattributes`: none; .gitignore L11-L12 | VERIFIED | |
| 01 E12: templates have a `Mutant rows:` line and "BUILD (unmutated) is not a row", and no `Mutant base:` field | templates/build-report.md L12-L13; templates/verification.md L10-L11 | VERIFIED | |
| 01 G1: `worktree add` creates the worktree and checks out the commit-ish, sharing everything but per-worktree files | https://git-scm.com/docs/git-worktree | VERIFIED | |
| 01 G2: `--detach` "With add, detach HEAD in the new worktree." | https://git-scm.com/docs/git-worktree | VERIFIED | |
| 01 G3: `remove` (clean only unless --force) and `prune` | https://git-scm.com/docs/git-worktree | VERIFIED | |
| 01 G4: `<rev>:<path>` names a blob or tree; `./` and `../` paths are relative to the cwd | https://git-scm.com/docs/gitrevisions | VERIFIED | The page adds "The given path will be converted to be relative to the working tree's root directory" |
| 01 G5: `git show` on a blob shows the plain contents | https://git-scm.com/docs/git-show | VERIFIED | |
| 01 G6: bare `git cat-file blob <sha>:<path>` applies no filter (marked UNVERIFIED as a doc sentence) | https://git-scm.com/docs/git-cat-file | WRONG | Fixed: the doc does say it. OUTPUT: "If <type> is specified, the raw (though uncompressed) contents of the <object> will be returned." `--filters`/`--textconv` are the only filtering options |
| 01 G7: an unspecified text attribute uses core.autocrlf, and smudge output updates the worktree file on checkout | https://git-scm.com/docs/gitattributes | VERIFIED | Both sentences verbatim |
| 01 G8: `hash-object` hashes a named file and `--no-filters` ignores input filters, EOL included | https://git-scm.com/docs/git-hash-object | VERIFIED | |
| 01 G9: `--porcelain` output "will remain stable across Git versions and regardless of user configuration" | https://git-scm.com/docs/git-status | VERIFIED | |
| 01 G9: `--untracked-files` defaults to `all` | https://git-scm.com/docs/git-status | WRONG | Fixed: `all` is the default only when `-u` is given with no mode. "When -u option is not used, untracked files and directories are shown (i.e. the same as specifying normal)", and `status.showUntrackedFiles` can change that default. The runner must pass `--untracked-files=all` explicitly (map step 1, test f) |
| 01 G9: probe_guardrails uses `--untracked-files=no`, so its clean check misses an untracked file | probe_guardrails.py L199 | VERIFIED | |
| 01 P1: pytest exit codes 0-6 and their meanings | https://docs.pytest.org/en/stable/reference/exit-codes.html | VERIFIED | Exit 3 adds "or a plugin raised while importing" |
| 01 P1: BASE passes only on exit 0, a kill needs exit 1, and exits 2-6 are named errors | same; probe_guardrails.py classify L145-L146 | VERIFIED | |
| 01 P2: a mutant that breaks a test module's import makes pytest exit 2 (UNVERIFIED in docs) | tests/test_probe_guardrails.py L115, L133 | WRONG | Fixed: the docs still list 2 only as "interrupted by the user", but the repo pins the behaviour. Probe d2 (`# marker` → `import nosuchmod_074` in pkg/mod.py, imported by tests/test_mod.py) asserts `ERROR (pytest exit 2)`, and that test is in the passing suite |
| 01 P3: `pytest --junit-xml=path` writes an XML result file | https://docs.pytest.org/en/stable/how-to/output.html | VERIFIED | |
| 01 P4: node-id form (`::`, `[...]`) and `-k` is case-insensitive | https://docs.pytest.org/en/stable/how-to/usage.html | VERIFIED | |
| 01 P4: a stale test file changes the `-k` id set, which is how 120 got 44 instead of 53 | 120/06 L32; 120/05 L218-L220 | VERIFIED | |
| 01 P5: `pytest --collect-only -q` lists ids | https://docs.pytest.org/en/stable/how-to/usage.html | VERIFIED | |
| 01 P6: `-p no:NAME`, and PYTEST_ADDOPTS can carry it | https://docs.pytest.org/en/stable/how-to/plugins.html | VERIFIED | |
| 01 P6: the cache plugin's internal name is `cacheprovider`, with `--lf`/`--ff` | https://docs.pytest.org/en/stable/how-to/cache.html | VERIFIED | |
| 01 P6: probe_guardrails already drops PYTEST_ADDOPTS and passes `-p no:cacheprovider` | probe_guardrails.py L163, L170 | VERIFIED | |
| 01 P7: `--rootdir` forces a dir and "rootdir is NOT used to modify sys.path/PYTHONPATH" | https://docs.pytest.org/en/stable/reference/customize.html | VERIFIED | |
| 01 Y1: `hashlib.sha256([data, ]*, usedforsecurity=True)` and `hexdigest()` | https://docs.python.org/3/library/hashlib.html | VERIFIED | |
| 01 Y2: `file_digest` was "Added in version 3.11" | https://docs.python.org/3/library/hashlib.html | VERIFIED | |
| 01 Y3: PYTHONPYCACHEPREFIX (3.8) and PYTHONDONTWRITEBYTECODE descriptions | https://docs.python.org/3/using/cmdline.html | VERIFIED | |
| 01 Y4: `-I` "ignores all PYTHON* environment variables" | https://docs.python.org/3/using/cmdline.html | VERIFIED | Same page: in isolated mode Python also "does not prepend ... sys._path0 to sys.path", so `-I` would also stop the worktree's ccbot being imported from the cwd. That is a second reason to ban it |
| 01 Numbers: 53 − 44 = 9 ids missing; 2 of 11 rows ran 53 | 120/06 L28-L30; 120/05 L220 | VERIFIED | |
| 01 Numbers: 1 + 736 = 737; 736 + 1 deselected = 737 | 122/05 L173, L208 | VERIFIED | |
| 01 Numbers: a BASE on the undeselected selection exits 1, and the id rule gives e1-e3 no kill | reasoning on 122/05 L173 | VERIFIED | Under map step 1 the run stops at `BASE ERROR` (exit 2) before any row |
| 01 Fit: process/test tooling only; the $3k limits do not apply | request.md; map below (scripts/, tests/, templates/, .claude/agents/) | VERIFIED | |
| 01 Q4: 120's stale file was a test file that 9 rows did not mutate | 120/06 L32 ("The 9 mutants of check_pipeline.py and the template") | VERIFIED | |
| 01 Q6: 122 is open (I3 FAIL r3, then round 4) | logs/implementation/2026-11-29.md L18-L21 | WRONG | Fixed: round 4 has run. I2 at 21:02, then `21:35 \| I3 \| 122 \| FAIL` (L21). 122 is still open after 4 rounds |
| 01 Q7: a syntax-error mutant fixture would pin exit 2 | probe_guardrails.py L279-L283; tests/test_probe_guardrails.py L114, L132 | WRONG | Fixed: a syntax-error mutant never reaches pytest. It gets `ERROR (mutation does not compile ...)` (probe d). The exit-2 fixture is an import-error mutant (probe d2, P2 row); map step 2 (i) copies it |
| 02: RI-016 is OPEN with 0 counted and 2 near misses; GUARDED condition at L174 | logs/recurring-issues.md L169-L175 | VERIFIED | |
| 02: 120 near miss (logs/audit/2026-11-29-120.md L107, L113) | that file L104-L108, L113-L118 | VERIFIED | |
| 02: 122 near miss (logs/audit/2026-11-29-122.md L148, L171-L173) | that file L145-L148, L171-L173 | VERIFIED | |
| 02: "120 had 3 hand-written runners and 122 had 5, plus A1's own" | 120 audit L119; 122 audit L177-L178 | WRONG | Fixed: both counts include A1's. 120: "I2, I3 and A1 each wrote a `mut.py`" = 3. 122: five, including A1's mut.py and full.py |
| 02: RI-015 needs both env vars and the env line; probe `_child_env` sets only DONTWRITEBYTECODE | recurring-issues.md L162-L167; probe_guardrails.py L162-L165; tests/test_probe_guardrails.py L282-L288 | VERIFIED | |
| 02: RI-012: read status, not text; probe reads exit + junit | recurring-issues.md L141-L144; probe_guardrails.py L9, L140-L159 | VERIFIED | |
| 02: `Mutant rows:` / `ROWS` start at item 124 | recurring-issues.md L79; scripts/check_pipeline.py L486 `MUTANT_ROWS_FROM = 124` | VERIFIED | |
| 02: RI-008 and `file_digest` 3.11+ | recurring-issues.md L103-L108 | VERIFIED | |
| 02: RI-010 root cause (duty only in agent text) | recurring-issues.md L120-L122 | VERIFIED | |
| 02: the 2026-11-28 full-search cycle used French, Russian and Dutch for 119, 120, 122 and 123 | logs/research/2026-11-28.md L9-L12 | VERIFIED | |
| 02: no R2 line is logged yet for 2026-11-29 | logs/research/2026-11-29.md L9-L14 | WRONG | Fixed: R2 lines for 130 (23:31), 129 (23:32), 127 and 128 (23:33) come before 124's (23:34). 127-129 used the same 7 languages. Not load-bearing: no map step depends on the language choice |
| 02 FOR 1: the runner makes its own detached worktree from `<sha>` (probe pattern L339-L354) | probe_guardrails.py L339-L354 | VERIFIED | |
| 02 FOR 1 / hole 2: a "default-mode" `git status --porcelain` includes untracked files | https://git-scm.com/docs/git-status | WRONG | Fixed: the default is `normal` and user config can set it to `no`. Use `--untracked-files=all` explicitly. Test (f) sets `status.showUntrackedFiles=no` in the fixture |
| 02 FOR 1: cargo-mutants builds and runs the tree in a temp dir before mutating, so the tests pass "in the copy of the tree that cargo-mutants will mutate" | https://mutants.rs/baseline.html | VERIFIED | Both sentences verbatim |
| 02 FOR 2: an id-level rule stops a kill coming from an id that was already failing in BASE | reasoning; 122/05 L173 | VERIFIED | Holds only when BASE ran the same selection. Map step 1 has one selection per run |
| 02 FOR 2: Mandarin quote (guru99 zh-CN) and translation | https://www.guru99.com/zh-CN/mutation-testing.html | VERIFIED | Both sentences verbatim; translation correct |
| 02 FOR 2: Korean quotes (guru99 ko) and translation | https://www.guru99.com/ko/mutation-testing.html | VERIFIED | All three verbatim; translation correct |
| 02 FOR 2: Portuguese quotes (guru99 pt) and translation | https://www.guru99.com/pt/mutation-testing.html | VERIFIED | All three verbatim; translation correct |
| 02 FOR 2 / table: German quotes (Infect; tot/lebendig; "Jeder Mutant ...") and translation | https://seblog.cs.uni-kassel.de/wp-content/uploads/2024/06/02_GKI4ST_Mutationstesten.pdf | VERIFIED | All three verbatim; translation correct |
| 02 FOR 2: reuse `junit_key`/`read_junit`/`classify` (L111-L159) and `_baseline` (L237-L259), pinned L134-L182 | probe_guardrails.py; tests/test_probe_guardrails.py | VERIFIED | |
| 02 FOR 2: a set compare catches 120's 44-vs-53 without a hash | arithmetic: 53 ids ≠ 44 ids | VERIFIED | |
| 02 FOR 3: a runner `ROWS <k>` line fits 122's check | check_pipeline.py L490 `ROWS ([0-9]+)(?: .*)?` | VERIFIED | `ROWS 2` fullmatches with group 2 (Self-check) |
| 02 FOR 3: mutmut "keeps the data ... in the `mutants/` directory" and "runs your test suite to collect stats, then forks one child per mutant" (no URL in 02) | https://raw.githubusercontent.com/boxed/mutmut/master/README.rst | WRONG | Fixed: source added. Both sentences verbatim in mutmut's README |
| 02 AGAINST 1: 122's m-rows each ran their own named tests, so a strict single BASE would make them ERROR | 122/05 L177-L211 | VERIFIED | Decision Q1 below: one selection per run. A1's 122 runner ran the m-rows on one 66-id selection, and 3 of 3 m-rows were killed (122 audit L65-L74) |
| 02 AGAINST 1: the repo parametrizes over code tables (`test_drop_each_input[9]`, `test_scan_calendar_raises_outside_table[2]`) | recurring-issues.md L31, L54 | VERIFIED | |
| 02 AGAINST 2: autocrlf/smudge give a false STALE (fail closed), and the repo has no .gitattributes | gitattributes doc; Glob | VERIFIED | |
| 02 AGAINST 2: Stryker "alias imports resolve to the local project rather than the sandbox" | https://stryker-mutator.io/docs/stryker-js/troubleshooting/ | WRONG | Fixed: those are R2's words in quotes. The page says "it always imports from the local project instead of the sandbox used by Stryker" (module-alias section). The point stands |
| 02 AGAINST 2: whether ccbot is installed editable from the main checkout is UNVERIFIED | orchestrator measurement 2026-11-29 23:34 UTC; https://docs.python.org/3/using/cmdline.html (`-m`); pyproject.toml L20-L21; tests/conftest.py L7 | WRONG | Fixed: ccbot is not installed. Imports come from cwd/sys.path. `python -m` puts the current directory at the start of sys.path, so a child run with cwd=<wt> imports the worktree's ccbot. Tests reach scripts/ through conftest's `REPO = Path(__file__).resolve().parents[1]`, which is the worktree there. probe's `module_file` check is still kept as the proof for each mutated module |
| 02 AGAINST 2: probe's `module_file` check (L181-L194, L290-L297) | probe_guardrails.py | VERIFIED | |
| 02 AGAINST 2: I2 sometimes runs mutants before the build commit exists; a strict rule needs an i2 sentence (RULE_PATHS) | 122/05 L169; check_pipeline.py L562 | VERIFIED | |
| 02 AGAINST 3: ICSE 2026 abstract quotes on flakiness | https://conf.researchr.org/details/icse-2026/icse-2026-research-track/83/Test-Flimsiness-Characterizing-Flakiness-Induced-by-Mutation-to-the-Code-Under-Test | VERIFIED | |
| 02 AGAINST 3: a flaky id in this repo can give a false kill (repo flakiness UNVERIFIED) | none | UNSUPPORTED | Removed: no flaky test is measured or named. The general risk is in the ICSE row. The map lists a second BASE run as follow-up F-b only |
| 02 AGAINST 3: cost quotes (pt, ko, es) | guru99 pt/ko; https://blog.donweb.com/pruebas-mutacion-agentes-ia-stryker-mcp/ | VERIFIED | |
| 02 AGAINST 3: "at least 8 fixtures" (R2 estimate) | reasoning | WRONG | Fixed: map step 2 lists 21 runner cases ((a)-(s) plus (c2), (f2)), and step 4 lists 18 check cases (b1-b18) plus 3 boundary/gate tests |
| 02 AGAINST 3: 122 still open (I3 FAIL r3/r4) | recurring-issues.md L121 | VERIFIED | |
| 02 table: Stryker "No tests were executed. Stryker will exit prematurely. Please check your configuration." | https://stryker-mutator.io/docs/stryker-js/troubleshooting/ | VERIFIED | |
| 02 table: Tencent note (Win10 failed, Linux worked) and translation | https://cloud.tencent.com/developer/article/2008345 | VERIFIED | |
| 02 table: donweb Spanish quotes and translation | https://blog.donweb.com/pruebas-mutacion-agentes-ia-stryker-mcp/ | VERIFIED | |
| 02 table: Thoughtworks es "pruebas incompletas o sin valor que crean una falsa sensación de confianza" | https://www.thoughtworks.com/es/radar/tools/pitest | VERIFIED | Original starts "introduciendo ..." |
| 02 table: zenn quotes on mutmut's cache and translation | https://zenn.dev/notrogue/articles/09dc9e0575a3ad | VERIFIED | The cache is `.mutmut-cache` |
| 02 hole 8: `Mutant base:` and `Mutant rows:` start at the same item (124) | Glob work/1[2-9]*/request.md: highest ID 130; check_pipeline.py L484-L486 | WRONG | Fixed: `MUTANT_BASE_FROM = 131`, the floor above every item in work/ (125-130 are open). At 124, the 05s of 125-130 committed before 124's constant exists would be RULE NOT SEEN, which breaks the real-repo pin (tests/test_pipeline_check.py L253). 122 used the same rule |
| 02 hole 13: agent-text and template edits are RULE_PATHS edits that need the person's OK | check_pipeline.py L562 | VERIFIED | scripts/check_pipeline.py is also in RULE_PATHS |

**Totals:** 88 rows checked → **72 VERIFIED as-is**, **15 fixed**, **1 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
1. 02 AGAINST 3: "a flaky id can give a false kill" applied to this repo. No flaky test is measured. Only the general ICSE point is kept, and the second BASE run is follow-up F-b.

## Decisions on the open questions (01 Q1-Q7, 02 holes)
- Q1 selection: one selection per runner run, one BASE per run, and every row runs that selection. Several selections mean several runs. Each run prints its own BASE and `ROWS` lines and gets its own table, `Mutant rows:` marker and `Mutant base:` line, which keeps 122's one-table-per-run pairing. A row whose id set differs from BASE's is `IDS CHANGED`. It is never KILLED or SURVIVED, and the run exits 1 (02 AGAINST 1's parametrized-table case).
- Q2 uncommitted build: strict. The runner takes `--ref` and makes its own worktree, and it has no option to use a caller's worktree or copy files in. I2 commits the build first, as 120 r2 did (120/06 L141). One i2 sentence covers it (map step 6).
- Q3 hash: sha256 of the worktree bytes against sha256 of `git cat-file blob <sha>:<path>` (raw contents, G6 row). The STALE text names core.autocrlf and filter config. No .gitattributes is added.
- Q4 probed files: the mutated files, every file `git ls-tree -r --name-only <sha> -- <path>` lists for each `--paths` entry, every tracked `conftest.py`, and `pyproject.toml`. Then `git status --porcelain --untracked-files=all` must print 0 lines before BASE and after each restore.
- Q5 reuse: scripts/mutants.py imports `junit_key`, `read_junit` and `JunitError` from scripts/probe_guardrails.py (loaded by path, as check_handoff does with check_pipeline), with no second copy. probe_guardrails.py is not changed, so tests/test_probe_guardrails.py stays green unchanged. Its PYTHONPYCACHEPREFIX gap is follow-up F-a.
- Q6 check: `mutant_base_problems` from `MUTANT_BASE_FROM = 131`, gated like 122. It pairs `Mutant base:` lines with fenced `BASE exit 0 ...` lines, as 122 pairs markers with `ROWS`.
- Q7: the import-error fixture (i) pins exit 2 → ERROR. The compile check refuses a syntax-error mutant before pytest runs (k).
- Flakiness: BASE runs once. This is stated as a known limit in the docstring and in 05, and the second BASE run is F-b.

## Implementation map
| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 0 | Build order: start only after 122 is final on this branch (I3 PASS and A1 PASS; today it is I3 FAIL r4, logs/implementation/2026-11-29.md L21). Re-read at build time: templates/build-report.md L11-L13, verification.md L9-L11, `SITE_ROWS`, and the item-122 block in `incomplete()` (check_pipeline.py L1287-L1300 today; find it by name). Do not touch 125's scripts/conjuncts.py. If 125 is merged first, take 04's Compound-checks list from its output | branch state | – | I1 notes the 122 commit it builds on | – |
| 1 | New scripts/mutants.py. CLI: `python3 scripts/mutants.py --ref <sha> --rows <rows.json> --paths <p> [<p> ...] [-k <expr>] [--deselect <nodeid>]... [--scratch <dir>] [--timeout 600] [--repo <root>]`. rows.json is a list of `{"id","file","anchor","replacement"}`. Rules R1-R12 below | repo at `--ref`; rows.json | stdout block (R3-R11); exit 0/1/2 | step 2 cases; step 7 mutants | Anchor rule: exactly 1 occurrence, as probe (10 of 10 shipped probes pass `count == 1`, `test_shipped_probes_well_formed` L258). Selection: a common selection ran every row in A1's runs (122: 6 of 6 rows at 66 ids = BASE; 120: 8 of 8 at 71 ids; audits L13 / L53). Cost: about 4-12 s per row on a `-k` selection (122 audit L65-L77; 120/06 L65-L131), 205 s on the whole pipeline file (122 audit L84-L86) |
| 2 | New tests/test_mutants.py on a committed fixture repo (the test_probe_guardrails `_fixture` pattern). Cases (a)-(s), (c2), (f2) below, each asserting exact lines and the exit code | fixture repo | named tests | each case asserts its exact expected lines (Self-check) | 21 cases; tiny repo, 1-4 pytest runs each (test_probe_guardrails runs 13 probes in one test, L105-L146) |
| 3 | scripts/check_pipeline.py: `MUTANT_BASE_FROM`, `MUTANT_BASE_VALUE`, `BASE_LINE` (exact source in Rules for step 3; fullmatch only); `mutant_base_problems(text, step)` (rules B1-B6), called for 05 and 06 of every item with int(ID) >= MUTANT_BASE_FROM, gated by `_rule_seen(item_dir, step, "MUTANT_BASE_FROM", env)` and `unsure(step)` like the 122 block; a docstring paragraph "Item 124 (RI-016)" | 05/06 via `_read`; `_md_lines` states | INCOMPLETE `<ID> (<step> ... (item 124))`; RULE NOT SEEN `no Mutant base check` | step 4 cases | Cutoff: 0 of 0 real 05/06 at ID >= 131 (Glob work/1[2-9]*/request.md: highest 130; Glob work/1[2-3][0-9]/0[5-6]*: none for 124-130; 2026-11-29), so 0 real files change status. If an item above 130 exists at build time, I2 sets the floor to max ID + 1 and says so in 05. Marker: Grep `Mutant base` outside work/124: 0 hits in templates/scripts/tests (only RI-016's text in logs/recurring-issues.md L173), so no old line collides |
| 4 | tests/test_pipeline_check.py: cases b1-b18 through `mutant_base_problems` (b18 through `mutant_rows_problems`); boundary tests at 131 and 130; a gate test (05 commit whose check_pipeline.py lacks `MUTANT_BASE_FROM = ` → RULE NOT SEEN, no INCOMPLETE); SITE_ROWS + k rows and `len(SITE_ROWS) == old + k` | fixture texts | named tests | each asserts its exact entry list | 18 + 3 cases; SITE_ROWS 18 today (L6637), I2 re-reads |
| 5 | templates/build-report.md and verification.md: insert two lines directly under the `Suite:` line (05) / the round-heading sentence (06), above 122's sentence, leaving 122's sentence and placeholder unchanged. First the sentence "Run mutants only with `python3 scripts/mutants.py` at the committed build sha; paste its whole output in the same fence as its `ROWS` line; put one `Mutant base:` line per run directly above that run's `Mutant rows:` marker, never between the marker and its table; copy n and the 12-hex sha from the fenced `BASE exit 0` line; a run that exits 2 is not evidence (item 124)." (06 adds: "05's BASE line is quoted in prose, never in a fence"). Then the placeholder `Mutant base: <n> ids at <sha12, from the runner's fenced BASE line>; or none (<reason>)` | template text | 2 lines per template | b3: the unfilled placeholder gives the value entry; b18: the placement clause; 122's template tests stay green | – |
| 6 | .claude/agents/i2-builder.md (mutant sentence, L19 today), i3-verifier.md (L14), a1-auditor.md (L38): one sentence each, "commit the build, then run mutants with `scripts/mutants.py --ref <build sha>` (no hand-written runner); paste its output whole; copy BASE onto `Mutant base:` and ROWS onto `Mutant rows:` (item 124)." | agent text | agent text | a text-pin test per file (item 082 pattern) | – |
| 7 | I2 runs mutants of the new code with scripts/mutants.py itself at the build sha (the main checkout's copy runs and the worktree's copy is mutated). Rows u1-u12 below. 124's own 05 carries `Mutant rows:` (MUTANT_ROWS_FROM 124 applies) and `Mutant base:` | built code | 05 mutant table + fenced runner output | each row KILLED by its named case (Self-check) | 12 rows mapped |
| 8 | Real repo after the build: `python3 scripts/check_pipeline.py`, full suite, `pytest tests/test_probe_guardrails.py` unchanged | HEAD | exit as before; INCOMPLETE none; RULE NOT SEEN only 083 | tests/test_pipeline_check.py L228-L253 stays green | 0 items >= 131 today, so 0 new entries |
| 9 | Guardrail proof (BUG): case (d) is 120's shape (an unmutated test file differs from the commit → `STALE`, exit 2, no BASE). Case (b) is 122's shape (a red test in the selection → `BASE ERROR`, exit 2, no row). I3 pastes `mutant_base_problems` for 124's own 05 and 06 (both must be `[]`; 124 < 131, so check_pipeline does not check them) | 05, 06 | pasted output | I3 06 | – |

Rules for step 1 (exact):
- R1 Setup (exit 2, nothing run; each prints one `SETUP: <why>` line): git missing; `--ref` not a commit; `--scratch` missing or inside the repo; no `--paths`; rows.json unreadable or not a list; a row missing a key; a duplicate id; an id that does not fullmatch `[A-Za-z][A-Za-z0-9_.-]*` or is one of `BASE ROWS ENV FILE REF SELECT CLEAN STALE DIRTY SETUP STOPPED RESTORED`; a row file not in the commit (`git cat-file -e <sha>:<file>` fails); worktree add failed.
- R2 Worktree: `git worktree add --detach -q <tmp>/wt <sha>` inside `tempfile.TemporaryDirectory(dir=<scratch or system tmp>)`; `worktree remove --force` and `prune` in `finally`. Print `REF <ref> = <sha40>`. There is no option to use an existing worktree.
- R3 File check, before anything else runs: for each probed file (Q4), print `FILE <path> sha256 <hex64> == <sha12>:<path>` when sha256(worktree bytes) equals sha256(stdout of `git cat-file blob <sha>:<path>`). Otherwise print `STALE: <path> sha256 <wt12> != <sha12>:<path> <blob12> (check core.autocrlf and filter config)` and exit 2. Use `hashlib.sha256(path.read_bytes())`, never `file_digest` (3.10). If the blob read fails: `NOT IN COMMIT: <path>`, exit 2.
- R4 Clean: `git -C <wt> status --porcelain --untracked-files=all`. If git fails: `SETUP: git status failed (<rc>)`, exit 2, never read as clean. Any output line: one `DIRTY: <line>` per line, exit 2. 0 lines: `CLEAN 0 lines`.
- R5 Env per pytest run: a fresh `tempfile.mkdtemp(prefix="pyc-<run>-")` prefix; child env = os.environ minus PYTEST_ADDOPTS, plus PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX=<prefix>. Check: run `[sys.executable, "-c", "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"]` with that env and cwd=<wt>. Its stripped stdout must equal `f"True {prefix}"` exactly (RI-012). Otherwise `ENV ERROR (got '<text>')`, which is exit 2 before BASE and a row ERROR after. Print `ENV True <prefix>`. The child never gets `-I` (Y4).
- R6 pytest command: `[sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rfE", f"--rootdir={wt}", f"--junit-xml={x}", *paths, *(["-k", expr] if expr else []), *[f"--deselect={d}" for d in deselects]]`, cwd=<wt>, timeout. Results come from the exit code plus `read_junit` only, never from text. Print `SELECT <the selection args joined by spaces>` once.
- R7 BASE (not a row): ok only if the run did not time out, exit 0, junit was read, 0 failed, 0 error, and at least 1 passed. Then print `BASE exit 0 | <n> ids | <sha12> | <p> passed, <s> skipped` (n = number of junit keys). Otherwise print `BASE ERROR (<why>)` (`timeout <t> s`, `pytest exit <rc>`, `no junit result`, `exit <rc>, <f> failed, <p> passed, <e> errors, <s> skipped`, `0 passed`) and its `FAILED`/`ERROR` id lines, then exit 2 with no row run.
- R8 Row, in rows.json order: anchor count c ≠ 1 → `<id> ANCHOR MISSING (count <c>)`. A `.py` mutant that does not compile → `<id> ERROR (mutation does not compile: <msg>, line <n>)`. A mutation that does not change the file → `<id> ERROR (mutation does not change the file)`. If the file is an importable module (a `.py` path under ccbot/ or a fixture package), the `module_file`-style check must resolve to the worktree file, else `<id> ERROR (code under test is <where>)`. Then write, run R5+R6 and restore (R10).
- R9 Verdict, first match wins: timeout → `ERROR (timeout <t> s)`; exit not in (0, 1) → `ERROR (pytest exit <rc>)`; no junit → `ERROR (no junit result)`; any error id → `ERROR (<e> errors)`; id set ≠ BASE's → `IDS CHANGED (-<a> +<b>)` plus one `MISSING <id>`/`EXTRA <id>` line each. Then K = ids passed in BASE and failed in the row: exit 1 with K non-empty → `KILLED`; exit 1 with K empty → `ERROR (failed only ids not passed in BASE: <ids>)`; exit 0 and 0 failed → `SURVIVED`. The line is `<id> <verdict> | <f> failed of <n> ids | ENV True <prefix>`, then `    FAILED <nodeid>` for each id in K.
- R10 Restore after each row: write the original bytes back, re-hash against the blob, and re-run R4. Any mismatch → `NOT RESTORED: <path> (<why>)`, `STOPPED: <m> rows not run`, exit 2, no ROWS line. Otherwise `RESTORED <path> sha256 <hex12>`.
- R11 End: `ROWS <k>`, where k = number of rows in rows.json (BASE is not a row). Exit 0 if every row is KILLED or SURVIVED, else exit 1.
- R12 Docstring: the exit codes, "BASE runs once (no flake re-run)", and "a kill is a failed id that passed in BASE".

Runner cases for step 2. The fixture repo has pkg/mod.py (`def f(): return 1`, `G = 1`, `FLAG = False`, `TABLE = (1, 2)`, `def h(): return 3`, `# marker`, and `# dup` twice) and these tests: tests/test_mod.py with test_f, test_g, test_flag (skips unless mod.FLAG, then `assert False`) and test_fx (its fixture asserts `mod.h() == 3`); tests/test_tab.py `test_t` parametrized over mod.TABLE; tests/test_red.py with test_ok (passes) and test_bad (fails); tests/test_slow.py. The default selection `--paths tests/test_mod.py tests/test_tab.py` has 6 ids: 5 passed, 1 skipped.
- (a) rows k1 `return 1`→`return 2`, s1 `# marker`→`# changed`: `BASE exit 0 | 6 ids | <sha12> | 5 passed, 1 skipped`; `k1 KILLED | 1 failed of 6 ids`, `    FAILED tests/test_mod.py::test_f`; `s1 SURVIVED | 0 failed of 6 ids`; `ROWS 2`; exit 0; repo bytes unchanged; worktree count 1.
- (b) `--paths` + tests/test_red.py: `BASE ERROR (exit 1, 1 failed, 6 passed, 0 errors, 1 skipped)`, no row line, no ROWS, exit 2 (122 shape).
- (c) `-k nosuch`: `BASE ERROR (pytest exit 5)`, exit 2. (c2) `-k test_flag` (1 skipped id, pytest exit 0): `BASE ERROR (0 passed)`, exit 2.
- (d) a hook after checkout appends a line to tests/test_mod.py (not a mutated file): `STALE: tests/test_mod.py ...`, no BASE line, exit 2 (120 shape).
- (e) fixture config `filter.x.smudge` (sed) with `pkg/mod.py filter=x` in .git/info/attributes: `STALE: pkg/mod.py`, exit 2 (skip if no sed).
- (f) fixture config `status.showUntrackedFiles=no`; the hook writes tests/test_extra.py: `DIRTY: ?? tests/test_extra.py`, exit 2. (f2) `git status` monkeypatched to rc 128: `SETUP: git status failed (128)`, exit 2.
- (g) row `TABLE = (1, 2)`→`TABLE = (1,)`: `IDS CHANGED (-1 +0)`, `MISSING tests/test_tab.py::test_t[2]`, exit 1, no KILLED.
- (h) row `FLAG = False`→`FLAG = True`: `ERROR (failed only ids not passed in BASE: tests/test_mod.py::test_flag)`, exit 1.
- (i) row `# marker`→`import nosuchmod_124`: `ERROR (pytest exit 2)`, exit 1.
- (j) rows with anchor `nosuch` and anchor `# dup`: `ANCHOR MISSING (count 0)`, `ANCHOR MISSING (count 2)`; exit 1; pytest not run for them.
- (k) row `return 1`→`return (`: `ERROR (mutation does not compile`; exit 1.
- (l) restore monkeypatched to a no-op, two rows: `NOT RESTORED: pkg/mod.py`, `STOPPED: 1 rows not run`, no ROWS, exit 2, worktree count 1.
- (m) outer `PYTEST_ADDOPTS="-k nosuch"`: BASE still 6 ids; every `ENV True <p>` line has a different p; the env check monkeypatched to return `False None` → `ENV ERROR (got 'False None')`, exit 2.
- (n) row `return 1`→`__import__("time").sleep(10) or 1` with `--timeout 5`: `ERROR (timeout 5 s)`, exit 1.
- (o) setup: bad ref, scratch inside the repo, duplicate id, id `ROWS`, row file not in the commit: each one `SETUP:` line, exit 2, nothing run.
- (p) row `return 3`→`return 4`: `ERROR (1 errors)` (fixture error), exit 1.
- (q) module check: the fixture module resolves to the worktree; a resolver monkeypatched to another path → `ERROR (code under test is ...)`.
- (r) source pins: `file_digest` not in scripts/mutants.py; the built pytest command list contains no `-I`.
- (s) contract: (a)'s BASE line fullmatches `check_pipeline.BASE_LINE` and its ROWS line fullmatches `ROWS_LINE` with group 2.

Rules for step 3 (`mutant_base_problems`; a "line" is a `_md_lines` row, HTML comments dropped). Exact source of the constants (table cells above show `\|` for a table pipe; this fence is the source text):
```
MUTANT_BASE_FROM = 131
MUTANT_BASE_VALUE = re.compile(r"([1-9][0-9]*) ids at ([0-9a-f]{12})|none \(.*\S.*\)")
BASE_LINE = re.compile(r"BASE exit 0 \| ([1-9][0-9]*) ids \| ([0-9a-f]{12})(?: \| .*)?")
```
- B1 Marker = an "out" line starting at column 0 with `Mutant base:`. v = the rest, stripped. No marker → `<step> has no 'Mutant base:' line (item 124)`. Invalid v (fullmatch MUTANT_BASE_VALUE fails; includes 0 and the unfilled template) → `<step> 'Mutant base:' value '<v>' is not '<n> ids at <sha12>' or none (<reason>) (item 124)`. If B1 fires, return those entries only.
- B2 k_r = "out" column-0 `Mutant rows:` lines whose value fullmatches `[1-9][0-9]*`; k_b = count-form base markers; nb = none-form base markers.
- B3 k_r ≥ 1 and k_b ≠ k_r → `<step> has <k_r> 'Mutant rows:' count line(s) and <k_b> 'Mutant base:' count line(s) (item 124)`.
- B4 k_r = 0 and k_b ≥ 1 → `<step> has 'Mutant base:' counts but no mutant rows (item 124)`.
- B5 BASE lines = "in" lines whose stripped text fullmatches BASE_LINE; b = their number. nb ≥ 1 and b ≥ 1 → `<step> has 'Mutant base: none' and fenced BASE line(s) (item 124)`. k_b ≠ b → `<step> has <k_b> 'Mutant base:' count line(s) and <b> fenced BASE line(s) (item 124)`.
- B6 Otherwise, for the i-th pair (file order), (n, sha) ≠ → `<step> 'Mutant base: <v>' on line <L> but BASE line <i> says <n> ids at <sha12> (item 124)`.
- An unreadable 05/06 keeps 089's `not checked (<why>; item 089)` entry.

Check cases for step 4 (S = 12 hex `aaaaaaaaaaaa`, T = `bbbbbbbbbbbb`):
- b1 `Mutant base: 6 ids at S`, `Mutant rows: 2` + 2-row table, fence `BASE exit 0 | 6 ids | S | 5 passed, 1 skipped` … `ROWS 2` → []
- b2 b1 without the base line → B1 no-marker entry only
- b3 the unfilled template placeholder → B1 value entry only
- b4 `Mutant base: 0 ids at S` → B1 value entry
- b5 marker 6, BASE 7 → B6 entry
- b6 marker sha S, BASE sha T → B6 entry
- b7 marker counts, fence holds only `BASE ERROR (exit 1, 1 failed, 736 passed, 0 errors, 0 skipped)` → B5 `1 ... and 0 fenced BASE` (122 shape)
- b8 BASE line on an "out" line only → B5 `1 ... and 0`
- b9 fence line `x BASE exit 0 | 6 ids | S` → B5 `1 ... and 0` (RI-012 negative)
- b10 `Mutant rows: none (docs)` + `Mutant base: none (docs)` → []
- b11 rows none + base counts, no BASE line → B4 entry and B5 `1 ... and 0`
- b12 rows count + base none, no BASE line → B3 `1 ... and 0 'Mutant base:' count`
- b13 two runs (6,S) and (7,T) with BASE lines in the same order → []; swapped order → 2 B6 entries
- b14 base none + rows none + a fenced BASE line → B5 none entry
- b15 06 file with the b1 shape → []; b2 shape → entry with step 06
- b16 fence line `    BASE exit 0 | 6 ids | S` (indented) → [] (strip; A-strip lesson)
- b17 `Mutant base: 6 ids at S` only inside a fence → B1 no-marker entry (A-mkstate lesson)
- b18 `Mutant rows: 2`, then `Mutant base: 6 ids at S`, then the table (base line between marker and table) → 122's `mutant_rows_problems` gives its "not followed by a table" entry (pins the template's placement clause)
Plus: item 131 with b2 → INCOMPLETE; item 130 with b2 → `INCOMPLETE: none`; gate → RULE NOT SEEN.

Mutant rows for step 7 (each mapped to the case that must kill it): u1 R3 hash compare removed → (d); u2 `--untracked-files=all` dropped → (f); u3 BASE `rc != 0` test removed → (b); u4 BASE "at least 1 passed" test removed → (c2); u5 id-set compare removed → (g); u6 K limited to BASE-passed removed (any failed id kills) → (h); u7 exit-not-in-(0,1) check removed → (i); u8 env `==` → `in` → (m); u9 restore re-hash removed → (l); u10 PYTEST_ADDOPTS kept in the child env → (m); u11 `BASE_LINE.fullmatch` → `.search` → b9; u12 cutoff `>=` → `>` → 131 boundary.

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| git binary (R1) | exit 2, nothing run | `SETUP: git not found` |
| `--ref` commit (R1) | exit 2 | `SETUP: ref <ref> not found` |
| a row's file at the commit (R1) | exit 2 | `SETUP: row <id> file <f> not in <sha12>` |
| blob for a probed file (R3) | exit 2, never skipped | `NOT IN COMMIT: <path>` |
| `git status` result (R4) | exit 2, never "clean" | `SETUP: git status failed (<rc>)` |
| child env line (R5) | exit 2 before BASE; row ERROR after | `ENV ERROR (got '<text>')` |
| BASE junit / result (R7) | exit 2, no row run | `BASE ERROR (no junit result)` / `(pytest exit <rc>)` / `(timeout <t> s)` / `(0 passed)` |
| row junit (R9) | row ERROR, never KILLED or SURVIVED | `<id> ERROR (no junit result)` |
| restore proof (R10) | exit 2, rest not run, no ROWS line | `NOT RESTORED: <path> (<why>)`, `STOPPED: <m> rows not run` |
| `Mutant base:` line in 05/06 (B1) | INCOMPLETE, never a pass | `<step> has no 'Mutant base:' line (item 124)` |
| fenced `BASE exit 0` line (B5) | INCOMPLETE | `... <k_b> 'Mutant base:' count line(s) and 0 fenced BASE line(s) (item 124)` |
| 05/06 readable | not checked, exit 1 | existing `<step> not checked (<why>; item 089)` |
| anchor commit for `_rule_seen` (git; shallow/failed) | strict rule or NOT CHECKED, never "none" | existing `_rule_seen` / `unsure` (items 084, 095) |

No ticker screen in this item, so step 3a's screen check does not apply. No data window, so the data-hole edge check does not apply.

## Self-check
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 01 E1 corrected | rows printing 44 passed + M4 + rows at 53 = 11 | 8 + 1 + 2 = 11; ids at 44: 8 + 1 = 9 rows | 8 / 9 / 2 |
| 120 shape under R9 | BASE ids − row ids | 53 − 44 = 9 missing, 0 extra | `IDS CHANGED (-9 +0)`, not KILLED, exit 1 (and R2/R3 stop it earlier) |
| 122 shape under R7 | BASE ok needs 0 failed | 1 failed + 736 passed = 737 ids; 1 ≠ 0 | `BASE ERROR (exit 1, 1 failed, ...)`, exit 2, e1-e3 never run |
| 122 with `--deselect` | 736 passed, 0 failed, rc 0 | BASE 736 ids; an e-row with 736 passed, 0 failed, exit 0 | SURVIVED (= 05's SURVIVED, EQUIVALENT) |
| Runner case (a) BASE | n = junit keys | test_f, test_g, test_flag, test_fx, test_t[1], test_t[2] = 6; passed 6 − 1 skipped = 5 | `6 ids`, `5 passed, 1 skipped` |
| Case (a) k1 | K = BASE-passed ∩ row-failed | {test_f} ∩ {test_f} = {test_f}; exit 1 | KILLED, 1 failed of 6 |
| Case (b) | BASE counts | + test_ok, test_bad: passed 5 + 1 = 6, failed 1, skipped 1; ids 8 | `exit 1, 1 failed, 6 passed, 0 errors, 1 skipped` |
| Case (c2) | BASE passed ≥ 1 | 1 id, skipped; passed 0 < 1; pytest exit 0 | `BASE ERROR (0 passed)` |
| Case (g) | row ids vs BASE | TABLE (1,) gives test_t[1] only: 5 ids vs 6; missing test_t[2], extra none | `IDS CHANGED (-1 +0)` |
| Case (h) | K | test_flag was skipped in BASE and failed in the row; K = {}; exit 1 | ERROR (failed only ids not passed in BASE) |
| Case (i) | exit code | import error at collection → 2 (repo probe d2, L133) | ERROR (pytest exit 2) |
| Case (n) | sleep vs timeout | 10 s > 5 s. The 5-s budget for an unslept BASE of 6 tiny tests is a design value, not measured; 05 prints BASE seconds, and I2 raises the timeout (keeping sleep > timeout) if BASE times out | ERROR (timeout 5 s) |
| BASE_LINE on the runner line | fullmatch `BASE exit 0 \| ([1-9][0-9]*) ids \| ([0-9a-f]{12})(?: \| .*)?` on `BASE exit 0 \| 6 ids \| aaaaaaaaaaaa \| 5 passed, 1 skipped` | prefix `BASE exit 0 \| ` + `6` + ` ids \| ` + 12 × `a` + tail ` \| 5 passed, 1 skipped` | match, n 6, sha 12 hex |
| BASE_LINE negative (b9) | fullmatch on `x BASE exit 0 ...` | starts with `x`, not `B` | no match → b = 0 ≠ k_b 1 → entry |
| BASE_LINE on a failed BASE (b7) | `BASE ERROR (...)` | `ERROR` ≠ `exit 0` | no match → entry |
| ROWS_LINE on `ROWS 2` | fullmatch `ROWS ([0-9]+)(?: .*)?` | `ROWS ` + `2`, empty tail | match, n = 2 |
| Row lines never match ROWS_LINE/BASE_LINE | row id ∉ reserved set | a row line starts `<id> `; only ids `ROWS`/`BASE` could start `ROWS `/`BASE `, and R1 refuses both | no false ROWS/BASE line |
| MUTANT_BASE_VALUE | fullmatch on `6 ids at aaaaaaaaaaaa` / `0 ids at ...` / `<n> ids at <sha12, ...>` / `none (docs)` | `6` ∈ [1-9]; `0` ∉ [1-9]; `<` is not a digit; `none (` + `docs` + `)` | match / no / no / match |
| Cutoff | max ID in work/ + 1 | 130 + 1 = 131 | 131 >= 131 checked; 130 >= 131 false |
| Real files affected | 05/06 with ID >= 131 | 0 (highest 130; none of 124-130 has 05/06) | 0 status changes |
| SITE_ROWS | old + k | 18 today (L6637) + 1 (one compare site covers 05 and 06) = 19 | I2 re-reads after 122 is final |
| Check case b13 swapped | pairs (6,S)-(7,T) vs (7,T)-(6,S) | 6 ≠ 7 and 7 ≠ 6 | 2 B6 entries |
| Check case b12 | k_r 1, k_b 0 | 1 ≠ 0 | B3 entry |
| Mutants mapped | each u-row → a case | u1 d, u2 f, u3 b, u4 c2, u5 g, u6 h, u7 i, u8 m, u9 l, u10 m, u11 b9, u12 131 | 12 of 12 |
| Case counts | (a)-(s) + extras; b1-b18 | 19 + 2 = 21; 18 + 3 boundary/gate = 21 | matches the Fact-check fix and map steps 2, 4 |
| Fact-check totals | as-is + fixed + removed = rows | 72 + 15 + 1 = 88 | match |

Rule text vs fixtures (item 121):
| Clause | Fixture outcome it speaks about | Holds / fails / silent |
|---|---|---|
| R3 "STALE ... exit 2 before anything runs" | (d), (e): STALE, no BASE line | holds |
| R4 "untracked files included" | (f) with `status.showUntrackedFiles=no` | holds |
| R4 "never read as clean on git failure" | (f2) | holds (it was silent until (f2) was added) |
| R7 "BASE exit 0, 0 failed" | (b), (c) | holds |
| R7 "at least 1 passed" | (c2) | holds (it was silent until (c2) was added) |
| R9 "IDS CHANGED is never KILLED" | (g) | holds |
| R9 "KILLED only by ids passed in BASE" | (h) | holds |
| R9 "exit not in (0,1) is ERROR" | (i) | holds |
| R10 "no ROWS line on a stop" | (l) | holds |
| R11 "exit 0 only if every row KILLED or SURVIVED" | (a) exit 0; (g)-(k), (n), (p) exit 1 | holds |
| Template "Mutant base: directly above Mutant rows, never between marker and table" | b18 | holds |
| B1 "marker only on out lines" | b17 | holds |
| B5 "stripped fenced lines" | b16 | holds |

## Recurring issues checked
- RI-001 (ESCALATED): every filter or window rule has a measured count in Feasibility: anchor rule (10 of 10 shipped probes), common selection (6 of 6 and 8 of 8 rows in A1's runs), cutoff (0 of 0 real files at >= 131, highest ID 130), marker collisions (0). No "always" without a count. The one unmeasured value (case (n)'s 5-s BASE budget) is labelled as a design value with its fallback.
- RI-014 (OPEN): no new git path in check_pipeline. `_rule_seen` and `unsure` keep their shallow and no-git results. The runner's own git failures are named SETUP errors, never "none" or clean (R1, R4, (f2)).
- RI-016 (OPEN, this item): the guardrail is steps 1-4. Runner cases (d) and (b) are the two near-miss shapes, and the GUARDED condition (L174) is case (d) or (b) failing on main with R3 or R7 removed.
- RI-002 (GUARDED): every absent input is a named error or INCOMPLETE (Missing inputs). No missing junit, env line or git result becomes a pass or a kill.
- RI-006 (GUARDED): `Mutant base:` is copied from the runner's line, and the check pairs it like 122's ROWS. Totals are checked by check_handoff (orchestrator).
- RI-010 (GUARDED): the agent-text rule (step 6) is backed by the runner and the step 3 check.
- RI-012 (GUARDED): runner results come from exit code + junit. The env line is compared with `==`. The BASE and marker regexes are fullmatch, and b9 is the negative test.
- RI-015 (GUARDED): R5 sets both variables per run and checks the child's line exactly. `-I` is banned (Y4).
- RI-008 (GUARDED): no `file_digest` (case r).
- RI-007 (GUARDED): Scope FULL, so the code goes through I1-I3.
- RI-009 (GUARDED): the runner's temp dir and worktree sit under `--scratch` (the agent's mkdtemp dir) or system tmp, never in the repo, and are removed in `finally`.

## Possible follow-ups (out of scope, not opened)
- F-a: probe_guardrails' `_child_env` sets no PYTHONPYCACHEPREFIX (RI-015 gap, 01 E9 iii). Its fresh worktree has no in-tree pyc, so this is low risk.
- F-b: an optional second BASE run that must give an identical id → status map (flakiness).
- F-c: the check also compares each fenced row line's `of <n> ids` with its BASE line.
- F-d: the same check for logs/audit/*.md mutant blocks.

## Notes for I1
- 122 (open, I3 FAIL r4) edits the same templates, agent files and check_pipeline block. Build 124 on 122's final text, and find places by name, not line number.
- 125 (conjunct lister) runs in parallel. 124 does not create or edit scripts/conjuncts.py.
- 128's plan also edits .claude/agents/i2-builder.md (work/128/04-build-plan.md L19, step 4). Find the mutant sentence by its text, not by line number.
- Steps 3, 5 and 6 are RULE_PATHS edits (scripts/check_pipeline.py, templates/, .claude/agents/) and need the person's OK in PR review.
- Step 7 is 124's own mutant run. MUTANT_ROWS_FROM = 124 applies to 124's 05 and 06, so their markers and fenced ROWS lines are checked by the 122 code.

`check_handoff output (run by the orchestrator 2026-11-29 23:49 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 15
fact-check rows: 88
totals line: 88 rows -> 72 as-is, 15 fixed, 1 removed
PASS
```
