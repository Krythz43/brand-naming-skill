# Worked example: a short ask, start to finish

Use this to check the depth and length of your own answer. **Don't reuse these names or their
wording.** They were made for one brief, and a name that fits this brief is wrong for the next
one.

## Contents
1. The ask
2. The working (the person doesn't see this)
3. The reply (the person sees only this)
4. The same pick as a full shortlist entry
5. What to notice

---

## 1. The ask

> give me three names for a houseplant subscription box

The category is clear, so there is nothing to ask. Everything else becomes a stated assumption.

## 2. The working

**Strategy, in four lines.**
- Attributes, ranked: gentle and nurturing, easy for a beginner, a little playful.
- Sound: round. Back vowels and l, m, n, b. Avoid hard clusters.
- Spectrum: suggestive or arbitrary. A small brand can't afford an empty coined name.
- Convention: plant brands lean on leaf, bloom, sprout and root. Break it.

**Long list.** 49 names in `names.txt`, one per line, across 14 routes. An excerpt:

```
# arbitrary real word        # rhyme / repetition       # foreign word
Lodger                       Grow Slow                  Olmo
Houseguest                   Pot Spot                   Hoja
Stowaway                     Tend and Mend              Blad
# compound                   # phrase                   # clipping
Sillmate                     Hello Frond                Monty
Leafpost                     Leaf It To Us              Philo
```

**Profile.** `python3 scripts/phonetic_profile.py --file names.txt --table`, excerpt:

```
Name         Syl  Sharpness      Size          In-out   Rep  Flags  Hidden words to check
Lodger       2    -0.2 balanced  +0.0 neutral  n/a      -    1      -
Grow Slow    2    -0.5 round     +1.0 big      outward  -    -      -
Olmo         2    -0.9 round     +1.0 big      outward  -    -      -
Sillmate     2-3  -0.1 balanced  -0.3 small    mixed    -    1      -
Hello Frond  3    -0.4 round     +0.4 big      mixed    -    1      -
```

**Knockouts.** The cuts that mattered, each for a reason the profiler could not see:
- *Sillmate*: said aloud it is "cellmate".
- *Hello Frond*: the pun only works in print. Heard once, it is "hello friend" (radio test).
- *Monty*: the UK's best-known television gardener has this first name. It would read as his.
- *Leafpost, Pot Spot*: inside the leaf-and-pot convention the strategy chose to break.

**Overriding the profiler.** It flags the g in Lodger as soft-or-hard. Lodger is a real word
with one pronunciation, so the flag is dropped.

**Collision search.** One web search per finalist, name plus "plants". Nothing identical came up
for any of the three. Trademark registers, domains and handles were not checked.

## 3. The reply

```
Assuming: a monthly houseplant box for first-time plant owners in UK flats; gentle, easy, a
little playful. Tell me if any of that is off.

1. **Lodger** /LOJ-er/: each month a new lodger moves in. It gives the plant a personality and
   makes the owner a host, not a gardener, which suits beginners. The sound is neutral, so the
   meaning carries the warmth.
   Risk: a British word; it means little in the US. Checks: web search found no plant brand
   called Lodger (searched "Lodger" + houseplant, plant subscription); trademark, domain and
   handles not verified.
2. **Grow Slow** /groh sloh/: names the promise, that nothing here is urgent. The rhyme makes it
   easy to repeat, and two long back vowels sound as unhurried as the idea.
   Risk: "slow" could be read as slow delivery; two common words make a weaker trademark.
   Checks: web search found no plant brand with this name; trademark, domain and handles not
   verified.
3. **Olmo** /OL-moh/: Italian and Spanish for elm. About as round as a name gets (l, m and two
   o's), short, and easy to spell after one hearing.
   Risk: it says nothing about plants until a descriptor does ("Olmo, plants by post"), and an
   elm isn't a houseplant. Checks: web search found no plant brand with this name; trademark,
   domain and handles not verified.

My pick: Lodger, because it is the only one with a story a customer would retell.

Want more in one of these directions, or a full shortlist with trademark and domain checks?
```

## 4. The same pick as a full shortlist entry

```
### 1. Lodger  /LOJ-er/  — total score 3.8/5  (provisional: trademark registers and other
languages not checked)
Route: arbitrary real word · Spectrum: arbitrary
Why it works: it turns a delivery into an arrival. Each plant is a lodger to look after, which
  gives a beginner a role and gives the brand a voice ("your new lodger likes bright rooms").
  Concrete and picturable, so it is easy to remember (dual coding).
Sound profile: balanced, neither round nor sharp; two syllables, stress on the first. The sound
  is neutral where the brief wanted round, so the meaning has to carry the warmth.
In a sentence: "My new Lodger arrived this morning."
Descriptor / tagline pairing: "Lodger — a new houseplant every month"
Risks: British usage, so it is weaker outside the UK; suggests a temporary stay.
Checks: trademark not verified · domain not verified · handles not verified · languages: English
  only. Web search for "Lodger" + houseplant found no plant brand with the name.
Scores: fit 4 · sound 3 · distinct 5 · fluency 4 · protect 3 (capped, not searched) ·
  stretch 4 · global 3 (capped, not checked)
```

## 5. What to notice

- **Three names, because three were asked for.** The 49 stay in the file.
- **Three different routes.** The person learns what they respond to.
- **Every name has a risk, and every check says what was and wasn't done.** "Web search found no
  plant brand" is a fact. "Available" would be a guess.
- **Nothing found means nothing to link.** When a search does find a same-name brand, name it
  and link the result so the person can look.
- **The sound claim is honest.** Where the sound doesn't match the feel (Lodger), the reply says
  so and says what carries the feel instead.
- **The score is provisional** because two criteria were capped at 3 for not being checked.
