# SPDX-License-Identifier: MIT
"""Write the one-sentence New Year's Day out-of-office reply."""

import os

LINE = "Out of office today: my resolution was to answer email slower, and I'm already crushing it."


def main() -> None:
    # One sentence, no trailing spaces: the reply must land exactly as written.
    assert LINE.endswith(".") and LINE == LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
