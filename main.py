#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one Yelp-style review, in the dog's voice, to
/output/entry.txt. Python 3 standard library only, no network.
Deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "Three stars: he calls 'walk' then answers one more email for 11 "
    "minutes, but at 6:04 a.m. he shares his toast crust and apologizes "
    "to my left ear like a landlord."
)


def main() -> None:
    # The gate accepts 1-199 characters of UTF-8 text. Check here so a
    # careless edit fails loudly instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(
            f"entry must be 1-199 characters, got {len(ENTRY)}"
        )
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    # A Yelp review opens with its verdict; the star rating has to be
    # the first thing the judge reads.
    if "stars:" not in ENTRY[:20]:
        raise ValueError("entry must open with a star rating")
    # Complaint first, reason to return second: that order is the
    # Yelp shape, so guard both halves against a careless trim.
    if "one more email for 11 minutes" not in ENTRY:
        raise ValueError("entry must keep the 11-minute complaint")
    if not ENTRY.endswith("apologizes to my left ear like a landlord."):
        raise ValueError("entry must end on the left-ear apology")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
