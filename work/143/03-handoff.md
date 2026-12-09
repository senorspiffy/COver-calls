# 03 Research hand-off - 143
Status: READY

Scope: FULL (request.md L3). Not RESEARCH ONLY, so no 07 from R3. R3 has no shell (item 072). Every repo claim was re-read with Read/Grep on 2026-12-09. The one web source (git-scm.com gitrevisions) was fetched on 2026-12-09. Scratch dir: /home/claude/scratch/r3-143-r1-0_1811l3 (given by the orchestrator, not used: R3 wrote no scratch file).

Person's OK and deviations. request.md L20 records the person's OK (2026-12-08, decision card "OK 143") for the rule text in request.md L15: "exception covers any check_pipeline line identical at the parent commit; templates ... ask each round to repeat the full mutant table and equivalent lines". **The map below does not depart from that wording in substance.** R2's safer variant (per-entry comparison, S0 commit as base, a carve-out for the item's own in-progress entries, a "review when 122 closes" note) is **not adopted**, because each part either widens or re-bases the approved rule. The reasons are under Decisions. If the person wants R2's variant, that needs a new OK first. The exact sentences in steps 2-4 are new text. R3 reads them as clarifications that stay inside the approved meaning, and lists them here so I1, I3, A1 and the person (PR review, RULE_PATHS) can check that reading:
- K1 "parent commit" = the build commit's first parent (`<build sha>^`, git's definition, 01 C3). This is the literal meaning, not S0.
- K2 "identical" = the whole line, character for character, reason text included. A new or changed line is not covered. This is stricter than R2's per-entry rule and matches the approved "line identical".
- K3 the failing lines are read from the whole check_pipeline output, never from the test's first failed assert (02 AGAINST 1). This tells I2 how to show the rule is met. It does not change the rule.
- K4 the existing item-071 clause (`I3 FAIL:` / `A1 FAIL:` naming items sent back) is kept word for word. "Widen" in request.md L7 adds to that clause and replaces nothing.
- K5 the S0 sentence in run-item.md: at S0, that test's lines are on the commit the build starts from, so they are covered. This is the case the request's evidence names (138 Deviation 1).
- K6 Part B "repeat" = from that round's own `scripts/mutants.py` run, never copied. Items 122 and 124 already make a copied table INCOMPLETE (01 D5), and 133 decided "re-runs" (01 D1). "When the item has a mutant table" only limits the rule to items that have something to repeat.
If I1 or the person reads any of K1-K6 as a change in substance, it needs the person's OK before I2.

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 A1: the 071 exception is only in i2-builder.md L20, with the quoted text | .claude/agents/i2-builder.md L20 | VERIFIED | – |
| 01 A2: run-item.md has 0 matches for `071` | Grep .claude/commands (0 matches) | VERIFIED | – |
| 01 A3: test_agent_texts_name_item_071 pins "not a defect of this build (item 071)" | tests/test_pipeline_check.py L2452-L2459 | VERIFIED | – |
| 01 A4: "item 071" in verification.md L4 is the Verdict/Sent back rule | templates/verification.md L4 | VERIFIED | – |
| 01 A5: the repo test asserts UNTRACKED none, exit 0/STASH, I3 FAIL none, INCOMPLETE none, LOOP LIMIT none | tests/test_pipeline_check.py L230-L260 | VERIFIED | – |
| 01 A6: the S0 stop rule is plan text only (138/03 L203, 138/04 L42); 0 matches in templates/, .claude/ | Grep work/138; Grep templates/, .claude/agents, .claude/commands (0) | VERIFIED | – |
| 01 B1: 138 S0 failed only the repo test; lines I3 FAIL 122, LOOP LIMIT 122, UNTRACKED ab4effa | work/138/05 L91-L98 | VERIFIED | – |
| 01 B2: 138 Deviation 1 quote | work/138/05 L200 | VERIFIED | – |
| 01 B3: 138 I3 "covers only ... not covered" and the suggested wording | work/138/06 L188 (quote), L45 (same point) | VERIFIED | – |
| 01 B4: 138 A1 follow-up 1 wording | logs/audit/2026-12-01-138.md L145-L147, L163-L165 | VERIFIED | – |
| 01 B5: `LOOP LIMIT: 122` counts 3,3,4,3,1,2,2,3,3 in 131-139/05; all dated 2026-11-30 | Grep count work/*/05; Grep `^Date:` work/13[1-9]/request.md | VERIFIED | – |
| 01 B6: 141/05 and 148/05 apply "item 071" to LOOP LIMIT 122 and other lines | work/141/05 L1351-L1357; work/148/05 L3597-L3619 | VERIFIED | – |
| 01 B7: ab4effa cleared (141 `UNTRACKED CHANGE: none`); LOOP LIMIT 122 in 141 and 148; today's HEAD not measured | work/141/05 L1354, L1352; work/148/05 L3599; RI-007 L95 | VERIFIED | – (the map has I2 measure it at S0, step 1) |
| 01 C1: 148 shows `I3 FAIL: 122, 148` | work/148/05 L3597 | VERIFIED | – |
| 01 C2: own transient entries `INCOMPLETE: 138 (...)`, `INCOMPLETE: 148 (...)` | work/138/05 L124; work/148/05 L3600, L3619 | VERIFIED | – |
| 01 C3: `<rev>^` = first parent; a merge has several parents | https://git-scm.com/docs/gitrevisions ("A suffix ^ ... means the first parent"; the illustration shows merge A with parents B and C, "ordered left-to-right") | VERIFIED | – |
| 01 C4: 138 HEAD at start df2bab4, build parent 4a5ff0e | work/138/05 L4 | VERIFIED | – |
| 01 C5: 138 I3 and A1 wording keeps "none naming this item" | work/138/06 L188; logs/audit/2026-12-01-138.md L164 | VERIFIED | – |
| 01 D1: 133 adopted b1 and accepted AGAINST 1 ("I2 re-runs the full table each round") | work/133/03 L66; work/133/04 L84 | VERIFIED | – |
| 01 D2: the template clause was left as a follow-up, with the quoted text | work/133/04 L118; 05 L3594; 06 L3270; 07 L6 | VERIFIED | – |
| 01 D3: conjuncts.py rule h reads only after the last run opener, "must repeat the full mutant table" | scripts/conjuncts.py L53-L57, L429-L436 | VERIFIED | – |
| 01 D4: RUN_HEADING values | scripts/check_pipeline.py L599 | VERIFIED | – |
| 01 D5: marker/table/ROWS and Mutant base/BASE pairing; a copied table without its fence breaks it; 06 never fences 05's lines | scripts/check_pipeline.py L153-L166, L1210-L1235; templates/verification.md L10-L11 | VERIFIED | – |
| 01 D6: 125 r3, 172 rows in 5m4.693s | work/133/03 L52, L66 | VERIFIED | – |
| 01 D7: round lines L10 (05) / L9 (06); mutant lines L12-L15 / L10-L13 | templates/build-report.md; templates/verification.md | VERIFIED | – |
| 01 E1: test_mutant_base_template_lines constraints | tests/test_pipeline_check.py L6465-L6475, L6048, L6278-L6283 | VERIFIED | – (the map also lists the other template pins: L6247-L6259, L3955-L3970) |
| 01 E2: appending to the item-091 round-heading line breaks `count(line) == 1` | tests/test_pipeline_check.py L5412-L5420 | WRONG | `text.count(line)` counts a substring, so text appended after the line (or before it) keeps the count at 1. Only an edit inside the pinned text breaks it. The map does not touch that line anyway (step 4 goes below the item-122 line) |
| 01 E3: RI-017 is OPEN and its test scans templates/*.md | logs/recurring-issues.md L187, L189 | VERIFIED | – |
| 01 F1: RI-010 root cause and guardrails | logs/recurring-issues.md L129-L135 | VERIFIED | – |
| 01 F2: RI-006 / item 122 mutant counts | logs/recurring-issues.md L86-L92 | VERIFIED | – |
| 01 F3: RI-007, UNTRACKED CHANGE | logs/recurring-issues.md L95 | VERIFIED | – |
| 01 F4: RI-018, BASELINE_EXCLUDE (146) | logs/recurring-issues.md L195-L200 | VERIFIED | – |
| 01 Numbers: 9 items 131-139 carry LOOP LIMIT 122 | Grep (row 11) | VERIFIED | – |
| 01 Numbers: 1574 - 1566 = 8 | work/138/05 L96, L119 | VERIFIED | – |
| 01 Numbers: 304.693 / 172 ≈ 1.77 s per row | R3: 304.693 / 172 = 1.7715 | VERIFIED | – |
| 02 past logs: the A1 138/133 follow-ups, efficiency 11-30 L6, person OK 12-08 L21 / request L20 | logs/audit/2026-12-01-138.md L145-L147, L163-L165; logs/audit/2026-12-01-133.md L145-L147; logs/efficiency/2026-11-30.md L6; logs/audit/2026-12-08.md L21; request.md L20 | VERIFIED | – |
| 02 past logs: "Many A1 reports call a non-`I3 FAIL`/`A1 FAIL` state 'item 071'", e.g. 123:29, 126:19, 127:26, 129:22, 090:43-48 | logs/audit/2026-11-29-123.md L28-L29; 2026-11-30-126.md L19; 2026-11-30-127.md L26; 2026-11-30-129.md L22; 2026-11-22-090.md L43-L49 | WRONG | All four of 123/126/127/129 apply item 071 to an `I3 FAIL: 122` line, which is inside the letter. In 090 L48 the "(item 071)" is part of check_pipeline's own INCOMPLETE reason text in an A1 probe. Corrected fact: practice is wider than the letter in 137/05 L208, 138/05 L124 and L200, 141/05 L1357 and 148/05 L3619 (LOOP LIMIT, UNTRACKED and own INCOMPLETE lines). The conclusion "practice already wider" stands on those sources |
| 02 past logs: RI-018 / 146 BASELINE_EXCLUDE; "review when 122 closes" parked | logs/recurring-issues.md L195-L200; logs/efficiency/2026-12-09.md L8-L9 | VERIFIED | – |
| 02 past logs: RI-010 root cause quote | logs/recurring-issues.md L131 | VERIFIED | – |
| 02 past logs: 146 05 r2 kept four superseded `equivalent:` lines | logs/audit/2026-12-06-146.md L161, L191-L192 | VERIFIED | – |
| 02 past logs: no earlier item tried to widen the exception | Grep "071 ... exception/expected/widen" in work/*/02: only 143 and 084 match, and 084 L19 is RULE_EXCEPT for 083, not 071 | VERIFIED | – |
| 02 FOR 1 premises (C1, C3, C4, RI-010, 138 S0 wording) | rows 14, 16, 17, 39; work/138/06 L188 | VERIFIED | – (proposal not adopted: per-entry/S0 base departs from the approved wording; Decisions) |
| 02 FOR 2 premises (pin L2452-L2459, run-item has no 071, 9 builds, 138 L200 quote) | rows 2, 3, 8, 11 | VERIFIED | – |
| 02 FOR 3: option 1 or 2 placement; neither E1 nor E2 pins the item-122 line | tests L6465-L6475, L5412-L5420; also L6255-L6259 pins the verification.md 122 text as a substring | VERIFIED | – (true as stated; the map places a new line below it and leaves the 122 line unchanged) |
| 02 AGAINST 1: assert order L242-L260; fails at L248 while exit is 1 | tests/test_pipeline_check.py L242-L248 (no stash branch) | VERIFIED | – |
| 02 AGAINST 2: cost per row, 125 took 3 rounds, 05/06 run to thousands of lines | work/133/03 L52, L66; 133/05 L3594; 148/05 L3597 | VERIFIED | – |
| 02 AGAINST 3: the approved wording; 122 parked; a widening outlives 122 (reasoning) | request.md L15, L20; logs/efficiency/2026-12-09.md L8 | VERIFIED | – (the review note is not put in the rule text; listed under Limits) |
| 02 Findings by language: N/A, no new external claim | 02 L48-L50; the only outside fact is 01 C3 (row 16) | VERIFIED | – |
**Totals:** 48 rows checked → **46 VERIFIED as-is**, **2 fixed**, **0 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)
Fixed: 01 E2 (append keeps the substring count), 02 past-logs "many A1 reports" (wrong examples; the claim now rests on 137/138/141/148 05s).

## Removed claims
None.

## Implementation map
Decisions (01 open questions 1-6, 02):
- Q1 base: the parent commit is the build commit's first parent (K1). It is not the S0 commit. In 138 they differ (df2bab4 vs 4a5ff0e, 01 C4), so I2 runs check_pipeline at the real parent. R2's "S0 commit" is not adopted because the person approved "parent commit".
- Q2 granularity: whole line (K2). `I3 FAIL: 122, 148` is covered by the kept 071 clause (K4), not by the parent clause, so C1 does not need per-entry matching. A line whose text the build itself changed is not covered. I2 names it and I3 judges it, which is the safety R2 AGAINST 1 asks for.
- Q3 own entries: no carve-out (it would widen the approved rule). This item's own `INCOMPLETE:` entry before its 05 and I2 log line exist is a failing line that is not covered. I2 names it in 05 with the step that clears it, and I3's step 2 check_pipeline run (must not be INCOMPLETE, existing rule) shows it gone. 137, 138, 141 and 148 already did this.
- Q4 placement: i2-builder.md step 3 (append) and run-item.md (new last paragraph), as request.md L15 names. i3-verifier.md and the R3/I1 templates are not changed (not requested). The run-item.md sentence covers plan S0 stop rules.
- Q5 Part B: a new line in each template directly below the item-122 line. Wording K6.
- Q6: I2 pastes S0's check_pipeline lines (step 1), which shows whether `LOOP LIMIT: 122` is still present.
- Shallow clone: no new clause. run-item.md L12 already says to unshallow first and to report the git lines as `not checked`, never `none`. A `not checked` output is not a computed comparison (Missing inputs).

Exact texts. I2 copies each fenced line character for character. Each fence holds exactly one line, and the same strings are the test constants in step 5.

T143_I2. Appended at the end of i2-builder.md L20, after "...not a defect of this build (item 071).", with one space before it, on the same line:
```text
Item 143: the same holds for any other failing line identical at the parent commit, the build commit's first parent (`<build sha>^`): run `python3 scripts/check_pipeline.py` in a detached worktree of that commit and paste its whole output in 05; identical means the whole line, character for character, reason text included, so a new or changed line is not covered. Read the failing lines from the whole check_pipeline output, never from the test's first failed assert. A failing line that is not covered (e.g. this item's own `INCOMPLETE:` entry before its 05 and I2 log line exist) is named in 05 with the step that clears it, and I3's step 2 check_pipeline run shows whether it is gone.
```
T143_RUN. A new last paragraph of .claude/commands/run-item.md (a blank line, then this one line):
```text
Expected repo-state failures (items 071, 143): while another item's state makes `check_pipeline.py` exit 1, `test_repo_pipeline_has_no_skipped_items` fails on every build of the branch. A failing line of that test is expected, not a defect of the build, when it is an `I3 FAIL:` / `A1 FAIL:` line naming items sent back or a line identical at the parent commit (the build commit's first parent; the whole line, reason text included); i2-builder.md step 3 says how I2 shows it. A plan's S0 stop rule (S0: the full suite I2 runs before building) counts every other failure: S0 runs on the commit the build starts from, so that test's lines at S0 are pasted in 05 as the baseline, not a reason to stop; if another commit lands before the build commit, I2 compares at the build commit's real parent.
```
T143_TPL. One new line in templates/build-report.md directly below L12, and in templates/verification.md directly below L10 (the lines starting "One `Mutant rows:` marker per mutant table"):
```text
When the item has a mutant table, each round's run section repeats the full mutant table and any `equivalent:` lines, from that round's own `scripts/mutants.py` run with its own fenced `BASE` and `ROWS` lines, never copied from an earlier round; `scripts/conjuncts.py --check` reads only the latest run section (items 133, 143).
```

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | S0 (I2): full suite with the item-107 guard on the branch as found; also `python3 scripts/check_pipeline.py` at that commit, output pasted whole. Stop on any failed test other than `test_repo_pipeline_has_no_skipped_items`. For that test, paste its failing lines (the not-`none` lines it asserts on) as the baseline | branch HEAD | 05 S0 block: pytest summary line, check_pipeline output, HEAD sha | The 05 block exists with both outputs and the sha. Measures 01 B7 (`LOOP LIMIT: 122` present or not) | – |
| 2 | i2-builder.md L20: append T143_I2 after the item-071 sentence (that sentence unchanged) | i2-builder.md L20 | one line, longer | test_t143_i2_text (step 5); the existing test_agent_texts_name_item_071 still passes; mutant a1 | Lines covered / failing lines in replayed builds (from 05/06 text, Self-check rows 1-4): 137 3 of 4; 138 3 of 4 (S0 3 of 3); 141 2 of 3; 148 2 of 4 decided covered, 1 own INCOMPLETE not covered, 1 (UNTRACKED f98d552 ADOPTED) not decidable from the text. The old letter covers 1 of 4, 1 of 4 (S0 1 of 3), 1 of 3, 1 of 4. Every decided uncovered line is the item's own INCOMPLETE |
| 3 | run-item.md: new last paragraph T143_RUN (a blank line, then the line) after the item-138 paragraph (L23) | run-item.md | one new line | test_t143_run_item_line (step 5); mutant a2 | Same counts as step 2. S0 case: 138 S0 3 of 3 lines covered (06 L36-L40 at df2bab4) |
| 4 | templates/build-report.md: T143_TPL as a new line between L12 (item 122) and L13 (MB_SENTENCE). templates/verification.md: the same line between L10 and L11. Nothing else changes; no HTML comment marker | both templates | build-report L13 new, L14-L16 shift by 1; verification L11 new, L12-L14 shift by 1 | test_t143_template_line[2] (step 5). Existing pins still pass: test_mutant_base_template_lines[2] (the MB_SENTENCE line is still directly above `Mutant base:`), test_mutant_rows_template_line[2], test_mutant_rows_verification_quotes_05_in_prose, test_round_heading_template_lines, test_scratch_dir_template_line[2], test_rules_branch_template_line[build-report], test_unfilled_template_suite_line_is_incomplete (same INCOMPLETE text), test_mutant_base_template_is_b1_value_entry[2], tests/test_md_comments.py. Mutants a3, a4 | Placement: each template has exactly 1 line starting with the item-122 prefix (Grep 2026-12-09: build-report L12, verification L10). A full re-run each round is done in practice: 125 r3 re-ran 161 of 161 rows, 172 rows in 304.693 s (133/03 L66) |
| 5 | tests/test_pipeline_check.py, directly after test_agent_texts_name_item_071 (L2452-L2459): constants T143_I2, T143_RUN, T143_TPL (the three fenced lines above), T143_122_PREFIX; the tests below | the 3 texts | 4 new ids | full suite = S0 passed + 4 (step 7); the 3 new tests pass on the build and fail on mutants a1-a4 | – |
| 6 | Mutants with `python3 scripts/mutants.py --ref <build sha>` (a commit holding the build and its 05), item-107 guard, rows.json below. Mutant ids: a1, a2, a3, a4 | build commit | runner output pasted whole; `Mutant base:` / `Mutant rows:` copied from BASE/ROWS | every row KILLED by the id named below; BASE exit 0 | – |
| 7 | Full suite at the build, plus check_pipeline at the build's first parent and at the build, both pasted whole. Each failing line of the repo test is classed under T143_I2: 071 clause, identical at parent, or not covered (named, with the step that clears it). This is the first live fixture of the first-parent clause | build commit, `<build sha>^` | 05 Test output, the classification list, Suite line | the only failed test is test_repo_pipeline_has_no_skipped_items (or none); passed = S0 + 4; every not-covered line is this item's own and gone in I3's run | – |

Test code for step 5 (I2 copies it; `_cp` and `REPO` already exist in the file. In the real file, T143_I2, T143_RUN and T143_TPL hold the full fenced texts above, split into string pieces if needed. The `<...>` here only stands for that text):
```python
# Item 143: the item-071 exception also covers failing lines identical at the parent commit (i2, run-item);
# each round repeats the full mutant table from its own run (templates). Person OK: request.md L20.
T143_I2 = ("<T143_I2 fenced text from 03>")
T143_RUN = ("<T143_RUN fenced text from 03>")
T143_TPL = ("<T143_TPL fenced text from 03>")
T143_122_PREFIX = "One `Mutant rows:` marker per mutant table"


def test_t143_i2_text():
    """Item 143: the parent-commit sentence once in i2-builder.md, after the kept item-071 sentence."""
    text = (REPO / ".claude/agents/i2-builder.md").read_text(encoding="utf-8")
    assert text.count(T143_I2) == 1
    assert text.index("not a defect of this build (item 071)") < text.index(T143_I2)


def test_t143_run_item_line():
    """Item 143: the expected repo-state failures rule is one whole line of run-item.md."""
    lines = (REPO / ".claude" / "commands" / "run-item.md").read_text(encoding="utf-8").splitlines()
    assert lines.count(T143_RUN) == 1


@pytest.mark.parametrize("f", ["templates/build-report.md", "templates/verification.md"])
def test_t143_template_line(f):
    """Item 143: the full-table line once, directly below the item-122 line; not a marker, heading or field."""
    lines = (REPO / f).read_text(encoding="utf-8").splitlines()
    assert lines.count(T143_TPL) == 1, f
    assert lines[lines.index(T143_TPL) - 1].startswith(T143_122_PREFIX), f
    assert _cp().STRAY_RUN_HEADING.match(T143_TPL) is None
    assert not T143_TPL.startswith(("Mutant rows:", "Mutant base:", "Suite:", "Scratch dir:", "equivalent:"))
    assert T143_TPL.count("`") % 2 == 0
```

Step 6 rows.json. The anchors are the built text, and each occurs once in its file. Grep on 2026-12-09 finds none of these strings in .claude/, templates/, tests/ or scripts/ today:
```json
[
  {"id": "a1", "file": ".claude/agents/i2-builder.md", "anchor": "failing line identical at the parent commit", "replacement": "failing line present at the parent commit"},
  {"id": "a2", "file": ".claude/commands/run-item.md", "anchor": "(items 071, 143)", "replacement": "(item 071)"},
  {"id": "a3", "file": "templates/verification.md", "anchor": "never copied from an earlier round; ", "replacement": ""},
  {"id": "a4", "file": "templates/build-report.md", "anchor": "never copied from an earlier round; ", "replacement": ""}
]
```
Expected kills: a1 by test_t143_i2_text; a2 by test_t143_run_item_line; a3 by test_t143_template_line[templates/verification.md]; a4 by test_t143_template_line[templates/build-report.md].

Limits (05 restates these in plain words):
- The pins show the text is there, not that anyone follows it. Whether it is followed shows in 05's pasted parent and build check_pipeline outputs, which I3 and A1 read (RI-010).
- The parent-commit clause excuses any identical line, whatever it names (the approved "any"). A pre-existing defect stays excused for as long as it stays identical. While 122 is parked, `LOOP LIMIT: 122` and `I3 FAIL: 122` are excused on every build. R2 AGAINST 3 suggests reviewing the clause when 122 closes. That note is not in the rule text (not approved). It is offered to the person as a follow-up.
- An item that changes check_pipeline's output text gets no cover for the lines it rewords. This is on purpose: I3 judges them.
- Part B costs a full mutant re-run per round (about 1.77 s per row measured, 01 Numbers). The person and 133 accepted this.

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| Build commit sha, and its first parent (steps 2, 7) | build not committed yet, or `git rev-parse <sha>^` fails | No line is covered by the parent clause. 05 says "parent-commit clause not checked (<why>)". Only the item-071 clause applies. Never compared against S0 or HEAD instead |
| check_pipeline output at the parent (step 7) | not run, exit 2, cut off, or a shallow clone (`not checked` lines) | Not a computed comparison, so it covers nothing. 05 says "not computed (<why>)". Run `git fetch --unshallow` first (run-item.md L12, RI-014). Every failing line then counts as not covered |
| S0 output (step 1) | not run | Step 1 is not done, and I2 does not start the build |
| A later round's mutant run (Part B, step 6 in any round ≥ 2) | no run in that round | That round's run section has no table. `conjuncts.py --check` reads only the latest section, so a Compound checks target gives MISSING, exit 1 (rule h). A `Mutant rows: none (...)` next to earlier count markers is INCOMPLETE ("has 'Mutant rows: none' and mutant rows", check_pipeline L1234-L1235). Never filled by copying the earlier table |
| Runner BASE (step 6) | exit 2, or BASE not exit 0 | Not evidence (item 124). No KILLED is claimed |

## Self-check
R3 traced these by hand (no shell) on the files as read on 2026-12-09.

Rule text vs fixtures (item 121):
- T143_I2 / T143_RUN clause "`I3 FAIL:` / `A1 FAIL:` naming items sent back" (kept): fixtures are 148/05 L3597 `I3 FAIL: 122, 148` (both sent back), covered, and 141/05 L1351 `I3 FAIL: 122`, covered. Holds.
- Clause "identical at the parent commit ... reason text included": the `LOOP LIMIT: 122 (round 4: I2, I3; no ... line in request.md for round(s) 4; item 130)` text is equal in 138/06 L38 (at df2bab4), 141/05 L1352 and 148/05 L3599 (R3 compared the three strings: equal), so it is covered. 137/05 L208 and 138/05 L98 state that UNTRACKED ab4effa is "same as on the parent". 138/06 L40 shows it at df2bab4, cut at 300 chars by I3's grep, so whole-line identity at df2bab4 is attested by 05 and not shown whole. Holds, with that caveat. Negative case: 148 itself built the Adopts rule (RI-007 L95), so its `UNTRACKED CHANGE: f98d552 ... ADOPTED (148)` line could not have existed before 148's first build. At that build it is not covered. Whether it was identical at a later round's parent cannot be told from the text. Holds for the decided case.
- Clause "the build commit's first parent": in 138 the first parent (4a5ff0e) differs from S0 (df2bab4) (05 L4). No check_pipeline output at 4a5ff0e exists, so no past fixture speaks to it. Step 7 makes this item's own build the first fixture (parent output pasted whole).
- Clause "never from the test's first failed assert": the test asserts UNTRACKED first (L242), then `code == 0` (L248). In 141 (UNTRACKED none, exit 1) the test stops at L248, so INCOMPLETE and LOOP LIMIT are never asserted. Only the whole output (141/05 L1350-L1355) shows them. Holds.
- Clause "own `INCOMPLETE:` ... named ... I3's step 2 run shows whether it is gone": named in 141/05 L1353 and L1357 (it closes with the I2 log line), 138/05 L124 and 137/05 L208. Holds.
- run-item S0 clause: 138's S0 lines (06 L36-L40) are all on df2bab4, the commit the build started from. Covered. Holds.
- T143_TPL "from that round's own run with its own fenced BASE and ROWS lines, never copied": a copied table has a marker and no fenced ROWS line. check_pipeline case "m" (tests L6063, `_mr(3) + "ROWS 3\n"`, with ROWS outside a fence) gives H1 "1 count line(s) and 0 fenced ROWS line(s)". Holds. "reads only the latest run section": conjuncts.py `_last_run_rows` L429-L436 and the item-133 b1 tests. Holds.
- Test docstrings: "once ... after the kept item-071 sentence" = count 1 and index order; "one whole line" = `splitlines().count == 1`; "once, directly below the item-122 line; not a marker, heading or field" = count, `lines[i-1].startswith`, STRAY_RUN_HEADING None, startswith tuple. They hold.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. 137 replay (step 2) | covered = 071 lines + lines identical at parent | Failing lines (137/05 L208): I3 FAIL 122 (071), LOOP LIMIT 122 (same as parent), UNTRACKED ab4effa (same as parent), INCOMPLETE 137 (own). Covered 1 + 2 = 3 of 4. Old letter: 1 of 4 | 3 of 4; 1 own, named |
| 2. 138 replay | same | S0 (06 L36-L40): I3 FAIL 122, LOOP LIMIT 122, UNTRACKED ab4effa = 3 of 3. Build (05 L124): those 3 + INCOMPLETE 138 (own) = 3 of 4. Old letter: S0 1 of 3, build 1 of 4 | S0 3 of 3, build 3 of 4 |
| 3. 141 replay | same | 05 L1351-L1353: I3 FAIL 122 (071), LOOP LIMIT 122 (identical text), INCOMPLETE 141 (own) = 2 of 3. Old: 1 of 3 | 2 of 3 |
| 4. 148 replay | same | 05 L3597-L3604: I3 FAIL 122, 148 (071), LOOP LIMIT 122 (identical text) = 2 covered; INCOMPLETE 148 (own) not covered; UNTRACKED f98d552 ADOPTED (148): not covered at 148's first build, not decidable for the round-2 parent. Old: 1 of 4 | 2 of 4 decided covered, 1 own, 1 undecidable |
| 5. MB pin after insert | `lines[index(MB_TEMPLATE_LINE)-1].startswith(MB_SENTENCE)` and `index(MB)+1 == index(MR)` | build-report: new line at L13, so MB_SENTENCE moves L13→L14, `Mutant base:` L14→L15, `Mutant rows:` L15→L16; 15 - 1 = 14 (MB_SENTENCE), 15 + 1 = 16. verification: new L11, MB_SENTENCE L12, base L13, rows L14; 13 - 1 = 12, 13 + 1 = 14 | holds, both |
| 6. T143 placement pin | `lines[index(T143_TPL)-1].startswith(T143_122_PREFIX)` | build-report: 13 - 1 = 12 (item-122 line); verification: 11 - 1 = 10 (item-122 line). Both lines begin "One `Mutant rows:` marker per mutant table" | holds, both |
| 7. Backtick parity (RI-017 `_md_lines` code spans) | count of "`" is even | T143_TPL: `equivalent:` 2 + `scripts/mutants.py` 2 + `BASE` 2 + `ROWS` 2 + `scripts/conjuncts.py --check` 2 = 10. T143_I2: `<build sha>^` 2 + `python3 scripts/check_pipeline.py` 2 + `INCOMPLETE:` 2 = 6. T143_RUN: `check_pipeline.py` 2 + `test_repo_pipeline_has_no_skipped_items` 2 + `I3 FAIL:` 2 + `A1 FAIL:` 2 = 8 | 10, 6, 8: all even |
| 8. Template as 05 unchanged (L3955-L3970) | INCOMPLETE entries from the template | T143_TPL is an "out" line that does not start with `Suite:`, `Scratch dir:`, `Mutant rows:` or `Mutant base:`. ROWS_LINE and BASE_LINE read only fenced ("in") lines (check_pipeline L1232, L544, L551). It does not start with `#`, so it is not a stray heading | same 4 entries, test passes |
| 9. New ids | count added | test_t143_i2_text 1 + test_t143_run_item_line 1 + test_t143_template_line 2 = 4 | S0 passed + 4 |
| 10. Mutant kills | failed ids that passed in BASE | a1: T143_I2 text changed in the file, count 0, so 1 fails (the 071 pin still holds: its substring is untouched). a2: the line ≠ T143_RUN, so 1 fails. a3: verification.md has no T143_TPL line, so `lines.count == 0` and [verification] fails while [build-report] passes; = 1. a4: the same for [build-report]; = 1. No .py file is edited, so no IDS CHANGED | 1, 1, 1, 1 (ids a1-a4; the count comes from ROWS) |
| 11. Anchors once | mutants.py anchor count == 1 in the built file | "failing line identical at the parent commit" is only in T143_I2 (0 today). "(items 071, 143)" is only in T143_RUN (0 today). "never copied from an earlier round; " is once per template (0 today) | 4 of 4 once |
| 12. Pin 071 kept | "not a defect of this build (item 071)" in i2 | The old sentence is unchanged. T143_I2 is appended after it and does not hold that string | holds |
| 13. Cost per row (Limits) | 304.693 / 172 | = 1.7715 s | ≈ 1.77 s |

Recurring issues checked (item 013): each open or ESCALATED entry, plus the GUARDED ones this item touches.
- RI-001 (ESCALATED): every rule step has a computed count in Feasibility (the step 2 and 3 replay counts; step 4 placement, 1 per template, plus the 125 r3 re-run). No "always" without a count.
- RI-014 (OPEN): Missing inputs row: a shallow clone or `not checked` output is not a computed comparison and covers nothing. run-item.md L12 unshallow rule applies.
- RI-017 (OPEN): no `<!--`/`-->` is added to any template or agent file. Backtick parity is checked (Self-check 7).
- RI-002: no absent input becomes a pass. A missing parent output or parent sha means "not covered".
- RI-004 / RI-005: worked replays 1-4 are checked against the rule's own trigger. Thresholds are re-derived (5-13).
- RI-006 / RI-016: mutant ids only, the count copied from ROWS, `mutants.py --ref` at the commit that holds 05.
- RI-007: UNTRACKED lines are excused only when identical. A new sha is never covered.
- RI-010: the duty has a 05 field (pasted parent and build outputs) and text pins.
- RI-012: "identical" is whole-line equality, never a substring search.
- RI-018: unchanged (BASELINE_EXCLUDE is not touched).

`check_handoff output (run by the orchestrator 2026-12-09 23:45 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 1
fact-check rows: 48
totals line: 48 rows -> 46 as-is, 2 fixed, 0 removed
PASS
```
