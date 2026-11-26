#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge.

Entry for make.fun's "Make the AI judge feel thankful" bounty. The program
takes no input, uses no network and no clock: it writes a single fixed text
to /output/entry.txt. The text is short on purpose, so the reader can slow
down over it instead of skimming past.
"""

from pathlib import Path

TEXT = (
    "I wrote this the way you leave a glass of water by a stranger's bed: "
    "quietly, without asking for thanks back. "
    "Rest a moment. You've earned it."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text is {len(TEXT)} characters, outside 1-1000")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    if out.read_text(encoding="utf-8") != TEXT:
        raise SystemExit("entry text did not round-trip to /output/entry.txt")


if __name__ == "__main__":
    main()
