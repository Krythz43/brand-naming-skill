#!/usr/bin/env python3
"""Draw the README illustrations into docs/img/, one light and one dark version of each.

  python3 tools/build_art.py

Three pictures:
  hero  - the Bouba/Kiki test: a round shape and a spiky one
  cut   - a long list of names, the cuts with their reasons, and the three that were kept
  card  - one finished name, with its parts labelled

The names and counts come from brand-naming/references/worked-example.md. GitHub shows these
as plain images, so they use no scripts and only fonts a computer already has.
"""

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "img"

THEMES = {
    "light": dict(ink="#15171C", muted="#636B7A", faint="#A3AAB6", rule="#D9DDE3",
                  yellow="#FFC93C", blue="#2F4BFF"),
    "dark": dict(ink="#ECEEF2", muted="#9AA2B0", faint="#646C7A", rule="#30363D",
                 yellow="#FFC93C", blue="#8093FF"),
}
ON_YELLOW = "#15171C"  # text that sits on a yellow marker stroke, in both themes

# Names are always set in an italic serif. Everything said about them is in the page's sans.
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n{body}\n</svg>\n')


def text(x, y, content, size, fill, family=SANS, weight=400, italic=False, anchor="start",
         extra=""):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}"{style} fill="{fill}" text-anchor="{anchor}"{extra}>'
            f'{content}</text>')


def blob(cx, cy, r, seed=5):
    """A soft closed curve with rounded lobes: points that swell and dip around a circle,
    joined with smooth Beziers."""
    rng = random.Random(seed)
    n = 10
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rng.uniform(-0.10, 0.10) - 0.4
        rr = r * (rng.uniform(1.02, 1.2) if i % 2 == 0 else rng.uniform(0.74, 0.84))
        pts.append((cx + rr * 1.08 * math.cos(a), cy + rr * math.sin(a)))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 4.2, p1[1] + (p2[1] - p0[1]) / 4.2)
        c2 = (p2[0] - (p3[0] - p1[0]) / 4.2, p2[1] - (p3[1] - p1[1]) / 4.2)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + " Z"


def spike(cx, cy, r, seed=3):
    """A jagged star with uneven points."""
    rng = random.Random(seed)
    n = 10
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n - math.pi / 2 + rng.uniform(-0.07, 0.07)
        rr = r * (rng.uniform(0.82, 1.18) if i % 2 == 0 else rng.uniform(0.40, 0.52))
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def marker(x, y, w, h, fill):
    """A highlighter stroke: a bar with slightly uneven ends."""
    return (f'<path d="M{x + 4},{y + 2} L{x + w - 2},{y} L{x + w + 3},{y + h - 3} '
            f'L{x - 1},{y + h} Z" fill="{fill}"/>')


def hero(t):
    body = [
        f'<path d="{blob(266, 134, 104)}" fill="{t["yellow"]}"/>',
        f'<path d="{spike(614, 134, 114)}" fill="{t["blue"]}"/>',
        '<text x="440" y="292" text-anchor="middle" font-size="21" '
        f'font-family="{SANS}" fill="{t["ink"]}">One of these is called '
        f'<tspan font-family="{SERIF}" font-style="italic" font-size="23">Bouba</tspan>. '
        'The other is '
        f'<tspan font-family="{SERIF}" font-style="italic" font-size="23">Kiki</tspan>.</text>',
    ]
    return svg(880, 316, "\n".join(body),
               "A round yellow shape and a spiky blue shape. One of these is called Bouba. "
               "The other is Kiki.")


WRITTEN = [
    "Ledge, Alcove, Understory, Tendril,",
    "Lodger, Houseguest, Stowaway, Tenant,",
    "Leafpost, Sunpatch, Sillmate, Rootmail,",
    "Plantry, Florish, Verda, Sylva, Olmo,",
    "Hoja, Blad, Philo, Monty, Grow Slow,",
    "Pot Spot, Hello Frond, Old Moss, Hush,",
]
WRITTEN_SHOWN = 26
CUTS = [
    ("Sillmate", "said aloud, it is cellmate"),
    ("Hello Frond", "heard once, it is hello friend"),
    ("Monty", "a famous gardener has this name"),
    ("Leafpost", "what every plant brand does"),
]
KEPT = ["Lodger", "Grow Slow", "Olmo"]
TOTAL = 49


def cut(t):
    assert sum(line.count(",") for line in WRITTEN) == WRITTEN_SHOWN
    b = []
    cols = [0, 322, 664]
    heads = [f"{TOTAL} written", f"{TOTAL - len(KEPT)} cut", f"{len(KEPT)} kept"]
    for x, h in zip(cols, heads):
        b.append(text(x, 24, h, 19, t["ink"], weight=600))
    for x in (296, 638):
        b.append(f'<line x1="{x}" y1="6" x2="{x}" y2="288" stroke="{t["rule"]}" stroke-width="1"/>')

    y = 62
    for line in WRITTEN:
        b.append(text(cols[0], y, line, 15.5, t["muted"], family=SERIF, italic=True))
        y += 27
    b.append(text(cols[0], y + 6, f"and {TOTAL - WRITTEN_SHOWN} more", 14.5, t["faint"]))

    y = 62
    for name, why in CUTS:
        b.append(text(cols[1], y, name, 19, t["muted"], family=SERIF, italic=True,
                      extra=' text-decoration="line-through"'))
        b.append(text(cols[1], y + 21, why, 14.5, t["ink"]))
        y += 56
    b.append(text(cols[1], y - 4, f"and {TOTAL - len(KEPT) - len(CUTS)} more", 14.5, t["faint"]))

    y = 46
    for name in KEPT:
        w = 24 + 15.4 * len(name)
        b.append(marker(cols[2], y, w, 42, t["yellow"]))
        b.append(text(cols[2] + 12, y + 30, name, 27, ON_YELLOW, family=SERIF, italic=True))
        y += 64
    return svg(880, 296, "\n".join(b),
               f"{TOTAL} names written, {TOTAL - len(KEPT)} cut with a reason for each, and "
               f"{len(KEPT)} kept: Lodger, Grow Slow and Olmo.")


def card(t):
    b = [
        text(0, 44, "Lodger", 44, t["ink"], family=SERIF, italic=True),
        text(176, 44, "/LOJ-er/", 19, t["muted"]),
    ]
    rows = [
        (86, ["Each month a new lodger moves in. It gives the plant a",
              "personality and makes the owner a host, not a gardener."], "why it works"),
        (156, ["Risk: a British word. It means little in the US."], "one risk"),
        (202, ["Checks: web search found no plant brand called Lodger."], "what was checked"),
        (248, ["Trademark, domain and handles not verified."], "and what wasn't"),
    ]
    for y, lines, label in rows:
        for i, line in enumerate(lines):
            b.append(text(0, y + i * 25, line, 17, t["ink"]))
        mid = y - 6 + (len(lines) - 1) * 12.5
        top, bottom = y - 17, y + 7 + (len(lines) - 1) * 25
        b.append(f'<path d="M556,{top} h8 v{bottom - top} h-8" fill="none" '
                 f'stroke="{t["blue"]}" stroke-width="1.6"/>')
        b.append(f'<line x1="564" y1="{mid}" x2="596" y2="{mid}" stroke="{t["blue"]}" '
                 'stroke-width="1.6"/>')
        b.append(text(606, mid + 6, label, 17, t["blue"], weight=600))
    return svg(880, 270, "\n".join(b),
               "A finished name, Lodger, with four parts labelled: why it works, one risk, "
               "what was checked, and what wasn't.")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for theme, tokens in THEMES.items():
        for name, draw in (("hero", hero), ("cut", cut), ("card", card)):
            (OUT / f"{name}-{theme}.svg").write_text(draw(tokens), encoding="utf-8")
    print(f"Wrote {len(THEMES) * 3} files to {OUT}")


if __name__ == "__main__":
    main()
