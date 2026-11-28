# 01 Research brief - 123
## Question
Item 123 (EFFICIENCY, FULL, opened by A1, from logs/audit/2026-11-28-118.md follow-up P-1, PR #41). i2-builder step 4 counts a round's files with two commands that match only `??` and ` M` lines. A round that deletes or renames a file is under-counted. Example: one deletion and one edit logs 1, not 2. The request asks for one of two fixes:
- step 4 also counts deletions (` D`) and renames, or
- it names each such path and adds it to `<n>`.

The new sentence is to be pinned in `test_zero_count_rule_texts`.

This brief covers what the agent text and the test say today, what git documents about the porcelain `XY` codes for deletes, renames, copies and type changes, and which counting shapes are measurable. It is research only. R3 and I1 choose.

Before starting I read logs/recurring-issues.md. The relevant entries are:
- RI-006 (hand-counted totals). This item is about a count taken by command that still misses lines.
- RI-010 (step text only, pinned by a text test).
- RI-012 (classifying by a short pattern match). `grep -c '^ M'` is a prefix match on the XY field.
- RI-001 (assert a count only after computing it). No round has deleted or renamed a file yet, so the under-count is not measured (audit P-1).

Evidence I read: logs/audit/2026-11-28-118.md (L104-L110 P-1, L47 file math, L92-L93 point 4), work/118/01-research.md (F12, F26, F27), .claude/agents/i2-builder.md L21 and L25, tests/test_pipeline_check.py L3452-L3472. Line numbers are from my read of the working tree on branch daily-fixes/2026-11-28, 2026-11-28.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### Repo facts (read in this checkout; no URL; each names its file and line)
F1. i2-builder step 4 sets new = `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'` and changed = the same command with `grep -c '^ M'`. `<n>` is "the sum of the two numbers these commands print for this round (new + changed)". [repo: .claude/agents/i2-builder.md L21]

F2. The same step says: "The commands count the whole checkout and only `??` and ` M` lines: name in 05 any listed path this round did not make, and any index-side path (`M `, `A `, `MM`, `AM`) (item 118)". The named index-side codes are not added to `<n>`. The list has no ` D`, `D `, `R`, `C` or `T` code. [repo: .claude/agents/i2-builder.md L21]

F3. For a no-code round, step 4 also requires pasting `git status --porcelain -uall -- . ':!work' ':!logs'; echo "git exit $?"`. That listing must show no path and must print `git exit 0`. So a round whose only change is a deletion already fails that listing (it lists a ` D` path), but it is not counted. [repo: .claude/agents/i2-builder.md L21]

F4. `test_zero_count_rule_texts` pins three phrases in i2-builder.md:
- "logs `0 files changed`, never the plan's or an earlier round's count"
- "git exit 0"
- "(item 118)"

It also pins "A plan-only round", "0 files planned" and "(item 118)" in i1-reviewer.md. It pins nothing about which XY codes are counted, so the `??`/` M` sentence can be reworded without breaking it, as long as the three i2 phrases stay. [repo: tests/test_pipeline_check.py L3465-L3472]

F5. A grep of tests/ for `\^\?\?`, `\^ M`, `index-side` and `did not make` finds no assertion on the step-4 count sentence. The only hits are the 118 docstrings (L3452, L3466) and an unrelated 097 stash phrase (L5661). [repo: tests/]

F6. No script checks I2's `<n>` against git. `check_pipeline.py` has only the `<n> files changed` format and hints (L584-L592). The only porcelain call in scripts/ is `probe_guardrails.py` L199 (`--untracked-files=no`), which is unrelated. [repo: scripts/check_pipeline.py L584-L592; scripts/probe_guardrails.py L199]

F7. A1's 118 file math is "`3 files changed` = 0 new + 3 ` M`. This matches the 3 non-work/logs paths in the diff". This is the only place where the count is cross-checked, and A1 does it by hand from the diff. [repo: logs/audit/2026-11-28-118.md L47]

### git status --porcelain (external)
F8. In the short format, each path is `<xy> <path>`, or `<xy> <orig-path> -> <path>` for an entry that is renamed or copied. "*<orig-path>* is only shown when the entry is renamed or copied." [https://git-scm.com/docs/git-status]

F9. Outside a merge, "`X` shows the status of the index and `Y` shows the status of the working tree"; `??` is used for untracked paths. [https://git-scm.com/docs/git-status]

F10. The status letters are: ` ` unmodified, `M` modified, `T` file type changed, `A` added, `D` deleted, `R` renamed, `C` copied ("if config option status.renames is set to "copies""), `U` updated but unmerged. [https://git-scm.com/docs/git-status]

F11. The combination table includes these rows:
- `D` in X with Y blank = "deleted from index";
- `R` / `C` in X with Y in `[ MTD]` = "renamed in index" / "copied in index";
- X in `[ MTARC]` with Y `D` = "deleted in work tree";
- X blank with Y `R` / `C` = "renamed in work tree" / "copied in work tree";
- X in `[ MTARC]` with Y `T` = "type changed in work tree since index".

So a working-tree deletion gives ` D`, a staged deletion gives `D `, and a staged rename starts with `R` (`R `, `RM`, `RT`, `RD`). None of these matches `^??` or `^ M`. [https://git-scm.com/docs/git-status]

F12. Porcelain v1 is "guaranteed not to change in a backwards-incompatible way between Git versions or based on user configuration". Paths are always relative to the repository root. [https://git-scm.com/docs/git-status]

F13. With `-z`, "the *->* is omitted from rename entries and the field order is reversed", and a NUL follows each filename. So a NUL-split count would see a rename as two fields. The newline form that step 4 uses prints one line per rename entry. [https://git-scm.com/docs/git-status]

F14. `-u`/`--untracked-files` `all` mode means "Also show individual files in untracked directories". It affects untracked (`??`) entries only. [https://git-scm.com/docs/git-status]

F15. git-status has `--renames` / `--no-renames` ("Turn on/off rename detection regardless of user configuration") and `--find-renames[=<n>]`. [https://git-scm.com/docs/git-status]

F16. Git 2.18 release notes: "git status" learned to pay attention to UI related diff configuration variables such as diff.renames, and learned to honor a new status.renames configuration to skip rename detection. So whether a rename shows as `R` depends on configuration unless `--renames` or `--no-renames` is passed. This conflicts with F12's "not ... based on user configuration" wording; the two are not reconciled in the docs I read. [https://www.kernel.org/pub/software/scm/git/docs/RelNotes/2.18.0.adoc]

F17. The default value of `diff.renames` / `status.renames`: UNVERIFIED. The git-config page did not return those entries through the fetch tool, and the git-diff page does not state the default. (git-diff does give the `-M` similarity default as 50%.) [https://git-scm.com/docs/git-diff]

F18. git-diff `--diff-filter` uses the same letters: Added `A`, Copied `C`, Deleted `D`, Modified `M`, Renamed `R`, type changed `T`, Unmerged `U`, Unknown `X`, pairing Broken `B`. Also, "copied and renamed entries cannot appear if detection for those types is disabled." [https://git-scm.com/docs/git-diff]

### How a round makes each code
F19. `git mv`: "The index is updated after successful completion, but the change must still be committed." So a round that renames with `git mv` and does not commit leaves an index-side `R` entry (F11), which neither command counts. [https://git-scm.com/docs/git-mv] [https://git-scm.com/docs/git-status]

F20. `git rm` removes files "from the index, or from the working tree and the index". So a `git rm` round leaves `D ` ("deleted from index", F11). This is not counted, and it is not in step 4's named index-side list (F2). [https://git-scm.com/docs/git-rm] [https://git-scm.com/docs/git-status]

F21. A plain filesystem delete (`rm`, `Path.unlink`, or the Write/Edit tools removing a file) changes only the working tree, so it shows as ` D` ("deleted in work tree", F11). This is an inference from the table, not measured: UNVERIFIED by measurement. [https://git-scm.com/docs/git-status]

F22. A plain filesystem move (`mv old new`, no git command) of a tracked file. The new path is not in the index, so I expect ` D old` plus `?? new`: the current commands give 1 (the `??`), and the rename is seen as a delete plus a new file. The docs list ` R` ("renamed in work tree") but do not say when it appears. `git add -N` ("An entry for the path is placed in the index with no content") is one way to give the new path an index entry. Which shape a plain move prints: UNVERIFIED (not measured, not stated in the docs read). [https://git-scm.com/docs/git-status] [https://git-scm.com/docs/git-add]

F23. Whether the pathspec `':!work' ':!logs'` keeps or drops a rename entry whose two paths fall on different sides of the exclusion (for example `R  work/x -> ccbot/x`): UNVERIFIED. The docs read do not say.

F24. Type change (` T`, e.g. a file replaced by a symlink) is also not matched by either command (F10, F11). No round is known to have done this. [https://git-scm.com/docs/git-status]

## Numbers used (show the math)
- Audit P-1 case, worktree delete of A plus edit of B: `??` 0 + ` M` 1 = 1 logged. The right count is 2 if a deleted file counts as a changed file. Same with `git rm A`: `D ` is not counted either, so 1 (F20).
- `git mv A C` plus edit of B: `R  A -> C` is 1 line, not counted, so 0 + 1 = 1 logged. The right count is 2 if a rename counts as 1 file; it would be 3 if the old and new paths are counted separately. That is R3's definition to make.
- Plain `mv A C` plus edit of B, if the shape is ` D A` + `?? C` (F22, UNVERIFIED): 1 + 1 = 2 logged by the current rule, i.e. new C counted and A's removal not. With a ` D` count added: 1 + 1 + 1 = 3, which counts the rename as 2. So "rename = 1" and "delete = 1" can give different totals for the same edit depending on how it was made. The rule has to say which it means.
- XY prefixes the current two commands miss outside a merge: every tracked-path line that starts with neither `??` nor ` M`. That is ` D`, ` T`, ` R`, ` C`, and every line with a non-blank X (`M`, `T`, `A`, `D`, `R`, `C` in column 1). From F11's table, X in {M, T, A, R, C} with Y in {blank, M, T, D} gives 5 x 4 = 20, plus `D ` alone = 21 index-side shapes. Add the 4 worktree-only shapes (` D`, ` T`, ` R`, ` C`) for 25 uncounted shapes. Plus the 7 unmerged shapes, which do not arise in a normal I2 round. Step 4 names 4 of the 21 index-side shapes (F2).
- Counting every listed entry instead, `... | grep -c .`, counts each porcelain line once: 1 per path, and 1 per rename/copy entry (F8, F13 newline form). Then `<n>` = all entries minus the entries this round did not make, which are named in 05. That is a different definition from "new + changed", and R3/I1 would choose it. Its count on the 118 round would be 3 (3 ` M` lines, audit L47), so it agrees there.

## Fit for a ~$3k account
This is agent text and a text-pin test only. There is no strategy, order, broker, ticker, cash or screen effect (step 3a does not apply). The cost is one sentence in i2-builder.md step 4 and one more phrase assert in `test_zero_count_rule_texts`.

## Options found (for R3/I1; R1 does not choose)
- o1 (request, first form): add a third command, `grep -c '^ D'`, and make `<n>` = new + changed + deleted. It covers the P-1 case. It does not cover `D ` (git rm), `R...` (git mv), ` T` or ` R`/` C` (F11, F19, F20, F24).
- o2 (request, second form): keep the two commands and add the sentence "any other XY line made by this round (` D`, `D `, `R`, `C`, `T`, index-side) is named in 05 and added to `<n>`". This covers every shape, but the addition is done by hand (RI-006 risk). The step-4 rule "never by hand (012)" would need an explicit exception, or the named lines would need to be counted with a command.
- o3 (my inference, not in the request): count every entry with one command (`... | grep -c .`). `<n>` = that count minus the named lines this round did not make. It covers all XY shapes in one number from a command. It changes the "new + changed" wording, so it must keep the three pinned 118 phrases (F4).
- Under any option: define a rename as 1 file (one porcelain entry) or 2 (old + new). Decide whether `--no-renames` (or `--renames`) is passed, so the count does not depend on `status.renames` (F15, F16). With `--no-renames`, a staged rename should show as a `D ` plus an `A ` (inference, UNVERIFIED).
- Pin: add the new phrase with `(item 123)` to `test_zero_count_rule_texts` (the F4 pattern). Leave the 118 asserts in place.

## Open questions
1. Is a rename 1 file or 2 in `<n>`? Is a deletion a "file changed"? The I2 log format (`<n> files changed`) does not define either (F6).
2. F21/F22/F23 are inferences from the docs. I2 or I3 could measure them in a scratch worktree, with `rm`, `git rm`, `mv`, `git mv` and a cross-pathspec `git mv`, and paste the porcelain lines. That would settle the shapes before the sentence is pinned (RI-001).
3. F16 vs F12: the docs read do not settle whether rename display depends on user config in porcelain v1. Passing `--no-renames` or `--renames` explicitly would remove the doubt.
4. The default of `status.renames`/`diff.renames` is UNVERIFIED (F17). The git-config page entries were not readable through the fetch tool.
5. Should step 4's named index-side list (`M `, `A `, `MM`, `AM`) be widened to every non-blank X (F2: 21 shapes, 4 named)? The request names only deletes and renames.
