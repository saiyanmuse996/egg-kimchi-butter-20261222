"""Writes the one-egg upgraded breakfast line to /output/entry.txt.

One smart addition only: kimchi butter. The egg fries in it until the
edges frill crisp and the yolk stays runny, then the fiery, tangy pan
butter is spooned back over the top. Judged on instant craving first,
then simplicity, flavor punch, and how smart the single addition feels.
"""

ENTRY = (
    "Fry one egg in crackling kimchi butter until the edges frill crisp "
    "and the yolk stays runny, then spoon the fiery, tangy butter over "
    "it: breakfast, wide awake.\n"
)


def main() -> None:
    import os

    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
    # The line itself is 159 characters, 160 with the trailing newline,
    # so it also sits under the sponsor's 180-character ask.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.count("\n") == 1 and ENTRY.endswith("\n"), "exactly one line"
    assert "http" not in ENTRY and "#" not in ENTRY, "no URLs or hashtags"
    # The single addition and the craving details must survive any edit:
    # kimchi butter, frilled crisp edges, runny yolk, spooned-back butter.
    for detail in ("one egg", "kimchi butter", "frill crisp", "runny",
                   "fiery, tangy", "wide awake"):
        assert detail in ENTRY, detail
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
