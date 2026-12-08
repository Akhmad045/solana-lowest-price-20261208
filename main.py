#!/usr/bin/env python3
"""Solana's lowest price in the next 24 hours — one-line prediction entry.

Bounty: "Prediction: Solana's Lowest Price in the Next 24 Hours"
Slug:   u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
Pot:    $2 (1st $1, 2nd $0.60, 3rd $0.40)
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. one specific lowest SOL price in USD + short reason
  2. one exact number, no range / hedge
  3. bold, tradable position
  4. reason pointing at something concrete (a level, an event, a recent move)
  5. tight, memorable line

Market facts it is grounded in (verified live ~21:41 WIB 8 Dec 2026):
  - SOL trading ~$59.50-$60.40 at the time of writing.
  - 8 Dec low $58.68, high $62.23; 7 Dec low $58.94; 6 Dec low $56.49;
    5 Dec low $53.02.
  - Down ~17-19% over 7 days, ~-2% in the last 24h.
  - Other entries already call $53.02, $55.84, $56.42, $57.35, $57.40;
    none of those lines is copied here.

12 drafted variants (pairwise-compared against the judge brief):
  V1  "$54.86 — SOL breaks the Dec 6 low of $56.49 and slides toward the
       Dec 5 wick at $53.02 on the -17% weekly slide."            [PICKED]
  V2  "$58.10 — SOL holds above today's $58.68 low as the -2% daily dip
       stalls into the close."
  V3  "$52.40 — SOL crashes through the Dec 5 low of $53.02 as the -17%
       weekly slide turns into capitulation."
  V4  "$59.00 — SOL bounces off $59 and holds the round number as sellers
       exhaust into the 24h window."
  V5  "$55.10 — SOL retests the Dec 6 low of $56.49 and slips under it on
       weak bids after a -17% week."
  V6  "$57.90 — SOL grinds down to just under today's $58.68 low before
       buyers step in at the session low."
  V7  "$54.20 — SOL slices the Dec 6 low and chases the Dec 5 wick at
       $53.02 on the -17% weekly slide."
  V8  "$60.15 — SOL fails to hold $60 and dips to $60.15 as the -2% daily
       drift continues."
  V9  "$51.75 — SOL breaks $53.02 and flushes to $51.75 as the weekly
       -19% slide accelerates."
  V10 "$56.00 — SOL tags the Dec 6 low of $56.49 and stalls just under it
       on thin weekend bids."
  V11 "$53.90 — SOL breaks the Dec 6 low of $56.49 and slides toward the
       Dec 5 wick at $53.02 on the -17% weekly slide."
  V12 "$58.68 — SOL retests today's low of $58.68 and bounces, the -2% dip
       finding its floor at the session low."

Why V1 wins the pairwise comparison:
  - Specificity first (criterion 1): V1 names one exact price ($54.86)
    with two decimals and a reason built on two named levels ($56.49,
    $53.02). V2, V4, V6, V8, V12 name a price too, but their reasons lean
    on a single level or on a feeling ("sellers exhaust", "buyers step
    in") rather than two concrete, checkable levels.
  - Boldness (criterion 3): V1 commits to breaking a real recent low
    ($56.49) and sliding toward the next one — a tradable call, ~8% below
    the ~$59.50-$60.40 spot. V2/V6/V8/V12 are timid: they predict SOL
    roughly holds where it is, which a trader cannot act on. V3 and V9
    are bolder still, but they overshoot: they call a break of the Dec 5
    low ($53.02) with no level beyond it to land on, so the number reads
    as a guess rather than a measured move.
  - Concrete reason (criterion 4): V1 points at the Dec 6 low, the Dec 5
    wick and the -17% weekly slide — three verifiable facts. V5 and V7
    share the same structure but V5's $55.10 sits too close to $56.49 to
    feel like a real break, and V7's $54.20 is a rounder, less
    differentiated number than V1's $54.86. V11 is V1 with a weaker price:
    $53.90 nearly touches the $53.02 wick without explaining why it would
    stop there, and it duplicates another entry's $53.02 anchor instead
    of sitting clearly between the two levels.
  - Tightness (criterion 5): V1 is 112 characters, every word earning its
    place — price, break, two levels, trend. V10 wastes words on "thin
    weekend bids" (unverifiable) and V4 on a round-number bounce with no
    level behind it.
  - Net: V1 beats every other variant on the first criterion where they
    differ — boldness over the timid holds, concreteness over the
    overshoots (V3/V9) and the feeling-based reasons (V2/V4/V6/V8/V12),
    and a sharper number than its near-twins (V5/V7/V11).

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line — no trailing newline — to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import re
import sys

ENTRY = (
    "$54.86 — SOL breaks the Dec 6 low of $56.49 and slides toward "
    "the Dec 5 wick at $53.02 on the -17% weekly slide."
)

PRICE_RE = re.compile(r"\$\d+\.\d{2}")


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= 180:
        errors.append(f"length {len(text)} outside 1-180")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    prices = PRICE_RE.findall(text)
    # The call itself is the single predicted price: it must be the first
    # token of the line, before the " — " separator. The other two prices
    # ($56.49, $53.02) are named levels inside the reason, not predictions.
    head = text.split(" — ", 1)[0]
    head_prices = PRICE_RE.findall(head)
    if len(head_prices) != 1 or not text.startswith(head_prices[0]):
        errors.append(f"expected exactly one predicted price at the start, found {head_prices}")
    if len(prices) != 3:
        errors.append(f"expected 3 price mentions (1 call + 2 levels), found {prices}")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the SOL lowest-price entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
