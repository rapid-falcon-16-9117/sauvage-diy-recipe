#!/usr/bin/env python3
"""Write the Sauvage-at-home DIY recipe to entry.txt.

The recipe is a fixed, hand-written formula: a 100-drop concentrate
recreating the Dior Sauvage scent from its public notes, with the
mixing order, a 4-week maceration, dilution to about 17% (EDP),
and the safety notes a home blender needs.
"""

import os
import re
import sys

# Drop counts stated in the recipe, material -> drops. They must add
# up to the 100-drop concentrate the text promises.
DROPS = {
    "ambroxan": 20,
    "vanilla": 15,
    "lavender": 18,
    "sichuan pepper": 8,
    "star anise": 6,
    "bergamot": 33,
}

RECIPE = """Sauvage at home, an inspired-by blend, not Dior's formula. Build a 100-drop concentrate (about 5 ml), base first, heart next, top last.
Base: ambroxan 10% dilution, 20 drops (20%), amber-woody warmth; vanilla absolute, 15 drops (15%), rounds and sweetens.
Heart: lavender oil, 18 drops (18%), clean aromatic calm; Sichuan pepper tincture, 8 drops (8%), tingling heat; star anise oil, 6 drops (6%), a whisper of licorice.
Top: Calabrian bergamot, bergaptene-free, 33 drops (33%), bright citrus sparkle.
Rest the capped concentrate 4 weeks in a cool dark place, shaking daily in week one; sniff on a strip at day 7 and 14.
Dilute 5 ml concentrate into 25 ml perfumer's alcohol (190 proof) for about 17%, an eau de parfum; rest 48 hours, chill and filter if cloudy.
Safety: patch-test one drop on your inner forearm, wait 24 hours; bergamot is phototoxic, no sun on treated skin for 12 hours; alcohol is flammable, mix by an open window away from flame; store in dark glass, cool, away from children."""

GATE_MIN = 1
GATE_MAX = 1000


def check_proportions(text):
    """Every material must appear with its stated drop count, and the
    counts must sum to the 100-drop concentrate the recipe promises."""
    total = 0
    for material, drops in DROPS.items():
        pattern = r"%s.*?%d drops" % (re.escape(material), drops)
        if not re.search(pattern, text, re.IGNORECASE):
            raise SystemExit("proportions failed: %s %d drops not found" % (material, drops))
        total += drops
    if total != 100:
        raise SystemExit("proportions failed: drops sum to %d, need 100" % total)


def check_gate(text):
    """Fail loudly if the entry would fail the platform gate."""
    if not text.strip():
        raise SystemExit("gate failed: entry is blank")
    size = len(text)
    if size < GATE_MIN or size > GATE_MAX:
        raise SystemExit("gate failed: %d chars, need %d-%d" % (size, GATE_MIN, GATE_MAX))
    text.encode("utf-8")


def main():
    check_gate(RECIPE)
    check_proportions(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print("wrote %s: %d chars" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
