# 04 Build plan - 131
Fit verdict: FIT WITH CHANGES

Fit check. This is tooling only: scripts/probe_guardrails.py `read_junit` and two test files. Nothing touches ccbot/, config/, a broker, an order or a price path, so there is no account-size question for a ~$3k account and no rule the person follows changes (001 slack/tolerance/cap untouched; no rule text to update). Every downstream path exists today (03 rows R-2): mutants.py L385-396 BASE, L451-457 row, `_base_verdict` L220-221, `_row_verdict` L237-238, probe_guardrails `classify` L147-150 and `_baseline` L247-250. scripts/mutants.py is not changed. Conflict check: item 132 is being built now on this branch and changes only tests/test_mutants.py. It changes the module docstring (L3-4) and adds `test_g2_...` after `test_g_...` and `test_d2_...` after `test_d_...` (132/04 Files 1). 131 inserts after `test_b2_...` and edits `test_b2_...`. These are different places, but line numbers have already moved. 03 gives the b2 comment as L170-171, `why` as L172 and the docstring as L165-166. In this checkout they are L171-172, L173 and L166-167 (Read). So every edit below is placed by text, never by line number. 131 is built on top of 132's commit.

Changes from 03 (the reason for WITH CHANGES):
- C1. The check goes directly above the `key = ...` line, not as the first lines of the loop. Behaviour is the same, because nothing between the two places returns or reads the attributes. This makes the check, the raise and the key line one contiguous block, so the old reader can be restored as one mutant (n0, C2).
- C2. New mutant n0 (old reader restored). With 03's step 1 the key becomes `tc.attrib[...]`, so 03's n1 (`if False:`) no longer reproduces the R2-a behaviour. It crashes with KeyError on a nameless element (Extra research 2). n1 stays, but "a mutant that drops the check is killed by a named test" (Done) is shown on the real old code by n0.
- C3. Lister rows (template, item 125): `python3 scripts/conjuncts.py` keys for the new `if` line. Three keys have no 03 row (or swap, not drop, cmp is-not), so rows n6, n7, n8 are added. n2 and n3 are the two `opnd` keys.
- C4. No typed row total. 03 step 6 says `ROWS 7`, but the rows are now n0-n8, u3 and p7. I2 copies the ROWS line as printed (item 122).
- C5. The b3r expected pattern is code, not markdown. 03 shows `\|` because it sits in a table cell. In the test it is `re.escape("k1 ERROR (no junit result) | counts n/a | ENV True ") + P`.

## Extra research (with sources)
1. **Refusing a missing `classname` attribute matches the wider JUnit format; refusing an empty one would not.** The Apache Ant JUnit schema (windyroad JUnit-Schema, the common reference schema for CI JUnit readers) declares, inside `testcase`, `<xs:attribute name="name" type="xs:token" use="required">` ("Name of the test method") and `<xs:attribute name="classname" type="xs:token" use="required">` ("Full class name for the class the test method is in.") [https://github.com/windyroad/JUnit-Schema/blob/master/JUnit.xsd]. pytest's own junit-10.xsd makes `classname` optional (03 S-1), but pytest writes it on every report through `record_testreport` (03 S-2). An element with no attributes therefore fails both schemas' `name` rule. `xs:token` allows the empty string, so `classname=""` is still valid under Ant's schema. This supports 03's exact rule: refuse a missing `name`, an empty `name` or a missing `classname`, and read `classname=""` as is. Context only: pytest #632 empty-classname report [https://www.python.org/pipermail/pytest-commit/2014-November/006961.html], also cited by 03. An attempt to read the 9.0.2 Debian copy of junitxml.py, to bring the source closer to the installed 9.1.1 (03 Open Q4) [https://sources.debian.org/data/main/p/pytest/9.0.2-2/src/_pytest/junitxml.py], returned only a JavaScript challenge page, as did the Debian junit-10.xsd [https://sources.debian.org/src/pytest/9.0.2-2/testing/example_scripts/junit-10.xsd]. So 9.1.1 identity stays measured-only, by map step 7 (raw junit in 05). One search lead, pytest issue #8035 [https://github.com/pytest-dev/pytest/issues/8035], turned out to be about `file` paths under `-c`, not empty classnames, and is not used.
2. **Edge case R3 missed: 03's n1 is no longer the old reader.** After step 1, `key = (tc.attrib["classname"], tc.attrib["name"])` has no default. Under n1 (`if False:`) a nameless element raises KeyError. read_junit does not catch it, and neither do mutants.py L387-390/L453-456 or classify (they catch only JunitError). The 7 ids 03 derives for n1 still fail, but they fail by crash (KeyError), not on the R2-a assertion. So it is n0 (C2) that shows the fixtures catch the regression the request names: back to `('', '')` "passed", BASE exit 0, SURVIVED. Derived under n0, measured wins: the 4 refuse params fail (no raise), b2[exit] gets the old `exit 1, 0 failed, 2 passed, ...` string, b3 gets `BASE exit 0 | 2 ids ...` with a SURVIVED row, and b3r gets `k1 IDS CHANGED (-6 +1)` instead of `ERROR (no junit result)`. That is 7 failed ids.
3. **Lister keys for the new line, derived from scripts/conjuncts.py rules c1-c7 and f (L18-28, L45-47, L86-88, L197-227), not run.** Let d = (line of the built `if` minus the `def read_junit` line). The `if` test is a BoolOp, so it gets no `test` key (c7). Expected keys, in sort order (BoolOp first: same start, longer end; then rank opnd < not, opnd < cmp):
   - `read_junit/or@+d.1:swap`, row n6
   - `read_junit/opnd@+d.1:drop` (drop `not tc.get("name")`), row n2
   - `read_junit/not@+d.1:drop`, row n7
   - `read_junit/opnd@+d.2:drop` (drop `tc.get("classname") is None`), row n3
   - `read_junit/cmp@+d.1:is-not`, row n8
   - `NOT LISTED other-call 2` (the two `tc.get` calls), with subscript, binop, augassign and int-constant all 0.

   The printed keys win. A key that differs from this list is an I1 derivation miss: it gets its own row and goes in 05, not back to R3.

## Files to create/change
1. **scripts/probe_guardrails.py**
   - `JunitError` docstring: "The junit file is missing, cannot be parsed, or holds a `<testcase>` that names no test (no or empty `name`, no `classname` attribute; item 131)."
   - `read_junit` docstring: add "`classname=\"\"` is read as is (pytest writes it for a whole-file report)."
   - Inside `for tc in root.iter("testcase"):`, after the `status = ...` statement and directly above the key line (C1), add:
     ```
             # item 131 (RI-016 R2-a): an element that names no test is never a passed id
             if not tc.get("name") or tc.get("classname") is None:
                 raise JunitError(f"<testcase> names no test: {dict(tc.attrib)}")
             key = (tc.attrib["classname"], tc.attrib["name"])
     ```
     This replaces `key = (tc.get("classname", ""), tc.get("name", ""))`, so no default is left (RI-002). Nothing else in the file changes.
2. **tests/test_probe_guardrails.py**: two new tests directly after `test_classify_missing_or_bad_junit`, exactly as in 03 step 2.
   - (a) `test_read_junit_refuses_testcase_naming_no_test`, parametrized with ids `no-attrs`, `no-classname`, `no-name`, `empty-name`. Each body is the named `tests.test_mod`/`test_f` element followed by one bad element (the four bad elements as in 03). Asserts: `pytest.raises(pg.JunitError)` around `pg.read_junit(p)`, and `pg.classify(0, p, "tests/test_mod.py::test_f", None) == ("ERROR (no junit result)", None)`.
   - (b) `test_read_junit_reads_empty_classname`: the named element plus `<testcase classname="" name="tests.test_x"><skipped message="collection skipped"/></testcase>`. Asserts the exact dict `{("tests.test_mod", "test_f"): "passed", ("", "tests.test_x"): "skipped"}` and `pg.junit_key("tests/test_x.py") == ("", "tests.test_x")`.
3. **tests/test_mutants.py** (on top of 132's commit):
   - New `test_b3_base_exit_0_aborted_stops` and `test_b3r_row_exit_0_aborted_is_error` (`@NO_GIT`), directly after `test_b2_base_exit_1_with_0_failed_stops`, as 03 step 3, with C5 for the b3r pattern.
     - b3: `_expect(lines, _head(root, ("pkg/mod.py", "tests/test_exit.py")) + [re.escape("SELECT tests/test_exit.py"), f"ENV True {P}", re.escape("BASE ERROR (no junit result)")])`, then `code == 2` and no line starting `BASE exit 0`.
     - b3r: `_expect(lines, _head(root) + [SELECT] + _base(root) + [re.escape("k1 ERROR (no junit result) | counts n/a | ENV True ") + P, RESTORED, "ROWS 1"])`, then `code == 1`.
     - Docstrings as in 03.
   - In `test_b2_base_exit_1_with_0_failed_stops`, edits found by text, not line (03 step 4):
     - In the `shape == "exit"` branch, `why` becomes `"no junit result"`.
     - The two-line comment starting `# Measured (pytest 9.1.1): the junit holds test_ok` becomes 03's new comment text.
     - The docstring clause "(pytest.exit with returncode=1, which also stops the pass early; or a sessionfinish hook)" is kept for [hook], and "[exit] stops at the nameless testcase, item 131" is added.

     EXIT_TEST and EXIT_HOOK are unchanged. b3 builds its file with `EXIT_TEST.replace("returncode=1", "returncode=0")` (anchor count 1).
4. scripts/mutants.py: **not changed**.

## Tests and checks
RULES BRANCH: this checkout is a rules branch. To see the rule files it and its unmerged base change, I2 runs `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` (never switching to origin/main, item 113). No check depends on another branch adding something, so no `--added` count is needed. 132 is on this branch itself: I2 confirms 132's commit is HEAD's ancestor (`git log --oneline -3`) before editing.

I2, in order. Every pytest, mutants and probe run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and I2 pastes the env-check `True <pyc dir>` line (RI-015).
1. Before editing, at the parent sha (132's build): run `python3 -m pytest -q`. Record failing ids by name, if any.
2. After the edits, unmutated (03 step 5): `python3 -m pytest -q tests/test_probe_guardrails.py tests/test_mutants.py -k "naming_no_test or empty_classname or test_b3 or test_b2_base"`. Derived: `9 passed` (03 S8); the printed line wins. Then run both files whole: no failure; counts as printed.
3. Commit the three files together with 05 (MB_AGENT sentence). At that sha, run `python3 scripts/mutants.py --ref <sha> --rows <scratch>/rows.json --paths tests/test_probe_guardrails.py tests/test_mutants.py --scratch <scratch>/runs`. Paste the whole output in one fence. Put `Mutant base: <n> ids at <sha12>`, copied from the fenced `BASE exit 0` line, directly above `Mutant rows:` (`MUTANT_BASE_FROM = 131`: this is the first item it applies to). Row anchors, each count 1 at the build (Grep):
   - Rows on scripts/probe_guardrails.py. Anchor A = `if not tc.get("name") or tc.get("classname") is None:`
     - n0: anchor = the three lines from `        if not tc.get("name")` through `        key = (tc.attrib["classname"], tc.attrib["name"])`, copied byte for byte from the built file with `\n` joins. Replacement = `        key = (tc.get("classname", ""), tc.get("name", ""))`. This is the old reader (C2).
     - n1: A becomes `if False:`
     - n2: A becomes `if tc.get("classname") is None:`
     - n3: A becomes `if not tc.get("name"):`
     - n4: A becomes `if not tc.get("name") or not tc.get("classname"):`
     - n5: A becomes `if tc.get("name") is None or tc.get("classname") is None:`
     - n6: A becomes `if not tc.get("name") and tc.get("classname") is None:`
     - n7: A becomes `if tc.get("name") or tc.get("classname") is None:`
     - n8: A becomes `if not tc.get("name") or tc.get("classname") is not None:`
   - Rows on scripts/mutants.py. Anchor = `if rc != 0 or n["failed"] != 0 or n["error"] != 0:` (L223)
     - u3: becomes `if n["failed"] != 0 or n["error"] != 0:`
     - p7: becomes `if rc > 1 or n["failed"] != 0 or n["error"] != 0:`

   Every row must be KILLED and the run must exit 0. Expected failed ids are derived, not run; the measured lines win, and a different set is explained in 05:
   - n0: 7 (4 refuse params, b2[exit], b3, b3r)
   - n1: 7, by crash (KeyError)
   - n2: 2 (no-name, empty-name)
   - n3: 1 (no-classname)
   - n4: 1 (empty_classname)
   - n5: 1 (empty-name)
   - n6: 3 (no-classname and no-name by KeyError, empty-name by no raise)
   - n7 and n8: many (every named element refused). These include at least empty_classname, b3r and b2[hook], plus most runner and probe tests.
   - u3, p7: 1 each (b2[hook])
4. Lister (item 125), after the build, with L = the built `if` line (Grep -n): `python3 scripts/conjuncts.py scripts/probe_guardrails.py read_junit --lines L-L`. Paste it whole and fenced. Then run the same command with `--check work/131/05-build-report.md`, which must exit 0. The 05 mutant table gives each key its own row: key in the first cell, then the runner id and the fixture it fails.
5. 03 step 7: measure the R2-a shape on 9.1.1 in a scratch dir outside the repo. Paste the raw junit and the exit line. Also paste the information line for `pytest.exit("stop")` with no returncode (01 Open Q3).
6. 03 step 8:
   - Run the whole suite to `--junit-xml=<scratch>/all.xml`, then run the `READ <n>` one-liner. It must print `READ <n>` with no JunitError.
   - Run `python3 scripts/probe_guardrails.py --ref <build sha>`: every probe must HOLD, exit 0.
   - Suite failures must equal step 1's set.
   - Then run `python3 scripts/check_pipeline.py`: no `UNTRACKED CHANGE` for this item's commit.
7. 05 names 03 step 9's follow-up (BASE ids vs a `--collect-only -q` list for setup, teardown and hook aborts) as a suggested request. RI-016 stays OPEN for that class.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: refuse a missing/empty `name` or a missing `classname`; raise JunitError; key without default; docstrings | Files 1 (placement moved directly above the key line, C1) |
| Step 1: `classname=""` read as is | Files 1 docstring; Files 2(b) known pass; mutant n4 |
| Step 2(a): 4 refuse params with classify tuple | Files 2(a); kills n0-n3, n5, n6 |
| Step 2(b): empty-classname known pass + junit_key | Files 2(b); kills n4, n7, n8 |
| Step 3(a): b3 exit-0 BASE fixture, exit 2 | Files 3 (b3); kills n0, n1 |
| Step 3(b): b3r row exit-0 fixture, exit 1 | Files 3 (b3r), pattern per C5; kills n0, n1, n7, n8 |
| Step 4: b2[exit] string, comment, docstring | Files 3 (edits found by text, line numbers shifted by 132) |
| Step 5: unmutated -k run, 9 passed | Tests 2 |
| Step 6: mutant run n1-n5, u3, p7 at the build+05 commit, Mutant base line | Tests 3, extended with n0 (C2) and n6-n8 (C3); "ROWS 7" DROPPED: typed total (item 122), ROWS copied as printed (C4) |
| Step 7: raw 9.1.1 junit + no-returncode info line | Tests 5 |
| Step 8: repo-wide READ check, probes all HOLD, suite vs parent | Tests 6 |
| Step 9: follow-up for non-call-phase aborts | Tests 7 |
| Missing inputs table (7 rows) | Guardrail tests, Missing inputs |
| Self-check S1-S9, C1-C10 | Tests 2-3 expectations; C10 by Files 3 b2 edits |
| Corrections (BAM-21612 x2, FOR 3 synthesis, language-line count) | DROPPED: research text only, nothing in the map rests on them |

## Guardrail tests
- Feasibility: read rule "a `<testcase>` is read only if it has a non-empty `name` and a `classname` attribute". 03 step 1 gives the dated counts: measured 2026-11-30 (124/06 L653), 1 of 2 elements pass; 4 of 4 repo fixture elements pass; probes 10 of 10. The pass side is pinned by `test_read_junit_reads_empty_classname` and the named first element in every refuse body. The refuse side is pinned by the 4 params, b3 and b3r. Repo-wide 0 refusals is measured in Tests 6 (`READ <n>`).
- Missing inputs:
  - `name` attribute absent → params `no-attrs`, `no-name`; `name=""` → `empty-name`
  - `classname` absent → `no-classname`; `classname=""` present → `test_read_junit_reads_empty_classname` (read, never defaulted)
  - junit file absent or unparseable → existing `test_classify_missing_or_bad_junit` (unchanged)
  - git absent → b3/b3r/b2 skip (`NO_GIT`). A skip is not a kill, and I2 reports it as not done.
  - pytest 9.1.1 shape → Tests 5 raw junit
- Compound checks: scripts/probe_guardrails.py::read_junit lines L-L (the built `if` line). I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py scripts/probe_guardrails.py read_junit --lines L-L` and of the same command with `--check work/131/05-build-report.md`. One mutant row per printed key, first cell = the key (expected keys and rows in Extra research 3: or swap n6, opnd.1 n2, not n7, opnd.2 n3, cmp is-not n8), each with the fixture it fails (assert or crash). NOT LISTED other-call (expected 2, the two `tc.get` calls) gets hand rows n4 (classname falsy instead of None) and n5 (name None instead of falsy). Any other NOT LISTED kind with n > 0 gets hand rows or "none: <reason>".
- Info rows: Tests 5, the `pytest.exit("stop")` exit code, supports 01 Open Q3 text only, never a gate. Tests 5 raw junit supports the b2/b3 comment text "nameless `<testcase time=...>`". If the measured junit differs, it is a Deviation that sends 03 back to R3 (item 119).
- Guard flags: none. 131 adds no flag tuple.
- Mutant ids: n0, n1, n2, n3, n4, n5, n6, n7, n8, u3, p7

## Expected result
- read_junit refuses a nameless or classname-less `<testcase>` with JunitError. For the R2-a shape, BASE prints `BASE ERROR (no junit result)` (exit 2) and a row prints `ERROR (no junit result)` (exit 1). `classname=""` is still read.
- probe_guardrails: every probe HOLDS. The whole repo suite's junit reads with 0 refusals.
- Every mutant row is KILLED. n0 (old reader) and n1 (check dropped) are each killed by named tests (Done).
- conjuncts `--check` exits 0.
- RI-016 stays OPEN for setup, teardown and hook aborts (follow-up).

Recurring issues checked (open or ESCALATED):
- RI-001 (ESCALATED): the read rule has dated counts (03 step 1), a pinned known pass and a repo-wide measured count (Tests 6). No "always".
- RI-014 (OPEN): no clone-depth dependence; b3/b3r build their own fixture repo.
- RI-016 (OPEN): this item. Shared runner at the build+05 commit, `Mutant base:` line, kills need ids passing in BASE, abort follow-up kept open.
- RI-017 (OPEN): this file has no HTML comment.
- Also GUARDED entries that touch this item:
  - RI-002: the default `""` key is removed; unknown is refused.
  - RI-006 / item 122: no typed totals.
  - RI-007: built and committed with 05.
  - RI-010 / item 125: the lister is run with `--check`.
  - RI-012: attribute presence, no substring test.
  - RI-015: env line on every run.

Log fields: FIT WITH CHANGES | 3 files planned
