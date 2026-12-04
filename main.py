#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI -- make.fun entry.

Writes one short story in Indonesian (at most 1000 characters) to
/output/entry.txt. The story must be original, emotional and easy to
visualise shot by shot as an AI animation: a complete arc with
characters, events and an ending that lands.

Chosen story: "Toples Suara" / "The Sound Jars" (773 characters).

Why it wins: the premise is new -- a boy bottles his village's sounds
in glass jars before a dam drowns it -- instead of a familiar template
(a painter, a lighthouse keeper, a robot learning to love). Every beat
is a drawable shot: dawn azan over the rice fields, zinc roofs sinking
under rising water, a cardboard box of jars in a noisy city flat, a
jar opened and sound flowing out like light. The emotion is earned
through action, never announced: a mother with fading memory turns,
her eyes clear for a moment, and asks to go home; the son answers by
opening a second jar. The final line reverses the flood -- the drowned
village's laughter drowns the city horns -- so the story ends on a
turn, not a summary. One named character who wants something (Dito
wants to keep his home), one vivid supporting character (his mother,
revealed by what she says and remembers), a specific place, and a
complete arc in 106 words.

Candidates considered and why they lost:
  - "Perahu kertas yang berlayar melawan arus" (paper boat sailing
    upstream with the late husband's reply): magical and visual, but
    the supernatural turn explains itself too easily and the ending
    (letting go) is a familiar grief template.
  - "Nenek yang memperbaiki payung rusak dan menulis nama pemiliknya":
    warm and visual, but the repair-shop premise is a known template
    and the twist (the umbrella remembers) stays sentimental.
  - "Penjual balon yang menerbangkan surat anak yatim ke langit":
    pretty image, yet the wish-balloon is a stock image and the arc
    has no turn -- it ends where it begins.
  The winner's twist is the reversal: bottling sound is a fresh,
  filmable image, and the ending reverses the drowning instead of
  merely mourning it.
"""

import os
import sys

STORY = (
    "Sebelum bendungan menenggelamkan kampungnya, Dito mengumpulkan "
    "suara dalam toples kaca: azan subuh dari musala kecil, tawa ibunya "
    "di dapur, kokok ayam tetangga, dan gemericik air sawah. Ia menutup "
    "rapat setiap toples dan menuliskan isinya dengan spidol hitam. Air "
    "naik pelan-pelan, menelan atap-atap seng, dan Dito pergi ke kota "
    "membawa sekardus toples. Bertahun-tahun kemudian, di kamar apartemen "
    "yang bising, ia membuka satu toples di depan ibunya yang kini sering "
    "lupa. Azan subuh mengalir keluar dan memenuhi ruangan. Ibunya "
    "menoleh, matanya jernih sejenak, lalu berbisik, 'Kita pulang, Nak?' "
    "Dito mengangguk dan membuka toples kedua. Tawa ibunya yang muda "
    "memenuhi kamar, menenggelamkan bunyi klakson dari luar jendela \u2014 "
    "dan kampung yang tenggelam itu akhirnya pulang."
)

# Shortlist kept in the program so the choice is auditable, not magic.
CANDIDATES = (
    STORY,
    "Perahu kertas yang berlayar melawan arus",
    "Nenek yang memperbaiki payung rusak",
    "Penjual balon yang menerbangkan surat anak yatim",
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 1000


def validate(text: str) -> None:
    """Gate: the sealed scorer requires UTF-8 text of 1-1000 characters,
    not only white space."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    text.encode("utf-8")  # must be valid UTF-8 text
    if text not in CANDIDATES:
        raise ValueError("entry must be one of the reviewed candidates")


def main() -> int:
    validate(STORY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    print(f"Wrote {len(STORY)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
