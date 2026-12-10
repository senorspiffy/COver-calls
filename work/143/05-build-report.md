# 05 Build report - 143
Scratch dir: /home/claude/scratch/i2-143-r1-zbyb3n01
Scratch dir: /home/claude/scratch/i2-143-r2-qmyfdmy5
## Changes made (file: what changed)
The build follows 04 Files 1-5. The three texts come from 04's fences: `edit.py` and `gen.py` (both in the scratch dir) read 04 L44-L54 and assert that the three fences sit where expected, so nothing was retyped. `gen.py` then exec'd the new constants and asserted that each equals its fence text character for character, and printed `ok`.
- .claude/agents/i2-builder.md L20 (step 3): T143_I2 is appended to the end of the line, after "...not a defect of this build (item 071).", with one space before it. The 071 sentence is unchanged (`git diff` shows the old line as a prefix of the new one).
- .claude/commands/run-item.md: a blank line, then T143_RUN as the new last line (now L25). This is 04 Files 2.
- templates/build-report.md: T143_TPL as a new L13, between the item-122 line (L12) and the item-124 "Run mutants only at a commit..." line (now L14).
- templates/verification.md: the same T143_TPL line as a new L11, between the item-122 line (L10) and the item-124 line (now L12).
- tests/test_pipeline_check.py: directly after `test_agent_texts_name_item_071` (which ended at L2459), two blank lines, the 04 comment, the constants `T143_I2`, `T143_RUN`, `T143_TPL` (double-quoted string pieces split at spaces) and `T143_122_PREFIX`, and the three functions `test_t143_i2_text`, `test_t143_run_item_line` and `test_t143_template_line` (parametrized over the two templates). That makes 4 new ids. The function bodies are 04's code unchanged.

No ccbot/, config/ or scripts/ file changed. Nothing touches a broker or orders.

## Connectivity check
- [x] every new function/rule is used: T143_I2 is in I2's step 3, which I2 reads every round. T143_RUN is in run-item.md, which the orchestrator reads, and it points back to "i2-builder.md step 3". T143_TPL is in both templates that I2 and I3 copy into 05/06. Each text is pinned by a new test (`test_t143_i2_text`, `test_t143_run_item_line`, `test_t143_template_line[2]`), and pytest collects each test (4 more passed ids in the suite below).
- [x] every input has a source, every output has a consumer: the parent-commit clause reads `<build sha>^` and the whole check_pipeline output from a detached worktree of it. Its output goes to 05, and I3's step 2 run shows whether a not-covered line is gone. Tests step 7 below produces both outputs and the classification for this build.
- [x] every branch ends in a defined result: if the parent output cannot be had, 05 writes `parent-commit clause not computed (<why>)` and no line is covered by it (C1, mutant a5). A not-covered line is named with the step that clears it. A joined line is not covered and its differing entries are named (C5).
- [x] no leftover TODOs or unused files: `git diff -U0 | grep -nE "^\+.*(TODO|FIXME|: float = 0|<!--|-->)"` printed nothing (grep exit 1). No new file outside work/.
- Missing-data grep (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`. No ccbot/ file changed, so there are 0 new or changed hits. The same pattern over this build's added lines (`git diff -U0 | grep -nE "^\+.*(<pattern>)"`) printed nothing (grep exit 1). No dataclass field and no `>`/`<` test were added (014). The added code compares only list indexes and string counts.
- Backtick balance (RI-017, 04 Self-check row 7): `awk '{n=gsub(/`/,"`"); print n}'` over the three texts printed `12`, `8` and `10`, all even.
- Feasibility numbers (04 Guardrail tests): there is 1 item-122 line per template (build-report L12, verification L10; `assert t[n - 1].startswith(...)` in edit.py passed for both). For the parent-commit clause, the live count for this build is in Tests step 7 below.

## Test output (pasted, not summarized)
Environment (RI-015, item 107). Every python3 and pytest command below carried both variables, with the one pyc dir made by the mkdtemp command inside the scratch dir. The two helper scripts were run with `python3 -B` and import nothing from the repo. No `-I`/`-E` command was run.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-143-r1-zbyb3n01/pyc-xmcuttvx python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-143-r1-zbyb3n01/pyc-xmcuttvx
```
Full clone: `git rev-parse --is-shallow-repository` printed `false`.

### S0 (Tests step 1)
HEAD as found: `4cbe362bf385feff64c951418d39d5c5924e9023` on daily-fixes/2026-12-09. `git status --porcelain` printed nothing. The run was 23:50:12 to 23:55:41 UTC on 2026-12-09 (end = file time of the output, start = end - 329 s):
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`
```
tests/test_pipeline_check.py:248: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1884 passed, 1 skipped in 328.99s (0:05:28)
```
The only failed test is `test_repo_pipeline_has_no_skipped_items`, so S0 does not stop the build (T143_RUN). Its failing assert is L248 (`assert code == 0, out`). The baseline lines below are taken from its whole output, not from the first failed assert. They are the `E` lines that do not read `complete`/`LEGACY`:
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             143: in progress (FULL: next 05)
E             144: in progress (FULL: next 05)
E             145: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (0 days)
E               origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: none
E             ADOPTS: 148 f98d552 CLEARED
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0
```

check_pipeline at the S0 commit, in a detached worktree inside the scratch dir (`git worktree add --detach <scratch>/wt-s0 4cbe362`, exit 0; removed with `git worktree remove`, exit 0). Exit 1, whole output (172 lines):
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: in progress (FULL: next 05)
144: in progress (FULL: next 05)
145: in progress (FULL: next 05)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (0 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (2 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
01 B7 measured: `LOOP LIMIT: 122` is still present at S0. Baseline failing lines: `I3 FAIL: 122`, `LOOP LIMIT: 122 (...)` and the item line `122: I3 FAIL (...)`. The repo test fails at `assert code == 0`, because check_pipeline exits 1.

### Build (Tests step 3)
Targeted run first: `... python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py tests/test_md_comments.py -k "t143 or item_071 or md_comments or template"` printed `92 passed, 859 deselected in 4.87s`.

Full suite from the repo root on the build tree. The tree is byte-equal to the build commit, because the commit adds only this 05 on top of the five tested files (`git status --porcelain -uall` before the run listed exactly those five). The run was 23:56:53 (2026-12-09) to 00:01:34 UTC (2026-12-10) (end = file time of the output, start = end - 281 s):
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`
```
tests/test_pipeline_check.py:248: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1888 passed, 1 skipped in 281.60s (0:04:41)
```
Round 1 `Suite:` line (superseded by round 2's below): `1 failed, 1888 passed, 1 skipped in 281.60s (0:04:41)`

The count is 1888 = 1884 (S0) + 4, as 04 expected: `test_t143_i2_text`, `test_t143_run_item_line` and `test_t143_template_line[templates/build-report.md]`/`[templates/verification.md]`. Every existing pin still passes, including `test_agent_texts_name_item_071[...]` and tests/test_md_comments.py. The one failure is the same test, again at L248. Its non-complete `E` lines are identical to S0's, which this command shows:
```
$ cd <scratch dir>; diff <(grep -E "^E  " s0.txt | grep -vE ": (complete|LEGACY) \(") <(grep -E "^E  " build-suite.txt | grep -vE ": (complete|LEGACY) \(" ); echo "diff exit $?"
diff exit 0
```
That test runs check_pipeline on a detached worktree of HEAD (still 4cbe362 at that time, before the build commit), so it saw the S0 state.

File count (item 123):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M .claude/agents/i2-builder.md
 M .claude/commands/run-item.md
 M templates/build-report.md
 M templates/verification.md
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
5
```
All 5 paths are from this round. Log field: `5 files changed`.

### Tests step 7: live fixture (C3, C4, C5)
Build commit: `2f41b19b8f5ce0096e9eb816190ec9cf491604e2` (holds the five files and this 05's build part). Its first parent: `git rev-parse 2f41b19^` printed `4cbe362bf385feff64c951418d39d5c5924e9023`, the S0 commit. I ran check_pipeline in a detached worktree of each, both inside the scratch dir (`git worktree add --detach <scratch>/wt-par <parent>` and `<scratch>/wt-build <build>`, each exit 0, then removed with `git worktree remove`, exit 0). Both runs were at about 00:03 UTC on 2026-12-10 and both exited 1. Each output is 172 lines.

Parent (`4cbe362`), whole output:
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: in progress (FULL: next 05)
144: in progress (FULL: next 05)
145: in progress (FULL: next 05)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
Build (`2f41b19`), whole output:
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: in progress (FULL: next 06)
144: in progress (FULL: next 05)
145: in progress (FULL: next 05)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 143 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
`diff cp-par.txt cp-build.txt` (exit 1):
```
143c143
< 143: in progress (FULL: next 05)
---
> 143: in progress (FULL: next 06)
159c159
< INCOMPLETE: none
---
> INCOMPLETE: 143 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
```
The parent run differs from the S0 run (same commit, 4cbe362) only in the two OPEN BRANCHES day counts, because the UTC date rolled over between the runs. `diff cp-s0.txt cp-par.txt`:
```
152,153c152,153
<   origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (0 days)
<   origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (2 days)
---
>   origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
>   origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
```
These are info lines and not failing lines.

The failing lines of `test_repo_pipeline_has_no_skipped_items` at the build commit, read from the whole output above and not from the first failed assert:
| Line at the build commit | Class | Why / what clears it |
|---|---|---|
| `I3 FAIL: 122` | (a) 071 clause | `I3 FAIL:` line naming 122, which was sent back (also identical at the parent) |
| `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` | (a) 071 clause | item status line of the item sent back. Also (b): identical at the parent |
| `LOOP LIMIT: 122 (round 4: I2, I3; no ...; item 130)` | (b) identical at the parent | whole line equal at `4cbe362` (not in the diff above). Already in the S0 baseline. 122 is parked (01 B7: still present) |
| `INCOMPLETE: 143 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))` | (c) not covered: this item's own | the parent reads `INCOMPLETE: none`. It is cleared by the next commit, which adds this 05's `Mutant base:`/`Mutant rows:` lines and the I2 log line. I3's step 2 run shows whether it is gone |

There is no joined line (C5): `I3 FAIL: 122` and `LOOP LIMIT: 122 (...)` each name one item, and `INCOMPLETE:` names only 143. The changed line `143: in progress (FULL: next 05)` -> `(FULL: next 06)` is this item's own progress status. It is not a failing status ("in progress" does not make check_pipeline exit 1), and it reads correctly now that 05 exists. C4: `2f41b19^` = `4cbe362` holds no I2 commit of this item (`git log --format=%s 4cbe362 | grep -c "^Item 143: I2"` printed `0`), so the S0-commit run is not needed. It is the same commit anyway (the S0 output is above). Parent-commit clause: computed (the parent output exists, exit 1, no `not checked` line from a shallow clone; `grep -c "not checked" cp-par.txt` printed `2`, and those are the long-standing `LOG TIME`/`LOG BATCH` info notes, which are identical in both runs).

### Mutants (Tests steps 5-6)
Item-107 check for the pyc dir used by the mutant runs (made with the same mkdtemp command, prefix `pyc-`, inside the scratch dir):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-143-r1-zbyb3n01/pyc-0zh087wy python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-143-r1-zbyb3n01/pyc-0zh087wy
```
Each anchor occurs once in its file at the build (`grep -cF <anchor> <file>` printed `1` for each of a1-a5). The 5 rows of 04 step 5 ran in two calls (at most 4 rows per call, because of the environment limit) with the same selection, under `ulimit -v 3000000`. rows-1.json holds a1-a4 and rows-2.json holds a5, with 04's JSON unchanged.

Run 1 (00:03:24 to 00:03:36 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-143-r1-zbyb3n01/pyc-0zh087wy python3 scripts/mutants.py --ref 2f41b19b8f5ce0096e9eb816190ec9cf491604e2 --rows /home/claude/scratch/i2-143-r1-zbyb3n01/rows-1.json --paths tests/test_pipeline_check.py -k "t143 or item_071" --scratch /home/claude/scratch/i2-143-r1-zbyb3n01/mut1; echo "exit $?"`
```
SCRATCH created /home/claude/scratch/i2-143-r1-zbyb3n01/mut1
REF 2f41b19b8f5ce0096e9eb816190ec9cf491604e2 = 2f41b19b8f5ce0096e9eb816190ec9cf491604e2
FILE .claude/agents/i2-builder.md sha256 d9b652f27200579f3719e125bbb849e530dc5ccc69a434bfcc4ab1982f6d4506 == 2f41b19b8f5c:.claude/agents/i2-builder.md
FILE .claude/commands/run-item.md sha256 735deea5412a4e42fcf787021b43eb6aec47e3ec8868e47ced5c1b7fc1177fb0 == 2f41b19b8f5c:.claude/commands/run-item.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2f41b19b8f5c:pyproject.toml
FILE templates/build-report.md sha256 de146842c6ce810af3d233a1e38e6026883a743802e44f82e390123d724f871c == 2f41b19b8f5c:templates/build-report.md
FILE templates/verification.md sha256 d4e7eaa2bd7d4a5c6b53080976ab18fd27a65596e6abeda41a3349fb1e569190 == 2f41b19b8f5c:templates/verification.md
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2f41b19b8f5c:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 26d85fa803cc163185f59f0c6d2bd473a411c357c16a2c96f53293643c625957 == 2f41b19b8f5c:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut1/tmpjv744wdl/pyc-base-q2ntmsni
BASE exit 0 | 6 ids | 2f41b19b8f5c | 6 passed, 0 skipped
a1 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut1/tmpjv744wdl/pyc-0-wtcrmled
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 d9b652f27200
a2 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut1/tmpjv744wdl/pyc-1-pbgtcmz2
    FAILED tests.test_pipeline_check::test_t143_run_item_line
RESTORED .claude/commands/run-item.md sha256 735deea5412a
a3 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut1/tmpjv744wdl/pyc-2-snmeznys
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/verification.md]
RESTORED templates/verification.md sha256 d4e7eaa2bd7d
a4 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut1/tmpjv744wdl/pyc-3-bzjvhex3
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/build-report.md]
RESTORED templates/build-report.md sha256 de146842c6ce
ROWS 4
exit 0
```

Mutant base: 6 ids at 2f41b19b8f5c
Mutant rows: 4

| Runner id | File | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| a1 | .claude/agents/i2-builder.md | "failing line identical at the parent commit" -> "failing line present at the parent commit" | KILLED 1 of 6 | test_t143_i2_text: yes | test_t143_i2_text |
| a2 | .claude/commands/run-item.md | "(items 071, 143)" -> "(item 071)" | KILLED 1 of 6 | test_t143_run_item_line: yes | test_t143_run_item_line |
| a3 | templates/verification.md | drop "never copied from an earlier round; " | KILLED 1 of 6 | test_t143_template_line[templates/verification.md]: yes | test_t143_template_line[templates/verification.md] |
| a4 | templates/build-report.md | drop "never copied from an earlier round; " | KILLED 1 of 6 | test_t143_template_line[templates/build-report.md]: yes | test_t143_template_line[templates/build-report.md] |

Run 2 (00:03:39 to 00:03:44 UTC): the same command with `--rows /home/claude/scratch/i2-143-r1-zbyb3n01/rows-2.json --scratch /home/claude/scratch/i2-143-r1-zbyb3n01/mut2`
```
SCRATCH created /home/claude/scratch/i2-143-r1-zbyb3n01/mut2
REF 2f41b19b8f5ce0096e9eb816190ec9cf491604e2 = 2f41b19b8f5ce0096e9eb816190ec9cf491604e2
FILE .claude/agents/i2-builder.md sha256 d9b652f27200579f3719e125bbb849e530dc5ccc69a434bfcc4ab1982f6d4506 == 2f41b19b8f5c:.claude/agents/i2-builder.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2f41b19b8f5c:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2f41b19b8f5c:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 26d85fa803cc163185f59f0c6d2bd473a411c357c16a2c96f53293643c625957 == 2f41b19b8f5c:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut2/tmpkmqh0euv/pyc-base-bx0om7j4
BASE exit 0 | 6 ids | 2f41b19b8f5c | 6 passed, 0 skipped
a5 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r1-zbyb3n01/mut2/tmpkmqh0euv/pyc-0-hy4p4jlt
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 d9b652f27200
ROWS 1
exit 0
```

Mutant base: 6 ids at 2f41b19b8f5c
Mutant rows: 1

| Runner id | File | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| a5 | .claude/agents/i2-builder.md | "and no line is covered by it" -> "and only the item-071 clause applies" | KILLED 1 of 6 | test_t143_i2_text: yes | test_t143_i2_text |

BASE exited 0 with 6 ids in both runs (the 4 new ids and the 2 `test_agent_texts_name_item_071` ids), as 04 expected. All 5 rows were KILLED by the id 04 step 6 names, and none survived. No .py file was mutated, so there is no IDS CHANGED. `git status --porcelain -uall` in the main checkout printed nothing after both runs.

Compound checks: 04 says none (no function in ccbot/ or scripts/ changes), so there is no `scripts/conjuncts.py` run.

### Limits (04 Expected result, restated from 03)
- The new tests pin the text only. They show the rule is written where agents read it, not that an agent follows it. Step 7 above is the first live use.
- "Any identical line" also excuses a pre-existing defect for as long as it stays identical: here `LOOP LIMIT: 122` and `I3 FAIL: 122` while 122 is parked.
- A check_pipeline line that is reworded (same fact, new text) gets no cover, because it is no longer identical.
- Part B (repeating the full mutant table each round) costs about 1.77 s per row per round (03). This round's 5 rows took about 12 s + 5 s.
- Follow-ups offered to the person (not built): (i) R2's "review the clause when 122 closes"; (ii) C4: in round 2 and later, the first parent holds this item's own earlier commit, so a line its round 1 introduced would be covered by the approved letter. Comparing at the parent of the item's first build commit would close this, and it needs the person's OK.

Pipeline state note (item 071 / 143): `test_repo_pipeline_has_no_skipped_items` fails on this branch while 122 is in I3 FAIL and LOOP LIMIT (both (a)/(b) above). This is expected and not a defect of this build.

## Test output (round 2, pasted)
Round 2 answers 06 r1 F-2 (I2's part) and builds 04 "## Round 2" (I1, 2026-12-10; F-1). Scratch dir for this round: `/home/claude/scratch/i2-143-r2-qmyfdmy5` (new, made by the mkdtemp command with prefix `i2-143-r2-`; round 1's dir was not reused). Every python3 and pytest command below carried both variables with the one pyc dir made by the same mkdtemp command (prefix `pyc-`) inside it; the helper `gen/edit2.py` was run with `python3 -B` and imports nothing from the repo. No `-I`/`-E` command was run. Full clone: `git rev-parse --is-shallow-repository` printed `false`.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-143-r2-qmyfdmy5/pyc-vvkazfj4 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-143-r2-qmyfdmy5/pyc-vvkazfj4
```

### Round 2 changes made (04 round 2 Files 1-2)
- .claude/agents/i2-builder.md L20: in T143_I2, "or it prints `not checked` lines" is replaced by "or a line of it holds `shallow clone; run git fetch --unshallow`, `single-branch clone; run git remote set-branches` or `not checked (no git)`, as a shallow, single-branch or git-less clone prints". Nothing else on the line or in the file changed (`git diff` shows 1 line out, 1 line in). `gen/edit2.py` read the one ```text fence of 04 "## Round 2", asserted that it equals round 1's T143_I2 with exactly that replacement, then asserted the new L20 == the unchanged prefix (the 071 sentence + " ") + the fence.
- tests/test_pipeline_check.py: the `T143_I2` constant (L2464-L2475 before, now L2464-L2477) is the round-2 fence as 12 double-quoted pieces split at spaces; `edit2.py` exec'd the new block and asserted it equals the fence. T143_RUN, T143_TPL, T143_122_PREFIX, the comment and the three test functions are unchanged. No id is added or removed.
- run-item.md and both templates are not touched (04 round 2).
`edit2.py` printed `ok 12 pieces; backticks 16` (16 backticks, even, RI-017).

Connectivity (round 2): the narrowed condition is in I2's step 3 text, which I2 reads every round, and is pinned by `test_t143_i2_text` (constant = fence) and mutant a6 below. Its three texts are the strings check_pipeline prints (04 round 2 C1: SHALLOW_TEXT, SINGLE_TEXT, `not checked (no git)`), so each has a source; its result has a consumer (step 7 below writes the C1 check result before classing). Every branch ends defined: a parent output holding one of the texts gives `parent-commit clause not computed (<why>)`, covering no line; otherwise lines are compared. `git diff -U0 | grep -nE "^\+.*(TODO|FIXME|: float = 0|<!--|-->)"` printed nothing (grep exit 1). Missing-data grep (item 014): `grep -rnE "<pattern>" ccbot/ | wc -l` printed `38`; no ccbot/ file changed, so 0 new or changed hits; the same pattern over `git diff -U0` added lines printed nothing (grep exit 1). No dataclass field and no `>`/`<` test was added.

### Round 2 S0 (step 1)
HEAD as found: `16a4086f4d5fa030ea975d26cd37673355ba74b6` on daily-fixes/2026-12-09; `git status --porcelain -uall` printed nothing. Run 00:34:12 to 00:39:25 UTC:
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`
```
tests/test_pipeline_check.py:248: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1913 passed, 1 skipped in 312.98s (0:05:12)
```
The only failure is `test_repo_pipeline_has_no_skipped_items`, so S0 does not stop the build (T143_RUN). Round 1's 1888 grew to 1913 through commits after c9708f6 (item 145's build f001259). Baseline: its non-complete `E` lines, from the whole output (`grep -E "^E  " s0.txt | grep -vE ": (complete|LEGACY) \("`):
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
E             144: in progress (FULL: next 05)
E             145: in progress (FULL: next 06)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
E               origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122, 143
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: none
E             ADOPTS: 148 f98d552 CLEARED
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0
```
check_pipeline at S0, in a detached worktree of 16a4086 inside the scratch dir (`git worktree add --detach <scratch>/wt-s0 16a4086...`, exit 0; removed with `git worktree remove`, exit 0): exit 1, 172 lines. Its whole output:
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
144: in progress (FULL: next 05)
145: in progress (FULL: next 06)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 143
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
01 B7: `LOOP LIMIT: 122` is still present at S0. `I3 FAIL:` now reads `122, 143` (this item was sent back by 06 r1), a joined line (C5).

### Round 2 build suite (step 3)
Targeted first: `... python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py tests/test_md_comments.py -k "t143 or item_071 or md_comments or template"` printed `92 passed, 859 deselected in 11.23s`.
Full suite from the repo root on the build tree (`git status` listed exactly the two edited files, below), 00:40:08 to 00:45:18 UTC:
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`
```
tests/test_pipeline_check.py:248: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1913 passed, 1 skipped in 309.18s (0:05:09)
```
Suite: 1 failed, 1913 passed, 1 skipped in 309.18s (0:05:09)

1913 = 1913 (S0) + 0, as 04 round 2 expected. `test_t143_i2_text`, `test_agent_texts_name_item_071[...]` and tests/test_md_comments.py pass (targeted run above; no other failure in the full run). The only failure is the repo test at L248; its non-complete `E` lines equal S0's:
```
$ diff s0-E.txt build-E.txt; echo "diff exit $?"
diff exit 0
```
(That test runs check_pipeline on a worktree of HEAD, still 16a4086 then.)

File count (item 123), round 2:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M .claude/agents/i2-builder.md
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both paths are this round's. Log field: `2 files changed`.

### Round 2 mutants (04 round 2 steps 5-6)
Full table from this round's own runs (T143_TPL), at the round-2 build commit `0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413`, which holds the build and this 05's round-2 build part (items 053/124). Rows are 04 round 2's JSON unchanged: `gen` code read the one ```json fence of 04 "## Round 2", asserted the ids a1-a6 and printed `anchor count 1` for each of a1-a6 in its file at the build. rows-1.json = a1-a4, rows-2.json = a5-a6 (at most 4 rows per command, this worker's limit). Both calls use 04's selection, under `ulimit -v 3000000`, with a new pyc dir made by the mkdtemp command (prefix `pyc-`) inside the round-2 scratch dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-143-r2-qmyfdmy5/pyc-w54yp8sc python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-143-r2-qmyfdmy5/pyc-w54yp8sc
```

Run 1 (00:46:20 to 00:46:31 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-143-r2-qmyfdmy5/pyc-w54yp8sc python3 scripts/mutants.py --ref 0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413 --rows /home/claude/scratch/i2-143-r2-qmyfdmy5/rows-1.json --paths tests/test_pipeline_check.py -k "t143 or item_071" --scratch /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1; echo "exit $?"`
```
SCRATCH created /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1
REF 0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413 = 0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413
FILE .claude/agents/i2-builder.md sha256 2da47568543b9052a266f08a1e5d18cbd86538cbca0b9b94aa9b7c1bacdd250f == 0fe1a9c08aef:.claude/agents/i2-builder.md
FILE .claude/commands/run-item.md sha256 735deea5412a4e42fcf787021b43eb6aec47e3ec8868e47ced5c1b7fc1177fb0 == 0fe1a9c08aef:.claude/commands/run-item.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 0fe1a9c08aef:pyproject.toml
FILE templates/build-report.md sha256 de146842c6ce810af3d233a1e38e6026883a743802e44f82e390123d724f871c == 0fe1a9c08aef:templates/build-report.md
FILE templates/verification.md sha256 d4e7eaa2bd7d4a5c6b53080976ab18fd27a65596e6abeda41a3349fb1e569190 == 0fe1a9c08aef:templates/verification.md
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 0fe1a9c08aef:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 490f48cd5e752416e06678eaeb3610abde91e317a83b734bb2ffd52ab103a181 == 0fe1a9c08aef:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1/tmpbgug1on2/pyc-base-ritgsatq
BASE exit 0 | 6 ids | 0fe1a9c08aef | 6 passed, 0 skipped
a1 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1/tmpbgug1on2/pyc-0-sszv8md1
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 2da47568543b
a2 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1/tmpbgug1on2/pyc-1-qdqdbkw1
    FAILED tests.test_pipeline_check::test_t143_run_item_line
RESTORED .claude/commands/run-item.md sha256 735deea5412a
a3 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1/tmpbgug1on2/pyc-2-go3qs108
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/verification.md]
RESTORED templates/verification.md sha256 d4e7eaa2bd7d
a4 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut1/tmpbgug1on2/pyc-3-pym4e60i
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/build-report.md]
RESTORED templates/build-report.md sha256 de146842c6ce
ROWS 4
exit 0
```

Mutant base: 6 ids at 0fe1a9c08aef
Mutant rows: 4

| Runner id | File | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| a1 | .claude/agents/i2-builder.md | "failing line identical at the parent commit" -> "failing line present at the parent commit" | KILLED 1 of 6 | test_t143_i2_text: yes | test_t143_i2_text |
| a2 | .claude/commands/run-item.md | "(items 071, 143)" -> "(item 071)" | KILLED 1 of 6 | test_t143_run_item_line: yes | test_t143_run_item_line |
| a3 | templates/verification.md | drop "never copied from an earlier round; " | KILLED 1 of 6 | test_t143_template_line[templates/verification.md]: yes | test_t143_template_line[templates/verification.md] |
| a4 | templates/build-report.md | drop "never copied from an earlier round; " | KILLED 1 of 6 | test_t143_template_line[templates/build-report.md]: yes | test_t143_template_line[templates/build-report.md] |

Run 2 (00:46:35 to 00:46:42 UTC): the same command with `--rows /home/claude/scratch/i2-143-r2-qmyfdmy5/rows-2.json --scratch /home/claude/scratch/i2-143-r2-qmyfdmy5/mut2`
```
SCRATCH created /home/claude/scratch/i2-143-r2-qmyfdmy5/mut2
REF 0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413 = 0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413
FILE .claude/agents/i2-builder.md sha256 2da47568543b9052a266f08a1e5d18cbd86538cbca0b9b94aa9b7c1bacdd250f == 0fe1a9c08aef:.claude/agents/i2-builder.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 0fe1a9c08aef:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 0fe1a9c08aef:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 490f48cd5e752416e06678eaeb3610abde91e317a83b734bb2ffd52ab103a181 == 0fe1a9c08aef:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut2/tmpf8jczwj9/pyc-base-dldvsoc3
BASE exit 0 | 6 ids | 0fe1a9c08aef | 6 passed, 0 skipped
a5 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut2/tmpf8jczwj9/pyc-0-drmw1d4y
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 2da47568543b
a6 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i2-143-r2-qmyfdmy5/mut2/tmpf8jczwj9/pyc-1-bywo6jri
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 2da47568543b
ROWS 2
exit 0
```

Mutant base: 6 ids at 0fe1a9c08aef
Mutant rows: 2

| Runner id | File | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| a5 | .claude/agents/i2-builder.md | "and no line is covered by it" -> "and only the item-071 clause applies" | KILLED 1 of 6 | test_t143_i2_text: yes | test_t143_i2_text |
| a6 | .claude/agents/i2-builder.md | the round-2 condition ("a line of it holds `shallow clone; ...` ... git-less clone prints") -> "it prints `not checked` lines" (round 1's wording) | KILLED 1 of 6 | test_t143_i2_text: yes | test_t143_i2_text |

BASE exited 0 with 6 ids in both runs (the 4 t143 ids and the 2 `test_agent_texts_name_item_071` ids), as 04 round 2 expected. All 6 rows were KILLED by the id 04 round 2 step 6 names, and none survived. No .py file was mutated, so there is no IDS CHANGED. `git status --porcelain -uall` in the main checkout printed nothing after both runs. There is no `equivalent:` line. Compound checks: 04 says none, so there is no `scripts/conjuncts.py` run.

### Round 2 Tests step 7: live fixture (C1 round 2, C3, C4, C5)
Build commit: `0fe1a9c08aef32c63637dbfb1f9ce9c22d3c9413`. Its first parent: `git rev-parse 0fe1a9c^` printed `c0316714a9507280ac831519416b88e24df9a217`. This is not the S0 commit 16a4086: two item-145 commits (272c056 at 00:43:06, the I3 145 log line, and c031671 at 00:43:19, work/145/06 only) landed during my build suite run. So under T143_RUN, the comparison is made at the build commit's real parent, c031671. I ran check_pipeline in a detached worktree of the parent, of the build and (C4) of 4cbe362, each inside the scratch dir (`git worktree add --detach -q <scratch>/wt-<n> <sha>`, exit 0; `git worktree remove`, exit 0). All three ran at about 00:46 UTC and exited 1. The parent and build outputs have 172 lines each, and 4cbe362 has 174.

C1 round 2 check on the parent output (computed before any line is compared):
```
$ for t in 'shallow clone; run git fetch --unshallow' 'single-branch clone; run git remote set-branches' 'not checked (no git)'; do echo "grep -cF '$t' cp-par.txt -> $(grep -cF "$t" cp-par.txt)"; done
grep -cF 'shallow clone; run git fetch --unshallow' cp-par.txt -> 0
grep -cF 'single-branch clone; run git remote set-branches' cp-par.txt -> 0
grep -cF 'not checked (no git)' cp-par.txt -> 0
$ grep -c 'not checked' cp-par.txt
2
```
The parent output holds none of the three texts. Its 2 `not checked` lines are the `LOG TIME:`/`LOG BATCH:` 048/083 notes, which do not void it under the round-2 wording. The output exists, the run exited 1 (not 2), and it was not cut off (it ends at `SKIPPED: none`, like the build's). **Parent-commit clause: computed.**

Parent (`c031671`), whole output:
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
144: in progress (FULL: next 05)
145: awaiting A1 (FULL)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: 145
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 143
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```

Build (`0fe1a9c`), whole output:
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
144: in progress (FULL: next 05)
145: awaiting A1 (FULL)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: 145
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 143
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 143 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1913 passed, 1 skipped in 309.18s (0:05:09)' vs '1 failed, 1888 passed, 1 skipped in 281.60s (0:04:41)')
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```

`diff cp-par.txt cp-build.txt`:
```
159c159
< INCOMPLETE: none
---
> INCOMPLETE: 143 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1913 passed, 1 skipped in 309.18s (0:05:09)' vs '1 failed, 1888 passed, 1 skipped in 281.60s (0:04:41)')
```

The failing lines of `test_repo_pipeline_has_no_skipped_items` at the build commit (the lines its asserts read, tests L242-L260: exit code, `I3 FAIL:`, `INCOMPLETE:`, `LOOP LIMIT:`; `UNTRACKED CHANGE: none`, `STASH: none`, `RESEARCH CODE: none`, `UNCOMMITTED STEP: none`, the `RULE NOT SEEN:` and `LOG BATCH:` lines hold). They are read from the whole build output above, not from the first failed assert, and classed under the round-2 wording:
| Line at the build commit | Class | Why / what clears it |
|---|---|---|
| `I3 FAIL: 122, 143` | (a) 071 clause | `I3 FAIL:` line. Both items it names were sent back (122/06 and 143/06 r1, FAIL). It is also (b): the whole line is identical at c031671. It is a joined line (C5), and no entry differs from the parent |
| `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` | (a) 071 clause | item line of an item sent back. Also (b), identical at the parent |
| `143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))` | (a) 071 clause | this item's own send-back, 06 r1. Also (b), identical at the parent. It clears when I3 writes a PASS round in 06 |
| `LOOP LIMIT: 122 (round 4: I2, I3; no ...; item 130)` | (b) identical at the parent | the whole line is equal at c031671 (it is not in the diff above). 122 is parked (01 B7) |
| `INCOMPLETE: 143 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1913 passed, 1 skipped in 309.18s (0:05:09)' vs '1 failed, 1888 passed, 1 skipped in 281.60s (0:04:41)')` | (c) not covered: this item's own | the parent reads `INCOMPLETE: none`. It clears with the next commit, which adds the round-2 I2 log line whose tests field equals this 05's `Suite:` line. I3's step 2 run shows whether it is gone |

There are no other failing lines: `A1 FAIL: none`, `UNTRACKED CHANGE: none`, `STASH: none` and `SKIPPED: none` all hold at the build. Own-branch lines (06 r1 observation): the parent and the build differ only on the `INCOMPLETE:` line. No `IN PR:`, `RULES BRANCH:` or `143: IN PR` line differs between them, so there is nothing to list as information.

C4 (round 2: the first parent holds this item's round-1 commits 2f41b19, c9708f6 and fd7b0fb). check_pipeline at 4cbe362 (the parent of this item's first build commit). `diff cp-first.txt cp-build.txt`:
```
143c143
< 143: IN PR (origin/daily-fixes/2026-12-09 has 01 02 03 04 05 06; was in progress here)
---
> 143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
145c145
< 145: IN PR (origin/daily-fixes/2026-12-09 has 01 02 03 04 05; was in progress here)
---
> 145: awaiting A1 (FULL)
149,150c149,150
< AWAITING A1: none
< IN PR: 143, 145
---
> AWAITING A1: 145
> IN PR: none
154,155c154
<   origin/daily-fixes/2026-12-09: items 143, 145; merges cleanly; last commit 2026-12-10 (0 days)
< RULES BRANCH: origin/daily-fixes/2026-12-09 changes .claude/agents/i2-builder.md, .claude/commands/run-item.md, templates/build-report.md, templates/verification.md; build new items on top of it (item 049)
---
> RULES BRANCH: none
157,158c156
< BRANCH FAIL: 143 (origin/daily-fixes/2026-12-09: I3 FAIL; FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
< I3 FAIL: 122
---
> I3 FAIL: 122, 143
161c159
< INCOMPLETE: none
---
> INCOMPLETE: 143 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1913 passed, 1 skipped in 309.18s (0:05:09)' vs '1 failed, 1888 passed, 1 skipped in 281.60s (0:04:41)')
```
(b) lines that are absent at 4cbe362:
- `I3 FAIL: 122, 143`: at 4cbe362 the line reads `I3 FAIL: 122`. Covered by the letter; first seen in this item's commit fd7b0fb (`git log --format=%h -- work/143/06-verification.md` printed only `fd7b0fb`, the 06 r1 FAIL). It is also (a), so the 071 clause covers it without the new clause.
- `143: I3 FAIL (...)`: at 4cbe362 it reads `143: IN PR (...)`. Covered by the letter; first seen in this item's commit fd7b0fb. It is also (a).
- `LOOP LIMIT: 122 (...)` is identical at 4cbe362, so it is not on this list.
So no (b) line in this build depends on the new clause alone and comes from this item's own earlier round. The 4cbe362 run is post-push, so it also shows `IN PR: 143, 145`, `RULES BRANCH: origin/daily-fixes/2026-12-09 ...` and `BRANCH FAIL: 143 (...)` (HEAD-relative lines, 04 Extra research 1). These are information for I3. None of them is a line at the build.

File count (item 123) after the mutants and step 7: the two build files are committed in 0fe1a9c, so the listing shows no path and no other path is listed. This round's log field uses the build-tree count pasted under "Round 2 build suite" (`2`), taken before the build commit, as round 1 did:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```

### Limits (round 2)
- These are round 1's Limits, unchanged: text pins only; "any identical line" excuses a pre-existing defect while it stays identical (`LOOP LIMIT: 122`, and here also `I3 FAIL: 122, 143`); reworded lines get no cover; Part B costs about 1.77 s per row per round (this round: 6 rows in 11 s + 7 s).
- 04 round 2 residual (information): with C1 narrowed, a failing line that itself reads `not checked (...)` for a reason other than clone depth is compared like any other line. No such failing line occurs in this build. The only `not checked` lines are the two `LOG TIME:`/`LOG BATCH:` notes, and the repo test does not fail on them.
- Follow-ups to the person are unchanged: (i) and (ii) from round 1, plus the residual above under (i).

Pipeline state note (items 071, 143): `test_repo_pipeline_has_no_skipped_items` fails on this branch while 122 and 143 are in I3 FAIL and 122 is at LOOP LIMIT. The lines are classed (a)/(b) above, and the one (c) line is this item's own. This is expected and not a defect of this build.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 4cbe362` lists only .claude/agents/i2-builder.md, .claude/commands/run-item.md, templates/build-report.md, templates/verification.md, tests/test_pipeline_check.py and work/143/05-build-report.md; there is no ccbot/realtest.py, TRIGGER file or data/real/ change). Round 2: also not required (`git diff --stat c031671 0fe1a9c` lists only .claude/agents/i2-builder.md, tests/test_pipeline_check.py and work/143/05-build-report.md)

## Deviations from plan
1. Mutant runs split into two calls (a1-a4, then a5) instead of one call with all 5 rows, because of this worker's limit (long commands are killed; at most 4 rows per command). Both calls use 04's selection, ref and rows unchanged, and each pastes its own BASE/ROWS lines with its own `Mutant base:`/`Mutant rows:` markers.
2. The build was committed in two commits: 2f41b19 (build + 05 build part, so the mutants could run at a commit holding both, item 124), then this commit (05 test/mutant part + I2 log line). Only 2f41b19 changes files outside work/ and logs/, so the build commit is 2f41b19 and its first parent is 4cbe362 (step 7 above).
3. (Added in round 2, 06 r1 F-2.) Round 1's Tests step 7 applied a narrower rule than the text it built. Round 1's T143_I2 said the parent output does not count, and no line is covered by it, if "it prints `not checked` lines". The parent output 4cbe362 had 2 such lines (`grep -c "not checked" cp-par.txt` printed `2`: the `LOG TIME:`/`LOG BATCH:` 048/083 notes). By the letter, the clause was therefore `not computed`, and `LOOP LIMIT: 122 (...)` was (c) not covered. Round 1 read "`not checked` lines" as "only those from a shallow clone", computed the clause, and classed that line (b). That reading departed from the letter of the rule under test. It should have been listed here and sent to I1, and it was not (round 1 wrote "Otherwise none"). Fixed in round 2: I1 narrowed the wording (04 round 2 C1). Round 2 step 7 applies the new wording by its letter and classes again.
4. Round 1, otherwise none. The texts, test code, rows and selection are 04's unchanged.
5. Round 2: the mutants ran in two calls (a1-a4, then a5-a6), not in one call with 6 rows, because of the same 4-rows-per-command limit. 04's rows, selection and ref are unchanged, and each call has its own BASE/ROWS lines and markers.
6. Round 2: the build commit's first parent is c031671, not the S0 commit 16a4086. Two item-145 commits (272c056, c031671: a logs line and work/145/06 only) landed while the build suite ran. Step 7 compares at the real parent, as T143_RUN says. The S0 output (16a4086) is pasted as the baseline. As in round 1, the build is two commits: 0fe1a9c (build + 05 round-2 build part) and the commit that adds this 05 rest and the I2 log line. Only 0fe1a9c changes files outside work/ and logs/.
7. Round 2, otherwise none. The T143_I2 text, the test constant and rows a1-a6 are 04 round 2's unchanged. Step 7 applies the round-2 C1 wording by its letter. No reading departs from it: the three texts were counted with fixed-string grep (0, 0, 0).

## Recurring issues checked
I read logs/recurring-issues.md first (RI-001 to RI-018). The open or ESCALATED entries are RI-001 (ESCALATED), RI-014 (OPEN) and RI-017 (OPEN). Each is checked against this build:
- RI-001 (ESCALATED): no rule here is assumed to have candidates. The placement count (1 item-122 line per template) was asserted by edit.py before inserting. The parent-commit clause was measured live in Tests step 7, and the suite count was measured (1888 = 1884 + 4).
- RI-014 (OPEN): full clone (`false`). The C1 sentence makes `not checked` output cover nothing. No git call was added to any script.
- RI-017 (OPEN): no comment delimiter was added (grep above). Backticks are even (12/8/10). tests/test_md_comments.py passes on both templates and both .claude files.
- Also applied: RI-002 (an absent parent output covers no line, C1, mutant a5), RI-006 (every count copied from a command: 5 files, 1888, the ROWS line), RI-007 (code committed with its 05), RI-010 (the parent duty has its 05 field, step 7 below, and a text pin), RI-012 (whole-line equality, compared with `diff`, never a substring), RI-015 (bytecode guard on every run, env line above), RI-016 (mutants only through scripts/mutants.py `--ref <build sha>`) and RI-018 (BASELINE_EXCLUDE not touched).
Round 2 (logs/recurring-issues.md re-read 2026-12-10; the same open or ESCALATED entries: RI-001, RI-014, RI-017):
- RI-001 (ESCALATED): round 1's C1 condition was an RI-001 shape (a condition never counted; 06 r1 F-1). Round 2's condition was counted live on this build's parent: 0 of the three texts (fixed-string grep 0/0/0), and 2 `not checked` lines, both the 048/083 notes. So the clause is computed on this full clone, as 04's 0-of-17 figure predicts. Whether round 1 counts as an occurrence or a near miss is A1's call. The suite count was measured: 1913 = 1913 + 0.
- RI-014 (OPEN): full clone (`false`). The condition is now keyed to the clone-state texts that check_pipeline prints. It is pinned by `test_t143_i2_text` and by mutant a6 (KILLED). No script change.
- RI-017 (OPEN): T143_I2 has 16 backticks (edit2.py). No `<!--`/`-->` was added (grep exit 1). tests/test_md_comments.py passed (targeted run).
- Also applied: RI-002 (absent or clone-blind parent output covers no line: a5 and a6 KILLED), RI-006 (counts copied from commands: 2 files, 1913, ROWS 4 + ROWS 2), RI-007 (code committed with its 05 in 0fe1a9c), RI-010 (the C1 check result is a 05 field, step 7), RI-012 (whole-line `diff`, fixed-string grep), RI-015 (bytecode guard, env lines above), RI-016 (mutants only via `scripts/mutants.py --ref 0fe1a9c...`), RI-018 (not touched).
RI-001: ESCALATED, unchanged (round-2 condition counted live: 0/0/0 on the parent; round 1's F-1 shape is A1's to judge)
RI-014: OPEN, unchanged (full clone used; the parent output is voided only by the shallow/single-branch/no-git texts, pinned by a6)
RI-017: OPEN, unchanged (no delimiter added; backticks even, 16)
RI-002: GUARDED, unchanged (parent output absent or clone-blind: no line covered, pinned by a5 and a6)
