#!/usr/bin/env python3
"""Phonetic profile for candidate brand names.

Estimates the sound-symbolic profile of each name from its spelling:
  - bouba/kiki sharpness index (-1 round ... +1 sharp)
  - vowel size index (-1 small/light ... +1 big/rich)
  - in-out articulation direction of the first consonants (Topolinski et al. 2014)
  - syllables, length, ending, feminine-coded features
  - sound repetition (alliteration, rhyme, reduplication)
  - letter-shape balance (angular vs round capitals)
  - pronunciation / spelling ambiguity flags (radio test)
  - hidden words to check in the run-together form (and reversed)

It works from English spelling, not from a pronouncing dictionary, so treat it as a structured
second opinion: if a name is pronounced differently from how it is spelled, trust the actual
pronunciation. Standard library only.

Usage:
  python3 phonetic_profile.py "Name One" "Name Two"
  python3 phonetic_profile.py --file names.txt          # one name per line
  python3 phonetic_profile.py --json "Name One"         # machine-readable output
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field, asdict

VOWEL_LETTERS = set("aeiouy")

# Vowel spellings -> class. "front" = small/light/fast, "back" = big/rich/slow,
# "open" = /a/-type, leans big. Longest match first.
VOWEL_SPELLINGS = [
    ("eau", "back"), ("ee", "front"), ("ea", "front"), ("ie", "front"), ("ei", "front"),
    ("ey", "front"), ("ay", "front"), ("ai", "front"), ("ae", "front"), ("oo", "back"),
    ("ou", "back"), ("ow", "back"), ("oa", "back"), ("oe", "back"), ("au", "back"),
    ("aw", "back"), ("oi", "back"), ("oy", "back"), ("ue", "back"), ("ui", "front"),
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
    ("p", ("vl_stop", 1)), ("t", ("vl_stop", 2)), ("k", ("vl_stop", 3)), ("q", ("vl_stop", 3)),
    ("b", ("vd_stop", 1)), ("d", ("vd_stop", 2)), ("g", ("vd_stop", 3)),
    ("f", ("fric", 1)), ("v", ("fric", 1)), ("s", ("fric", 2)), ("z", ("fric", 2)),
    ("x", ("vl_stop", 3)),  # /ks/: treated as k for place; sharpness bonus below
    ("j", ("affric", 2)), ("h", ("fric", 0)),
    ("l", ("son", 2)), ("m", ("son", 1)), ("n", ("son", 2)), ("r", ("son", 2)),
    ("w", ("son", 1)), ("y", ("son", 2)), ("c", ("vl_stop", 3)),
]

# Sharpness weights (+ sharp/kiki, - round/bouba). Grounded in bouba/kiki and consonant-class
# findings: voiceless stops and front vowels read sharp; sonorants, b and back vowels read round.
SHARPNESS = {
    "front": 0.8, "back": -0.9, "open": -0.5,
    "vl_stop": 1.0, "vd_stop": -0.3, "affric": 0.6, "son": -0.8,
}
LETTER_SHARPNESS_OVERRIDE = {"z": 0.9, "x": 1.0, "s": 0.3, "f": 0.1, "v": -0.1, "sh": 0.0,
                             "th": 0.0, "b": -0.7, "m": -1.0, "l": -1.0, "r": -0.3,
                             "w": -0.6, "y": 0.2, "h": 0.0, "ph": 0.1}

ANGULAR_CAPS = set("AEFHIKLMNTVWXYZ")
ROUND_CAPS = set("BCDGJOPQRSU")

# Short list of words worth a human glance if they appear inside a run-together name or reversed.
# Many hits are harmless (e.g. "ass" in "class"); this is a prompt for a check, not a verdict.
HIDDEN_WORDS = [
    "ass", "anal", "anus", "arse", "butt", "cock", "dick", "cum", "tit", "porn", "sex", "penis",
    "slut", "whore", "rape", "rapist", "piss", "poo", "shit", "crap", "fart", "fag", "nazi",
    "nig", "kkk", "isis", "pedo", "kill", "dead", "death", "sick", "ugly", "scam", "fake",
    "cheat", "fail", "liar", "germ", "puke", "barf", "vomit", "pus", "drug", "loser", "hate",
    "evil", "dumb", "idiot", "toxic", "virus", "bomb",
]

FEM_ENDINGS = tuple("aiouy")


@dataclass
class Profile:
    name: str
    letters: int
    syllables: int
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
    hidden_words: list = field(default_factory=list)


def _segment_word(word: str):
    """Split a lowercase word into (spelling, kind, class, place) segments."""
    segs = []
    i = 0
    n = len(word)
    while i < n:
        ch = word[i]
        # silent final e (consonant + e at end, word has another vowel)
        if (ch == "e" and i == n - 1 and n > 3 and word[i - 1] not in VOWEL_LETTERS
                and any(c in "aeiouy" for c in word[:-2])):
            segs.append(("e", "silent", None, 0))
            i += 1
            continue
        # y: consonant at word start or before a vowel, otherwise vowel
        if ch == "y":
            if i == 0 or (i + 1 < n and word[i + 1] in "aeiou"):
                segs.append(("y", "cons", "son", 2))
            else:
                segs.append(("y", "vowel", "front", None))
            i += 1
            continue
        if ch in "aeiou":
            for sp, cls in VOWEL_SPELLINGS:
                if word.startswith(sp, i) and sp[0] != "y":
                    segs.append((sp, "vowel", cls, None))
                    i += len(sp)
                    break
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


def _syllables(word: str) -> int:
    w = word.lower()
    groups = re.findall(r"[aeiouy]+", w)
    count = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and count > 1:
        count -= 1
    if w.endswith("le") and len(w) > 2 and w[-3] not in VOWEL_LETTERS:
        pass  # "bubble", "apple": the -le already formed its own vowel group
    return max(1, count)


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
    if len(skeleton) >= 4 and len(skeleton) % 2 == 0 and \
            skeleton[: len(skeleton) // 2] == skeleton[len(skeleton) // 2:]:
        found.append(f"reduplicated consonant frame ({skeleton[:len(skeleton)//2]}-{skeleton[:len(skeleton)//2]})")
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


def _ambiguity(words, joined, raw):
    flags = []
    checks = [
        (r"g[eiy]", "'g' before e/i/y: soft (gem) or hard (get)?"),
        (r"ch", "'ch' could be heard as ch / k / sh"),
        (r"gh", "'gh' is silent, f or g in English: ambiguous"),
        (r"ough", "'ough' has 6+ English pronunciations"),
        (r"ei|ie", "'ei'/'ie': listeners often swap them when spelling"),
        (r"ea", "'ea' has several pronunciations (bead, bread, steak)"),
        (r"ou", "'ou' varies (soup, out, touch)"),
        (r"^x", "initial 'x': z-sound or 'ex'?"),
        (r"ph", "'ph' heard as f: listeners may write f"),
        (r"([bcdfgklmnprstz])\1", "double consonant: listeners may write it single"),
        (r"[^aeiouy\s]{3,}", "cluster of 3+ consonants: hard to say for some languages"),
        (r"th", "'th' is hard for many non-native English speakers"),
        (r"^(kn|wr|ps)", "silent initial letter"),
        (r"q(?!u)", "'q' without 'u' is unusual in English"),
    ]
    for pat, msg in checks:
        if re.search(pat, joined):
            flags.append(msg)
    if re.search(r"[bcdfghjklmnpqrstvwxz]y[bcdfghjklmnpqrstvwxz]", joined):
        flags.append("medial 'y' as vowel: listeners may write 'i'")
    if "k" in joined or re.search(r"c[aou]|c$|ck", joined):
        flags.append("k-sound: listeners may spell it c / k / ck. Check the radio test")
    if any(w.endswith("e") and len(w) > 3 for w in words):
        flags.append("final 'e': silent or pronounced?")
    if re.search(r"[^A-Za-z\s\-'&.]", raw):
        flags.append("non-letter characters (numbers or symbols): say it aloud, does it survive?")
    return flags


def _hidden(joined):
    hits = []
    rev = joined[::-1]
    for w in HIDDEN_WORDS:
        if w in joined:
            hits.append(w)
        elif len(w) >= 4 and w in rev:
            hits.append(f"{w} (reversed)")
    return sorted(set(hits))


def profile(name: str) -> Profile:
    raw = name.strip()
    words = [w for w in re.split(r"[^a-z]+", raw.lower()) if w]
    joined = "".join(words)
    segs = [s for w in words for s in _segment_word(w)]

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
            weight = LETTER_SHARPNESS_OVERRIDE.get(sp, SHARPNESS.get(cls, 0.0))
            sharp_total += weight
            sharp_n += 1
            if place:
                places.append((sp, place))

    sharp = round(max(-1.0, min(1.0, sharp_total / sharp_n)) if sharp_n else 0.0, 2)
    sharp_label = ("sharp / kiki" if sharp > 0.2 else "round / bouba" if sharp < -0.2
                   else "balanced")

    nv = sum(vowel_counts.values())
    size = 0.0
    if nv:
        size = (vowel_counts["back"] + 0.5 * vowel_counts["open"] - vowel_counts["front"]) / nv
        size += 0.1 * cons_counts["vd_stop"] - 0.05 * cons_counts["vl_stop"]
        size = max(-1.0, min(1.0, size))
    size = round(size, 2)
    size_label = ("big / rich / heavy" if size > 0.2 else "small / light / quick" if size < -0.2
                  else "neutral size")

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
            in_out = "inward (front→back; liked more)"
        elif all(a > b for a, b in zip(ps, ps[1:])):
            in_out = "outward (back→front; liked less)"
        else:
            in_out = "mixed"
    else:
        in_out = "n/a (too few consonants)"

    syll = sum(_syllables(w) for w in words) if words else 0
    ends_vowel = bool(joined) and joined[-1] in FEM_ENDINGS
    front_major = vowel_counts["front"] > (vowel_counts["back"] + vowel_counts["open"])
    fem = int(syll >= 3) + int(ends_vowel) + int(front_major)

    caps = [c for c in raw.upper() if c.isalpha()]
    ang = sum(c in ANGULAR_CAPS for c in caps)
    rnd = sum(c in ROUND_CAPS for c in caps)
    shapes = f"{ang} angular / {rnd} round capitals" + (
        " (angular-leaning)" if ang > rnd * 1.5 else " (round-leaning)" if rnd > ang * 1.5 else "")

    return Profile(
        name=raw, letters=len(joined), syllables=syll,
        sharpness_index=sharp, sharpness_label=sharp_label,
        size_index=size, size_label=size_label,
        in_out=in_out, in_out_sequence=seq_str,
        vowel_counts=vowel_counts, consonant_counts=cons_counts,
        ends_in_vowel_letter=ends_vowel, feminine_features=fem,
        repetition=_repetition(words, joined), letter_shapes=shapes,
        ambiguity_flags=_ambiguity(words, joined, raw), hidden_words=_hidden(joined),
    )


def render(p: Profile) -> str:
    lines = [
        f"■ {p.name}",
        f"  Length        {p.letters} letters, ~{p.syllables} syllable(s)"
        f"{'  ⚠ long: plan a short form' if p.syllables > 3 else ''}",
        f"  Bouba/kiki    {p.sharpness_index:+.2f}  {p.sharpness_label}",
        f"  Vowel size    {p.size_index:+.2f}  {p.size_label}"
        f"  (front {p.vowel_counts['front']}, back {p.vowel_counts['back']}, open {p.vowel_counts['open']})",
        f"  Consonants    voiceless stops {p.consonant_counts['vl_stop']}, voiced stops "
        f"{p.consonant_counts['vd_stop']}, fricatives {p.consonant_counts['fric']}, "
        f"affricates {p.consonant_counts['affric']}, sonorants {p.consonant_counts['son']}",
        f"  In-out        {p.in_out}   [{p.in_out_sequence}]",
        f"  Gender cues   {p.feminine_features}/3 feminine-coded features"
        f" (ends in vowel letter: {'yes' if p.ends_in_vowel_letter else 'no'})",
        f"  Repetition    {', '.join(p.repetition) if p.repetition else 'none'}",
        f"  Letter shapes {p.letter_shapes}",
    ]
    if p.ambiguity_flags:
        lines.append("  Ambiguity     " + "\n                ".join(p.ambiguity_flags))
    else:
        lines.append("  Ambiguity     none flagged")
    lines.append("  Hidden words  " + (", ".join(p.hidden_words) + "  ← human check (may be harmless)"
                                       if p.hidden_words else "none flagged"))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sound-symbolic profile of brand name candidates.")
    ap.add_argument("names", nargs="*", help="Names to profile")
    ap.add_argument("--file", help="Text file with one name per line")
    ap.add_argument("--json", action="store_true", help="Output JSON")
    args = ap.parse_args(argv)

    names = list(args.names)
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            names += [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
    if not names:
        ap.error("give at least one name, or --file")

    profiles = [profile(n) for n in names]
    if args.json:
        print(json.dumps([asdict(p) for p in profiles], indent=2, ensure_ascii=False))
    else:
        print("\n\n".join(render(p) for p in profiles))
        print("\nNote: estimated from spelling. Override where real pronunciation differs. "
              "Sharpness/size: -1..+1.")


if __name__ == "__main__":
    sys.exit(main())
