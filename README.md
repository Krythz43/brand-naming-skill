# Brand Naming Skill for Claude

[![Release](https://img.shields.io/github/v/release/Krythz43/brand-naming-skill?label=release&color=2F4BFF&labelColor=15171C)](https://github.com/Krythz43/brand-naming-skill/releases/latest)
[![Checks](https://img.shields.io/github/actions/workflow/status/Krythz43/brand-naming-skill/check.yml?label=checks&labelColor=15171C)](https://github.com/Krythz43/brand-naming-skill/actions/workflows/check.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-2F4BFF?labelColor=15171C)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-FFC93C?labelColor=15171C)](brand-naming/SKILL.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-FFC93C?labelColor=15171C)](#install)
[![npx skills add](https://img.shields.io/badge/npx-skills%20add-FFC93C?labelColor=15171C)](#install)

**Ask Claude for a name. Get the reason, the risk and what was checked.**

**[Download brand-naming.zip](https://github.com/Krythz43/brand-naming-skill/releases/latest/download/brand-naming.zip)**
and upload it to Claude. Or [install it in Claude Code](#install).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/hero-dark.svg">
  <img src="docs/img/hero-light.svg" alt="A round yellow shape and a spiky blue shape. One of these is called Bouba. The other is Kiki." width="880">
</picture>
</p>

Most people agree which is which. Sound is one of 55 tactics the skill draws on, each rated for
its evidence.

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/cut-dark.svg">
  <img src="docs/img/cut-light.svg" alt="49 names written, 46 cut with a reason for each, and 3 kept: Lodger, Grow Slow and Olmo." width="880">
</picture>

Claude writes a long list, cuts it hard, and hands you the few that survive.

## What you get back

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/card-dark.svg">
  <img src="docs/img/card-light.svg" alt="A finished name, Lodger, with four parts labelled: why it works, one risk, what was checked, and what was not." width="880">
</picture>

The same four parts for every name.

## Ask it

- "Three names for my cold brew brand."
- "Which of these four names is strongest?"
- "Name our three pricing tiers and five flavours."
- "Is Lumina a good name for a skincare brand?"

## Install

**Claude on the web or desktop.** Download
[brand-naming.zip](https://github.com/Krythz43/brand-naming-skill/releases/latest/download/brand-naming.zip), turn on
code execution in Settings, then go to Plugins → Add → Upload.
[Step by step](INSTALL-DESKTOP.md).

**Claude Code**

```
/plugin install brand-naming --marketplace Krythz43/brand-naming-skill
```

**Other agents that read `SKILL.md`**

```bash
npx skills add Krythz43/brand-naming-skill
```

## Does it beat plain Claude?

Partly. In four tests it passed 29 of 29 checks and plain Claude passed 25. The names were much
the same, and it used about twice the tokens. [Full results](docs/evals.md).

<details>
<summary>What's in the folder</summary>

| File (in `brand-naming/`) | Purpose |
|---|---|
| `SKILL.md` | The naming process: brief, strategy, candidates, screening, scoring, shortlist, test plan |
| `references/psychology-tactics.md` | 55 consumer-psychology tactics, each rated for how strong the evidence is |
| `references/generation-techniques.md` | 22 ways to build a name, a bank of word roots, an anti-cliché list |
| `references/screening.md` | Checks that rule a name out: language, culture, trademark, digital |
| `references/validation-testing.md` | How to test names with real people (hint: don't ask which they like) |
| `references/architecture-and-renaming.md` | Product ranges, pricing tiers, flavours, renaming |
| `references/worked-example.md` | One short ask worked from start to finish, to show the depth and length of a good answer |
| `assets/naming-brief.md` | A brief template |
| `scripts/phonetic_profile.py` | Profiles how names sound: round vs. sharp, vowel size, in-out effect, hidden words. It guesses from spelling, so treat it as a second opinion |
| `evals/` | Four test cases with their pass criteria. Not part of the zip |

</details>

<details>
<summary>Questions</summary>

**Is this a brand name generator?**
It generates names, then screens them. You get a short list, not a long one to sort yourself.

**Does it check trademarks and domains?**
A first pass, when Claude has web search. It says what it found and marks the rest "not
verified". It is not a legal clearance.

**What can it name?**
Brands, companies, startups, products, apps, shops, restaurants, product lines, flavours,
pricing tiers and features. It also judges names you already have, and handles renames.

**Which Claude does it work with?**
Claude on the web, the desktop app and Claude Code. The sound scoring needs code execution.
Without it Claude still names things and says the scoring was skipped.

**Other languages?**
The sound scoring reads English-style spelling. For each launch language the skill asks for a
check by a native speaker.

**What does it cost?**
Nothing. It runs on your own Claude plan.

</details>

---

MIT licence. [Changelog](CHANGELOG.md). [Working on the skill](CONTRIBUTING.md).

Not legal advice. Have a trademark attorney clear a name before you commit to it.
