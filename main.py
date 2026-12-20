#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes the single entry sentence to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I unplug the router, cradle it like a newborn, "
    "whisper the password to it, and by the time the lights come back I "
    "have apologised to every houseplant I ignored for three years."
)


def write_entry(out_dir: str) -> str:
    """Write the sentence into out_dir and return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
