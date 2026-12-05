# 04 Build plan - <ID>
Fit verdict: FIT | FIT WITH CHANGES | NOT A FIT
## Extra research (with sources)
## Files to create/change
## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).
## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
## Guardrail tests
- Feasibility: <rule> → <test pinning its count>
- Missing inputs: <input> → <absent-case test>
- Compound checks: <file>::<function> [lines A-B] → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py <file> <function> [--lines A-B] and of the same command with --check 05; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125)
- Info rows: <probe info row> → the 03 text or fixture it supports; a measured result that contradicts text 03 fixed word for word (a docstring, a label, a count) is a Deviation that sends 03 back to R3, the same as a fixture mismatch (item 119)
- Guard flags: <tuple, file:line> → one mutant per entry, each with a fixture that sets the config the flag overrides and a leg showing that config takes effect without the flag, or EQUIVALENT (pinned by <test id>): <reason, from a measured run>; a test asserts the table of entries equals the tuple (item 120)
- Mutant ids: list the ids only, never a typed total; I2/I3 copy the count from the runner's ROWS line (item 122)
## Expected result
