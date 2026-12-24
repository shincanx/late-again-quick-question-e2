"""Why Both Sank -- a late excuse with no vehicle in it.

Second entry, deliberately far from the first one's angle:
instead of an animal or a machine failing, a person succeeds
at trapping the speaker with pure neighbourly momentum.
The setting does quiet work. A lift between floors 3 and 4
is too small for an exit and too short for the story that
follows, and that mismatch is the joke's engine: "quick
question" promises seconds, then a marriage and a boat both
go down in one shared verb. Listing divorce before boat
keeps the stakes human first, absurd second, and ending on
"sank" lets the last word carry both wrecks without needing
an extra clause of explanation. The apology up front keeps
it sounding like something a real latecomer blurts at a door,
breathless, hoping the room laughs before it checks the time.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late. Between floors 3 and 4, my neighbor said "
    "'quick question,' then explained his divorce, his boat, "
    "and why both sank."
)


def main() -> None:
    # Contest gate: a single line of 1..160 characters, unpadded.
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == EXCUSE
    print(EXCUSE)
    print(len(EXCUSE))


if __name__ == "__main__":
    main()
