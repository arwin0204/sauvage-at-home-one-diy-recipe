#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY recipe that rebuilds the Dior Sauvage scent
at home from its public notes (Calabrian bergamot top; Sichuan pepper,
lavender and star anise heart; ambroxan and vanilla base), with
measurable proportions, mixing order, maceration and dilution steps,
and safety notes, to /output/entry.txt.

Deterministic: no randomness, no time, no network, no input files.
"""

import os

ENTRY = """Sauvage at Home \u2014 DIY Inspired-By Eau de Parfum (30 ml, ~15%)

Concentrate (90 drops \u2248 4.5 ml). Base first: ambroxan 10% solution, 14 drops; vanilla absolute, 12 drops. Heart: lavender oil, 20 drops; star anise oil, 6 drops; Sichuan pepper oil, 8 drops. Top last: Calabrian bergamot oil, 30 drops.

Method: 1. Blend the base oils in a 30 ml amber glass bottle, add the heart oils, then the bergamot. 2. Cap and rest the concentrate 48 hours in a cool, dark place. 3. Add perfumer's alcohol (190 proof) up to 30 ml total and shake well \u2014 final concentration \u224815%, eau de parfum strength. 4. Macerate 14 days, shaking daily, then wear.

Safety: patch-test one diluted drop on your inner forearm and wait 24 hours before wearing. Perfumer's alcohol is highly flammable \u2014 no flames or sparks; mix in a ventilated room. Bergamot can make skin sun-sensitive, so don't spray before sun exposure. Store the bottle upright, cool and dark, out of children's reach.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
