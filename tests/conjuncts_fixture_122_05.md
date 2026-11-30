Mutant rows: 97

| Id | Conjunct mutated | Outcome | Failed (ids passing in BASE) |
|---|---|---|---|
| a1 | rule a marker `state == "out"` | KILLED | test_mutant_rows_fixtures[z1] |
| a2 | rule a marker `startswith("Mutant rows:")` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+72 more) |
| a3 | rule c value `.strip()` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+73 more) |
| b1 | rule b `if not markers` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] (+11 more) |
| c1 | rule c `MUTANT_ROWS_VALUE.fullmatch` | KILLED | test_mutant_rows_fixtures[v2] |
| c2 | rule c `if bad: return bad` | KILLED | test_mutant_rows_fixtures[o], test_mutant_rows_fixtures[t], test_mutant_rows_fixtures[v] (+3 more) |
| c3 | rule c count `[1-9][0-9]*` first digit | KILLED | test_mutant_rows_fixtures[o] |
| c4 | rule c none reason `\S` | KILLED | test_mutant_rows_fixtures[t] |
| c5 | rule c count `[0-9]` ASCII | KILLED | test_mutant_rows_fixtures[v2] |
| g1 | rule g `state == "in"` | KILLED | test_mutant_rows_fixtures[m] |
| g2 | rule g `line.strip()` | KILLED | test_mutant_rows_fixtures[z2], test_mutant_rows_fixtures[z19] |
| g3 | rule g `ROWS_LINE.fullmatch` | KILLED | test_mutant_rows_fixtures[n], test_mutant_rows_fixtures[z7] |
| g4 | rule g ROWS digits `[0-9]` ASCII | KILLED | test_mutant_rows_fixtures[v3] |
| n1 | counts filter `not v.startswith("none")` | KILLED | test_batch_unreadable_log_file_makes_every_item_not_computable, test_unreadable_06, test_unreadable_07 (+35 more) |
| d1 | rule d `len(counts) < len(markers)` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+27 more) |
| d2 | rule d `len(markers) > 1` | KILLED | test_mutant_rows_fixtures[x], test_mutant_rows_fixtures[x2] |
| d3 | rule d `found` | KILLED | test_mutant_rows_fixtures[h] |
| w1 | rule e skip `k < len(rows)` | KILLED | test_mutant_rows_fixtures[z4] |
| w2 | rule e skip `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 108.52s (0:01:48)) | none |
| w3 | rule e skip `not rows[k][0].strip()` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| t1 | rule e header `k + 1 < len(rows)` | KILLED | test_mutant_rows_fixtures[z4], test_mutant_rows_fixtures[z5] |
| t2 | rule e header `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 109.25s (0:01:49)) | none |
| t3 | rule e header `startswith("\|")` | KILLED | test_mutant_rows_fixtures[y] |
| t4 | rule e delim `rows[k + 1][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 116.72s (0:01:56)) | none |
| t5 | rule e delim `TABLE_DELIM.fullmatch` | KILLED | test_mutant_rows_fixtures[z6] |
| t6 | rule e `if table:` (body walk) | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| y1 | rule e body `k < len(rows)` | KILLED | test_mutant_rows_fixtures[z3], test_mutant_rows_fixtures[z3b] |
| y2 | rule e body `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 113.71s (0:01:53)) | none |
| y3 | rule e body `startswith("\|")` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+26 more) |
| x1 | rule e end `not table` | KILLED | test_mutant_rows_fixtures[z4] |
| x2 | rule e end `k == len(rows)` (A-eof) | KILLED | test_mutant_rows_fixtures[z3], test_mutant_rows_fixtures[z3b] |
| x3 | rule e end `rows[k][1] == "out"` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 116.06s (0:01:56)) | none |
| x4 | rule e end `not rows[k][0].strip()` | KILLED | test_mutant_rows_fixtures[p] |
| x5 | rule e `continue` after e1 entry | KILLED | test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[u], test_mutant_rows_fixtures[y] (+4 more) |
| e2 | rule e2 `len(body) != n` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| f1 | rule f split `(?<!\\)\\|` | KILLED | test_mutant_rows_fixtures[w] |
| f2 | rule f id `.strip()` | KILLED | test_mutant_rows_fixtures[l], test_mutant_rows_fixtures[z22] |
| f3 | rule f `ids.count(x) > 1` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+27 more) |
| f4 | rule f `if twice` | KILLED | test_mutant_rows_fixtures[l], test_mutant_rows_fixtures[z22] |
| h1 | rule h `len(counts) != len(found)` | KILLED | test_mutant_rows_fixtures[d], test_mutant_rows_fixtures[m], test_mutant_rows_fixtures[n] (+6 more) |
| h2 | rule h pair `n != r` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+27 more) |
| i1 | block cutoff `>= MUTANT_ROWS_FROM` | KILLED | test_mutant_rows_cutoff_boundary[FROM] |
| i2 | block cutoff site-local `MUTANT_ROWS_FROM` | KILLED | test_mutant_rows_cutoff_boundary[FROM-1] |
| i3 | block steps `("05", "06")` | KILLED | test_unreadable_06, test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit] (+1 more) |
| i4 | block `if not path.exists()` | KILLED | test_unreadable_log_exits_1_alone, test_unreadable_log_directory, test_unreadable_06 (+5 more) |
| i5 | block `if why` (unreadable) | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_unreadable_05_round_headings_not_checked (+2 more) |
| i6 | block `if problems` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] |
| i7 | block gate `_rule_seen(...)` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-not-seen] |
| i8 | block gate `seen is False` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] (+5 more) |
| i9 | block `elif unsure(step)` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-shallow], test_shallow_elif_branch_goes_to_unchecked[mutant06-shallow] |
| i10 | block note `seen is None` | KILLED | test_mutant_rows_gate_follows_rule_file_of_05_commit[G-seen] |
| i11 | block note `sha7` | KILLED | test_shallow_elif_branch_goes_to_unchecked[mutant05-nogit], test_shallow_elif_branch_goes_to_unchecked[mutant06-nogit], test_mutant_rows_incomplete_05_06[05-b] (+2 more) |
| r1 | ROWS_LINE tail `(?: .*)?` -> `.*` | KILLED | test_mutant_rows_fixtures[z7] |
| R-a | ROWS_LINE literal space after `ROWS` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| R-c | ROWS_LINE digits `+` -> `*` | KILLED | test_mutant_rows_fixtures[z18] |
| R-d | ROWS_LINE digits `+` dropped | KILLED | test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c], test_mutant_rows_fixtures[j] (+5 more) |
| R-f | ROWS_LINE tail dropped | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+8 more) |
| R-g | ROWS_LINE tail `?` dropped (tail required) | KILLED | test_mutant_rows_fixtures[h], test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[k] (+17 more) |
| R-h | ROWS_LINE tail `.*` -> `.+` | SURVIVED, EQUIVALENT (whole files: 759 passed, 1 deselected in 112.92s (0:01:52)) | none |
| r8 | rule h int compare: ROWS value kept as text | KILLED | test_mutant_rows_fixtures[z11] |
| g2b | rule g `line.strip()` -> `.lstrip()` | KILLED | test_mutant_rows_fixtures[z19] |
| g2c | rule g `line.strip()` -> `.rstrip()` | KILLED | test_mutant_rows_fixtures[z2] |
| v-c | MUTANT_ROWS_VALUE `[0-9]*` -> `[0-9]?` | KILLED | test_mutant_rows_fixtures[z13] |
| v-d | MUTANT_ROWS_VALUE `[0-9]*` dropped | KILLED | test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c], test_mutant_rows_fixtures[d] (+6 more) |
| v-e | MUTANT_ROWS_VALUE space after `none` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+29 more) |
| v-f | MUTANT_ROWS_VALUE `\(` dropped | KILLED | test_mutant_rows_fixtures[t], test_mutant_rows_fixtures[z14] |
| r2 | MUTANT_ROWS_VALUE `\)` dropped | KILLED | test_mutant_rows_fixtures[t] |
| v-i | MUTANT_ROWS_VALUE leading `.*` of the reason | KILLED | test_mutant_rows_fixtures[z15] |
| v-j | MUTANT_ROWS_VALUE trailing `.*` of the reason | KILLED | test_mutant_rows_fixtures[z15] |
| v-k | MUTANT_ROWS_VALUE count alternative dropped | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+37 more) |
| v-l | MUTANT_ROWS_VALUE none alternative dropped | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+29 more) |
| a3b | rule c value `.strip()` -> `.lstrip()` | KILLED | test_mutant_rows_fixtures[z20] |
| a3c | rule c value `.strip()` -> `.rstrip()` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+73 more) |
| s1 | rule c value slice `len("Mutant rows:")` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check, test_shallow_elif_branch_goes_to_unchecked[timed05-shallow] (+73 more) |
| r9 | rule a column 0: `line.startswith` -> `line.lstrip().startswith` | KILLED | test_mutant_rows_fixtures[z12] |
| D-a | TABLE_DELIM leading `\\|` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| D-b | TABLE_DELIM cell leading `\s*` dropped | KILLED | test_mutant_rows_fixtures[z16], test_mutant_rows_fixtures[z17] |
| D-b2 | TABLE_DELIM cell leading `\s*` -> ` *` | KILLED | test_mutant_rows_fixtures[z17] |
| D-c | TABLE_DELIM first `:?` dropped | KILLED | test_mutant_rows_fixtures[z8] |
| r5 | TABLE_DELIM `-+` -> `-*` | KILLED | test_mutant_rows_fixtures[z10] |
| D-e | TABLE_DELIM `-+` -> `-` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| D-f | TABLE_DELIM second `:?` dropped | KILLED | test_mutant_rows_fixtures[z8] |
| r3 | TABLE_DELIM both `:?` dropped | KILLED | test_mutant_rows_fixtures[z8] |
| D-g | TABLE_DELIM cell trailing `\s*` dropped | KILLED | test_mutant_rows_fixtures[z16], test_mutant_rows_fixtures[z17] |
| D-g2 | TABLE_DELIM cell trailing `\s*` -> ` *` | KILLED | test_mutant_rows_fixtures[z17] |
| D-h | TABLE_DELIM cell closing `\\|` dropped | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| D-i | TABLE_DELIM cell group `+` -> `?` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| r4 | TABLE_DELIM trailing `\s*` dropped | KILLED | test_mutant_rows_fixtures[z9], test_mutant_rows_fixtures[z17] |
| D-j2 | TABLE_DELIM trailing `\s*` -> ` *` | KILLED | test_mutant_rows_fixtures[z17] |
| k1 | rule e walk start `k = j + 1` (0 blank lines allowed) | KILLED | test_mutant_rows_fixtures[z21] |
| k2 | rule e body start `k += 2` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| f5 | rule f repeated ids `sorted` | KILLED | test_mutant_rows_fixtures[z22] |
| r10 | rule d `len(markers) > 1` -> `> 2` | KILLED | test_mutant_rows_fixtures[x], test_mutant_rows_fixtures[x2] |
| r11 | marker ordinal `enumerate(counts, 1)` -> `0` | KILLED | test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[i], test_mutant_rows_fixtures[l] (+10 more) |
| r12 | rule f first cell `[1]` -> `[-2]` | KILLED | test_mutant_rows_fixtures[a], test_mutant_rows_fixtures[b], test_mutant_rows_fixtures[c] (+28 more) |
| h3 | rule h pairing in file order | KILLED | test_mutant_rows_fixtures[j], test_mutant_rows_fixtures[k], test_mutant_rows_fixtures[r] |
| r13 | block `continue` after the unreadable entry -> `body = ""` | KILLED | test_unreadable_06, test_unreadable_05_at_suite_check |
