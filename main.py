"""Bitcoin Next Friday: One Number, One Reason.

Writes a single exact Bitcoin USD price call for next Friday,
with the single sharpest reason behind it, to /output/entry.txt.
"""

import os

# One exact price for Friday 19 Dec 2026, plus one concrete reason.
# BTC ~$47,800 at entry time. The Dec 10 flush bottomed at $46,693 and
# $46,700 then held twice as support, while the 401(k) ruling opens
# retirement-plan flows — a dated catalyst, not a mood.
ENTRY = "$49,250. The 401(k) ruling opens retirement-plan flows just as $46,700 held twice as support after the Dec 10 flush to $46,693."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
