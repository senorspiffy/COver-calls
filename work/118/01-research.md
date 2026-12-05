# 01 Research brief - 118
## Question
Item 118 (EFFICIENCY, FULL, opened by A1) covers three follow-ups from 112's audit (logs/audit/2026-11-27-112.md F-1 to F-3, PR #40):
- (a) Wording. Say at the site, in the test file or SITE_ROWS, that the 4 Layer 2 rows (`test_s7_from1_same_output[...]`) fail at the `count == 1` guard whenever the live S7 line changes, and that Layer 2 skips when git is missing.
- (b) Test strength. Add a negative case for `len(pins) == 2` in `test_from_site_census`, so that A1's mutant A6 (`assert pins and len(pins) == 2` -> `assert True`) is killed by a named test.
- (c) Log field. An I2 round that changes no code should log `0 files changed`, not `1 files changed`. This can be a rule, a check, or both.

This brief answers four things:
- what the code and the agent text say today,
- what pytest, Python and git document about the behaviour each part relies on,
- which options are measurable,
- what can and cannot be checked.

It is research only. The design choices are for R3 and I1.

Before starting I read logs/recurring-issues.md. The relevant entries are:
- RI-001 (ESCALATED). Its near miss is 112 r1, where K7's expectation was never computed against the plan's own guard.
- RI-002 (fail closed).
- RI-010 (step text only, nothing checks it).
- RI-012 (substring matching).
- RI-015 (bytecode guard for mutants).

I also read the evidence cited:
- logs/audit/2026-11-27-112.md
- work/112/04-build-plan.md (Round 2) and work/112/05-build-report.md (Round 2)
- the I2 lines in logs/implementation/2026-11-27.md

Line numbers below are from my read of the working tree on branch daily-fixes/2026-11-27, on 2026-11-27. Items 114-117 run in parallel in this checkout, so I1 should re-read them before planning.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### Repo facts (read from files in this checkout, no URL; each one names its file and line)
F1. The S7 gate is `if "I2" in bad and int(item_dir.name) >= TIMED_FROM \`, in scripts/check_pipeline.py L1097. A search for the line-ending text `>= TIMED_FROM \` finds 1 line in that file. [repo: scripts/check_pipeline.py L1097]

F2. `test_s7_from1_same_output` has the following properties [repo: tests/test_pipeline_check.py L6319-L6353]:
- It is `@NO_GIT` and has 4 params: `089-untimed`, `089-malformed`, `090-control`, `089-identity`.
- It reads the live scripts/check_pipeline.py and asserts `src.count(S7_SITE) == 1` (L6335), where `S7_SITE = ">= TIMED_FROM \\\n"` (L6319). Only after that does it build and run the copy.
- Its docstring (L6331-L6332) says nothing about the guard.

F3. `NO_GIT = pytest.mark.skipif(shutil.which("git") is None, reason="git not on PATH")`. [repo: tests/test_pipeline_check.py L71]

F4. The comment block above SITE_ROWS (L6124-L6130) names items 109 and 112 and the alias rule. It does not mention the Layer 2 guard or the NO_GIT skip. SITE_ROWS[6] is the only row with an EQUIVALENT kill (L6146-L6151). [repo: tests/test_pipeline_check.py L6124-L6151]

F5. Measured: under K7 (S7 FROM-1 applied to the live file), all 4 Layer 2 ids fail at :6335 with `assert 0 == 1`. The rest pass (`4 failed, 604 passed`). A1 ran this at f99822b, and 05 r1 ran it at base 7b11624. [repo: logs/audit/2026-11-27-112.md L75; work/112/05-build-report.md L183]

F6. The census check that A6 removes sits inline in `test_from_site_census`:
- `pins = _pins(SITE_ROWS[6][4])`
- `assert pins and len(pins) == 2, SITE_ROWS[6][4]`

No other test calls that check on a different input, so no test can feed it a 1-pin or 3-pin text. [repo: tests/test_pipeline_check.py L6217-L6218]

F7. `_kill_ids()` asserts only that each EQUIVALENT kill has some pin (`assert pins`). It does not check how many. `_pins` returns `m[1].split(", ")`, so a 1-pin text gives a list of 1. A1 measured that with 1 pin left, `_kill_ids` and `test_from_site_census_kill_ids` still pass. [repo: tests/test_pipeline_check.py L6233-L6252; logs/audit/2026-11-27-112.md L84, L90-L91]

F8. A6 survives with `608 passed`. A1 classes it as a test-strength gap, not a live hole: the current text has 2 pins. [repo: logs/audit/2026-11-27-112.md L84, L90-L91]

F9. The I2 log format accepts 0 already.
- `LOG_FORMAT["I2"] = rf"\d+ files? changed \| tests {_STATS}{_TAIL}"` (L573) and `I2_TIMED` (L492) both start with `\d+ files? changed \| tests`.
- So `0 files changed | tests ...` fits.
- A note between "changed" and " | tests" does not fit (fullmatch, L857-L858). This means `0 files changed (no code change) | tests ...` would be refused. [repo: scripts/check_pipeline.py L492, L573, L857-L858]

F10. A ` (<note>)` after the tests stats is allowed by the regex (`_TAIL`, L488; `I2_TIMED`, L492). However, the Suite check compares the whole text after ` | tests ` with 05's `Suite:` line (L1144, L1154). A note there would therefore break Suite equality unless 05's Suite line carries the same note. [repo: scripts/check_pipeline.py L488, L1144, L1154]

F11. No code in scripts/ compares I1's `<n> files planned` with I2's `<n> files changed`. A grep for `planned` in scripts/ finds only the I1 format and hint (L572, L582). [repo: scripts/check_pipeline.py L572, L582]

F12. What i2-builder.md says about the count:
- Step 4 gives two commands: new = `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'` and changed = the same with `'^ M'`.
- The log line is `<n> files changed`.
- It never says that `<n>` is new + changed for this round, and it has no form for a round that changes no code. [repo: .claude/agents/i2-builder.md L21, L25]

F13. What i1-reviewer.md says: 04 ends with `Log fields: <verdict> | <n> files planned`. It has no rule for a plan-only round. [repo: .claude/agents/i1-reviewer.md L18]

F14. Where the wrong count came from:
- 112 04 Round 2 says: "Files planned: 1. That is the round 1 file, unchanged in round 2. The count is kept so that the log fields match round 1's plan."
- 112 05 r2 printed `0` new and `0` changed from the two commands, but logged `1 files changed` "to match the plan's `1 files planned`".

[repo: work/112/04-build-plan.md L192; work/112/05-build-report.md L216-L219]

F15. The I2 lines for 112 are `00:23 | I2 | 112 | 1 files changed | ...` (r1) and `00:45 | I2 | 112 | 1 files changed | tests 1 failed, 1101 passed, 1 skipped in 224.85s (0:03:44)` (r2). [repo: logs/implementation/2026-11-27.md L6, L9]

F16. Precedent: item 100 round 2 changed no code. Its 05 printed `0` and `0` from the same two commands, and its I2 line is `00:20 | I2 | 100 | 0 files changed | tests 1 failed, 985 passed, 1 skipped in 130.31s (0:02:10)`. So `0 files changed` has already passed the format check. Items 100 and 112 used different conventions for the same kind of round. [repo: work/100/05-build-report.md L137-L145; logs/implementation/2026-11-25.md L7]

F17. Existing text-pin tests for i2-builder.md follow one pattern: a short phrase plus `(item NNN)` must be present. Examples are `test_i2_text_defines_tests_field` (L806-L810) and `test_suite_label_in_template_and_i2_text` (L3882-L3889). [repo: tests/test_pipeline_check.py L806-L810, L3882-L3889]

F18. `test_from_site_census` asserts `len(SITE_ROWS) == 17` (L6202). Any new `*_FROM` comparison in scripts/check_pipeline.py needs a new SITE_ROWS row, or the census fails. So a code check for (c) that adds a cutoff would also change the census. A text rule would not. [repo: tests/test_pipeline_check.py L6199-L6204]

F19. No test pins the 608 collected-id count, or 604 (grep of tests/ for `608|604` finds nothing). New test ids from (b) therefore change no existing assertion, only the numbers in 05/06. [repo: tests/]

### External facts
F20. A failing `skipif` condition skips the test, and "the specified reason appear[s] in the summary when using `-rs`." [https://docs.pytest.org/en/stable/how-to/skipping.html]

F21. pytest evaluates skip marks in the `pytest_runtest_setup` hook (`skipped = evaluate_skip_marks(item)` ... `raise skip.Exception(skipped.reason, _use_item_location=True)`). That is setup, not collection, so a `@NO_GIT` test is still a collected id when git is missing. This means the `[089-untimed]` pin still resolves in `test_from_site_census_kill_ids`'s `--collect-only` child, and the test then skips at run time. [https://raw.githubusercontent.com/pytest-dev/pytest/main/src/_pytest/skipping.py]

F22. The pytest skipping page itself says the condition is evaluated "during collection"/import time. This conflicts with F21 on wording. The source (F21) is the stronger evidence, but I did not run a git-less collection, so "pin resolves without git" is UNVERIFIED by measurement. [https://docs.pytest.org/en/stable/how-to/skipping.html]

F23. `pytest.raises()` can be used as a context manager to assert that an exception is raised. If the block does not raise the expected exception, "the check will fail instead". [https://docs.pytest.org/en/stable/how-to/assert.html] [https://docs.pytest.org/en/stable/reference/reference.html]

F24. "The match parameter is matched with the re.search() function". So `pytest.raises(..., match=...)` is a substring-style search, which is the RI-012 pattern. Comparing `str(excinfo.value)` exactly avoids it. [https://docs.pytest.org/en/stable/how-to/assert.html]

F25. "Comments are ignored by the syntax." So a `#` comment added above SITE_ROWS[6] does not reach `ast.parse`, `_from_sites` or `_from_uses_outside_compare`. A docstring is a string constant, and `test_from_names_only_in_compares_catches_alias` already shows that strings are not reported. [https://docs.python.org/3/reference/lexical_analysis.html]

F26. `git status --porcelain` "Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git". In it, `??` marks untracked paths and ` M` marks "work tree changed since index". After a round's earlier work is committed, a round with no edit outside work/ and logs/ gives 0 for both of I2's commands. That is what 100 r2 and 112 r2 printed (F14, F16). [https://git-scm.com/docs/git-status]

F27. The I2 count commands read the whole working tree outside work/ and logs/. They do not limit the count to one item. When items run in parallel in one checkout (as 114-117 do now), another item's uncommitted file would be counted as well. This is my inference from the command text and F26, not a measured case: UNVERIFIED. [https://git-scm.com/docs/git-status]

## Numbers used (show the math)
- SITE_ROWS: 17 rows x 2 kills = 34 kill strings. 1 of them is EQUIVALENT, and it has 2 pins. The total is 34 - 1 + 2 = 35 ids (31 unique). (A1 measured `35 31 []`, logs/audit/2026-11-27-112.md L45-L46.)
- K7 (live S7 FROM-1): 608 collected - 4 Layer 2 failures at :6335 = 604 passed. Both A1 and 05 r1 measured this (F5).
- Layer 1 rows: 3 items x 4 shapes + 1 control = 13. Layer 2 rows: 4. Without git, only the 13 Layer 1 rows run as S7 evidence, and the 4 Layer 2 rows show as skips under `-rs` (F3, F20, F21). The skip count in a git-less run (4 from Layer 2, plus every other `@NO_GIT` test) was not measured: UNVERIFIED.
- `src.count(S7_SITE)` is 1 today (F1). The guard fails when it is 0 (K7 or any reformat of that line, measured for K7) or 2 or more (another identical line). It passes when the line keeps that exact text but the gate's second line (L1098) changes. In that case the copy compare runs, and that compare is the behaviour pin. This follows from the assert as written (F2). Only the 0 case was measured.
- (b) Pin counts that a negative test should cover: 0 (no pin: `_pins` returns None, which `test_from_site_census_unresolved_kinds` L6289 already covers), 1 (A6 kill), 3 (kills a weakened `>= 2`), and 2 (positive, the real row).
- (c) Two items, two conventions: 100 r2 printed 0+0 and logged 0, while 112 r2 printed 0+0 and logged 1 (F14, F16).

## Fit for a ~$3k account
This is test and process tooling only. There is no strategy, order, broker, ticker or cash effect, and no screen (step 3a does not apply). The cost is one or two more fast tests (pure Python, no child process) and a sentence in the agent text.

## Options found (for R3/I1 to choose; R1 does not choose)
(a) Wording, test file only. Nothing in scripts/check_pipeline.py changes, so the S7 text and its count stay 1.
- Option a1: extend the `test_s7_from1_same_output` docstring and add a `#` comment above SITE_ROWS[6]. Both say:
  - The 4 rows fail at the `src.count(S7_SITE) == 1` guard (L6335) whenever the live S7 line's text changes, including S7 FROM-1 applied to the live file (K7: 4 failed at :6335, 0 behaviour failures). That is the guard, not a kill (112 04 R2-1).
  - Layer 2 is `@NO_GIT`. Without git, its pin is still collected (F21) but skips (`-rs`: "git not on PATH"), and only Layer 1 runs.

  Comments and docstrings do not affect either AST census (F25).
- Option a2: put the sentence in the EQUIVALENT reason text of SITE_ROWS[6][4]. This works: `_pins` uses `.+` for the reason, and the census compares the row with itself. But the string is longer, and it puts prose inside a kill string. a1 keeps the kill string unchanged.
- A text-pin test (pattern from F17) could check that the phrase is present, so the wording cannot be dropped silently (RI-010). This is optional.

(b) A6 negative.
- Option b1: move the EQUIVALENT check out of `test_from_site_census` into a helper. It takes the rows as an argument and asserts that exactly one EQUIVALENT kill exists, at the expected row, with `_pins(...)` giving exactly 2 ids. `test_from_site_census` calls it on SITE_ROWS. A new named test calls it on modified copies of SITE_ROWS: the row with 1 pin, and with 3 pins, each under `pytest.raises(AssertionError)`. Compare the message exactly, not with `match=` (F24, RI-012).
  - Then the A6-equivalent mutant (`len(pins) == 2` -> `True` in the helper) fails the 1-pin case, and `== 2` -> `>= 2` fails the 3-pin case.
  - I3/A1 must restate A6 for the new site, because the literal line A1 mutated (L6218) moves (RI-001: compute the expected failures before FIT).
- Option b2: keep the inline assert and add a test that builds the same check by copy. This duplicates logic, and a mutant of the inline line would still survive, so it does not kill A6.
- Optional (A1 F-2): a child-exit-nonzero case for A5. A1 classed A5 as fail-closed with no live hole (logs/audit/2026-11-27-112.md L86-L89). It is not in this request's "Done looks like".

(c) No-code round.
- Option c1 (rule): in i2-builder.md, define `<n>` as the new count plus the changed count from the two step 4 commands for this round, as printed. A round with no change outside work/ and logs/ logs `0 files changed`, and never repeats an earlier round's or the plan's count. Pin the sentence with `(item 118)` as in F17.
  - A matching sentence in i1-reviewer.md would close the source in F14: a plan-only round gives `0 files planned`.
  - The format already accepts 0 for both (F9, F11; `\d+`), so no regex change is needed. Precedent: 100 r2 (F16).
- Option c2 (check): have check_pipeline compare each I2 round's `<n>` with git. This is not well defined from the repo today:
  - the log line, the 05 and the code may land in different commits (112: code dbefc18, round 2 05 at a1f04b6, A1 L3);
  - the commands count the whole checkout, not one item (F27);
  - a new `*_FROM` cutoff would add a census row (F18).

  I found no source or measurement that makes c2 computable. Treat it as UNVERIFIED feasibility, and R3/I1 should measure it before choosing.
- Not an option: putting a note in the count slot (`0 files changed (no code change, round 2)`). The regex refuses it (F9). Putting the note after the tests stats breaks Suite equality (F10).

## Open questions
1. Should 118 also fix the I1 side (F13/F14, a plan-only round gives `0 files planned`)? The request names only I2, but 112's wrong count started in 04 R2 L192.
2. Should the 112 r2 log line (`1 files changed`) be corrected or annotated? Logs are append-only by `--log`, and R1 does not touch logs/. Precedent and the rule are for A1 and the person.
3. Git-less behaviour (F21/F22) is read from the pytest source, not measured. I3 could confirm it by running the census child with git removed from PATH, using a scratch PATH. It needs to show: the pins resolve, and `-rs` shows 4 `git not on PATH` skips for Layer 2.
4. Items 114-117 run in the same checkout and may edit tests/test_pipeline_check.py or the agent files. I1 should check for overlap before planning, and re-read L6124-L6353 and i2-builder.md L21/L25.
5. F27 (the count includes other items' uncommitted files) is an inference. If R3 wants the c1 rule to say so, it should be measured first.
