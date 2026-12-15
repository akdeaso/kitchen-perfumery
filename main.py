"""Entry for 'Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe'.

Writes one short DIY perfume recipe, built only from the public notes,
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
The formula is audited in code before writing: the nine note oils sum
to a 10.00 g concentrate, plus 40.00 g ethanol = a 50.00 g batch at
exactly 20%. Standard library only.
"""

import os
import sys

# Grams of fragrance oil/accord per public note, top to base.
FORMULA = {
    "blackcurrant": 0.60,
    "pear": 0.80,
    "iris": 1.20,
    "jasmine": 1.00,
    "orange blossom": 0.80,
    "praline": 2.20,
    "vanilla": 1.60,
    "patchouli": 0.80,
    "tonka bean": 1.00,
}
ETHANOL_G = 40.00
BATCH_G = 50.00
MAX_CHARS = 800

ENTRY = """Praline Iris, inspired by La Vie Est Belle — 50.00 g at 20%, weighed
Fragrance oils/accords named for each note; 0.1 g kitchen scale.
Pear sparkle, powdery iris, praline-vanilla warmth.
TOP: blackcurrant 0.60 g, pear 0.80 g
HEART: iris 1.20 g, jasmine 1.00 g, orange blossom 0.80 g
BASE: praline 2.20 g, vanilla 1.60 g, patchouli 0.80 g, tonka bean 1.00 g
Perfumer's ethanol 40.00 g. Concentrate 10.00 g + ethanol 40.00 g = 50.00 g (20%).
1) In a clean glass bottle weigh base, then heart, then top, taring after each; swirl 30 seconds.
2) Add half the ethanol, swirl, add the rest; cap and shake 10 seconds.
3) Macerate 14 days in a dark cupboard, shaking 10 seconds daily; rest 24 hours, then spray.
Patch-test one spray on your inner wrist and wait 24 hours before wearing it."""


def validate(text):
    concentrate = round(sum(FORMULA.values()), 2)
    if concentrate != 10.00:
        raise ValueError("concentrate must sum to 10.00 g, got %.2f" % concentrate)
    if round(concentrate + ETHANOL_G, 2) != BATCH_G:
        raise ValueError("batch must close at 50.00 g")
    if round(concentrate / BATCH_G * 100) != 20:
        raise ValueError("concentration must be exactly 20%")
    if min(FORMULA.values()) < 0.1:
        raise ValueError("every ingredient must weigh on a 0.1 g scale")
    for note, grams in FORMULA.items():
        if "%s %.2f g" % (note, grams) not in text:
            raise ValueError("missing note with grams: %s" % note)
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if not text.rstrip().endswith("before wearing it."):
        raise ValueError("patch-test note must close the recipe")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
