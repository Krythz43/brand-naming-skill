# Brand Naming Skill for Claude

A research-backed naming skill for Claude. It turns a short brief into a name strategy, generates
candidates in more than 20 different ways, and uses consumer psychology: bouba/kiki sound
symbolism, vowel size, ease of pronunciation, framing and more. It then screens names for
linguistic, cultural, trademark and domain problems, scores a shortlist, and plans a simple
consumer test.

Ask "suggest three names for my cold brew brand" and you get three distinct, reasoned names.
Ask for a full naming project and you get the whole process.

## Install in Claude (web or desktop)

Using the desktop app or Claude Code? Follow the step-by-step **[desktop guide](INSTALL-DESKTOP.md)**.

1. Download **[`brand-naming.zip`](brand-naming.zip)** from this repository (open it and click
   **Download**) or from the [Releases](../../releases) page. Don't unzip it.
2. In Claude, open **Settings → Capabilities** and turn on **code execution / file creation**.
   This is required for skills.
3. Upload the skill:
   - **Plugins** in the sidebar (or claude.ai/plugins) → **Add** → **Upload**, then choose the
     zip. On some accounts this is **Customize → Skills → + → Upload a skill**.
4. Make sure the skill is toggled **on** under your skills.
5. Start a new chat and ask for a name, for example "Name my oat-milk ice cream brand, playful
   but premium, launching in the UK."

Team and Enterprise accounts may need an owner to allow skill uploads first.

## Install in Claude Code

```bash
unzip brand-naming.zip -d ~/.claude/skills/
```

## What's inside

| File (in `brand-naming/`) | Purpose |
|---|---|
| `SKILL.md` | The naming process: brief, strategy, candidates, screening, scoring, shortlist, test plan |
| `references/psychology-tactics.md` | About 45 tactics, each rated for how strong the evidence is |
| `references/generation-techniques.md` | 22 ways to build a name, a bank of word roots, an anti-cliché list |
| `references/screening.md` | Checks that rule a name out: language, culture, trademark, digital |
| `references/validation-testing.md` | How to test names with real people (hint: don't ask which they like) |
| `references/architecture-and-renaming.md` | Product ranges, pricing tiers, flavours, renaming |
| `assets/naming-brief.md` | A brief template |
| `scripts/phonetic_profile.py` | Profiles how names sound: round vs. sharp, vowel size, in-out effect, hidden words |

## Licence

MIT. Free to use, modify and share, with credit. See [LICENSE](LICENSE).

## Important

The skill runs only preliminary trademark and domain searches. It is **not legal advice**. Have
a trademark attorney run a full clearance search before you commit to a name.
