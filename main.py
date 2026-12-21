"""Santa's late delivery excuse, one line.

The excuse blames a modern doorstep ritual everyone knows:
the two-factor code sent to a phone that is, of course,
inside the house, then locks him out for asking twice.
Santa arriving late because security worked exactly as
designed, escalation and all, is funnier than weather or
reindeer, and the chimney having a passcode updates the
oldest delivery route in the world. It reads like something
Santa would say at the door, parcel in hand, slightly out
of breath, and it fits the 140-character gate.
"""

import os
import stat

LINE = (
    "Sorry I'm late — your chimney demanded a two-factor code, "
    "texted it to the phone inside, then locked me out for asking twice."
)
LIMIT = 140


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)


if __name__ == "__main__":
    main()
