# 04 Build plan - 123
Fit verdict: FIT WITH CHANGES

Changes to 03, all small, none of them reopening R3's design (o3 with `--no-renames`, exit pasted every round, text pin, temp-repo behaviour test):
- C1. Two more behaviour cases, so the `outside work/ and logs/` filter has a pinning test (i1 step 1a): `git-mv-from-work` (= 03 c5, want 1) and a new `edit-work-logs-only` (new step 1 case c11, want 0). Plus a new mutant M9 that drops `':!logs'` and is killed only by the c11 case.
- C2. One absent-case test (`test_count_command_fails_closed`, 2 ids) for the two Missing-inputs rows that 03 leaves untested: git not on PATH, and a git that rejects an option (c10 shape: COUNT alone prints `0`).
- C3. Wording: "Every round, from the repo root, paste ..." (the pathspec `.` and `':!work'` are read relative to the current directory; Extra research 2). And "whether made with `mv` or `git mv`" in place of "`rm`/`mv` or `git rm`/`git mv`", because that clause is about renames. No pinned phrase changes.
- C4. A correction to 03 step 2 "How we check": "05 contains no `grep -c '^??'`" cannot hold, because 05's mutant table quotes M2's text. The negative pin is on i2-builder.md only (step 3).
- C5. Each new text pin is its own `assert` statement, one mutant per pin (Compound checks, item 114). Test ids are named explicitly (`ids=`), so `[rm-edit]` and the others read as in 03.
- C6. Sequencing. Items 120, 121 and 122 change tests/test_pipeline_check.py, and 122 also changes i2-builder.md step 3 (work/122/03 map step 5). 123 builds only after 122's build is committed. I2 finds the step-4 passage by its text, never by line number.

Fit: agent text and test tooling only. No strategy, order, broker, ticker, cash or screen effect, so it fits a ~$3k account and the 001 rules unchanged (no 001 rule text is touched; step 3a n/a). The one rule changed is I2's own step 4 in `.claude/agents/i2-builder.md`. That is a RULE_PATH, so the person approves the sentence in PR review and `RULES BRANCH:` names the branch. No conflict with built code: `scripts/check_pipeline.py` reads only the `<n> files changed` format (L584-L592) and never the count's meaning. No template or other agent file restates the old count commands (Grep of templates/, .claude/, scripts/ for `porcelain|^??|files changed`: only i2-builder.md L21/L25 and check_pipeline.py's format hints). Item 122's `MUTANT_ROWS_FROM = 124` does not check 123's own 05 (work/122/03 L159-L160). If 122 has landed, I2 still follows 122's step-3 text.

Recurring issues checked (item 013), against this plan:
- RI-001 (ESCALATED). Every filter in the new count has a dated count, and a test that pins it. The XY shapes are c1-c4/c6/c8/c9 (predicted 2, 2, 3, 3, 1, 1, 3). The work/logs exclusion is c5 (1) and c11 (0). The no-change round is c7 (0). R3 dated these predictions 2026-11-28 with no shell; I2 measures them in step 1 before any edit, and step 2 is gated on 10 of 10 gated cases matching (c1-c9, c11). Behaviour ids pin c1-c5, c9 and c11. Nothing is asserted as "always".
- RI-014 (OPEN). No history read: `git status` reads the index and working tree only. Every test repo is a fresh `git init` in `tmp_path`, so clone depth has no effect.
- GUARDED, also checked: RI-002 (a failed git reads as `0` through grep: the exit is pasted every round, and C2 pins the false-zero shape); RI-004/005 (Self-check rows recomputed below for the new cases); RI-006 (count from one command, no hand sum; mutant expected sets are computed, and M3's from the measured c5 (iii)); RI-007 (FULL, I1-I3); RI-008 (no same-quote nested f-strings; `python3.11 -m py_compile` where available); RI-009 (foreign paths named, never subtracted; sequenced after 122); RI-010 (text pin plus behaviour test of the pinned string); RI-012 (prefix greps removed and negatively pinned); RI-015 (item-107 guard on every mutant run).
- Not applicable: RI-003, RI-011, RI-013.

## Extra research (with sources)
1. **When `git status` got `--no-renames`.** R2 FOR 3 left this UNVERIFIED. The flag came in with the same patch as `status.renames`: commit e8b2dc2, "add status config and command line options for rename detection". Its message says: "Add --no-renames command line option to status that enables overriding the config setting from the command line". The diff adds `OPT_BOOL(0, "no-renames", ...)` to builtin/commit.c [https://googlers.googlesource.com/jrn/git/+/e8b2dc2c2a8415bfd180ecf5cc237a54e69ac2e9%5E%21/builtin/commit.c]. The 2.18 release notes describe that patch's `status.renames` [https://www.kernel.org/pub/software/scm/git/docs/RelNotes/2.18.0.adoc], so the flag should exist from 2.18.0 on. That is an inference: the commit page does not name a version. Either way, step 1 pastes `git --version`, and an older git fails closed (C2, c10).
2. **Pathspec and the current directory.** gitglossary: "See the documentation of each command for whether paths are relative to the current directory or toplevel", and only the `top` magic "makes the pattern match from the root of the working tree, even when you are running the command from inside a subdirectory" [https://git-scm.com/docs/gitglossary]. So `.` in LIST means "this directory", and the count from a subdirectory would leave out paths elsewhere. Porcelain output paths are always root-relative (01 F12), so the listing gives no sign of this. Fix: C3 ("from the repo root"). The test runs with `cwd=repo`, the repo root.
3. **Exclude-only behaviour.** "After a path matches any non-exclude pathspec, it will be run through all exclude pathspecs ... If it matches, the path is ignored" [https://git-scm.com/docs/gitglossary]. LIST has the non-exclude `.`, so `':!work'` and `':!logs'` filter each listed path on its own. With `--no-renames` each side of a rename is its own path, which is the reason c5 predicts `A  a/W` (1). The pin for this filter is C1.
4. Checked, not adopted. `git status` may take an optional index lock (`--no-optional-locks` / `GIT_OPTIONAL_LOCKS=0` exist), but the docs present this as an optional refresh, not a failure path. Path quoting (core.quotePath) keeps one entry per line in the newline form (01 F8/F13). Neither changes the count, so neither goes in the sentence.

## Files to create/change
2 files. Nothing in scripts/, ccbot/, config/, templates/ or logs/ changes.

1. `.claude/agents/i2-builder.md`, step 4 only. Find the passage by text: it runs from "Take every file count from a command, never by hand (012): new = " through "(`M `, `A `, `MM`, `AM`) (item 118)." Assert that it occurs exactly once, then replace it with the sentence below. Every pipe is a plain `|`; the `\|` in 03's table cells is a markdown escape and must not be copied. No other text in the file changes (122's step-3 sentence, if present, stays).

   > Take every file count from a command, never by hand (012). Every round, from the repo root, paste `git status --porcelain --no-renames -uall -- . ':!work' ':!logs'; echo "git exit $?"` in 05: it must print `git exit 0`, else the count is not computed and you stop (a failed git prints no line, so `grep -c` prints 0, and after a pipeline `$?` is grep's, not git's). Then paste `git status --porcelain --no-renames -uall -- . ':!work' ':!logs' | grep -c .` with the number it prints; `<n>` in the log line is that number. It counts one per listed path: a new, edited, deleted or type-changed file counts 1, and a renamed file counts 1 for each of its old and new paths outside work/ and logs/, whether made with `mv` or `git mv` (`--no-renames` keeps the count the same under any rename config) (item 123). A round that changes no file outside work/ and logs/ logs `0 files changed`, never the plan's or an earlier round's count; its listing must show no path (item 118). The commands count the whole checkout: name in 05 any listed path this round did not make; the log field is still the number as printed (item 118).

   (The quote marker `> ` is not part of the text.)

2. `tests/test_pipeline_check.py`:
   - **Helper.** Add `_git_env()`, which returns the dict `_git` builds today (`{**os.environ, GIT_AUTHOR_NAME..., GIT_CONFIG_GLOBAL: os.devnull, GIT_CONFIG_NOSYSTEM: "1"}`). `_git` calls it, and does nothing else differently.
   - **Constants.** Put these next to `test_zero_count_rule_texts`, with plain pipes:
     - `LIST_CMD_123 = "git status --porcelain --no-renames -uall -- . ':!work' ':!logs'"`
     - `COUNT_CMD_123 = LIST_CMD_123 + " | grep -c ."`
     - `RENAME_PHRASE_123 = "a renamed file counts 1 for each of its old and new paths outside work/ and logs/"`
   - **`test_zero_count_rule_texts`.** The existing 118 asserts stay unchanged. Add one `assert` per line, on the i2 text:
     - P1 `LIST_CMD_123 + '; echo "git exit $?"' in text`
     - P2 `text.count(COUNT_CMD_123) == 1`
     - P3 `RENAME_PHRASE_123 in text`
     - P4 `"(item 123)" in text`
     - P5 `"grep -c '^??'" not in text`
     - P6 `"grep -c '^ M'" not in text`

     The docstring adds "Item 123: one all-entries count with --no-renames; old prefix greps gone."
   - **New `test_count_command_counts_deletes_and_renames(tmp_path, case, want)`**, `@NO_GIT`, parametrized `case, want` with `ids=` = the case names:

     | id | want |
     |---|---|
     | rm-edit | 2 |
     | git-rm-edit | 2 |
     | mv-edit | 3 |
     | git-mv-edit | 3 |
     | git-mv-copies-config | 3 |
     | git-mv-from-work | 1 |
     | edit-work-logs-only | 0 |

     Body:
     1. B0: assert `text.count(COUNT_CMD_123) == 1` on i2-builder.md.
     2. Set up the repo: `_git(repo, "init", "-q")`; write `a/A` "A\n", `a/B` "B\n", `work/W` "W\n", `logs/L` "L\n"; `_git add -A`; `_git commit -q -m base`.
     3. Apply the case:
        - rm-edit: `Path.unlink` on a/A, then edit B (`write_text("B\nedited\n")`).
        - git-rm-edit: `_git rm -q a/A`, then edit B.
        - mv-edit: `Path.rename` a/A to a/C, then edit B.
        - git-mv-edit: `_git mv a/A a/C`, then edit B.
        - git-mv-copies-config: `_git config status.renames copies`, then `_git config diff.renames copies`, then as git-mv-edit.
        - git-mv-from-work: `_git mv work/W a/W`.
        - edit-work-logs-only: append a line to work/W and to logs/L.
     4. B1: `r = subprocess.run(LIST_CMD_123, shell=True, cwd=repo, env=_git_env(), capture_output=True, text=True)`; assert `r.returncode == 0, r.stderr`.
     5. B2: run COUNT_CMD_123 the same way; assert `c.stdout == f"{want}\n", (r.stdout, c.stdout)`. Do not assert COUNT's returncode, because grep exits 1 on a count of 0.
   - **New `test_count_command_fails_closed(tmp_path, case)`**, `@NO_GIT`, ids `no-git` and `unknown-option`. This is the absent-case test (C2).
     - `no-git`: env = `_git_env()` with `PATH` set to an empty dir under `tmp_path`. Run LIST_CMD_123 with `shell=True` (subprocess calls `/bin/sh` by absolute path) and assert `returncode != 0`.
     - `unknown-option`: in a committed temp repo as above, run `LIST_CMD_123.replace("--no-renames", "--no-such-option")` and assert `returncode != 0`. Then run the same string + `" | grep -c ."` and assert `stdout == "0\n"`. This pins the reason the exit must be pasted: COUNT alone reads 0 when git fails.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117).

I2's steps, in order. 03's map steps 0-6 hold, with these additions:
- **S0 Pre-check (03 step 0).** Run LIST on the repo before any edit. If it lists either of the two target files changed by another item (120/121/122 uncommitted), stop and write back to I1, because builds run one at a time. Then grep the step-0 pins (I1 re-read them: L809 `(item 076)`, L2438 `(item 071)`, L3920 `(item 082)`, L5244 (090), L5672 DETACH_PHRASE, L5678 SCRATCH_DIR_SENTENCE, test_commit_step.py L271 POINTER). All lie outside the replaced passage: L21 holds only the count text, and the pinned phrases are on L19, L20 and L25. Paste the hits in 05.
- **S1 Measurement (03 step 1, gate).** Use I2's own mkdtemp dir, prefix `i2-123-r<round>-`, and run every git command with `_git_env()`'s values. Run cases c1-c10 as in 03, plus:
  - c11: append to work/W and logs/L. Predicted (i) no path, `git exit 0`; (ii) 0.

  For every case, paste (i), (ii) and (iii). The gate is 10 of 10 matches on c1-c9 and c11, plus c4 (iii) containing an `R` line; c10 must show exit ≠ 0 and `0`. Any mismatch: stop before S2 and write the measured lines back to I1. Record c5 (iii)'s line count as k5, which M3 needs.
- **S2/S3/S4.** Files 1 and 2 above.
- **S5 Mutants** run in a scratch worktree with the item-107 guard (paste the `True <pyc dir>` line). For each mutant, assert the replaced text occurs the stated number of times, run `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py`, then restore with `git checkout HEAD -- <file>` in the worktree. "rt" = `test_zero_count_rule_texts`. "B" = the 7 behaviour ids.

  | M | Edit | Expected failures |
  |---|---|---|
  | M1 | delete the 2 occurrences of ` --no-renames` (leading space) in i2-builder.md | rt (P1, P2) + 7 B (B0) = **8** |
  | M2 | append "new = `git status --porcelain -uall -- . ':!work' ':!logs' \| grep -c '^??'`" to step 4 (plain pipe in the file) | rt (P5) = **1** |
  | M3 | delete ` --no-renames` from the COUNT occurrence in the text and from COUNT_CMD_123, which becomes its own literal | `[git-mv-edit]`, `[git-mv-copies-config]`, plus `[git-mv-from-work]` iff k5 ≠ 1 = **2 + (k5 ≠ 1)**; I2 writes the number from S1 before running |
  | M4 | `grep -c .` → `grep -c '^ M'` in the COUNT occurrence and in COUNT_CMD_123 | rt (P6) + 6 B (all but `[edit-work-logs-only]`, 0 = 0) = **7** |
  | M5 | `; echo "git exit $?"` → `; echo "exit $?"` in the text | rt (P1) = **1** (118's "git exit 0" pin still matches "it must print `git exit 0`") |
  | M7 | in the text, "old and new paths outside" → "paths outside" | rt (P3) = **1** |
  | M8 | delete "(item 123)" (1 occurrence) in the text | rt (P4) = **1** |
  | M9 | delete ` ':!logs'` from both occurrences in the text and from LIST_CMD_123 | `[edit-work-logs-only]` (` M logs/L` → 1 ≠ 0) = **1** |
- **S6 Measure and record.**
  - Paste the full suite before and after (summary lines). The collected-id delta is **+9**: 7 + 2 new ids, and the edited rt is +0.
  - `-rs` must show 0 skips for the 9 new ids.
  - Run `python3.11 -m py_compile tests/test_pipeline_check.py` where available.
  - Run `python3 scripts/check_pipeline.py`: exit 0, or only the item-071 exception.
  - I2's own count uses the new LIST/COUNT. Expected `2` (` M .claude/agents/i2-builder.md`, ` M tests/test_pipeline_check.py`), plus any foreign path, each one named.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 0 pre-read, 7 pins outside passage | Tests and checks S0 (adds the LIST foreign-path stop, C6) |
| Step 1 measurement c1-c10, gate | S1, plus c11 (C1) and k5 recorded for M3 |
| Step 2 agent sentence | Files 1 (with C3 wording, plain pipes) |
| Step 2 "05 contains no `grep -c '^??'`" | DROPPED: 05's mutant table quotes M2's text; the negative pin is on i2-builder.md (P5, P6), C4 |
| Step 3 text pins + negative pins, docstring | Files 2 `test_zero_count_rule_texts` P1-P6 |
| Step 4 behaviour test, 5 ids | Files 2 `test_count_command_counts_deletes_and_renames`, 7 ids (C1) |
| Step 4 "I1 may move ENV into one helper" | Files 2 `_git_env()` |
| Step 5 mutants M1-M4 | S5 M1-M4 (sets recomputed for 7 ids), plus M5, M7, M8, M9 |
| Step 6 measure and record | S6 (delta +9, not +5) |
| Missing: git binary absent | `test_count_command_fails_closed[no-git]`; S1 stop |
| Missing: `--no-renames` unknown | `test_count_command_fails_closed[unknown-option]`; S1 c10 |
| Missing: exit status not pasted / ≠ 0 | Files 1 sentence; P1 pins it; `[unknown-option]` shows the false 0 |
| Missing: step 1 shapes differ | S1 gate → write back to I1 |
| Missing: foreign paths | Files 1 sentence ("name in 05 ..."); S0, S6 |
| Missing: grep absent | B2 fails closed (stdout ≠ "<n>\n"); S1 stop |
| Missing: collected delta, timings | S6 |
| Missing: screen tickers | DROPPED: n/a, no ticker screen in this item |
| Self-check rows 1-11 | Self-check of this plan below (rows recomputed for C1) |

## Guardrail tests
- Feasibility, pathspec exclusion `outside work/ and logs/`: c5 predicts 1 and c11 predicts 0 (both dated 2026-11-28, measured in S1) → `[git-mv-from-work]` (1), `[edit-work-logs-only]` (0); M9 kills.
- Feasibility, XY shapes counted: c1-c4 and c9 predict 2, 2, 3, 3, 3 → `[rm-edit]`, `[git-rm-edit]`, `[mv-edit]`, `[git-mv-edit]`, `[git-mv-copies-config]`; M1, M3, M4 kill.
- Feasibility, no-change round → `0 files changed`: c7 (0) and c11 (0) are measured in S1 and pinned by `[edit-work-logs-only]`. 118's text pin stays.
- Missing inputs, git binary → `test_count_command_fails_closed[no-git]`.
- Missing inputs, git rejects an option (old git without `--no-renames`) → `test_count_command_fails_closed[unknown-option]` (exit ≠ 0, COUNT alone `0`).
- Compound checks: `test_zero_count_rule_texts`, new asserts P1-P6, are 6 separate statements, each with its own mutant:
  - P1 → M5 (also M1)
  - P2 → M1
  - P3 → M7
  - P4 → M8
  - P5 → M2
  - P6 → M4. Under M4 the other five pass, because COUNT_CMD_123 is mutated with the text.

  The 118 assert (3 conjuncts) is unchanged and out of scope.
- Compound checks: behaviour test B0/B1/B2.
  - B0 → M1.
  - B2 → M3, M4, M9.
  - B1 (LIST exit 0) is equivalent: no text mutation can make LIST fail without also failing B0. It guards the environment, and its failure shape is shown by c10 and by `[unknown-option]`.
- Compound checks: `test_count_command_fails_closed` is equivalent. It tests sh/git behaviour with no repo code path to mutate; S1 c10 measures the same shape.

## Expected result
- i2-builder.md step 4 holds the one sentence above. The old `^??` / `^ M` commands are gone, and the 118 phrases are present word for word.
- `test_zero_count_rule_texts` passes. 7 + 2 new ids pass, with 0 skips on a machine with git.
- The full suite rises by exactly 9 collected ids, with no new failure.
- Mutants: M1 8, M2 1, M3 2 + (k5 ≠ 1), M4 7, M5 1, M7 1, M8 1, M9 1, each set as traced. 8 of 8 killed.
- The P-1 case (delete + edit) now counts 2, not 1, by command (`[rm-edit]`).
- 123's I2 logs `2 files changed | tests <summary>` unless foreign paths are listed, and if they are, each is named.
- The person approves the step-4 sentence in PR review (RULE_PATH).

### Self-check (against the Files 1 definition: one per listed path; a rename = 1 per side outside work/ and logs/)
| Case | Lines predicted (`--no-renames`) | COUNT | Old rule (?? + ` M`) |
|---|---|---|---|
| rm-edit | ` D a/A`, ` M a/B` | 2 | 0 + 1 = 1 |
| git-rm-edit | `D  a/A`, ` M a/B` | 2 | 1 |
| mv-edit | ` D a/A`, `?? a/C`, ` M a/B` | 3 | 2 |
| git-mv-edit / copies | `D  a/A`, `A  a/C`, ` M a/B` | 3 | 1 |
| git-mv-from-work | `A  a/W` (work/W excluded) | 1 | 0 |
| edit-work-logs-only | none (both excluded) | 0 | 0 |

M4 check: '^ M' counts are 1, 1, 1, 1, 1, 0 and 0 against wants 2, 2, 3, 3, 3, 1 and 0, so 6 ids fail and `[edit-work-logs-only]` passes. Add rt and the total is 7. M1 total: 1 + 7 = 8. Delta: 7 + 2 = 9. Files planned: 2.

Log fields: FIT WITH CHANGES | 2 files planned
