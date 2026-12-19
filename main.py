import os

RECIPE = """Kitchen Perfumery: Inspired-by Black Opium (10g, 15%)
Fragrance oil 1.50g + perfumer's alcohol 8.50g = 10.00g.
Top: bergamot 0.20g, pink pepper 0.10g, pear 0.15g.
Heart: coffee 0.35g, jasmine 0.25g, orange blossom 0.15g.
Base: vanilla 0.20g, patchouli 0.07g, cedarwood 0.03g.
Method: Weigh base, heart, then top notes into a clean glass vial (least volatile first). Add alcohol, cap, shake 30s. Macerate 14 days in a dark cupboard, shaking daily; rest 2 days, then filter if cloudy.
Use: Spray once on skin; patch-test on inner elbow and wait 24h before regular use. Avoid eyes, broken skin, and open flame. For personal use only; not a copy of the original."""


def main():
    assert len(RECIPE) <= 1000, len(RECIPE)
    notes = [0.20, 0.10, 0.15, 0.35, 0.25, 0.15, 0.20, 0.07, 0.03]
    assert abs(sum(notes) - 1.50) < 1e-9
    assert abs(sum(notes) + 8.50 - 10.00) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
