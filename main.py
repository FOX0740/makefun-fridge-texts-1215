"""The Fridge Texts at 3AM — one short line to /output/entry.txt."""

import os

# Dry, slightly needy, and watching the kitchen after midnight:
# a specific, recognisable 3am raid, called out like a text.
MESSAGE = (
    "hey. you opened me twice, ate shredded cheese straight from the bag, "
    "and whispered 'tomorrow.' it's 3am. tomorrow is lying to both of us."
)


def main() -> None:
    text = MESSAGE.strip()
    assert 1 <= len(text) <= 160, len(text)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
