# 06 Verification - <ID>
Verdict: PASS | FAIL (round <n>; earlier rounds: <verdicts>)
Sent back to: <I1 | I2 | I1 I2 | none>
<!-- On every round, FAIL too, update these two lines first. Verdict: its first word is PASS or FAIL (bold allowed), then the latest round. Sent back to: I1, I2 or I1 I2 on FAIL, none on PASS. check_pipeline.py reads the first Verdict and Sent back line outside code fences (item 071). -->
Scratch dir: <absolute path printed by mkdtemp; one line per dir used, or none (<reason>)>
## I1 audit (plan vs research)
## I2 audit (build vs plan)
## Tests re-run (output)
Each later round's runs go under their own level-2 heading `## Tests re-run (round N)`, never under a `###` heading or a `Round N ...` heading (item 091).
One `Mutant rows:` marker per mutant table, then a blank line, then the table; paste the runner output whole in a fence with its `ROWS <n>` line; BUILD (unmutated) is not a row; leave a blank line after the table; write the label in backticks in prose; the marker counts I3's own runner only, and 05's `ROWS` line is quoted in prose, never in a fence (item 122).
When the item has a mutant table, each round's run section repeats the full mutant table and any `equivalent:` lines, from that round's own `scripts/mutants.py` run with its own fenced `BASE` and `ROWS` lines, never copied from an earlier round; `scripts/conjuncts.py --check` reads only the latest run section (items 133, 143).
Run mutants only at a commit that holds both the build and its item's 05, with `python3 scripts/mutants.py --ref <that sha>`; paste its whole output in the same fence as its `ROWS` line; put one `Mutant base:` line per run directly above that run's `Mutant rows:` marker, never between the marker and its table; copy n and the 12-hex sha from the fenced `BASE exit 0` line; a run that exits 2 is not evidence; 05's BASE line is quoted in prose, never in a fence (item 124).
Mutant base: <n> ids at <sha12, from the runner's fenced BASE line>; or none (<reason>)
Mutant rows: <n from the runner's fenced ROWS line; or none (<reason>)>
## Real-data effect (diff_reports output, pasted)
<!-- Required when the item changes ccbot/realtest.py or a module/file it reads (TRIGGER and TRIGGER_DIRS in scripts/check_pipeline.py: ccbot/realtest.py, costs.py, expiries.py, config.py, pricing.py, config/default.json, tickers.json, holidays.json, data/real/; from item 070 check_pipeline.py requires diff_reports' TOTAL line in this section). Paste: before/after SHA, --data path(s) and their hash, python/pandas version, the command, and the whole output down to TOTAL. Otherwise: `not required (<git diff --stat file list>)`. I3 runs diff_reports.py, with the same `--max-rows` as 05, on 05's base dir (or its own base run) and its own full head-run dir, never 05's head dir (item 073), and compares its TOTAL line with 05's. Also paste the head run's `--out` dir, worktree, log file and wall time, and `cmp` of this output with 05's saved output file: identical, or differs (the differing lines); if that file is gone, compare with the lines pasted in 05 and say so. -->
## Recurring issues checked (step 0)
Recurring issues checked: RI-0xx, RI-0yy (what you checked for each)
## Pipeline line (step 2)
check_pipeline line: `<ID>: <status> (...)`
## Sent back / sent to Audit
