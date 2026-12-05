# 04 Build plan - 117
Fit verdict: FIT WITH CHANGES

Fit: this is process tooling only. It touches no trading rule, screen, order path, 001 rule or capital figure, so it has no effect on a ~$3k account. It does not conflict with built code. `open_branches`, `fetch_coverage`, `_is_shallow`, `_git` and `_git_ok` are reused unchanged, and the default `check_pipeline.py` run never calls the new code. It is built on PR #40 (RULES BRANCH) and uses that branch's rules: T-RB at templates/build-plan.md L6, RULE_PATHS at check_pipeline.py L545, and the run-item order 114, 115, 117, 116, 118. Because it builds after 114 and 115 (tests/test_agent_tools.py only), it has no file overlap with them. 116 builds next and will use `--added` for its own `who` check.

Changes to 03 (why "WITH CHANGES"). Each one comes from this review, not from 01-03:
- C1 (R3 missed): `tests/test_pipeline_check.py::test_git_call_census` (L2502) compares every `_git`/`_git_ok` call site, keyed by its innermost function, with `GIT_CENSUS` (L2452). Every new call needs a counted row with a reason, or the suite goes red. I also moved the CLI body out of `main` into its own function, `added_report`. That keeps the `("main", "_git")` and `("main", "_git_ok")` counts unchanged, so the edit does not collide with 116 or 118.
- C2 (R3 missed, RI-002): a pathspec that matches no file makes `git diff` print nothing. git's own t4010 test `diff-tree pathspec` expects empty output for `-- pa path1/a`, which matches no path [source 2]. So a typo such as `-- script` would read as k = 0 and the code would be removed. The CLI therefore checks each path against HEAD's tree first and stops with `not computed` when a path matches nothing. New fixture F-path, new mutant M11.
- C3: 03 step 2b has no named function. The plan names three: `_added_lines` (one diff plus the parse, shared by the per-base read and the merge-tree confirm), `added_hits` (03 step 2) and `added_k` (03 step 2b). With these, F-cc can be tested in-process and M1/M6 each hit exactly one place.
- C4: 03 leaves the exit code and the output text undefined when `confirm not computed` appears. The plan fixes both. k = k_max is a computed answer that can only over-count (03 Missing inputs), so the ref counts as computed and the exit is 0. The confirm reason is printed on the ref's line.
- C5: 03's "usage message, exit 2" is made exact. `sys.exit(__doc__)` (the `--log` form) exits 1, so `--added` prints its own usage line to stderr and returns 2.
- C6: every Missing-inputs row now has an absent-case test (i1 step 1a). Added: failure fakes for no git, merge-base exit 128, merge-base with no SHA, diff failure, merge-tree conflict or failure, and branch-read failure. The one exception is ref freshness (row 11), which cannot be tested offline (see Guardrail tests).

## Extra research (with sources)
1. Pathspec that matches nothing: git's test suite (t4010 `diff-tree pathspec`) runs `git diff-tree -r --name-only $tree $tree2 -- pa path1/a` and expects `test_must_be_empty current`. A tree-to-tree diff limited to paths that do not exist prints nothing, and the test does not check the exit code [source 2]. Without a guard, a mistyped path would give a silent 0 (RI-002), hence C2.
2. merge-tree output and exit codes, re-fetched 2026-11-27 [source 1]:
   - Clean merge: "the output from git-merge-tree is simply one line: `<OID of toplevel tree>`".
   - `--no-messages`: the default is "to include these messages if there are merge conflicts, and to omit them otherwise". So on exit 0 the first line is the tree either way.
   - Exit codes: "exit status is 0" clean, "1" conflicts, other: "the output is unspecified".
   - Do not use `--merge-base`: "Specifying multiple bases is currently not supported ... potentially losing some changes". The confirm read lets merge-tree find its own bases (recursive consolidation), exactly as `open_branches` L1745 does.
3. `--default-prefix` arrived in git 2.41.0 (03 R2 FOR1b), and the runner has 2.43.0. On an older git, `git diff` fails with a non-zero exit, which `_git_ok` turns into `not computed (git diff failed (exit <n>))`. That is the keep side, never 0. Nothing more is needed.
4. Two parse edge cases checked against 03 step 2c:
   - An added line whose content begins `diff --git ` arrives as `+diff --git ...`. It starts with `+`, so it is never read as a section start.
   - `\ No newline at end of file` starts with `\` and is never counted.
   - Binary files print `Binary files ... differ` with no `+` lines, so a caller inside a binary file is not seen. This falls under D-117's "line-based" limit. One extra docstring sentence says so (not pinned).

Sources: [1] https://git-scm.com/docs/git-merge-tree ; [2] https://code.googlesource.com/git/+/f3f8311ec76f9bcdc7e26a125e585eb4e473a8d2/t/t4010-diff-pathspec.sh

## Files to create/change
3 files (plus 05, written by I2). Every non-test file is in RULE_PATHS, so the PR body needs the person's review section (03 step 7).

1. `templates/build-plan.md`
   - Insert T-117 (03 Implementation map, word for word, one physical line) as a new line 7, right after T-RB. Nothing else changes.
   - `templates/build-report.md` is not touched (03 step 1 names only build-plan.md).

2. `scripts/check_pipeline.py`
   - Module docstring: insert U-117 (word for word) as a new line right after the `--next-id` Usage line (today L7).
   - New code after `open_branches` (it ends at L1835) and before `_open_at`:
     - `_ADDED_FLAGS = ("--no-color", "--no-ext-diff", "--no-textconv", "--no-renames", "--default-prefix", "-U0")`.
     - `_added_lines(a, b, pattern, paths) -> (list[(path, text)] | None, reason | None)`
       - Makes one `_git_ok("diff", *_ADDED_FLAGS, a, b, "--", *paths)` call. A reason gives `(None, reason)`.
       - Parse: a line starting `diff --git ` opens a section and resets `seen_at = False`. Its path is taken from after the last ` b/`, for display only.
       - Inside a section, the first line starting `@@` sets `seen_at = True`.
       - When `seen_at` is true, a line starting `+` is a hit if `pattern.search(line[1:])`.
       - No other line is ever counted.
     - `added_hits(ref, pattern, paths)`, 03 step 2a/2b/2d. One raw `_git("merge-base", "--all", "HEAD", ref)`:
       - None: `(None, "no git")`
       - exit 1: `(None, "no common history with HEAD")`
       - any other non-zero exit: `(None, "git merge-base failed (exit <n>)")`
       - exit 0 with no SHA: `(None, "git merge-base listed no base")`
       - Then for each base B in output order, `_added_lines(B, ref, ...)`. Any reason gives `(None, reason)`.
       - Returns `({B: hits}, None)`; dict order is the merge-base output order.
       - Docstring: D-117 word for word, plus "Binary files are not read (item 117)."
     - `added_k(ref, pattern, paths) -> (dict | None, reason | None)`, 03 step 2b.
       - Calls `added_hits`; a reason passes straight through.
       - With one base: `{"k": len(hits), "bases": per_base, "hits": hits, "confirm": None}`.
       - With two or more bases: `k_max = max(len(h))`, then one raw `_git("merge-tree", "--write-tree", "--no-messages", "HEAD", ref)`:
         - exit 0 with a first-line tree T: `_added_lines("HEAD", T, ...)`. If that succeeds, k = its count, hits = its hits, `confirm = "merge-tree clean"`. If it fails, `confirm = "confirm not computed (<reason>)"`, k = k_max.
         - exit 1: `confirm = "confirm not computed (git merge-tree conflict (exit 1))"`, k = k_max.
         - None or another exit: `confirm not computed (no git)` or `(git merge-tree failed (exit <n>))`, k = k_max.
         - exit 0 with empty output: `(git merge-tree gave no tree)`, k = k_max.
         - On k_max, hits are those of the first base with the most hits.
     - `added_report(args) -> int`, 03 step 2c. `main` calls it. It prints to stdout; usage errors go to stderr.
       - (a) Usage: `args` must be `[regex, "--", path, ...]` with at least one path, and `re.compile(regex)` must not raise `re.error`. Otherwise print `--added usage: python3 scripts/check_pipeline.py --added '<regex>' -- <path>... (item 117)` to stderr and return 2. No git is run.
       - (b) For var in `("GIT_EXTERNAL_DIFF", "GIT_DIFF_OPTS")`: if set in `os.environ`, print `ADDED: not computed (<var> set) (item 117)` and return 1.
       - (c) `_git_ok("branch", "-r", "--no-merged", "HEAD", "--format=%(refname:short)")`. A reason (including "no git") gives `ADDED: open-branch check not computed (<reason>) (item 117)`, return 1.
       - (d) `fetch_coverage() != "full"` gives `ADDED: not computed (<value>) (item 117)`, return 1.
       - (e) `_is_shallow()` gives `ADDED: not computed (shallow clone; run git fetch --unshallow) (item 117)`, return 1.
       - (f) C2 path guard, per path: `_git_ok("ls-tree", "-r", "--name-only", "HEAD", "--", p)`. A reason gives `ADDED: not computed (<reason>) (item 117)`. Empty output gives `ADDED: not computed (path <p> matches no file in HEAD) (item 117)`. Either one returns 1.
       - (g) Refs: the raw branch list, dropping a ref that ends `/HEAD` or has no `/` (the L1721 filter). Never use `open_branches()` (it drops origin/main when HEAD is behind, L1726). With n = 0, print `ADDED: 0 open branches; diff not run (item 117)` and return 0.
       - (h) Per ref, `added_k`:
         - On a reason: `<ref>: not computed (<reason>)`.
         - Otherwise: `<ref>: k = <k> (bases <sha7>[, <sha7>...])`. With two or more bases the parenthesis also holds `; per base <n>[, <n>...]; <confirm>`.
         - Then one line per hit: `  <ref>:<path>: <text>`.
         - Return 1 if any ref was not computed, else 0.
   - `main`: one new dispatch line right after `_UNREAD.clear()` and before `--next-id`: `if argv[:1] == ["--added"]: return added_report(argv[1:])`. `main` makes no new git calls.

3. `tests/test_pipeline_check.py`
   - `GIT_CENSUS` (L2452): add four rows. I2 confirms the counts from the AST (the test does that).
     - `("_added_lines", "_git_ok"): (1, "117: diff failure -> (None, reason) -> <ref>: not computed")`
     - `("added_hits", "_git"): (1, "117: merge-base --all: exit 1 = no common history (as open_branches 081 r2); other non-zero or no SHA -> reason")`
     - `("added_k", "_git"): (1, "117: merge-tree 0 = clean, 1 = conflict -> confirm not computed, k = k_max; other -> same")`
     - `("added_report", "_git_ok"): (2, "117: branch -r and ls-tree path guard; any reason -> ADDED: not computed, exit 1")`
   - New block at the end of the file, headed `# Item 117 (RI-002 class): lines a branch added since its merge base with HEAD.` It holds the constants `T117_TEMPLATE_LINE`, `D117`, `U117` (03 texts) and `CALLS = r"^\s*\(\w+, \w+, \w+\) = f\("`, and a helper `_calls_repo(tmp_path)`. The helper builds a bare origin and a clone (as `_repo_with_open_branch`, with `_git` for env/config isolation): main has `calls.txt` = `(a, b, c) = f(x)\n`, pushed, then `fix` branches from it. Tests are listed under Tests and checks.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

How the tests run:
- Every repo fixture is marked `@NO_GIT` and runs after `monkeypatch.chdir(repo)`, because `_git` needs cwd = top.
- Each test calls `cp = _cp()`.
- In-process CLI calls are `cp.main(["--added", CALLS, "--", "calls.txt"])` with capsys. Only F-ii also runs the subprocess `_run(repo, "check_pipeline.py", "--added", ...)`, to prove the real dispatch.

New tests (26 collected ids):
1. `test_added_old_text_counts_0` (F-i, S1).
   - Setup: main edits T to `(a, b, _) = f(x)`; fix = base + `other.txt`; push both.
   - Expect: `added_hits("origin/fix", ...)` is `({B: []}, None)` with one base.
   - Kills M1 (diff from HEAD gives 1).
2. `test_added_new_line_counts_1` (F-ii, S2).
   - Setup: as 1, and fix also adds `(d, e, g) = f(y)`.
   - Expect: k = 1, hit `("calls.txt", "(d, e, g) = f(y)")`.
   - The subprocess `--added` run exits 0 and stdout has `origin/fix: k = 1 (bases <sha7>)` and `  origin/fix:calls.txt: (d, e, g) = f(y)`.
3. `test_added_copy_counts_1` (F-copy, S3).
   - Setup: fix appends a second T.
   - Expect: 1 hit. Kills method B.
4. `test_added_delete_counts_0` (F-del, S4).
   - Setup: fix empties calls.txt.
   - Expect: 0. Kills M2.
5. `test_added_plus_plus_line_counts_once` (F-pp, S5).
   - Setup: `fy.txt`, pattern `fy`, fix adds the line `++fy`.
   - Expect: exactly 1 hit with text `++fy`. Kills M3 (0) and M3b (2).
6. `test_added_rename_counts_with_no_renames` (F-ren, S6).
   - Setup: repo-local `diff.renames true`; fix runs `git mv calls.txt calls2.txt`; paths `["calls.txt", "calls2.txt"]`, called in-process (the path guard is CLI only).
   - Expect: 1. Kills M4 (0).
7. `test_added_unrelated_history_not_computed` (F-un, S7).
   - Setup: an orphan branch pushed.
   - Expect: `added_hits` gives `(None, "no common history with HEAD")`. The CLI prints `origin/other: not computed (no common history with HEAD)` and exits 1. Kills M7.
8. `test_added_criss_cross_merge_tree_decides[cc|cc2]` (F-cc, F-cc2, S8, S9).
   - Setup: built like L855-889, with calls.txt holding T added in fix's commit. For cc2, next also adds `(d, e, g) = f(y)`.
   - Expect: `len(bases) == 2`. Per-base counts keyed by SHA: fix-tip base 0 and daily base 1 (cc); 1 and 2 (cc2). `added_k` gives k 0 / 1 with `confirm == "merge-tree clean"`.
   - Kills M5 (dict size) and M6 (k 1 / 2).
9. `test_added_no_open_branches` (F-n0, S10).
   - Setup: origin has main only, with calls.txt.
   - Expect: `ADDED: 0 open branches; diff not run (item 117)`, return 0.
10. `test_added_diff_env_not_computed[GIT_EXTERNAL_DIFF|GIT_DIFF_OPTS]` (F-env, S11).
    - Setup: monkeypatch.setenv each variable.
    - Expect: one `ADDED: not computed (<var> set) (item 117)` line, return 1. Kills M8.
11. `test_added_single_branch_not_computed` (F-sb).
    - Setup: `fetch_coverage` is SINGLE_TEXT.
    - Expect: `ADDED: not computed (<SINGLE_TEXT>) (item 117)`, return 1.
12. `test_added_shallow_not_computed` (F-sh).
    - Setup: `_is_shallow` is True.
    - Expect: the shallow line, return 1. Kills M9.
13. `test_added_lists_main_when_head_behind` (F-main, S12).
    - Setup: HEAD is a local branch at the base; origin/main adds `(d, e, g) = f(y)`.
    - Expect: `origin/main: k = 1` in the output. Kills M10.
14. `test_added_path_matching_nothing_not_computed` (F-path, C2).
    - Setup: `-- nosuch.txt` in the F-ii repo.
    - Expect: `ADDED: not computed (path nosuch.txt matches no file in HEAD) (item 117)`, return 1, and no `origin/fix:` line. Kills M11.
15. `test_added_usage_errors_exit_2` (C5).
    - Setup: `["--added", "(", "--", "calls.txt"]`, `["--added", CALLS, "calls.txt"]` and `["--added", CALLS, "--"]`.
    - Expect: each returns 2, with the usage line on stderr and nothing on stdout. Fakes `_git` to raise if called.
16. `test_added_git_failures[no-git|mb-128|mb-empty|diff-128]` (C6). No repo: `monkeypatch.setattr(cp, "_git", fake)`, where fake dispatches on `args[0]`.
    - no-git: `added_hits` gives `(None, "no git")`.
    - mb-128: `(None, "git merge-base failed (exit 128)")`.
    - mb-empty: merge-base `("", 0)`, giving `(None, "git merge-base listed no base")`.
    - diff-128: merge-base `("b1\n", 0)` and diff `("", 128)`, giving `(None, "git diff failed (exit 128)")`.
17. `test_added_confirm_not_computed[conflict|fail]` (C4). Fake `_git`: two bases, per-base diffs giving 0 and 1 hits, merge-tree `("t\n", 1)` or `("", 128)`.
    - Expect: k = 1 (k_max), `confirm` = `confirm not computed (git merge-tree conflict (exit 1))` or `(git merge-tree failed (exit 128))`.
    - Kills M12 (confirm failure read as k = 0).
18. `test_added_branch_read_fails` (Missing inputs rows 1-2).
    - Setup: fake `_git_ok` for `branch` gives `(None, "no git")`, then `("", "git branch failed (exit 128)")`.
    - Expect: `ADDED: open-branch check not computed (no git) (item 117)` and `(git branch failed (exit 128))`, return 1 each. The fake `_git_ok` passes through to the real one for anything else.
19. `test_added_rule_template_line` (T-117, S14).
    - `splitlines().count(T117_TEMPLATE_LINE) == 1` in templates/build-plan.md.
    - The line right before it equals `RB_TEMPLATE_LINE`.
    - `cp.STRAY_RUN_HEADING.match(...) is None`, and it does not start with `Suite:` or `Scratch dir:`.
    - Kills M-T.
20. `test_added_docstrings` (D-117, U-117). D117 is in `" ".join(cp.added_hits.__doc__.split())`, and the U-117 text (whitespace-normalised) is in the normalised `cp.__doc__`. Kills M-D and M-U.

Id count: 1-7 = 7, 8 = 2, 9 = 1, 10 = 2, 11-15 = 5, 16 = 4, 17 = 2, 18-20 = 3, total 26.

Still green and unchanged:
- `test_rules_branch_template_line[2]` (T-RB count 1)
- `test_git_call_census` (with the 4 new rows)
- `test_read_census` (no new file reads)
- `test_from_site_census` (no `*_FROM` comparison added)
- every `check_pipeline.py` default-run test

Mutants (03 step 4). Run in a scratch worktree with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and paste the `True <pyc dir>` env check (RI-015).

| Mutant | Change | Expected killer |
|---|---|---|
| M1 | `_added_lines("HEAD", ref, ...)` in added_hits (the C1 bug) | test 1 |
| M2 | any line after `@@` counted | test 4 |
| M3 | `@@` rule replaced by "skip `+++` lines" | test 5 (0) |
| M3b | every `+` line counted | test 5 (2) |
| M4 | `--no-renames` dropped | test 6 |
| M5 | first base only | test 8 |
| M6 | merge-tree confirm skipped | test 8 |
| M7 | merge-base exit 1 read as `({}, None)` | test 7 |
| M8 | env guard removed | test 10 |
| M9 | shallow guard removed | test 12 |
| M10 | refs from `open_branches()` | test 13 |
| M11 | path guard removed | test 14 |
| M12 | confirm failure gives k = 0 | test 17 |
| M-T | T-117 deleted | test 19 |
| M-D | D-117 deleted | test 20 |
| M-U | U-117 deleted | test 20 |

Any survivor: I2 adds a test or states why in 05.

Other checks I2 runs:
- Base suite B: measured by I2 at build time on this branch after 114 and 115 are built, not fixed here. Expected after: B + 26 passed, skips unchanged. If the number of new ids differs from 26, 05 says why. Paste the full last line as `Suite:`.
- Whole-output check (03 step 5): `python3 scripts/check_pipeline.py` with the base and the head script in a full clone. The output must be identical apart from lines naming 117, with the same exit code. The default run never reaches `added_report`.
- 113 replay (03 step 6):
  - In a scratch worktree detached at 8529267 (never an in-repo checkout), run with cwd at its root: `cp.added_hits("edfa114", re.compile(r"\(\w+, \w+, \w+\) = (cp\.)?parse_request\("), ["scripts", "tests"])`. Expected: 1 base (94a20a5) and 0 hits.
  - Then, on the branch head, run `git fetch origin` (paste its exit code) and `python3 scripts/check_pipeline.py --added '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(' -- scripts tests`, and paste the output. 116's I2 reuses this.
  - If edfa114 is no longer present, 05 says `not computed (<reason>)`, never 0.
- `python3.11 -m py_compile scripts/check_pipeline.py`, where available (RI-008).
- PR body (03 step 7): a section "Rule text for your review (item 117)" with T-117, D-117 and U-117 word for word, the step 6 replay result, and one line naming the C2 path guard text.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| T-117 template line after T-RB | Files 1; test 19 |
| D-117 docstring sentence | Files 2 `added_hits` docstring; test 20 |
| U-117 usage line after `--next-id` | Files 2 module docstring; test 20 |
| Step 1: T-117 once, T-RB count stays 1, no agent-file edit | Files 1; test 19; `test_rules_branch_template_line` green; i1-reviewer.md not touched |
| Step 2a: merge-base --all, 4 reasons | Files 2 `added_hits`; tests 7, 16 |
| Step 2b (diff flags): exact flag set | `_ADDED_FLAGS`; tests 5, 6 |
| Step 2c (parse): section, first `@@`, `+` lines, `pattern.search(line[1:])`, path for display only | `_added_lines`; tests 4, 5 |
| Step 2d: per-base dict | `added_hits` return; test 8 |
| Step 2b decision: one base gives a count; two or more give k_max, then merge-tree on exit 0 decides; else k_max + confirm line | `added_k`; tests 8, 17 (exit and text made exact, C4) |
| Step 2c CLI: dispatch before other argv forms | `main` dispatch line + `added_report`; test 2 (subprocess) |
| Step 2c guard order: regex, env, branch list, fetch_coverage, shallow | `added_report` (a)-(e); tests 15, 10, 18, 11, 12 |
| Step 2c refs: raw `--no-merged` list, L1721 filter, not open_branches | `added_report` (g); test 13 |
| Step 2c n = 0 line, exit 0 | `added_report` (g); test 9 |
| Step 2c per-ref output and exit 0/1 | `added_report` (h); tests 2, 7 |
| Step 3: 14 fixtures, synthetic file/pattern, own block | tests 1-14 (F-i ... F-main, plus F-path); block at file end; no parse_request or `who` |
| Step 3 pins: D-117, U-117 normalised | test 20 |
| Step 4: mutants M1-M10, M-T, M-D | Mutant table; plus M11, M12, M-U |
| Step 5: whole-output check | Other checks, whole-output |
| Step 6: 113 replay, 1 base, 0 hits, fetch exit pasted | Other checks, 113 replay |
| Step 7: PR "Rule text for your review (item 117)" | Other checks, PR body |
| Missing: git missing / not top | `added_hits` "no git", `added_report` (c); tests 16 no-git, 18 |
| Missing: branch list non-zero | `added_report` (c); test 18 |
| Missing: fetch_coverage not full | `added_report` (d); test 11 |
| Missing: shallow | `added_report` (e); test 12 |
| Missing: GIT_EXTERNAL_DIFF / GIT_DIFF_OPTS | `added_report` (b); test 10 (both vars) |
| Missing: n = 0 | test 9 |
| Missing: merge-base exit 1 | test 7 |
| Missing: merge-base other exit / no SHA | test 16 mb-128, mb-empty |
| Missing: per-base diff failure | test 16 diff-128 |
| Missing: merge-tree conflict / failure / diff failed | `added_k`; test 17 (diff-of-tree failure takes the same code path; I2 may add a row) |
| Missing: ref freshness | DROPPED as a test: not detectable offline (fetch_coverage docstring L1672-1673 known gap). Covered by T-117's "after `git fetch origin`" and the fetch exit code pasted in 05 |
| Missing: bad regex / no path | `added_report` (a); test 15 |
| Self-check S1-S13 expectations | tests 1-13 and the 113 replay, same numbers |
| S14 T-117 not a heading / Suite / Scratch line | test 19 |
| S15 T-117 text matches step 2b | `added_k` implements the text; tests 8, 17 |
| S16 decision cases (keep iff k >= 1 or not computed) | T-117 text; CLI exit 1 on not computed; tests 7, 9, 2 |
| S17 fixture count 14 | 14 fixtures + F-path = 15 fixture tests (26 ids including fakes and pins) |
| Added by I1: C1 GIT_CENSUS | Files 3; `test_git_call_census` |
| Added by I1: C2 path guard | `added_report` (f); test 14; M11 |
| Rule the person follows (i1 1a) | Not a 001 trading rule. The process rule T-117 is changed in the same plan (Files 1) and listed for the person in the PR body |

## Guardrail tests
- Feasibility: k (lines a branch added since its merge base) → tests 1-8 and 13 pin each hand-derived count (0, 1, 1, 0, 1, 1, n/c, [0,1] then 0, [1,2] then 1, 1). The dated live count is the 113 replay: 94a20a5..edfa114 gives 0 hits (A1 2026-11-27, `diff --stat` = 2 log files), which I2 re-measures. n = 0 → test 9.
- Feasibility: the C1 bug itself (tip-to-tip comparison) → M1 must make test 1 give 1 (the request's "old text counts 0").
- Missing inputs, each with its absent-case test:
  - no git → 16[no-git], 18
  - branch read failure → 18
  - single-branch clone → 11
  - shallow clone → 12
  - diff env set → 10[x2]
  - unrelated history → 7
  - merge-base failure or no base → 16[mb-128, mb-empty]
  - diff failure → 16[diff-128]
  - merge-tree conflict or failure → 17[x2]
  - path matching nothing → 14
  - bad usage → 15
  - ref freshness → no test (offline-undetectable, documented above)

## Expected result
- templates/build-plan.md has T-117 once, right after T-RB.
- `check_pipeline.py --added '<regex>' -- <path>...` prints one computed or `not computed` line per open ref, with its hits:
  - old text that HEAD edited counts 0
  - a newly added caller counts 1
  - a copy counts 1, and a deletion counts 0
  - in a criss-cross, a clean merge-tree decides
  - every unreadable or unknown input prints `not computed` and exits 1, never k = 0
- The default `check_pipeline.py` output and exit code are unchanged.
- Suite: B + 26 passed (B measured by I2).
- All 16 mutants killed.
- 113 replay: 1 base, 0 hits (C1 gave 1).

Recurring issues checked (item 013): open and ESCALATED entries RI-001 (ESCALATED: every count rule has a pinned fixture and a dated replay count, n = 0 defined) and RI-014 (OPEN: shallow and single-branch clones give not computed, tests 11 and 12). Also the GUARDED entries this plan touches:
- RI-002 (the item's class; C2 path guard added, every failure has a reason)
- RI-011 (merge-base --all, merge-tree without `--merge-base`, test 8)
- RI-010 (each new text pinned, M-T, M-D, M-U)
- RI-012 (regex on the diff line only, exact template-line pin)
- RI-015 (mutant env and the pasted check)
- RI-008 (py_compile 3.11)
- RI-009 (no checkout switch; replay in a detached scratch worktree)
- RI-006 (26 ids counted above, I2 records the real number)

RI-003, RI-004, RI-005, RI-007 and RI-013 are not touched.

Log fields: FIT WITH CHANGES | 3 files planned
