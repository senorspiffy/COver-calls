# 03 Research hand-off - 122
Status: READY
## Fact check
R3 has no shell (tools: Read, Write, Glob, Grep, WebSearch, WebFetch). Repo facts were re-read with Read (line numbers as Read printed them) and Grep on branch daily-fixes/2026-11-28. Every external URL in 01 and 02 was re-fetched with WebFetch on 2026-11-28; non-English quotes were checked against the original-language text WebFetch returned.

| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: 114/05 kill table has 23 body rows, L128-L150 | work/114/05-build-report.md L126-L150 (Read) | VERIFIED | 150 − 128 + 1 = 23; ids I3b, I3c, B5, I3e, B1, B2, B3 (7) + S1-S16 (16) |
| 01 F1: "Count: 21 of 24 rows killed, 3 equivalent" (L157) is wrong on both numbers; the table shows 20 killed + 3 equivalent | 114/05 L141, L145, L149, L157 | VERIFIED | S7, S11, S15 are the 3 equivalents; 23 − 3 = 20 |
| 01 F2: 114's I2 runner printed no `ROWS` line; output is per-row lines then `RESTORED` | 114/05 L186-L255 | VERIFIED | L254 is the RESTORED line; no ROWS line in the fence |
| 01 F3: 115's I2 runner printed `ROWS 57 OK 57 DEVIATION -`, restated at L304 | work/115/05-build-report.md L304, L422 | VERIFIED | |
| 01 F3: 115/05 measured table is L241-L297 = 57 rows | 115/05 L239-L297 | VERIFIED | 297 − 241 + 1 = 57 |
| 01 F3: that is the only `ROWS n` runner line in the repo; `ROWS = 300` in tests/test_missing_inputs.py L28 is unrelated | Grep `^\s*ROWS \d` over repo: 1 hit (115/05 L422); Grep `\bROWS \d`: 115/05 L304, L422 and 122's own 01/02 only; test_missing_inputs.py L28 | VERIFIED | |
| 01 F4: A1's F-2 names 114/04, 114/05, 114/06 and 115/04 | logs/audit/2026-11-28-115.md L88-L89, L106-L108 | VERIFIED | |
| 01 F4: the typed 24 appears 10 times: 114/04 L73, L108, L115, L153; 114/05 L157, L273; 114/06 L10, L134; 114/07 L4; 115/04 L106 | Grep `24` over work/114/0[4-7]-*.md; Grep `24 rows` over work/115 | VERIFIED | 4 + 2 + 2 + 1 + 1 = 10 |
| 01 F5: 114/04 L73 lists exactly 23 ids next to "24 rows" | work/114/04-build-plan.md L73 | VERIFIED | 7 named + S1-S16 = 23 |
| 01 F6: 115's I2 caught it (Deviation 1) and 115's I3 confirmed it by hand count of 114/05 L128-L150 | 115/05 L442; work/115/06-verification.md L23 | VERIFIED | |
| 01 F6: 115's I3 compared its runner with 05's by script (`57 57`, `rows differing: none`), a run-vs-run compare, not count-vs-table | 115/06 L190 | VERIFIED | |
| 01 F7: mutant runners are per-agent scratch files (114 I2 mut.py, 114 I3 run.py + i3plug.py, 115 I2 mut.py, 115 A1 mut.py) | 114/05 L109; 114/06 L80; 115/05 L306; logs/audit/2026-11-28-115.md L13 | VERIFIED | |
| 01 F7: scripts/ holds 7 scripts and no mutant runner; "mutant" appears only in check_pipeline.py L225, L230 docstring | Glob scripts/**/*.py (7 files); Grep `(?i)mutant` in scripts/ (2 hits) | VERIFIED | |
| 01 F8: 21 mutant-table headers of the forms ID/Id/Mutant/Row in 05/06 of items 087-117 | Grep `^\| ?(Id\|ID\|Mutant\|Row\|M#\|Mut)\b` over work/*/0[56]-*.md: 21 lines | VERIFIED | |
| 01 F8: one file can hold two tables (114/05 L126 + L171; 115/05 L208 + L239), so the mutant table cannot be inferred from header text | same Grep; 114/05 L171-L182; 115/05 L206-L233 | VERIFIED | |
| 01 F9: no mutant-count field in build-report.md or verification.md; 05 has `Suite:` L11 and `Scratch dir:` L2; 06 has `Scratch dir:` L5, `Recurring issues checked:` L13, `check_pipeline line:` L15; build-plan.md L14 has the Compound checks line | templates/build-report.md, verification.md, build-plan.md (Read) | VERIFIED | |
| 01 F10: check_handoff.py counts `\|` lines minus header and delimiter, minus rows starting `\|-` | scripts/check_handoff.py L47-L50, L116-L117 | WRONG | Fixed: the filter is `re.match(r"^\|\s*-", r)`, so it drops any row whose first cell starts with `-` after optional spaces (not only `\|-`), and it counts every `\|` line in the `## Fact check` section, not one table. The new check must not copy this: it binds to one marked table (map step 1, rule e) |
| 01 F10: 082's Suite check: exactly one column-0 `Suite:` line outside fences/comments, equal as a whole string to the last I2 tests field, INCOMPLETE otherwise, gated by 084's _rule_seen | scripts/check_pipeline.py L130-L136, L460-L462, L987-L991, L1136-L1158 | VERIFIED | |
| 01 F11: `_md_lines` gives each line a state "out", "mark" or "in" after dropping HTML comments | check_pipeline.py L689-L709 | VERIFIED | It returns a tuple (rows, open_at_end); callers take `[0]` (L990) |
| 01 F12: a new `*_FROM` cutoff needs a new SITE_ROWS row with two boundary tests, and `len(SITE_ROWS) == 17` changes | tests/test_pipeline_check.py L6179-L6223 (17 rows counted), L6227-L6251 | WRONG | Fixed: `_from_sites` keys on (top-level function, NAME) per ast.Compare, so the census needs one row per comparison site of the new constant (1 if one compare covers both 05 and 06; 2 if each file has its own). 17 is today's value; items 120/121 also edit check_pipeline.py on this branch and build one at a time, so I2 re-reads `len(SITE_ROWS)` at build time and writes old + k |
| 01 F12: test_from_values pins 7 cutoffs by value | tests/test_pipeline_check.py L6148-L6152 | VERIFIED | (41, 45, 76, 87, 90, 70, 71); later cutoffs (ROUND_HEADING, SCRATCH, ROUND_BUILD) are not in it |
| 01 F13: I1 has no shell, so 04 is written before any runner exists and cannot paste a `ROWS` line | .claude/agents/i1-reviewer.md L4 | VERIFIED | |
| 01 F14: work/119-123 contain only request.md, so a cutoff at 122 or above leaves no in-flight 05/06 unchecked | Glob work/1{19,20,21,22,23}/*; tests/test_pipeline_check.py L245-L248 | WRONG | Fixed: all five have 01-research.md and 120-123 have 02-improvements.md; none has 04, 05 or 06 (highest 05/06 is 118). A cutoff of 122 is not safe: 123 is open, and if its 05 is committed before the constant exists, `_rule_seen` lists it in RULE NOT SEEN, which breaks the real-repo pin that RULE NOT SEEN is exactly {083} (L245-L248). Use 124, the floor above every item in work/ (Glob work/12[4-9]*: none) |
| 01 F15: a GFM table "is broken at the first empty line, or beginning of another block-level structure" | https://github.github.com/gfm/#tables-extension- | VERIFIED | |
| 01 F16: a pipe inside a cell is escaped `\|`, also inside inline spans | https://github.github.com/gfm/#tables-extension- | VERIFIED | Spec words: "including inside other inline spans" |
| 01 F16: leading/trailing pipes optional; body rows may vary in cell count (short rows padded, extra cells ignored) | https://github.github.com/gfm/#tables-extension- ; GitHub docs (fr) | VERIFIED | GFM says edge pipes are "recommended"; GitHub fr docs: "facultatifs" |
| 01 F16: every 05/06 table uses leading pipes | Grep `^ {0,3}:?-+:?\s*\|` (delimiter row without leading pipe) over work/*/0[56]-*.md: 0; Grep `^\s+\|.*\|`: 0 | VERIFIED | R3 widened R1's "every table I read" to all 05/06 files: 0 pipe-less delimiter rows, 0 indented table lines |
| 01 F17: fence content is literal text; closer is the same char, at least as many, then only spaces/tabs | https://spec.commonmark.org/0.31.2/#fenced-code-blocks | VERIFIED | |
| 01 F18: `re.fullmatch` matches only "if the whole string matches the regular expression pattern" | https://docs.python.org/3/library/re.html | VERIFIED | |
| 01 F18: check_pipeline's SUMMARY_LINE is anchored | check_pipeline.py L510-L518 | VERIFIED | It is used with `.match` (anchored at the start), not fullmatch; R1 said anchored |
| 01 F19: pytest writes JUnit XML with `--junit-xml=path`; A1's 115 runner used junit XML, the 114/115 I2 runners a hook plugin | https://docs.pytest.org/en/stable/how-to/output.html ; logs/audit/2026-11-28-115.md L45-L46; 114/05 L115 | VERIFIED | |
| 01 F20: the pytest output docs page has no mutation-testing feature | https://docs.pytest.org/en/stable/how-to/output.html | VERIFIED | |
| 01 F20: third-party pytest plugins for mutant counts (marked UNVERIFIED, not searched) | none | UNSUPPORTED | Removed (not needed for the map) |
| 01 Numbers: 114/05 M-form table L173-L182 = 10 rows (M82-M88 = 7, M73-M75 = 3) | 114/05 L171-L182 | VERIFIED | 182 − 173 + 1 = 10 |
| 01 Numbers: 115's 57 = 24 new + 23 (114) + 10 M-forms; 115/04 implied 58 | 115/05 L241-L297, L442; 115/04 L106 | VERIFIED | 8 + 4 + 7 + 5 = 24; 24 + 23 + 10 = 57; 24 + 24 + 10 = 58 |
| 01 Numbers: A1's F-2 named 4 files; the full list adds 114/04 L115, 114/05 L273, 114/06 L10, 114/07 L4 | logs/audit/2026-11-28-115.md L88-L89, L106-L108 | VERIFIED | A1's 07 point 5 cites 114/04 L73, L108, L153; 114/05 L157; 114/06 L134 |
| 01 Fit: process/test-only item, $3k limits do not apply | request.md; map below (scripts/, tests/, templates/, .claude/ only) | VERIFIED | |
| 02: RI-006 is GUARDED and occurrence 2 is this item | logs/recurring-issues.md L77-L83 | VERIFIED | |
| 02: check_handoff.py counts rows only in `## Fact check` of 03 | scripts/check_handoff.py L104-L119 | VERIFIED | It also checks that `## Self-check` exists |
| 02: 082/02 holes H2 and H3 (one column-0 label line; labels in prose in backticks; whole-string tail) | work/082/02-improvements.md L64-L65 | VERIFIED | |
| 02: 082/02 AGAINST 3(b) L45 warned that a marker A1 learns to ignore carries no information | work/082/02-improvements.md L20, L45 | WRONG | Fixed: those words are FOR 2(a), L20 ("A1 would learn to ignore the marker, and then it carries no information"); L45 says A1 "may open items for it, or later stop reading the line at all" |
| 02: RI-010 root cause "step duties exist only in the agent text ... no script checks them" | logs/recurring-issues.md L121 | VERIFIED | |
| 02: RI-012 forbids substring guessing | logs/recurring-issues.md L140-L143 | VERIFIED | |
| 02: RI-015 already has a fixed runner line (`True <pyc dir>`) that A1 reads | logs/recurring-issues.md L161-L166 | VERIFIED | |
| 02: the one real `ROWS` line has trailing fields, so a strict `ROWS \d+` fullmatch rejects it | 115/05 L422 | VERIFIED | `ROWS (\d+)(?: .*)?` matches it with group 57 |
| 02: 115/05 L300 and 115/06 L191 "23 of 24 killed" are correct but typed | 115/05 L210-L233, L300; 115/06 L191 | VERIFIED | 24 new rows, N6 equivalent: 24 − 1 = 23 |
| 02: last full-search cycle used German, Korean, Italian (118) and German, Korean, Portuguese (115) | logs/research/2026-11-27.md L10, L13 | VERIFIED | |
| 02: no R2 line exists yet for 2026-11-28 | logs/research/2026-11-28.md L8-L12 | WRONG | Fixed: the log has R2 lines for 121 (23:28), 123 and 120 (23:29) before 122's (23:30), and 119 (23:31); 119, 120 and 123 used the same 7 languages. Not load-bearing: the language choice changes no map step |
| 02: GitHub (fr) says a table needs a blank line before it | https://docs.github.com/fr/enterprise-server@3.17/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables | VERIFIED | Original: "Vous devez ajouter une ligne vide avant votre table pour qu'elle s'affiche correctement." Translation correct |
| 02: GitHub (fr) says the edge pipes are optional | same URL | VERIFIED | Original: "Les tuyaux situés à chaque extrémité de la table sont facultatifs." Translation correct |
| 02 FOR 1: a fullmatch `ROWS (\d+)( .*)?` keeps the only real example valid | 115/05 L422 | VERIFIED | |
| 02 FOR 1: one table per runner run is the 115 shape, and it worked | 115/05 L239-L297 (one 57-row table), L422 | VERIFIED | |
| 02 FOR 1: the required-field rule copies 082's "exactly one Suite line" pattern | work/082/02-improvements.md L64 | VERIFIED | |
| 02 FOR 2: a dropped row plus a repeated row keeps the count equal, so a count-only check passes | reasoning; request.md L9 | VERIFIED | Map step 1 adds the distinct-first-cell rule |
| 02 FOR 2: habr quote on a mutant wrongly counted as killed | https://habr.com/ru/post/462709 | VERIFIED | Original: "Бывает, что происходит что-то странное — и мутант не совсем правильно считается убитым." Translation correct; MSI definition also matches |
| 02 FOR 2(b): per-row `<id>: ` runner lines share their shape with the `ENV`, `BUILD:` and `RESTORED` lines | 114/05 L188-L189, L254; 115/05 L308-L310, L423 | WRONG | Fixed: only `BUILD:` has the `<word>: ` shape; `ENV True ...` and `RESTORED sha256 ...` have no colon. The conclusion (do not parse per-row lines) stands; 02's IDS line is a follow-up, not in this map |
| 02 FOR 3: lri.fr score definition and "Détecter les mutants équivalents : problème indécidable" | https://www.lri.fr/~longuet/Enseignements/16-17/L3-GLA/L3-TestMutations.pdf | VERIFIED | Translation correct |
| 02 FOR 3: Spanish exercise asks for the score "excluyendo los equivalentes" | https://cursa.app/es/ejercicios/testes-de-software-es/pruebas-de-mutacion-para-evaluar-suites-de-software | VERIFIED | Both quotes and translations correct |
| 02 FOR 3: guru99 (nl) formula with all mutants in the denominator, and tools let the tester mark equivalents | https://www.guru99.com/nl/mutation-testing.html | VERIFIED | The same sentence says tools divide killed by killed plus non-equivalent survivors, which supports 02's two-denominator point |
| 02 FOR 3: Chinese paper defines equivalent mutants and gives 6-15 min per manual judgment | https://crad.ict.ac.cn/cn/article/pdf/preview/10.7544/issn1000-1239.2021.20190817.pdf | VERIFIED | The paper attributes the figure to Schuler et al.; translation correct |
| 02: Japanese article calls equivalent-mutant detection a major obstacle; PIT line "Generated 66 mutations Killed 59 (89%)" | https://zenn.dev/mima_ita/articles/6b4b0de4cfefea | VERIFIED | Translation correct |
| 02 AGAINST 1: Stryker's JSON reporter also feeds the HTML reporter | https://stryker-mutator.io/docs/stryker-net/reporters/ | VERIFIED | |
| 02 AGAINST 3: markdownlint MD055 "Some parsers have difficulty with tables that are missing their leading or trailing pipe characters." | https://raw.githubusercontent.com/DavidAnson/markdownlint/HEAD/doc/md055.md | VERIFIED | |
| 02 AGAINST 1: the check proves the marker, table and `ROWS` line agree, not that the runner printed the `ROWS` line | 01 F7; reasoning | VERIFIED | Stated as a limit in map step 8 |
| 02 AGAINST 2: agent-text and template edits are RULE_PATHS edits that need the person's OK | work/082/02-improvements.md L73 | VERIFIED | |
| 02 AGAINST 2: about 8-9 fixtures | R2 estimate | WRONG | Fixed: map step 2 lists 19 fixture cases (a-s) from the rules R3 fixed |
| 02 AGAINST 2: whether 119-123 touch check_pipeline.py is UNVERIFIED | work/120/request.md L7; work/121/request.md L7 | WRONG | Fixed: 120 and 121 both change 117's `--added` code in scripts/check_pipeline.py (the caller confirms both edit it on this branch); 120's guardrail also adds a line to templates/build-plan.md |
| 02 AGAINST 3: whether any 05/06 has a table inside a list item is UNVERIFIED | Grep `^\s+\|.*\|` over work/*/0[56]-*.md | WRONG | Fixed: 0 indented table lines in any 05/06 |
| 02 AGAINST 3: 115's `ROWS 57` and its table both leave out BUILD | 115/05 L241 (first row N1), L309 (BUILD line), L422 | VERIFIED | |
| 02 Hole 8: cutoff at 122 or above | tests/test_pipeline_check.py L245-L248; Glob work/12[4-9]* | WRONG | Fixed: 124 (see the 01 F14 row) |

**Totals:** 70 rows checked → **59 VERIFIED as-is**, **10 fixed**, **1 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
1. 01 F20, second half: "UNVERIFIED for third-party plugins". Not searched, and nothing in the map depends on it.

## Decisions on the open questions (01 Q1-Q6, 02 holes)
- Q1 binding: one column-0 `Mutant rows: <n>` marker per table. Markers with a count are paired with the fenced `ROWS` lines in file order, and the two lists must be the same length. One table per runner run (115 shape). 114/05's shape (two tables, one runner, no ROWS line) is INCOMPLETE under this rule. A table with no marker is not checked, but its rows are then not in any marker's count, so the runner's ROWS total would not match.
- Q2: BUILD (the unmutated baseline) is never a row, in the table or in `ROWS`.
- Q3: 04 states no mutant total. It lists ids only (templates/build-plan.md line). No script check of 04: the request's "Done looks like" names 05/06 only.
- Q4: `MUTANT_ROWS_FROM = 124`, gated by `_rule_seen` and `unsure` exactly as SUITE (check_pipeline.py L1153-L1158).
- Q5: logs/audit/*.md is out of scope (follow-up F-c).
- Q6: the 10 typed "24"s in completed items 114/115 are not edited. This 03 and RI-006 occurrence 2 are the record.
- 02 FOR 2(a) (distinct first cells): in. 02 FOR 2(b) (`IDS` line) and FOR 3 equivalent ids on the marker: follow-ups F-a, F-b.

## Implementation map
| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | scripts/check_pipeline.py: constant `MUTANT_ROWS_FROM = 124`, regexes MUTANT_ROWS_LINE and ROWS_LINE, function `mutant_rows_problems(text, step)` (rules a-h below), called in `incomplete()` for 05 and 06 of every item with int(ID) >= MUTANT_ROWS_FROM, gated by `_rule_seen(item_dir, step, "MUTANT_ROWS_FROM", env)` and `unsure(step)` as SUITE; a module-docstring paragraph "Item 122 (RI-006)" | 05/06 text read by `_read`; `_md_lines` states | INCOMPLETE entries `<ID> (<step> ... (item 122))`, exit 1; RULE NOT SEEN `judged by no Mutant rows check` | step 2 fixtures; step 6 mutants | Cutoff: 0 of 0 real 05/06 at ID >= 124 (Glob work/12[4-9]*: none, 2026-11-28); highest 05/06 is 118, so 0 real files change status. ROWS_LINE: 1 of 1 real ROWS lines matches (115/05 L422); a bare `ROWS \d+` would match 0 of 1. Marker: 0 existing `Mutant rows` lines (Grep), so no old line collides |
| 2 | tests/test_pipeline_check.py: fixtures (a)-(s) below, each a 05 (and (q) a 06) text in a tmp repo or through `mutant_rows_problems` directly; boundary tests at 124 and 123; SITE_ROWS + k rows and `len(SITE_ROWS) == old + k` | fixture texts | named tests | each fixture asserts the exact entry text, or [] | 19 cases; each has a computed expected result in Self-check |
| 3 | tests/test_pipeline_check.py: two real-shape replays. (r1) copy of work/114/05-build-report.md with `Mutant rows: 24` + blank line inserted above L126 → entries: table has 23 body rows; 1 marker vs 0 ROWS lines. (r2) copy of work/115/05-build-report.md with `Mutant rows: 57` + blank line above L239 → [] | real 114/05, 115/05 (completed items) | 2 tests | r1 flags, r2 passes | 114/05 table 23 rows (L128-L150), 0 ROWS lines; 115/05 table 57 rows (L241-L297), 1 ROWS line = 57 |
| 4 | templates/build-report.md under `## Test output`, and templates/verification.md under `## Tests re-run`: a real column-0 line `Mutant rows: <n from the runner's ROWS line; or none (<reason>)>` plus one sentence: one marker per table, a blank line, then the table; runner output whole in a fence with its `ROWS <n>` line; BUILD is not a row; write the label in backticks in prose. templates/build-plan.md under Guardrail tests: "Mutant ids only, no typed total (item 122)" | template text | template lines | test (s): the unfilled template line gives the "not a count" entry | – |
| 5 | .claude/agents/i2-builder.md step 3 and i3-verifier.md step 3: one sentence each: the runner prints `ROWS <n>` (rows it ran, BUILD excluded); paste it inside the runner-output fence; copy n onto the `Mutant rows:` marker; never type a mutant count; `Mutant rows: none (<reason>)` when no mutant ran | agent text | agent text | a text pin test that each file holds the sentence (item 082 pattern) | – |
| 6 | Mutants of the new check, in I2's scratch worktree with the RI-015 env line: one per conjunct (build-plan.md L14): (m1) count compare `!=` → `==` never fires; (m2) no-marker entry removed; (m3) pairing length check removed; (m4) ROWS read from "out" lines too; (m5) ROWS `.fullmatch` → `.search`; (m6) distinct-first-cell rule removed; (m7) table-end blank-line rule removed; (m8) `none` + ROWS rule removed; (m9) `>=` → `>` at the cutoff; (m10) gate removed | built code | mutant table in 05 with its own `Mutant rows:` marker and fenced `ROWS 10` | each mutant fails a named fixture from step 2 | 10 mutants, each mapped to a fixture in Self-check |
| 7 | Real repo run after the build | HEAD | `python3 scripts/check_pipeline.py` exit 0, `INCOMPLETE: none`, RULE NOT SEEN only 083; full suite | real-repo test at tests/test_pipeline_check.py L245-L249 stays green | 0 items >= 124 today, so 0 new entries |
| 8 | Guardrail proof in 05: (r1) shows the 114 error is flagged. 05 says the check is a consistency check (marker, table and ROWS agree), not proof the runner printed the line (02 AGAINST 1). I3 pastes `mutant_rows_problems` output for 122's own 05 and 06 (both must be []; 122 < 124, so check_pipeline does not check them itself) | 05, 06 | pasted output | I3 06 | – |

Rules for step 1 (exact; "line" means a `_md_lines` row of the 05/06 text, HTML comments dropped):
- a. Marker = an "out" line that starts at column 0 with `Mutant rows:`. Value v = the rest, stripped. v is valid if it fullmatches `[1-9]\d*` (a count) or `none \(.*\S.*\)`.
- b. No marker → `<step> has no 'Mutant rows:' line (item 122)`.
- c. Invalid v (includes `0`, the unfilled template text and `none` without a reason) → `<step> 'Mutant rows:' value '<v>' is not a count or none (<reason>) (item 122)`.
- Order: if rule b or rule c fires, the function returns those entries only and rules d-h are not run (an unreadable marker is never paired).
- d. A `none` marker together with any other marker or with any ROWS line → `<step> has 'Mutant rows: none' and mutant rows (item 122)`.
- e. For each count marker: skip blank "out" lines. The next line must be "out" and start with `|` (header), and the line after it must be a delimiter row (fullmatch `\|(?:\s*:?-+:?\s*\|)+\s*`). Body = the following consecutive "out" lines that start with `|`. The line after the body must be blank or the end of the file. Otherwise → `<step> 'Mutant rows:' on line <L> is not followed by a table (item 122)`. Body count m ≠ n → `<step> 'Mutant rows: <n>' on line <L>, table has <m> body rows (item 122)`.
- f. First cell of a body row = the text between its first `|` and the next `|` not preceded by `\`, stripped. Fewer distinct first cells than m → `<step> table under line <L> repeats id(s) <ids> (item 122)`.
- g. ROWS lines = "in" lines whose stripped text fullmatches `ROWS (\d+)(?: .*)?`. Any other line, including `x ROWS 5` or an "out" `ROWS 5` line, is not a ROWS line.
- h. With k count markers and r ROWS lines: k ≠ r → `<step> has <k> 'Mutant rows:' count line(s) and <r> fenced ROWS line(s) (item 122)`. Otherwise, for the i-th pair, n_i ≠ ROWS_i → `<step> 'Mutant rows: <n_i>' on line <L> but ROWS line <i> says <ROWS_i> (item 122)`.
- An unreadable 05/06 keeps 089's `not checked (<why>; item 089)` entry and is never a pass.

Fixtures for step 2 (marker n / table body rows m / ROWS lines → expected):
- (a) 3 / 3 / `ROWS 3` → []
- (b) 24 / 23 / `ROWS 24` → rule e count entry only (114 shape)
- (c) 23 / 23 / `ROWS 24` → rule h pair entry
- (d) 23 / 23 / none → rule h `1 ... and 0 fenced ROWS` entry
- (e) no marker / table 3 / `ROWS 3` → rule b entry only
- (f) no marker, no ROWS → rule b entry
- (g) `none (docs only)`, no ROWS → []
- (h) `none (docs only)` + `ROWS 3` → rule d entry
- (i) `Mutant rows: 3` followed by a fence holding 3 `|` lines → rule e "not followed by a table" (the fence opener is a "mark" line, not a header)
- (j) two markers 23, 10 with ROWS 23 then ROWS 10 → []
- (k) same with ROWS 10 then ROWS 23 → two rule h pair entries
- (l) 3 / 3 rows with ids S1, S8, S8 / `ROWS 3` → rule f entry naming S8
- (m) 3 / 3 / `ROWS 3` on an "out" line only → rule h `1 ... and 0` entry
- (n) 3 / 3 / fence line `x ROWS 3` only → rule h `1 ... and 0` entry (RI-012 negative)
- (o) `Mutant rows: 0` → rule c entry only
- (p) table followed directly by a non-blank line that does not start with `|` → rule e "not followed by a table"
- (q) 06 file: (a) shape → []; (f) shape → rule b entry with step 06
- (r) round-2 shape: round 1 marker 3 + ROWS 3, round 2 marker 4 + ROWS 4 → []
- (s) the unfilled template line from templates/build-report.md → rule c entry only
Plus boundary tests: item 124 with shape (f) → INCOMPLETE; item 123 with shape (f) → `INCOMPLETE: none`; item 124 whose 05 was added in a commit whose check_pipeline.py lacks `MUTANT_ROWS_FROM = ` → RULE NOT SEEN, no INCOMPLETE.

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| `Mutant rows:` marker in 05/06 (step 1 rule a) | INCOMPLETE, never a pass | `<step> has no 'Mutant rows:' line (item 122)` |
| Marker value (rule c) | unfilled, 0, blank reason: INCOMPLETE | `... is not a count or none (<reason>) (item 122)` |
| Table under a count marker (rule e) | INCOMPLETE, never counted as 0 rows | `... is not followed by a table (item 122)` |
| Fenced `ROWS` line (rule g/h) | INCOMPLETE | `... <k> 'Mutant rows:' count line(s) and 0 fenced ROWS line(s) (item 122)` |
| 05/06 file readable (`_read`) | not checked, exit 1 | existing `<step> not checked (<why>; item 089)` |
| Anchor commit for `_rule_seen` (git) | no git / shallow / failed git: strict rule or NOT CHECKED, never "none" | existing `_rule_seen` (None, why) and `unsure` → INCOMPLETE NOT CHECKED (items 084, 095) |
| Runner (scratch, per agent) never ran | `Mutant rows: none (<reason>)` must say so | reason text required by rule a |

No ticker screen in this item, so step 3a's screen check does not apply.

## Self-check
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 114/05 table count | last − first + 1 over L128..L150 | 150 − 128 + 1 = 23; ids 7 + 16 = 23 | 23, so "24" is wrong |
| 114/05 killed | rows − equivalent | 23 − 3 = 20; stated 21 = 24 − 3 | stated count wrong by 1 on both |
| 115/05 table | L241..L297 | 297 − 241 + 1 = 57; 24 + 23 + 10 = 57 = ROWS 57 | match |
| Typed-24 places | per-file counts | 4 + 2 + 2 + 1 + 1 = 10 | 10 |
| Cutoff 124 | floor = max ID in work/ + 1 | max 123 (Glob), 123 + 1 = 124; 123 open, so 122 would let 123's 05 reach `_rule_seen` → RULE NOT SEEN ≠ {083} | 124 |
| Boundary | ID >= 124 | 124 >= 124 true (checked); 123 >= 124 false (not checked) | FROM and FROM-1 tests |
| ROWS_LINE on the real line | fullmatch `ROWS (\d+)(?: .*)?` on `ROWS 57 OK 57 DEVIATION -` | `ROWS ` + `57` + ` OK 57 DEVIATION -` (tail starts with a space) | match, n = 57 |
| Strict form | fullmatch `ROWS \d+` | ` OK 57 DEVIATION -` is left over | no match (why the tail is allowed) |
| Negative (n) | fullmatch on `x ROWS 3` | starts with `x`, not `ROWS` | no ROWS line → k 1, r 0 → entry |
| Marker value 0 (o) | `[1-9]\d*` | `0` starts with 0 | invalid → rule c |
| Unfilled template (s) | `[1-9]\d*` or `none \(.*\S.*\)` | `<n from the runner's ...>` starts with `<` | invalid → rule c |
| Fixture (b), the 114 case | m ≠ n; n_1 vs ROWS_1 | 23 ≠ 24 (entry); 24 = 24 (no pair entry) | 1 entry: the original error is caught |
| Fixture (c) | n_1 ≠ ROWS_1 | 23 ≠ 24 | entry |
| Fixture (d) | k ≠ r | 1 ≠ 0 | entry |
| Fixture (e) | rule b first | 0 markers → rule b; d-h not run | 1 entry |
| Fixture (j) | pairs (23, 23), (10, 10) | both equal; k = r = 2 | [] |
| Fixture (k) | pairs (23, 10), (10, 23) | 23 ≠ 10 and 10 ≠ 23 | 2 entries |
| Fixture (l) | distinct first cells < m | {S1, S8} = 2 < 3 | entry naming S8 |
| Fixture (r) | pairs (3, 3), (4, 4) | k = r = 2 | [] |
| Replay r1 (114) | rule e and rule h | table 23 ≠ 24; k = 1, r = 0 | 2 entries |
| Replay r2 (115) | rule e and rule h | 57 = 57; k = r = 1; 57 = 57 | [] |
| SITE_ROWS | old + k | 17 today; k = number of new compare sites (1 or 2); I2 re-reads after 120/121 | 18 or 19 if 120/121 add none |
| Mutants to fixtures | each kills a named fixture | m1 → (b); m2 → (f); m3 → (d); m4 → (m); m5 → (n); m6 → (l); m7 → (p); m8 → (h); m9 → FROM boundary (124); m10 → RULE NOT SEEN boundary | 10 of 10 mapped |
| Fact-check totals | as-is + fixed + removed = rows | 59 + 10 + 1 = 70 (70 table rows, Grep `^\| 0[12]`) | match |

## Recurring issues checked
- RI-001 (ESCALATED): every rule has a measured count in Feasibility (cutoff 0 of 0 real files at >= 124; ROWS regex 1 of 1; 0 marker collisions; 0 pipe-less or indented tables). No "always" without a count.
- RI-014 (OPEN): no new git path; `_rule_seen` and `unsure` keep their shallow and no-git results (NOT CHECKED, never "none").
- RI-002 (GUARDED): every absent input is an entry or NOT CHECKED (Missing inputs); a missing table is never 0 rows.
- RI-006 (GUARDED, this item): the fact-check totals are checked by check_handoff (orchestrator); no count in the map is typed without its formula in Self-check.
- RI-010 (GUARDED): the agent-text rule is backed by the check in step 1, so it is not text only.
- RI-012 (GUARDED): ROWS and marker read with fullmatch; fixture (n) is the negative test.
- RI-015 (GUARDED): step 6 mutant runs paste the env line.
- RI-007 (GUARDED): Scope FULL; the code goes through I1-I3.

## Possible follow-ups (out of scope, not opened)
- F-a: runner prints an `IDS <id> ...` line and the check compares the id set with the table (02 FOR 2(b)).
- F-b: equivalent ids on the marker line (`Mutant rows: 23 (equivalent: S7 S11 S15)`), with killed derived, so no "N of M" count is typed in prose (02 FOR 3, hole 6).
- F-c: the same check for mutant tables in logs/audit/*.md (01 Q5).
- F-d: a shared repo mutant runner that writes both the table and the `ROWS` line (02 option B), which would also prove where the number came from.

## Notes for I1
- Items 120 and 121 also change scripts/check_pipeline.py on this branch, and 120 adds a line to templates/build-plan.md. Builds go one at a time: re-read SITE_ROWS, the `incomplete()` SUITE block and build-plan.md at build time, and find places by function name, not line number.
- Steps 4 and 5 are RULE_PATHS edits (templates/, .claude/agents/) and need the person's OK in PR review.

`check_handoff output (run by the orchestrator 2026-11-28 23:39 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 70
totals line: 70 rows -> 59 as-is, 10 fixed, 1 removed
PASS
```
