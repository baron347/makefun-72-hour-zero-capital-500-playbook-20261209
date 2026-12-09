#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt (program/v1).
Deterministic: the same bytes on every run, no network, no randomness.
"""

import os

ENTRY = """72-HOUR $0-TO-$500 PLAYBOOK: PRE-ORDER PAGES FOR FOOD TRUCKS
Hour 0-3: With your AI assistant, build one demo: a pre-order page for a fictional taco truck (menu, pickup slots, free Google Form + Stripe). Host free on Netlify.
Hour 3-8: Google Maps: list 40 Austin food trucks on Instagram with no pre-order. DM each: "Hi [name], long lunch lines cost you walk-away sales - I built a pre-order page so regulars order and pay before they arrive. Yours live today for $125, paid only when it is live. Want the demo?"
Hour 8-24: First yes = clone the demo, swap in their menu, prices and name, link their Form and Stripe, deliver in 3 hours. Collect $125 on delivery via Zelle.
Hour 24-48: Close trucks 2 and 3 ($250). Follow up no-replies once: "Demo live at [link] - 2-minute look?" Ask each: "Know another truck losing lunch sales to the line? $25 for an intro that closes."
Hour 48-72: Close truck 4 ($125). Total: 4 x $125 = $500. No blog, no audience, no upfront cost - paid on completion only.
"""


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be blank"
    # Preferred sandbox path; fall back to a local output/ dir when /output
    # is not writable (e.g. running outside the judge sandbox).
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any candidate path")
    print(f"wrote {written} ({len(text)} chars)")


if __name__ == "__main__":
    main()
