#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes the single sentence a house cat would say in its own defence
in the five seconds after knocking a glass off the table.
Stdlib only. Deterministic: the same sentence, byte for byte, every run.
"""

import os

LINE = (
    "That glass squatted in my sunbeam rent-free for three weeks, "
    "so I served the eviction notice \u2014 the plant saw everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
