# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/akdeaso/kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/akdeaso/kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the [make.fun](https://make.fun) bounty
[Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b):
one short DIY perfume recipe built only from the public notes.

## The recipe

**Praline Iris — 50.00 g at 20%, weighed.** Nine fragrance oils/accords
named for the public notes (blackcurrant and pear on top; iris, jasmine
and orange blossom at the heart; praline, vanilla, patchouli and tonka
bean at the base) sum to a 10.00 g concentrate; plus 40.00 g perfumer's
ethanol the batch closes at exactly 50.00 g and 20%. Every ingredient is
at least 0.60 g, weighable on a 0.1 g kitchen scale. Weigh base, heart,
then top, add the ethanol in two halves, macerate 14 days in the dark
with a daily shake, rest 24 hours — and patch-test before wearing.

## How it works

`main.py` (Python standard library only) audits the formula in code
before writing: concentrate sums to 10.00 g, batch closes at 50.00 g,
concentration is exactly 20%, every note appears with its grams, the
text fits the 1–800 character gate, and the patch-test note closes it.
It writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
