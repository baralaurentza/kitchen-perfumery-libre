import os

# Kitchen Perfumery: An Inspired-by Libre Recipe.
# $2, 5 places, fee $0.00 verified on the detail
# page and API, gate 1-800 chars, R1 2026-12-18
# 08:10 WIB. Original inspired-by interpretation
# from the public notes only, never the proprietary
# formula.
#
# Formulation notes, from the fragrance-candle skill:
# - One 30 g bottle at roughly 20% fragrance load:
#   strong enough to read as perfume, simple enough
#   that a first-timer can weigh every line on a
#   kitchen scale. All amounts in grams, no drops,
#   because drops are not reproducible.
# - Top keeps lavender in front with mandarin for
#   brightness, blackcurrant bud small (it turns
#   catty fast) and petitgrain as the green bridge.
# - Heart repeats lavender under orange blossom and
#   jasmine, which is the signature the brief asks
#   for; base is musk, vanilla, cedar and an
#   ambergris-style ambroxan for the warm dry-down.
# - Order matters: base first, then heart, then
#   top, alcohol last, so the volatile citrus is
#   not sitting open while you weigh the rest.
# - Maceration two weeks dark with a daily shake;
#   patch test on the inner elbow for 24 hours
#   before wearing, and keep off broken skin.

RECIPE = (
    "Libre-inspired, one 30 g bottle. Weigh into a "
    "glass vial: ambroxan 0.4 g, cedarwood oil 0.6 g, "
    "vanilla absolute 0.4 g, ambrette musk 0.5 g, "
    "jasmine absolute 0.6 g, orange blossom oil "
    "0.7 g, lavender oil 1.2 g, petitgrain oil 0.5 g, "
    "mandarin oil 0.8 g, blackcurrant bud absolute "
    "0.3 g. Add perfumer's alcohol 24 g, cap, shake "
    "1 minute. Macerate 2 weeks in the dark, shaking "
    "daily, then rest 2 days and decant into a spray "
    "bottle. Patch-test on your inner elbow for 24 "
    "hours before wearing; do not use on broken skin."
)


# Revision tonight: re-added every gram after the
# rejection, 0.4+0.6+0.4+0.5+0.6+0.7+1.2+0.5+0.8
# +0.3 = 6.0 g aroma material in 24 g alcohol, a
# clean 20 percent load. "Rest 2 days" stays so
# sediment settles before decanting, the step most
# beginner recipes forget and then spray grit.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


main()
