# Work item 142
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
check_pipeline's line reader treats `<!--` inside inline code as a real HTML comment; and the md-comment test (139) skips work/ and logs/audit/.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
138 I3 F3 (work/138/06): a backticked `<!--` in prose hid later markers, so 06 read falsely INCOMPLETE. 139 I3: work/ and logs/audit/ are outside tests/test_md_comments.py scope; missing scope dir (x4) not pinned. 139 A1 extras: short reopen form, scan_paths relative path, opener count, ValueError message not pinned.
## Root cause and prevention guardrail (BUG only)
Root cause: `_md_lines` scans raw text for `<!--` without skipping inline code spans; RI-017's guardrail covers rule files only.
Guardrail: `_md_lines` skips openers inside backtick spans (fixture from 138/06); test_md_comments scope adds work/*/*.md and logs/audit/*.md; pins for missing scope dir, reopen form, relative path, opener count, ValueError text.
## Recurring issue link (RI-#, if any)
RI-017 (same pattern).
## Done looks like
138/06 fixture reads complete; md-comment test passes on all of work/ and logs/audit/.

## Run asked (person, 2026-12-08)
Person asked to run 140-145 (thread "Covered-call daily audit", 2026-12-08 02:42 UTC). Under the 2026-12-04 rule (max 3/day): 140, 141, 142 in the 2026-12-08 run (after 148); 143, 144, 145 in the 2026-12-09 run. 143 still needs the person's OK on its rule text before I2.
