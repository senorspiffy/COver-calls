# 07 Audit task - 141
I3 PASS (round 2, at head 4cc9762 on daily-fixes/2026-12-08; build 09546bc). Earlier round:
- Round 1 FAIL to I1 and I2. Three problems: `args=` argv was not read (k1); shell-string spawns were neither flagged nor named (k2, k3); and the "takes no value" clause was unpinned (p3 survived).

Round 2 changes only tests/test_stale_bytecode.py, plus one comment sentence in tests/conftest.py. scripts/mutants.py, tests/test_pipeline_check.py and the three agent texts are the round 1 build (37af812), unchanged. Nothing under ccbot/ or config/ changes.

Things to look at:
1. **Spawn aliases (I1's addition, beyond I3's round 1 asks).** `_spawn_aliases` maps `from <m> import <spawn name> as <alias>`, found anywhere in the module, to the spawn name. I found no alias shape that loosens the check, because every value in the map is a spawn name that gets checked (06 round 2 probes x1, x5; al1 KILLED). Confirm that you agree. Also confirm that a module with two aliases of one name (dict last-wins) cannot hide a spawn.
2. **The Limit paragraph** (04 round 2 = 05 round 2, byte-equal). It names these as out of scope: assignment, `functools.partial`, `getattr`, fixture -> helper, the child's own program content, and process pools (with a reason). I3 probed L1-L6, and each is unflagged as stated. The pool reason (`_args_from_interpreter_flags` copies -B/-I/-E) was checked on 3.13 only. On a 3.10/3.11 host, check that `multiprocessing.spawn.get_command_line` still uses it.
3. **Fail-closed reach on the real tree.** T10 still lists the same 6 wider fixtures with 0 flagged. A future wider fixture that runs a non-Python child (for example `["git", ...]`) will now be flagged `argv not [sys.executable, str literals]`. This is by design, but the person should know that such a fixture will need a different form.
4. **Mutant evidence is split.** 05 has I2's 114 rows (78 key rows and 36 hand rows) in 29 runs at 09546bc, all KILLED. I3 ran 8 rows at 4cc9762, all KILLED: 4 probes (p3, k1m, k23m, al1) and 4 of I2's rows with the same failed sets. If you re-run anything, keep each runner call to at most 4 rows.
5. **RI-015 status line.** 05's guardrail line says "Stays GUARDED". Decide the wording on merge, and whether 131/137's three near misses are now closed (`-I` agent rule T11, mutants.py load T1-T3, wider-fixture check T6-T10/T12).
6. **Suite on the branch.** Here it gave `1 failed, 1835 passed, 1 skipped`, and test_repo_pipeline_has_no_skipped_items is the only failure (122 LOOP LIMIT, 142-145 STUCK, RI-018). After this 06 and 07, 141 should leave the I3 FAIL list.
7. **Not claimed:** the static check does not prove that any manual command obeyed I_FLAG_RULE (a text pin only). No rule the person follows (001) changes.
A1 result: PASS (2026-12-09, logs/audit/2026-12-09-141.md)
