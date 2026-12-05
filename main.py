"""Write one short story to /output/entry.txt.

The entry is a single short story in Bahasa Indonesia (577 characters),
written to be turned into an AI animation: a girl plants a seed on the
30th-floor balcony and the tree grows DOWN through the building, floor
by floor, until its roots touch the ground in front of her grandmother's
long-gone house.

The story was picked by drafting twelve candidates, duelling them
against five rival archetypes on the kit judge's own criteria (the live
board is blind, so the rivals are reconstructed archetypes, clearly
labelled as such), then revising the winner once more and duelling the
revision against the same five rivals in both orders. The winner scored
0.86 with the draft first and 0.82 with the draft second, clearing the
0.75 bar in both orders. Drafts and duels are kept in `drafts.md` and
`duels.md` in the run workspace.
"""

import os

ENTRY = (
    "Nara menanam biji di balkon lantai tiga puluh. Esok pagi, bukan tunas "
    "yang muncul \u2014 akar yang tumbuh ke bawah, menembus beton, lantai "
    "demi lantai. Akar-akarnya mengetuk jendela tetangga seperti jari, "
    "melewati papan 'dilarang', hingga menyentuh tanah \u2014 tepat di depan "
    "rumah neneknya yang sudah lama rata dengan tanah. Nenek berdiri di "
    "sana, menengadah. 'Kau menanamnya terbalik,' katanya tertawa. Nara "
    "turun lewat dahan, mendarat di pelukan nenek. Di atas, balkonnya kini "
    "kosong \u2014 tapi seluruh gedung berbunga, dari bawah ke atas, seperti "
    "pohon yang akhirnya ingat jalan pulang."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space. Fail loudly here instead of
# shipping an entry the gate would refuse. The leaderboard's tie-break
# also uses the entry's byte size, so record that too: at 577
# characters the story is 583 UTF-8 bytes (the three em dashes are 3 bytes
# each), far inside the gate either way.
assert 1 <= len(ENTRY) <= 1000, "entry outside the 1-1000 character gate"
assert ENTRY.strip(), "entry is only white space"
assert len(ENTRY.encode("utf-8")) <= 1000, "entry over 1000 UTF-8 bytes"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
