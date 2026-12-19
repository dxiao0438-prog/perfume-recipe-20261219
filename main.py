import os

RECIPE = """Black Opium-inspired coffee-vanilla perfume (10 g batch, ~15% oils)
Top: pear 0.15g, pink pepper 0.05g, orange blossom 0.10g
Heart: black coffee absolute/CO2 0.35g, jasmine 0.20g
Base: vanilla 0.45g, patchouli 0.12g, cedarwood 0.08g
Perfumer's alcohol (190-proof) 8.50g. Total 10.00g.
1. Weigh base oils first, then heart, then top (least volatile first) into an amber glass vial; swirl to blend.
2. Add alcohol, cap tightly, shake 30 seconds.
3. Macerate in a dark, cool place 14 days, shaking daily; the coffee-vanilla deepens and the pepper softens.
4. Rest 2 more days, filter if cloudy, then bottle.
Use: 1-2 sprays on pulse points.
Safety: patch-test on inner elbow and wait 24h; stop if red or itchy. Flammable: keep from flame, eyes and children. Avoid broken skin; not for ingestion."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
