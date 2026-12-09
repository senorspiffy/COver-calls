# 07 Audit task - 140
I3 PASS (round 3, at head 82ef7d6 on daily-fixes/2026-12-08). Earlier rounds:
- Round 1 FAIL to I1 and I2: 140-line survivors br04/sp10/sp02/sp05/rr20/cc1/T1, E1 not killable through the runner.
- Round 2 FAIL to I1 and I2: cp07 not equivalent on Python 3.11; the X1 fail-closed claim unpinned.

The round 3 build b21b5cf changes one `_cap_problem` line plus its comment, one docstring clause in scripts/mutants.py, and three tests in tests/test_mutants.py. scripts/_mutants_rec.py is the round 2 file (bf3e3bf), byte-equal. Nothing under ccbot/ or config/ changes.

Things to look at:
1. **Negative hard limit = unlimited (R3-C1).** `if hard >= 0 and hard < cap:` treats every negative `getrlimit` hard value as unlimited. That covers RLIM_INFINITY (-1) and python3.11's signed read of a limit of 2^63 or more (2^64-2 reads as -2, measured in 06 round 2 and round 3 under `prlimit`). Two things to confirm:
   - On a host with python3.10, the read is the same as 3.11. It is not measured here, because python3.10 is not on PATH.
   - Nothing else in the runner reads the hard limit as a number. The launcher's `setrlimit` gets only the cap.
   The edges are pinned: -2 and -1 run, 0 and cap-1 are refused, cap runs.
2. **Four survivors, all recorded equivalents.** rv19, rv25 and rv29 have column-0 `equivalent:` lines in 05 round 3: rc is in {0, 1} at those lines. The reason for S3 is in prose: the parent is checked before `_make_scratch`, so `parents=True` has nothing to create. I checked all four in round 2, and the lines did not change in round 3. `conjuncts.py --check` on 05 exits 0 for all six functions.
3. **Mutant evidence is split.**
   - 05's 113 rows are I2's 29 runs at b21b5cf. Chunk 28 was re-run after a container restart (05 Deviation 19), and the cut-off output has a `cut: ` prefix.
   - My runner re-ran 12 rows at 82ef7d6, all KILLED: the 7 `_cap_problem` +11 keys, Z1, Z2, cc1, X1, and q1, which is round 2's line put back.
   - If you re-run anything, keep each command under the session limit (at most 4 rows per runner call).
4. **c13 claims no runner verdict.** A missing MUTANTS_RECORD at `pytest_configure` raises KeyError and writes nothing (F10). Under the runner the variable is always assigned (c10, E1 KILLED). Check that no doc or 05 line still says that the missing-variable path is "ERROR" through the runner. The round 2 wording in 04 R2-C2 and 05's round 2 RI-002 line stays as history, and round 3 supersedes it.
5. **RI-016 status.** 05 writes "guardrail built (140 ...); A1 decides". The four near misses that 140 targets (a1m, C1, scratch, M1) are KILLED through the runner. Decide whether RI-016 moves on merge, and word its status note.
6. **Suite on the branch.** Here it gave `1 failed, 1749 passed, 1 skipped`, and test_repo_pipeline_has_no_skipped_items is the only failure (122's I3 FAIL / LOOP LIMIT, RI-018). After this 06 and 07, 140 should no longer appear in that failure.
7. **Not claimed:** a `--mem-cap` of 2^63 or more (8 EiB) is not a real input. For such a cap, `setrlimit` decides, and no docstring clause or test speaks to it. No rule the person follows (001) changes.
A1 result: PASS (2026-12-09, logs/audit/2026-12-09-140.md)
