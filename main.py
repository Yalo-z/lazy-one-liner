"""The Funniest Lazy One-Liner.

Writes one joke line about being lazy to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one line, UTF-8,
no trailing newline.

Joke in one line: a to-do list that only ever gets as far as "lie down",
and the list-maker is genuinely proud of the progress.
"""

import os

LINE = "I made a to-do list today. Step one: lie down. Step two: check step one. I'm three days into step two and honestly, it's going great."

# Gate is 1-200 chars; fail loudly instead of submitting a too-long line.
assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 1-200"
# Gate is a single line; fail loudly if the joke ever spans lines.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
