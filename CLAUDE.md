# Cover-calls repo rules

This repo runs every code change through a work-item pipeline.

Code paths: `ccbot/`, `config/`, `scripts/`, `tests/`, `.claude/`, `templates/`
Also any `.py` file under a work item's folder (work/NNN/).

Before you change any of them, open a work item first:
1. Get the ID with `python3 scripts/check_pipeline.py --next-id`.
2. Write `work/<ID>/request.md` from `templates/request.md`.
3. Run `.claude/commands/run-item.md` for that ID.

If `--next-id` refuses, or this thread cannot run the pipeline, stop and tell the person. Do not commit the change.

A change merged with no work item prints `UNTRACKED CHANGE:` on every daily check until an item adopts it. To adopt it, the item's request.md gets a column-0 line `Adopts: <40-hex sha>`, committed while the item is open. The entry clears only at that item's A1 PASS.

Merge PRs with "Create a merge commit", never squash or rebase.

Paper trading only: no live keys, no live orders.
