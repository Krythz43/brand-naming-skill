# Changelog

## 1.2.0 (1 January 2027)

- **Three more tactics**, with sources checked: moderate incongruity (a name one step from the
  category's habit beats one that fits exactly or breaks completely), warmth and competence (the
  two things people judge a brand on first), and writing systems (design the written form in
  each script as part of the name). The strategy step now uses all three.
- **README redesigned:** three illustrations, a badge row, and about a third of the words. The
  eval write-up moved to `docs/evals.md`.
- **npm package:** `npx brand-naming-skill` copies the skill into Claude Code.

## 1.1.0 (1 January 2027)

- **Sound profiler rewritten.** Syllables come out as a range when the spelling could be read
  two ways (Nike: 1-2). Accented letters are kept. Hidden words are sorted into "check" and
  "low priority", with a few well-known traps in other languages. A `--table` mode profiles a
  long list in one command. 20 regression tests.
- **Short asks write the long list to a file** before filtering it, so the list really exists.
- **Scorecard rules.** Sound fit is Claude's judgement, with the profiler as one input. A
  criterion that was not checked scores at most 3, and the total is marked provisional.
- **Judging names you already have.** Collisions are checked first, and the exact domain is
  opened when it is registered. The answer leads with the verdict.
- **Evidence fixes** in `psychology-tactics.md`: the feminine-name finding (Pogacar et al. 2021),
  a replication caveat on Song and Schwarz (2009), and the Turnwald label figures.
- **More trademark classes** in `screening.md`: 14, 18, 28, 36 and 42.
- **New:** a worked example, four eval cases, an Evals section in the README, a script that
  rebuilds and checks the zip, and a GitHub Action.
- **Install:** a Claude Code plugin marketplace file, and the skill is found by
  `npx skills add`.

## 1.0.0 (31 December 2026)

First release.
