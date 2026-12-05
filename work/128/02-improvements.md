# 02 Improvements - 128
## What past logs say
- logs/audit/2026-11-29-123.md E-1 (L80-L85) is the origin. The A-root mutant survives all 11 ids (L61). From an empty `c/`, the pinned command printed `git exit 0` and `0` where the right count was 2; from `a/` it printed 2 (x6, x6b). The `':/' ':!/work' ':!/logs'` form printed 2 from both `c/` and the root. A1 rated the risk low today: "agent shells reset cwd to the repo root between calls" (L84).
- Hole in the audit's own proposal: L90-L91 suggest a `[from-subdir]` id with a "`cwd=repo/"a"`-style subdir". R1 (Numbers) and A1's x6b show that `a/` gives the right count by chance, because both changes are under `a/`. A test using `a/` would pass on today's broken command. The subfolder must hold none of the changed paths, for example a new, empty `c/`.
- The audit also says to build after 122 on the same branch, because both items edit .claude/agents/i2-builder.md and tests/test_pipeline_check.py (L92-L93). L70-L72 say rule text on RULE_PATH needs the person's OK in PR review, and the PR body must quote the old and new L21.
- logs/recurring-issues.md:
  - RI-010 links 128 directly ("123 pins P1-P6; its 'from the repo root' clause untested -> 128").
  - RI-002 lists 128 as a near miss (a false 0 with exit 0).
  - RI-001: measure before asserting a `want`.
  - RI-016: show a BASE row next to the mutant rows.
  - RI-002 also says item 121 already refuses `GIT_*_PATHSPECS`. The repo knows about the pathspec env variables (scripts/check_pipeline.py L1930 `_PATHSPEC_ENV`; tests/test_pipeline_check.py L7407 `PATHSPEC_ENV_IDS`). The step-4 commands do not guard against them (see AGAINST 1).
- work/123/04-build-plan.md C3 added "from the repo root" as wording only, with the reason "the pathspec `.` and `':!work'` are read relative to the current directory". No test came with it. That is the RI-010 gap.
- tests/test_pipeline_check.py L293-L296: `_git_env()` passes all of `os.environ` through. So a `GIT_LITERAL_PATHSPECS` (or `GIT_DIR`) set in the runner's environment would also reach the fixture git commands (repo read).
- Language rotation: the last cycle (logs/research/2026-11-28.md, R2 lines for 119-123) used French, Russian and Dutch. Today's research log has no R2 lines yet. I picked German, Korean and Portuguese, none of which was used last cycle.
- Languages: full search. This is an EFFICIENCY item, but the fix rests on an outside fact: git's documented `top`/`exclude` pathspec magic and porcelain path rules. That is an external rule, so the N/A exception does not apply.
- Access note: git-scm.com was reachable through the proxy today for the translated glossary pages (zh_HANS-CN, es, ja, ko, pt_BR). The audit (L32) had found it unreachable. The de pages failed or were missing (see the table).

## 3 ways FOR
1. Option o1 fixes a known footgun at its source. A test pin (option o2) only documents it.
   - Linus Torvalds, on the git list, about `.`: he never wanted it to behave as it does, because "in a subdirectory it limits to the current subdirectory". When he types `.` he "really meant" `:(top)`. [https://lore.kernel.org/all/CA+55aFzkTZAb1vy3G5M_Nb1BeOhTiCGksUfLa+ZQtiU2x6Q=Fw@mail.gmail.com/]
   - So the cwd dependence is git's designed behaviour, not a local accident. The `top` magic is git's own remedy for it.
   - The glossary says the same in all five translations I read: zh, es, ja, ko and pt_BR (table below). `top` "makes the pattern match from the root of the working tree, even when you are running the command from inside a subdirectory" [https://raw.githubusercontent.com/git/git/master/Documentation/glossary-content.adoc].
   - Only o1 meets "Run from a subfolder gives the right count". Under o2, a subfolder run still prints a false 0 with `git exit 0` (01 F7, o2).
2. Under o1, the listed text and the existing tests stay the same. Only which paths are selected changes.
   - Porcelain v1 paths "will always be relative to the repository root" (git-status; the pt_BR translation says the same: "os caminhos exibidos sempre serão relativos à raiz do repositório") [https://git-scm.com/docs/git-status/pt_BR].
   - So the listing pasted into 05 is the same text from any cwd. The 7 existing `cwd=repo` ids should keep their counts: `:/` from the root selects what `.` selects. This is an inference from F10 + F17, and A1's x6 root run agrees.
   - The change is one constant (`LIST_CMD_123`, F4) and one sentence (L21, F3). The pins follow the constant automatically.
3. It fails closed on an old or odd git, so the existing `git exit` guard still covers it.
   - git's parser dies on an unknown short magic: `die(_("Unimplemented pathspec magic '%c' in '%s'"), ...)` in `parse_short_magic` [https://code.googlesource.com/git/+/HEAD/pathspec.c]. A git that did not know `/` or `!` would exit non-zero. 05 would then show `git exit` != 0 and I2 would stop, as 123 already requires for `--no-renames` (123/03 L132).
   - This answers 01 Open question 3 in part: an unknown magic is a loud failure, not a literal path. Caveat: the git version that added `top` is still UNVERIFIED. Whether a pre-magic git would die or read `:/` literally is UNVERIFIED (very old versions had no magic parser at all). The repo's git is 2.43.0.

## 3 ways AGAINST
1. `GIT_LITERAL_PATHSPECS` silently turns off all magic, and o1 leans on magic three times.
   - pathspec.c `parse_element_magic`: `if (elem[0] != ':' || get_literal_global()) return elem; /* nothing to do */` [https://code.googlesource.com/git/+/HEAD/pathspec.c]. git.adoc: "Setting this Boolean environment variable to true will cause Git to treat all pathspecs literally" [https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc].
   - My inference, not measured: with that variable set, `:/` becomes a literal path named `:/`. It matches nothing, so o1 would print a count of 0 with `git exit 0`. That is the RI-002 false-0 shape, and nothing would flag it.
   - Today's `.` form has the same problem in a different direction: `.` still matches, but the excludes go inert, so work/ and logs/ are over-counted (also inference).
   - So neither form is safe under this variable, and o1 changes the failure from an over-count to a false 0. The repo already refuses these variables in item 121's checker (`_PATHSPEC_ENV`), and `_git_env()` passes them through to the fixtures.
   - R3/I1 should decide whether step 4 gets an `env -u` guard, or at least a known-limit line. I2/I3 should measure the counts above (RI-001).
2. The benefit is small today, and the change costs a review of person-approved rule text.
   - A1 rated the risk low because agent shells start at the repo root (audit L84). The change rewrites i2-builder L21, which is RULE_PATH text, and it needs the person's OK in PR review with the old and new L21 quoted (audit L70-L72).
   - L21 was already reworded by 118 and by 123 (RI-010 / 123/04 C3). A third rewording means another round of pin churn.
   - It also has to wait for 122 on shared files (audit L92-L93). 122 is still at I3 FAIL r4 (RI-010 2026-11-29 note), so 128's build is blocked behind it.
   - Reasoning chain: low present risk plus a serial build dependency plus a person review means the fix is cheap in code but not cheap in pipeline time.
3. The new form is easier to get subtly wrong, and only one test shape catches the subtle errors.
   - Three magic pathspecs must each carry the `/`. Per F16 (inference), `':!work'` with `':/'` from `c/` would exclude `c/work`, not the top-level `work/`. From the root, the mistake gives the same count, so every existing id passes.
   - A bare `:` "means there is no pathspec" and "should not be combined with other pathspec" (glossary, F13). A typo from `:/` to `:` is a different, documented form.
   - Junio Hamano warns that `:/` is "the 'top' pathspec magic applied to an empty string" and that "The 'top' pathspec magic does not inherently refers to the root" [https://lore.kernel.org/all/89a2217a-dc62-47e1-96f3-94ee99f2b0d6@t-8ch.de/T/]. That is the same gap as F14: the docs never state in words that `:/` alone means the whole tree.
   - Linus calls the magic characters ones that "seem to have been chosen to be annoying on purpose" (same source as FOR 1).
   - So the `[from-subdir]` id must run from an empty `c/` and must also edit work/W and logs/L, or it misses every mutant that drops a `/` from the excludes (01 Numbers: `want` 2; excludes without `/` give 3 or 4).

## Findings by language
Random languages this cycle: German, Korean, Portuguese

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| English | FOR: `.` limiting to the cwd is a known footgun, and `:(top)` is what is "really meant". AGAINST/hole: the magic syntax is cumbersome. Hole: `GIT_LITERAL_PATHSPECS` skips magic parsing (pathspec.c `if (elem[0] != ':' \|\| get_literal_global()) return elem;`). | https://lore.kernel.org/all/CA+55aFzkTZAb1vy3G5M_Nb1BeOhTiCGksUfLa+ZQtiU2x6Q=Fw@mail.gmail.com/ ; https://code.googlesource.com/git/+/HEAD/pathspec.c | "in a subdirectory it limits to the current subdirectory" ... "seem to have been chosen to be annoying on purpose" | (English original) |
| Mandarin Chinese | FOR: the zh glossary states the top rule plainly. Hole: the zh text renders "non-exclude" as "规则之外" (outside the rules), which is a loose rendering. A reader relying on it could misread which pathspec must be positive. | https://git-scm.com/docs/gitglossary/zh_HANS-CN | "魔术词 `top`（魔术签名：`/`）使模式从工作区的根目录开始匹配，即使你从子目录内运行命令。" | "The magic word `top` (magic signature: `/`) makes the pattern match starting from the root of the working tree, even if you run the command from inside a subdirectory." |
| Spanish | FOR: same top rule. Hole: "Ver la documentación de cada comando para saber si las rutas son relativas al directorio actual o al toplevel": cwd-relativity is left to each command (F15), so the measurement, not the docs, is what pins git status's behaviour. | https://git-scm.com/docs/gitglossary/es | "La palabra mágica `top` (marca mágica: `/`) hace la comparación del patrón desde la raíz el árbol de trabajo, incluso cuando el comando se ejecuta desde el interior de un subdirectorio." | "The magic word `top` (magic mark: `/`) makes the pattern comparison from the root of the working tree, even when the command is run from inside a subdirectory." |
| Japanese | FOR: same top rule. Hole: the exclude rule only applies after a non-exclude match. If `:/` were lost (for example under literal mode), the excludes would have nothing to filter. | https://git-scm.com/docs/gitglossary/ja | "マジックワードの `top` (マジックシグネチャ: `/`) は、サブディレクトリの中からコマンドを実行した場合でも、ワーキングツリーのルートからパターンにマッチするようにします。" | "The magic word `top` (magic signature: `/`) makes the pattern match from the root of the working tree even when the command is run from inside a subdirectory." |
| German | Hole: the German glossary has no translation ("Missing `de/glossary-content.adoc`. See original version for this content."), so German readers fall back to English. Supporting point (neutral): a directory path covers that directory and all its subdirectories recursively. That is why `.` from `c/` covers only `c/`. | https://git-scm.com/docs/gitglossary/de ; https://git-scm.com/book/de/v2/Git-Grundlagen-%C3%84nderungen-nachverfolgen-und-im-Repository-speichern | "Wenn du ein Verzeichnis angibst, fügt `git add` alle Dateien in diesem Verzeichnis und allen Unterverzeichnissen rekursiv hinzu." | "If you give a directory, `git add` adds all files in that directory and all subdirectories recursively." |
| Korean | FOR: same top rule. Hole: the ko text says "현재 작업 중인 디렉토리 내에서" (inside the directory you are currently working in) where the English says "from inside a subdirectory". The ko exclude entry is untranslated English. Use the English glossary as the authority. | https://git-scm.com/docs/gitglossary/ko | "매직 워드인 `top`(매직 시그니처: `/`)는 패턴이 작업 트리의 루트부터 일치하도록 만듭니다. 이는 현재 작업 중인 디렉토리 내에서 명령을 실행하더라도 적용됩니다." | "The magic word `top` (magic signature: `/`) makes the pattern match from the root of the working tree. This applies even if you run the command inside the directory you are currently working in." |
| Portuguese | FOR: porcelain paths are always root-relative, so the 05 listing text does not depend on cwd (FOR 2). Hole: the pt_BR sentence is garbled ("Caso a configuração ... não seja respeitada"), so the meaning is clear only from the English original. | https://git-scm.com/docs/git-status/pt_BR | "Caso a configuração da variável `status.relativePaths` do usuário não seja respeitada; os caminhos exibidos sempre serão relativos à raiz do repositório." | "In case the user's `status.relativePaths` setting is not respected; the paths shown will always be relative to the repository root." |

## Holes to watch out for (summary)
- The `[from-subdir]` cwd must be a new, empty folder (`c/`), not `a/`. The audit's own L90-L91 suggestion (`repo/"a"`-style) would pass on today's broken command, because both changes live under `a/`.
- The `[from-subdir]` case must also edit work/W and logs/L. Otherwise mutants that drop the `/` from `':!/work'` or `':!/logs'` survive, because from the root they give the same count (F16, inference; I2/I3 measure).
- `GIT_LITERAL_PATHSPECS` (and the other `GIT_*_PATHSPECS`) changes both forms silently. Under o1 the inferred result is a false 0 with `git exit 0`. `_git_env()` passes the runner's environment through. Decide on an `env -u` guard or a stated limit. The counts are UNVERIFIED, so measure them.
- Pin and mutate the L21 phrase only, never bare "from the repo root" (also in L25, run-item L17, check_pipeline.py; F2). Under o1, add a negative pin so the old `-- . ':!work' ':!logs'` is gone from the i2 text.
- A bare `:` is "no pathspec" and must not be combined with others (F13). A `:/` to `:` typo is a distinct form, and a mutant for it is cheap to add.
- `:/` alone meaning "whole tree" rests on top + empty pattern. The docs do not say it in words (F14; Junio's note). Re-measure on the build head rather than relying on A1's 2.43.0 run alone.
- The git version that added `top` is UNVERIFIED. pathspec.c dies on an unknown short magic (fail closed under the `git exit` guard), but whether a very old, pre-magic git would treat `:/` literally is UNVERIFIED.
- Build order: after 122 on the shared files (audit L92-L93). RULE_PATH text needs the person's OK in PR review.

Log fields: 3 for / 3 against | languages: English, Mandarin Chinese, Spanish, Japanese, German, Korean, Portuguese
