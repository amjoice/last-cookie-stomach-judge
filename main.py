"""One-line excuse for eating the last Christmas cookie.

The stomach appealed Santa's claim on the cookie, then judged its
own appeal -- a clear excuse, a surprising turn, and the punchline
lands on the final word.
"""

import os
from pathlib import Path

EXCUSE = (
    "The last cookie was for Santa, but my stomach appealed "
    "\u2014 and my stomach was the judge."
)


def main() -> None:
    output = Path("/output/entry.txt")
    os.makedirs(output.parent, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
