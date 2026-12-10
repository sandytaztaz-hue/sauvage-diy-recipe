#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY recipe for a Sauvage-style EDP to
/output/entry.txt (the make.fun harness output path).

Batch math: 4.5 ml concentrate + 25.5 ml perfumer's alcohol = 30 ml
at 15%. Concentrate parts sum to 4.5 ml (0.9 + 0.3 + 0.9 + 0.6 +
0.45 + 1.35), i.e. 90 drops at 0.05 ml per drop.
"""

import os

RECIPE = (
    "Sauvage-style DIY EDP, 30 ml at 15%. "
    "Concentrate (4.5 ml, 90 drops, 1 drop = 0.05 ml): "
    "mix base first, then heart, then top. "
    "Base: ambroxan 10% dilution 0.9 ml (18 drops); "
    "vanilla absolute 10% dilution 0.3 ml (6 drops). "
    "Heart: lavender 0.9 ml (18 drops); "
    "Sichuan pepper 0.6 ml (12 drops); "
    "star anise 0.45 ml (9 drops). "
    "Top: bergamot FCF 1.35 ml (27 drops). "
    "Add 25.5 ml perfumer's alcohol. "
    "Rest 21 days in a cool dark place, shaking daily for the first week; "
    "chill 24 h, filter, bottle in dark glass. "
    "Safety: patch-test on the inner arm 24 h before wearing; "
    "bergamot FCF is bergapten-free, avoid sun on sprayed skin anyway; "
    "alcohol is flammable, no flame, ventilate while mixing; "
    "store cool, dark, away from children."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
