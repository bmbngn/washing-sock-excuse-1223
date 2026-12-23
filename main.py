#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Resubmit notes (why this angle replaces the previous entry):
- The previous version ("I kept your left running sock as payment: 40
  loads of zips, coins and pocket tissues...") scored 0.458 at rank
  909/1314 with 5 paid places. Its invoice/payment angle -- the machine
  billing the owner for past loads -- clearly failed, so this version
  must not be a variation of it: no payment, no invoice, no tally of
  loads, no zips/coins/tissues inventory.
- The judge brief rewards, in order: an on-subject first-person machine
  excuse, one concrete petty detail, a convincing specific-machine voice,
  and a punchline saved for the back half of the line.
- New grudge, totally different mechanism: retaliation by smell. The
  owner keeps abandoning wet towels inside the machine for two days,
  so the machine kept the stripy sock as the one thing in the drum that
  still smells decent. The excuse is petty, specific to a washing
  machine (wet laundry left sitting is a grievance no fridge or oven
  could claim), and the turn lands at the very end.
- "the stripy sock" names the kept sock; "wet towels ... two days
  again" names the resented owner habit with a repeat-offender "again";
  "something in here finally smells better than your laundry" is the
  back-half punchline and it only works in this machine's voice.
- One line, no title, no surrounding quotation marks, no explanation,
  comfortably inside the 160-character gate so nothing feels crammed.

The program is deterministic and standard-library only. It validates the
line against the gate (UTF-8, 1-160 characters, one line) and asserts
the failed payment angle is absent before writing to OUTPUT_PATH
(default /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "I kept the stripy sock because you left wet towels in me for two "
    "days again, and now something in here finally smells better than "
    "your laundry."
)

MIN_CHARS = 1
MAX_CHARS = 160

# Vocabulary from the failed invoice/payment version and from generic
# stock filler the brief penalises; none of it may creep back in.
BANNED = (
    "payment", "invoice", "40 loads", "zips", "coins", "pocket tissues",
    "quick wash", "got lost", "mystery", "disappeared", "vanished",
)


def validate(text):
    """Check the entry against the sealed gate and the brief's rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if text.startswith(('"', "'")) and text.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    lowered = text.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"banned stock/failed-angle phrase present: {word}")
    # First-person machine voice plus the concrete anchors of the joke.
    if not lowered.startswith("i kept"):
        raise ValueError("must open in the machine's first-person voice")
    for anchor in ("stripy sock", "wet towels", "two days again",
                   "smells better than your laundry"):
        if anchor not in lowered:
            raise ValueError(f"entry lost its concrete anchor: {anchor}")
    # Punchline must sit in the back half of the line.
    if lowered.index("smells better") < len(text) // 2:
        raise ValueError("punchline arrives too early")
    # Voice checks, added after re-reading against the brief: the
    # machine speaks about its own drum ("in me", "in here"), the owner
    # is accused directly ("you left", "your laundry"), and the grudge
    # is a repeat offence ("again"). A line any appliance could say --
    # no drum, no wet laundry, no repeat -- loses, so pin all three.
    for anchor in ("in me", "in here", "you left", "your laundry", "again"):
        if anchor not in lowered:
            raise ValueError(f"machine voice lost its anchor: {anchor}")
    # Keep headroom under the gate: a line jammed to exactly 160 chars
    # reads laboured; this one should stay in the 120-155 band.
    if not (120 <= len(text) <= 155):
        raise ValueError("outside the comfortable one-liner length band")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence, ending with its full stop")
    text.encode("utf-8")  # gate requires UTF-8
    return text


def main():
    text = validate(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
