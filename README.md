# Brand Naming Skill for Claude

[![Latest release](https://img.shields.io/github/v/release/Krythz43/brand-naming-skill)](https://github.com/Krythz43/brand-naming-skill/releases/latest)
[![Checks](https://github.com/Krythz43/brand-naming-skill/actions/workflows/check.yml/badge.svg)](https://github.com/Krythz43/brand-naming-skill/actions/workflows/check.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

A Claude skill that names your brand, product, startup or app. Every name comes with why it
works, one honest risk, and what was and wasn't checked.

**[Download brand-naming.zip](https://github.com/Krythz43/brand-naming-skill/releases/latest/download/brand-naming.zip)**
and upload it to Claude, or install it in Claude Code with one command. It is free and
MIT-licensed. [Install steps](#install) are below.

## What you get

Ask "suggest three names for my cold brew brand" and Claude does the work a name generator
skips:

1. Writes a long list of 40 or more candidates, built in at least 6 different ways: real words,
   blends, foreign words, coined names, phrases and more.
2. Profiles how each name sounds with a small script: round or sharp, big or small, easy or hard
   to say.
3. Cuts names that are hard to spell after one hearing, hide a rude word when run together, or
   mean something bad in a launch language.
4. Searches the web, app stores and trademark listings for the finalists when it has web
   search, and marks each check "not verified" when it doesn't.
5. Gives you exactly three names and one pick.

One name from a test run, for a cold brew sold in gyms in India:

> **Prepone** /pree-POHN/: the word Indian English invented, meaning to bring something
> forward. Here it is your energy, moved to before the workout. "Pre" hints at pre-workout, it
> works as a verb ("prepone it"), and it needs no Hindi. Its sound is neutral, so the joke
> carries the energy, not the phonetics.
> Risk: on its own it says neither coffee nor gym, so the can has to say "cold brew" loudly.
> Checks: web search found no drink, café or nutrition brand called Prepone, and a third-party
> listing of the Indian register showed no PREPONE mark. prepone.com and prepone.in are
> registered and parked for sale; I found no registration for drinkprepone.com or
> drinkprepone.in. Register itself and handles not verified.

## What you can ask

- "Suggest three names for my cold brew coffee brand, sold in cans at gyms in India."
- "Name my oat-milk ice cream brand, playful but premium, launching in the UK."
- "We're renaming our fintech app because of a trademark conflict. Here are 4 options. Which
  is strongest?"
- "Name the 3 pricing tiers and 5 seasonal flavours for our ice cream line."
- "Is Lumina a good name for a skincare brand?"
- "I need a company name for a B2B invoicing startup. Must work in English and Spanish."

It covers brand, company, startup, product, app, store, restaurant and cafe names, plus product
lines, sub-brands, flavours, pricing tiers, features and renames.

## Install

### Claude on the web and the desktop app

1. Download
   **[brand-naming.zip](https://github.com/Krythz43/brand-naming-skill/releases/latest/download/brand-naming.zip)**.
   Don't unzip it.
2. In Claude, open **Settings → Capabilities** and turn on **code execution / file creation**.
   Skills need it.
3. Upload the zip: **Plugins** in the sidebar (or claude.ai/plugins) → **Add** → **Upload**. On
   some accounts this is **Customize → Skills → + → Upload a skill**.
4. Make sure the skill is toggled **on**, then start a new chat and ask for a name.

Team and Enterprise accounts may need an owner to allow skill uploads first. The
**[desktop guide](INSTALL-DESKTOP.md)** has the same steps in more detail.

### Claude Code

As a plugin, on Claude Code 2.1.275 or later:

```
/plugin install brand-naming --marketplace Krythz43/brand-naming-skill
```

On older versions, add the marketplace first:

```
/plugin marketplace add Krythz43/brand-naming-skill
/plugin install brand-naming@brand-naming-skill
```

Or copy the skill folder in by hand:

```bash
curl -L -o brand-naming.zip https://github.com/Krythz43/brand-naming-skill/releases/latest/download/brand-naming.zip
unzip brand-naming.zip -d ~/.claude/skills/
```

### Other agents

The skill is a folder with a `SKILL.md` file, which is the open Agent Skills format. The
[`skills`](https://github.com/vercel-labs/skills) installer can add it to other agents that
read that format:

```bash
npx skills add Krythz43/brand-naming-skill
```

It has only been tested in Claude.

## What's inside

| File (in `brand-naming/`) | Purpose |
|---|---|
| `SKILL.md` | The naming process: brief, strategy, candidates, screening, scoring, shortlist, test plan |
| `references/psychology-tactics.md` | 52 consumer-psychology tactics, each rated for how strong the evidence is |
| `references/generation-techniques.md` | 22 ways to build a name, a bank of word roots, an anti-cliché list |
| `references/screening.md` | Checks that rule a name out: language, culture, trademark, digital |
| `references/validation-testing.md` | How to test names with real people (hint: don't ask which they like) |
| `references/architecture-and-renaming.md` | Product ranges, pricing tiers, flavours, renaming |
| `references/worked-example.md` | One short ask worked from start to finish, to show the depth and length of a good answer |
| `assets/naming-brief.md` | A brief template |
| `scripts/phonetic_profile.py` | Profiles how names sound: round vs. sharp, vowel size, in-out effect, hidden words. It guesses from spelling, so treat it as a second opinion |
| `evals/` | Four test cases with their pass criteria. Not part of the zip |

## Evals

Does the skill do better than Claude with no skill? Each of four test prompts was run twice on
Claude Fable 5.2, once with the skill and once without. A separate Claude then graded the
replies against checks written before the runs, without being told which reply was which.

| Test prompt | Checks passed with the skill | Without |
|---|---|---|
| Three names for a cold brew brand | 9 of 9 | 7 of 9 |
| Which of four rename options is strongest? | 8 of 8 | 6 of 8 |
| Name 3 pricing tiers and 5 seasonal flavours | 8 of 8 | 8 of 8 |
| "i need a name for my startup" | 4 of 4 | 4 of 4 |
| **Total** | **29 of 29** | **25 of 29** |
| Average tokens per run | 170,000 | 77,000 |
| Average time per run | 12.6 minutes | 4.1 minutes |

What the results say:

- **The skill adds coverage, not better names.** The four checks Claude failed without it were
  all about what the reply left out: stated assumptions, a written long list, challenger names,
  and a plan for moving users across a rename. On the cold brew prompt both runs picked two of
  the same three names.
- **Two of the four tests show no difference.** Claude handles tiers, flavours and a vague ask
  well on its own.
- **The checks missed the biggest difference, and it went against the skill.** On the rename
  prompt the skill run said no Indian company called Kashly turned up and ranked Kashly first.
  The run without the skill found a live Indian finance app of that name.
- **The skill costs more.** It used about twice the tokens and three times the time. Its replies
  were also longer, at worst 1,760 words against 513 on the rename prompt.

**After that first run** the skill was changed to check the person's own names for collisions
before anything else, and to open any exact-match domain that is already registered. Two checks
were added to the rename test: the reply finds the Kashly conflict, and it is 900 words or
fewer. On those ten checks the first skill run and the no-skill run both score 8. The changed
skill was then run once more on that prompt:

- It found the Kashly trademark and app and led with them, and the reply fell from 1,760 words
  to 1,093.
- It still scored 8 of 10. It was over the length check, and it dropped the plan for moving
  users across.
- It took 32 minutes and 336,000 tokens, more than any other run.

Two small changes made after that re-run have not been tested: a lighter pass for challenger
names, and one line on the transition when the names are for a rename.

Read these numbers as a first look, not proof: one run per test, one model, checks written by
the person editing the skill, and a grader whose web search covers India thinly. One working
file also gave away which run it came from, so the grading was not fully blind.

The test cases are in [`brand-naming/evals/`](brand-naming/evals), one folder per test, with
the prompt and one file per check. The layout is the one `claude plugin eval` reads, so from
`brand-naming/` you can run `claude plugin eval . --allow-tools Bash Write Edit` in Claude Code.
That starts real, billed model runs. The table above came from the same prompts run by hand
through subagents, not from that command.

## Working on the skill

```bash
python3 -m unittest discover -s tests -v   # regression tests for the sound profiler
python3 tools/build_zip.py                 # rebuild brand-naming.zip after any change
python3 tools/build_zip.py --check         # confirm the zip matches the folder
```

A GitHub Action runs the tests and the zip check on every push.

## Questions

**Is this a brand name generator?**
It generates names and then screens them. You get a short list with reasons, risks and check
results, where a generator gives you a long list to sort out yourself.

**Does it check trademarks and domains?**
It runs first-pass searches when Claude has web search: the web, app stores, trademark listings
and the exact domain. It reports what it found and marks everything else "not verified". It is
told never to call a name available unless it searched. This is not a legal clearance.

**Which Claude does it work with?**
Claude on the web, the Claude desktop app and Claude Code. The sound profiler needs code
execution. Without it Claude still names things and says the profiler was not run.

**Does it work for names in other languages?**
The profiler reads English-style spelling and knows a few famous traps in other languages, such
as "mist" in German. For each launch language the skill asks for a check by a native speaker.

**Is it better than asking Claude with no skill?**
Partly. See [Evals](#evals): in four tests it passed 29 of 29 checks against 25 of 29 without
it, the names it picked were much the same, and it used about twice the tokens.

**What does it cost?**
Nothing. The skill is free and MIT-licensed. It runs on your own Claude plan.

## Licence

MIT. Free to use, modify and share, with credit. See [LICENSE](LICENSE). Changes are listed in
the [changelog](CHANGELOG.md).

## Important

The skill runs only preliminary trademark and domain searches. It is **not legal advice**. Have
a trademark attorney run a full clearance search before you commit to a name.
