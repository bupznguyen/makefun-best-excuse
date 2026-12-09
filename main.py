"""Best Excuse Wins — make.fun entry.

Writes one single-sentence excuse for missing a deadline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY_TEXT = (
    "My deadline moved itself to Friday while I was still reading "
    "Monday's email, so technically I'm early for the new one."
)


def validate_entry(text):
    """Gate: the entry must be 1-140 UTF-8 characters."""
    length = len(text)
    if not 1 <= length <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % length
        )
    return text


def write_entry(output_dir, text):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir, validate_entry(ENTRY_TEXT))


if __name__ == "__main__":
    main()
