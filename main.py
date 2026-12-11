#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe, round 2.

Mechanism change from round 1: weighed in grams on a 0.01 g scale
instead of counted in drops, built as three accords in sequence
(base first, floral heart, saffron last), two-stage maceration with
a blotter test for judging when it has settled.
"""

import os

RECIPE = (
    "Weigh it, don't count drops: a 0.01 g scale makes it repeatable. "
    "30 ml at 20%.\n\n"
    "Buy absolutes pre-diluted at 10% in DPG so they pour: ambroxan, "
    "amberwood, hedione, ethyl maltol, fir balsam, jasmine sambac, "
    "cedarwood Atlas, oakmoss, saffron absolute 1%, perfumer's alcohol "
    "(96% ethanol), 30 ml atomiser.\n\n"
    "Concentrate 6.00 g, base first: ambroxan 10% 2.10 g, amberwood "
    "0.90 g, ethyl maltol 10% 0.60 g, fir balsam 10% 0.45 g, cedarwood "
    "0.30 g, oakmoss 10% 0.12 g. Rest 24 h, then hedione 0.75 g and "
    "jasmine 10% 0.30 g, saffron 1% "
    "0.48 g last so its sparkle stays on top. Saffron over amberwood "
    "and balsam is the spine; ambroxan gives the ambergris glow, ethyl "
    "maltol the burnt sugar cane.\n\n"
    "Stir in 24.0 g perfumer's alcohol. Macerate 3 weeks dark, shake "
    "daily week one. Settled when the alcohol bite is gone and a 6-hour "
    "blotter still smells of warm amber. Two sprays, no "
    "rubbing; it projects, skip the third. Store cool and dark, "
    "patch-test first; oakmoss stays under skin limits at this dose."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {path}")


if __name__ == "__main__":
    main()
