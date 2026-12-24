#!/usr/bin/env python3
"""One funny line: the washing machine's excuse for eating one sock.

The brief is explicit that petty, specific grudges beat generic jokes
about lost socks, so this entry is written entirely from the machine's
side of a long, one-sided relationship. The grudge chosen here is the one
almost every machine could honestly hold: the owner pours in far too much
detergent and has never once cleaned the filter, yet still expects both
socks back every single load.

Numbers carry the specificity and they agree with each other: 3x the
detergent (a real, common over-pour), 6 years without a filter cleaning
(long enough to be a genuine grievance, short enough to be believable),
and exactly one sock kept. The closing reframe -- the sock as a service
fee -- turns the theft into an invoice, which is the petty logic the
brief asks for: not a mystery, a bill.

Gate: the scorer accepts UTF-8 text of 1..160 characters, not only
whitespace. The line is validated against that cap before writing, and
the program fails loudly rather than emitting an invalid artifact.
"""

import os
import sys

LINE = (
    "You use 3x the detergent, haven't cleaned my filter in 6 years, "
    "and still want both socks back? I kept one. Consider it a service fee."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the competition gate locally: 1..160 chars, real content."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # First-person machine voice plus the load-bearing grudge details.
    for token in ("3x", "filter", "6 years", "service fee"):
        if token not in line:
            raise ValueError(f"missing load-bearing detail: {token!r}")


def self_test() -> None:
    """Offline checks run before any artifact is written.

    Beyond the gate itself, these guard what the brief rewards: the line
    must sound like one specific machine holding one specific grudge
    (detergent over-pour plus a filter untouched for years), it must stay
    in the machine's first-person voice, and it must avoid the worn-out
    framings -- no sock-dimension jokes, no towel, no portal or dryer
    conspiracy. The theft is reframed as a service fee, an invoice rather
    than a mystery, which is the petty logic that makes the excuse funny.
    """
    validate(LINE)
    lowered = LINE.lower()
    for worn_out in ("towel", "portal", "dryer", "dimension", "wet"):
        assert worn_out not in lowered, f"worn-out framing leaked in: {worn_out}"
    assert lowered.startswith("you use"), "open by accusing the owner"
    assert "i kept one" in lowered, "machine must confess in first person"
    assert 120 <= len(LINE) <= MAX_CHARS, "line should use most of the budget"


def main() -> int:
    self_test()
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {len(LINE)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
