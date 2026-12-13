"""An underleveled game character leaves a one-line Yelp review of its player."""
import os

ENTRY = "★★☆☆☆ He renamed me 'xX_Shadow_Xx,' skipped my backstory, then blamed the tutorial rat when I died underleveled in a starting-zone puddle."


def validate_entry(text: str) -> str:
    """Gate rules: a single non-blank line of 1 to 199 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters, limit is 199"
    return text


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
