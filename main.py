"""Write one short DIY perfume recipe to /output/entry.txt.

The recipe is an original inspired-by blend assembled from the publicly
listed notes of Coco Mademoiselle. It is not the commercial formula.
Standard library only, no network, same output on every run.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 800

TITLE = "Lychee Sunbeam: a weekend inspired-by blend"
DISCLAIMER = (
    "From Coco Mademoiselle's public notes; my own blend, "
    "not the original formula, not affiliated."
)
IDEA = (
    "Idea: a juicy lychee-rose heart between bright citrus "
    "and a soft patchouli-vanilla cushion."
)
EQUIPMENT = (
    "You need: a 10 ml glass spray bottle, 8 ml high-proof vodka, "
    "craft-store essential or fragrance oils, a dropper."
)

# (tier, [(drops, oil), ...]) -- poured base first so the heavy oils settle in.
TIERS = [
    ("Base", [(4, "patchouli"), (2, "vetiver"), (3, "vanilla"), (3, "white musk")]),
    ("Heart", [(4, "May or plain rose"), (2, "jasmine"), (3, "lychee")]),
    ("Top", [(5, "Sicilian or sweet orange"), (4, "bergamot")]),
]

FINISH_STEPS = [
    "Pour in the vodka, cap and shake for 30 seconds.",
    "Rest overnight in a dark cupboard, then shake again.",
    "Mist onto a paper strip or scarf. Too heavy? Add 2 drops orange.",
]


def drops_phrase(items):
    parts = []
    for count, oil in items:
        unit = "drop" if count == 1 else "drops"
        parts.append(f"{count} {unit} {oil}")
    return ", ".join(parts)


def build_recipe():
    steps = []
    for tier, items in TIERS:
        steps.append(f"{tier}: {drops_phrase(items)}.")
    steps.extend(FINISH_STEPS)

    total = sum(count for _, items in TIERS for count, _ in items)
    lines = [TITLE, DISCLAIMER, "", IDEA, EQUIPMENT, "", "Steps:"]
    for number, step in enumerate(steps, start=1):
        lines.append(f"{number}. {step}")
    lines.append("")
    lines.append(f"{total} drops in 8 ml; about 10 minutes of mixing.")
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    if not text.strip() or len(text) > MAX_CHARS:
        sys.exit(f"recipe length {len(text)} is outside 1..{MAX_CHARS}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
