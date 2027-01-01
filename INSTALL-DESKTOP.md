# Using the Brand Naming Skill on desktop

This guide covers the **Claude desktop app** (Mac and Windows) and **Claude Code** on your
computer. It takes about 3 minutes.

---

## Option A: Claude desktop app

### 1. Get the app and sign in
- Download Claude for Mac or Windows from **claude.ai/download** and install it.
- Sign in with your Claude account.

### 2. Turn on code execution (required for skills)
- Click your name or initials (bottom left) → **Settings** → **Capabilities**.
- Turn on **Code execution and file creation**. Some versions call it **Create and edit files**.
- On a **Team or Enterprise** account, an owner may have to allow skills first, under
  *Organization settings → Plugins & skills*. If you can't see the option, ask them.

### 3. Download the skill
- On this GitHub page, click **`brand-naming.zip`** in the file list, then click the **Download**
  button (the ↓ icon, top right of the file view). You can also get it from the **Releases** page.
- **Don't unzip it.** Claude wants the .zip file itself.

### 4. Upload it to Claude
- In the desktop app's sidebar, click **Plugins** → **Add** → **Upload**, and choose
  `brand-naming.zip`.
- If your sidebar shows **Customize** instead: **Customize → Skills → + → Upload a skill**.

### 5. Switch it on
- Find **brand-naming** in your skills list and make sure its toggle is **on**.

### 6. Use it
Start a **new chat** and ask naturally. For example:

> Suggest three names for my cold brew coffee brand, sold in cans at gyms in India, aimed at
> people in their 20s.

> We're renaming our fintech app "PayEasy" because of a trademark conflict. Here are 4 options.
> Which is strongest?

> Name the 3 pricing tiers and 5 seasonal flavours for our oat-milk ice cream line.

Claude uses the skill automatically when you ask about naming. If it doesn't, say *"use the Brand
Naming skill"*.

**Tip:** Skills belong to your Claude account. Once uploaded, the skill also works at claude.ai in
the browser when you sign in with the same account.

---

## Option B: Claude Code (terminal or the desktop app's Code tab)

**As a plugin** (Claude Code 2.1.275 or later), type this in Claude Code:

```
/plugin install brand-naming --marketplace Krythz43/brand-naming-skill
```

On older versions, run `/plugin marketplace add Krythz43/brand-naming-skill` first, then
`/plugin install brand-naming@brand-naming-skill`.

**Or by hand.** Download `brand-naming.zip`, then:

**Mac / Linux:**
```bash
mkdir -p ~/.claude/skills
unzip brand-naming.zip -d ~/.claude/skills/
```

**Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Expand-Archive brand-naming.zip -DestinationPath "$env:USERPROFILE\.claude\skills"
```

You should end up with `~/.claude/skills/brand-naming/SKILL.md`. Start a new Claude Code session
and run `/skills` to check that it's listed.

If you already uploaded the skill to your Claude account (Option A), recent versions of Claude
Code can sync it automatically when you sign in with the same account.

---

## Optional: run the sound profiler yourself

The skill includes a small script that profiles how names sound. It needs Python 3 and nothing
else:

```bash
python3 brand-naming/scripts/phonetic_profile.py "Name One" "Name Two" "Name Three"
python3 brand-naming/scripts/phonetic_profile.py --file names.txt --table   # one line per name
```

It reports whether each name sounds round or sharp (bouba/kiki), whether its vowels feel small or
big, the in-out effect, sound repetition, likely pronunciation or spelling problems, and hidden
words to check. It guesses from spelling, so it gives a syllable range when a name could be read
two ways (Nike: 1-2), and its hidden-word list is English plus a few famous traps in other
languages.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| No upload option, or skills missing | Turn on code execution (step 2). On Team or Enterprise, ask your owner to enable skills. |
| "Missing required SKILL.md" | You uploaded an unzipped or re-zipped folder. Upload the original `brand-naming.zip`. |
| Claude doesn't seem to use the skill | Check the toggle is on, start a **new** chat, or say "use the Brand Naming skill". |
| The script can't run | Code execution is off. Claude can still name things, but it skips the sound profiling. |

---

**Note:** The skill runs only preliminary trademark and domain searches. It is not legal advice.
Have a trademark attorney run a full clearance search before you commit to a name.
