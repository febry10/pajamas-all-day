"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

make.fun entry: a program that writes exactly one line of text -- the
funniest excuse for wearing pajamas all day -- to /output/entry.txt.

The joke
--------
"My jeans filed a restraining order, so legally I have to stay in pajamas."

The humour works on two turns:

1. Personification with a legal twist: the jeans -- the very thing you
   are supposed to change into -- take legal action against you. The
   wearer is not lazy; they are the victim of a court order.
2. "Legally I have to" reframes staying in pajamas as obedience, not
   choice. The excuse is airtight in the most ridiculous way possible:
   you cannot argue with a restraining order, even one filed by trousers.

It is first-person, specific (jeans, not "clothes"), and surprising --
no "I work from home" or "they're comfortable" cliche. At 73 characters
it is also short, which helps the byte-size tie-break.

Pure standard library. No network, no file reads outside this repo.
"""

import os
import sys

EXCUSE = "My jeans filed a restraining order, so legally I have to stay in pajamas."

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless *line* satisfies the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> int:
    try:
        validate(EXCUSE)
    except (ValueError, UnicodeEncodeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
