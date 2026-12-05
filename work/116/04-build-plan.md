# 04 Build plan - 116
Fit verdict: FIT WITH CHANGES

Inputs read: work/116/request.md, 01-research.md, 02-improvements.md, 03-handoff.md (Status: READY); work/117/05-build-report.md (117 built on this branch, commit ffdabc8); the working tree of scripts/check_pipeline.py and tests/test_pipeline_check.py on 2026-11-27 (after 117); templates/build-plan.md; logs/recurring-issues.md.

## Fit check
- ~$3k account / strategy rules: process tooling only (scripts/check_pipeline.py and its test). No trading rule, screen, order path, capital, dividend, tax or broker change. No rule the person follows in 001 changes, so no 001 text edit and no new request are needed.
- Existing code: 117's `--added` CLI (`added_report`, `added_k`, `added_hits`, `_added_lines`) is on HEAD. Its module docstring Usage line is L8, and template line T-117 is templates/build-plan.md L7. 117/05 shows a live run on this branch: `origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)`, exit 0. So 03's step 0-pre is met at plan time. I2 still re-checks it at build time.
- Conflicts: none in code. 114 (tests/test_agent_tools.py, templates/build-plan.md) and 115 build first, and 118 (tests/test_pipeline_check.py, agent files) builds after. 116 and 118 both edit tests/test_pipeline_check.py, so 118's I2 rebases on 116's edits. 116 must not touch templates/ or .claude/.
- Line numbers moved by +1 after 117 (U-117 was added at module docstring L8):
  - parse_request L635-647 (docstring L636-639, `who =` L643, return L644-647)
  - `_build_waived` docstring sentence L666-667 ("The anchor implies / who == "person".")
  - unpacks L669 (`_build_waived`), L681 (`_person_waived_before_i2`), L790 (`classify`)
  - D-110 dating clause L233
  - In tests/test_pipeline_check.py: L1974/L1976 (`test_inbox_quoted_scope_and_waiver_are_not_read`), `test_check_pipeline_docstring_records_110_no_go` L5998, `test_parse_request_docstring_defers_who_removal` L6044.

  As 03 says, sites are named by function, and I2 re-reads them after 114/115.
- Changes to 03 (why the verdict is "WITH CHANGES"):
  - C1. Step 0 is the 117 CLI, not a hand sequence. `--added` already does 0a (`fetch_coverage` = full, shallow refusal), 0c (raw `git branch -r --no-merged HEAD`, `*/HEAD` dropped, which lists origin/main whenever it is not merged) and 0d (per-ref added lines since each merge base, merge-tree confirm for 2 or more bases). Each guard that fails prints `not computed` and exits 1. I2 runs `git fetch origin` first, then the CLI (commands below). I2 also runs 0b (`git merge-base --is-ancestor origin/main HEAD`) as a recorded cross-check only.
  - C2. The decision uses a broad pattern, not only the 3-target shape. 117's `added_hits` docstring says it is "Line-based: a call written over two or more lines is not seen". A 3-target unpack split over lines, or `x = parse_request(t)` followed by `a, b, c = x[2]`, would give a narrow k = 0. So I2 runs the CLI twice:
    - Narrow, N = `\(\w+, \w+, \w+\) = (cp\.)?parse_request\(|parse_request\(.*\)\[2\]`. This keeps continuity with 117/05's replay and adds the `[2]` index form from 03 0d.
    - Broad, B = `parse_request`.

    `who` is removed only if the B run exits 0 and every ref has k = 0. That is stricter than 03 and can only over-keep, which is the fail-safe side (RI-001, RI-002). If B gives k ≥ 1, or any ref is not computed, take the 2-alt keep path. P-ALT names the first hit (`<ref>:<path>: <text>`) or the not-computed line. The last measurement makes B = 0 likely: A1's `git grep -n parse_request` at f64g3k's tip exited 1 (logs/audit/2026-11-27-113.md L69-70).
  - C3. Step 1's re-grep covers the whole repo's Python, both HEAD and the working tree. Use `git grep -n parse_request HEAD -- '*.py'` and `git grep -n parse_request -- '*.py'`. git grep with `<tree>` searches "blobs in the given trees" instead of "tracked files in the working tree" [https://git-scm.com/docs/git-grep], so the HEAD run alone would miss an uncommitted 114/115 edit. The two lists must match. Any extra 3-target or `[2]` site is listed and edited in step 2. 03 limited this to scripts/ and tests/. 01 finding 7 found no other caller, but the build day can differ.
  - C4. P-DOC is wrapped over two physical lines (the pin is on the whitespace-normalised docstring, so wrapping does not change it). It is word for word: line 1 `(scope, date, (waived steps, first Waived: line)) from request.md text.`, line 2 `` `who` removed: no gate read it since 105 (item 116).``
  - C5. Expected suite count is stated: B + 1 on both paths. Remove path: −1 deleted, +2 added. Keep path: +1 added, 1 edited.

## Extra research (with sources)
1. git grep `<tree>`: "Instead of searching tracked files in the working tree, search blobs in the given trees." Pathspec: "Both leading paths match and glob(7) patterns are supported." This supports C3, which greps HEAD and the working tree under `'*.py'`. [https://git-scm.com/docs/git-grep]
2. 117's own limits (repo, scripts/check_pipeline.py `added_hits` docstring L1864-1870): line-based matching, binary files not read, and a path must match a file in HEAD (117/05 Deviation 5). `scripts` and `tests` both exist in HEAD, so the C2 path guard passes. This is the basis for C2's broad pattern. [repo: scripts/check_pipeline.py L1863-1887, L1952-1959; work/117/05-build-report.md Deviations 5]
3. 117/05 live run on this branch after `git fetch origin` (exit 0): `origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)`, added exit 0. origin/main is not listed, so it is merged into HEAD. This is a dated count (2026-11-27) of n = 1 ref under the narrow pattern. I2 re-measures n and k with both patterns. [repo: work/117/05-build-report.md L158-166]
4. Unpack mismatch exception: the Python reference still names no exception (01 finding 15). The python.org tutor list shows the message form `ValueError: too many values to unpack` [https://www.python.org/pipermail/tutor/2007-May/054417.html]. That is a secondary source, so it is not used as evidence. The mutants M-b1/M-b2/M-b3 are the evidence.
5. Edge case R3 missed: the B pattern also matches added docstring or comment lines that name `parse_request`. That is over-counting only, and it gives keep with a named reason, never a silent removal.

## Files to create/change
2 files. Nothing under templates/, .claude/, logs/ or ccbot/.

1. scripts/check_pipeline.py
   - Remove path only:
     - `parse_request` docstring becomes P-DOC (C4 wrap).
     - Delete the `who = re.match(r"\s*\(\s*([^,:)]+)", waived.group(2)) if waived else None` line.
     - Return inner value: `(re.findall(r"\d\d", waived.group(1)), waived.group(0).strip()) if waived else ([], "")`.
     - `_build_waived`: `_, _, (steps, _) = parse_request(text)`, and the sentence "The anchor implies who == "person"." (2 physical lines) becomes BW-DOC "The anchor requires `(person, `.". The rest of that docstring is unchanged.
     - `_person_waived_before_i2`: `scope, _, (waived, _) = parse_request(req_text)`.
     - `classify`: `scope, opened, (waived, waived_line) = parse_request(req_text)`.
     - Any extra site from step 1 is edited the same way.
     - Module docstring L15-20 (`<who>`, the request.md field) is unchanged.
     - The `[0]`-only callers (L769, L777, L1332, L2229 today) are unchanged.
   - Keep path only: the docstring line "removal deferred (item 113: origin/main unpacks 3)." becomes P-ALT "removal deferred (item 116: <reason>).", with <reason> taken from step 0 output. Nothing else in the file changes.
   - Both paths: no change to D-110's text.
2. tests/test_pipeline_check.py
   - Remove path:
     - In `test_inbox_quoted_scope_and_waiver_are_not_read`: `scope, _, (waived, line) = cp.parse_request(text)` and `assert waived == [] and line == ""`.
     - Delete `test_parse_request_docstring_defers_who_removal`.
     - Add `test_parse_request_inner_is_steps_and_line` with the asserts from 03 step 2: the 2-tuple for the Waived example and `([], "")` for no Waived line, P-DOC present and "removal deferred" absent in the normalised `parse_request.__doc__`, BW-DOC present and `who == "person"` absent in the normalised `_build_waived.__doc__`.
   - Keep path: in `test_parse_request_docstring_defers_who_removal`, change `"removal deferred (item 113"` to `"removal deferred (item 116"` and update its docstring to say item 116.
   - Both paths: add `test_d110_dating_clause_pinned`, placed right after `test_check_pipeline_docstring_records_110_no_go`, with exactly 03 step 3's body and docstring. The existing 110 test is unchanged.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117).

Run these from the repo root. Paste the output into 05 under "Pre-build check (item 116)".

Step 0 (I2, before any edit):
- 0-pre: `grep -c -- "--added usage" scripts/check_pipeline.py` must be ≥ 1, and `python3 scripts/check_pipeline.py --added` with no args must exit 2. If either fails, 05 says "117's rule not on HEAD; 116 not built" and I2 stops.
- 0a: run `git rev-parse --is-shallow-repository` and `git config --get-all remote.origin.fetch` (record only; the CLI enforces both), then `git fetch origin; echo "fetch exit $?"`. A non-zero fetch exit means "open-branch check not computed (fetch exit n)", and I2 keeps `who`.
- 0b (record): `git merge-base --is-ancestor origin/main HEAD; echo $?`.
  - Exit 1: origin/main must appear in the 0d output, else I2 stops and reports the contradiction.
  - Exit other than 0/1: "origin/main ancestry not computed", and I2 keeps `who`.
- 0d-N: `env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS python3 scripts/check_pipeline.py --added '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(|parse_request\(.*\)\[2\]' -- scripts tests; echo "added-N exit $?"`
- 0d-B: `env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS python3 scripts/check_pipeline.py --added 'parse_request' -- scripts tests; echo "added-B exit $?"`
- Decision: remove iff 0-pre is met, fetch exit is 0, 0b is 0 or (1 and listed), added-B exit is 0, and every ref line reads `k = 0`, or the output is `ADDED: 0 open branches; diff not run (item 117)`. Everything else is the keep path, with P-ALT's reason being the first B hit line or the first `not computed` line. Never run a bare `git grep` as a substitute.

Step 1: run `git grep -n parse_request HEAD -- '*.py'` and `git grep -n parse_request -- '*.py'`. List every 3-target or `[2]` site by function and line. Expected: 4 (`_build_waived`, `_person_waived_before_i2`, `classify`, `test_inbox_quoted_scope_and_waiver_are_not_read`), and the two lists are equal.

Step 2 / 2-alt / 3: the tests named in Files.
- Remove-path post-edit grep: `grep -nE '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(' scripts tests -r` must print nothing.
- `grep -nw who scripts/check_pipeline.py` must show prose lines only (expected 6: module docstring 3, `_person_dated` 1, `_build_waived` 1 "who wrote it", P-DOC 1). Count them by command, not by hand.

Mutants: run in a scratch worktree under I2's scratch dir (`git worktree add --detach`), with `PYTHONDONTWRITEBYTECODE=1`, a fresh `PYTHONPYCACHEPREFIX` per mutant, and the env check line pasted (RI-015). No checkout switch and no stash (RI-009). Assert each edit matches exactly once before applying it. Command: `python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py`. Each mutant must fail at least 1 test, with the expected killer named:
| Mutant | Path | Edit | Expected killer |
|---|---|---|---|
| M-b1 | remove | `_person_waived_before_i2` back to `(waived, _, _)` | any test reaching it (113 measured) |
| M-b2 | remove | `_build_waived` back to `(steps, _, _)` | if it survives, add `assert cp._build_waived("Scope: FULL\nWaived: 04 05 06 (person, 2026-11-26: x)\n") is True` to `test_parse_request_inner_is_steps_and_line` and re-run (113 04 C3) |
| M-b3 | remove | `classify` back to `(waived, waived_line, _)` | classify tests |
| M-d1 | remove | P-DOC line 2 deleted | `test_parse_request_inner_is_steps_and_line` |
| M-d2 | remove | BW-DOC reverted to the old sentence | `test_parse_request_inner_is_steps_and_line` |
| M-2alt' | keep | P-ALT line deleted | `test_parse_request_docstring_defers_who_removal` |
| M-4b | both | "These figures are as of 4404a28 and go stale as work/ grows; for" → "For" | exactly `test_d110_dating_clause_pinned` (1 failed) |
| M-4c | both | drop " and go stale as work/ grows" | exactly `test_d110_dating_clause_pinned` (1 failed) |

Other checks:
- Full suite: run the base suite B at the pre-edit commit in a scratch worktree, then the build suite. Expect B + 1 passed with skips unchanged. Paste a `Suite:` line.
- `python3.11 -m py_compile scripts/check_pipeline.py` (RI-008).
- Census tests (`test_git_call_census`, `test_read_census`, `test_from_site_census`) stay green. No git or read call is added or removed, and the `re.match` removed by the `who` line is not a censused call.
- Whole-output check (03 step 4): run the base script (pre-edit commit) and the head script, one after the other, in the same full clone. `diff` the output and compare exit codes. Expected: the output is identical except lines about item 116's own progress, and the exit codes are equal.
- PR body (03 step 5): a "Rule text for your review (item 116)" section with P-DOC and BW-DOC word for word (or P-ALT), the D-110 pin (no text change), and the step 0 output (0-pre, fetch exit, 0b exit, the N and B `--added` lines and exits).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Build order: 116 after 117, uses 117's rule, no C1 | Fit check (117 on HEAD); Step 0 0-pre |
| Step 0-pre: 117's rule on HEAD, else stop | Step 0 0-pre (grep usage + exit 2) |
| Step 0a: shallow, refspec, fetch | Step 0 0a (recorded); enforced inside `--added` (`fetch_coverage`, `_is_shallow`) (C1) |
| Step 0b: `--is-ancestor origin/main HEAD`, exit 1 ⇒ listed, other ⇒ not computed, mismatch ⇒ stop | Step 0 0b |
| Step 0c: `--no-merged HEAD`, drop `*/HEAD`, n refs | Done by `--added` (`added_report` L1941, L1960); n read from its output (C1) |
| Step 0d: per-ref added lines since merge base(s), 3-target or `[2][2]`, k | Step 0 0d-N (narrow, `[2]` superset of `[2][2]`) plus 0d-B (broad, decides; C2) |
| Step 0 n = 0: run nothing, k = 0 | `ADDED: 0 open branches; diff not run (item 117)` gives remove; no bare git grep |
| Step 0 decision: remove iff all computed and k = 0 | Step 0 Decision (stricter: B decides, C2) |
| Step 1: HEAD re-grep, 4 sites by function | Step 1 (HEAD + working tree, `'*.py'`, C3) |
| Step 2: P-DOC, drop regex, 2-tuple, 3 unpacks, BW-DOC, module docstring unchanged | Files 1, remove path |
| Step 2: test edit, delete defers test, add inner test | Files 2, remove path |
| Step 2: re-grep no 3-target unpack, no `who` code line | Step 2 post-edit greps |
| Step 2: mutants M-b1, M-b2 (+C3 fallback), M-b3, M-d1, M-d2; suite green | Mutant table; full suite |
| Step 2-alt: P-ALT, defers test → item 116, M-2alt' | Files 1/2 keep path; mutant M-2alt' |
| Step 3: `test_d110_dating_clause_pinned`, docstring, M-4b, M-4c, existing 110 test unchanged | Files 2 both paths; mutants M-4b, M-4c |
| Step 4: whole-output check | Other checks, whole-output |
| Step 5: PR body section | Other checks, PR body |
| New text P-DOC | Files 1 (C4 wrap, same words) |
| New text BW-DOC | Files 1 |
| New text P-ALT | Files 1 keep path |
| Missing input: 117 rule absent | Step 0 0-pre stop |
| Missing input: clone state (shallow / single-branch / fetch) | 0a fetch exit; `--added` exit 1 `not computed` gives keep |
| Missing input: origin/main ancestry | 0b other exit gives keep |
| Missing input: branch list fails | `--added` "open-branch check not computed" exit 1 gives keep |
| Missing input: n = 0 | remove; no bare git grep |
| Missing input: per-ref not computed | `--added` `<ref>: not computed (...)`, exit 1, gives keep |
| Missing input: no Waived line → `([], "")` | `test_parse_request_inner_is_steps_and_line` second assert |
| Self-check numbers (sites 4, `who` lines, phrase count 1) | Step 1 expected 4; post-edit `grep -nw who` by command; M-4b/M-4c |
| Rule the person follows (001) changed? | None changed: no 001 edit or request needed |

## Guardrail tests
- Feasibility: open-branch filter (n refs from `--no-merged HEAD`). Dated count n = 1 (origin/claude/project-thread-f64g3k, k = 0, bases a607ed4) on 2026-11-27, from 117/05. It is pinned by 117's `test_added_*` fixtures (F-n0, F-ii, F-main, F-cc), which I2 does not change. 116 records the build-day n and k from both patterns in 05.
- Feasibility: unpack sites = 4 (03 Self-check; 1 + 3). Pinned by mutants M-b1/M-b2/M-b3 and the edited test, each of which must fail.
- Feasibility: D-110 phrase count = 1 (L233). Pinned by `test_d110_dating_clause_pinned`, with M-4b and M-4c each giving 1 failed.
- Missing inputs: no Waived line → `([], "")`, pinned by `test_parse_request_inner_is_steps_and_line` (second assert).
- Missing inputs: step 0 inputs (117 rule, clone, ancestry, branch list, per-ref). Each absent case gives stop or keep through `--added`'s own tests (117: shallow, single-branch, unrelated history, path-matching-nothing, env set). No new 116 test is needed, and none is added.

## Expected result
- Remove path (expected, given 117/05's k = 0 and A1's grep exit 1):
  - parse_request returns `(scope, date, (steps, line))` with P-DOC.
  - The 3 unpacks are 2-target, and BW-DOC is in.
  - The defers test is gone. `test_parse_request_inner_is_steps_and_line` and `test_d110_dating_clause_pinned` are added.
  - Suite B + 1 passed, skips unchanged.
  - Mutants: all 7 remove-path or both-path mutants killed. M-4b and M-4c each give exactly 1 failed.
  - Whole output is identical and exit codes are equal.
- Keep path: P-ALT names a current ref and line or a not-computed reason, the defers test cites item 116, and the D-110 pin is added. Suite B + 1, with M-2alt', M-4b and M-4c killed.
- The request's "Done looks like" is met on either path: `who` is gone with the suite green (or kept with a current reason), and M-4b fails a named pin.

## Recurring issues checked (item 013)
Open or ESCALATED entries:
- RI-001 (ESCALATED): every count is either dated (n = 1, 117/05, 2026-11-27; sites 4; phrase 1) or measured by command at build time (n, k, `who` prose lines). No "always/every" without a count.
- RI-014 (OPEN): shallow and single-branch clones are refused inside `--added` (not computed, exit 1). Fetch runs first.

GUARDED entries this plan touches:
- RI-002: every uncomputable step-0 input keeps `who`, and the broad pattern can only over-keep.
- RI-010: P-DOC, BW-DOC, P-ALT and the D-110 clause each get a pin and a mutant.
- RI-011: 2 or more merge bases are handled by `added_k`'s merge-tree confirm.
- RI-012: pins are exact substrings of the normalised docstrings, with negative asserts.
- RI-009 / RI-015: scratch worktree, bytecode guard, no checkout switch or stash.
- RI-008: py_compile 3.11.
- RI-006: counts by command.

Not touched: RI-003, RI-004, RI-005, RI-007, RI-013.

Log fields: FIT WITH CHANGES | 2 files planned
