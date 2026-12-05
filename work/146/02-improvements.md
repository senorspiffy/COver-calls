# 02 Improvements - 146

Type BUG, Scope FULL. R2 has no shell. Repo facts come from files I read in this checkout (branch daily-fixes/2026-12-05) and are cited as path:line. I ran no test, mutant or git command. "R2 trace (not run)" marks a result worked out by hand from the code as read. Quotes marked "(WebFetch)" came back through WebFetch's page reader, not raw HTML, so R3 should fetch again any quote it relies on.

Languages: full search. This is a BUG item, but the fix depends on outside facts about pytest that 01 left UNVERIFIED (01 findings 14 and 15: what `--deselect` does with an id that matches nothing, and how it matches). The fix will also write that behaviour into code and test comments. By the R2 rule, the N/A exception does not apply (same call as 131 and 137). Non-English sources on this narrow topic are thin. Every non-English row below is a translated pytest doc or tutorial, or a general note on quarantined tests. The technical facts rest on the English pytest source.

## What past logs say
- logs/recurring-issues.md RI-018 (L194-199): this item, 1 occurrence. "`_baseline` refuses every probe on a test file whose unmutated run has any failure". Guardrail: none yet -> 146.
- logs/audit/2026-12-05.md L26, L48: the full suite on main cf59d3b gives `1 failed, 1663 passed, 1 skipped`, and the one failure is `test_repo_pipeline_has_no_skipped_items`. The probe run gives `5 hold ... 5 error`. A1 confirmed that "the baseline test fails alone on main", so the cause does not come from the overlapping run. L2: the clone "is-shallow true at start", then unshallowed. That matters because the live test skips itself on a shallow clone (tests/test_pipeline_check.py L234-237), and a skipped test does not make a dirty baseline (scripts/probe_guardrails.py L257 counts only failed/error). On a shallow clone the 5 probes would have run.
- RI-016 (L177-183), near miss 2026-11-29 | 122 | work/122/05 r2: "aborted pass marked e1-e3 KILLED by the failing repo pipeline test". **This is the second time this same live-repo test has polluted a mutation run.** The first time it was a false KILL in a mutant runner (RI-016 shape). This time it is a blanket ERROR in the probe runner (RI-018 shape). Both runners share the hazard, but 146 fixes only the probe runner (AGAINST 2).
- RI-016's guardrail (124, scripts/mutants.py) requires a BASE row that exits 0, and "a kill counts only on an id that passed in BASE" (L179-181). `_baseline` follows the same principle (01 finding 9). Option (a) keeps it on every id that still runs. Option (b) gives it up.
- RI-012 (L149-152) and RI-007 (L95, L47-49 of check_pipeline per 01 finding 8): a person-only marker such as `(person, <date>)` is "a format check, not proof of who wrote it". This counts against option (c). It also applies to (a) if the exclusion list can grow without review (AGAINST 3).
- RI-001 / RI-010 / 137 (work/137/02-improvements.md L28): "A per-site list is the RI-001/RI-010 'hand list' pattern". An exclusion list is a hand list, so it needs a pin (FOR 2, AGAINST 3).
- RI-015 (L170-175): probe children already set PYTHONDONTWRITEBYTECODE=1 (scripts/probe_guardrails.py L167-170). Adding `--deselect` args does not change `_child_env`.
- scripts/probe_guardrails.py L168 strips PYTEST_ADDOPTS from the child env, so a deselect must go on the command line in `run_pytest` (L175-176), not through the environment.
- Language rotation: the last full-search R2 cycle is 139 (logs/research/2026-11-30.md L27: French, Portuguese, Italian). No R2 line exists for 2026-12-01 to 12-04 (no research log files for those days). Picked: **Turkish, German, Korean**. Turkish has not been used since 126 (2026-11-29). German and Korean were last used by 137, before 139.

## 3 ways FOR
1. **Option (a), with the uncertain pytest behaviour now settled from source: `--deselect` is a node-id *prefix* filter applied at collection, and it is silent when nothing matches.**
   - pytest 9.0.x source (docs.pytest.org/en/9.0.x/_modules/_pytest/main.html, WebFetch):
     - help text "Deselect item (via node id prefix) during collection (multi-allowed)";
     - `if colitem.nodeid.startswith(deselect_prefixes): deselected.append(colitem)`;
     - `items[:] = remaining` only `if deselected:`.
   - So 01 finding 15 is now VERIFIED from source: an unmatched id changes nothing and raises no error.
   - 01 finding 14 follows by inference: a deselected item is removed from `items` before the run loop, so no `<testcase>` is written for it (inference from source, not measured on 9.1.1; I2 should show it in 05).
   - The fix keeps both rules in the request unchanged. Both checks stay as they are and see one id fewer:
     - target-at-baseline (scripts/probe_guardrails.py L307-312: `target not found` / `target <status>` -> ERROR);
     - whole-file clean baseline (L256-259).
   - Pass the same deselect to the mutant run (L318). The live test then also stops running the *mutated* check_pipeline.py on the real repo (01 finding 5), so the baseline and mutant id sets are the same, which is the RI-016 rule.
   - Use `--deselect`, not `-k`. `-k` is a case-insensitive substring match over keywords (01 finding 12). German, Korean, Turkish and Spanish tutorials all describe it as "every test whose name contains" the string (table below).
2. **Pin the exclusion so it is exact, named and hard to grow quietly.**
   - (i) Make it a module constant, for example `BASELINE_EXCLUDE = {"tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items": "<reason, RI-018, 146>"}`.
   - (ii) Apply an entry only when its file part equals the probe's `test_file`.
   - (iii) Print each excluded id and its reason on that file's `baseline` line (L261). The request's "names each skipped baseline test" (request L19) is then met in the output, not only in code.
   - (iv) Add a test that the constant **equals** the expected one-entry dict. Adding an id then needs a visible test change in review (against the RI-012/RI-007 "format is not proof" weakness).
   - (v) Add an existence-and-prefix guard in `test_shipped_probes_well_formed` style (tests/test_probe_guardrails.py L289-291 per 01 finding 16). The test file must hold exactly one `def <name>(`, and no other `def <name><word char>`. Because of FOR 1's prefix semantics, a future `test_repo_pipeline_has_no_skipped_items_on_branch` would otherwise be deselected silently. The guard turns that into a failing test.
   - Fixture tests the request asks for (R2 trace, not run):
     - a scratch test file with `test_ok` (target, passes), `test_live` (fails, excluded) and `test_bad` (fails, not excluded) -> ERROR naming `1 failed` (test_bad only);
     - without `test_bad` -> the probe runs and HOLDS when the mutant fails `test_ok`;
     - the target itself listed in the exclusion -> `ERROR (baseline: target not found)` (fails closed, 01 finding 16).
   - Existing fixtures `f` and `s3` (01 finding 10) keep their ERROR. Their failing tests are not in the list.
3. **Unlike a usual test quarantine, this does not lose the signal, because the test still runs everywhere else.**
   - The quarantine literature names two main costs.
     - Forgetting: "This isn't enough to rescue a quarantined test from oblivion" (dev.to/mlapierre, WebFetch).
     - No data: "Because disabled tests are skipped in CI, Datadog has no signal about whether they are still flaky" (docs.datadoghq.com/ko, English text, WebFetch).
   - Here the test is removed only from the 5 probe runs. The full suite (A1 daily, I2/I3 per item) and `check_pipeline.py` still run it and still show `I3 FAIL: 122` / `LOOP LIMIT: 122` (logs/audit/2026-12-05.md L26, L32). Nothing that watches main's pipeline state goes blind.
   - What the probe loses is nothing it can use. The live test is a state check, not a detector for any of the 5 probes' mutations (01 finding 4: none targets it), and `classify` already ignores extra failures under mutation (L159-163).
   - It also covers the second environment input, the shared `refs/stash` (01 finding 6; L238-245). A stash entry in the person's checkout can no longer blind the probes.

## 3 ways AGAINST
1. **Prefix match and silent no-op make the exclusion fail in two quiet ways if it is not guarded.**
   - Too wide. A new test whose name starts with the excluded name, or a parametrized `[...]` form, is also dropped, with no message (FOR 1 source: `nodeid.startswith`). The probe could then HOLD while a real new test in that family never ran. The verdict comes from the target alone, so this is a lost test, not a false HOLD.
   - Too narrow. If the node id string differs from what pytest builds, the deselect matches nothing and pytest says nothing. Causes include a renamed test, a moved file, or `test_file` passed as an absolute path or with `./`. The live test then runs again, and the 5 probes go back to ERROR. That fails closed, but the output would still print "excluded: <id>" as if it had worked.
   - Mitigations:
     - FOR 2 (v) source guard;
     - build the id from the same `test_file` string passed to `run_pytest` (L176), with no path rewriting;
     - optionally, after the baseline, assert that the excluded key is absent from the junit (L253). This only shows the id did not run, not that it matched. The source guard covers the match.
   - pytest internals may change. The behaviour is from 9.0.x source, and 9.1.1 identity is UNVERIFIED, so 05 should show one measured run.
2. **It fixes one id in one runner. The same hazard stays in scripts/mutants.py and in any other live-state test.**
   - RI-016's 122 near miss shows that the mutant runner has already been hit by this test (What past logs say).
   - mutants.py refuses a BASE row that does not exit 0 (RI-016 guardrail). Inference, UNVERIFIED (I did not read mutants.py for this item): while 122 stays parked, any future item whose mutant run includes the whole of tests/test_pipeline_check.py gets `BASE ERROR`. It avoids that only if it selects a `-k` subset, as 130 and 137 did.
   - Other tests in the file read REPO's git state, for example `test_no_tracked_pycache` (L267-270). 01's open question (only L1-519 read) is still open: there may be more live-state tests that fail on main's content.
   - So the RI-018 root cause ("one live-repo test ... blinds") is closed only for the one known id in probe_guardrails. A1 should not mark RI-018 GUARDED on the strength of a single-id list. Consider one shared constant importable by both runners, or at least a note in 05 that mutants.py is exposed. This is a follow-up, not 146 scope.
3. **A list that turns ERROR into HOLD is a bypass path, and "10 hold" can be misread as "main is green".**
   - Any agent can add a failing test's id to the list, and its probes run again. A target cannot be excluded (that fails closed), but an unrelated red test can be hidden from the probe baseline. That is option (b)'s weakness reached by a longer route.
   - Quarantine sources warn: "if you have to ignore some of the failed tests sooner or later you're going to ignore one that you should have paid attention to" (dev.to/mlapierre, WebFetch).
   - The entry also outlives its reason. When 122 is un-parked or fixed, nothing removes the exclusion. A German tutorial notes the related xfail trap: such a test "wird zwar ausgeführt, zählt aber nicht zu den fehlgeschlagenen oder bestandenen Tests" (guru99 de).
   - Mitigations:
     - FOR 2 (iv) equality pin, so every addition is a reviewed test change;
     - the reason string names RI-018/146;
     - A1's daily report keeps the full-suite line next to the probe TOTAL, so a reader sees `1 failed` on main beside `10 hold` (logs/audit/2026-12-05.md already does both, L26 and L48).
   - The `recorded` markers (L221-234) compare failed counts. A probe whose mutant run used to fail the live test as well will now count 1 fewer. If "(live differs)" appears or disappears on one of the 5 probes, that comes from the deselect, not from a regression. It is information only (item 082).

## Findings by language
Random languages this cycle: Turkish, German, Korean (139, the last full-search R2 cycle, used French, Portuguese, Italian).

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| English | FOR 1 / AGAINST 1: `--deselect` is a node-id prefix filter at collection; with no match, nothing happens (01 finding 15 now verified from source) | https://docs.pytest.org/en/9.0.x/_modules/_pytest/main.html | "Deselect item (via node id prefix) during collection (multi-allowed)" / "if colitem.nodeid.startswith(deselect_prefixes):" / "if deselected: config.hook.pytest_deselected(items=deselected); items[:] = remaining" (WebFetch, source code) | (English original) |
| English | FOR 3 / AGAINST 3: quarantined tests get forgotten, and ignoring some failures leads to ignoring one that mattered | https://dev.to/mlapierre/pros-and-cons-of-quarantined-tests-2emj | "This isn't enough to rescue a quarantined test from oblivion." / "if you have to ignore some of the failed tests sooner or later you're going to ignore one that you should have paid attention to." (WebFetch) | (English original) |
| Mandarin Chinese | FOR 1: deselect is per test and may repeat. Hole: the translation, like the English doc, does not say the match is a prefix or that an unmatched id is silent | https://hellowac.github.io/pytest-zh-cn/example/pythoncollection.html | "测试在收集期间可以通过传递 `--deselect=item` 选项单独取消选择。" / "`pytest` 允许多个 `--deselect` 选项。" (WebFetch) | "Tests can be individually deselected during collection by passing the `--deselect=item` option." / "`pytest` allows multiple `--deselect` options." |
| Spanish | FOR 1 (why not `-k`): `-k` runs every test whose name contains the string | https://www.guru99.com/es/pytest-tutorial.html | "Aquí, para ejecutar todas las pruebas que tengan method1 en su nombre, tenemos que ejecutar el siguiente comando." (WebFetch) | "Here, to run all the tests that have method1 in their name, we have to run the following command." |
| Japanese | FOR 1: same doc text. Hole: "individually" suggests an exact id, but the source is a prefix match (AGAINST 1) | https://pytest-ja.readthedocs.io/latest/example/pythoncollection.html | "`--deselect=item` オプションを渡すことで、個別にテストを除外できます。" / "複数の `--deselect` オプションも使用可能です。" (WebFetch) | "By passing the `--deselect=item` option, you can exclude tests individually." / "Multiple `--deselect` options can also be used." |
| Turkish (random) | FOR 1 (why not `-k`): substring match on names | https://www.guru99.com/tr/pytest-tutorial.html | "Burada, adında "method1" geçen tüm testleri çalıştırmak için aşağıdaki komutu çalıştırmamız gerekiyor." (WebFetch) | "Here, to run all tests that have "method1" in their name, we need to run the following command." |
| German (random) | AGAINST 3 hole: the xfail alternative runs the test but counts it as neither failed nor passed, so it would hide the state from the full suite too, not just the probe. Also `-k` is a substring match (FOR 1) | https://www.guru99.com/de/pytest-tutorial.html | "Der mit xfail abgebrochene Test wird zwar ausgeführt, zählt aber nicht zu den fehlgeschlagenen oder bestandenen Tests." / "Um hier alle Tests auszuführen, die „method1" im Namen enthalten, müssen wir den folgenden Befehl ausführen." (WebFetch) | "The test aborted with xfail is run, but it counts neither among the failed nor the passed tests." / "To run all tests here that contain "method1" in their name, we have to run the following command." |
| Korean (random) | FOR 1 (`-k` substring); hole as in German for xfail. FOR 3: a disabled test gives no signal (Datadog's ko page, whose text is English) | https://www.guru99.com/ko/pytest-tutorial.html ; https://docs.datadoghq.com/ko/tests/flaky_management/ | "여기서, 이름에 method1이 포함된 모든 테스트를 실행하려면 아래 명령어를 실행해야 합니다." / "실패 처리된 테스트는 실행되지만, 실패 또는 통과 테스트 수에 포함되지 않습니다." / "Because disabled tests are skipped in CI, Datadog has no signal about whether they are still flaky." (WebFetch) | "Here, to run all tests whose name contains method1, you must run the command below." / "A test marked as failing is run, but it is not included in the count of failed or passed tests." / (English original on a Korean-locale page) |

Sources tried and not used:
- Spanish search on "pruebas en cuarentena": returned only COVID-19 pages.
- hackernoon.com/lang/de "four horsemen of flaky tests": no passage on quarantine or deselect. Its only related line is about retries ("kann ... zu einer Anhäufung unzuverlässiger Tests führen"), which is not this item's mechanism.
- pytest-docs-ru markers page: Russian is not picked this cycle. It confirms `-k` substring matching, "без учета регистра" (case-insensitive).
- No non-English source discussed prefix semantics or the silent no-op. Those rest on the pytest source alone.

## Holes to watch out for (summary)
1. **Prefix, not exact.**
   - `--deselect` drops every node id that starts with the string (pytest source).
   - Guard with a source check: exactly one `def <name>(` and no other `def <name><word char>` in the test file (FOR 2 v, AGAINST 1).
2. **Silent no-op.**
   - An id that matches nothing is ignored without error.
   - Build the id from the same `test_file` string given to `run_pytest`, with no path rewriting.
   - Pin the shipped id's existence in a test.
   - I2 measures one baseline run and shows in 05 that the deselected id has no `<testcase>` in the junit (01 finding 14 is still an inference).
3. **Same deselect on both runs.**
   - Pass the deselect to `_baseline` and to the mutant `run_pytest` (L245, L318). Otherwise the live test runs the mutated check_pipeline.py on the real repo in the mutant run only, and the id sets differ (RI-016).
   - Put it on the command line. PYTEST_ADDOPTS is stripped (L168).
4. **Keep both request rules.**
   - Target-at-baseline (L307-312) and whole-file clean (L256-259) stay as they are.
   - An excluded target gives `target not found` (fail closed). Pin it with a fixture.
5. **Pin the list.**
   - The constant must equal a one-entry dict, with a reason naming RI-018/146 (FOR 2 iv, AGAINST 3).
   - Print the excluded id(s) on the baseline line.
6. **Do not use `-k`.** It is a case-insensitive substring match over keywords (01 finding 12; es/tr/de/ko tutorials).
7. **Do not use xfail or skip in the test file itself.** That hides 122's state from the full suite and from A1, not just from the probe (German/Korean rows). That is option (c)'s territory and the person's call.
8. **mutants.py is still exposed** while 122 is parked (RI-016 122 near miss; inference, UNVERIFIED).
   - Note it in 05.
   - Do not mark RI-018 GUARDED on a single-id fix without A1 deciding whether the shared hazard needs its own item.
9. **`recorded` markers** for the 5 probes may flip to or from "(live differs)" because 1 fewer test can fail. This is information only (item 082), not a regression.
10. **Shallow clone.** The live test skips itself there (L234-237), so a probe run on a shallow clone never showed RI-018. The Done-line run must be on a full clone, as A1's was (logs/audit/2026-12-05.md L2).

Log fields: 3 for / 3 against | languages: English, Mandarin Chinese, Spanish, Japanese, Turkish, German, Korean
