"""Sauvage at Home entry.

Writes one short DIY recipe to /output/entry.txt. The formula is an
original inspired-by blend built from the public note architecture:
bergamot on top, Sichuan pepper, lavender and star anise in the heart,
ambroxan and vanilla at the base. Proportions are by weight for a 10 g
concentrate, then diluted to a wearable strength.
"""

import os

RECIPE = (
    "Inspired-by Sauvage, 10 g concentrate by weight: ambroxan 3.0 g, "
    "bergamot oil (FCF) 2.2 g, lavender oil 1.4 g, Sichuan pepper CO2 "
    "0.5 g, star anise oil 0.3 g, vanilla absolute 0.6 g, hedione 1.5 g, "
    "iso E super 0.5 g. Warm the ambroxan and vanilla in a water bath "
    "until pourable, stir in hedione and iso E super, then lavender, "
    "pepper and anise, and the bergamot last off the heat. Rest sealed "
    "and dark 14 days, shaking daily. Dilute 15% concentrate in 85% "
    "perfumer's alcohol for an eau de toilette strength, rest 7 more "
    "days, filter, then bottle. Safety: patch-test 24 h before wearing, keep "
    "away from flame (alcohol is flammable), blend with ventilation, "
    "store cool and dark, never ingest, keep off broken skin and eyes."
)

MAX_CHARS = 1000


def build_entry() -> str:
    text = " ".join(RECIPE.split())
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    for required in ("bergamot", "Sichuan pepper", "lavender",
                     "star anise", "ambroxan", "vanilla",
                     "patch-test", "flammable", "ventilation"):
        assert required in text, required
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
