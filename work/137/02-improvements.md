# 02 Improvements - 137

Type EFFICIENCY, Scope FULL. R2 has no shell (tools: Read, Write, Glob, Grep, WebSearch, WebFetch). Repo facts come from files I read in this checkout and are cited as path:line. R2 ran no test, mutant or git command. "R2 trace (not run)" means a result worked out by hand from the code as read. Quotes marked "(WebFetch)" came back through WebFetch's page reader, not raw HTML, so R3 should fetch again any quote it relies on.

Full language search. Part (a) is pure test arithmetic and would qualify for N/A on its own. Part (b) is different: the fix rests on, and will write into a test comment, outside facts about CPython: that PYTHONDONTWRITEBYTECODE is inherited by a child, that it equals `-B`, and that `-I`/`-E` ignore it. 126 made the same call for outside library facts (work/126/02-improvements.md L5). So the N/A exception does not apply.

## What past logs say
- logs/audit/2026-11-30-130.md L53, L59, L70, L81-L84: source of (a). `x-log-count-all-agents` survives 130's 39-id loop subset. A1's direct probe gave "3 I2 + 2 I3 lines: `_loop_refusal("I3")` is None (I3 round 3). 3 I2 + 3 I3: refused as I3 round 4". That probe called the function directly. It was not a `--log` subprocess, and it is not in the test file (01 F6).
- logs/audit/2026-11-30-126.md L168-L169, L189-L191: source of (b). "With `-B` on the parent, the suite still left `scripts/__pycache__/check_pipeline.cpython-313.pyc` in `wt` ... child processes do not inherit `-B`." A1's suggested text says "the tests that spawn check_pipeline". R1 F13-F16 argue that the writer is a child that imports check_pipeline, not one that runs it as a script. I add a third importer R1 missed (AGAINST 1).
- logs/recurring-issues.md RI-015 (L162-L167): "`-B` / PYTHONDONTWRITEBYTECODE only stop writing .pyc; Python still reads an existing one". (b) is a near miss, not counted (request L16). It prevents new writes and does nothing about a stale pyc that is already there (01 F19).
- RI-016 (L169-L174): any mutant rerun for the Done line needs a BASE row that exits 0 and has the same ids. After (a) the subset is 40 ids, not 39 (01 Numbers).
- RI-007 (L86-L99): (a) is a self-contained-test gap for 130, with no occurrence (request L16).
- Precedent already in the repo for (b): scripts/probe_guardrails.py `_child_env` L162-L165 and scripts/mutants.py `_child_env` L136-L140 both copy os.environ and set PYTHONDONTWRITEBYTECODE=1. mutants.py also checks that its child really has it, with `[sys.executable, "-c", "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"]` (L146). tests/test_probe_guardrails.py L283-L287 pins probe_guardrails' version.
- Language rotation: the last full-search R2 is 126 (logs/research/2026-11-29.md L18), which used French, Italian and Turkish. 134 today is N/A (logs/research/2026-11-30.md L7). Picked: German, Korean, Russian.

## 3 ways FOR
1. **(a) Use the fixture as requested, add its mirror, and name both with `loop` so they land in 130's subset.**
   - Shape (R2 trace, not run): `_loop_log_item(tmp_path, 3)` writes 3 I2 lines. Then two `_log_line(tmp_path, "implementation", "999", "I3", FIELDS["I3"])` calls. Then `_log(tmp_path, "I3", "999", FIELDS["I3"]) == (0, "")` and `_written(tmp_path, "I3", "999")`.
   - Real code: `n = sum(1 for r in lines.get(item, []) if r[1] == agent) + 1` (scripts/check_pipeline.py L1603) = 2 + 1 = 3. That is below `LOOP_LIMIT + 1` = 4 (L554, L1604), so the result is None and the line is written.
   - Mutant (count every agent): n = 5 + 1 = 6, so the line is refused with "this would be I3 round 6 of work/999" (L1611) and exit 2. The `== (0, "")` assert fails, so the mutant is killed.
   - Why rule D and 090 stay out (01 F2-F4): no step files are written. FIELDS["I3"] is `PASS | sent to audit: yes`, so `_sent_back` (L1443-L1459) stays False and `_round_refusal` is not reached.
   - Add the mirror in the same test: 3 I3 lines + 2 I2 lines, then `--log I2` must be written. It costs one more subprocess. It also kills a half-fixed mutant that drops or filters the agent test in only one direction (for example `r[1] in ("I3", agent)`). R2 reasoning, UNVERIFIED by a run.
   - Name: `test_loop_log_counts_own_agent_only`. 130's `-k "loop or ..."` (work/130/07-audit-task.md L9) then selects it, and the subset becomes 39 + 1 = 40 ids.
   - Docstring: cite logs/audit/2026-11-30-130.md L59, and say that the round-3 boundary is LOOP_LIMIT.
2. **(b) Set the variable once, centrally, in tests/conftest.py (R1 Option C), using the per-test `monkeypatch` pattern conftest already has.**
   - Why central:
     - The writer is any child that imports check_pipeline: check_handoff.py L63, conjuncts.py L122, and commit_step.py L51 (AGAINST 1). The tests start those children through at least 4 helpers in 4 files (01 F17).
     - A per-site list is the RI-001/RI-010 "hand list" pattern (01 F20), and it already misses a writer.
     - A child inherits the parent's environment when `env` is None or is built from os.environ (01 F12, docs.python.org subprocess). Every unguarded site I grep'd uses one of those two forms: tests/test_commit_step.py L65-L66, test_pipeline_check.py L298, L594, L637.
   - How: add an autouse fixture next to `no_network` (tests/conftest.py L15-L19) that calls `monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")`.
     - It is function-scoped, so pytest undoes it after each test: "All modifications will be undone after the requesting test function or fixture has finished" (docs.pytest.org/monkeypatch.html, WebFetch).
     - It does not need a session-scoped `MonkeyPatch.context()`.
     - The parent is not affected: `sys.dont_write_bytecode` "is initially set" from `-B` and the variable at startup (01 F11). Setting the variable later changes children only.
   - Existing tests that touch the variable (R2 trace, not run):
     - tests/test_probe_guardrails.py L285 `monkeypatch.delenv(...)` uses the same function-scoped monkeypatch instance, so its delete still works and is undone.
     - tests/test_stale_bytecode.py builds every child env with STRIP (L12, L16), so its cases (a)-(c) still run without the variable.
     - test_pipeline_check.py CENSUS_STRIP (L6989) does not strip the variable, but that child already has `-B` (L6998).
3. **Pin (b) with an env-line test, not an mtime check, reusing mutants.py's own check.**
   - Test: `subprocess.run([sys.executable, "-c", "import sys; print(sys.dont_write_bytecode)"], env={**os.environ, ...})` must print `True`.
     - Run it once with env=None and once with a `{**os.environ, **IDENT}`-style env, the two forms the sites use.
     - This is mutants.py's own check (L146), so it is deterministic.
     - R1's pin (ii), the "no pyc newer than test start" mtime check (01 F22), is weaker: R1 itself notes that a pyc left by an earlier run "cannot be told apart by name alone", and mtime is whole-second (RI-015 root cause).
   - Mutant: drop the conftest fixture. The test prints False and fails (R2 trace).
   - Keep the Done line's `git status --short --ignored scripts/` check as I2/I3 evidence in 05/06, run after deleting `scripts/__pycache__` (01 OQ1). It is not a test.
   - Static census, optional (R1 pin (i)): flag a `[sys.executable, ...]` spawn whose argv has `-I` or `-E` and is not in an allowlist. Those flags ignore the variable (AGAINST 2). Today the allowlist would be test_stale_bytecode only, which does not use `-I` either (Grep: 0 `-I`/`-E` spawns in tests/).

## 3 ways AGAINST
1. **The request's wording names the wrong writer. A per-site fix on "the tests that spawn check_pipeline" would not meet the Done line.**
   - Python "always recompiles and does not store the result for the module that's loaded directly from the command line" (01 F13). So a `python3 scripts/check_pipeline.py ...` child does not write check_pipeline's pyc.
   - Children that import it do write it. R1 found check_handoff.py L63 and conjuncts.py L122. **R1 missed scripts/commit_step.py L51** (`from check_pipeline import LOG_LINE`, at module top level). Every tests/test_commit_step.py L65 child therefore writes scripts/__pycache__/check_pipeline.cpython-313.pyc unless the variable is set. R2 reasoning from docs + code, UNVERIFIED by a run.
   - R1's site count of 11 (01 Numbers) is right for `subprocess.run([sys.executable` in tests/ (my Grep: 15 hits; 11 minus the 2 `-B` sites and the 2 test_stale_bytecode sites). But it counts spawn sites, not writers.
   - I2 must measure which tests bring the pyc back: delete it, run with `-B`, run `git status --short --ignored scripts/`, and bisect by file. If I1 picks Option P anyway, the list must include test_commit_step.py L65, `_run`, `_run3h` and test_conjuncts.py L574.
2. **A central env var is invisible at the call site, and some interpreter flags silently defeat it.**
   - `-I` "ignores all `PYTHON*` environment variables", and `-E` does the same (docs.python.org cmdline, WebFetch; the same text in the Japanese, German and Korean docs, table below). A future test that starts `[sys.executable, "-I", ...]` would write pyc again with no failure. scripts/mutants.py L155 already warns "never with `-I`" for its own reasons.
   - Explicit compilation also ignores both switches. CPython issue 25303: with `PYTHONDONTWRITEBYTECODE=1` and `-B` set, `py_compile` "still created a file in `__pycache__`" (mail.python.org, WebFetch). The repo's only compile test uses the builtin `compile()`, which writes nothing (tests/test_safety.py L123-L127). Any future test that uses py_compile or compileall is a hole.
   - Mitigations:
     - a conftest comment that names `-I`/`-E`/py_compile as known gaps;
     - FOR 3's env-line pin;
     - optionally the census.
3. **Cost and scope creep. Every importing child now recompiles a 2865-line module, (b) leaves RI-015's real hazard open, and the subset count moves.**
   - Speed. With no pyc, each check_handoff/commit_step/conjuncts child compiles scripts/check_pipeline.py (2865 lines, Grep count) on every spawn. Two sources say the same:
     - "Not generating means the modules need to be compiled during import time." (aleksac-me.pages.dev, WebFetch; no measured numbers given)
     - Spanish: "La siguiente ejecución puede ser ligeramente más lenta debido a la recompilación." (docs.kanaries.net/es, WebFetch)

     The extra suite time is UNVERIFIED. I2 should report the full-suite pytest time before and after in 05.
   - Stale pyc. A pyc that already exists is still read by an importing child (RI-015 root cause; 01 F19). Only a fresh PYTHONPYCACHEPREFIX hides it: "Any __pycache__ directories in the source code tree will be ignored" (01 F19). The request does not ask for a prefix, and a prefix per test would need a tmp dir per child. Do not add it here. Name the gap in the conftest comment, and leave it to RI-015's watch or a new item.
   - Count. (a) moves 130's subset from 39 to 40 ids. Any 130 mutant table re-run (Done line) must take a fresh BASE row and must not compare with work/130/06's 39 (RI-016).

## Findings by language
Random languages this cycle: German, Korean, Russian (126, the last full-search R2 cycle, used French, Italian, Turkish).

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| English | AGAINST 2: `-I`/`-E` ignore every PYTHON* variable, so a central PYTHONDONTWRITEBYTECODE does not reach such a child. FOR 2: the variable equals `-B` | https://docs.python.org/3/using/cmdline.html | "ignores all `PYTHON*` environment variables, e.g. PYTHONPATH and PYTHONHOME, that might be set." / "If this is set to a non-empty string, Python won't try to write `.pyc` files on the import of source modules. This is equivalent to specifying the -B option." (WebFetch) | (English original) |
| English | AGAINST 2 hole: py_compile ignores both switches | https://mail.python.org/pipermail/new-bugs-announce/2015-October/024118.html | "py_compile should recognize when the user doesn't want the bytecode to be produced." (WebFetch; the page reader summarised the repro as a file still created in `__pycache__` with both set) | (English original) |
| English | AGAINST 3: no pyc means compiling at every import (startup cost) | https://aleksac-me.pages.dev/blog/dont-use-pythondontwritebytecode-in-your-dockerfiles | "Not generating means the modules need to be compiled during import time." / "disabling bytecode caching mostly impacts the startup of the application." (WebFetch) | (English original) |
| English | FOR 2: monkeypatch is undone per test, so an autouse fixture does not leak | https://docs.pytest.org/monkeypatch.html | "All modifications will be undone after the requesting test function or fixture has finished." (WebFetch) | (English original) |
| Mandarin Chinese | Hole (RI-015 side): stale `__pycache__` causes wrong-module errors in full pytest runs; the folk fix is the env var in the shell rc, i.e. outside the test, which a child spawned with a custom env could lose. Page looks like a translated Q&A | https://developer.cloud.tencent.com/ask/sof/108374678 | "使用命令`python -m pytest tests`运行完整测试时，导入文件不匹配错误将失败。" / "步骤1从测试目录中删除所有`__pycache__`文件夹。" / "步骤2根据停止生成这些缓存的步骤，在bashrc/zshrc文件中添加以下代码段。" (`export PYTHONDONTWRITEBYTECODE=1`) (WebFetch) | "When running the full test with `python -m pytest tests`, it fails with an import file mismatch error." / "Step 1: delete all `__pycache__` folders from the test directory." / "Step 2: following the steps to stop generating these caches, add the following snippet to the bashrc/zshrc file." |
| Spanish | AGAINST 3: recompiling costs time; FOR: the variable turns off .pyc writing | https://docs.kanaries.net/es/topics/Python/pycache | "Puedes desactivar la creación de archivos `.pyc` configurando la variable de entorno:" / "La siguiente ejecución puede ser ligeramente más lenta debido a la recompilación." / "Los pasos 1–3 se omiten cuando Python encuentra un archivo `.pyc` actualizado." (WebFetch) | "You can turn off the creation of `.pyc` files by setting the environment variable:" / "The next run may be slightly slower because of recompilation." / "Steps 1-3 are skipped when Python finds an up-to-date `.pyc` file." |
| Japanese | AGAINST 2 (official translation): `-I` ignores all PYTHON* variables; the variable equals `-B` | https://docs.python.org/ja/dev/using/cmdline.html | "PYTHONPATH や PYTHONHOME など、設定されているすべての `PYTHON*` 環境変数を無視します。" / "この変数に空でない文字列を設定した場合、 Python はソースモジュールのインポート時に `.pyc` ファイルを作成しようとはしなくなります。 -B オプションを指定するのと等価です。" (WebFetch) | "It ignores all `PYTHON*` environment variables that may be set, such as PYTHONPATH and PYTHONHOME." / "If this variable is set to a non-empty string, Python will not try to create `.pyc` files when importing source modules. It is equivalent to specifying the -B option." |
| German | AGAINST 2: same `-I` gap in the German man page; `-B` acts "on import" only (so not for the script run directly, AGAINST 1) | https://man.archlinux.org/man/python3.14.1.de | "Keine *.pyc*-Dateien beim Import schreiben. Siehe auch PYTHONDONTWRITEBYTECODE." / "Startet Python im isolierten Modus. Das impliziert auch -E, -P und -s." / "Alle PYTHON*-Umgebungsvariablen werden ebenfalls ignoriert." (WebFetch) | "Do not write *.pyc* files on import. See also PYTHONDONTWRITEBYTECODE." / "Starts Python in isolated mode. This also implies -E, -P and -s." / "All PYTHON* environment variables are ignored as well." |
| Korean | FOR 2 / AGAINST 3: variable equals `-B`; PYTHONPYCACHEPREFIX moves pyc out of the source tree (the stale-pyc fix left out of scope). Note: the Korean page leaves the `-I` env-var sentence untranslated (English) | https://docs.python.org/ko/dev/using/cmdline.html | "비어 있지 않은 문자열로 설정되면, 파이썬은 소스 모듈을 임포트 할 때 `.pyc` 파일을 쓰지 않습니다. 이는 -B 옵션을 지정하는 것과 같습니다." / "설정되면, 파이썬은 소스 트리 내의 `__pycache__` 디렉터리 대신에 이 경로에 있는 미러 디렉터리 트리에 `.pyc` 파일을 씁니다." (WebFetch) | "If set to a non-empty string, Python does not write `.pyc` files when importing source modules. This is the same as specifying the -B option." / "If set, Python writes `.pyc` files to a mirror directory tree at this path instead of `__pycache__` directories inside the source tree." |
| Russian | Thin. Hole: stale pyc gives import errors in pytest (pytest's own hint, quoted on a Russian Q&A). Russian Dockerfile guides set the variable only as code, with no prose on costs or child processes. docs.python.org/ru cmdline is untranslated (English) | https://qna.habr.com/q/340678 ; https://habr.com/ru/post/586778 | "HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules" (pytest message quoted in the Russian thread) / `ENV PYTHONDONTWRITEBYTECODE 1` (code only) (WebFetch) | (English original in a Russian page) / (code line, no prose) |

Sources tried and not used:
- devpress.csdn.net/python/630460a1c67703293080c12f.html: a Chinese site, but the Q&A text is English ("`export PYTHONDONTWRITEBYTECODE=1` works", set inside Docker). Not counted as a Chinese source.
- qna.habr.com/q/1403372: the variable appears only in a Dockerfile, and the question is about `.env` files.
- docs.python.org/ru/*/using/cmdline.html: page titles are English, with no Russian translation of the entries.
- lightrun.com pytest `__pycache__` answer page: redirected to a blog index, with no content.

## Holes to watch out for (summary)
1. **Writers, not spawners.** There are three importers of check_pipeline: check_handoff.py L63, conjuncts.py L122, and commit_step.py L51 (R1 missed this one). A child running check_pipeline.py as a script writes no pyc for it (01 F13). Option P must cover all three; Option C covers them by construction. I2 measures before and after.
2. **`-I`, `-E` and py_compile defeat the variable** (AGAINST 2). Today there are 0 such spawns in tests/ (Grep), so say so in the conftest comment.
3. **Do not touch test_stale_bytecode's STRIP cases** (01 F18). With a function-scoped `monkeypatch.setenv`, test_probe_guardrails L285's delenv still works (FOR 2). If I1 uses a session-scoped fixture or a module-level `os.environ[...] =` instead, re-check both files.
4. **The pin is the child's `sys.dont_write_bytecode`, not file mtimes** (FOR 3). Mtime is whole-second and an old pyc cannot be told apart (RI-015, 01 F22).
5. **The Done check needs a clean start.** Delete scripts/__pycache__ first, then run the full suite, then `git status --short --ignored scripts/`. Otherwise a pyc left by an earlier run reads as a failure, or hides one.
6. **Stale pyc is still read** (AGAINST 3, RI-015). (b) is "no new pyc" only. A fresh PYTHONPYCACHEPREFIX is a separate item.
7. **(a) mirror case and name.** Add 3 I3 + 2 I2 → `--log I2` written. The name must contain `loop`, so the subset is 40 ids. The Done-line mutant rerun takes a fresh BASE row (RI-016) and is not compared with 130's 39.
8. **(a) must not touch 086/090.** Use FIELDS["I3"] (PASS) and no step files. An `I3 | FAIL` line would make `_sent_back` True and route through `_round_refusal` (01 OQ4).
9. **Suite time.** I2 reports full-suite seconds before and after (b) in 05. The extra recompile cost is UNVERIFIED.

Log fields: 3 for / 3 against | languages: English, Mandarin Chinese, Spanish, Japanese, German, Korean, Russian
