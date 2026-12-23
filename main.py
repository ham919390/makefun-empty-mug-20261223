#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM - one-liner entry.

Voice: the empty desk mug itself, texting its drinker in the afternoon
slump. It should sound mildly betrayed, not like a coffee advert: it
has been picked up, peered into, and put back down empty.

Fresh draft notes:
  - First pass was a plain plea ("please refill me, it is 3 p.m."),
    which named the time and the need but had no twist.
  - Second pass leaned on the repeated hopeful pick-up, the small
    everyday ritual anyone with a desk mug recognises.
Revision: kept that pick-up as the grievance, gave the mug an
ultimatum (refill me or stop), and landed the closing image -
hope treated as if it were a drink - so the begging and the joke
arrive in the same breath, well inside the character cap.
"""

import os
from pathlib import Path

# Gate: entry.txt must be 1 to 160 characters, not only white space.
LIMIT = 160

LINE = (
    "It's 3 p.m. and I'm empty - either refill me or stop picking "
    "me up like hope is a beverage."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert LINE.strip(), "line must not be only white space"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
