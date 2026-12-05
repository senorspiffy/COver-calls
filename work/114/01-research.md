# 01 Research brief - 114

Type BUG, Scope FULL, opened by A1, 2026-11-27. Branch daily-fixes/2026-11-27 (stacked on daily-fixes/2026-11-26 = PR #40), read only. R1 has no shell. It ran no test, mutant, PyYAML call or git command. Repo facts are cited as path:line from reading the files on this checkout. Anything R1 worked out by hand is labelled "R1 trace (not run)". A PyYAML verdict is "measured" only where an I3 or A1 file pasted the result for that shape. Every other verdict is a prediction for I1/I2 to probe. PyYAML is information only: it is not a declared dependency (work/104/01-research.md L3, as cited in work/111/01-research.md L3).

Recurring issues read first (logs/recurring-issues.md):
- RI-002 (GUARDED) is this item's root cause: a mutant that turns a named error into a tool set on a file both loaders reject. Near miss, not counted (request L14). The A1 status text to copy is in logs/audit/2026-11-27-111.md L108-L110.
- RI-012 (GUARDED): every new positive fixture needs a nearby valid-YAML negative. Three of the six survivors (I3e, B1, B2) exist only because a negative is missing.
- RI-015 (GUARDED): mutant runs must set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (I2/I3 duty).
- RI-001 (ESCALATED): each new fixture's count on the real tree is given under Numbers.
- RI-008: no 3.11+ syntax is proposed (fixtures only).
- RI-010: the orchestrator writes the log line.
- RI-003, 004/005, 006, 007, 009, 011, 013 and 014: there is no calendar, worked example, hand count, scope, branch, merge-base, realtest or clone path here.
- logs/: the only earlier mentions of 114 are the audit lines that opened it (logs/audit/2026-11-26.md L117; logs/audit/2026-11-27.md L20, L27). No earlier work on these mutants exists outside work/111.

## Question
A1's audit of 111 (logs/audit/2026-11-27-111.md L78-L85, F-1/F-2 at L113-L119) found six mutants of 111's new structure checks that every test survives:
- I3b, I3c and B5 turn today's fail-closed INDENT/SEQ_LEVEL into a tool set on files that both PyYAML loaders reject (RI-002 direction).
- I3e, B1 and B2 turn a correct pass into a false error (fail-closed direction). They survive only because no negative fixture covers them.

The question has three parts:
- For each of the six, what single fixture kills it while the build stays correct?
- Are there other sub-conditions of 111's compound checks that no fixture pins? The request asks for "every sub-condition" (request L7), not just the six.
- Which mutants are equivalent (no test can kill them), so that they are recorded rather than chased?

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### The code under test (repo, read only)
F1. The 111 block lives in `_frontmatter_error` (tests/test_agent_tools.py L294-L388). 111 added the state `kind = {}` / `last_open = {}` (L301-L302) and the structure-branch block L358-L385. That block is 03's "Step 3 code" verbatim (work/111/06-verification.md L28).
F2. The compound checks and their conjuncts:
  - L366: `landed = bool(stack) and stack[-1] == ind`
  - L367 (R-B, SEQ_LEVEL): `landed and not dash and kind[ind] == "seq"`
  - L369 (R-C, MAP_ITEM): `landed and dash and kind[ind] == "map" and not last_open[ind]`
  - L371-L373 (landing update): `if landed: stack.pop(); last_open[ind] = True if dash else op`
  - L376-L378 (assignment on open): `if not (landed and lv == ind): kind[lv] = "seq" if lv in dash else ("map" if lv == col and is_key else None); last_open[lv] = op`
  - L380-L381 (R-A): `if dash and not op and not sb and not is_key: prev = (dash[-1], False)`, else `prev = (col, op)` (L383).
F3. The mutants already run, with the measured result:

| Mutant | Kill list | Where measured |
|---|---|---|
| M82 | g1, g2, g4 | work/111/06-verification.md L78; A1 L73 |
| M83 | er1 | 06 L79; A1 L74 |
| M84 | d3, k2 | 06 L80; A1 L75 |
| M85 | k2, nk6 | 06 L81 |
| M86 | nk6, v19 | 06 L82 |
| M87 | k4 | 06 L83 |
| M88 | g3, k2, nk7, nk12, s6, v18, v19 | 06 L84 |
| M73-M75 | as listed | 06 L85-L87 |
| I3a (drop `not is_key`) | p13, s3 | 06 L88 |
| I3d (drop `not last_open`) | 13 ids | 06 L91 |
| B3 (drop `not dash` in R-B) | 6 ids | A1 L83 |
| B4 (drop `dash` in R-C) | 39 ids | A1 L84 |
| I3b, I3c, I3e, B1, B2, B5 | survive (0 failed) | 06 L89-L92; A1 L78-L85 |

F4. Real tree, re-read today with Grep `^(---|[ \t-])` over .claude/agents/*.md. There are 7 files. Each has `---` on L1 and L5, and every indented or `-` hit is at L11 or later, in the body. So the frontmatter is 7 × 3 = 21 lines, with 0 item lines and 0 indented lines, the same as work/111/06-verification.md L157. Nothing proposed below can change a real file's result.

### The six survivors: fixture, build trace, mutant trace, YAML verdict
Line numbers follow `_fm`: front line i is file line i + 2 (L304), so `hooks:` is line 2.

F5. **I3b (R-A drops `not sb`).** Fixture `_fm("hooks:", "- |", "  x", " b", TOOLS)` → INDENT(5). R1 trace (not run):
  - Build: `- |` is a block header (`sb` True), so R-A does not fire and `prev = (2, False)`, `block = 2` (L383-L385). `  x` (indent 2) is not > `block`, so it is read as a structure line on level 2. ` b` (indent 1) pops 2, and the top 0 ≠ 1 gives INDENT(5) (L359-L363).
  - Mutant: `prev = (0, False)`. `  x` and ` b` are both continuations with no colon. The TOOLS line lands on 0 → {Read, Write}.
  - YAML: measured by I3 on PyYAML 6.0.3 as ParserError in both SafeLoader and CSafeLoader (06 L100). Pure 6.0.1 has not been measured for this shape: I3's surv.py ran 6.0.3 only (06 L98), and A1's 6.0.1 run covered only B1/B2/B5 (A1 L87). UNVERIFIED on 6.0.1; I2 probes it.
  - Why (R1 reading, not run): `scan_block_scalar` sets `min_indent = self.indent+1` and continues only `while self.column == indent` [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. The content indent is 2 (from `  x`), so ` b` at column 1 ends the scalar and is left as a stray token inside the indentless sequence.
F6. **I3c (`dash[-1]` → `dash[0]`).** Fixture `_fm("hooks:", "- - a", "  b", TOOLS)` → SEQ_LEVEL(4). R1 trace (not run):
  - Build: `- - a` lands on 0 with dash [0, 2]. It opens level 2 as `seq` and 4 as None, and sets `prev = (2, False)`. `  b` (indent 2, not > 2) is a structure line. It pops 4, lands on 2 (`seq`) with no dash → SEQ_LEVEL(4) (L367).
  - Mutant: `prev = (0, False)`, so `  b` is a continuation and the result is a tool set.
  - YAML: measured ScannerError in both loaders on 6.0.3 (06 L103). A1 measured the same shape for B5 on 6.0.3 Safe/CSafe and 6.0.1 Safe with "the same verdicts on both" (A1 L87, L93-L94).
F7. **B5 (`seq` kind set only at `lv == ind`).** The same fixture as F6 kills it. R1 trace (not run): under B5, level 2 (the inner dash) gets `kind` None (2 ≠ col 4), so `  b` lands with no error → tool set. This agrees with A1: "I3's proposed `- - a` / `  b` -> SEQ_LEVEL(4) fixture would kill both I3c and B5 on this probe" (A1 L94-L95).
F8. **I3e (kind `map` drops `is_key`).** Negative `_fm("a:", "  b", "  - x", TOOLS)` → {Read, Write}. R1 trace (not run):
  - Build: `  b` opens level 2 with `kind` None (it is not a key) and `last_open` False. `  - x` lands on 2 with a dash, `kind` is not `map`, so there is no error. The TOOLS line pops to 0 → {Read, Write}.
  - Mutant: `kind[2] = "map"`, so `  - x` → MAP_ITEM(4).
  - YAML: measured "loads" on 6.0.3, both loaders (06 L107). I3 notes that `  - x` folds into the plain scalar "b - x" (06 L116). 6.0.1 is not measured (UNVERIFIED).
  - Why (R1 reading): `scan_plain` sets `indent = self.indent+1` and breaks only `if not spaces or self.peek() == '#' or (not self.flow_level and self.column < indent)` [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. The mapping indent is 0, so column 2 continues the scalar.
F9. **B1 (R-A drops `not op`).** Negative `_fm("hooks:", "-", "  b: c", TOOLS)` → {Read, Write}. R1 trace (not run):
  - Build: `-` is an open item (`op` True), so `prev = (col 1, True)` (L383). `  b: c` is a structure line that opens level 2 → no error → {Read, Write}.
  - Mutant: `prev = (0, False)`, so `  b: c` is a continuation, and `_plain_colon` gives VALUE(4) (L351-L353).
  - YAML: A1 measured "both loaders load" for `hooks:` / `-` / `  b: c` and for `hooks:` / `- ` / `  b: c`. The build gave {Read} there because A1 used `tools: Read` (A1 L89-L90).
F10. **B2 (R-A `prev = (dash[-1] + 1, False)`).** Negative `_fm("hooks:", "- a", " b", TOOLS)` → {Read, Write}. R1 trace (not run):
  - Build: `prev = (0, False)`, so ` b` (indent 1 > 0) is a continuation with no colon → {Read, Write}.
  - Mutant: `prev = (1, False)`, so ` b` is a structure line. It pops 2, and the top 0 ≠ 1 gives INDENT(4).
  - YAML: measured "loads" in both loaders (A1 L91-L92), as the scalar `a b` by the same `scan_plain` rule as F8.
  - The existing g3 (`- a` / `  b`) does not kill B2: under the mutant, 2 > 1 is still a continuation. This is why a one-column fixture is needed.

### Sub-conditions no file has mutated yet (R1 trace, not run; I1/I2 to measure)
F11. The request asks for every sub-condition (request L7, L12). Reading L366-L383 conjunct by conjunct gives these mutants beyond F3. Each verdict below is an R1 trace, not a run.

| Id | Mutation (line) | R1 predicted result | Killed by |
|---|---|---|---|
| S1 | L366 drop `bool(stack) and` | IndexError on the first structure line (empty stack) | every CASE with frontmatter (crash) |
| S2 | L367 drop `landed and` | KeyError on `kind[ind]` on the first non-item structure line (`kind` is empty there) | almost every CASE (crash), e.g. b_no_tools_line (`name: x`) |
| S3 | L367 drop `kind[ind] == "seq"` | every landed non-item line gives SEQ_LEVEL | k4, s6 and almost every CASE whose TOOLS line lands on 0 |
| S4 | L369 drop `landed and` | KeyError on `kind[ind]` for a new item level | er1 (`  - x`: `kind[2]` absent, crash) |
| S5 | L369 drop `kind[ind] == "map"` | the second item on a `seq` level gives MAP_ITEM (`last_open` is False when an item opens a level, L378) | d_yaml_list (`  - Write`) |
| S6 | L373 `last_open[ind] = True` | a scalar-valued key no longer closes the level | k2 (`  - y` passes) |
| S7 | L372 drop `stack.pop()` | the landed level is pushed twice. R1 found no input where a duplicate changes the pop, `popped` or `landed` result | probably equivalent; I2 runs it and records the result |
| S8 | L376 `if lv != ind` (drop `landed`) | a new line's own level is never assigned, so the next landing raises KeyError | nk7, v18, v19 (crash) |
| S9 | L376 `if not landed` (drop `lv == ind`) | a landed line assigns none of its new levels, so the inner dash column keeps a missing or stale kind | **no existing CASE found** (see F12); killed by the F6 fixture (KeyError on `kind[2]`) |
| S10 | L377 drop `lv in dash` (never `seq`) | er1 passes | er1 (as M83) |
| S11 | L377 drop `lv == col` | equivalent (F13) | none possible |
| S12 | L378 `last_open[lv] = True` | a scalar-valued key opens as open | d3 |
| S13 | L378 `last_open[lv] = False` | an empty-valued key opens as closed | s6, nk7 |
| S14 | L380 drop `dash` | IndexError on `dash[-1]` for a closed non-item scalar structure line | v8 (`  plain text`), crash |
| S15 | L381 `False` → `op` | equivalent (F13) | none possible |
| S16 | L381 `False` → `True` | `  b: c` after `- a` becomes a structure line on level 2 (`kind` None) → tool set | g1, g2, g4 |

F12. S9 is the one conjunct R1 predicts survives today. R1 scanned every CASE with a landed line that opens new levels (g1-g4, nk6, nk7, c5, s3, s6, s7, k2, q23, p13, v19). In each, nothing later lands on a level that the landed line opened, so the missing `kind` entry is never read (R1 trace, not run). The F6 fixture kills S9 only by a KeyError crash: `- - a` lands on 0, and `  b` reads `kind[2]`. A stale `kind` value instead of a missing one would give a tool set, which is the RI-002 direction. R1 trace (not run) of `_fm("hooks:", "  a: v", "name:", "- - x", "  b", TOOLS)`:
  - Build: `  a: v` sets `kind[2] = "map"`. `name:` pops 2 and lands on 0. `- - x` lands on 0 and reassigns `kind[2] = "seq"`. `  b` lands on 2 → SEQ_LEVEL(6).
  - S9 and B5: `kind[2]` stays `"map"` (S9) or becomes None (B5), so the result is a tool set.
  - YAML: predicted to raise (the same tail as F6 under a key), UNVERIFIED. I2 probes it in both loaders.
  - This is an optional sixth fixture for R3 to keep or cut.
F13. Two mutants are equivalent, so no fixture can kill them:
  - S11: `levels = {ind, col} ∪ dash` (L374). `ITEMS_RE` matches only text that starts with `-` (L114), so if `dash` is empty then `col == ind`, and if it is not empty then `dash[0] == ind` (L364, L270-L271). Every level is therefore in `dash` or equal to `col`, and `lv == col` is always true when `lv in dash` is false.
  - S15: inside the R-A branch `op` is False by its own condition (L380).
  - An equivalent mutant "is a mutant which cannot be killed by any test" (Kushigian et al., ISSTA 2024, §2.2) [https://homes.cs.washington.edu/~rjust/publ/equi_mutants_ems_issta_2024.pdf]. So the guardrail "one mutant per sub-condition, each killed by a named fixture" (request L12) needs an "equivalent, with reason" outcome, or it cannot be met for S11/S15.

### Interaction with item 115 (parallel, same parser)
F14. 115 will refuse the five "known pass" shapes (logs/audit/2026-11-27-111.md L120-L123). One of them, `a:` / `  b` / `  c: d`, is a near neighbour of the I3e negative `a:` / `  b` / `  - x`, which loads (F8). If 115's rule is "any structure line at a plain line's indent under an empty-valued key", it would turn this item's I3e negative into a false error. 115's quoted, flow and ` #` item shapes touch the same R-A line (L380). The orchestrator says 115 is built after 114 (task message), so 115's I1 must keep 114's fixtures and re-anchor the mutant text if L380 changes.

## Numbers used (show the math)
- File today: 173 tests in tests/test_agent_tools.py (A1 L46 "173 passed"; 06 L76 "BUILD: 173 passed"). The split is 158 CASES (150 + 111's 8) + 13 TREE + 2 named tests = 173 (work/111/04-build-plan.md L23).
- Proposed fixtures: 2 positive (F5, F6) + 3 negative (F8, F9, F10) = 5. Optional F12 = 1 more. File total: 173 + 5 = 178, or 179 with F12. This is a projection, not a run.
- Full suite: 1081 passed, 1 skipped at 111's build (06 L57). 112/113 have landed on this branch since, so I2 must take base B from its own run and expect B + 5 (or B + 6).
- Survivors closed: I3b (F5), I3c and B5 (F6), I3e (F8), B1 (F9), B2 (F10) = 6 of 6, with 5 fixtures, because F6 kills two. S9 (F12) is a seventh, predicted by R1.
- Real tree (RI-001): 0 of 21 frontmatter lines are items or indented (F4). Each new fixture selects 0 real lines. Each one is a test-only addition, so no existing expectation changes.
- Expected kill table, all R1 traces (not run):

| Mutant | Fixture(s) it should fail | Mutant result on that fixture |
|---|---|---|
| I3b | F5 | {Read, Write} instead of INDENT(5) |
| I3c | F6 | {Read, Write} instead of SEQ_LEVEL(4) |
| B5 | F6 (and F12) | {Read, Write} instead of SEQ_LEVEL(4)/(6) |
| I3e | F8 | MAP_ITEM(4) instead of {Read, Write} |
| B1 | F9 | VALUE(4) instead of {Read, Write} |
| B2 | F10 | INDENT(4) instead of {Read, Write} |
| S9 | F6 (KeyError), F12 | crash; {Read, Write} instead of SEQ_LEVEL(6) |

## Fit for a ~$3k account
This is a test-only item in tests/test_agent_tools.py. It changes no strategy rule, order, premium, dividend, tax, commission or liquidity input, so the $3k limits do not apply: 100 shares only under about $30, assignment and early exercise, bid/ask spread and open interest. It makes the agent-tools drift test fail on a broken sub-condition before a file YAML cannot read could pass with a tool set (RI-002). It makes no claim about which YAML reader Claude Code uses. Nothing connects to a broker. This is research, not financial advice.

## Open questions
1. F12 / S9: keep the optional stale-kind fixture? The F6 fixture already kills S9, but only by a KeyError crash. F12 kills it in the RI-002 direction (tool set). R1 recommends keeping it, because a later refactor to `kind.get(...)` would turn the crash into a silent pass. That would be an RI-002 occurrence, and the 111 plan's ban on `.get(` (work/111/04-build-plan.md L140) is a grep, not a test.
2. Each F11 row (S1-S16) is an R1 trace. I1/I2 should run every S-mutant once, with the RI-015 guard, and paste the kill lists. A crash (IndexError/KeyError) counts as killed, but the 05 table should say "crash". S7 (`stack.pop()` dropped) needs a run: R1 predicts it is equivalent but cannot show it by reading.
3. Equivalent mutants (S11, S15, maybe S7): should the guardrail wording be "one mutant per sub-condition, each killed by a named fixture or shown equivalent with a reason"? Where should this rule live: the build-plan template's "Guardrail tests" section, or the i1/i3 agent text? That is R3's call, and an agent-file change needs the person's OK in PR review.
4. PyYAML 6.0.1 (pure) has not been measured for F5 (I3b) or F8 (I3e). Only 6.0.3 Safe/CSafe has (06 L98). The request asks for both loaders on every fixture (request L12). I2 runs the probe twice (`-I` and user site), as in work/111/04-build-plan.md L89-L92.
5. Does I3's survivor run include the TOOLS line after each shape? 06 L98 says "on the same frontmatter" but lists only the shape lines. I2's probe should use the exact `_fm(...)` text of each fixture.
6. Docstring: no new claim about YAML is made, so R1 sees no need to change the module docstring. R3 may want a one-line "Item 114: fixtures only" note. Optional.
7. RI-002: near miss, not counted (request L14). The GUARDED condition does not change. After merge, the probe is I3b, I3c and B5 each failing their named fixture on main.
