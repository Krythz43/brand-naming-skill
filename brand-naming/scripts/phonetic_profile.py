#!/usr/bin/env python3
"""Phonetic profile for candidate brand names.

Estimates the sound-symbolic profile of each name from its spelling:
  - bouba/kiki sharpness index (-1 round ... +1 sharp)
  - vowel size index (-1 small/light ... +1 big/rich)
  - in-out articulation direction of the first consonants (Topolinski et al. 2014)
  - syllables (as a range when the spelling is ambiguous), length, feminine-coded features
  - sound repetition (alliteration, rhyme, reduplication)
  - letter-shape balance (angular vs round capitals)
  - pronunciation / spelling ambiguity flags (radio test)
  - hidden words in the run-together form, sorted into "check" and "low priority"

It reads English-style spelling, not a pronouncing dictionary, and it cannot know how a coined or
foreign name is really said. Treat it as a structured second opinion: where the real pronunciation
differs from the guess, trust the real pronunciation. The indices are rough. Differences smaller
than about 0.3 mean nothing, and short names carry a "weak signal" note.

Standard library only.

Usage:
  python3 phonetic_profile.py "Name One" "Name Two"
  python3 phonetic_profile.py --file names.txt          # one name per line, # for comments
  python3 phonetic_profile.py --file names.txt --table  # one line per name, for long lists
  python3 phonetic_profile.py --json "Name One"         # machine-readable output
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field, asdict

VOWEL_LETTERS = set("aeiouy")

# Letters that Unicode decomposition does not split into a base letter plus an accent.
SPECIAL_FOLDS = {"ø": "o", "æ": "ae", "œ": "oe", "ß": "ss", "ł": "l", "đ": "d", "ð": "d",
                 "þ": "th", "ı": "i"}
# A final e written with an accent is always said (Café, Nestlé).
SAID_FINAL_E = set("éèêëēėę")

# Vowel spellings -> class. "front" = small/light/fast, "back" = big/rich/slow,
# "open" = /a/-type, leans big. Longest match first.
VOWEL_SPELLINGS = [
    ("eau", "back"), ("ee", "front"), ("ea", "front"), ("ie", "front"), ("ei", "front"),
    ("ey", "front"), ("ay", "front"), ("ai", "front"), ("ae", "front"), ("ii", "front"),
    ("oo", "back"), ("ou", "back"), ("ow", "back"), ("oa", "back"), ("oe", "back"),
    ("au", "back"), ("aw", "back"), ("ao", "back"), ("oi", "back"), ("oy", "back"),
    ("ue", "back"), ("eu", "back"), ("uu", "back"), ("ui", "front"), ("aa", "open"),
    ("i", "front"), ("e", "front"), ("y", "front"), ("o", "back"), ("u", "back"),
    ("a", "open"),
]

# Consonant spellings -> (sound class, place of articulation). Places: 1 labial, 2 coronal,
# 3 dorsal, 0 = ignored for in-out (h, glottal). Classes:
#   vl_stop (p t k), vd_stop (b d g), fric (f v s z sh th), affric (ch j), son (l m n r w y ng)
CONSONANT_SPELLINGS = [
    ("tch", ("affric", 2)), ("sch", ("fric", 2)),
    ("ph", ("fric", 1)), ("sh", ("fric", 2)), ("ch", ("affric", 2)), ("th", ("fric", 2)),
    ("ck", ("vl_stop", 3)), ("ng", ("son", 3)), ("wh", ("son", 1)), ("qu", ("vl_stop", 3)),
    ("kn", ("son", 2)), ("wr", ("son", 2)), ("ps", ("fric", 2)), ("gh", ("silent", 0)),
    ("rh", ("son", 2)), ("kh", ("vl_stop", 3)), ("bh", ("vd_stop", 1)), ("dh", ("vd_stop", 2)),
    ("p", ("vl_stop", 1)), ("t", ("vl_stop", 2)), ("k", ("vl_stop", 3)), ("q", ("vl_stop", 3)),
    ("b", ("vd_stop", 1)), ("d", ("vd_stop", 2)), ("g", ("vd_stop", 3)),
    ("f", ("fric", 1)), ("v", ("fric", 1)), ("s", ("fric", 2)), ("z", ("fric", 2)),
    ("x", ("vl_stop", 3)),  # /ks/: treated as k for place; sharpness bonus below
    ("j", ("affric", 2)), ("h", ("fric", 0)),
    ("l", ("son", 2)), ("m", ("son", 1)), ("n", ("son", 2)), ("r", ("son", 2)),
    ("w", ("son", 1)), ("y", ("son", 2)), ("c", ("vl_stop", 3)),
]

# Sharpness weights (+ sharp/kiki, - round/bouba). Hand-set from the bouba/kiki and
# consonant-class findings, not fitted to data: voiceless stops and front vowels read sharp;
# sonorants, b and back vowels read round.
SHARPNESS = {
    "front": 0.8, "back": -0.9, "open": -0.5,
    "vl_stop": 1.0, "vd_stop": -0.3, "affric": 0.6, "son": -0.8,
}
LETTER_SHARPNESS_OVERRIDE = {"z": 0.9, "x": 1.0, "s": 0.3, "f": 0.1, "v": -0.1, "sh": 0.0,
                             "th": 0.0, "b": -0.7, "bh": -0.7, "m": -1.0, "l": -1.0,
                             "r": -0.3, "rh": -0.3, "w": -0.6, "y": 0.2, "h": 0.0, "ph": 0.1}

ANGULAR_CAPS = set("AEFHIKLMNTVWXYZ")
ROUND_CAPS = set("BCDGJOPQRSU")

# English words worth a human glance if they appear inside the run-together name.
HIDDEN_WORDS = [
    "ass", "anal", "anus", "arse", "butt", "cock", "dick", "cum", "tit", "porn", "sex", "penis",
    "slut", "whore", "rape", "rapist", "piss", "poo", "shit", "crap", "fart", "fag", "nazi",
    "nig", "kkk", "isis", "pedo", "kill", "dead", "death", "sick", "ugly", "scam", "fake",
    "cheat", "fail", "liar", "germ", "puke", "barf", "vomit", "pus", "drug", "loser", "hate",
    "evil", "dumb", "idiot", "toxic", "virus", "bomb", "aids",
]

# A few well-known traps in other languages. This is a sample, not a language check: it only
# catches famous cases, and it says nothing about the languages it does not list.
HIDDEN_WORDS_OTHER = {
    "fitta": "Swedish/Norwegian: vulgar", "kuk": "Swedish/Norwegian: vulgar",
    "pajero": "Spanish: vulgar slang", "puta": "Spanish/Portuguese: vulgar",
    "culo": "Spanish/Italian: arse", "pene": "Spanish/Italian: penis",
    "caca": "Spanish/French/Portuguese: poo", "sida": "Spanish/French/Portuguese: AIDS",
    "merde": "French: vulgar", "merda": "Italian/Portuguese: vulgar",
    "bite": "French: vulgar slang", "pute": "French: vulgar",
    "mist": "German: dung", "gift": "German/Scandinavian: poison",
    "scheiss": "German: vulgar", "lul": "Dutch: vulgar", "pik": "Dutch/Danish: vulgar",
    "dupa": "Polish: arse", "baka": "Japanese: fool", "kuso": "Japanese: vulgar",
    "lund": "Hindi/Punjabi: vulgar", "chut": "Hindi: vulgar",
}

# Ordinary words that happen to contain a hidden word. A hit that sits inside one of these is
# not reported: nobody reads "butter" as "butt-er".
BENIGN_CARRIERS = {
    "ass": ["class", "glass", "grass", "brass", "bass", "mass", "pass", "lass", "sass", "assist",
            "asset", "assur", "assem", "assoc", "assign", "assort", "cassa", "casso", "tassel",
            "embassy", "chassis", "cassette"],
    "anal": ["analog", "analy", "canal", "banal"],
    "arse": ["parse", "coarse", "hoarse", "arsen"],
    "butt": ["butter", "button", "buttress", "butte"],
    "cock": ["cocktail", "peacock", "cockpit", "cockatoo", "hancock", "shuttlecock"],
    "dick": ["dickens", "dickinson", "dickson"],
    "cum": ["cucumber", "document", "cumin", "cumul", "circum", "incumb", "succumb", "accum"],
    "tit": ["title", "titan", "petit", "appetit", "stitut", "tity", "titud", "competit",
            "repetit", "partit", "stitch"],
    "sex": ["sussex", "essex", "middlesex", "sextant", "sextet"],
    "penis": ["peninsula"],
    "rape": ["grape", "drape", "scrape", "trapez", "rapeseed"],
    "poo": ["pool", "spoon", "shampoo", "poodle", "spool", "poor", "whirlpoo"],
    "shit": ["shiitake", "shitake"],
    "crap": ["scrap"],
    "fart": ["farther", "farthing"],
    "nig": ["night", "knight", "nigel", "enigma", "benign", "signif", "niger"],
    "isis": ["crisis"],
    "pedo": ["torpedo", "pedomet"],
    "kill": ["skill"],
    "dead": ["deadline"],
    "sick": ["sickle"],
    "ugly": ["snugly", "smugly"],
    "scam": ["scamp"],
    "liar": ["familiar", "peculiar", "auxiliar"],
    "germ": ["german", "germin"],
    "pus": ["opus", "campus", "octopus", "push", "corpus", "lupus", "pusher"],
    "drug": ["drugstore"],
    "loser": ["closer"],
    "hate": ["chateau", "whatever"],
    "evil": ["devil", "seville"],
    "dumb": ["dumbbell"],
    "toxic": ["nontoxic"],
    "bomb": ["bombay"],
    "aids": ["maids", "braids", "raids"],
    "pute": ["compute", "dispute", "repute", "impute", "depute"],
    "mist": ["chemist", "optimist", "alchemist", "mistral", "mister", "mistake"],
    "bite": ["website", "arbiter"],
}

FEM_ENDINGS = tuple("aiouy")


@dataclass
class Profile:
    name: str
    letters: int
    syllables: int            # best guess, reading the spelling the English way
    syllables_max: int        # upper bound when the spelling is ambiguous (Nike: 1 or 2)
    sharpness_index: float
    sharpness_label: str
    size_index: float
    size_label: str
    in_out: str
    in_out_sequence: str
    vowel_counts: dict
    consonant_counts: dict
    ends_in_vowel_letter: bool
    feminine_features: int
    repetition: list = field(default_factory=list)
    letter_shapes: str = ""
    ambiguity_flags: list = field(default_factory=list)
    hidden_words: list = field(default_factory=list)      # worth a human check
    hidden_words_low: list = field(default_factory=list)  # inside one word; usually harmless
    notes: list = field(default_factory=list)


def _fold(token: str) -> str:
    """Lowercase and strip accents, keeping only a-z. 'Häagen' -> 'haagen'."""
    out = []
    for ch in token.lower():
        if ch in SPECIAL_FOLDS:
            out.append(SPECIAL_FOLDS[ch])
            continue
        for part in unicodedata.normalize("NFKD", ch):
            if not unicodedata.combining(part):
                out.append(part)
    return "".join(c for c in out if "a" <= c <= "z")


def _segment_word(word: str, say_final_e: bool = False):
    """Split a lowercase a-z word into (spelling, kind, class, place) segments.

    kind is "vowel", "cons", "silent", "silent_e" (a final e English would leave silent; a brand
    name may say it) or "syllabic_le" (the -le of Google or Apple: a syllable with no vowel
    colour).
    """
    segs = []
    i = 0
    n = len(word)
    first_vowel_at = next((k for k, c in enumerate(word) if c in VOWEL_LETTERS), n)
    while i < n:
        ch = word[i]
        prev = word[i - 1] if i else ""

        # final e after a consonant, with an earlier vowel in the word
        if (ch == "e" and i == n - 1 and i > 0 and prev not in VOWEL_LETTERS
                and not say_final_e and any(c in VOWEL_LETTERS for c in word[:i - 1])):
            if re.search(r"[^aeiouylr]le$", word):
                kind = "syllabic_le"
            elif re.search(r"(?:dg|[nr][cgs]|l[gs]|ps|[lr]v)e$", word):
                kind = "silent"       # Edge, Orange, Pulse, Source: never said
            else:
                kind = "silent_e"     # Nike, Adobe, Porsche: the brand may say it
            segs.append(("e", kind, None, 0))
            i += 1
            continue

        # an e left inside a compound stays silent (Facebook, Firefox, Basecamp)
        if (ch == "e" and 2 <= i < n - 1 and prev not in VOWEL_LETTERS
                and word[i - 2] in "aiouy" and word[i + 1] in "bfwcphk"):
            segs.append(("e", "silent", None, 0))
            i += 1
            continue

        # -que / -gue at the end: the "ue" is silent (Boutique, Vogue)
        if ch in "qg" and i == n - 3 and word.endswith("ue") and i > 0:
            cls = ("vl_stop", 3) if ch == "q" else ("vd_stop", 3)
            segs.append(("k" if ch == "q" else "g", "cons", cls[0], cls[1]))
            break

        # y: a glide before a vowel (Yoyo, Canyon), otherwise a vowel (Lyft, Sony). When it is
        # the first vowel-capable letter after a consonant (Hyatt, Ryan) it is usually a vowel.
        if ch == "y":
            before_vowel = i + 1 < n and word[i + 1] in "aeiou"
            if before_vowel and not (0 < i == first_vowel_at):
                segs.append(("y", "cons", "son", 2))
            else:
                segs.append(("y", "vowel", "front", None))
            i += 1
            continue

        if ch in "aeiou":
            for sp, cls in VOWEL_SPELLINGS:
                if not word.startswith(sp, i) or sp[0] == "y":
                    continue
                # Museum, Perseus: e-u are two syllables at the end of a longer word
                if sp == "eu" and i == n - 3 and word[-1] in "ms" and first_vowel_at < i:
                    continue
                segs.append((sp, "vowel", cls, None))
                i += len(sp)
                break
            continue

        # silent h after a vowel (Noah, Fahrenheit)
        if ch == "h" and prev in VOWEL_LETTERS and (i == n - 1 or word[i + 1] not in VOWEL_LETTERS):
            i += 1
            continue

        # a doubled consonant letter is one sound (Apple, Jelly)
        if ch == prev and segs and segs[-1][1] == "cons" and segs[-1][0].endswith(ch):
            i += 1
            continue

        # -tion, -sion, -cial, -tian ...: the consonant is "sh" and the i is not a syllable
        if re.match(r"[tscx](?:ion|ial|ian|ious)s?$", word[i:]) and i > 0:
            segs.append(("sh", "cons", "fric", 2))
            i += 2
            continue

        # gu + vowel: the u is silent or a glide, never a syllable (Guard, Guava, Guy)
        if ch == "g" and word.startswith("gu", i) and i + 2 < n and word[i + 2] in "aeiouy":
            segs.append(("g", "cons", "vd_stop", 3))
            i += 2
            continue

        # initial x is said z (Xerox)
        if ch == "x" and i == 0:
            segs.append(("z", "cons", "fric", 2))
            i += 1
            continue

        # dg before e/i/y is one j sound (Edge, Dodge)
        if word.startswith("dg", i) and i + 2 < n and word[i + 2] in "eiy":
            segs.append(("j", "cons", "affric", 2))
            i += 2
            continue

        matched = False
        for sp, (cls, place) in CONSONANT_SPELLINGS:
            if word.startswith(sp, i):
                if sp in ("kn", "wr", "ps") and i != 0:
                    continue  # only silent-letter onsets at word start
                if sp == "c" and i + 1 < n and word[i + 1] in "eiy":
                    cls, place = "fric", 2  # soft c = s
                segs.append((sp, "cons", cls, place))
                i += len(sp)
                matched = True
                break
        if not matched:
            i += 1
    return segs


def _syllables(word: str, segs) -> tuple:
    """Return (best guess, upper bound, reasons) for one word."""
    if not any(c in VOWEL_LETTERS for c in word):
        # no vowels: people spell it out (BMW = bee-em-double-u)
        n = len(word) + 2 * word.count("w")
        return n, n, ["no vowels: will be spelled out letter by letter"]
    n = sum(1 for s in segs if s[1] in ("vowel", "syllabic_le"))
    if re.search(r"(?:th|s)m$", word):
        n += 1  # Rhythm, Prism: the final m is its own syllable
    low = high = max(1, n)
    reasons = []
    if any(s[1] == "silent_e" for s in segs):
        high += 1
        reasons.append("final 'e': silent (Dove) or said (Nike)?")
    if low > 1 and re.search(r"[aeiouy][^aeiouysxzcg]es$", word):
        low -= 1
        reasons.append("final 'es': silent (Games) or said (Mercedes)?")
    if (re.search(r"[aeiouy].*ea$", word) or re.search(r"(?:oe|oa)$", word)
            or re.search(r"ie[^aeiouys]", word)):
        high += 1
        reasons.append("a vowel pair that could be one syllable or two (Ikea, Zoe, Diet)")
    if re.search(r"^[^aeiouy]+y[aeiou]", word):
        low = max(1, low - 1)
        reasons.append("'y' before a vowel: its own syllable (Ryan) or a glide (Kyoto)?")
    return low, high, reasons


def _repetition(words, joined):
    found = []
    if len(joined) >= 4 and joined == joined[::-1]:
        found.append("palindrome (reads the same backwards: a logo/packaging opportunity)")
    initials = [w[0] for w in words if w]
    if len(words) > 1 and len(set(initials)) < len(initials):
        found.append("alliteration (repeated initial letter across words)")
    if len(words) > 1:
        ends = [w[-3:] for w in words if len(w) >= 3]
        if len(ends) > 1 and len(set(ends)) < len(ends):
            found.append("rhyme between words")
    skeleton = "".join(c for c in joined if c not in VOWEL_LETTERS)
    half = len(skeleton) // 2
    if len(skeleton) >= 4 and len(skeleton) % 2 == 0 and skeleton[:half] == skeleton[half:]:
        found.append(f"reduplicated consonant frame ({skeleton[:half]}-{skeleton[:half]})")
    for size in (3, 2):
        for k in range(len(joined) - size + 1):
            chunk = joined[k:k + size]
            if any(c in VOWEL_LETTERS for c in chunk) and any(c not in VOWEL_LETTERS for c in chunk):
                if joined.count(chunk) >= 2 and chunk[0] not in VOWEL_LETTERS:
                    found.append(f"repeated chunk '{chunk}'")
                    break
        else:
            continue
        break
    return found


def _ambiguity(words, word_segs, joined, raw, tokens, had_accents):
    flags = []
    has_ough = "ough" in joined
    checks = [
        (r"g[eiy]", "'g' before e/i/y: soft (gem) or hard (get)?"),
        (r"ch", "'ch' could be heard as ch / k / sh"),
        (r"ough", "'ough' has 6+ English pronunciations"),
        (r"ei|ie", "'ei'/'ie': listeners often swap them when spelling"),
        (r"ea", "'ea' has several pronunciations (bead, bread, steak)"),
        (r"^x", "initial 'x': z-sound or 'ex'?"),
        (r"ph", "'ph' heard as f: listeners may write f"),
        (r"([bcdfgklmnprstz])\1", "double consonant: listeners may write it single"),
        (r"th", "'th' is hard for many non-native English speakers"),
        (r"^(kn|wr|ps)", "silent initial letter"),
        (r"q(?!u)", "'q' without 'u' is unusual in English"),
        (r"k[aoulr]", "'k' where English usually writes 'c' (before a, o, u, l, r): "
                      "listeners may write c"),
    ]
    if not has_ough:
        checks += [(r"gh", "'gh' is silent, f or g in English: ambiguous"),
                   (r"ou", "'ou' varies (soup, out, touch)")]
    for pat, msg in checks:
        if any(re.search(pat, w) for w in words):
            flags.append(msg)
    if re.search(r"[bcdfghjklmnpqrstvwxz]y[bcdfghjklmnpqrstvwxz]", joined):
        flags.append("medial 'y' as vowel: listeners may write 'i'")
    # three or more consonant sounds in a row, counting digraphs and doubles as one sound
    for segs in word_segs:
        run = 0
        for s in segs:
            run = run + 1 if s[1] == "cons" and s[2] != "silent" else 0
            if run >= 3:
                break
        if run >= 3:
            flags.append("cluster of 3+ consonant sounds: hard to say for some languages")
            break
    if any(t.isupper() and 2 <= len(t) <= 4 for t in tokens):
        flags.append("short and all capitals: said as a word, or spelled out letter by letter?")
    if had_accents:
        flags.append("accented letters: most people will type it without them. Check the "
                     "plain-letter form for search, domain and handles")
    if re.search(r"\d", raw):
        flags.append("digits: said as a number or one by one? The sound profile ignores them")
    if re.search(r"[^\w\s\-'’]|_", raw):
        flags.append("symbols: they vanish in speech, domains and handles")
    return flags


def _hidden(words, joined):
    """Sort hidden-word hits into (check, low priority)."""
    spans, pos = [], 0
    for w in words:
        spans.append((pos, pos + len(w), w))
        pos += len(w)
    check, low = [], []

    def carried(word, offset, hidden):
        for carrier in BENIGN_CARRIERS.get(hidden, ()):
            at = word.find(carrier)
            while at != -1:
                if at <= offset and offset + len(hidden) <= at + len(carrier):
                    return True
                at = word.find(carrier, at + 1)
        return False

    entries = [(w, None) for w in HIDDEN_WORDS] + list(HIDDEN_WORDS_OTHER.items())
    for hidden, lang in entries:
        label = f"{hidden} ({lang})" if lang else hidden
        start = joined.find(hidden)
        while start != -1:
            end = start + len(hidden)
            home = next(((ws, w) for ws, we, w in spans if ws <= start and end <= we), None)
            if home is None:
                check.append(f"{label}: appears when the words are run together")
            else:
                ws, w = home
                if w == hidden:
                    check.append(f"{label}: is one of the words")
                elif carried(w, start - ws, hidden):
                    pass
                elif len(hidden) >= 4 and lang is None:
                    check.append(f"{label}: inside '{w}'")
                else:
                    low.append(f"{label} in '{w}'")
            start = joined.find(hidden, start + 1)
    rev = joined[::-1]
    for hidden in HIDDEN_WORDS:
        if len(hidden) >= 4 and hidden in rev and hidden not in joined:
            low.append(f"{hidden} (reversed)")
    dedupe = lambda items: list(dict.fromkeys(items))
    return dedupe(check), dedupe(low)


def profile(name: str) -> Profile:
    raw = name.strip()
    tokens = re.findall(r"[^\W\d_]+", raw.replace("'", "").replace("’", ""))
    words, said_e, kept_tokens = [], [], []
    had_accents = non_latin = False
    for tok in tokens:
        folded = _fold(tok)
        if not folded:
            non_latin = True
            continue
        if len(folded) < len(tok) and not any(c in SPECIAL_FOLDS for c in tok.lower()):
            non_latin = True  # a word mixing Latin letters with another script
        words.append(folded)
        kept_tokens.append(tok)
        said_e.append(tok[-1].lower() in SAID_FINAL_E)
        had_accents = had_accents or folded != tok.lower()
    joined = "".join(words)
    word_segs = [_segment_word(w, e) for w, e in zip(words, said_e)]
    segs = [s for ws in word_segs for s in ws]

    notes = []
    if non_latin:
        notes.append("non-Latin script: the profile covers only the Latin letters. Profile the "
                     "romanised spelling instead")

    vowel_counts = {"front": 0, "back": 0, "open": 0}
    cons_counts = {"vl_stop": 0, "vd_stop": 0, "fric": 0, "affric": 0, "son": 0}
    sharp_total, sharp_n = 0.0, 0
    places = []
    for sp, kind, cls, place in segs:
        if kind == "vowel":
            vowel_counts[cls] += 1
            sharp_total += SHARPNESS[cls]
            sharp_n += 1
        elif kind == "cons" and cls in cons_counts:
            cons_counts[cls] += 1
            sharp_total += LETTER_SHARPNESS_OVERRIDE.get(sp, SHARPNESS.get(cls, 0.0))
            sharp_n += 1
            if place:
                places.append((sp, place))

    sharp = round(max(-1.0, min(1.0, sharp_total / sharp_n)) if sharp_n else 0.0, 2)
    sharp_label = ("sharp / kiki" if sharp > 0.2 else "round / bouba" if sharp < -0.2
                   else "balanced")
    if 0 < sharp_n < 4:
        sharp_label += " (weak signal: few sounds)"

    nv = sum(vowel_counts.values())
    size = 0.0
    if nv:
        size = (vowel_counts["back"] + 0.5 * vowel_counts["open"] - vowel_counts["front"]) / nv
        size += 0.1 * cons_counts["vd_stop"] - 0.05 * cons_counts["vl_stop"]
        size = max(-1.0, min(1.0, size))
    size = round(size, 2)
    size_label = ("big / rich / heavy" if size > 0.25 else "small / light / quick" if size < -0.25
                  else "neutral size")
    if nv == 1:
        size_label += " (weak signal: one vowel)"

    # in-out: first three consonants with distinct consecutive places
    seq = []
    for sp, place in places:
        if not seq or seq[-1][1] != place:
            seq.append((sp, place))
        if len(seq) == 3:
            break
    place_name = {1: "lips", 2: "teeth", 3: "throat"}
    seq_str = " → ".join(f"{sp}({place_name[p]})" for sp, p in seq) or "n/a"
    if len(seq) >= 2:
        ps = [p for _, p in seq]
        if all(a < b for a, b in zip(ps, ps[1:])):
            in_out = "inward (front→back; liked a little more)"
        elif all(a > b for a, b in zip(ps, ps[1:])):
            in_out = "outward (back→front; liked a little less)"
        else:
            in_out = "mixed"
    else:
        in_out = "n/a (too few consonants)"

    syll_low = syll_high = 0
    for w, ws in zip(words, word_segs):
        lo, hi, reasons = _syllables(w, ws)
        syll_low += lo
        syll_high += hi
        notes += [r for r in reasons if r not in notes]

    ends_vowel = bool(joined) and joined[-1] in FEM_ENDINGS
    front_major = vowel_counts["front"] > (vowel_counts["back"] + vowel_counts["open"])
    fem = int(syll_low >= 3) + int(ends_vowel) + int(front_major)

    caps = [c for c in joined.upper()]
    ang = sum(c in ANGULAR_CAPS for c in caps)
    rnd = sum(c in ROUND_CAPS for c in caps)
    shapes = f"{ang} angular / {rnd} round capitals" + (
        " (angular-leaning)" if ang > rnd * 1.5 else " (round-leaning)" if rnd > ang * 1.5 else "")

    check, low = _hidden(words, joined)
    return Profile(
        name=raw, letters=len(joined), syllables=syll_low, syllables_max=syll_high,
        sharpness_index=sharp, sharpness_label=sharp_label,
        size_index=size, size_label=size_label,
        in_out=in_out, in_out_sequence=seq_str,
        vowel_counts=vowel_counts, consonant_counts=cons_counts,
        ends_in_vowel_letter=ends_vowel, feminine_features=fem,
        repetition=_repetition(words, joined), letter_shapes=shapes,
        ambiguity_flags=_ambiguity(words, word_segs, joined, raw, kept_tokens, had_accents),
        hidden_words=check, hidden_words_low=low, notes=notes,
    )


def _num(x: float) -> str:
    """Signed, one decimal, without the '-0.0' that rounding can produce."""
    return f"{0.0 if abs(x) < 0.05 else x:+.1f}"


def _syll_text(p: Profile) -> str:
    return str(p.syllables) if p.syllables == p.syllables_max else f"{p.syllables}-{p.syllables_max}"


def render(p: Profile) -> str:
    pad = "\n                "
    lines = [
        f"■ {p.name}",
        f"  Length        {p.letters} letters, ~{_syll_text(p)} syllable(s)"
        f"{'  ⚠ long: plan a short form' if p.syllables > 3 else ''}",
        f"  Bouba/kiki    {_num(p.sharpness_index)}  {p.sharpness_label}",
        f"  Vowel size    {_num(p.size_index)}  {p.size_label}"
        f"  (front {p.vowel_counts['front']}, back {p.vowel_counts['back']}, open {p.vowel_counts['open']})",
        f"  Consonants    voiceless stops {p.consonant_counts['vl_stop']}, voiced stops "
        f"{p.consonant_counts['vd_stop']}, fricatives {p.consonant_counts['fric']}, "
        f"affricates {p.consonant_counts['affric']}, sonorants {p.consonant_counts['son']}",
        f"  In-out        {p.in_out}   [{p.in_out_sequence}]",
        f"  Gender cues   {p.feminine_features}/3 feminine-coded features"
        f" (ends in vowel letter: {'yes' if p.ends_in_vowel_letter else 'no'})",
        f"  Repetition    {', '.join(p.repetition) if p.repetition else 'none'}",
        f"  Letter shapes {p.letter_shapes}",
        "  Ambiguity     " + (pad.join(p.ambiguity_flags) if p.ambiguity_flags else "none flagged"),
    ]
    if p.hidden_words:
        lines.append("  Hidden words  CHECK: " + (pad + "       ").join(p.hidden_words))
    else:
        lines.append("  Hidden words  none to check")
    if p.hidden_words_low:
        lines.append("                low priority (inside one word, usually harmless): "
                     + ", ".join(p.hidden_words_low))
    if p.notes:
        lines.append("  Notes         " + pad.join(p.notes))
    return "\n".join(lines)


def render_table(profiles) -> str:
    """One line per name, for screening a long list."""
    def short(label):
        return label.split(" /")[0].split(" (")[0].replace("neutral size", "neutral")
    rows = [("Name", "Syl", "Sharpness", "Size", "In-out", "Rep", "Flags", "Hidden words to check")]
    for p in profiles:
        weak_s = "?" if "weak" in p.sharpness_label else ""
        weak_z = "?" if "weak" in p.size_label else ""
        rows.append((
            p.name, _syll_text(p),
            f"{_num(p.sharpness_index)} {short(p.sharpness_label)}{weak_s}",
            f"{_num(p.size_index)} {short(p.size_label)}{weak_z}",
            p.in_out.split(" ")[0], "yes" if p.repetition else "-",
            str(len(p.ambiguity_flags)) if p.ambiguity_flags else "-",
            "; ".join(h.split(":")[0] for h in p.hidden_words) or "-",
        ))
    widths = [max(len(r[c]) for r in rows) for c in range(len(rows[0]))]
    out = ["  ".join(cell.ljust(widths[c]) for c, cell in enumerate(r)).rstrip() for r in rows]
    out.insert(1, "  ".join("-" * w for w in widths))
    out.append("\n? = weak signal (a short name). Flags = number of pronunciation or spelling "
               "flags; run a name without --table to read them.")
    return "\n".join(out)


FOOTER = ("\nNote: guessed from spelling, so override it where the real pronunciation differs. "
          "Sharpness and size run from -1 to +1; gaps under about 0.3 mean nothing. The "
          "hidden-word list is English plus a few famous traps in other languages. It is not a "
          "check of the launch languages.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sound-symbolic profile of brand name candidates.")
    ap.add_argument("names", nargs="*", help="Names to profile")
    ap.add_argument("--file", help="Text file with one name per line (# starts a comment)")
    ap.add_argument("--json", action="store_true", help="Output JSON")
    ap.add_argument("--table", action="store_true",
                    help="One line per name: use it to screen a long list")
    args = ap.parse_args(argv)

    names = list(args.names)
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            names += [ln.split("#")[0].strip() for ln in fh]
    names = [n.strip() for n in names if n and n.strip()]
    names = list(dict.fromkeys(names))  # drop repeats, keep order
    if not names:
        ap.error("give at least one name, or --file")

    profiles = [profile(n) for n in names]
    if args.json:
        print(json.dumps([asdict(p) for p in profiles], indent=2, ensure_ascii=False))
    elif args.table:
        print(render_table(profiles))
        print(FOOTER)
    else:
        print("\n\n".join(render(p) for p in profiles))
        print(FOOTER)


if __name__ == "__main__":
    sys.exit(main())
