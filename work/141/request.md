# Work item 141
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Bytecode is still written by commands run outside pytest: `python3 -I` drops the env guard, mutants.py writes the probe_guardrails pyc on import, and the conftest fixture is function-scoped only.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
131 A1 F1: `python3 -I` ignores PYTHONDONTWRITEBYTECODE/PYTHONPYCACHEPREFIX. 137 A1 F1: mutants.py imports probe_guardrails and writes its pyc. 137 A1 F2: tests/conftest.py no_child_bytecode is autouse function-scoped; session/module fixtures that spawn children miss it. 133 I2: a py_compile run without the guard wrote a pyc. Three RI-015 near misses on 2026-11-30, all from manual commands outside pytest.
## Root cause and prevention guardrail (BUG only)
Root cause: the guard (107/137) is an env setting, and `-I` or an in-process import skips env.
Guardrail: i2/i3/a1 agent texts require `-B -X pycache_prefix=<dir>` on every `-I` command (pinned by a test); mutants.py sets `sys.dont_write_bytecode = True` before loading probe_guardrails (test: no new pyc after a run); static test that any session/module fixture spawning a subprocess uses the child env helper.
## Recurring issue link (RI-#, if any)
RI-015 (near misses, not counted).
## Done looks like
Tests pass; a mutants.py run leaves no new .pyc under scripts/.

## Run asked (person, 2026-12-08)
Person asked to run 140-145 (thread "Covered-call daily audit", 2026-12-08 02:42 UTC). Under the 2026-12-04 rule (max 3/day): 140, 141, 142 in the 2026-12-08 run (after 148); 143, 144, 145 in the 2026-12-09 run. 143 still needs the person's OK on its rule text before I2.
