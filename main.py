"""Baccarat Rouge 540 home recipe — 50 ml EDP at 20%.

Writes the recipe to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Concentrate math: 200 drops ~= 10 ml; + 40 ml perfumer's alcohol = 50 ml at 20%.
Oakmoss check: 10 drops of a 10% dilution = 0.05 ml neat in 50 ml = 0.1%,
inside the IFRA 0.1% limit for oakmoss absolute in fine fragrance.
"""

import os

RECIPE = (
    "BR540 at home — 50 ml EDP at 20%.\n"
    "\n"
    "Concentrate, 200 drops (10 ml). Top: saffron 10% tincture 20, jasmine absolute 40. "
    "Heart: cedarwood Virginia 30 (amberwood), ambergris tincture 3% 20, ambroxan 10% 40. "
    "Base: fir balsam absolute 20, ethyl maltol 10% 20 (sugar-cane sweetness), oakmoss 10% 10.\n"
    "\n"
    "Blend in that order. Rest 24 hours, add 40 ml perfumer's alcohol (95%), shake daily "
    "for a week, then macerate 4 weeks cool and dark. Strain through a coffee filter if cloudy; "
    "bottle in amber glass.\n"
    "\n"
    "Wear: 2 sprays on pulse points, 8-10 hours. Ready when the alcohol sharpness is gone "
    "and the saffron-amber warmth turns round and sweet.\n"
    "\n"
    "Safety: patch-test your inner arm, wait 24 hours. Oakmoss is 0.1% neat in the finished "
    "bottle, inside IFRA limits. Saffron can stain light fabric — spray under clothes. "
    "Use within 12 months.\n"
    "\n"
    "Find it: ambroxan, ethyl maltol, fir balsam and oakmoss from a perfumery supplier; "
    "saffron threads from a spice shop, tinctured 10% in alcohol for a week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
