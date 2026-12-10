#!/usr/bin/env python3
"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not.
"""

import os

ENTRY = (
    "I ran the tests in my head, where coverage was 100% and every test "
    "passed, because my head has no tests in it, so I just shipped it anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
