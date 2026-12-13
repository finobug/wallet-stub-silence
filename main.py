#!/usr/bin/env python3
"""One honest line in the wallet's voice, the day after payday."""
import sys

LINE = (
    "Yesterday I held a seat upgrade, airport sushi, and optimism; "
    "today I hold the boarding-pass stub, a baggage-fee receipt, "
    "and a very educational silence."
)


LIMIT = 200


def main() -> None:
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars over the {LIMIT} limit"
    assert "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else None
    text = LINE + "\n"
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
