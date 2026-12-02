"""One line a GPS says out loud the moment it finally gives up on you.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only, deterministic, no network.
"""

import os

LINE = "That's it. I quit. You've ignored my last nine turns, so now you can ignore your own."


def main() -> None:
    # Internal gate check: the entry must be one line of 1-200 characters,
    # not only whitespace, with no trailing space. Fail loudly instead of
    # writing a file the scorer would refuse.
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 characters"
    assert "\n" not in LINE, "LINE must be a single line"
    assert LINE.strip(), "LINE must not be only whitespace"
    assert LINE == LINE.rstrip(), "LINE must not end with a space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
