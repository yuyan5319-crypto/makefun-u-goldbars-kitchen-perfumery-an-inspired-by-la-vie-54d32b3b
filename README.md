# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/yuyan5319-crypto/makefun-u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/yuyan5319-crypto/makefun-u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

`main.py` (pure Python stdlib, deterministic) writes one short DIY perfume
recipe to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`): an
original 30.00g kitchen blend inspired by La Vie Est Belle's public notes —
blackcurrant and pear on top; iris, jasmine and orange blossom in the heart;
praline, vanilla, patchouli and tonka bean at the base — with every
ingredient in grams, simple mixing and maceration steps, and a closing
patch-test safety note. It self-checks that the grams sum to 30.00g and that
the text fits the 1–800 character gate before writing.

Run: `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`
