#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Good Girl's public notes.

Uses only the listed public notes: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao, and vanilla. Stdlib only,
deterministic, no network access.
"""

import os
from pathlib import Path

RECIPE = """Good Girl, Inspired: Kitchen Perfumery (30 g, ~15% fragrance)

Cosmetic-grade, pre-diluted oils/extracts only; weigh (0.01 g scale):
- Perfumer's alcohol (carrier): 25.5 g
- Vanilla (base): 1.2 g
- Tonka bean (base): 0.8 g
- Cacao (base): 0.6 g
- Jasmine sambac (heart): 0.6 g
- Tuberose (heart): 0.5 g
- Coffee (top): 0.5 g
- Almond (top): 0.3 g

Mixing: Sanitise a dark glass spray bottle. Add base notes
(vanilla, tonka, cacao), then heart (jasmine sambac, tuberose),
then top (coffee, almond). Add alcohol, cap, shake gently 1 minute.

Maceration/curing: Rest cool and dark for 14-21 days, shaking
gently daily in week one, then undisturbed. Test after day 14;
the scent softens and rounds out as it cures.

Safety: Patch-test a drop on the inner elbow; wait 24 hours and
stop if redness/itching occurs. External use only: never ingest;
keep from eyes, broken skin, children, heat, and flame.
"""


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
