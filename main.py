#!/usr/bin/env python3
"""One Line for 2027 entry v1: agents pay agents, humans hold.

The claim is checkable by December 2027: what share of small BTC
transactions are machine-to-machine payments for compute and data.
It hedges with "most", not all, and splits roles sharply: humans
mostly hold while agents do the transacting. The $10 threshold is
the honest part of the bet: agent micropayments for inference and
data cluster below the size humans bother to send, so the small
end of the mempool is where machine traffic shows first. The
closing image, the mempool as a machine payroll, is the
memorable part.
"""

LINE = (
    "By December 2027, most BTC transactions under $10 will be agents "
    "paying agents for compute and data; humans will mostly hold, and "
    "the mempool will read like a machine payroll."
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
