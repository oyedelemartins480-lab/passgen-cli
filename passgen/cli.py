"""Command line entry point."""
from __future__ import annotations

import argparse
import sys

from . import core


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="passgen", description="Generate strong passwords.")
    ap.add_argument("-l", "--length", type=int, default=20)
    ap.add_argument("-w", "--words", type=int, nargs="?", const=6, metavar="N",
                    help="make a passphrase of N words instead (default 6)")
    ap.add_argument("-s", "--separator", default="-")
    ap.add_argument("-n", "--count", type=int, default=1, help="how many to print")
    ap.add_argument("--no-symbols", action="store_true", help="letters and digits only")
    ap.add_argument("--readable", action="store_true", help="leave out lookalikes such as 0/O and 1/l")
    ap.add_argument("-v", "--verbose", action="store_true", help="show strength on stderr")
    a = ap.parse_args(argv)

    if a.count < 1:
        ap.error("--count must be at least 1")

    try:
        for _ in range(a.count):
            if a.words is not None:
                print(core.passphrase(a.words, a.separator))
            else:
                print(core.password(a.length, not a.no_symbols, a.readable))
    except ValueError as err:
        ap.error(str(err))

    if a.verbose:
        bits = (core.entropy_passphrase(a.words) if a.words is not None
                else core.entropy_password(a.length, not a.no_symbols, a.readable))
        print(f"{bits:.0f} bits. About {core.crack_time(bits)} to guess at a trillion tries a second.",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
