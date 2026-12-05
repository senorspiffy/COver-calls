# 04 Build plan - 130
Fit verdict: FIT WITH CHANGES

Recurring issues checked (item 013), open or ESCALATED first:
- RI-001 (ESCALATED): the one filter rule (round N >= LOOP_LIMIT + 1 needs a line) has a dated, re-run count. I re-counted it from logs/implementation on 2026-11-29: 122 I1 1 / I2 4 / I3 4 (2026-11-28 L17, 2026-11-29 L12-21); 002 I1 3 / I2 3 / I3 3 (2026-10-30 L3-11); 069 I1 2 / I2 3 / I3 3 and 070 I1 1 / I2 3 / I3 3 (2026-11-17, 2026-11-18). That matches 03 rows 21, 24-26. Change C4 adds a repo-data test that pins those counts.
- RI-014 (OPEN): no git is used. Reads go through `_read` (via `_item_lines`). An unreadable file gives "not checked" or a refusal, never `none`. Tests F11, F17, L5 and L6.
- RI-016 (OPEN): 130 >= MUTANT_ROWS_FROM (124), so 05/06 need `Mutant rows:` equal to the runner's fenced `ROWS <n>` line. The runner has a BASE row (exit 0, same ids) and a sha256 file check (see Tests and checks).
- GUARDED, also checked: RI-002 (an unknown count is never "not flagged"), RI-004/005 (03's Self-check arithmetic re-run below), RI-006 (no typed totals; mutant ids only), RI-007 (a person-only decision gets a dated form), RI-010 (the duty gets a field and a check), RI-012 (fullmatch on column-0 "out" lines; ASCII `[0-9]`), RI-008 (no 3.11+ API: `re.fullmatch`, `date.fromisoformat` on a pre-matched `YYYY-MM-DD` behave the same on 3.10).

Fit check. This is a process item, so it has no effect on the ~$3k account or on strategy rules. It fits the existing code: it reuses `_item_lines` (L1528), `_md_lines` (L705) and `_read` (L632), and it follows the person-dated pattern of FAST_BY_PERSON (L610) and `_person_dated` (L662). It conflicts with nothing built. There are two side effects, and both are intended. (1) On this branch `--log I2 122` and `--log I3 122` (round 5) are refused until the person writes the round 4 and round 5 lines. (2) `check_pipeline.py` on HEAD gets a second exit-1 reason (it already exits 1 for `I3 FAIL: 122`). The changes I add to 03's map are listed under C1-C8.

Precondition (03 step 0) is met. The orchestrator reports that `git merge-base --is-ancestor e320e06 HEAD` is true: this branch is origin/daily-fixes/2026-11-28 at e320e06 plus a merge of main eaed3c0 (e9102a1). Items 124, 125, 127 and 128 also edit scripts/check_pipeline.py and tests/test_pipeline_check.py. Builds run one at a time, so this plan covers only 130's edits, and I2 re-reads line numbers at build time.

## Extra research (with sources)
1. `date.fromisoformat`. In 3.11 it was widened from `YYYY-MM-DD` only to "any valid ISO 8601 format" (for example `20191204`, `2021-W01-1`). Source: https://docs.python.org/3/library/datetime.html ("Changed in version 3.11: Previously, this method only supported the format YYYY-MM-DD"). LOOP_LINE already pins `[0-9]{4}-[0-9]{2}-[0-9]{2}` before `fromisoformat` is called, so the result is the same on 3.10 and 3.13 (RI-008). Test N11 pins it: `round 4 allowed (person, 20261129)` is a bad line. This also explains why the regex date shape must stay even though `fromisoformat` validates the date.
2. `fromisoformat("2026-02-30")` raises ValueError (day out of range for the month), the same as month 13. N9b adds it next to N9 so that a mutant that checks only the month range (e.g. `1 <= int(m) <= 12`) is killed. Same source.
3. Edge case R3 did not cover: existing fixtures. No existing test fixture has 4+ lines of one agent for one ID. I checked every hand-written log line in tests/test_pipeline_check.py (32 sites). The round helpers `_round_069` and `test_round_069_shape` (L5048-5069) reach at most 3 I2 lines and 3 I3 lines for 999, including the `--log` call. So the new exit-1 and `--log` refusal should break no current test. This is a reading, not a run. I2 runs the full suite before writing the new tests, and any existing test that newly fails is listed in 05 and fixed only by adding a `Loop limit:` line to that fixture, never by changing the rule (C6).
4. Edge case: refusal order in `write_log`. `test_round_unreadable_log_refused` (L5073-5082) asserts the 090 message "order not checked (item 090)" for an unreadable log. The loop check must therefore run after the 086/090 checks (as 03 step 4 says), or that test changes. L7 pins the order.
5. Edge case: the entry text with more than one missing round. 03 step 2 leaves `...` in the entry. C2 fixes the exact string.

## Files to create/change
1. scripts/check_pipeline.py
   - Constants near SEND_BACK (L522):
     - `LOOP_LIMIT = 3`, with a comment citing run-item.md L15 and logs/audit/2026-11-28.md L117.
     - `LOOP_FORM = "Loop limit: round <N> allowed (person, <YYYY-MM-DD>)"`. This one string is used by the report, the `--log` message, run-item.md and the template (C5).
     - `LOOP_LABEL = "Loop limit:"`.
     - `LOOP_LINE = re.compile(r"Loop limit: round ([1-9][0-9]*) allowed \(person, ([0-9]{4}-[0-9]{2}-[0-9]{2})\)[ \t]*")`, used only with `.fullmatch`.
   - `_loop_allowed(req_text) -> (set[int], int)` (03 step 1). Rows are `_md_lines(req_text)[0]` with state `"out"` and `line.startswith(LOOP_LABEL)` (column 0, no strip). A row counts only if `LOOP_LINE.fullmatch(line)` matches and `dt.date.fromisoformat(m[2])` does not raise ValueError. Every other labelled row adds 1 to the bad count.
   - `loop_limit_items(logs=Path("logs"), work=Path("work")) -> (entries, not_checked)` (03 step 2):
     - `lines, unreadable = _item_lines(logs)`. If unreadable, return `([], "; ".join(unreadable))`.
     - k[(ID, agent)] = len of rows per (ID, agent), with no format filter.
     - For each `work/<ID>/request.md` in sorted order: needed = union of range(LOOP_LIMIT + 1, k + 1) over agents. Read request.md with `_read`. If unreadable, the entry is `<ID> (not checked: work/<ID>/request.md unreadable; item 130)`. Otherwise compute missing = needed - allowed and the bad count. Entry text (C2):
       `<ID> (round 4: I2, I3; round 5: I2; no `LOOP_FORM` line in request.md for round(s) 4, 5; <b> Loop limit: line(s) not in the form `LOOP_FORM`; item 130)`
     - Only the parts that apply are printed. Agents are in R1 R2 R3 I1 I2 I3 order, rounds ascending. An item with only bad lines (b > 0, none missing) still gets an entry.
     - IDs with log lines but no request.md are skipped (that is ORPHAN LOG's job).
   - `main()`: right after the `A1 FAIL:` print (L2606):
     - `LOOP LIMIT: <entries joined ", " or none>`, or `LOOP LIMIT: not checked (<not_checked>; item 130)`.
     - Add `or loop_entries or loop_nc` to the exit-1 expression (L2668).
   - `write_log` (L1434). After the existing `elif sent:` block and before `now = ...`:
     - `lines, unreadable = _item_lines(Path("logs"))`. If unreadable, refuse with `--log refused: <files>; round not counted (item 130)`, exit 2.
     - n = (number of rows of (item, agent)) + 1. If n >= LOOP_LIMIT + 1, read request.md with `_read`. If unreadable, refuse (`<why>; round not counted (item 130)`). If n is not in `_loop_allowed(...)[0]`, refuse with 03 step 4's message, with n filled in and the form taken from LOOP_FORM. Exit 2, nothing written.
     - When n <= LOOP_LIMIT, request.md is not read for this check.
   - Module docstring: add a `LOOP LIMIT (item 130, exit 1)` paragraph after the A1 FAIL description. It states: the rule; one line per round; one line covers every step's Nth round; a format check, not proof of who wrote it; only from the person's own words; `person` is case-sensitive; ASCII digits; the date is validated; and known gaps (i) HEAD only (open_branches copies only work/<item>/, L1892-1905), (ii) check_handoff loops with no log line are not counted, (iii) a duplicate same-step line counts as a round (fails safe).
2. tests/test_pipeline_check.py: the tests listed under Tests and checks. Plus one added assert in `test_repo_pipeline_has_no_skipped_items` (L228): `assert "LOOP LIMIT: none" in lines`. That test already fails on this branch (`I3 FAIL: 122`). Its expected failure now also names LOOP LIMIT: 122 until the person acts.
3. .claude/commands/run-item.md L15: the sentence from 03 step 6, with the form text equal to LOOP_FORM.
4. templates/request.md, after L5 (the Waived comment): `<!-- Optional, one per round past 3: Loop limit: round <N> allowed (person, <YYYY-MM-DD>) (item 130). Only from the person's own words. -->`.

Files 3 and 4 are RULE_PATHS. The PR description names them for the person's OK. No edit to work/122 (03 step 7). 05's "For the person" section asks the person to write the round 4 line (and round 5, if they allow it) in work/122/request.md in PR #42 review.

Changes to 03's map (FIT WITH CHANGES):
- C1: F16 (no logs/ dir → `LOOP LIMIT: none`, exit 0: a real zero) and F17 (unreadable request.md with 4 I2 lines → the not-checked entry, exit 1). These are absent-case tests for two Missing-inputs rows that had no fixture.
- C2: the exact entry string above, replacing 03's `...`.
- C3: L5 (unreadable log file, item not sent back, `--log` → exit 2, "round not counted", nothing written), L6 (unreadable request.md with k = 3 → refused), L7 (refusal order: T17's 090 message still wins).
- C4: `test_loop_limit_on_repo_data` (Feasibility pin).
- C5: one LOOP_FORM constant, asserted equal in run-item.md, templates/request.md, the `--log` message and the report entry.
- C6: an existing-fixture audit run before new tests are written (research 3).
- C7: N9b (2026-02-30) and N11 (20261129), from research 1-2.
- C8: 03 c11 asks for F15 (gap ii). It is added with F1-F14.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Order for I2:
- (0) Run 03 step 0 (c): `git fetch origin`, then `python3 scripts/check_pipeline.py`. Paste the output and build on any RULES BRANCH it names.
- (1) Make the code change, then run the full suite before adding new tests (C6). Any newly failing existing test goes in 05 and is fixed only by adding a Loop limit line to that fixture.
- (2) Add the tests below. All are tmp_path fixtures except C4 and the repo test.

Report fixtures, `--today 2026-11-29`. Each asserts `_pick(out, "LOOP LIMIT:")` whole and the exit code:
- F1: 3 I2 lines → `none`.
- F2: 4 → round 4 entry, exit 1.
- F3: 4 lines plus a round 4 line → none.
- F4: 5 lines plus a round 4 line → round 5 entry only.
- F5: 5 lines plus a round 5 line → round 4 entry only.
- F6: Done fixture, I2 x5 after I3 FAIL x3 and 07 `A1 result: FAIL` → rounds 4 and 5.
- F7: I2 4 + I3 4 plus one round 4 line → none.
- F8: R3 x4 → entry.
- F9: the line in 05, not in request.md → entry.
- F10: 3 good + 1 malformed I2 line → entry.
- F11: unreadable log file → `not checked (...)`, exit 1.
- F12: 4 duplicate I2 lines with no send-back → entry.
- F13: another ID's lines are not counted.
- F14 (git, NO_GIT mark): a branch item with 4 lines has no LOOP LIMIT and no BRANCH line for it (gap i).
- F15: R3 with 3 lines plus a 03 naming 2 check_handoff loops → none (gap ii).
- F16: no logs/ dir → none, exit 0.
- F17: unreadable request.md → not-checked entry.
- F18: bad line only (b = 1, no lines needed) → bad-line entry, exit 1.

`_loop_allowed` unit negatives (each with 4 I2 lines, still flagged):
- N1 fenced; N2 indented; N3 in an HTML comment; N3b quoted mid-sentence.
- N4 `(Person, ...)`; N5 `(I2, 2026-11-29)`; N6 `(person)`.
- N7 `round ٤`; N8 `round 04`; N9 `2026-13-45`; N9b `2026-02-30`.
- N10 text after `)`; N11 `20261129`.

N4-N11 assert bad count 1. N1-N3b assert bad count 0, because those lines are never read.

`--log` tests:
- L1: 4th I2 line with no Loop limit line → exit 2, nothing written, stderr holds the form with n = 4.
- L2: same with a round 4 line → 0, written.
- L3: round 5 line only → refused.
- L4: I3 4th line with a round 4 line → written.
- L5: unreadable log file (not sent back) → exit 2, "round not counted (item 130)".
- L6: k = 3 and request.md unreadable → refused.
- L7: T17's shape → the 090 message, not 130's.
- L8: k = 2 → written (no request.md needed).

Rule-text tests:
- `test_loop_form_in_rule_files`: LOOP_FORM appears verbatim in run-item.md and templates/request.md. `_md_lines` drops the template line (state is not "out").
- `test_loop_limit_doc_names_gaps`: the docstring names gaps (i)-(iii) and item 130.

C4 `test_loop_limit_on_repo_data`: on REPO logs, k(122, I2) >= 4, k(122, I3) >= 4, k(002, I1/I2/I3) == 3, k(069, I2) == 3, k(070, I3) == 3, and every ID in entries has some agent with k >= 4. It pins RI-001's dated count without depending on whether the person has added 122's line yet.

Mutants. Runner: item 124's shared runner if it is on HEAD at build time, else a scratch runner with a sha256 check of each worktree file against the build commit and a BASE row that exits 0 and collects the same ids as every row. The `Mutant rows:` marker in 05 and 06 equals the fenced `ROWS <n>` line. Every mutant or probe run sets PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX, and 05 pastes the env-check line. `python3.11 -m py_compile scripts/check_pipeline.py` (RI-008).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Rule header: a round = one LOG_LINE-shaped line of S (`_item_lines`), rounds 4..k need the line in request.md | Files 1, `loop_limit_items`. F1, F2, F10 |
| Rule header: one line for round N covers every step's Nth round | F7, L4 |
| Rule header: format check, not proof; only from the person's own words | docstring paragraph, run-item sentence (Files 1, 3). Silent by design (03 c13) |
| Step 0 (a) ancestry of e320e06 | met (orchestrator fact, above). Restated in 05 |
| Step 0 (b) build one at a time with 124/125/127/128 | Precondition paragraph. I2 re-reads line numbers |
| Step 0 (c) fetch + check_pipeline, build on RULES BRANCH | Tests and checks, order (0) |
| Step 1 LOOP_LIMIT, LOOP_LABEL, LOOP_LINE fullmatch, ASCII digits, `_loop_allowed` "out"/column 0/fromisoformat | Files 1. N1-N11, N9b |
| Step 2 `loop_limit_items`, all six agents, no FROM floor, no LEGACY, entries / not_checked | Files 1. F1-F18, C2 exact string, C4 |
| Step 3 main LOOP LIMIT line after A1 FAIL, not checked never none, exit 1, docstring gaps (i)-(iii) | Files 1. F2, F11, `test_loop_limit_doc_names_gaps` |
| Step 4 `--log` refusal with the form printed, n = k + 1, unreadable refuses | Files 1. L1-L8 (C3 adds L5-L8) |
| Step 5 fixtures F1-F14, N1-N10, L1-L4, mutant table | Tests and checks (all kept, plus C1, C3, C7, C8) |
| Step 6 run-item.md L15 sentence, templates/request.md comment (RULE_PATHS) | Files 3, 4. `test_loop_form_in_rule_files` (C5). PR names them for the person's OK |
| Step 7 no edit to work/122; real run gives one LOOP LIMIT entry; "For the person" note in 05 | Files paragraph; real-repo run pasted in 05; C4 |
| Missing inputs: logs unreadable | F11, L5 |
| Missing inputs: logs folders missing | F16 (C1) |
| Missing inputs: request.md unreadable | F17 (C1), L6 |
| Missing inputs: request.md missing | DROPPED: no new code; covered by existing listing (L2518) and `--log` request.md refusal (item 047) tests |
| Missing inputs: Loop limit line absent / malformed / bad date | F2, N4-N11, F18 |
| Missing inputs: invalid HH:MM still counted | F10 variant: the malformed line uses `99:99` time, still counted |
| Missing inputs: open-branch logs | F14 |
| Missing inputs: unlogged loops | F15 |
| Self-check c1-c13 | c1 F1/F2; c2 F4/F5/L3; c3 F7/L4; c4 F9/N1-N3b; c5 N4-N11; c6 F10; c7 F8; c8 F11; c9 F14; c10 L1; c11 F15; c12 F12; c13 docstring |
| Removed rows 58, 59 (team writes 122's line) | DROPPED: removed by R3; this item writes no line for 122 |
| request.md Done: "122's round 4 (and any round 5) carries the line" | DROPPED for this build: only the person may write it (03 rows 58-59). 05 "For the person" asks for it; LOOP LIMIT: 122 stays until then |
| Rule the person follows (item 001 clause) | run-item.md L15 is updated in the same plan (Files 3); no strategy rule changes |

## Guardrail tests
- Feasibility: round >= 4 needs a line (1 of 130 IDs, 122, measured 2026-11-29) → `test_loop_limit_on_repo_data` (C4) pins the k counts. F1/F2 pin the 3/4 boundary.
- Missing inputs: logs unreadable → F11, L5. No logs dir → F16. request.md unreadable → F17, L6. Loop limit line absent → F2. Malformed → N4-N11, F18.
- Compound checks: one mutant per conjunct:
  - `_loop_allowed` (state == "out" AND startswith(LOOP_LABEL) AND LOOP_LINE.fullmatch AND fromisoformat ok): drop "out" → N1 or N3; startswith → `in` → N3b; fullmatch → match → N10; fullmatch → search → N10 with a leading word; fromisoformat dropped → N9.
  - `loop_limit_items` needed range (k >= LOOP_LIMIT + 1 AND N <= k): `>= 5` → F2; only round k → F5; union → max over one agent → F8 with I2 3 + R3 4.
  - `write_log` (n >= LOOP_LIMIT + 1 AND n not in allowed): first conjunct dropped → L8; second dropped → L2.
  - `main` exit (loop_entries OR loop_nc): each dropped → F2, F11.
- Info rows: none. The real-repo run in 05 is checked against 03 step 7 ("exactly one LOOP LIMIT entry: 122, round 4: I2, I3"). A different measured result is a Deviation that sends 03 back to R3.
- Guard flags: none. No guard-flag tuple is added.
- Mutant ids: m-ge5, m-gt4, m-only-k, m-any-N, m-d-digit, m-match, m-search, m-no-out, m-in-not-startswith, m-icase-person, m-no-fromiso, m-format-filter, m-union-to-one, m-no-exit1, m-no-exit1-nc, m-no-log-refusal, m-log-n-ge-dropped, m-log-allowed-dropped, m-unreadable-pass, m-req-unreadable-pass, m-order-before-090. I2/I3 copy the count from the runner's ROWS line.

## Expected result
- `python3 -m pytest -q`: all new tests pass. The only failure is `test_repo_pipeline_has_no_skipped_items`, whose output names `I3 FAIL: 122` and `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, as before plus the new line.
- `python3 scripts/check_pipeline.py` on this branch prints exactly one entry: `LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)`. It exits 1.
- `--log I2 122 "<fields>"` is refused (round 5) until the person's lines exist.
- Every listed mutant is killed by a named test or stated EQUIVALENT with a measured reason.
- `python3.11 -m py_compile` is clean.

Log fields: FIT WITH CHANGES | 4 files planned
