# 01 Research brief - 128
## Question
Item 128 (EFFICIENCY, FULL, opened by A1 from logs/audit/2026-11-29-123.md finding E-1). i2-builder step 4 says "Every round, from the repo root, paste" two `git status` commands. The commands use the pathspecs `-- . ':!work' ':!logs'`, and git resolves those against the current directory. The request asks for one of two fixes:
- make both commands work from any folder (`-- ':/' ':!/work' ':!/logs'`) and drop "from the repo root", or
- keep the clause and pin it with a test.

Either way, add a `[from-subdir]` behaviour test. Done looks like: "Run from a subfolder gives the right count, pinned by a test."

This brief covers:
- what the agent text and tests say today;
- what git documents about pathspec `top` (`/`) and `exclude` (`!`) magic and about where porcelain paths are relative to;
- which test shapes would catch each mutant.

It is research only. R3 and I1 choose.

Before starting I read logs/recurring-issues.md. The relevant entries are:
- RI-010: a step's rule exists only as text. Here the C3 clause shipped with no test, and the A-root mutant survives.
- RI-002: the request links its near miss. A wrong cwd gives a false 0 with `git exit 0`, and nothing flags it.
- RI-001: measure before you assert.
- RI-016: compare a mutant run against BASE.

Evidence I read:
- logs/audit/2026-11-29-123.md: L61 (A-root row), L63-L65, L80-L85 (E-1), L88-L93 (proposal).
- work/123/01-research.md: F12, which says porcelain paths are root-relative.
- .claude/agents/i2-builder.md L21 and L25.
- .claude/commands/run-item.md L17.
- tests/test_pipeline_check.py L3475-L3574.

Line numbers come from my read of the working tree on branch daily-fixes/2026-11-29, 2026-11-29.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### Repo facts (read in this checkout; no URL; each names its file and line)
F1. i2-builder step 4 reads: "Every round, from the repo root, paste `git status --porcelain --no-renames -uall -- . ':!work' ':!logs'; echo "git exit $?"` in 05". The count command is the same listing piped to `| grep -c .`. Both use the pathspecs `. ':!work' ':!logs'`. [repo: .claude/agents/i2-builder.md L21]

F2. "from the repo root" also appears in i2-builder L25, in the item-076 pytest sentence ("run from the repo root"). It also appears in run-item.md L17 (the check_handoff run) and in scripts/check_pipeline.py L4, L120 and L241. L25 and run-item L17 are about other commands. A text mutant or pin that matches the bare phrase hits more than one place: A1's first A-root run stopped on its own count assert for this reason (audit L63-L64). Only L21 is in scope. [repo: .claude/agents/i2-builder.md L21, L25; .claude/commands/run-item.md L17; logs/audit/2026-11-29-123.md L63-L64]

F3. Outside work/ and logs/, the exact pathspec `':!work'` appears only in i2-builder L21 (twice) and tests/test_pipeline_check.py L3475 (`LIST_CMD_123`). No other agent file, template or script restates the step-4 commands (repo grep, excluding work/ and logs/). [repo grep]

F4. The tests are defined once, in tests/test_pipeline_check.py:
- `LIST_CMD_123 = "git status --porcelain --no-renames -uall -- . ':!work' ':!logs'"` (L3475).
- `COUNT_CMD_123 = LIST_CMD_123 + " | grep -c ."` (L3476).
- `test_zero_count_rule_texts` asserts that `LIST_CMD_123 + '; echo "git exit $?"'` is in the i2 text and that `text.count(COUNT_CMD_123) == 1` (L3486-L3487).
- `test_count_command_counts_deletes_and_renames` runs LIST and COUNT with `cwd=repo` in all 7 cases (L3549, L3551).

So changing the command means changing one constant, and the pins and behaviour tests follow it. [repo: tests/test_pipeline_check.py L3475-L3487, L3549-L3552]

F5. `_count_repo` builds the committed files a/A, a/B, work/W and logs/L (L3496-L3509). It has no empty subfolder. A `[from-subdir]` case needs a new folder, for example `c/`. Git does not list an empty untracked directory, so `c/` adds no line (this is how A1's meas.sh x6 used `c/`, audit L81). [repo: tests/test_pipeline_check.py L3496-L3509; logs/audit/2026-11-29-123.md L81]

F6. `test_count_command_fails_closed[unknown-option]` builds its bad command with `LIST_CMD_123.replace("--no-renames", "--no-such-option")` (L3568). A pathspec change does not affect it. [repo: tests/test_pipeline_check.py L3568]

F7. A1 measured both commands with git 2.43.0, in a repo with ` D a/A` and ` M a/B`:
- The current command run from an empty subfolder `c/` printed `git exit 0` and count `0`. Run from `a/` it printed `2` (x6, x6b).
- `git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'` printed ` D a/A`, ` M a/B`, `git exit 0` and `2`, both from `c/` and from the root, with work/W and logs/L also edited (excluded).

This is measured repo evidence, not a doc claim. I did not re-run it (R1 has no shell). [repo: logs/audit/2026-11-29-123.md L80-L84]

F8. The A-root mutant ("Every round, from the repo root, paste" -> "Every round, paste") passes all 11 ids of `-k "zero_count or count_command"` (BASE 11 passed). Nothing pins the clause today. [repo: logs/audit/2026-11-29-123.md L61]

### git pathspec and status (external)
F9. "A pathspec that begins with a colon `:` has special meaning. In the short form, the leading colon `:` is followed by zero or more "magic signature" letters (which optionally is terminated by another colon `:`)". So more than one signature letter can follow one colon, as in `:!/work`. [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F10. "The magic word `top` (magic signature: `/`) makes the pattern match from the root of the working tree, even when you are running the command from inside a subdirectory." [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F11. On exclude: "After a path matches any non-exclude pathspec, it will be run through all exclude pathspecs (magic signature: `!` or its synonym `^`). If it matches, the path is ignored." [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F12. "When there is no non-exclude pathspec, the exclusion is applied to the result set as if invoked without any pathspec." Both the current form and the proposed form have a non-exclude pathspec (`.` or `:/`), so this rule does not apply to either. [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F13. "A pathspec with only a colon means "there is no pathspec". This form should not be combined with other pathspec." That is a bare `:`, which is different from `:/`. A typo that drops the `/` would give this form. [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F14. The glossary does not describe `:/` with an empty pattern in words. That `:/` alone means "the whole working tree" is my inference from F9 + F10 (top magic, empty pattern): UNVERIFIED as a doc statement. A1's x6 run (F7) agrees with it. [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F15. Whether a pathspec is relative to the cwd is left to each command: "See the documentation of each command for whether paths are relative to the current directory or toplevel." git-status's `<pathspec>` option only points to the glossary. So the docs I read do not say directly that `.` and `':!work'` in `git status` resolve against the cwd. A1's measurement (F7: 0 from `c/`, 2 from `a/`) shows that they do. [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc] [https://raw.githubusercontent.com/git/git/master/Documentation/git-status.adoc]

F16. A consequence of F10 + F11, my inference: `top` is a property of each pathspec. So `':/' ':!work'` run from `c/` would exclude `c/work` and not the top-level `work/`. The exclude patterns need their own `/` (`':!/work'`, `':!/logs'`), as in the request. Not measured separately: UNVERIFIED by measurement for the mixed form. [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc]

F17. Porcelain v1: "The user's `status.relativePaths` configuration is not respected; paths shown will always be relative to the repository root." So the listed lines from a subfolder are the same text as from the root. Only which paths are selected depends on the cwd. [https://raw.githubusercontent.com/git/git/master/Documentation/git-status.adoc]

F18. git 1.9.0 release notes: "The negative pathspec syntax allows "git log -- . ':!dir'" to tell us "I am interested in everything but 'dir' directory"." So `:!` dates from 1.9.0. The version that brought `top` (`:/`) is UNVERIFIED (not found in the notes I read). The repo's git is 2.43.0 (audit L8). [https://raw.githubusercontent.com/git/git/master/Documentation/RelNotes/1.9.0.adoc]

F19. A related precedent: `git add -A` / `-u` with no pathspec now cover "the entire working tree" ("old versions of Git used to limit the update to the current directory and its subdirectories"). Git has moved other commands from cwd scope to whole-tree scope. This does not apply to `git status`, which needs `:/` to do the same. [https://raw.githubusercontent.com/git/git/master/Documentation/git-add.adoc]

## Numbers used (show the math)
- Fixture `_count_repo` plus `rm a/A`, an edit of a/B, an edit of work/W and an edit of logs/L, and an empty `c/`. The right count is 2 (a/A deleted, a/B edited; work/ and logs/ are excluded, per item 123's definition).
- Current command, cwd `c/`: `.` = `c/`, which has no changed path, so it prints 0 with `git exit 0` (measured, F7). Wrong by 2.
- Current command, cwd `a/`: `.` = `a/`, which holds both changes, so it prints 2 (measured, F7). This is right by chance. A test that uses `a/` as the subfolder would not catch the bug. The subfolder must hold none of the changed paths.
- Proposed `':/' ':!/work' ':!/logs'`, cwd `c/` or root: 2 (measured, F7).
- Mixed `':/' ':!work' ':!logs'`, cwd `c/` (my inference, F16): the excludes would match `c/work` and `c/logs`, so work/W and logs/L are listed, giving 2 + 2 = 4. A `[from-subdir]` case that also edits work/W and logs/L would catch a missing `/` in the excludes. A case that edits only a/A and a/B would not.
- Mutants a `[from-subdir]` case (cwd `c/`, edits on a/A, a/B, work/W and logs/L, want 2) would catch, by inference from the rows above:
  - `':/'` -> `.`: count 0, caught.
  - `':!/work'` -> `':!work'`: count 3, caught.
  - `':!/logs'` -> `':!logs'`: count 3, caught.
  - Both excludes without `/`: count 4, caught.
  - The A-root text mutant: it survives under option a. Once the clause is gone there is nothing to delete, and the run no longer depends on cwd. Under option b it would need a text pin on the L21 phrase.

  Not measured. I2/I3 would confirm these in a scratch worktree (RI-001, RI-016 BASE row).
- Existing ids: the 7 `test_count_command_counts_deletes_and_renames` cases run at `cwd=repo` (F4). By F10 + F17, `:/` from the root selects the same paths as `.` from the root, so their counts should not change (inference; A1 measured the root case only for the x6 shape).

## Fit for a ~$3k account
This is agent text and test tooling only. There is no ccbot/, config/, strategy, order, broker, ticker, cash or screen effect (step 3a does not apply). The cost is:
- one pathspec change in two commands in i2-builder L21;
- one constant change (`LIST_CMD_123`);
- one new parametrize id, or a separate test, with a subfolder cwd.

## Options found (for R3/I1; R1 does not choose)
- o1 (request, first form): make both commands `git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'` (`; echo "git exit $?"` and `| grep -c .`), drop "from the repo root, " from L21 only (not L25, F2), and update `LIST_CMD_123`. Add `[from-subdir]`: cwd `repo/"c"` (an empty new folder), edits on a/A, a/B, work/W and logs/L, want 2. This meets "Run from a subfolder gives the right count" (F7, F10, F17).
- o2 (request, second form): keep the command and pin "Every round, from the repo root, paste" in `test_zero_count_rule_texts`. That pins the text, but a run from a subfolder still gives a false 0 with `git exit 0` (F7). A `[from-subdir]` test under o2 could only assert that the command is wrong from `c/`, which documents the gap and does not close it. It does not meet the request's "Done looks like" as worded.
- Under either option, a text pin should match the L21 phrase, not bare "from the repo root", because that phrase occurs at L25 and in run-item L17 (F2).
- Under o1, R3/I1 may also want a negative pin so that the old `-- . ':!work' ':!logs'` is no longer in the i2 text, matching 123's P5/P6 pattern for the old greps.
- File sharing: the audit says to build after 122, because both edit i2-builder.md and tests/test_pipeline_check.py (audit L92-L93). run-item says items that change the same file are built one after another (run-item L17, item 091).

## Open questions
1. F16 (an exclude without `/` from a subfolder) and the mutant counts in Numbers are inferences. I2/I3 should measure them in a scratch worktree before the test's `want` is fixed (RI-001).
2. F14: no git doc I read states in words that `:/` alone means the whole tree. The behaviour is measured by A1 only (F7). Is A1's measurement enough, or should I2 re-measure on the build head?
3. F18: the git version that added `top` magic is UNVERIFIED. The repo has 2.43.0. Should `[unknown-option]`-style fail-closed coverage also cover an unknown magic? The docs I read do not say whether an old git errors out or treats `:/` literally.
4. git-scm.com was not used. The audit says it is unreachable through the proxy (audit L32), so every git doc above is the upstream source at raw.githubusercontent.com/git/git/master. The master text may differ from the 2.43.0 docs: UNVERIFIED for 2.43.0 specifically.
