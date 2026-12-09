# 02 Improvements - 142
Notation (same as 01): this file never writes the literal comment delimiters. OPENER means less-than, `!`, `-`, `-`. CLOSER means `-`, `-`, greater-than. Source quotes that contain them are shown with OPENER/CLOSER substituted, and the substitution is marked [subst].

## What past logs say
- RI-017 (logs/recurring-issues.md L186-193, OPEN) names this item at L189: "Near miss, not counted: check_pipeline `_md_lines` reads a backticked opener as a comment (138/06); work/ and logs/audit/ out of scope -> 142."
- work/139/02-improvements.md AGAINST 3 (R2, 2026-11-30) warned about "a second markdown reader in the repo": `_md_lines` and `tests/test_md_comments.py::comment_scan` use different rules on the same files. It suggested putting the scanner in scripts/ so that a later item "can point `_md_lines` and the work/ files at it". 142 is that later item, and request.md "What we want" still describes two separate fixes.
- The 139 audit (01 findings 19-22) left x4, r2, r3 and r6 SURVIVED and flagged the ValueError path. These are pins only and add no outside facts.
- RI-013 (L155-161): the effect of a change has to be shown as a whole-output diff, not as hand-picked fields. C5's before-state exists (see FOR 3 / AGAINST 1).
- RI-012 (L150-153): text-match fixes have been sent back before for missing negative tests (084, 082, 099). A backticked OPENER that must not open a comment is exactly that kind of negative.
- RI-008 (L112-117): the code must run on Python 3.10 and use the stdlib only, so no markdown parser dependency (139/02 AGAINST 2).
- RI-015 (L171-176): every manual run of these commands needs the bytecode guard. The orchestrator's C2/C5 lines show `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=...`.
- Language decision: this is a BUG item, but the `_md_lines` rule depends on outside facts (how CommonMark/GFM treats an OPENER inside a code span). That gets a full search, the same as the 139 and 131 precedent.

Orchestrator facts used (file /tmp/scratch/orch-142-facts-tuz95hgm/facts.md, "run 2026-12-09 08:34 UTC at 90746a8"):
- C1, `ls work/*/*.md | wc -l; ls logs/audit/*.md | wc -l; find ... -empty | wc -l` (x2), output `1129`, `120`, `0`, `0`.
- C2, R1's widened scan with 139's `scan_paths`, output `1249 files 20 openers 0 messages`, `exit 0`.
- C3, R1's odd-backtick proxy, output 106 rows over 30 files (3 logs/audit, 27 work), exit 0. 34 rows have a non-zero third column, and those swallowed lines sum to 211 (my addition from the printed rows: 077 audit 1 + 2026-11-30 audit 1 + 139/01 31 + 139/02 31 + 139/03 28 + 139/04 119 = 211). 209 of the 211 are in work/139.
- C4, `git log --format='%h %cI %s' -- work/138/06-verification.md; git log -p -G'<!-[-]' ...`, output one commit `d76aaa7 2026-12-01T01:19:58+00:00 Item 138: ... I3 | 138 | PASS` and nothing from the second command. The 138/06 draft with the backticked OPENER was never committed (01 Open question 1).
- C5, `python3 scripts/check_pipeline.py > .../before.txt; echo $?`, output `exit 1`, 172 lines saved at /tmp/scratch/orch-142-facts-tuz95hgm/before.txt. Tail: `I3 FAIL: 122`, `LOOP LIMIT: 122 ...`, `STUCK: 143, 144, 145`, `INCOMPLETE: none`.

Why C2 says 20 openers, not R1's "at least 33": R1 added head's 11 old-scope openers, but C2 scans only work/ and logs/audit/, so R1's own number for this scope was 22. The other 2 are inside fences, and the scanner skips fenced lines by rule (i). I checked both with Grep on the working tree:
- work/067/04-build-plan.md: an indented fence opens at L29 (3 spaces + three backticks), the OPENER is at L31, and the fence closes at L32.
- work/071/03-handoff.md: fence lines are at L112/119, 123/129, 131/142, 145/149, and the OPENER at L148 sits inside the 145-149 fence.
- So 22 - 2 = 20, which equals C2. R1's prediction was right on messages (0) and wrong only in the arithmetic (it added the head count to a scan that does not include it).

## 3 ways FOR
1. **Scan code spans before comments, on lines, with one shared reader (not a second regex).**
   - Python-Markdown had the same bug: an inline-code string became an HTML comment. The fix proposed there was that it "should parse backticks before html blocks" (github.com/Python-Markdown/markdown/issues/1425, mondeja). GitHub's Spanish docs: "No se dará formato al texto dentro de las comillas invertidas" (text inside backticks is not formatted).
   - The CommonMark block rule still wins over code spans (01 findings 5-8). Suggested order inside `_md_lines`, one pass over the original lines:
     - (a) fences first (the existing tracking);
     - (b) outside a fence, a line-start OPENER (0-3 spaces) opens a type 2 block up to the first line that contains CLOSER, and backticks are ignored inside it (01 finding 8, fixture `closer_in_code_span`);
     - (c) outside both, a mid-line OPENER counts only if it is not inside a code span on that line. A code span is equal-length backtick strings matched left to right, and an unmatched string is literal (01 findings 10-11).
   - Reasoning: this fixes the 138 shape and the 077 order gap (01 finding 9: an OPENER in a fence is dropped today) in one change. It also lets the test import the same reader rather than keep `comment_scan` as a second rule set, which is 139/02 AGAINST 3's drift risk.
   - Line numbers must stay those of the original file. `re.sub` deletes the newlines today (01 finding 1).
2. **Widen the test scope now. Today it costs 0 failures, and the real data already shows the fence rule working.**
   - C2 on 1249 files gives `20 openers 0 messages`. So adding `work/*/*.md` and `logs/audit/*.md` to `scope_files` produces no false failures today.
   - The two fenced openers explained above (067/04 L31, 071/03 L148) are real-repo cases of "OPENER inside a fence is not a comment", and one of them is indented 3 spaces. They are good named pins next to the synthetic fixtures.
   - Pin suggestions (reasoning):
     - Per-dir floors in `test_scope_pins`: work >= 1129 and logs/audit >= 120 (C1). Use floors, not `==`, because every item and audit adds files.
     - A separate `openers >= 20` floor for the widened scope, kept apart from the old `>= 11` (test L190), so a vacuous pass fails.
     - A missing (not empty) dir fixture for x4 that deletes the directory in tmp_path.
     - r2 (`relative_to` on a relative path), r3 (reopen `openers + 1`), r6 (the short reopen text in 01 finding 20).
     - An explicit "closer line exists" assert with the file named before `lines.index` (01 finding 22).
   - Coddy's Turkish and Arabic pages say an unclosed opener makes "everything to end of file" vanish. That is the harm a per-file failure here prevents for the files A1 and the person read most (05/06/audit).
3. **Make the before/after effect measurable from C3/C5, and label the fixture "reconstructed".**
   - C4 shows the 138/06 draft was never committed, so the "fixture from 138/06" has to be rebuilt from 06 L190's description and labelled "reconstructed (138/06 L190)", not "the 138/06 text". The draft is not in git, so it is not recoverable from git history.
   - C3 gives a real-data regression set: 30 files and 34 rows where today's `_md_lines` swallows 1-56 extra lines (largest: work/139/04-build-plan.md L54, 56 lines; L28, 22 lines; L129, 20 lines). Suggested pin: one real file, e.g. 139/04, where `_md_lines` row count after the fix equals the line count minus the line-start comment lines. Plus the whole `check_pipeline.py` output diffed against C5's saved before.txt (RI-013 shape). An empty diff, or every changed line explained, is the gate.

## 3 ways AGAINST
1. **The fix changes what 12 readers see in 30 real files, mostly in an item that is already A1 PASS.**
   - 209 of the 211 lines C3 says are swallowed today are in work/139 (01, 02, 03, 04). Those files quote `Verdict:`, `Sent back to:`, `Mutant rows:`, `## Round` and similar text in planning prose.
   - Once restored, a quoted marker in prose could become the "first Verdict line outside fences" that the 12 call sites read (01 finding 2). That could flip 139 (complete, A1 PASS) or 138/070/071/077 to INCOMPLETE or a different verdict. Whether any of those 211 lines holds a column-0 marker: UNVERIFIED (not measured; C3 prints counts only).
   - Cost: the fix may need its own exception list, or edits to closed items' text, and this repo has rules about adopting changes (RI-007).
   - Mitigation: I2 runs the after-state and diffs it whole against /tmp/scratch/orch-142-facts-tuz95hgm/before.txt (C5, 172 lines, exit 1). Any change in a completed item's line blocks the build until R3/I1 decide.
   - The reverse risk is fail-open. A real (not backticked) mid-line multi-line inline comment would now be read as text, and a marker inside it would count. GFM 0.29 Example 644 shows such a comment across two lines of one paragraph (01 finding 17). The count of such comments in the repo is UNVERIFIED. C3 only counts the odd-backtick shape.
2. **Backtick counting is not a code-span parser, and the edge cases are where the next false reading comes from.**
   - Double-backtick spans are standard advice: markdown.com.cn (zh) says to wrap code containing backticks in double backticks, and coddy (tr) says "İçerdiğinden daha fazla ters tırnakla sarın" (wrap in more backticks than it contains). C3's odd-count proxy is wrong for these.
   - Unmatched backticks are literal (01 finding 11). A span can cross a line break inside one paragraph (01 finding 12).
   - Precedence between an inline comment and a later code span on the same line is UNVERIFIED (01 finding 14).
   - Mature parsers get this wrong too: Python-Markdown issue 1425 above. A Chinese Q&A on stripping comments from markdown gives the advice "这可能有点违反直觉，但我会使用HTML解析器" (counter-intuitive, but I would use an HTML parser) and lists `pandoc --strip-comments`. Neither is allowed here (stdlib only, RI-008).
   - Mitigation: equal-length string matching (not parity), with named fixtures for double backticks, an unmatched backtick, and a span across a line break (pinned as today's behaviour if not handled), plus a docstring "not checked" list as in 139.
3. **A wider test scope makes every future step file a suite input. The test's strict choices are not renderer claims.**
   - After widening, any item's draft with an unclosed line-start OPENER fails the whole suite for every item on the branch. Today 6 of the 20 openers are template comments copied into 03 hand-offs (139/03 L80, L92; 140/03 L119, L134; 141/03 L89, L110), so copy-paste is the common path.
   - The scanner also reports NESTED and the reopen rescan (v) as failures. Its own docstring calls them strict choices, not renderer facts. jgm on talk.commonmark.org (2018, thread 2778) says the rest of a closer line stays in the same type 2 block, "does accord with the spec". So a file that renders fine on GitHub can fail the test.
   - Writers already have to avoid literal delimiters by hand (139/06 L49, L135; 142/01; this file).
   - Runtime on 1249 files was not printed by C2: UNVERIFIED.
   - Renderers also differ: a Japanese guide warns that some engines output comments as-is (see table). The test certifies the spec rule only.
   - Mitigation: keep the failure message precise (file:line), and say in the docstring and in templates that the delimiters are written as OPENER/CLOSER in prose (01 Open question 5).

## Findings by language
Random languages this cycle: Dutch, Turkish, Arabic. In the last cycle, R2 used French, Portuguese, Italian (141, logs/research/2026-12-09.md L4) and German, Korean, Russian (140, 2026-12-08.md L4). Hindi, Arabic, Dutch and Turkish were left. I tried Hindi (web.dev hi covers only the `code` element, nothing on comments or spans) and did not pick it.
Languages: full search. This is a BUG item, but the `_md_lines` rule rests on outside facts about CommonMark/GFM code spans and comments (precedent 139, 131).
Caveat: the coddy.tech tr and ar pages are translations of one source, the same family as 139's es/fr/pt coddy rows. They count as one source. The Dutch page is a general HTML tutorial and does not cover markdown.

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| English | FOR 1 (parse backticks before HTML); AGAINST 2 (mature parsers get the order wrong). Hole: jgm on a second comment opened on a closer line (AGAINST 3) | https://github.com/Python-Markdown/markdown/issues/1425 ; https://talk.commonmark.org/t/two-html-comments-on-same-line-breaks-if-second-comment-is-multiline-second-close-tag-is-escaped/2778 | "Python-Markdown should parse backticks before html blocks, doing replacements as needed." ; (jgm, 2018-04-01) the behaviour "does accord with the spec" | (English original) |
| Mandarin Chinese | AGAINST 2 (use a real parser, not ad hoc scanning; pandoc `--strip-comments`). Hole: double-backtick code spans | https://developer.cloud.tencent.com/ask/sof/105506714 ; https://markdown.com.cn/basic-syntax/code.html | "这可能有点违反直觉，但我会使用HTML解析器。" ; "如果你要表示为代码的单词或短语中包含一个或多个反引号，则可以通过将单词或短语包裹在双反引号(` `` `)中。" | "This may be a bit counter-intuitive, but I would use an HTML parser." ; "If the word or phrase you want to show as code contains one or more backticks, you can wrap it in double backticks." |
| Spanish | FOR 1 (text in backticks is not formatted, so a backticked OPENER is literal). Also: GitHub hides content in comments on purpose | https://docs.github.com/es/enterprise-server@3.20/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax | "No se dará formato al texto dentro de las comillas invertidas." ; "Puede indicarle GitHub que oculte el contenido de Markdown representado colocando el contenido en un comentario HTML." | "Text inside the backticks will not be formatted." ; "You can tell GitHub to hide rendered Markdown content by placing it in an HTML comment." |
| Japanese | AGAINST 3 (renderers differ; test only the spec rule) | https://www.choge-blog.com/?p=60701 | "Markdown処理エンジンによっては、まれにコメントがそのまま出力されてしまうケースもあります。" ; "新しい環境でコメントを使う前は、必ずテストしてみましょう。" | "Depending on the Markdown engine, in rare cases the comment is output as-is." ; "Before using comments in a new environment, always test them." |
| Dutch (random) | Weak. Hole: a forgotten closer breaks the layout (the same harm as FOR 2). Nothing on markdown or code spans | https://elementor.com/blog/nl/commentaar-geven-in-html/ | "Onthoud altijd de –> om de lay-out te sluiten, anders loop je het risico dat je lay-out kapot gaat!" (the page prints an en dash, not two hyphens) | "Always remember the closer to close the layout, or you risk breaking your layout!" |
| Turkish (random) | FOR 2 (an unclosed OPENER hides to end of file); AGAINST 2 (wrap in more backticks than the code contains). Hole: HTML treats `--!>` as a closer | https://coddy.tech/docs/tr/html/comments ; https://coddy.tech/cheat-sheets/tr/markdown | "OPENER işaretinden dosyanın sonuna kadar her şey kaybolur; sayfanın yarısı yok olmuş gibi görünür." [subst] ; "İçerdiğinden daha fazla ters tırnakla sarın" ; "`--!>` bir yorumu tıpkı CLOSER gibi kapatır" [subst] | "Everything from OPENER to the end of the file disappears; it looks as if half the page vanished." ; "Wrap it in more backticks than it contains." ; "`--!>` closes a comment just like CLOSER." |
| Arabic (random) | FOR 2 (same unclosed harm, same source family as tr). Hole: `--!>` and "first closer always closes" | https://coddy.tech/docs/ar/html/comments | "يختفي كل ما بعد OPENER حتى نهاية الملف، فيبدو كأن نصف الصفحة اختفى." [subst] ; "أول CLOSER يغلق التعليق دائمًا." [subst] ; "و`--!>` يغلق التعليق تمامًا مثل CLOSER، لذلك أبقِ الاثنين خارج نص التعليق." [subst] | "Everything after OPENER disappears to the end of the file, so it looks as if half the page vanished." ; "The first CLOSER always closes the comment." ; "And `--!>` closes the comment just like CLOSER, so keep both out of the comment text." |

## Holes to watch out for (summary)
1. Do not add `--!>` as a closer. The HTML spec (tr/ar) treats it as one, but CommonMark's type 2 end condition is a line that contains CLOSER (01 finding 6). Whether 0.31.2's inline comment definition accepts `--!>` is UNVERIFIED. The Go rsc.io/markdown parser (golang.google.cn/src/cmd/vendor/rsc.io/markdown/html.go) matches up to the first CLOSER and rejects inner `--` (the GFM 0.29 rule, 01 finding 17).
2. Equal-length backtick strings, not parity. Double-backtick spans are common (zh, tr). C3's odd-count proxy over- and under-counts.
3. A line-start OPENER opens a comment even when an earlier line of the paragraph has an open backtick (01 finding 7). Inside a type 2 block, a backticked CLOSER still closes it (fixture `closer_in_code_span`).
4. Fences before comments. The two real fenced openers (067/04 L31, 3-space indented fence L29-32; 071/03 L148 in fence L145-149) are why C2 is 20, not 22. Pin them.
5. Several OPENERs on one line: C3 shows 139/03 L23 three times and L106 four times. The span scan has to loop per line, not stop at the first match.
6. Keep original line numbers. `re.sub` across lines (today) deletes the newlines.
7. The 138/06 draft is not in git (C4). The fixture is "reconstructed (138/06 L190)".
8. Restored text in 139/01-04 (209 lines) may expose quoted markers. Diff the whole check_pipeline output against C5 before.txt before claiming no effect.
9. A real mid-line multi-line inline comment (GFM Example 644) becomes visible text if the fix handles mid-line comments on one line only. Name it as a gap or pin it. The repo count is UNVERIFIED.
10. The scope pins are floors (work >= 1129, logs/audit >= 120, openers >= 20 for the widened scope), because every item adds files.
11. Side note (R1 Open question 7, not this item): request.md L19 says 143 "still needs the person's OK", while logs/audit/2026-12-08.md L21 (per R1) says it was OK'd. A1 should settle this.

Log fields: 3 for / 3 against | languages: English, Mandarin Chinese, Spanish, Japanese, Dutch, Turkish, Arabic
