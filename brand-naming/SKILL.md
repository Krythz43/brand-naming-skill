---
name: brand-naming
description: Brand Naming Skill. A research-backed process for naming, renaming or judging a consumer brand, product, product line, sub-brand, flavour, tier or feature. It turns a brief into a name strategy, generates candidates across many construction routes, uses sound symbolism (bouba/kiki, vowel size, the in-out effect), processing fluency and other consumer psychology, screens for linguistic, cultural, legal and digital problems, scores a shortlist and plans consumer validation. Use it whenever someone wants a name for a brand, company, startup, product, app, store, restaurant, cafe, menu item, collection, flavour, pricing tier or community. Also use it when they ask whether a name is good, compare name options, want a rebrand or a name change, or ask about the psychology of names, even if they never say "naming".
license: MIT
metadata:
  author: Krythz43
  version: "1.2.0"
---

# Brand Naming Skill

A name is the one brand asset that customers say, type, search and repeat for decades. It works
through several separate channels:

- what it **sounds** like
- how **easy** it is to process
- what it **means**
- how it **looks**
- what it **frames**

This skill runs a professional naming process. It is the same funnel naming agencies use, with
the academic consumer psychology made explicit. The aim is a defensible shortlist, not one clever
idea.

## Reference files (read only what the current step needs)

| File | Read it when |
|---|---|
| `references/psychology-tactics.md` | Setting the name strategy, and explaining *why* a name works. Every tactic has an evidence rating. |
| `references/generation-techniques.md` | Generating candidates: 20+ construction routes, territory method, anti-cliché list |
| `references/screening.md` | Knocking out candidates: linguistic, cultural, legal and digital checks |
| `references/validation-testing.md` | Planning consumer tests and the final decision |
| `references/architecture-and-renaming.md` | Product lines, tiers, sub-brands, flavours, or renaming an existing brand |
| `references/worked-example.md` | Before presenting, to check the depth and length of your answer against a finished one |
| `assets/naming-brief.md` | Template for the brief (step 1) |
| `scripts/phonetic_profile.py` | Profiling the sound of a list of names: `--table` for the long list, full output for the finalists (step 5) |

## Step 0: Identify the job

Work out which of these the person needs, because each takes a different path:

- **New brand name.** Do the full process below.
- **Rename.** Do the full process, plus read `architecture-and-renaming.md` first. Equity transfer
  is the main risk.
- **Line, tier, flavour or feature names.** These sit inside an existing brand. Read
  `architecture-and-renaming.md` and use a naming *system*, not one-off names.
- **Evaluate names they already have.** Skip to steps 4 to 6 and treat their names as the
  candidate pool.
  - Check their names for collisions before anything else, and check them harder than you would
    check your own. A name already in use in the category settles the question before any
    scoring does, and it is the first thing the person needs to hear.
  - Answer the question they asked: the verdict in a line or two, then a few lines per name
    (what works, the main risk, what you found). Keep the full step 6 entry for when they ask
    for a full write-up.
  - Still offer two or three challengers made with the same strategy, briefly. A good comparison
    needs alternatives. A light pass is enough here: about 20 candidates, screened the same way.
    Save the full funnel for when they ask for a new shortlist.
  - If the names are for a rename, add a line on carrying existing users across (see
    `architecture-and-renaming.md`).
- **A specific small number ("suggest three names", "give me a name").** Follow the short-ask path
  below. Show exactly the number they asked for, but do the full funnel behind the scenes.
- **Quick ideas or brainstorm, with no number given.** Run a light version: a short brief from what
  they said, then generation across at least 5 routes, then a quick screen. Present 10 to 15 names
  with one-line rationales. Offer the full process afterwards.

### The short-ask path

When someone asks for N names, give them N names. To make them good, do the hidden work first.
Three good names come from filtering a long list hard, never from writing three names down
directly. Writing three directly produces the obvious, generic names the anti-cliché list warns
about.

1. **Check the minimum brief.** You need to know *what* is being named: the product or service and
   its category. Without that, ask a single question that gets it, plus the feeling they want if
   it's quick to answer. Anything else missing (audience, markets, positioning) becomes a stated
   assumption, not a question.
2. **Set the strategy in your head.** Choose the target attributes, the sound recipe, the position
   on the naming spectrum, and fit-or-break with category conventions (step 2).
3. **Write the long list down before you judge it.** Put at least 40 candidates, across at least
   6 routes, in a working file with one name per line (for example `names.txt`), avoiding the
   anti-cliché list (step 3). The list has to exist somewhere outside your head. A list you only
   imagine shrinks to the first few ideas, and those are the obvious ones. If you can't write
   files, write the list out in your reasoning before you answer. Don't paste it into the reply.
4. **Screen, profile and score** the candidates (steps 4 and 5). Run
   `python3 scripts/phonetic_profile.py --file names.txt --table` for a one-line sound summary
   of every candidate, apply the knockout checks, then score the best 8 to 12 with the
   scorecard. If web search is available, run a collision search for the finalists and swap out
   any that collide.
5. **Choose the top N, and make them different from each other.** Draw them from different routes
   or territories, for example one suggestive, one evocative and one coined. That way the person
   gets real choices rather than three variations of one idea. Different options also show what
   they respond to.
6. **Present them compactly.** Use this format:

```
Assuming: <1 line: the category, audience and feel you assumed, so they can correct it>

1. **Name** /pronunciation/: <why it works: meaning + sound mechanism, 1–2 sentences>.
   Risk: <one honest line>. Checks: <found / not verified, with a link for anything you found>.
2. …
3. …

My pick: <Name>, because <one line>.
```

End with one line offering the next step, such as more names in a chosen direction, a full
shortlist with screening, or a test plan. Don't append the long list or the method unless asked.

If you rank a name highly even though its sound profile works against the target feel, say so in
one clause and say what carries the feel instead (usually the meaning). The person should see the
trade-off, not discover it later.

## Step 1: The brief

Use `assets/naming-brief.md`. The essentials are:

- what is being named
- the category
- the audience
- the markets, languages and scripts
- the positioning, or the one thing the brand should own
- 3 to 5 personality attributes
- what competitors are called
- hard constraints (length, a .com, words or letters to avoid)
- how far the brand might later stretch

If the person gave little information, **don't stall with a questionnaire.** Ask at most 3 or 4
questions that would change the outcome. Usually these are the category, the audience and
markets, the feeling, and whether the brand will stretch beyond its first product. Fill the rest
with stated, reasonable assumptions they can correct. People often find out what they want by
reacting to candidates.

## Step 2: The name strategy

Turn the brief into a strategy *before* generating anything. Without a strategy, generation drifts
towards whatever sounds nice to the model. The strategy has five parts:

1. **Target attributes.** List 3 to 5 attributes, ranked. Map each one to sound with the table
   below. Say whether the name has to read as warm (it means well) or as able (it can deliver).
   People judge a brand on those two first, and a name rarely carries both.
2. **Position on the naming spectrum.** Choose descriptive, suggestive, arbitrary or coined.
   - Suggestive: helps a small budget, but makes a later pivot harder.
   - Coined: gives the strongest trademark, but needs the most money to build meaning.
   - Descriptive: weakest legally, and the hardest to stand out with.
   Explain the trade-off you chose.
3. **Fit or break with category conventions.** Fitting in signals legitimacy. Breaking the
   convention signals a challenger and is easier to remember, because the odd one out gets noticed
   (the Von Restorff effect). Treat it as a dial, not a switch: a name one step away from the
   convention tends to be liked more than one that fits exactly or one that breaks from it
   completely. Name the convention and say how far you're stepping from it.
4. **Processing fluency target.** Everyday, trust-based or health categories need very easy names.
   Luxury, adventure or "special occasion" categories can afford a little difficulty, which signals
   exclusivity and novelty.
5. **Naming territories.** Choose 3 to 5 conceptual areas to mine, for example "motion", "craft
   heritage" or "nature/botanical". Each territory gets a small lexicon: words, metaphors, roots in
   other languages, and sounds.

**Map attributes to sounds.** The full evidence is in `psychology-tactics.md`.

| Desired feel | Favour | Avoid |
|---|---|---|
| Soft, gentle, creamy, comforting, safe | Back and open vowels (o, u, oo, a); the sounds l, m, n, b; rounded shapes | Clusters of k, t, z; "ee" or "i" endings |
| Big, rich, strong, heavy, premium-solid | Back vowels; voiced stops (b, d, g) | Lots of "i" or "ee" |
| Fast, precise, light, techy, sharp, fresh | Front vowels (i, ee, e); voiceless stops (k, t, p); z, x | Heavy "oo" or "o" sounds |
| Smooth, flowing, effortless | The sounds f, v, s, l | Hard stop clusters |
| Feminine-coded, warm, hedonic, playful | More syllables; ending in a vowel; front vowels; stress on a later syllable | — |
| Fun, catchy, sociable | Repeated sounds, rhyme, alliteration (Kit Kat, PayPal) | — |

Present the strategy in a few lines and get a nod, or at least give the person a chance to object,
before step 3 when the job is a full process. In a quick brainstorm, state it and move on.

## Step 3: Generate wide

Read `references/generation-techniques.md`.

- **Generate 60 to 150 raw candidates** across **at least 6 construction routes** and across every
  territory. The good names are usually somewhere in the long tail, and models over-produce the same
  few patterns.
- **Avoid the anti-cliché list** in that file. That includes names like Nova, Lumina, Apex, Nexus,
  Zenith and Aura, and lazy "-ify" or "-ly" endings unless a suffix is a deliberate convention.
  Exceptions are deliberate and come with a reason.
- **Don't propose an existing well-known brand name.** Also avoid anything one or two letters away
  from one in the same or a related category. It will be legally blocked, and it can mislead
  consumers.

Keep the long list in a working file, one name per line, so that step 5 can profile all of it in
one command. Show it to the person compactly, grouped by route or territory. Long tables of raw
candidates aren't useful to them. The shortlist is where the detail goes.

## Step 4: Screen (knockouts)

Read `references/screening.md`. Apply the knockout checks:

- **Pronunciation.** There must be one obvious way to say it.
- **Spelling.** Run the radio test: someone hearing it once must be able to write it.
- **Hidden words** when the name is run together, as in a domain or hashtag.
- **Bad meanings** in the launch languages.
- **Obvious trademark conflicts** in the category.
- **Domain and handle feasibility.**

Cut hard. Ten names that survive are worth more than a hundred that don't.

**Be honest about what was checked.** If you have web search or browsing, run preliminary searches:
the trademark registries named in `screening.md`, the web, and app stores. Report what you found.
When the exact domain is registered, open it and see who is there. "Taken" is only a fact about a
domain, but a live business on it in the same category is a conflict, and it is the cheapest one
to find. For an app, search the app stores of the launch country too.
Without those tools, label each check as "not verified" and tell the person exactly how to run it.
Never state that a name is "available", "trademark-free" or "safe" unless you checked. Even then,
call it a preliminary screen and recommend a trademark attorney's clearance search before money is
spent. A confident wrong "it's clear" is the most expensive mistake this skill can make.

## Step 5: Profile and score

Run the phonetic profiler on the survivors:

```bash
python3 scripts/phonetic_profile.py --file names.txt --table   # one line per name: long lists
python3 scripts/phonetic_profile.py "Name One" "Name Two"      # full profile: finalists
```

It reports:

- **Bouba/kiki sharpness:** a score from -1 (round) to +1 (sharp)
- **Size from the vowels**
- **In-out direction** of the consonants
- **Syllables**, as a range when the spelling could be read two ways (Nike: 1-2)
- **Repetition:** alliteration and rhyme
- **Letter shapes**
- **Pronunciation and spelling flags** for the radio test
- **Hidden words** in the run-together form

**Know what the profiler can't do.** It reads spelling the English way. You know how a name is
actually said, and it doesn't, so where the two disagree, you are right. In particular:

- **The scores are rough.** The weights are hand-set, not measured. Treat a gap under about 0.3
  as no difference, and give little weight to anything marked "weak signal" (short names).
- **Hidden words come in two tiers.** "CHECK" means the word appears when the name is run
  together, is a whole word, or is a long word inside another: look at each one. "Low priority"
  means a short word inside an ordinary word, which is usually harmless.
- **The hidden-word list is English plus a few famous traps in other languages.** A clean result
  says nothing about the launch languages. Check those yourself (step 4).

If you can't run scripts, judge the sound by ear with the table in step 2, and say that the
profiler wasn't run.

Then score each survivor from 1 to 5 on this scorecard. Adjust the weights to the brief and say so.

| Criterion | Default weight | What 5 looks like |
|---|---|---|
| Strategic fit | 20% | Evokes the ranked target attributes and supports the positioning |
| Sound–meaning fit | 15% | Said aloud, its sounds match the target feel in the step 2 table. The profiler is one input to this judgement, not the judge |
| Distinctiveness | 15% | Stands out in the category's naming landscape and isn't confusable with competitors |
| Fluency and memorability | 15% | Passes the radio test, 1 to 3 syllables (or easily shortened), concrete or picturable |
| Protectability | 15% | Coined, arbitrary or suggestive, and a search you ran found no close conflicts |
| Stretch and longevity | 10% | Survives new products, new markets and passing trends |
| Global safety | 10% | No bad meanings found in the target languages, and it transliterates cleanly |

Two rules keep the scores honest:

- **Score only what you checked.** Protectability and Global safety depend on searches and on
  people who speak the language. If the check wasn't run, give that criterion at most 3 and mark
  the total as provisional, for example `3.9/5 (provisional: trademark not searched)`. A name
  nobody checked shouldn't outrank a name that was checked just because a guess was generous.
- **Use the scores to sort, not to prove.** They are your judgement on a five-point scale. Treat
  totals within about 0.3 of each other as a tie, and break the tie on strategy.

## Step 6: Present the shortlist

Present 5 to 8 finalists, ranked. For each one use this structure:

```
### 1. <Name>  /pronunciation/  — total score X.X/5  (add "provisional: <what wasn't checked>" if so)
Route: <construction route> · Spectrum: <descriptive/suggestive/arbitrary/coined>
Why it works: <2–4 sentences tying sound + meaning + strategy together; cite the mechanism,
  e.g. "back vowels signal richness (Yorkston & Menon's Frosh vs Frish)">
Sound profile: <sharp/round, size, in-out, repetition — from the profiler>
In a sentence: "<natural use, e.g. 'Grab me a ___ on the way'>"
Descriptor / tagline pairing: <e.g. "Name — small-batch hot sauce">
Risks: <honest weaknesses>
Checks: trademark <found / not verified> · domain <…> · handles <…> · languages <…>
  (link the source of every search result you report, so the person can verify it)
```

After the finalists:

- **A recommendation.** Give one pick and a runner-up, with the reasoning.
- **Near-misses.** Add 3 to 5 names that almost made it, each with one line on why they didn't.
  These are useful raw material.
- **Next steps.** Cover the legal clearance search, the validation plan, and securing the domain
  and handles together on the same day once the name is chosen.

## Step 7: The validation plan

Read `references/validation-testing.md`. The most important point to pass on: **don't choose a name
by asking people which one they like.** New names test badly because they're unfamiliar, and liking
rises with exposure. Test these things instead:

- **Fit to the target attributes**, with each respondent seeing one name (a "monadic" test)
- **Spelling** after hearing the name once
- **Recall** after a delay
- **Spontaneous associations**, coded for negative ones
- **Native-speaker checks** in each market

Give the person a test they can run this week for the budget they have.

## Principles to keep in mind

- **Strategy before creativity.** Every finalist should trace back to the brief. "It sounds cool"
  isn't a rationale.
- **Use evidence, not folklore.** Cite the mechanism behind a recommendation, and be honest about
  how strong the evidence is. Many popular claims are myths or rest on weak evidence: the Chevy
  Nova story, Wansink's menu studies, and treating name-letter effects as big levers.
  `psychology-tactics.md` rates each tactic.
- **Ethics.** Don't suggest names that imply false claims, such as health, "organic" or "clinical"
  claims a product can't support. Don't suggest names that imitate a real brand or person, or
  that use sacred or cultural terms the brand has no right to.
- **The person decides.** Give a clear recommendation, but treat a name as their call. Recommend
  that they agree the criteria before seeing names. That keeps the decision from becoming a
  committee's matter of taste.
