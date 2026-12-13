"""A game character reviews the player holding the controller."""

import os

ENTRY = "★★☆☆☆ He renamed me 'xX_Shadow_Xx,' skipped my backstory, then blamed the tutorial rat when I died underleveled in a starting-zone puddle."


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")
    return text


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
