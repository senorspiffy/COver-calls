# Work item 139
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
A test that fails when a shared markdown rule/log file has an unclosed HTML comment, so a dropped `-->` cannot hide content from the person again.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/recurring-issues.md L6 `<!-- Entry format:` had no closing `-->` (`grep -c -- '-->' logs/recurring-issues.md` = 0 at main 8c9d8b3). `git log -G'^-->'`: the closer was removed in 5b11308 (2026-10-30, "Fix audit bugs 003-008"), which replaced the format block. Since then every `## RI-` entry renders inside a comment on GitHub (empty page for the person). Found by R3 on item 132 (side note in its hand-back, 2026-11-30), confirmed by A1. A1's daily commit 2026-11-30 closes it (fix branches may not edit this file, item 036).
## Root cause and prevention guardrail (BUG only)
Root cause: an edit replaced a commented block and dropped its closer; agents read raw text, and no check reads the markdown structure of logs/recurring-issues.md, templates/ or .claude/.
Guardrail: tests/ test over logs/recurring-issues.md, templates/*.md, .claude/agents/*.md, .claude/commands/*.md: each `<!--` is closed by `-->` before the next `<!--` or end of file, and every `## RI-` heading in recurring-issues.md is outside a comment. Fixture: a file with an unclosed `<!--` fails; mutant dropping the closer check is killed.
## Recurring issue link (RI-#, if any)
RI-017 (new, 1 occurrence).
## Done looks like
Test passes on the branch head; on a copy of recurring-issues.md at 8c9d8b3 (unclosed) it fails naming the file and line 6.
