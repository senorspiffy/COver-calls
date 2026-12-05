# 01 Research brief - 138
## Question
Item 138 (EFFICIENCY, Scope FULL, rule text only; RULE_PATHS, so the person must OK it in the PR) asks for two changes:
(a) Add a sentence to `.claude/commands/run-item.md`. An environment fact that the orchestrator gives an agent (an installed version or a path) must quote the exact command, including interpreter flags such as `-I`, and that command's output. Otherwise the fact is labelled unverified. A hand-off that repeats the fact quotes it the same way.
(b) Change templates/build-report.md L13 and templates/verification.md L11 from "at the committed build sha" to the round 2 agent sentence from item 124: "at a commit that holds both the build and its item's 05".
This brief covers: why one machine gives two answers for "which PyYAML is installed", what that means for the wording in (a), and the exact text and tests that (b) touches.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Prior work read first (logs/recurring-issues.md, logs/audit):
- No RI entry covers environment facts. The request says "None (a)". The nearest entry is RI-015, which is about bytecode env vars on mutant runs. [repo: logs/recurring-issues.md RI-015]
- (a) evidence. A1 reports that `python3 -I -c "import yaml"` loads 6.0.1 from /usr/lib/python3/dist-packages (`dpkg -S` gives python3-yaml). Without `-I`, the user site /root/.local (6.0.3) comes first. A1 judged the venv route "changed nothing". [repo: logs/audit/2026-11-30-126.md L85-L91]. I did not re-run this (R1 has no shell). The numbers are A1's, as quoted in request.md L11.
- The wrong fact as written: "Only PyYAML 6.0.3 is installed system-wide ... That copy is no longer there. I2 must create a scratch venv". [repo: work/126/04-build-plan.md L27]
- A1 already drafted the follow-up text: "command + output, or it is labelled unverified". [repo: logs/audit/2026-11-30-126.md L112-L115]

Why the two invocations differ (Python's own docs):
- `-I`: "Run Python in isolated mode. This also implies -E, -P and -s options." It "ignores all PYTHON* environment variables". Added in 3.4. [https://docs.python.org/3/using/cmdline.html]
- `-s`: "Don't add the user site-packages directory to sys.path." `PYTHONNOUSERSITE` is equivalent. [https://docs.python.org/3/using/cmdline.html]
- `-P` (added in 3.11): don't prepend the potentially unsafe path (the script dir or cwd) to sys.path. [https://docs.python.org/3/using/cmdline.html]
- The default USER_SITE on Unix is `~/.local/lib/pythonX.Y[t]/site-packages`. ENABLE_USER_SITE is False when disabled "with -s or PYTHONNOUSERSITE". [https://docs.python.org/3/library/site.html]
- PEP 370: the user site directory is added "before the system site directories but after Python's search paths and PYTHONPATH". So a user-site 6.0.3 shadows a system 6.0.1 under plain `python3`, which matches what A1 measured. [https://peps.python.org/pep-0370/]
- pip: `--user` installs go to the user scheme (site.USER_BASE). The pip guide notes the precedence issue: "The --user installation would lack sys.path precedence and be pointless" (said about the case where a global package conflicts inside a venv). [https://pip.pypa.io/en/stable/user_guide/]
- Debian policy: "Public Python 3 modules must be installed in the system Python 3 modules directory, /usr/lib/python3/dist-packages". This fits the dpkg-owned 6.0.1. [https://www.debian.org/doc/packaging-manuals/python-policy/]
- `sys.flags.isolated` reflects `-I` and `sys.flags.no_user_site` reflects `-s`, so a fact line can print which mode it ran under. [https://docs.python.org/3/library/sys.html]
- `python -m site` with no arguments prints sys.path, USER_BASE, USER_SITE (and whether they exist) and ENABLE_USER_SITE. That one command shows the whole resolution order. [https://docs.python.org/3/library/site.html]
- `importlib.metadata.version()` searches distribution metadata on sys.path. So it depends on the same flags as `import`, and a version read without the path is no better. [https://docs.python.org/3/library/importlib.metadata.html]
- Conclusion (inference from the sources above): "installed system-wide" has no single answer on this machine. The answer depends on the invocation, so a fact is only checkable with its exact command line. Ideally that is the same command line the consuming step will use, and printing `module.__file__` as well as the version shows which copy was loaded.

Interaction with the existing bytecode rule (RI-015, run-item.md L21):
- `-I` implies `-E`, which ignores all `PYTHON*` environment variables. [https://docs.python.org/3/using/cmdline.html] So `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<dir> python3 -I ...` would run without the item-107 bytecode guard. The guard is written as env vars set on the command (repo: .claude/commands/run-item.md L21). This is an inference from the docs. I have not measured it: the `True <pyc dir>` check line under `-I` is UNVERIFIED.

(b) text facts (repo):
- "committed build sha" appears once in each of templates/build-report.md L13 and templates/verification.md L11. It does not appear in the i2, i3 or a1 agent files. The phrase also appears in the history files of items 124, 125 and 126, in logs/audit/2026-11-29.md, logs/audit/2026-11-30-124.md, work/138/request.md and tests/test_pipeline_check.py L6251 (MB_SENTENCE): 15 occurrences in 12 files (Grep count).
- tests/test_pipeline_check.py L6430/L6432 (`test_mutant_base_template_lines`) asserts that MB_SENTENCE appears exactly once in each template and starts the line above the `Mutant base:` placeholder. Changing the templates means changing MB_SENTENCE in the same commit, or this test fails.
- The agent sentence MB_AGENT (L6256-L6259) also says `scripts/mutants.py --ref <that sha>`. The template sentence says `python3 scripts/mutants.py` with no `--ref`. scripts/mutants.py L285 declares `--ref` as `required=True`. A full alignment could add `--ref <that sha>`, but the request only asks to replace the commit phrase.
- `MB_AGENT_OLD = "Commit the build, then run mutants"` and `test_mutant_base_agent_texts` give a pattern (an old text counted 0 times) that (b)'s "old text found 0 times" check can copy.
- The request's "old text found 0 times" cannot mean the whole repo: work/124-126 and logs/ are history and keep the phrase. The scope that fits is the two templates (plus the agent files, which are already 0).

## Numbers used (show the math)
- Versions: 6.0.1 with `-I` and 6.0.3 without `-I`. Both are A1's measurements as quoted in request.md L11 and logs/audit/2026-11-30-126.md L87-L89. Not re-measured by R1.
- Phrase count: 15 occurrences in 12 files (Grep count, 2026-11-30, on this checkout). After (b), the target is 0 in templates/build-report.md and 0 in templates/verification.md. The historical files are unchanged.
- No dollar figures. This item changes rule text only.

## Fit for a ~$3k account
Not applicable to trading. The item changes no ccbot/, config/ or scripts/ code, no screen, and no $3k limit. Its value is process: a wrong environment fact (126) cost I2 a venv build that changed nothing.

## Open questions
1. Which invocation does the rule require? Two options: the command the consuming step will actually run, or any command with its flags. Recommendation for R2/R3: say "the same interpreter and flags the consuming step uses", and print `__version__` together with `__file__`.
2. If a fact line uses `-I`, it ignores PYTHON* env vars, including the item-107 bytecode guard. Should the sentence warn about this, or tell probes that need isolation to use `-s -P` (which keeps env vars) instead of `-I`? The effect is inferred from the docs and UNVERIFIED by measurement. I2 could measure it with `python3 -I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'` with both env vars set.
3. (b): replace only the commit phrase, or also add `--ref <that sha>` to match MB_AGENT and mutants.py's required argument? This is a scope call for R3/I1.
4. (a) asks for "pinned by a text test". This needs a new constant and a count==1 test on run-item.md, plus agreement on where the sentence goes (near the L21 scratch/bytecode paragraph is one option).
5. "Hand-offs that repeat such a fact quote it the same way": should a template field (03/04) carry this, or only run-item.md? RI-010 history suggests duties that live only in agent text get skipped. This is UNVERIFIED as a prediction for this rule.
