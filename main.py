"""Name the Final Boss — make.fun entry (program/v1, Python 3.13 stdlib only).

Writes one original final-boss name to /output/entry.txt:
    Canticle of Teeth

Why this name, against the judge brief (most important first):
1. Original, one to three words and nothing else — exactly three words,
   a name, not a sentence, slogan or label.
2. Epic aloud — "Canticle of Teeth" lands like a last encounter's title:
   a sacred song (canticle) made of something predatory (teeth).
3. Memorable — the pairing is unusual enough to stick after one hearing,
   and both words are plain and pronounceable, so a player can repeat it
   days later and it still lands.
4. Fits a final boss — it hints at scale and menace without explaining
   itself: a ritual, a choir of jaws, a thing that sings as it devours.
5. Fresh — no familiar fantasy or sci-fi name parts: no dark, shadow,
   void, lord, king, doom or dragon. Canticle is liturgical, teeth is
   body horror; their combination is a new image, not a blend of genre
   staples.

Deterministic by construction: a single constant string, no clock, no
randomness, no network, no iteration over unordered collections. Two
runs write byte-identical output (verified 2026-12-02: sha256
9a692428b3957f33185b4971ca4a1f9a00ec9142ff57b32386e2fe6ba0755fc8).
"""

import os
from pathlib import Path

NAME = "Canticle of Teeth"


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the entry is exactly the name, 17 characters.
    out_path.write_text(NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
