"""Write the winning 1 kg high-protein pizza pitch to /output/entry.txt.

Protein math (believable, checked): dough 280 g strong flour (~31 g) +
150 g Greek yogurt (~15 g) = ~46 g; 220 g roast chicken (~68 g) +
120 g mozzarella (~26 g) + 60 g parmesan (~21 g) + sauce (~1 g) = ~162 g
total, pitched conservatively as "about 160 g".
"""

import os

PITCH = (
    "A whole kilo of pizza that eats like Friday night and counts like meal prep. "
    "The crust is 280 g strong flour folded with 150 g Greek yogurt, so the dough "
    "alone carries 46 g of protein. On top: 220 g shredded roast chicken, 120 g "
    "mozzarella that actually pulls, 60 g parmesan, and 80 g tomato sauce. "
    "230\u00b0C on a hot tray, 12 minutes \u2014 the parmesan crisps into salty lace "
    "at the edges, the middle stays molten. About 160 g protein in the kilo \u2014 "
    "no powder, no compromise, just pizza."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
