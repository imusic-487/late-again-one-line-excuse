"""Write the funniest single excuse for arriving late to /output/entry.txt."""

import os

ENTRY = "I got stuck behind a hearse for six blocks, and overtaking felt rude, unlucky, and possibly haunted."


def main() -> None:
    # Gate: one sentence, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    try:
        if out_dir:
            path = os.path.join(out_dir, "entry.txt")
        else:
            raise OSError("MAKEFUN_OUTPUT_DIR not set")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
