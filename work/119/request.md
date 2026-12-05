# Work item 119
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-28
## What we want
The frontmatter parser's measured disagreements with PyYAML are all either fixtures or accurate docstring lines: (a) `hooks:` / `- |` / ` x` gives a false INDENT(4) though both loaders load it; (b) the 115 docstring calls the D5 (a)/(b) holes "Not checked (YAML's reading not checked)" though 115's own probe measured both loaders reject them while the test returns {Read, Write}.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-28-114.md P-1 and work/114/05 D3 (PR #41): `hooks:`/`- |`/` x` -> INDENT(4), PyYAML 6.0.1 + 6.0.3 load {'hooks': ['x\n']}. logs/audit/2026-11-28-115.md F-1, work/115/05 T2 and 06 (PR #41): D5 (a)/(b) rejected by both loaders, test returns {Read, Write}.
## Root cause and prevention guardrail (BUG only)
Root cause: 03 fixed the docstring text word for word before the probe ran, and rule D-P covers only fixtures, not info rows; block-scalar content indent is taken as the item's node column, not dash + 1.
Guardrail: every measured shape where the parser and both loaders disagree is a fixture or a docstring line (pinned by an info fixture); an info-row result that contradicts 03-fixed text is a Deviation that sends the text back to R3.
## Recurring issue link (RI-#, if any)
RI-002 (near miss, found before merge, not counted).
## Done looks like
Both shapes pinned by named info fixtures; docstring lists D5 (a)/(b) as measured known passes and D3 as a known fail-closed error (or D3 fixed with a PyYAML-matching rule).
