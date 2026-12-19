#!/usr/bin/env python3
"""DIY perfume recipe inspired by Black Opium — 10g batch, 15% fragrance."""

import os

# Fragrance oils in grams, grouped by note family.
BASE = {"vanilla": 0.40, "patchouli": 0.18, "cedarwood": 0.14}
HEART = {"coffee": 0.28, "jasmine": 0.20, "orange blossom": 0.12}
TOP = {"bergamot": 0.08, "pink pepper": 0.04, "pear": 0.06}
ALCOHOL_G = 8.50

RECIPE = """DIY perfume inspired by Black Opium (10g, 15% fragrance)
Dark coffee-vanilla warmth with a sparkling pear-pepper opening.
Base: vanilla 0.40g, patchouli 0.18g, cedarwood 0.14g
Heart: coffee 0.28g, jasmine 0.20g, orange blossom 0.12g
Top: bergamot 0.08g, pink pepper 0.04g, pear 0.06g
Perfumer's alcohol (190-proof) 8.50g
Method: on a 0.01g scale, weigh base notes first, then heart, then
top (least volatile first) into a dark glass bottle. Add alcohol,
swirl gently, seal. Macerate 14 days in a cool dark place, shaking
daily; rest 2 more days, then filter if cloudy.
Safety: patch-test on inner elbow, wait 24h; stop if irritation.
Keep away from flame and eyes; not for children."""


def self_check():
    fragrance = sum(BASE.values()) + sum(HEART.values()) + sum(TOP.values())
    assert abs(fragrance - 1.50) < 1e-9, fragrance
    assert abs(fragrance + ALCOHOL_G - 10.00) < 1e-9
    assert abs(fragrance / 10.00 - 0.15) < 1e-9  # 15% fragrance load
    assert len(RECIPE) <= 1000, len(RECIPE)
    for group in (BASE, HEART, TOP):
        for name, grams in group.items():
            assert f"{name} {grams:.2f}g" in RECIPE, name
    assert f"{ALCOHOL_G:.2f}g" in RECIPE
    for phrase in ("14 days", "rest 2", "patch-test", "24h"):
        assert phrase in RECIPE, phrase
    return fragrance


def main():
    self_check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"OK: {len(RECIPE)} chars, fragrance 1.50g + alcohol 8.50g = 10.00g")


if __name__ == "__main__":
    main()
