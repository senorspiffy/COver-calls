# 04 Build plan - 122
Fit verdict: FIT WITH CHANGES

Input: work/122/03-handoff.md (Status: READY, check_handoff PASS 70 -> 59/10/1). Branch daily-fixes/2026-11-28, built on PR #41 (RULES BRANCH). I1 has no shell: every count below is from Read/Grep on 2026-11-28 or is marked "I2 measures".

Fit: process/test-only item (scripts/, tests/, templates/, .claude/agents/). The ~$3k account limits and the 001 trading rules are not touched; no rule the person follows changes. It fits the existing code: it copies the 097 Scratch dir block (`scratch_dir_problems` + the `SCRATCH_FROM` block in `incomplete()`), which already reads 05 and 06 per file with `_read`, `_md_lines`, `_rule_seen` and `unsure`. It conflicts with nothing built, but it changes what every fixture 05/06 at ID >= 124 must hold (change C1 below). Without C1 the build breaks the suite.

Build order on this branch is one item at a time: 123, 119, 120, 121, then 122. Items 120 and 121 also edit scripts/check_pipeline.py, and 120 adds a line to templates/build-plan.md. So I2 re-reads at build time: `len(SITE_ROWS)` and its rows, the `incomplete()` SCRATCH and verdict blocks, the `SE_CASES` list, and templates/build-plan.md. I2 finds every place by function or constant name, never by the line numbers in this file or in 03.

Steps 4 and 5 change templates/ and .claude/agents/ (RULE_PATHS). They need the person's OK in PR review. I2 builds them on the branch and the PR description names them.

## Changes to 03 (why FIT WITH CHANGES)
- C1 (edge case R3 missed: the existing fixtures). The check fires for every 05/06 at ID >= 124. Most fixtures in tests/test_pipeline_check.py use IDs >= 124: `_suite_item` defaults to 151, `RH_ID` is 150, and there are literal 131/150 fixtures. `_item`, `_suite_item`, `_batch_item` and the tests/test_real_data_field.py fixture write 05/06 through `_scratch_line` (10 call sites, Grep). Without a marker line every such test gains `05 has no 'Mutant rows:' line (item 122)`, and the exact `inc == ...` asserts fail. Also, the gate tests write a fake rule file with no `MUTANT_ROWS_FROM`, so they would gain RULE NOT SEEN pairs (for example L5805 `RULE NOT SEEN: none`). Fix: a helper `_mutant_line(item)` returns `Mutant rows: none (fixture)\n` for a numeric ID >= 124 and "" otherwise. `_scratch_line(step, item)` returns its own line plus `_mutant_line(item)`, and its docstring says so (item 122). This mirrors how 097 added `_scratch_line`. The check fires only when it finds problems, so a good fixture never reaches `_rule_seen` and adds no RULE NOT SEEN pair. I2 then fixes the remaining hand-written fixtures one by one (see Tests, T0).
- C2 (line numbers). `_md_lines` removes HTML comments before it splits lines, so a multi-line comment above a marker would shift any "line <L>" in the message. Today there are 0 such comments in work/*/0[56]-*.md: Grep `^[^>]*<!--[^>]*$` found 0 lines. The shift is still possible. So entries name the marker by its order in the file, not by a line number. "on line <L>" becomes "(marker <i>)" and "under line <L>" becomes "under marker <i>", with i 1-based over the count markers. The texts are listed in step 1.
- C3 (ASCII digits, RI-008 and the 105 note). Python's `\d` also matches non-ASCII Unicode digits. MUTANT_ROWS_LINE uses `[1-9][0-9]*` and ROWS_LINE uses `ROWS ([0-9]+)(?: .*)?`. A pair is compared as int(n_i) != int(ROWS_i) ("ROWS 057" equals marker 57). The real line `ROWS 57 OK 57 DEVIATION -` still matches (115/05 L422).
- C4 (unreadable file). 03 points to "the existing 089 entry". For 05 that entry only exists when the Suite block runs, which needs a good I2 line. So the new block writes its own entry, as 097 does: `<step> mutant rows not checked (<why>; item 122)`. A missing 05/06 gives no entry, because classify reports it (097 rule).
- C5 (shallow-clone branch, RI-014 and the item 101 pattern). The new `elif unsure(step)` branch gets SE_CASES rows `mutant05` and `mutant06`. Each row removes the fixture's `Mutant rows:` line with `_se_line`. Both run in shallow and no-git modes, and the RH_ID cutoff loop adds `cp.MUTANT_ROWS_FROM`.
- C6 (06 quoting 05). If I3 pastes 05's runner output or 05's `ROWS` line inside a fence in 06, that 06 has an extra ROWS line and is flagged, which is correct. The i3 sentence says so: 06's marker counts I3's own runner only, and another step's ROWS line is quoted in prose, never in a fence.
- C7 (extra fixtures for conjuncts 03 left without one): (t) `none ()`, (u) no delimiter row, (v) non-ASCII digit, (w) escaped pipe in the first cell. Listed below.

## Extra research (with sources)
1. GFM tables, re-fetched 2026-11-28 (https://github.github.com/gfm/#tables-extension-):
   - "The table is broken at the first empty line, or beginning of another block-level structure."
   - Example 202: a line with no pipes right after the rows "is still parsed as a row" until the blank line.
   So a table body is not just the lines that start with `|`. A non-pipe line right under the table renders as an extra row, which a pipe-only count would miss. Rule e already refuses that shape (fixture p: "not followed by a table"), which confirms 03's choice to require a blank line or EOF after the body.
   - The spec also says: "The header row must match the delimiter row in the number of cells. If not, a table will not be recognized" (Example 203).
   The check does not test that cell count. It stays a known gap in the docstring. The check still proves that the marker, the lines and ROWS agree, but GitHub would show such a table as a paragraph.
2. CPython `re` (https://docs.python.org/3/library/re.html): for str patterns `\d` matches "any Unicode decimal digit", so it is wider than [0-9]. This is behind C3. 03 already re-fetched this page for fullmatch.
3. Repo-local, read for C1/C5: tests/test_pipeline_check.py `_scratch_line` L26-L29, `_item` L37-L68, `_suite_item` L3747-L3757, S7 template test L3818-L3827, `SE_CASES` L5515-L5520, the cutoff loop L5532, the 097 tests L5681-L5809, `SITE_ROWS` L6179-L6223, census L6246-L6263. Also scripts/check_pipeline.py `scratch_dir_problems` L994-L1013 and the SCRATCH block L1193-L1210. All by Read on 2026-11-28, before 123/119/120/121 are built, so I2 re-reads them.

## Files to create/change
1. scripts/check_pipeline.py
   - Constant `MUTANT_ROWS_FROM = 124`, after `ROUND_BUILD_FROM`, with a comment: "Item 122 (RI-006): from this ID on 05 and 06 state their mutant-table row count on a `Mutant rows:` line that matches the table under it and the runner's fenced `ROWS <n>` line. It is a numeric floor above every item in work/ on 2026-11-28 (work/ ends at 123, which is open)."
   - `MUTANT_ROWS_VALUE = re.compile(r"[1-9][0-9]*|none \(.*\S.*\)")`, `ROWS_LINE = re.compile(r"ROWS ([0-9]+)(?: .*)?")` and `TABLE_DELIM = re.compile(r"\|(?:\s*:?-+:?\s*\|)+\s*")`, each used only with `.fullmatch` (RI-012).
   - `mutant_rows_problems(text, step)` returns a list of entries, [] when good. It runs rules a-h of 03 on `_md_lines(text)[0]`, with C2's texts:
     - b `<step> has no 'Mutant rows:' line (item 122)`
     - c `<step> 'Mutant rows:' value '<v>' is not a count or none (<reason>) (item 122)`, one per bad marker. When b or c fires, return only those.
     - d `<step> has 'Mutant rows: none' and mutant rows (item 122)`
     - e1 `<step> 'Mutant rows: <n>' (marker <i>) is not followed by a table (item 122)`
     - e2 `<step> 'Mutant rows: <n>' (marker <i>), table has <m> body rows (item 122)`
     - f `<step> table under marker <i> repeats id(s) <ids> (item 122)`, with the ids sorted and joined by ", ".
     - h1 `<step> has <k> 'Mutant rows:' count line(s) and <r> fenced ROWS line(s) (item 122)`
     - h2 `<step> 'Mutant rows: <n_i>' (marker <i>) but ROWS line <i> says <ROWS_i> (item 122)`
     Entries come out in marker order: e1/e2/f for each marker, then h. The first cell of a row is split on `|` not preceded by `\` (`re.split(r"(?<!\\)\|", row)[1].strip()`).
     The docstring states the known gaps: header and delimiter cell counts are not compared (GFM Example 203); it is a consistency check, not proof the runner printed the line (02 AGAINST 1); BUILD is never a row.
   - In `incomplete()`, a new block right after the SCRATCH block and before the verdict block:
     `if int(item_dir.name) >= MUTANT_ROWS_FROM:` then, for 05 and 06: skip a missing file; on `_read` failure write C4's entry and continue; get `problems = mutant_rows_problems(body, step)`; if there are problems, gate exactly as SCRATCH does: `_rule_seen(item_dir, step, "MUTANT_ROWS_FROM", env)`. A False result appends `(ID, step, sha7, "MUTANT_ROWS_FROM", "122", "no Mutant rows check")` to not_seen. `elif unsure(step)` moves the problems to unchecked. Otherwise `missing += problems + ([sha7] if seen is None and sha7 else [])`.
     This is one compare site (k = 1).
   - Docstrings: add an "Item 122 (RI-006)" paragraph to the module docstring, after the 082 paragraph, giving the rule, the cutoff, the gate and the RULE NOT SEEN text `judged by no Mutant rows check`. Add one sentence to the `incomplete()` docstring, in the 097 style, and add Mutant rows to its list of unchecked entries.
2. tests/test_pipeline_check.py: the helper (C1), the T0-T9 tests below, `SITE_ROWS` + 1 row, `len(SITE_ROWS) == old + 1`, SE_CASES + 2, and the cutoff loop + `MUTANT_ROWS_FROM`.
3. templates/build-report.md: under `## Test output (pasted, not summarized)`, after the Suite line, add the column-0 line `Mutant rows: <n from the runner's fenced ROWS line; or none (<reason>)>` and one prose sentence that does not start with the label. The sentence says: one marker per mutant table, then a blank line, then the table; paste the runner output whole in a fence with its `ROWS <n>` line; BUILD (unmutated) is not a row; leave a blank line after the table; write the label in backticks in prose (item 122).
4. templates/verification.md: the same line and sentence under `## Tests re-run (output)`. The sentence adds: the marker counts I3's own runner only, and 05's ROWS line is quoted in prose, never in a fence (C6).
5. templates/build-plan.md: one bullet under `## Guardrail tests`: "- Mutant ids: list the ids only, never a typed total; I2/I3 copy the count from the runner's ROWS line (item 122)". I2 re-reads the file after 120's line lands, keeps 120's line, and adds this bullet as a separate line.
6. .claude/agents/i2-builder.md: one sentence next to the `Scratch dir:` sentence (the mutant/probe bullet before step 3). The runner prints `ROWS <n>` (the rows it ran, BUILD excluded) inside the pasted runner-output fence; n is copied onto the `Mutant rows:` marker; a mutant count is never typed; `Mutant rows: none (<reason>)` when no mutant ran (item 122).
7. .claude/agents/i3-verifier.md: the same sentence in step 3, plus C6's clause.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117).

- T0 (fixture census, C1). In the scratch worktree, I2 first builds the check without the helper and runs the full suite, then adds the helper and runs again. 05 pastes both pytest summary lines (N0 failed, N1 failed). After the helper, every remaining new failure must be a fixture that writes 05/06 by hand at ID >= 124 or reads a template. Each one is fixed by adding `_mutant_line` or by updating its expected text, and 05 lists them all. The planned expected change is S7 (`test_unfilled_template_suite_line_is_incomplete`): its want gains `; 05 'Mutant rows:' value '<template placeholder>' is not a count or none (<reason>) (item 122)`, with the placeholder taken from the template text the way the test already takes `holder`. No assert is weakened or deleted.
- T1 `test_mutant_rows_fixtures[a..w]`: `mutant_rows_problems` called directly on texts (a)-(p), (r), (s) from 03 plus (t)-(w):
  - (t) `Mutant rows: none ()` -> rule c only
  - (u) marker 2, then three `|` lines and no delimiter row -> e1
  - (v) `Mutant rows: ٣` (U+0663) -> rule c only
  - (w) marker 3, first cells `S1\|a`, `S1\|b`, `S2`, `ROWS 3` -> []
  Each case asserts the whole list exactly, using C2's texts. (q) runs with step "06".
- T2 `test_mutant_rows_incomplete_05_06`: `_rh_item` with the fixture marker line replaced, through `_rh_inc`. Shape (b) in 05 gives exactly `INCOMPLETE: 150 (05 'Mutant rows: 24' (marker 1), table has 23 body rows (item 122))`, and shape (f) in 06 gives the 06 entry. Both exit 1.
- T3 `test_mutant_rows_cutoff_boundary[FROM|FROM-1]`: shape (f) at 124 gives INCOMPLETE; at 123, `INCOMPLETE: none`. The 123 fixture must clear every other cutoff (123 >= 99), so only this cutoff decides it.
- T4 `test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen|G-seen]` (NO_GIT, the 097 pattern): with no constant, `RULE NOT SEEN: 150 (05 added in <sha7> without MUTANT_ROWS_FROM (122): judged by no Mutant rows check; item 084)` and `INCOMPLETE: none`; with it, the entry and `RULE NOT SEEN: none`. I2 copies the fake rule-file line list from the current SCRATCH gate test plus `SCRATCH_FROM = 97` and `ROUND_BUILD_FROM = 99`, so only MUTANT_ROWS_FROM is missing.
- T5 missing inputs:
  - an unreadable 05 (`b"Mutant rows: \xff\n"`) gives C4's entry plus the UNREADABLE line, exit 1
  - a 01-04-only item gives no Mutant entry
  - `env="no git"` stays strict (the entry is returned)
  - SE_CASES `mutant05`/`mutant06`, shallow and no-git (4 params)
- T6 replays (03 step 3), each through `mutant_rows_problems` on a text built from the real file read at test time:
  - r1: work/114/05-build-report.md with `Mutant rows: 24\n\n` inserted above the 23-row table gives exactly [e2 "table has 23 body rows", h1 "1 ... and 0 fenced ROWS"].
  - r2: work/115/05-build-report.md with `Mutant rows: 57\n\n` above the 57-row table gives [].
  The insert point is found by text (the table header line), not by line number, and the test asserts that header appears exactly once.
- T7 template and agent pins: the template line appears exactly once in build-report.md and verification.md (`.splitlines().count`). No other line in the two templates starts with `Mutant rows:`. The i2/i3 sentence (a fixed phrase containing `ROWS <n>` and `(item 122)`) appears once in each agent file. build-plan.md holds the item 122 bullet once.
- T8 census: a SITE_ROWS row `("MUTANT_ROWS@incomplete", "incomplete", "MUTANT_ROWS_FROM", f"{_PC}::test_mutant_rows_cutoff_boundary[FROM]", f"{_PC}::test_mutant_rows_cutoff_boundary[FROM-1]")`. `len(SITE_ROWS) == old + 1`, where old is the value I2 reads at build time (17 today; 120/121 may add rows). `test_from_site_census_kill_ids` must collect both ids.
- T9 mutants, in I2's scratch worktree with the RI-015 env line pasted above the results. The mutant table in 05 uses the new form itself: a `Mutant rows: <n>` marker, a blank line, the table, and the runner's fenced `ROWS <n>`. Each mutant must fail its named test (assert or crash):
  - m1 e2 `!=` -> `==` : (b)
  - m2 rule b removed : (f)
  - m3 h1 length check removed : (d)
  - m4 ROWS read from "out" lines too : (m)
  - m5 ROWS `.fullmatch` -> `.search` : (n)
  - m6 rule f removed : (l)
  - m7 blank/EOF-after-body rule removed : (p)
  - m8 rule d removed : (h)
  - m9 `>=` -> `>` at the cutoff : T3[FROM]
  - m10 gate removed (always strict) : T4[G-not-seen]
  - m11 b/c early return removed : (e)
  - m12 `\S` in the none reason dropped : (t)
  - m13 delimiter-row check removed : (u)
  - m14 `[0-9]` -> `\d` in the marker value : (v)
  - m15 first-cell split on every `|` : (w)
  - m16 site-local `MUTANT_ROWS_FROM - 1` : T3[FROM-1]
  - m17 `elif unsure` branch removed : SE mutant05-shallow
  That is 17 rows, so the expected marker is `Mutant rows: 17`. If I2 changes the set, the runner's ROWS line decides the number, not this plan.
- T10 real repo after the build: `python3 scripts/check_pipeline.py` exit 0, `INCOMPLETE: none`, RULE NOT SEEN only 083 (the real-repo test stays green). Then the full suite, `python3 -m pytest -q`, with the Suite line copied from its output.
- T11 (03 step 8): I3 pastes the `mutant_rows_problems` output for 122's own 05 and 06. Both must be []. 122 < 124, so check_pipeline does not check them itself.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map 1: constant, regexes, function, call in incomplete() for 05/06, `_rule_seen` + `unsure` gate, docstring | Files 1; T3, T4, T5. The gate is modelled on SCRATCH (per file) rather than SUITE (05 only), because the check reads both files |
| Rule a: column-0 "out" marker; value is a count or `none (<reason>)` | Files 1 MUTANT_ROWS_VALUE (C3: `[1-9][0-9]*`); T1 (g), (o), (s), (t), (v) |
| Rule b: no marker entry | Files 1 text b; T1 (e), (f); m2 |
| Rule c: invalid value entry | Files 1 text c; T1 (o), (s), (t), (v); m12, m14 |
| Order: b/c return alone | Files 1; T1 (e), (o); m11 |
| Rule d: none plus rows | Files 1 text d; T1 (h); m8 |
| Rule e: header, delimiter, body, blank/EOF; count m vs n | Files 1 e1/e2 (C2: marker ordinal, not line number); T1 (b), (i), (p), (u); m1, m7, m13 |
| Rule f: distinct first cells, unescaped pipe | Files 1 text f; T1 (l), (w); m6, m15 |
| Rule g: ROWS = "in" lines, stripped fullmatch | Files 1 ROWS_LINE (C3: `[0-9]+`, int compare); T1 (m), (n); m4, m5 |
| Rule h: k vs r, pairwise n_i vs ROWS_i | Files 1 h1/h2; T1 (c), (d), (j), (k), (r); m3 |
| Unreadable 05/06 never a pass | Changed (C4): own entry `<step> mutant rows not checked (<why>; item 122)`, because 089's 05 entry exists only on the Suite path; T5 |
| Fixtures (a)-(s) | T1 (a)-(p), (r), (s) directly; (q) as T1 with step 06 and T2 through incomplete() |
| Boundary tests 124 / 123 / RULE NOT SEEN | T3, T4 |
| Map 2: SITE_ROWS + k, `len == old + k` | T8, k = 1 (one compare site); I2 re-reads old at build time |
| Map 3: replays r1, r2 | T6 |
| Map 4: templates build-report, verification, build-plan | Files 3, 4, 5; T7; S7 update in T0 |
| Map 5: i2, i3 sentences | Files 6, 7; T7. The i2 sentence goes next to the Scratch dir sentence, which is the mutant bullet before step 3; i3 step 3 |
| Map 6: mutants m1-m10, RI-015 env line | T9 m1-m10, plus m11-m17 for the conjuncts added here |
| Map 7: real repo run | T10 |
| Map 8: guardrail proof; consistency-not-provenance limit; I3 pastes 122's own output | T6 r1 in 05; docstring gap; T11 |
| Missing inputs table (7 rows) | Guardrail tests, Missing inputs below |
| Decisions Q1 (one marker per table, pairing in file order, 114 shape INCOMPLETE) | Files 1 rule h; T6 r1 |
| Q2 BUILD never a row | Files 3, 4, 6, 7 text; docstring |
| Q3 04 states no total, no script check of 04 | Files 5 bullet. This 04 lists ids and states 17 only as the expected marker, which the runner's ROWS overrides |
| Q4 cutoff 124, gated like SUITE | Files 1; T3, T4. The cutoff is unchanged |
| Q5 logs/audit out of scope | DROPPED: out of scope (follow-up F-c) |
| Q6 completed 114/115 not edited | Plan edits no work/114 or work/115 file; T6 reads them only |
| Follow-ups F-a..F-d | DROPPED: out of scope per 03, not opened |
| Notes for I1: build order, re-read by name; RULE_PATHS need person's OK | Header of this file; Files 3-7 |
| (I1 additions) C1, C5, C6 | Files 2; T0, T5, T7 |

No 001 rule (slack, tolerance, cap) is changed, so no rule text update is needed.

## Guardrail tests
- Feasibility: cutoff `MUTANT_ROWS_FROM = 124` -> T3 at 124/123. Count: 0 of 0 real 05/06 at ID >= 124 (03, Glob work/12[4-9]*: none, 2026-11-28); the real-repo test pins `INCOMPLETE: none` (T10).
- Feasibility: ROWS_LINE -> T6 r2. Count: 1 of 1 real ROWS line matches (115/05 L422).
- Feasibility: marker label -> T10. Count: 0 existing `Mutant rows` lines in the repo (03 Grep).
- Feasibility: table shape -> T6 r1/r2. Counts: 0 pipe-less delimiter rows and 0 indented table lines in any 05/06 (03 Grep); 0 multi-line HTML comment openers in 05/06 (I1 Grep, C2).
- Feasibility: fixture IDs -> T0. Count: 10 `_scratch_line` call sites cover the helper fixtures. Hand-written fixtures at >= 124 are not counted here (I1 has no shell). I2 measures N0/N1 and lists each fix.
- Missing inputs:
  - marker absent -> T1 (f), T2 06
  - marker value unfilled, 0, blank reason -> T1 (s), (o), (t)
  - table absent under a marker -> T1 (i), (u)
  - fenced ROWS absent -> T1 (d), T6 r1
  - 05/06 unreadable -> T5 C4 entry
  - 05/06 absent -> T5 no entry
  - git anchor absent (no git, shallow, failed) -> T5 no-git strict, SE shallow/no-git, T4
  - runner never ran -> T1 (g) `none (docs only)`
- Compound checks: one mutant per conjunct of `mutant_rows_problems` and of the `incomplete()` block (scripts/check_pipeline.py, found by name): the 17 rows in T9, each with the fixture it fails. None is declared equivalent. If I2 finds one, 05 states the reason and a pin test, the same way the S7 row in SITE_ROWS does.

## Expected result
- An 05/06 at ID >= 124 is INCOMPLETE (exit 1) in any of these cases: its `Mutant rows:` count differs from its table's body rows (the 114 error, T6 r1), the count differs from the runner's fenced `ROWS` line, it has no marker, or a marker has no table under it. Exactly the entry texts in Files 1 appear.
- 0 real items change status today: `check_pipeline.py` exit 0, `INCOMPLETE: none`, RULE NOT SEEN only 083.
- The full suite passes, with these changes:
  - the new tests: T1 23 params, T2 2, T3 2, T4 2, T5 3 + 4 SE params, T6 2, T7 about 5
  - SITE_ROWS old + 1
  - S7's expected text extended
  - no test removed and no assert weakened
- 05 carries its own mutant table under `Mutant rows: <n>` with n equal to its fenced `ROWS <n>`. I3's T11 output for 122's 05 and 06 is [] for both.
- The template and agent edits are in the PR for the person's OK.

## Recurring issues checked
Open/ESCALATED entries (item 013):
- RI-001 (ESCALATED): every filter has a dated count (Guardrail tests, Feasibility). The fixture-ID filter I1 found (C1) has a measured count of call sites, and I2 measures the rest (T0); nothing is asserted as "always".
- RI-014 (OPEN): no new git call. The gate reuses `_rule_seen` and `unsure`, and the new `elif unsure` branch has shallow and no-git tests (C5).

Also checked:
- RI-006: this item; this file types no total without its source. 17 is the expected marker, and the ROWS line overrides it.
- RI-002: Missing inputs; a missing table is never 0 rows.
- RI-012: fullmatch only; negatives (n), (v).
- RI-015: T9 env line.
- RI-008: C3 ASCII digits; no 3.11-only syntax planned.
- RI-010: the agent text is backed by the check.
- RI-007: Scope FULL.

Log fields: FIT WITH CHANGES | 7 files planned
