"""Kitchen-table perfume inspired by Libre's public notes.

Framings I sketched before choosing the final recipe card:
  1. A 10 g tester vial, mostly alcohol, notes listed as drops.
  2. A solid balm version with beeswax instead of a spray base.
  3. A 30 g spray built note by note, every ingredient weighed.
  4. A lavender-first cologne that skips the darker base notes.
  5. A two-bottle layering set, bright top over a warm base.
  6. A roll-on in fractionated coconut oil for sensitive noses.

Number three wins: one small bottle, honest gram weights a kitchen
scale can actually measure, the full top-heart-base arc from the
public note list, and steps a first-timer can finish in an evening.
It is an original inspired-by blend, not the proprietary formula.
"""

import os
from pathlib import Path

RECIPE = """Lavender Over Citrus — an original inspired-by-Libre kitchen perfume (30 g bottle)

You need: a kitchen scale (0.01 g if possible), a clean 30 ml spray bottle, a small glass jar, a funnel.

Ingredients, weighed in grams:
Top: lavender essential oil 1.20 g; mandarin essential oil 0.60 g; blackcurrant bud absolute 0.15 g; petitgrain essential oil 0.30 g.
Heart: orange blossom absolute 0.45 g; jasmine absolute 0.30 g (the lavender above carries into the heart, as in the public notes).
Base: synthetic musk oil 0.60 g; vanilla absolute 0.45 g; cedarwood essential oil 0.30 g; ambergris-style accord (ambroxan) 0.15 g.
Carrier: perfumer's alcohol (or high-proof unflavoured vodka) 25.50 g.
Total: 30.00 g.

Method:
1. Put the jar on the scale, tare it, and add the base ingredients first, then the heart, then the top notes, taring between each.
2. Swirl gently for a minute so the absolutes loosen; if the vanilla is stubborn, stand the jar in warm (not hot) tap water for two minutes. Do not shake hard.
3. Pour in the alcohol slowly, swirl again until everything looks evenly dissolved, then funnel into the spray bottle.
4. Macerate: cap tightly, label with the date, and rest it in a cool dark cupboard for 14 days, swirling once a day. The citrus softens and the lavender and vanilla marry.
5. After resting, spray once on a paper strip, wait ten minutes, then judge; if it feels sharp, rest another week.

Safety: patch-test first — one spray on the inner elbow, wait 24 hours, and stop using it if skin reddens or itches; keep away from eyes and flames.

This is my own inspired-by interpretation of the published notes, not the proprietary Libre formula.
"""


def main() -> None:
    grams = [1.20, 0.60, 0.15, 0.30, 0.45, 0.30, 0.60, 0.45, 0.30, 0.15, 25.50]
    assert abs(sum(grams) - 30.00) < 0.001, sum(grams)
    for token in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                  "orange blossom", "jasmine", "musk", "vanilla",
                  "cedar", "ambergris", "patch-test", "Macerate", " g"):
        assert token.lower() in RECIPE.lower(), token
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(f"recipe written: {len(RECIPE)} chars, {len(RECIPE.split())} words")


if __name__ == "__main__":
    main()
