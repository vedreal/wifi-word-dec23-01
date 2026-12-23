"""Write one word for my Wi-Fi speed right now to entry.txt.

The word is "Archaeological" and the note is seven words: the video
has been buffering so long it has crossed an entire era.
"""

import os

ENTRY = "Archaeological. My video buffered through the Bronze Age."


def main() -> None:
    word, _, note = ENTRY.partition(". ")
    assert " " not in word, "the opener must be a single word"
    assert len(note.split()) <= 8, "the note must be eight words or fewer"
    assert len(note) <= 100, "the note must be at most 100 characters"
    assert 1 <= len(ENTRY) <= 180, "the entry must fit the 180-char gate"
    assert ENTRY.strip(), "the entry must not be only white space"
    assert "\n" not in ENTRY, "the entry is a single short text"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
