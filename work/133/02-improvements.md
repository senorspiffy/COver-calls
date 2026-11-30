# 02 Improvements - 133
## What past logs say
- logs/audit/2026-11-30-125.md, round 3 follow-ups 1, 2 and 4 (L262-L273), are the request text word for word. Round 3 Findings: "None. Per the orchestrator's ruling, an unpinned shape the build handles correctly is a follow-up, not a FAIL" (L255). A1 re-ran I3's i3x7 as a1r3-i3x7-namedexpr: "SURVIVED | 0 failed of 71 ids" (L228). The build's output on that shape is correct (L246). A1 also checked Deviation 13 by script: "renamed 58 other 4" (L250).
- work/125/06-verification.md L5444 describes how i3x1 was probed: "Probe/p3.py `if (\n    a\n):` with `--lines 3-5`. The build prints `h/test@+2.1:negate a` plus 2 cmp keys ... The mutant drops the `test` key". With no `--lines`, the mutant gives the same output as the build, because `_in` is always True. So i3x1 can only be killed by a test that passes `--lines`. L5634 and L5640-L5642 are the table cells for i3x1 and i3x7-i3x9.
- 06 L5639: **i3x6** ("`test` first in KINDS") also SURVIVED in round 3. It is not in this request, and A1 did not list it as a follow-up. I have not checked whether it is equivalent (UNVERIFIED). It is named here so nobody reads "c7 fully pinned" off this item.
- 06 L5466: the five round 1 survivors keep their `equivalent:` lines "before the renumbered atoms". I checked all 4 column-0 `equivalent:` lines in 125/05 (L2583-L2586). They sit in the round 2 section only, and none names a renumbered atom (`KEY_RE.2`, `+7.1`, `+8.1`). Each of the 4 keys also has a row in every round's table (L126/L143/L147/L148, L2849/L2866/L2870/L2871, L5726/L5744/L5748/L5749). Because rule h does not read the Outcome cell, those SURVIVED rows cover the keys on their own.
- recurring-issues RI-002 (2026-11-30 note): "narrow shapes unpinned -> 133". RI-010: its root cause is a duty that exists only in agent or template text with no script check, which is the trap option (b2) walks into. RI-006: the `Mutant rows:` marker comes from items 122/124. No earlier item has tried any of these three pins.
- Code I read at the checkout agrees with R1. L145 `_in` compares only `node.lineno` to the window. L204 tests the window on `t` (the test node). L177-L180 `_keyed` covers only BoolOp/Compare/Not/listed Call. L431 `line.startswith("|")` then split cell 1. Docstring L60-L64 "Known gaps: a row's outcome ... is not checked".
- Logs/research 2026-11-30: R2 for 134 (the same kind of item: an EFFICIENCY repo-internal pin) logged `languages: N/A`.

## 3 ways FOR
1. (b) Pick b1, but scope it to the latest round section, not the latest marker. Only this option makes the request's "Done looks like" ("a stale row from an older table no longer covers a new key") something a test can check. b2 is RULE_PATHS text with no check, which is the RI-010 root cause (R1 B7). Concrete rule:
   - A round section starts at a column-0 heading matching `## Test output\b` or `## Tests re-run\b`. Use the union of check_pipeline's RUN_HEADING values (L568, R1 B5), so `--check` does not need to know whether it is reading 05 or 06.
   - Only the last such section in each md is read: every `|` row in it and every column-0 `equivalent:` line in it. This keeps 124/06's and 130/06's several same-round tables (R1 B4) and drops stale rounds.
   - In 125/05 the last section is `## Test output (round 3, pasted)` (L5617). It ends at `## Real-data effect` (L8990) and holds the only round 3 `Mutant rows: 161` table (L5721). The 4 equivalent keys have round 3 rows (L5726, L5744, L5748, L5749), so the dogfood `CHECK 78 of 78` should still hold. I read this, I did not run it. UNVERIFIED until I2 measures it.
   - Pins to add:
     - (i) An md with a round 1 section whose table holds key K and a round 2 section that does not. Expect `MISSING K`, exit 1. This is the stale-row pin.
     - (ii) Two tables under one `## Tests re-run (round 2)` heading. Both cover.
     - (iii) An `equivalent: K` line only in the older section. Expect `MISSING K`.
2. (a) Assert both window edges in pin a-1, and keep pin a-2 as one combined function.
   - Both edges: R1 A5 proposes `--lines 3-3` (expect the key, exit 0) and `--lines 2-2` (expect `ERROR empty window: lines 2-2 in h`, exit 2). The exact i3x1 edit text is not quoted in 06 (R1 A1; L5634 only describes it). I3's own probe used `--lines 3-5` with the test node at L3 and the statement at L2. So the 3-x edge is the one known to kill I3's form. The 2-2 edge kills the reverse form (a window that reads the statement line). Testing both covers either form for one extra assert.
   - Combined a-2: one function holding all three tests (NamedExpr, Constant, BinOp, R1 A6). Each mutant then silently drops one key with exit 0, which is the RI-002 fail-open shape I3 described (06 L5445). Three one-shape functions would make each mutant an `ERROR empty window` (exit 2). That still kills it, but it pins the loud form, not the silent one the request is about.
   - Reasoning chain: `_in` reads only `lineno` (L145). The If node's lineno is 2 and its test's is 3. L204 filters on the test.
3. (c) Pin `|key|`, and reject the docstring alternative on the record. The docstring already says "an 'out' line starting with `|`" (rule h, L53-L54). check_pipeline's `mutant_rows_problems` also takes rows by `startswith("|")` (R1 C4). The no-space row is a valid GFM row whose first cell is `key` (R1 C1). Requiring `| ` would make the docstring contradict both the code that counts rows and the format spec. Pin c-1 (R1 C5) works with the existing helpers:
   - `_table` (tests L178-L180) ends in "\n" with no blank line, so an appended `|{gone}|KILLED|` stays inside the table.
   - `_check_line(45, 0, 0)` is the existing P1 form (k20 at L466-L469 is the model to copy).
   - Name it after the mutant (for example `test_k24_no_space_row_covers  # kills a1-pipe-space`), so the kill shows up in the runner's FAILED line.

## 3 ways AGAINST
1. b1 makes every later round cost more and turns a partial re-run into a red `--check`. Under b1, each round's section must hold a row (or a round-local `equivalent:`) for every printed key. 125's round 2 plan asked only for "R2 rows plus every new or renamed key row" (04 L445, R1 B3). Under b1 that plan gives MISSING for every key not re-run, so I2 must re-run all rows each round. For scale: I3's round 3 run of 172 rows (161 + 11) took "5m4.693s" wall time (06 L5466). Smaller tables also cost the step files: 125/05 is already over 9,000 lines (Deviations at L8993). Option b2, a template sentence, costs nothing per round but has no check. This is a real trade, and R3 should state it rather than just pick b1.
2. b1's section rule has an unsettled case that can fail open or break the existing tests. Every current `--check` test (k20, k21, k23, and the new c-1) writes an md built by `_table` with no `## Test output` heading and no `Mutant rows:` marker (tests L178-L180).
   - If b1 requires a run heading, all of those tests must change, and a headless md becomes an ERROR.
   - If b1 falls back to "whole file" when there is no heading, the old pooling comes back for any md without template headings. That is a fail-open path, and it would need its own pin.
   - If b1 finds tables by the `Mutant rows:` marker (the mutant_rows_problems locator, R1 B5) instead of by heading, rows outside a marked table stop counting. That is a behaviour change to rule h ("any 'out' `|` line"), and the docstring would have to change too.
   Each choice changes either the tests or the docstring. 03 must pick one and give it a test. Until then this AGAINST point stands.
3. Exact-output pins are change detectors, and their expected lines rest on parser positions checked only on 3.11 and 3.13.
   - Pin a-2 expects `test@+1.1:negate y := a.next`, with the segment excluding the parentheses. That form was measured by A1/I3 on the build's Python (R1 F11), not on 3.10. The docstring says "python3.10 is not installed here, RI-008" (L6-L7). Whether 3.10's parser gives the same col_offset for a parenthesised walrus is UNVERIFIED.
   - Any honest later change to rule c6 counting (for example counting bool Constants) or to segment collapsing also breaks these pins, even though the c7 behaviour they guard is unchanged.
   - The pins also leave other c7 shapes open: i3x6 (above), plus other bare-test node types with no fixture. Examples are Await, Lambda, Starred, JoinedStr and IfExp-as-test; I checked the BT fixture via R1 A3, and these are UNVERIFIED as to any survivor. So "c7 pinned" must not be claimed. Only the 5 named survivors (4 distinct I3 edits plus A1's duplicate) and a1-pipe-space are in scope.

## Findings by language
Languages: N/A (no new external claims)
Why: this is an EFFICIENCY item. Its fix adds repo-internal tests, and possibly a round-scoping rule inside scripts/conjuncts.py or a template sentence. None of these adds or changes a fee, a market rule, a statistic or any other outside fact. The Python ast and GFM references (R1 F1-F11, C1-C2) describe how the existing code already behaves. They are not claims the fix writes into the repo. Keep it that way: do not put GFM or ast wording into the docstring as a new claim.
Random languages this cycle: none (N/A).

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| English | N/A (no new external claims) | | | |
| Mandarin Chinese | N/A | | | |
| Spanish | N/A | | | |
| Japanese | N/A | | | |
| none (N/A) | N/A | | | |
| none (N/A) | N/A | | | |
| none (N/A) | N/A | | | |

## Holes to watch out for (summary)
- Fixture line numbers. `--lines` takes absolute file lines (rule b). If pin a-1's source is written with a leading newline (for example `textwrap.dedent("""\n...""")`), def is no longer L1 and `3-3` / `2-2` point at the wrong lines. Use the explicit "\n"-joined string form that the existing tests use (tests L357, L384).
- Pin a-1 must use `--lines`. Without it, i3x1 gives the same output as the build (06 L5444).
- Pin a-2 counts: `True` is bool, so it adds no `int-constant` (`type(True) in (int, float)` is False, L225). `a + 1` gives `binop 1` and `int-constant 1`. NamedExpr and Attribute are not counted. These come from reading the code; I2 measures them before asserting (R1 Q5).
- If b1 is chosen, 03 must settle three things, each with a test:
  - the heading set (the union of both RUN_HEADING values);
  - the no-heading case (ERROR, or whole file with its own pin);
  - whether `equivalent:` lines are round-scoped. I recommend round-scoped. Otherwise a stale `equivalent: ...KEY_RE.22:drop` covers the new `.22` exactly as a stale row would.
- Same-round tables must all be read (124/06, 130/06, 123/06; R1 B4). "The last marker only" would break honest 06s.
- Outcome is still not read (docstring Known gaps). A SURVIVED row with no `equivalent:` line covers its key. That is true today and stays true under b1. Do not describe b1 as closing it.
- b2, if added on top of b1, is a RULE_PATHS change (check_pipeline L600) and needs the person's OK in PR review.
- Run every target row through scripts/mutants.py with BASE exit 0 and the same ids (RI-016), and paste the pyc env-check line (RI-015). The targets are i3x1, i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr and a1-pipe-space, plus a b1 mutant (for example "read every section", which should be KILLED by pin (i)).
- i3x6 is out of scope and still survives. Name it as open in 05/06 so nobody claims "c7 fully pinned".

Log fields: 3 for / 3 against | languages: N/A
