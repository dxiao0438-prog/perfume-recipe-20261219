# Kitchen Perfumery — Inspired by Black Opium

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/dxiao0438-prog/perfume-recipe-20261219/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/dxiao0438-prog/perfume-recipe-20261219/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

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
