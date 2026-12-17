#!/usr/bin/env python3
"""Kitchen Candle entry for make.fun: writes the 893-char recipe to /output/entry.txt."""

import os

ENTRY = """Mahogany Teakwood-inspired kitchen candle (my original blend from the public notes, 200g)
Need: 220ml heatproof jar (75mm mouth), scale, thermometer, double boiler.
Wax: 184g soy wax. Candle fragrance oils 16g total (8% of 200g): rich mahogany 6.4g, black teakwood 4.8g, dark oak 3.2g, frosted lavender 1.6g. Wick: 1g pre-tabbed ECO-14 cotton wick, stuck centred in the jar.
1 Warm the jar 10 minutes in a 50C oven so the wax sets without wet spots.
2 Melt wax in the double boiler to 82C, stirring; never let it smoke.
3 Off heat, cool to 68C. Add all fragrance, stir slowly 2 minutes so it binds, not burns off.
4 At 57C pour slowly down the jar wall, wick held centred by a peg across the mouth. Tap gently to release bubbles.
5 Cool undisturbed 24 hours, lid, cure 10 days (label the pour date); woods deepen, lavender stays a cool top note.
Safety: trim the wick to 5mm before every burn."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
