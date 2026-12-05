# 04 Build plan - 128
Fit verdict: FIT WITH CHANGES

Fit check. This item changes agent text and tests only: `.claude/agents/i2-builder.md` step 4 and `tests/test_pipeline_check.py`. It does not touch ccbot/, config/, scripts/, templates/, the strategy, the screen, orders or the broker, so the ~$3k account and the 001 rules are not affected. Nothing built conflicts with it. I read the working tree on daily-fixes/2026-11-29 on 2026-11-29. i2-builder.md L21 has both commands with `-- . ':!work' ':!logs'` and the clause "Every round, from the repo root, paste". "from the repo root" appears twice in the file (L21, L25). tests/test_pipeline_check.py has `LIST_CMD_123` (L3475), `COUNT_CMD_123` (L3476), `test_zero_count_rule_texts` (L3480), `_count_repo` (L3496), `test_count_command_counts_deletes_and_renames` (L3512-L3552) and `test_count_command_fails_closed` (L3555-L3574). Outside work/ and logs/, `:!work` appears only at i2 L21 and tests L3475 (Grep). `GIT_LITERAL_PATHSPECS` appears only in check_pipeline.py L1930 (`_PATHSPEC_ENV`, item 121) and tests L7407. Item 121 refuses those variables in check_pipeline, and this plan unsets the one that switches magic off, so the two agree.

RULE_PATH: the new step-4 sentence is agent text. The person approves it in PR review, and the PR body quotes the old and new step-4 line (map step 5). No 001 rule the person follows (slack, tolerance, cap) changes, so no 001 text update or request is needed.

Changes to 03 (why the verdict is FIT WITH CHANGES and not FIT):
- C1. 03 step 3 says that at the base constant the 3 new ids fail `[from-subdir]` and `[from-work-dir]`, "(P2-shape, 0 ≠ 2)". That is incomplete. From `work/`, the old command `-- . ':!work' ':!logs'` selects work/ (`.`), and `:!work` there means work/work, so work/W is not excluded: predicted 1, not 0. `[literal-pathspecs-env]` also fails at the base: 03's own P7 predicts 4. So the expected base probe is **all 3 new ids fail** (predicted 0, 1, 4). I2 records the measured counts, and the kill rule stays "the id fails".
- C2. Mutant m4 ("drop `env -u GIT_LITERAL_PATHSPECS `") must edit only the two command occurrences in the i2 text, matched by the string `env -u GIT_LITERAL_PATHSPECS git status`, plus `LIST_CMD_123`. It must not edit the new explanatory sentence, which also contains `` `env -u GIT_LITERAL_PATHSPECS` ``. Otherwise the mutant also breaks the 128 text pin, and the kill would be credited to the wrong test.
- C3. The 3 new ids share one code path with the 7 old ones. `cwd` and `env` become per-case locals that default to `repo` and `_git_env()`, so each of the 7 old ids still runs exactly as before (map step 3 "existing 7 ids keep cwd=repo, _git_env()").

## Extra research (with sources)
1. `env -u` is not POSIX. The POSIX synopsis is `env [-i] [name=value]... [utility [argument...]]`, with no `-u` (https://pubs.opengroup.org/onlinepubs/9799919799/utilities/env.html). GNU coreutils has `-u, --unset=NAME`: "remove variable from the environment". Its exit status is 125 if env itself fails and 127 if the command cannot be found (https://man7.org/linux/man-pages/man1/env.1.html). The repo runs on Linux with GNU env, so the prefix works here. On an env without `-u`, it exits 125 (usage error), the pasted `git exit` is ≠ 0, and I2 stops. That matches 03 Missing inputs row 2, so this fails closed and needs no new test.
2. Mixed global pathspec variables. git's `get_global_magic` dies with "global 'literal' pathspec setting is incompatible with all other global pathspec settings" and "global 'glob' and 'noglob' pathspec settings are incompatible" (https://code.googlesource.com/git/+/HEAD/pathspec.c). So if a caller sets `GIT_LITERAL_PATHSPECS=1` together with `GIT_GLOB_PATHSPECS=1`, the old command dies (exit ≠ 0, fails closed). With `env -u`, only glob is left, and glob changes wildcard matching only, so the count is still right. If glob and noglob are both set, git exits ≠ 0 either way, and that fails closed. This is info only and adds no test (03 Missing inputs row 4 already scopes glob/noglob/icase out).
3. `GIT_ICASE_PATHSPECS` would also make `:!/work` exclude a top-level `Work/` or `WORK/`. The repo has no such folder (Glob of top-level folders shows only lower-case `work/` and `logs/`), so this is info only.

## Files to create/change
1. `.claude/agents/i2-builder.md`, step 4. Find the step by text (the line starting `4. Write \`work/<ID>/05-build-report.md\``), never by line number, because 122/124/125/127/130 may move lines.
   - Replace "Every round, from the repo root, paste" with "Every round, paste".
   - In both commands, replace `git status --porcelain --no-renames -uall -- . ':!work' ':!logs'` with `env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'`. One command is the listing followed by `; echo "git exit $?"`. The other is the count followed by ` | grep -c .`.
   - Right after the sentence ending "(item 123).", add: "The `/` after each `:` (top magic) makes both commands select the same paths from any folder in the checkout, and `env -u GIT_LITERAL_PATHSPECS` keeps that magic on (item 128)."
   - Leave L25 ("run from the repo root") and every other "from the repo root" in the repo untouched.
2. `tests/test_pipeline_check.py`. Edit only these blocks, found by text:
   - (a) `LIST_CMD_123 = ...`: the value becomes `"env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'"`. `COUNT_CMD_123` follows unchanged.
   - (b) `test_zero_count_rule_texts`: add `assert "from any folder in the checkout" in text and "(item 128)" in text`, `assert "-- . ':!work' ':!logs'" not in text` and `assert "Every round, from the repo root, paste" not in text`. Add "Item 128" to the docstring.
   - (c) `test_count_command_counts_deletes_and_renames`: add 3 parametrize entries and ids, `("from-subdir", 2)`, `("from-work-dir", 2)` and `("literal-pathspecs-env", 2)`. For each, the case body does `(repo/"a"/"A").unlink()`, `edit_b()`, and appends "more\n" to work/W and logs/L. `cwd = repo` and `env = _git_env()` are set before the if-chain. `from-subdir` does `(repo/"c").mkdir()` and sets `cwd = repo/"c"`. `from-work-dir` sets `cwd = repo/"work"`. `literal-pathspecs-env` sets `env = {**_git_env(), "GIT_LITERAL_PATHSPECS": "1"}`. The two `subprocess.run` calls use `cwd=cwd, env=env`. The docstring names item 128 and the 05 S1 rows that measured each shape.
   - `test_count_command_fails_closed` is not changed. Its `.replace("--no-renames", ...)` still matches the new string. Under the empty PATH of `[no-git]`, the shell cannot find `env` and exits 127.

Do not plan or make edits for other items (124, 125, 127, 130). If one of them has changed these blocks by build time, I2 applies the edits above to the text as found and names the difference in 05.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

T1 (gate, 03 step 1). In a scratch worktree at the build base, with the item-107 env line pasted, build the `_count_repo` shape by hand and record P1, P1b, P1c and P2-P8, plus the 7 root shapes under NEW, in the 05 "S1" table (command, cwd, env, listing, `git exit`, count, prediction, match). P1, P1b, P1c, P8 and the 7 root shapes (2,2,3,3,3,1,0) must match. If one differs, I2 stops and writes back to I1. Also record the old command from `work/` (C1, predicted 1).

T2 (text, 03 step 2). `grep -cF`, base vs head, on i2-builder.md:
- `-- . ':!work' ':!logs'` → 0 at head;
- "Every round, from the repo root, paste" → 0 at head;
- "from the repo root" → base 2, head 1;
- NEW + `; echo "git exit $?"` → 1;
- NEW + ` | grep -c .` → 1;
- "(item 128)" → 1.

T3 (tests, 03 step 3). Run `python3 -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py -k "zero_count or count_command"` at head. Expected: BASE + 3 passed, 0 skipped. BASE is re-taken at the build base (11 today = 1 `test_log_plan_only_round_zero_counts` + 1 `test_zero_count_rule_texts` + 7 + 2 `fails_closed`). Base probe: a scratch copy where text and constant are both at the base form, with the 3 new ids added. All 3 new ids fail (C1). Record the measured counts.

T4 (mutants, 03 step 4). These run in a scratch worktree with `PYTHONDONTWRITEBYTECODE=1` plus a fresh `PYTHONPYCACHEPREFIX`, with the env line pasted (RI-015). There is a BASE row that exits 0 with the same collected ids as every row, and kills count only for ids that pass in BASE (RI-016). Copy the runner's `ROWS <n>` onto `Mutant rows:` (item 122). Kill sets are in Guardrail tests below.

T5 (03 step 5). Run the full suite before and after (collected delta +3; the pytest summary line is pasted). Run `python3.11 -m py_compile tests/test_pipeline_check.py`. This round's step-4 count uses the NEW commands: expected 2 (` M .claude/agents/i2-builder.md`, ` M tests/test_pipeline_check.py`), plus any path from another item, each named and never subtracted (RI-009). The PR body quotes the old and new step-4 line (from `git show <base>:.claude/agents/i2-builder.md`) and says what changes for I2. 122-related `I3 FAIL:` lines are the item-071 exception.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map 1: measure P1-P8 and the 7 root shapes before any edit (gate) | T1; extended by C1 (old command from `work/`) |
| Map 2: drop "from the repo root, " from the L21 sentence only | Files 1, bullet 1; T2 |
| Map 2: NEW command in both step-4 commands | Files 1, bullet 2; T2 |
| Map 2: add the "(item 128)" explanatory sentence | Files 1, bullet 3; T2; pinned by Files 2(b) |
| Map 2: leave L25 and other "from the repo root" untouched | Files 1, bullet 4; T2 (base 2, head 1) |
| Map 3(a): `LIST_CMD_123` = NEW | Files 2(a) |
| Map 3(b): 3 new asserts in `test_zero_count_rule_texts` | Files 2(b) |
| Map 3(c): `[from-subdir]`, `[from-work-dir]`, `[literal-pathspecs-env]`, want 2, with work/logs edits | Files 2(c), C3; T3 |
| Map 3: the 7 existing ids keep cwd, env and want | Files 2(c) (defaults), C3; T1 root shapes |
| Map 3: base-constant run of the new ids is recorded | T3 base probe, corrected by C1 (all 3 fail) |
| Map 4: mutants m1-m7, BASE row, ROWS copy | T4; Guardrail tests; m4 scope per C2 |
| Map 5: full suite delta +3, py_compile, own count, PR body quote | T5 |
| Missing inputs: git binary absent | unchanged `[no-git]` (env 127 under empty PATH); T3 asserts 0 skips |
| Missing inputs: env without `-u` | fails closed (exit 125, Extra research 1); stop rule in i2 step 4 unchanged; no test: DROPPED as a test, because the only env on the build host has `-u`, and faking an env without it would test the shell, not the rule |
| Missing inputs: git without top/exclude magic | DROPPED as a test: repo git 2.43.0 only; `parse_short_magic` dies, fails closed (03 row 81) |
| Missing inputs: `GIT_LITERAL_PATHSPECS` set | `[literal-pathspecs-env]` |
| Missing inputs: cwd = other folder in checkout | `[from-subdir]`, `[from-work-dir]` |
| Missing inputs: cwd outside checkout | existing "must print `git exit 0`" clause; no new test (03 says covered) |
| Missing inputs: git exit not pasted / ≠ 0 | unchanged 123 rule |
| Missing inputs: step-1 value differs | T1 stop rule |
| Missing inputs: ticker screen | n/a (no screen input) |
| Self-check 1-3 (wants = 2) | Files 2(c); T1 P1b, P1c, P8 |
| Self-check 4 (edit work/ and logs/ in subfolder ids) | Files 2(c) case body |
| Self-check 5 (use `c/` and `work/`, never `a/`) | Files 2(c) |
| Self-check 6 (kill sets) | Guardrail tests, mutant ids |
| Self-check 7 (14 collected) | T3 (BASE re-taken + 3) |
| Self-check 8 (own count 2) | T5 |
| Self-check 9-13 (clause-to-fixture map) | Files 2(b), 2(c); unchanged `fails_closed` ids |

## Guardrail tests
- Feasibility: path filter `-- ':/' ':!/work' ':!/logs'` → 2 of 4 changed paths listed (a/A, a/B; work/W, logs/L excluded) from `c/` and from the root, git 2.43.0, A1 2026-11-29 (logs/audit/2026-11-29-123.md L83-L84). Pinned by `test_count_command_counts_deletes_and_renames[from-subdir]` (2), `[from-work-dir]` (2) and `[literal-pathspecs-env]` (2). T1 re-measures each before it is asserted.
- Missing inputs: `GIT_LITERAL_PATHSPECS` set → `[literal-pathspecs-env]`; cwd not the root → `[from-subdir]`, `[from-work-dir]`; no git / no env on PATH → existing `test_count_command_fails_closed[no-git]`; git rejects an option → existing `[unknown-option]`.
- Compound checks: the NEW command, i2-builder.md step 4 and tests `LIST_CMD_123`. It has 4 conjuncts that matter, each with one mutant:
  - `:/` top → m1 (fails `[from-subdir]`, `[from-work-dir]`: count assert);
  - `/` in `:!/work` → m2 (same 2 ids);
  - `/` in `:!/logs` → m3 (same 2 ids);
  - `env -u` prefix → m4, with the C2 scope (fails `[literal-pathspecs-env]`: count assert).
  
  Text rule: m5 restores the pre-128 line in the text only. It fails `test_zero_count_rule_texts` and all 10 `counts_deletes_and_renames` ids (`text.count(COUNT_CMD_123) == 1`). m7 puts "from the repo root, " back. It fails `test_zero_count_rule_texts` (negative pin). m6 (`':/'`→`':'`) is measured. If it survives, it is recorded as EQUIVALENT with the P5 result (glossary: bare `:` = no pathspec).
- Info rows: P2-P7 and the C1 old-from-`work/` count are recorded in 05 S1 only. A measured result that contradicts 03 text word for word (Self-check rows 1-3, the docstrings) is a Deviation and goes back to R3.
- Guard flags: none (no tuple of override flags is added).
- Mutant ids: m1, m2, m3, m4, m5, m6, m7.

## Expected result
- i2-builder.md step 4: both commands start with `env -u GIT_LITERAL_PATHSPECS` and use `':/' ':!/work' ':!/logs'`, the clause "from the repo root, " is gone from that sentence, and a new "(item 128)" sentence explains why.
- `tests/test_pipeline_check.py`: the targeted run passes BASE + 3 (14 today), with 0 skips. The full suite gains 3 collected ids and passes, apart from the named item-071 exceptions.
- At the base form, all 3 new ids fail (C1).
- m1-m5 and m7 each fail their traced ids. m6 is recorded.
- An I2 round run from any folder in the checkout, or with `GIT_LITERAL_PATHSPECS` exported, gets the same count as from the root.

Recurring issues checked (item 013):
- RI-001 (ESCALATED): the filter count is dated and non-zero (A1 2026-11-29, 2 of 4). Every new want rests on T1 measurements.
- RI-014 (OPEN): no history or clone-depth path; the fixtures use their own `git init` repo.
- RI-016 (OPEN): T4 BASE row with equal collected ids; kills count only for ids that pass in BASE.
- GUARDED entries also checked:
  - RI-002: the false 0 with exit 0 is closed by 3 ids; env/git failures exit ≠ 0 (Extra research 1, 2).
  - RI-004/005: wants re-derived (4 − 2 = 2).
  - RI-006: mutant count only from ROWS.
  - RI-007: FULL scope, all of I1-I3 run.
  - RI-008: py_compile on 3.11.
  - RI-009: foreign paths are named in 05, never subtracted; edits are found by text.
  - RI-010: the clause is pinned by behaviour plus a negative text pin.
  - RI-012: the pins use the exact L21 phrase, not bare "from the repo root".
  - RI-015: env line pasted for mutants.
- Not applicable: RI-003, RI-011, RI-013.

Log fields: FIT WITH CHANGES | 2 files planned
