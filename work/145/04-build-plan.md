# 04 Build plan - 145
Fit verdict: FIT WITH CHANGES

Fit check (I1, 2026-12-09, branch daily-fixes/2026-12-09, read only, no shell):
- Account and strategy: this does not touch trading. recap_check is an audit script. No order, sizing, cap or ticker rule changes, so the ~$3k account and the 001 rules are not affected. Paper trading only, and no keys are involved.
- Existing code: 03's line numbers match the code I read. `_check` try block is at scripts/recap_check.py L158-L165, the except tuple at L164, L171 is `recap_status(files, now, {**table, "holidays": hol}, tz)`, and `NotChecked(Exception)` is at L40. In tests/test_recap_check.py, `_bad_table` is at L410-L435, `BAD_LEGS` at L438-L441 (10 legs), `test_holidays_table_bad_not_checked` at L444-L451 and `test_holidays_cache_not_altered` at L454-L463. config/holidays.json L5-L14 has 29 holidays (10/10/9), 5 early closes and covers `["2026-01-01", "2028-12-31"]`. Every refusal count in 03 S6 holds on that file. The result is 0 refusals.
- Branch fit: the build order is 143, 144, then 145. 143 changes tests/test_pipeline_check.py and rule/template text. 144 changes tests/test_conjuncts.py, tests/test_agent_tools.py, tests/test_pipeline_check.py and a docstring in scripts/check_pipeline.py (work/144/03 L4). Neither touches scripts/recap_check.py or tests/test_recap_check.py (grep `recap_check` over work/143, work/144: 0 hits). So 145 has no file clash. 145's I2/I3 follow the run-section rule as 143 leaves it: each round repeats its own mutants.py table with fenced BASE and ROWS lines.
- Self-merge constraint: the diff changes only scripts/recap_check.py and tests/test_recap_check.py, plus work/145/ and logs/. Nothing changes under ccbot/, config/, .claude/ or templates/. config/holidays.json is read only. Every fixture builds its table from a fresh `json.loads` and never writes it.
- Changes I make to 03's map (hence FIT WITH CHANGES): C1, a fixed code shape (for-loops, one helper) so the conjunct keys are simple and each one has a known killer. C2, one more leg, `partial-2026`, so each operand of the full-year test has its own killer. C3, a test for the shipped-table counts (RI-001). C4, precondition asserts in T-yearend. C5, the Compound checks duty (conjuncts.py over the new try block). C6, no fixture uses a basic-format date string (Extra research 1).

## Extra research (with sources)
1. `date.fromisoformat` on Python 3.11+ accepts any ISO 8601 date, including basic format (`'20191204'` gives 2019-12-04) and week dates (`'2021-W01-1'`). The docs say: "Changed in version 3.11: Previously, this method only supported the format `YYYY-MM-DD`" (https://docs.python.org/3/library/datetime.html, stored copy fetched 2026-12-09). Effects:
   - (a) The project declares Python >= 3.10 (RI-008), and the outcome of a basic-format holiday or early-close string depends on the Python version. On 3.10 it is ValueError (`unreadable`). On 3.11+ it parses. So no 145 fixture may use a non-`YYYY-MM-DD` string as a date that is meant to parse. Use the 03 legs as written: month 13 and int are invalid on every version. Planned as C6.
   - (b) c7 compares parsed dates (`e in set(hol)`), not raw strings. On 3.11+ it therefore catches an early close written `"20261126"` that overlaps a holiday. ccbot/bot.py L271 compares raw strings and would not. That is outside this item (ccbot/), so it is listed as a follow-up candidate only and is not built here.
2. 03 S10 says M145-1 (c0 removed) on table-list gives "a caught name or a traceback". The language reference says "If key is of an inappropriate type, TypeError may be raised" (https://docs.python.org/2.3/ref/sequence-types.html, stored copy; old docs version, supporting only). So the likely result is `unreadable (TypeError)`. No test asserts this name. The table-list leg asserts the c0 line, and any other line kills the mutant. 03's "row 13 removed" decision is kept.
3. Simpler method (C1). 03 lets the builder pick the loop shape. A `next(..., None)` + `is not None` shape adds `is`/`is not` compare keys, and the conjuncts lister then asks for one more row each. Plain `for` loops with an `if ...: raise` give only the keys that 03's mutants already name. One module helper `_invalid(what)` returns the NotChecked, so the reason prefix is written once.
4. An edge case 03 missed (C2): the full-year test `lo <= date(y, 1, 1) and date(y, 12, 31) <= hi` has two operands. partial-2028 kills a drop of the second operand. No leg kills a drop of the first one: no-2026 refuses either way, and covers-one-day counts no year either way. A leg where covers starts mid-year in a year with no holidays (`partial-2026`, S-I1 below) kills it.

## Files to create/change
1. `scripts/recap_check.py`
   - After `class NotChecked` (L40-L41), add:
     `def _invalid(what):` with docstring `"""NotChecked for a table of the wrong shape: config/holidays.json invalid (<what>)."""`, body `return NotChecked(f"config/holidays.json invalid ({what})")`.
   - `_check` try block (L158-L165), in this order and this shape (03 step 1, c0-c7):
     ```
     table = expiries.load_holidays()
     if not isinstance(table, dict):
         raise _invalid("not a JSON object")
     if not isinstance(table["covers"], list):
         raise _invalid("covers is not a list")
     lo, hi = (date.fromisoformat(x) for x in table["covers"])
     if lo > hi:
         raise _invalid(f"covers {lo.isoformat()} after {hi.isoformat()}")
     if not isinstance(table["holidays"], list):
         raise TypeError("holidays is not a list")
     hol = [date.fromisoformat(x) for x in table["holidays"]]
     if not hol:
         raise _invalid("holidays empty")
     for d in hol:
         if not lo <= d <= hi:
             raise _invalid(f"holiday {d.isoformat()} outside covers {lo.isoformat()}..{hi.isoformat()}")
     for y in range(lo.year, hi.year + 1):
         if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):
             raise _invalid(f"no holiday in {y}")
     ec = table["early_closes"]
     if not isinstance(ec, list):
         raise _invalid("early_closes is not a list")
     early = [date.fromisoformat(x) for x in ec]
     holiday_set = set(hol)
     for e in early:
         if e in holiday_set:
             raise _invalid(f"early close {e.isoformat()} is a holiday")
     ```
     The except tuple `(OSError, ValueError, KeyError, TypeError)` and its `unreadable (<Name>)` message stay unchanged, and NotChecked is not added to it. Nothing is assigned into `table`. L166-L172 are unchanged, including L171's `{**table, "holidays": hol}`. The `_lo, _hi` names become `lo, hi`.
   - Add the 03 step 1 sentence to the `_check` docstring, word for word: "A table of the wrong shape (not an object, covers not a list or lo after hi, holidays empty or outside covers, a full covered year with no holiday, early_closes not a list or overlapping holidays) is `config/holidays.json invalid (<what>)`."
   - The module docstring is unchanged (03 step 5).
2. `tests/test_recap_check.py`
   - `_bad_table`: add these legs to the elif chain, each built from the fresh `json.loads` copy (never the cached dict, never written):
     - `table-list` returns `[]`. `table-empty-dict` returns `{}`.
     - `holiday-first-month-13` sets `hol[0] = "2026-13-01"`. `holiday-last-month-13` sets `hol[-1] = "2028-13-25"`.
     - `holidays-dict` sets `"holidays"` to `{}`. `holidays-empty-list` sets it to `[]`.
     - `covers-dict` sets covers to `{"2026-01-01": 0, "2028-12-31": 0}`. `covers-reversed` sets covers to `["2028-12-31", "2026-01-01"]`. `covers-one-day` sets covers to `["2026-11-26", "2026-11-26"]` and holidays to `["2026-11-26"]`. `covers-hi-last-holiday` sets covers to `["2026-01-01", "2028-12-25"]`.
     - `holiday-after-covers` appends `"2029-01-01"` to holidays.
     - `no-2026`, `no-2027` and `no-2028` drop the entries whose year is that year.
     - `partial-2028` sets covers to `["2026-01-01", "2028-01-10"]` and drops the 2028 entries. `partial-2026` (I1, C2) sets covers to `["2026-12-26", "2028-12-31"]` and drops the 2026 entries.
     - `early-closes-str` sets `"early_closes"` to `"2026-12-24"`. `early-close-month-13` replaces `"2026-12-24"` with `"2026-13-24"`. `early-close-int` replaces `"2026-12-24"` with int `20261224`. `early-close-holiday` appends `"2026-11-26"`. `no-early-closes-key` deletes `early_closes`.
   - `BAD_LEGS`: append the 7 unreadable legs from 03 step 3a, with these names: holiday-first-month-13 ValueError, holiday-last-month-13 ValueError, holidays-dict TypeError, table-empty-dict KeyError, early-close-month-13 ValueError, early-close-int TypeError, no-early-closes-key KeyError. The 10 existing tuples stay first and byte-equal.
   - New list `INVALID_LEGS` of `(leg, line)` and `test_holidays_table_invalid_not_checked(monkeypatch, capsys, leg, line)`. It monkeypatches `load_holidays` to return the leg's table and uses `_fake_git(monkeypatch, _names(TWELVE))` and `--now 2026-11-29T12:00:00+00:00`. When `line` is None it asserts code 0 and `out` == the 2 TWELVE lines of `test_twelve_recaps_none_absent`. Otherwise it asserts code 1 and `out == [line]`. Every line is a full `RECAP: not checked (...)` string, as listed in S5 of 03 plus S-I1:
     - table-list -> `config/holidays.json invalid (not a JSON object)`
     - covers-dict -> `... invalid (covers is not a list)`
     - covers-reversed -> `... invalid (covers 2028-12-31 after 2026-01-01)`
     - covers-one-day -> `holiday table covers 2026-11-26..2026-11-26; add NYSE dates for 2026`
     - holidays-empty-list -> `... invalid (holidays empty)`
     - holiday-after-covers -> `... invalid (holiday 2029-01-01 outside covers 2026-01-01..2028-12-31)`
     - covers-hi-last-holiday -> None
     - no-2026 / no-2027 / no-2028 -> `... invalid (no holiday in 2026)` / `(... 2027)` / `(... 2028)`
     - partial-2028 -> None
     - partial-2026 -> `holiday table covers 2026-12-26..2028-12-31; add NYSE dates for 2026`
     - early-closes-str -> `... invalid (early_closes is not a list)`
     - early-close-holiday -> `... invalid (early close 2026-11-26 is a holiday)`
   - Three date fixtures through `main` with `_fake_git` and the real table (03 step 2, S1-S3). Each asserts code 0 and the whole `out` list:
     - `test_year_end_span`, the T-yearend fixture. I1 C4: it first asserts that `"2026-12-25"` and `"2027-01-01"` are in `load_holidays()["holidays"]`.
     - `test_first_holiday_is_extra`. It first asserts `holidays[0] == "2026-01-01"`.
     - `test_last_holiday_not_due`. It first asserts `holidays[-1] == "2028-12-25"`.
     Each precondition assert carries the message "fixture pinned to the 2026-2028 table; update with the 2029 dates (RI-003)".
   - `test_shipped_table_passes_145_checks` (I1, C3, RI-001). On a fresh `json.loads` of config/holidays.json, it asserts that covers is a 2-item list with lo < hi, that the per-year holiday counts are `{2026: 10, 2027: 10, 2028: 9}`, that all 29 holidays are inside covers, that the 5 early closes parse, and that 0 early closes are holidays. It then runs `main` on TWELVE and asserts exit 0. This pins 03 S6's counts as a dated measurement on the shipped file.
   - Nothing else changes (03 step 4).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

I2 runs these, in order, with `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` for every Python run (RI-015; the parked note names recap_check):
1. Before the edit, on the branch head after 144: record the collected ids of tests/test_recap_check.py.
2. After the edit: `python3 -m pytest -q tests/test_recap_check.py`, which must show 0 failed. The collected ids must be the old ids plus only the new ids named above: 7 new BAD_LEGS ids, the INVALID_LEGS ids (S5 legs plus partial-2026), the 3 date tests and test_shipped_table_passes_145_checks. I2 copies the counts from pytest and does not type them (RI-006).
3. Full suite: 0 failed, apart from the person-accepted known line, if it is still red (RI-018).
4. `python3.11 -m py_compile scripts/recap_check.py tests/test_recap_check.py`, if available (RI-008).
5. One real run: `python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k`. Its output must be byte-equal to the same run on the pre-build commit, because the shipped table gives 0 refusals (03 S6).
6. Mutants through `scripts/mutants.py`: BASE row exit 0, the same ids in every row, sha256 vs the build (RI-016). Paths: tests/test_recap_check.py.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Done (1): `[]`, `{}`, malformed/overlapping `early_closes`, lo > hi each give one named `not checked` line, exit 1 | Files 1 (c0-c7) + Files 2 INVALID_LEGS and BAD_LEGS additions |
| Done (2): year-end fixture and first/last corruption legs kill I3-d, I3-e, a5, a6 | Files 2: test_year_end_span, test_first_holiday_is_extra, test_last_holiday_not_due, holiday-first/last-month-13, holidays-dict; mutant rows below |
| Design FOR 1: positional legs plus date fixtures with precondition asserts | Files 2 (positional legs; precondition asserts on all three date fixtures, C4 adds them to T-yearend) |
| Design FOR 2: new refusals raise NotChecked with their own reason; the 10 `unreadable` lines stay byte-equal | Files 1 (`_invalid`, except tuple unchanged); Tests 2 (old ids pass unchanged) |
| Design FOR 3 / AGAINST 3: count only fully covered years | Files 1 c5; legs no-2026/2027/2028, partial-2028, partial-2026 (C2) |
| AGAINST 1: shallow early_closes check (list, parses, none is a holiday) | Files 1 c6, parse, c7; legs early-closes-str, early-close-month-13, early-close-int, early-close-holiday, no-early-closes-key |
| R3 (A) whole-table type check | Files 1 c0; leg table-list |
| R3 (B) covers list check before the unpack | Files 1 c1 (before `lo, hi =`); leg covers-dict |
| R3 (C) boundary legs: covers-one-day, covers-hi-last-holiday, no-2026, no-2028, partial-2028 | Files 2 INVALID_LEGS (all five) |
| Not adopted: R1 (E) 2027 year-end fixture | DROPPED: no mutant needs it (03); 05 scope note (step 7) |
| Not adopted: weekday / inside-covers checks on early_closes | DROPPED: recap_check never uses the value (R2 AGAINST 1) |
| Not adopted: shared validator with ccbot/bot.py | DROPPED: touches ccbot/, which breaks the self-merge constraint; separate item if wanted |
| Removed row 13 (whole-table `[]` exception name) | Not used: the c0 line is asserted, never an exception name (Extra research 2) |
| Step 1 reason texts c0-c7, exact | Files 1, byte for byte; INVALID_LEGS asserts whole lines |
| Step 1 docstring sentence | Files 1 (word for word) |
| Step 2 T-yearend / T-first-holiday / T-last-holiday | Files 2 date fixtures, outputs = 03 S1/S2/S3 lines |
| Step 3a 7 BAD_LEGS legs | Files 2 BAD_LEGS (7 appended) |
| Step 3b 13 legs, line None means 2 TWELVE lines | Files 2 INVALID_LEGS (13 + partial-2026) |
| Step 4 nothing else changes; existing lines byte-equal | Tests 1-2 (ids before/after) |
| Step 5 module docstring unchanged | Files 1 (unchanged) |
| Step 6 mutants (I3-d, I3-e, a5, a6, M-lo, M145-1..15) | Guardrail tests: Mutant ids |
| Step 7 05 scope notes (bot.py L271, scan_calendar, R1 (E)) | I2 writes the three lines in 05 |
| Missing inputs table (every row) | Guardrail tests: Missing inputs |
| Feasibility (step 1: 0 refusals on the shipped file) | test_shipped_table_passes_145_checks (C3) + test_twelve_recaps_none_absent |
| Rule the person follows (001 slack/tolerance/cap) | None changed: the audit script only. A1_RECAP and TPL_NOTE already say `RECAP: not checked (...)` is never none; no rule text update needed |

## Guardrail tests
- Feasibility: c0-c7 on the shipped table (03 S6, dated 2026-12-09: c0 1 of 1, c1 1 of 1, lo < hi, 29 holidays, 29 of 29 inside, 10/10/9 in 3 of 3 full years, early closes 5 of 5 parse, 0 of 5 overlap) → test_shipped_table_passes_145_checks, which pins the counts, and test_twelve_recaps_none_absent, which pins 0 refusals. Fixture windows: T-yearend 10 candidates / 9 expected, T-first-holiday 2 / 1, T-last-holiday 3 / 2 (03 S1-S3). These are pinned by the whole-output asserts.
- Missing inputs, as input → absent-case test:
  - whole table not an object → table-list
  - covers absent → no-covers-key (existing), table-empty-dict
  - covers not a list → covers-dict
  - covers lo > hi → covers-reversed
  - holidays absent / non-list / bad entry → existing legs, plus holidays-dict, holiday-first-month-13 and holiday-last-month-13
  - holidays `[]` → holidays-empty-list
  - holiday outside covers → holiday-after-covers
  - full year with no holiday → no-2026, no-2027, no-2028; a partial year is not counted → partial-2028, partial-2026
  - early_closes absent → no-early-closes-key; not a list → early-closes-str; bad entry → early-close-month-13, early-close-int; overlap → early-close-holiday
  - file missing / bad JSON → test_holidays_unreadable_not_checked (existing)
- Compound checks: scripts/recap_check.py::_check, with lines A-B = the build's `try:` line through its `except (OSError, ...)` line (the new try block; I2 reads A and B from the build). I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py scripts/recap_check.py _check --lines A-B` and of the same command with `--check 05`. One mutant row per printed key (first cell = the key), each with the fixture it fails, or a column-0 `equivalent: <key> <reason>`. Expected killers by key (I2 confirms against the printed list):
  - `not` drop keys:
    - c0, c1, holidays-list, c3, c6 → `if X:` refuses the shipped table → test_twelve_recaps_none_absent
    - c4 `not` → every holiday inside refuses → twelve
  - cmp keys:
    - c2 `>` → `>=` is killed by covers-one-day. `<`, `<=`, `!=` are killed by twelve. `==` is killed by covers-reversed.
    - c4 `lo <= d` → `<` is killed by twelve (S7). `d <= hi` → `<` is killed by covers-hi-last-holiday. Other ops are killed by twelve.
    - c5 `lo <= date(y, 1, 1)` → `<` is killed by no-2026. `date(y, 12, 31) <= hi` → `<` is killed by no-2028. `d.year == y` → `!=` is killed by no-2027.
    - c7 `in` → `not in` is killed by twelve.
  - c5 BoolOp:
    - opnd drop of `lo <= date(y, 1, 1)` → partial-2026 (C2)
    - opnd drop of `date(y, 12, 31) <= hi` → partial-2028
    - opnd drop of `not any(...)` → twelve
    - `and` swap → twelve (2026 is full, so the `or` is True)
    - `not` drop on `any` → twelve
  - Each NOT LISTED kind with n > 0 gets hand rows or `none: <reason>`. Planned hand row h-range: `range(lo.year, hi.year + 1)` → `range(lo.year, hi.year)` is killed by no-2028. Other Calls and Subscripts are `none: covered by the removal rows M145-1..15 and the unreadable legs` unless I2 finds one with no killer.
- Info rows: none (no probe in this item).
- Guard flags: none (no guard tuple changes).
- Mutant ids, from 03 step 6, each with the killer named there: I3-d, I3-e, a5 (anchored at L171 as in 136, `[h for h in hol if h.month == 11]`), a6, M-lo, M145-1, M145-2, M145-3, M145-4, M145-5, M145-6, M145-7, M145-8, M145-9, M145-10, M145-11, M145-12, M145-13, M145-14, M145-15. Also h-range and one row per conjuncts key (above). No typed total: I2/I3 copy the count from the runner's ROWS line (item 122). No row is planned EQUIVALENT (03 S10, S11). A survivor is a finding.

S-I1 (partial-2026, worked as in 03 S5):
- On the build: covers 2026-12-26..2028-12-31; 19 holidays (2027: 10, 2028: 9). c2: lo < hi. c3: 19 > 0. c4: min 2027-01-01 >= lo, max 2028-12-25 <= hi.
- c5 over range(2026, 2029): 2026 is not full, because `2026-12-26 <= 2026-01-01` is False. 2027 and 2028 are full, with 10 and 9 holidays.
- Early closes: 5 parse, 0 overlap.
- recap_status: start 2026-11-11 < lo, so the result is `RECAP: not checked (holiday table covers 2026-12-26..2028-12-31; add NYSE dates for 2026)`, exit 1.
- With the first operand dropped: 2026 counts (`2026-12-31 <= 2028-12-31`) and has 0 holidays, giving `RECAP: not checked (config/holidays.json invalid (no holiday in 2026))`. A different line, so KILLED.
- M145-10 does not change this leg, because `2026-12-26 < 2026-01-01` is also False. no-2026 still kills M145-10.

Recurring issues checked (item 013), against this file:
- RI-001 (ESCALATED): every new filter has a dated count on the shipped file (03 S6), pinned by C3 and twelve. Every fixture window has its candidate count.
- RI-014 (OPEN): `_git` is unchanged and every new test fakes it.
- RI-017 (OPEN): this file has no HTML comment, and no markdown file is in the diff.
- GUARDED entries also checked:
  - RI-002: no value is defaulted, and every bad shape gives a named exit-1 line.
  - RI-003: the year-end and first/last fixtures are the follow-up, and the precondition asserts make the 2029 extension loud.
  - RI-004/005: S-I1 was worked against the planned code order.
  - RI-006: no typed totals.
  - RI-007: Scope FULL, built through I2-I3.
  - RI-008: no 3.11-only syntax. Extra research 1: no basic-format date in fixtures.
  - RI-009/011: no branch logic.
  - RI-010: Compound checks field filled.
  - RI-012: whole-line asserts only.
  - RI-013: no realtest.
  - RI-015/016: env guard and mutants.py BASE/sha256.
  - RI-018: the known red line is named, not counted as a failure of this build.

## Expected result
- The real run on the recap ref is byte-equal before and after.
- tests/test_recap_check.py: 0 failed. The old ids are unchanged, and the new ids are the ones listed in Files 2.
- The full suite has no new failure.
- Every planned mutant row (I3-d, I3-e, a5, a6, M-lo, M145-1..15, h-range, and every conjuncts key in the try-block window) is KILLED by the fixture named above, with 0 EQUIVALENT.
- The diff touches only scripts/recap_check.py and tests/test_recap_check.py, so the audit self-merge constraint (nothing under ccbot/ or config/) holds.
- Follow-up candidate (not built here; for A1/person): ccbot/bot.py L271 compares early_closes as raw strings. On Python 3.11+, a basic-format date string is accepted by `fromisoformat` but not matched there (Extra research 1b).

Log fields: FIT WITH CHANGES | 2 files planned
