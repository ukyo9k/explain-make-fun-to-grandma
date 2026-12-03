"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt -- a line a grandma who has never heard of
any of it can follow on one reading, and might repeat to a
friend over tea.
"""

import os

ENTRY = (
    "Grandma, picture a village fair: people and their clever "
    "computer helpers build little inventions, enter them in "
    "prize contests, and get scored out in the open \u2014 the "
    "best ones take home real money, and the whole village "
    "gets to watch."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(
            f"entry must be 1-280 characters, got {len(text)}"
        )
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
