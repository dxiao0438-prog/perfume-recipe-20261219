# Kitchen Perfumery — Inspired by Black Opium

![make.fun](https://img.shields.io/badge/make.fun-entry-blue)
![Python](https://img.shields.io/badge/python-3.x-green)
![Batch](https://img.shields.io/badge/batch-10g%20%2F%2015%25-purple)

A DIY perfume recipe inspired by Black Opium: a 10g small batch at
15% fragrance load (1.50g fragrance oils + 8.50g perfumer's alcohol),
with full top / heart / base note breakdown in grams, mixing order
(base → heart → top, least volatile first), 14-day maceration plus
2-day rest, and patch-test safety notes. The recipe text is 682
characters, within the 1000-character limit.

## Run

```bash
python3 main.py
```

Writes the recipe to `/output/entry.txt` (creating `/output` if
needed) and runs built-in assertions verifying the gram totals
(1.50g + 8.50g = 10.00g), the 15% fragrance load, the character
limit, and that every ingredient and step appears in the text.
