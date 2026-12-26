#!/usr/bin/env python3
"""Write the Santal 33 kitchen-table perfume recipe to /output/entry.txt.

The recipe is a fixed, self-checked text: 100 g batch, grams per ingredient,
maceration and curing steps, and a patch-test warning, all in <= 1000 chars.
"""

import os
import re
from pathlib import Path

ENTRY = """Santal 33 at the Kitchen Table — beginner's 100 g batch

Weigh into a glass jar on a 0.1 g scale:
- Perfumer's alcohol (190-proof): 78.0 g
- Sandalwood oil: 7.0 g
- Ambroxan 10% in DPG (ambrox warmth): 4.0 g
- Cedarwood Atlas oil: 3.0 g
- Orris (iris) butter 10%: 2.5 g
- Cypriol oil (dry papyrus): 2.0 g
- Cardamom oil: 1.5 g
- Violet leaf absolute 10%: 1.0 g
- Rectified birch tar 10% (leather): 1.0 g
Total 100.0 g (22% parfum strength).

Stir with a glass rod until clear. Seal, label with the date, and
macerate 4 weeks in a cool dark cupboard: shake daily the first week,
then leave it while sandalwood, iris and leather melt together. Filter
through a paper coffee filter into a spray bottle; rest 3 days. Creamy sandalwood leads, cardamom and violet sparkle on top, and
a dry cedar-leather trail lasts all day on cloth.

Patch-test first: dab a drop inside your elbow, wait 24 hours, stop if
redness or itching appears. Keep off broken skin and eyes, and away
from flames — it is flammable.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1..1000"
    assert text.strip(), "entry must not be only white space"
    grams = [float(g) for g in re.findall(r": ([\d.]+) g", text)]
    assert len(grams) == 9 and abs(sum(grams) - 100.0) < 1e-9, f"grams sum {sum(grams)}"
    for note in ("sandalwood", "cardamom", "iris", "violet",
                 "ambrox", "leather", "papyrus", "cedar"):
        assert note in text.lower(), f"missing Santal 33 note: {note}"
    assert "patch-test" in text.lower() and "macerate" in text.lower()
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"OK entry.txt written: {len(text)} chars (gate <= 1000)")


if __name__ == "__main__":
    main()
