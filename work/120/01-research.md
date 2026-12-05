# 01 Research brief - 120
## Question
Item 117's `scripts/check_pipeline.py --added` runs `git diff` with six guard flags, `_ADDED_FLAGS = ("--no-color", "--no-ext-diff", "--no-textconv", "--no-renames", "--default-prefix", "-U0")`. Only `--no-renames` has a fixture and a mutant (M4). A1 found that dropping `--no-color` or `--no-ext-diff` leaves all 37 `--added` tests green, and that under hostile repo config such a build reports k = 0 (exit 0) where the true k is 1. For each flag: what repo config does it guard against, what does the output look like when the flag is missing, can a fixture with that config kill the "flag dropped" mutant, and where does a flag have no observable effect on the result (an equivalent mutant)?

Recurring issues read first: RI-002 (this item's class: config-shaped output read as "0 added"; logged as a near miss, not counted), RI-001 (a rule asserted but not measured: per-flag feasibility below), RI-015 (mutant runs need PYTHONDONTWRITEBYTECODE plus a fresh PYTHONPYCACHEPREFIX), RI-014 (shallow or single-branch clone; the `--added` guards already exist). No new occurrence is counted here.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
### What the code and tests do today (repo evidence)
1. `_ADDED_FLAGS` is at scripts/check_pipeline.py L1835. `_added_lines` runs `git diff *_ADDED_FLAGS a b -- paths` (L1845). It starts a section at a line beginning `diff --git `, takes the path after the last ` b/` (display only), and counts a line only if it starts with `+`, comes after the section's first `@@`, and matches the pattern (L1849-1855). [repo: scripts/check_pipeline.py L1835-1856]
2. The same `_added_lines` is used for every merge base and for the `HEAD -> merge-tree` confirm diff, so a flag fixture on the one-base path exercises the same flag set the confirm path uses. [repo: scripts/check_pipeline.py L1879, L1909]
3. `added_report` refuses with `not computed (<var> set)` when `GIT_EXTERNAL_DIFF` or `GIT_DIFF_OPTS` is in the environment (L1933-1936). This is pinned by `test_added_diff_env_not_computed[2]` (mutant M8). The env path is covered; the config path is not. [repo: scripts/check_pipeline.py L1933-1936; tests/test_pipeline_check.py L6697-6706]
4. The only flag fixture is `test_added_rename_counts_with_no_renames`. It sets repo-local `diff.renames true`, renames calls.txt, and expects one hit on calls2.txt. M4 (drop `--no-renames`) gives 0. [repo: tests/test_pipeline_check.py L6630-6642; work/117/05-build-report.md L108, L126]
5. The fixture helper `_at117` unsets the two diff env variables only. Tests otherwise inherit the runner's global and system git config. [repo: tests/test_pipeline_check.py L6542-6546]
6. A1's mutants A-nocolor, A-noext, A-notextconv, A-noprefix and A-U0 each dropped one entry. Every one survived (37 passed). [repo: logs/audit/2026-11-28-117.md L53-57]
7. A1's hostile-config probe on git 2.43.0 (throwaway repo, F-ii shape, true k = 1):
   - all six flags kept: k = 1;
   - `--no-color` dropped with `color.ui=always`: k = 0, exit 0;
   - `--no-ext-diff` dropped with `diff.external=true` (prints nothing, exits 0): k = 0, exit 0;
   - `--no-ext-diff` dropped with `diff.external=/bin/false`: `not computed (git diff failed (exit 128))`;
   - `--default-prefix` dropped with `diff.noprefix`: k = 1, header `diff --git calls.txt calls.txt` (display path wrong);
   - `--no-textconv` dropped: A1's driver failed (exit 128), so it gave no measurement.
   [repo: logs/audit/2026-11-28-117.md L64-72]
8. templates/build-plan.md L14 already says "Compound checks: <check, file:line> → one mutant per conjunct, each with the fixture it fails (assert or crash), or equivalent: <reason> (item 114)". Nothing says the same for a tuple of command flags. [repo: templates/build-plan.md L14]
9. `.claude/agents/i1-reviewer.md` does not contain the word "mutant". [repo: Grep "mutant" in .claude/agents/i1-reviewer.md, 0 matches]

### --no-color (guards color.ui / color.diff)
10. git-diff `--no-color`: "Turn off colored diff. This can be used to override configuration settings. It is the same as `--color=never`." [https://git-scm.com/docs/git-diff]
11. git-diff `--color`: "It can be changed by the `color.ui` and `color.diff` configuration settings." [https://git-scm.com/docs/git-diff]
12. color.diff: "If this is set to `always`, git-diff, git-log, and git-show will use color for all patches. If it is set to `true` or `auto`, those commands will only use color when output is to the terminal. If unset, then the value of `color.ui` is used (`auto` by default)." [https://raw.githubusercontent.com/git/git/master/Documentation/config/color.adoc]
13. color.ui: "Set it to `always` if you want all output not intended for machine consumption to use color, to `true` or `auto` (this is the default since Git 1.8.4) if you want such output to use color when written to the terminal." [https://raw.githubusercontent.com/git/git/master/Documentation/config/color.adoc]
14. So the default (`auto`) prints no colour to the pipe `_git` reads (subprocess with capture_output, L1634). Only `always` colours it. That is why the existing fixtures cannot see the flag's effect. [derived from findings 12-13; repo: scripts/check_pipeline.py L1634]
15. The exact escape bytes git puts before `+` and `diff --git` in a coloured patch are not on the pages I fetched. UNVERIFIED. A1 measured the effect: with them, k = 0 (finding 7).
16. Config precedence: the files are read system, global, `$GIT_DIR/config`, "with last value found taking precedence over values read earlier". [https://git-scm.com/docs/git-config]
17. Fixture consequence: color.diff wins over color.ui when it is set (finding 12). A fixture that sets only repo-local `color.ui always` does not colour the output on a runner whose global config sets `color.diff auto`, so the mutant would survive there. Setting repo-local `color.diff always` (or both) gives a last-read `always` for the key that decides. [derived from findings 12, 16]

### --no-ext-diff (guards diff.external and diff.<driver>.command)
18. git-diff `--no-ext-diff`: "Disallow external diff drivers." `--ext-diff`: "Allow an external diff helper to be executed. If you set an external diff driver with gitattributes[5], you need to use this option with git-log[1] and friends." [https://git-scm.com/docs/git-diff]
19. diff.external: "If this config variable is set, diff generation is not performed using the internal diff machinery, but using the given command." [https://raw.githubusercontent.com/git/git/master/Documentation/config/diff.adoc]
20. A per-path driver: with `[diff "jcdiff"] command = j-c-diff`, "When Git needs to show you a diff for the path with `diff` attribute set to `jcdiff`, it calls the command you specified ... with 7 parameters, just like `GIT_EXTERNAL_DIFF` program is called." [https://git-scm.com/docs/gitattributes]
21. GIT_EXTERNAL_DIFF: "the program named by it is called to generate diffs, and Git does not use its builtin diff machinery", called with "path old-file old-hex old-mode new-file new-hex new-mode". [https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc]
22. So a driver that exits 0 and prints nothing replaces the patch with empty output. The parser then sees no `diff --git` line and returns 0 hits, which is A1's measured silent 0 (finding 7). Whether git runs the configured value through a shell is not on the pages I fetched. UNVERIFIED. A1's `diff.external=true` worked on git 2.43.0, so a test-written executable script in tmp_path is the portable choice.
23. There are two config routes: `diff.external` (all paths) and `diff=<drv>` in attributes plus `diff.<drv>.command` (per path). Findings 18 and 20 tie both to the "external diff driver" that `--no-ext-diff` disallows. The doc does not say in one sentence that `--no-ext-diff` disables the attribute route in git-diff. That reading is UNVERIFIED and should be measured if a second fixture is built.

### --no-textconv (guards diff.<driver>.textconv)
24. git-diff `--textconv, --no-textconv`: "Allow (or disallow) external text conversion filters to be run when comparing binary files. ... textconv filters are enabled by default only for git-diff[1] and git-log[1], but not for git-format-patch[1] or diff plumbing commands." [https://git-scm.com/docs/git-diff]
25. textconv: "The program should take a single argument, the name of a file to convert, and produce the resulting text on stdout." With a textconv, "Git uses its regular diff tools to generate the output" on the converted text. [https://git-scm.com/docs/gitattributes]
26. The diff attribute with a String value: "Diff is shown using the specified diff driver ... defined by the configuration variables in the "diff.foo" section". [https://git-scm.com/docs/gitattributes]
27. `$GIT_DIR/info/attributes` "has the highest precedence" and is the place for attributes "particular to one user's workflow for that repository". A fixture can therefore set the attribute without committing a .gitattributes file. [https://git-scm.com/docs/gitattributes]
28. Whether git-diff applies a textconv to a file that is already text: the flag text says "when comparing binary files" (finding 24), and the gitattributes page gives no rule either way. UNVERIFIED. This is the open point A1 could not measure (finding 7). I2 must measure it before the fixture is planned as a killer. Shape to try: `.git/info/attributes` holding `calls.txt diff=tc`, and `diff.tc.textconv` set to a tmp_path script that prints the file with `f(` rewritten (or prints nothing). Expect k = 1 with the flag and k = 0 without it.
29. If git does not run textconv on a text file, one possible route is `diff.tc.binary true` plus a textconv (gitattributes shows `textconv = ps2ascii` with `binary = true`), or a file with a NUL byte. Then, with `--no-textconv`, the file is binary and the code would see no `+` lines either. UNVERIFIED. That fixture would test which way the "binary files are not read" limit (added_hits docstring L1866) falls, not a silent 0 caused by dropping the flag. [https://git-scm.com/docs/gitattributes; repo: scripts/check_pipeline.py L1866]

### --no-renames (guards diff.renames), already pinned
30. git-diff `--no-renames`: "Turn off rename detection, even when the configuration file gives the default to do so." [https://git-scm.com/docs/git-diff]
31. diff.renames: "Whether and how Git detects renames. If set to `false`, rename detection is disabled. ... Defaults to `true`." The existing fixture's explicit `diff.renames true` therefore also holds on a runner whose global config sets it false. [https://raw.githubusercontent.com/git/git/master/Documentation/config/diff.adoc; repo: tests/test_pipeline_check.py L6635]

### --default-prefix (guards diff.noprefix / srcPrefix / dstPrefix / mnemonicPrefix)
32. git-diff `--default-prefix`: "Use the default source and destination prefixes ("a/" and "b/"). This overrides configuration variables such as `diff.noprefix`, `diff.srcPrefix`, `diff.dstPrefix`, and `diff.mnemonicPrefix`". [https://git-scm.com/docs/git-diff]
33. diff.noPrefix: "If set, `git diff` does not show any source or destination prefix." diff.mnemonicPrefix: "If set, `git diff` uses a prefix pair that is different from the standard `a/` and `b/`". [https://raw.githubusercontent.com/git/git/master/Documentation/config/diff.adoc]
34. The header line is "`diff --git a/file1 b/file2`". [https://git-scm.com/docs/git-diff] The `diff --git ` start is fixed and only the prefixes change, so the section start and the count do not depend on this flag. Only the path (L1851) does. A1 measured k = 1 with the flag dropped (finding 7). [derived; repo: scripts/check_pipeline.py L1851]
35. The path is part of the result. `res["hits"]` holds `(path, text)` and the CLI prints `<ref>:<path>: <text>`, and existing tests already assert `("calls.txt", NEW117)`. So a fixture with repo-local `diff.noprefix true` that asserts the hit path kills the mutant through a display assertion, not through k. [repo: scripts/check_pipeline.py L1970-1971; tests/test_pipeline_check.py L6576, L6579]

### -U0 (guards diff.context), likely equivalent for the result
36. git-diff `-U<n>`: "The number of context lines defaults to `diff.context` or 3 if the configuration variable is unset." It also "Implies `--patch`." [https://git-scm.com/docs/git-diff]
37. GIT_DIFF_OPTS: "Only valid setting is "--unified=??" or "-u??" ... This takes precedence over any "-U" or "--unified" option value passed on the Git diff command line." That makes the env guard (finding 3) necessary, and it settles 117/02's UNVERIFIED note on GIT_DIFF_OPTS vs `-U0`. [https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc; repo: work/117/02-improvements.md L62]
38. Patch lines are marked "`+`, `-` and ' '" for new, old and context lines (117 R1-12, VERIFIED in 117/03). A context line, even one whose text starts with `+`, is printed with a leading space, so it never passes `line.startswith("+")`. [https://git-scm.com/docs/git-diff; repo: work/117/01-research.md L22]
39. So dropping `-U0` adds only space-prefixed lines, and with them the same `+` lines and paths. No config I found changes that. The `--output-indicator-*` options (117 R1-12) are command-line options, and I found no config key for them. UNVERIFIED (I did not search the whole config list). A1's A-U0 also survived (finding 6). This is a candidate for "equivalent: <reason>" under build-plan L14, unless R2/R3 choose a direct pin of the argument list.
40. A fixture with a large repo-local `diff.context` can still show that the count holds without `-U0`. It cannot kill the mutant, because the result is the same. [derived from findings 36-39]

### Test isolation
41. `GIT_CONFIG_COUNT` / `GIT_CONFIG_{KEY,VALUE}` and `-c` form a "command" scope that "will override values in configuration files". `GIT_CONFIG_GLOBAL` / `GIT_CONFIG_SYSTEM` "Take the configuration from the given files instead". [https://git-scm.com/docs/git-config] A runner with such variables set could override a fixture's repo-local config. Whether the fixtures should unset them (the way `_at117` unsets the two diff variables) is a design choice. [repo: tests/test_pipeline_check.py L6542-6546]

## Numbers used (show the math)
- Flags in `_ADDED_FLAGS`: 6 (L1835). Pinned today: 1 (`--no-renames`, M4). Unpinned: 6 - 1 = 5 (A1's A-* mutants, all survived: 37 passed each).
- Feasibility per flag (RI-001: how many can a config fixture kill?):
  - `--no-color`: k 1 -> 0, measured by A1. Killable: yes.
  - `--no-ext-diff`: k 1 -> 0 with a silent driver, measured. Killable: yes.
  - `--no-renames`: 1 -> 0, measured (M4). Already killed.
  - `--default-prefix`: k unchanged, path changes, measured. Killable only through a path assertion.
  - `--no-textconv`: not measured (driver exit 128). Unknown until I2 measures it.
  - `-U0`: no change expected (findings 38-39). Likely equivalent.
- Count: behaviour kills expected for 3 flags (no-color, no-ext-diff, no-renames), plus 1 through a display assertion (default-prefix), 1 unknown (textconv) and 1 likely equivalent (-U0). 3 + 1 + 1 + 1 = 6.
- The request's "Done looks like" (dropping any one flag fails a named test) is reachable by behaviour for at most 5 of the 6 flags. For `-U0`, it is reachable only by an argument-list pin or by an explicit equivalence note.

## Fit for a ~$3k account
Process tooling only: test strength for a branch-diff helper that I2 uses before a build. It touches no strategy, screen, order, broker or ccbot/ path. It has no effect on capital, assignment or early exercise, dividends, taxes, commissions or liquidity. No brokerage connection.

## Open questions
1. `--no-textconv`: does git-diff (2.43.0 on the runner) apply `diff.<drv>.textconv` to a text file? I2 should measure it with a tmp_path script driver set through `.git/info/attributes` (finding 28). If it does not, should the fixture use `diff.<drv>.binary true` or a NUL byte (finding 29), or should the flag be recorded as equivalent for text paths?
2. `-U0`: record it as "equivalent: context lines start with ' '" (build-plan L14 form), or add a direct pin that the `git diff` argv holds each `_ADDED_FLAGS` entry? A pin kills every drop, but it tests the tuple, not the config the flag guards against. R2/R3 to decide.
3. Colour fixture: set `color.diff always` (the deciding key, finding 17), `color.ui always` (the request's wording), or both, maybe as two parametrized cases?
4. External-diff fixture: `diff.external` only, or also the attribute route (`diff=<drv>` + `diff.<drv>.command`, finding 23, UNVERIFIED)? Use a tmp_path script that exits 0 with no output, not `/bin/false`. `/bin/false` gives the safe `not computed` and does not kill the mutant (finding 7).
5. Should the fixtures unset `GIT_CONFIG_COUNT`, `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` (finding 41) so that runner config cannot mask them?
6. Guardrail text: the request asks for "a tuple of guard flags gets one mutant per entry". It fits next to build-plan.md L14 (Compound checks) as a parallel line, since i1-reviewer.md has no mutant text (finding 9). That is a RULE_PATHS change for the person's PR review. Proposed wording for R3: "Guard flags: <tuple, file:line> → one mutant per entry, each with a fixture that sets the config the flag overrides, or equivalent: <reason> (item 120)."
7. Mutant names: reuse A1's (A-nocolor, A-noext, A-notextconv, A-noprefix, A-U0) next to the existing M4, so 05/06/A1 rows line up?
