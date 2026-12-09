# 04 Build plan - 143
Fit verdict: FIT WITH CHANGES

Input: work/143/03-handoff.md (Status: READY, check_handoff PASS 2026-12-09). I1 has no shell (item 072). Every repo claim below was read with Read/Grep on 2026-12-09. Scratch dir: /home/claude/scratch/i1-143-r1-dcw1no75 (given by the orchestrator; I1 wrote no file there).

Fit check:
- Account (~$3k) and strategy rules (001): not touched. No ccbot/, config/, broker or order change. Paper trading only, unchanged.
- Existing code: only rule text (i2-builder.md, run-item.md, two templates) and text-pin tests change. No scripts/ change, so check_pipeline output, the INCOMPLETE texts and conjuncts.py are unchanged. The template insert keeps every existing template pin (03 Self-check 5, 6, 8; re-read here: tests L3955-L3970, L4056-L4063, L6505-L6512, L5397-L5420; `EQUIV_RE` in conjuncts.py L81 is a fullmatch and T143_TPL starts "When", so it is not read as an `equivalent:` line; `ROWS_LINE`/`BASE_LINE` (check_pipeline L544, L551) read fenced lines only).
- Build order: 143 is built first on daily-fixes/2026-12-09. 144 then edits tests/test_pipeline_check.py and scripts/check_pipeline.py. 143's test block goes in after L2459, so every tests/test_pipeline_check.py line number that 144/03 cites below L2459 (L7211-L7896) moves down by the block's length. 144/03 L6 already says its I1 re-reads the file at the branch head after 143's build. No other conflict: 144 and 145 do not edit i2-builder.md, run-item.md or the two templates (Grep of 144/03, 145/03).
- The person's OK (request.md L20) covers request.md L15. I1 checked K1-K6 against that wording. **None is a change in substance**, so none needs a fresh OK:
  - K1 (first parent) is git's own meaning of `<rev>^` (gitrevisions, 03 row 16).
  - K2 (whole line) is the literal "line identical".
  - K3 is how to read the output. It is not a rule.
  - K4 keeps the 071 clause, and "widen" adds to it.
  - K5 (S0) is the approved rule applied at S0, where the commit the build starts from is the parent the lines are compared at. This is the case the request's evidence names (138 S0).
  - K6 ("repeat" = from that round's own run) is the one closest to substance, because it requires a full re-run each round. But the wording the person approved came from 133's C3 follow-up (133/04 L84, L118). There "AGAINST 1 (full table each round) accepted" means re-run, so K6 is the approved meaning.
- Change C1 below adds one fail-closed sentence (K7). It only narrows what is covered. I1 judges it a clarification too. It is listed so that the person sees it in PR review (RULE_PATHS).

Changes to 03's map (the reason for FIT WITH CHANGES):
- C1 (K7, missing-data policy into the rule text, RI-002/RI-010): 03's Missing inputs rows 1-2 ("parent-commit clause not checked/not computed", "covers nothing") are in 03 only, and T143_I2 does not say them. Without them, a build where the parent output could not be had has no written policy in the agent text. Fix: T143_I2 below gets one sentence: "If that output cannot be had (...), 05 says `parent-commit clause not computed (<why>)` and no line is covered by it." Mutant a5 pins it.
- C2 (mutant command, RI-016): 03 step 6 runs `scripts/mutants.py --ref <build sha>` with no `--rows`, `--paths` or `-k`. mutants.py L3, L424-L427 and L524 need `--rows` and `--paths`. A whole-file selection would also put `test_repo_pipeline_has_no_skipped_items` in BASE. That test is expected to fail on this branch while the repo state is red (03 step 7), so BASE would exit 1, which is BASE ERROR, exit 2, not evidence (mutants.py L9-L13). Fix: the exact command in step 6 below, with `-k "t143 or item_071"`.
- C3 (both sides committed, item 066): `test_repo_pipeline_has_no_skipped_items` runs check_pipeline in a detached worktree of HEAD (tests L231-L233, `_run_head`). 03 step 7 says "check_pipeline ... at the build", which in the main checkout would also read uncommitted files. Fix: step 7 runs the build side in a detached worktree of the build commit too, so the two outputs compared are both committed states.
- C4 (rounds and multi-commit builds, edge case R3 missed): for round ≥ 2, or a build made in more than one commit, the build commit's first parent already holds this item's own earlier commit. A failing line that this item's earlier round introduced is then "identical at the parent commit" and covered by the approved letter. I1 does not change the rule (that would need the person's OK). Step 7 instead adds an info row: when `<build sha>^` holds any commit of this item's I2, I2 also runs check_pipeline at the commit S0 ran on and lists every covered-at-parent line that is absent there as "covered by the letter; first seen in this item's commit <sha>". I3 judges each. This is offered to the person as a follow-up, not a rule change (Expected result).
- C5 (joined lines): check_pipeline joins entries in one line (`I3 FAIL: 122, 148`, 01 C1; INCOMPLETE lists several items). Under K2, a pre-existing entry that shares a line with this item's own new entry is not covered. Step 7's classification names such a line with the entries that differ. It is information for I3 and does not change the rule.

## Extra research (with sources)
1. git worktrees share every ref under `refs/` except `refs/bisect`, `refs/worktree` and `refs/rewritten`, and `HEAD` is per worktree: "all pseudo refs are per-worktree and all refs starting with `refs/` are shared" (https://git-scm.com/docs/git-worktree, REFS; fetched 2026-12-09). So check_pipeline run in a detached worktree of `<build sha>^` sees the same `refs/stash`, remote refs and branches as the build side, and only HEAD-relative lines (`RULES BRANCH:` via `--no-merged HEAD`, `UNTRACKED CHANGE:` walk) can differ. When they differ, the line is "not identical", which is fail-closed. It supports C3 and the parent-run step. Clean-up is `git worktree remove` (same page). The worktree goes inside I2's own mkdtemp scratch dir (i2-builder.md L19, items 091/097).
2. `<rev>^` means the first parent (https://git-scm.com/docs/gitrevisions, already 03 row 16). Re-checked as the base of K1 and C4. A build made in several commits has a first parent that is this item's own commit, hence C4.
3. Repo source: scripts/mutants.py docstring L1-L23. It runs one selection on a detached worktree, "A kill is a failed id that passed in BASE", and BASE must exit 0. This is the basis of C2.
4. Repo source: tests/test_pipeline_check.py L241-L260. Each assert passes `out` as its message, so the pytest failure text holds the whole check_pipeline output (HEAD worktree). That is the "whole output" K3 points to, and step 7 pastes it as well as the build-worktree run.

## Files to create/change
Five files outside work/ and logs/. Plus work/143/05-build-report.md (I2).

1. `.claude/agents/i2-builder.md` L20: append T143_I2 (below) at the end of the line, after "...not a defect of this build (item 071).", with one space before it, on the same line. The 071 sentence stays unchanged.
2. `.claude/commands/run-item.md`: a new last paragraph after L23 (a blank line, then T143_RUN as one line). This is 03's text unchanged.
3. `templates/build-report.md`: T143_TPL as a new line between L12 (the item-122 line) and L13 (the item-124 MB_SENTENCE line). This is 03's text unchanged.
4. `templates/verification.md`: the same T143_TPL line between L10 and L11.
5. `tests/test_pipeline_check.py`: directly after `test_agent_texts_name_item_071` (ends L2459), add the constants T143_I2, T143_RUN, T143_TPL and T143_122_PREFIX and the 3 test functions below (4 ids).

Exact texts. Each fence holds exactly one line. I2 copies it character for character, and the same strings are the test constants.

T143_I2 (03's text with C1's sentence inserted after "...so a new or changed line is not covered."):
```text
Item 143: the same holds for any other failing line identical at the parent commit, the build commit's first parent (`<build sha>^`): run `python3 scripts/check_pipeline.py` in a detached worktree of that commit and paste its whole output in 05; identical means the whole line, character for character, reason text included, so a new or changed line is not covered. If that output cannot be had (no build commit yet, `<build sha>^` does not resolve, the run exits 2 or is cut off, or it prints `not checked` lines), 05 says `parent-commit clause not computed (<why>)` and no line is covered by it. Read the failing lines from the whole check_pipeline output, never from the test's first failed assert. A failing line that is not covered (e.g. this item's own `INCOMPLETE:` entry before its 05 and I2 log line exist) is named in 05 with the step that clears it, and I3's step 2 check_pipeline run shows whether it is gone.
```
T143_RUN (unchanged from 03):
```text
Expected repo-state failures (items 071, 143): while another item's state makes `check_pipeline.py` exit 1, `test_repo_pipeline_has_no_skipped_items` fails on every build of the branch. A failing line of that test is expected, not a defect of the build, when it is an `I3 FAIL:` / `A1 FAIL:` line naming items sent back or a line identical at the parent commit (the build commit's first parent; the whole line, reason text included); i2-builder.md step 3 says how I2 shows it. A plan's S0 stop rule (S0: the full suite I2 runs before building) counts every other failure: S0 runs on the commit the build starts from, so that test's lines at S0 are pasted in 05 as the baseline, not a reason to stop; if another commit lands before the build commit, I2 compares at the build commit's real parent.
```
T143_TPL (unchanged from 03):
```text
When the item has a mutant table, each round's run section repeats the full mutant table and any `equivalent:` lines, from that round's own `scripts/mutants.py` run with its own fenced `BASE` and `ROWS` lines, never copied from an earlier round; `scripts/conjuncts.py --check` reads only the latest run section (items 133, 143).
```

Test code (I2 copies it; `REPO`, `_cp` and `pytest` already exist in the file. The `<...>` placeholders stand for the three fenced texts above. Write them as double-quoted string pieces, because each text holds an apostrophe):
```python
# Item 143: the item-071 exception also covers failing lines identical at the parent commit (i2, run-item);
# each round repeats the full mutant table from its own run (templates). Person OK: request.md L20.
T143_I2 = ("<T143_I2 fenced text from 04>")
T143_RUN = ("<T143_RUN fenced text from 04>")
T143_TPL = ("<T143_TPL fenced text from 04>")
T143_122_PREFIX = "One `Mutant rows:` marker per mutant table"


def test_t143_i2_text():
    """Item 143: the parent-commit sentences once in i2-builder.md, on the same line as and after the kept
    item-071 sentence; a missing parent output covers no line (C1)."""
    text = (REPO / ".claude/agents/i2-builder.md").read_text(encoding="utf-8")
    assert text.count(T143_I2) == 1
    line = [l for l in text.splitlines() if T143_I2 in l][0]
    assert line.index("not a defect of this build (item 071).") < line.index(T143_I2)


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
The test differs from 03's in one way. `test_t143_i2_text` takes the index on the line that holds T143_I2, so the pin also holds the "same line" placement in Files 1.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Steps for I2 (03's steps 1-7, with C1-C5):
1. S0. Run the full suite with the item-107 guard on the branch as found (HEAD sha pasted). Also run `python3 scripts/check_pipeline.py` at that commit in a detached worktree of it inside I2's scratch dir, and paste the output whole. Stop on any failed test other than `test_repo_pipeline_has_no_skipped_items`. For that test, paste its failing lines as the baseline (T143_RUN: not a reason to stop). This measures 01 B7: is `LOOP LIMIT: 122` still present?
2. Edit Files 1-5 exactly as above.
3. Run the full suite. The expected passed count is S0's + 4 (`test_t143_i2_text`, `test_t143_run_item_line`, `test_t143_template_line[templates/build-report.md]`, `test_t143_template_line[templates/verification.md]`). Every existing pin still passes, as named in 03 step 4, plus `test_agent_texts_name_item_071[...i2-builder.md]` and tests/test_md_comments.py.
4. Commit the build together with its 05 (item 053), using commit_step.
5. Mutants (C2). Write rows.json in I2's scratch dir, with the item-107 guard and env line pasted:
   `python3 scripts/mutants.py --ref <sha holding build and 05> --rows <scratch>/rows.json --paths tests/test_pipeline_check.py -k "t143 or item_071" --scratch <scratch>/mut`
   Paste the output whole. Copy `Mutant base:` from BASE and `Mutant rows:` from ROWS. BASE must be exit 0 (6 ids: the 4 new ones and the 2 `test_agent_texts_name_item_071` ids).
   ```json
   [
     {"id": "a1", "file": ".claude/agents/i2-builder.md", "anchor": "failing line identical at the parent commit", "replacement": "failing line present at the parent commit"},
     {"id": "a2", "file": ".claude/commands/run-item.md", "anchor": "(items 071, 143)", "replacement": "(item 071)"},
     {"id": "a3", "file": "templates/verification.md", "anchor": "never copied from an earlier round; ", "replacement": ""},
     {"id": "a4", "file": "templates/build-report.md", "anchor": "never copied from an earlier round; ", "replacement": ""},
     {"id": "a5", "file": ".claude/agents/i2-builder.md", "anchor": "and no line is covered by it", "replacement": "and only the item-071 clause applies"}
   ]
   ```
   Each anchor occurs 0 times in .claude/, templates/, tests/ and scripts/ today (I1 Grep 2026-12-09), and once in its file after the build.
6. Expected kills:
   - a1 and a5 by `test_t143_i2_text`.
   - a2 by `test_t143_run_item_line`.
   - a3 by `test_t143_template_line[templates/verification.md]`.
   - a4 by `test_t143_template_line[templates/build-report.md]`.
   No .py file is mutated, so there is no IDS CHANGED.
7. Live fixture (C3, C4, C5). Run `python3 scripts/check_pipeline.py` in a detached worktree of `<build sha>^` and in a detached worktree of `<build sha>`. Both go inside I2's scratch dir and are removed with `git worktree remove`. Paste both outputs whole. Then classify every failing line of the repo test as one of:
   - (a) the 071 clause;
   - (b) identical at the parent;
   - (c) not covered. Name each such line with the step that clears it. For a joined line, also name the entries that differ (C5).
   If the parent output cannot be had, write `parent-commit clause not computed (<why>)` (C1).
   If `<build sha>^` holds any commit of this item's I2 work (round ≥ 2 or a multi-commit build), also run check_pipeline in a detached worktree of the commit S0 ran on. List each (b) line that is absent there as "covered by the letter; first seen in this item's commit <sha>" (C4, info for I3).
8. 05 lists the recurring issues checked and the `RI-0xx:` status lines (item 036). The I2 log line is written with `--log`.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Person's OK and deviations: map stays inside request.md L15; R2's variant not adopted | Fit check (K1-K6 judged clarifications); Files 1-4 texts |
| K1 parent = build commit's first parent | T143_I2, T143_RUN text; Tests step 7 (parent worktree) |
| K2 identical = whole line, reason text included | T143_I2, T143_RUN text; step 7 classes (b)/(c); C5 |
| K3 read failing lines from whole output | T143_I2 text; Extra research 4; step 7 pastes both outputs |
| K4 071 clause kept word for word | Files 1 (append only); `test_agent_texts_name_item_071` still passes; `test_t143_i2_text` same-line order |
| K5 S0 lines are the baseline, not a stop | T143_RUN text; Tests step 1 |
| K6 repeat = own run, never copied | T143_TPL text; mutants a3, a4 |
| Q1 base not S0 | T143_I2/T143_RUN; step 7. C4 adds the S0-commit run as info only, not as the base |
| Q2 whole-line granularity; `I3 FAIL: 122, 148` via 071 clause | step 7 class (a)/(b); C5 |
| Q3 no carve-out for own entries; named, I3 shows gone | T143_I2 last sentence; step 7 class (c) |
| Q4 placement i2 step 3 + run-item last paragraph; i3/R3/I1 templates unchanged | Files 1, 2; no other agent file in Files |
| Q5 Part B line below the item-122 line | Files 3, 4; `test_t143_template_line` |
| Q6 S0 pastes check_pipeline lines | Tests step 1 |
| Shallow clone: no new clause; `not checked` covers nothing | C1 sentence in T143_I2 ("or it prints `not checked` lines"); run-item L12 unchanged |
| T143_I2 exact text | Files 1, with C1's added sentence (K7); `test_t143_i2_text`; mutants a1, a5 |
| T143_RUN exact text | Files 2; `test_t143_run_item_line`; mutant a2 |
| T143_TPL exact text | Files 3, 4; `test_t143_template_line[2]`; mutants a3, a4 |
| Step 1 S0 | Tests step 1 |
| Step 2 i2 append | Files 1; Tests step 2 |
| Step 3 run-item paragraph | Files 2 |
| Step 4 templates | Files 3, 4 |
| Step 5 tests | Files 5 |
| Step 6 mutants a1-a4 | Tests steps 5-6 (C2 command; a5 added) |
| Step 7 full suite + parent/build outputs, classification | Tests steps 3, 7 (C3, C4, C5) |
| Test code for step 5 | Files 5 (one change: same-line index in `test_t143_i2_text`) |
| Step 6 rows.json | Tests step 5 (a1-a4 unchanged, a5 added) |
| Limits: pins show text, not behaviour | Expected result; step 7 live fixture |
| Limits: "any" excuses a pre-existing defect while identical; 122 review note not in rule | Expected result follow-up offer (not rule text) |
| Limits: reworded check_pipeline lines get no cover | T143_I2 "a new or changed line is not covered"; no scripts/ change here |
| Limits: Part B cost ~1.77 s/row | Expected result (stated in 05) |
| Missing inputs: build sha / first parent absent | C1 sentence; step 7 |
| Missing inputs: parent check_pipeline output not run / exit 2 / cut off / shallow | C1 sentence; step 7 |
| Missing inputs: S0 output not run | Tests step 1 (the build does not start) |
| Missing inputs: later round with no mutant run | T143_TPL; existing conjuncts rule h MISSING and check_pipeline L1234-L1235 INCOMPLETE, unchanged |
| Missing inputs: runner BASE exit 2 / not 0 | Tests step 5 (C2 selection keeps BASE green); not evidence (item 124) |
| Self-check rows 1-13 | Rows 5-12 re-checked by I1 (row 7 now T143_I2 = 12 backticks, even); rows 1-4 are the live fixture in step 7; row 10 adds a5 = 1 |
| 1a: rule the person follows (001) | No 001 rule changed. The pipeline rules changed are the approved ones (request.md L20) |

## Guardrail tests
- Feasibility:
  - Parent-commit clause → 03 Self-check replay counts (137 3 of 4, 138 S0 3 of 3 / build 3 of 4, 141 2 of 3, 148 2 of 4 decided; dated 2026-12-09). These are pinned as text by `test_t143_i2_text` and `test_t143_run_item_line`, and measured live by Tests step 7 (first first-parent fixture).
  - Template placement (1 item-122 line per template, Grep 2026-12-09: build-report L12, verification L10) → `test_t143_template_line[2]`.
- Missing inputs:
  - Parent output or sha absent → the C1 sentence in T143_I2, pinned by `test_t143_i2_text` and mutant a5. This is agent text, so no code path exists to test. The live absent case is 05's `parent-commit clause not computed (<why>)` line, if it occurs.
  - S0 absent → step 1 gate.
  - No later-round mutant run → existing conjuncts rule h / check_pipeline L1234-L1235 tests, unchanged.
  - BASE not 0 → mutants.py BASE ERROR tests, unchanged.
- Compound checks: none. No function in ccbot/ or scripts/ changes, and the new tests have no compound condition under test.
- Info rows: Tests step 7 classification → 03 Self-check rows 1-4 and 03 step 7 ("the only failed test is test_repo_pipeline_has_no_skipped_items (or none); every not-covered line is this item's own and gone in I3's run"). A measured result that contradicts that text is a Deviation that sends 03 back to R3. The C4 "first seen in this item's commit" list is information for I3.
- Guard flags: none (no override tuple added or changed).
- Mutant ids: a1, a2, a3, a4, a5. I2 copies the count from the runner's ROWS line (item 122).

## Expected result
- Full suite: passed = S0 passed + 4. The only failed test is `test_repo_pipeline_has_no_skipped_items`, or none. Every failing line of it is classed (a), (b) or (c). Every (c) line is this item's own entry and is gone in I3's step 2 run.
- Mutants a1-a5 are each KILLED by the id named in Tests step 6. BASE exits 0 with 6 ids.
- i2-builder.md L20 holds the unchanged 071 sentence followed by T143_I2. run-item.md ends with T143_RUN. Each template has T143_TPL directly below its item-122 line, and every other line is unchanged.
- No ccbot/, config/, scripts/ change. Nothing touches a broker or orders.
- 05 restates the Limits in plain words (03): text pins only; "any identical line" excuses a pre-existing defect while it stays identical (`LOOP LIMIT: 122`, `I3 FAIL: 122` while 122 is parked); reworded lines get no cover; Part B costs about 1.77 s per row per round.
- Follow-ups offered to the person (not rule text, and not built here):
  - (i) R2's "review the clause when 122 closes" (03 Limits).
  - (ii) C4: in round ≥ 2, the first parent holds this item's own earlier commit, so a line its round 1 introduced is covered by the approved letter. A rule that compares at the parent of the item's first build commit would close this, and it needs the person's OK.

Recurring issues checked (logs/recurring-issues.md read first; each open or ESCALATED entry, plus the GUARDED ones this item touches):
- RI-001 (ESCALATED): every rule has a dated computed count in 03 (the replay counts; 1 placement line per template) and a pin here (Guardrail tests, Feasibility). Step 7 measures the first-parent clause live instead of assuming it. Held.
- RI-014 (OPEN): `not checked` output covers nothing. This is now in the rule text (C1), not only in 03. run-item L12's unshallow rule is unchanged. No git call is added to any script. Held.
- RI-017 (OPEN): no `<!--` or `-->` is added. Backtick counts are even (T143_I2 12, T143_RUN 8, T143_TPL 10). tests/test_md_comments.py scope covers both templates and both .claude files. Held.
- RI-002 (GUARDED): an absent parent output covers no line (C1). No value is defaulted.
- RI-006 / RI-016 (GUARDED): mutant ids only. The count comes from ROWS. `mutants.py --ref` runs at the commit holding build + 05, with a selection whose BASE exits 0 (C2).
- RI-007 (GUARDED): code is committed with its 05. An UNTRACKED line is excused only when identical; a new sha is never covered.
- RI-010 (GUARDED): the parent duty has a 05 field (pasted parent and build outputs, classification) and a text pin.
- RI-012 (GUARDED): "identical" is whole-line equality, never a substring match.
- RI-015 (GUARDED): the item-107 env line is pasted before the mutants. No `-I`/`-E` run is planned.
- RI-018 (GUARDED): BASELINE_EXCLUDE is not touched.
- RI-003, RI-004, RI-005, RI-008, RI-009, RI-011, RI-013: not touched by this item (no calendar, worked example, threshold, Python-version, branch-diff, error-type or realtest change).

Log fields: FIT WITH CHANGES | 5 files planned
