# Work item 138
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Two rule-text alignments (RULE_PATHS; need the person's OK in the PR):
(a) .claude/commands/run-item.md: an environment fact the orchestrator gives an agent (installed versions, paths) quotes the exact command, with interpreter flags (`-I`), and its output; else it is labelled unverified. Hand-offs that repeat such a fact quote it the same way.
(b) templates/build-report.md L13 and templates/verification.md L11 say "at the committed build sha"; the round 2 agent sentence (124) says "at a commit that holds both the build and its item's 05". Align the templates to the agent text.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
(a) work/126/04 L27 ("orchestrator fact, 2026-11-29. Only PyYAML 6.0.3 is installed system-wide"); logs/audit/2026-11-30-126.md F-2. A1 2026-11-30: `python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"` -> `6.0.1 /usr/lib/python3/dist-packages/yaml/__init__.py`; without `-I` -> `6.0.3 /root/.local/lib/python3.13/site-packages/yaml/__init__.py`. The orchestrator's fact was wrong; I2 built a venv that changed nothing (126 A1 F-2).
(b) logs/audit/2026-11-30-124.md Follow-up 3 (branch daily-fixes/2026-11-29).
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). (a) root cause: an environment fact recorded without the command and its flags.
## Recurring issue link (RI-#, if any)
None (a). RI-016 (b, wording only).
## Done looks like
run-item.md sentence present and pinned by a text test; the two template lines match the agent sentence; old text found 0 times.
