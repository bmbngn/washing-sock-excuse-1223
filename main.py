#!/usr/bin/env python3
"""The washing machine's excuse for eating one sock: one line.

First person, from the machine that was caught. The excuse is not
"it got lost" but a petty invoice: the left running sock was kept as
payment for 40 loads of zips, coins and pocket tissues, and the final
grievance is the owner's own lie -- calling a 90-minute cycle the
"quick wash". The punchline sits in the back half, where the brief
wants it, and every detail is a habit this specific owner repeats.
"""

import os
from pathlib import Path

ENTRY = (
    "I kept your left running sock as payment: 40 loads of zips, coins "
    "and pocket tissues, and you still call the 90-minute cycle "
    "'quick wash.'"
)
MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Refuse to emit anything the 160-character gate would reject."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("the excuse is exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if text.startswith('"') or text.startswith("'"):
        raise ValueError("no quotation marks around the whole line")
    for required in ("left running sock", "40 loads", "90-minute"):
        if required not in text:
            raise ValueError(f"excuse is missing a counted grudge: {required}")


# Design notes (revision pass):
# - Rejected angles: the sock dimension / sock heaven, the drum's rubber
#   seal as a hiding place, and any variant of "it got lost" -- the brief
#   names generic lost-sock jokes as losers, and thousands of entries
#   already tell them.
# - Chosen angle: a derivative, recurring pain. Owners really do feed the
#   machine zips, coins and forgotten tissues load after load, and really
#   do call the long cycle "quick wash". Framing the sock as payment
#   turns theft into an itemised bill the owner cannot dispute, and the
#   last three words convict the owner rather than the machine.
# - Voice check: first person throughout, no title, no surrounding quotes,
#   no explanation after the line, per the brief.
# - Economy: 138 of 160 characters. Deterministic constant output,
#   standard library only; OUTPUT_PATH is for local testing only.


def main() -> None:
    validate(ENTRY)
    output = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
