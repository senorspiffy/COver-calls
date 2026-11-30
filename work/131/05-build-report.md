# 05 Build report - 131
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s

Build commit draft: this file is committed together with the code (MB_AGENT sentence, item 053); the mutant run, the full suite and the probe run are made at that commit and added in the next commit of this file.

## Changes made (file: what changed)
- scripts/probe_guardrails.py: `JunitError` and `read_junit` docstrings as in 04 Files 1; directly above the key line (04 C1) the item-131 comment, `if not tc.get("name") or tc.get("classname") is None:` and `raise JunitError(f"<testcase> names no test: {dict(tc.attrib)}")`; key is now `(tc.attrib["classname"], tc.attrib["name"])` (no default left, RI-002).
- tests/test_probe_guardrails.py: `test_read_junit_refuses_testcase_naming_no_test` (ids no-attrs, no-classname, no-name, empty-name) and `test_read_junit_reads_empty_classname`, directly after `test_classify_missing_or_bad_junit`.
- tests/test_mutants.py: `test_b3_base_exit_0_aborted_stops` and `test_b3r_row_exit_0_aborted_is_error` directly after `test_b2_base_exit_1_with_0_failed_stops`; in b2, `why` for [exit] is `"no junit result"`, the measured comment and the docstring are updated (found by text).

Mutant rows: none (draft; the runner runs at this commit)
