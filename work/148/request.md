# Work item 148
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-12-07
Adopts: f98d552fbceadb60d6fad169ced2dceee01f8e06
## What we want
1. Put the 2026-12-07 plan30k change (PR #46, merge f98d552, commit be6bd60: `config/plan30k.json`, `config/plan30k_weekly.json`, `tests/test_practice.py`) through the checks it skipped: do the two configs match the person's $30k real-money plan (core BMY, VZ, BAC, CSX monthly V0 with bench USB, MDLZ, PFE, KGC; $6,500 OXY weekly V2 with KGC bench; totals $30,000; paper only), and do the new tests pin that? Report any mismatch; config/ changes, if any are needed, go to the person, not into this PR.
2. Give `check_pipeline.py` a way for a work item to adopt a commit that is already merged without an item, so the UNTRACKED CHANGE entry for it clears once that item is complete (A1 PASS) and not before. Today a merged commit can never be covered: each commit is judged against items open at its first parent (item 053), so f98d552 would print `UNTRACKED CHANGE:` and exit 1 every day forever and `test_repo_pipeline_has_no_skipped_items` fails.
3. Prevention: tell threads outside the audit pipeline, before they change code, that a change to ccbot/, config/, scripts/, tests/, .claude/ or templates/ needs a work item first.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
- Daily audit 2026-12-07, `python3 scripts/check_pipeline.py` on main f98d552 (full clone), exit 1:
  `UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)`
- PR #46 (branch claude/project-thread-gjf3ih, merged by senorspiffy 2026-12-07 22:57 UTC as a merge commit): body says "paper only, no live keys", tests 1674 passed, 3 skipped. No work/<ID>/ files.
- Repo has no CLAUDE.md; the pipeline rule lives only in .claude/commands/run-item.md and README.md L8, which a thread doing other work does not read.
## Root cause and prevention guardrail (BUG only)
Root cause: the pipeline rule is enforced only after the fact (A1's daily check_pipeline run) and is written only where pipeline agents look. Project threads outside the audit (here, the real-money-plan thread) change config/tests and the person merges, so the change skips R1-A1. And once merged, the checker has no way to record that an item has since reviewed that commit.
Guardrail (for R1/I1 to weigh): (a) a root CLAUDE.md (read by every Claude Code thread on this repo) that states the work-item rule for CODE_PATHS and how to open an item; (b) an `Adopts: <sha>` (or similar) line in a BUG request.md that check_pipeline accepts only for a commit that is on HEAD's history and was untracked, with the entry shown as `ADOPTED (<ID>)` while the item is open and cleared at A1 PASS; tests: adopted commit with open item still listed, with A1 PASS cleared, a sha not in history or not untracked refused; (c) optional: a CI workflow that runs check_pipeline on each PR so the line shows before merge.
## Recurring issue link (RI-#, if any)
RI-007 (work used before its pipeline steps ran): 7th occurrence.
## Done looks like
check_pipeline on main after the fix PR merges prints `UNTRACKED CHANGE: none` (f98d552 adopted by 148, A1 PASS); tests pin adopt/refuse cases; CLAUDE.md states the rule; 148's 05/06 report the plan30k check result. Nothing under ccbot/ or config/ changes.
