#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Pure stdlib, deterministic.
"""
import os

# Every ingredient in grams; the amounts must sum to the stated total.
INGREDIENTS = [
    ("perfumer's alcohol", 24.50),
    ("blackcurrant accord", 0.60),
    ("pear accord", 0.60),
    ("iris accord", 0.50),
    ("jasmine absolute (perfumery dilution)", 0.80),
    ("orange blossom accord", 0.60),
    ("praline accord", 0.90),
    ("vanilla absolute (perfumery dilution)", 0.70),
    ("patchouli oil", 0.30),
    ("tonka bean accord", 0.50),
]
TOTAL_GRAMS = 30.00

ENTRY = """Sweet Life — kitchen perfume inspired by La Vie Est Belle (original, from public notes), 30.00g total.
Weigh (0.01g scale) into a clean glass bottle: perfumer's alcohol 24.50g. Top: blackcurrant accord 0.60g, pear accord 0.60g. Heart: iris accord 0.50g, jasmine absolute (perfumery dilution) 0.80g, orange blossom accord 0.60g. Base: praline accord 0.90g, vanilla absolute (perfumery dilution) 0.70g, patchouli oil 0.30g, tonka bean accord 0.50g.
1) Add base, then heart, then top notes. 2) Add alcohol, cap, swirl 1 minute until clear. 3) Label/date it; macerate sealed in darkness 14 days, shaking gently daily for 7 days. 4) Rest 2 days; decant to a spray bottle, coffee-filtering first if cloudy.
Patch test: spray your inner wrist, wait 24 hours, and do not wear it if irritation appears."""


def main() -> None:
    total = round(sum(grams for _, grams in INGREDIENTS), 2)
    assert total == TOTAL_GRAMS, f"ingredients sum to {total}g, not {TOTAL_GRAMS}g"
    # Self-check: every weighed ingredient is named in the recipe text
    # with the same gram amount, so the printed blend matches the table.
    for name, grams in INGREDIENTS:
        assert f"{name} {grams:.2f}g" in ENTRY, f"{name} missing from entry"
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == ENTRY, "written entry does not read back unchanged"


if __name__ == "__main__":
    main()
