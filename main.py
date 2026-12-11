#!/usr/bin/env python3
"""One Line for 2027 entry v2: uptime beats price.

This version bets against the pure price call. If agents use BTC
as a settlement rail, what they price is reliability, not
excitement, so the line stakes two verifiable anchors by the end
of 2027: a $90k year with zero downtime against a $150k year with
two halts. "Beats" is the honest hedge: it claims a preference
agents would reveal, not a guaranteed price.
"""

LINE = (
    "In 2027 Bitcoin's price will matter less than its uptime: agents "
    "will treat BTC as a settlement rail, so a quiet $90k year with "
    "zero downtime beats a loud $150k year with two halts."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
