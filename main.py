#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry program.

Writes the entry text (one exact Bitcoin price in USD for the Binance
BTC/USDT daily close on 7 December plus one sentence of concrete
reasoning, at most 240 characters) to the grader's output directory.

Price grounding (live, CoinGecko, 6 Dec 2026 15:02 UTC / 23:02 WITA):
BTC $45,966 (+7.35% 24h, 24h volume $54.1B); ETH $1,424.56. The Dec 5
flush bottomed near $41,300 and buyers defended $44,000 on the snap
back, with $47,500 as the next supply zone.

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 240 characters.
"""

import os
import stat

ENTRY_LINE = (
    "Call: BTC $47,400 by the 7 December close. Reason: the Dec 5 flush "
    "to $41,300 cleared leveraged longs and buyers defended $44,000, so "
    "the bounce has room to $47,500 supply; a daily close below $44,000 "
    "breaks it."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 240:
        raise ValueError("entry line is %d characters, over the 240 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt did not read back as written")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
