"""Write the Sauvage-at-home DIY recipe entry text."""

import os

TEXT = """SAUVAGE AT HOME (inspired-by, not Dior's formula) — 20 g, 15% EDP
Concentrate 3.00 g (0.01 g scale): Calabrian bergamot FCF oil 0.96 g (top); Sichuan pepper oil 0.30 g, true lavender oil 0.45 g, star anise oil 0.12 g (heart); ambroxan 0.84 g, vetiver oil 0.12 g, patchouli oil 0.12 g, vanillin/vanilla 0.09 g (base). Bright citrus opens, peppered lavender/anise sparkles, dry amber-vanilla lasts.
Mix: ventilate, gloves on. Warm (not hot) 5 g 96% perfumer's alcohol in glass, dissolve ambroxan+vanillin, add base, heart, then bergamot; stir. Seal, dark/cool, macerate 7 days, shake daily. Add 12 g alcohol (17 g total; 3/20=15%), rest 3 weeks, shake weekly; chill 24 h, paper-filter into spray bottle, label/date. Rest 48 h before wearing.
Safety: patch-test inner elbow 24 h; stop if irritated. Check each supplier's IFRA/SDS limits. Alcohol is flammable—no flame/heat, ventilate, no smoking. Store upright, dark, cool, away from children; external use only.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
