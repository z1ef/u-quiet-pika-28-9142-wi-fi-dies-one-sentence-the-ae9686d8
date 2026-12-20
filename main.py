#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — make.fun entry
u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.

Writes one funny sentence — the plan for when the Wi-Fi dies completely —
to /output/entry.txt, byte for byte.
Deterministic: no input, no randomness, no clock, no network.
"""

import os

LINE = (
    "When the Wi-Fi dies, I reach the neighbors by tin-can telephone "
    "just to ask if theirs is down too, because panic sounds better in stereo."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and confirm exactly what the gate checks: UTF-8 text of
    # 1 to 240 characters, not only white space.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the entry line"
    assert 1 <= len(written) <= 240, "entry line outside 1-240 characters"
    assert written.strip(), "entry line is only white space"


if __name__ == "__main__":
    main()
