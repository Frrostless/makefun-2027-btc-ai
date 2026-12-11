#!/usr/bin/env python3
"""One Line for 2027 entry v3: regulated agent wallets win.

The checkable claim: by late 2027, regulated agent wallets with
spending caps hold more BTC in aggregate than self-custody
hobbyists. The mechanism is compliance as a feature: an agent can
prove caps, logs and identity continuously, which is exactly the
paperwork humans skip. The hedge is the comparison itself, a
direction 2027 custody data could confirm or refute.
"""

LINE = (
    "By late 2027, regulated agent wallets with spending caps will "
    "hold more BTC than self-custody hobbyists, because compliance "
    "will be a feature agents can prove and humans cannot be bothered to."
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
