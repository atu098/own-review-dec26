#!/usr/bin/env python3
"""Write the one-line review entry for make.fun (gate: 1-200 chars)."""

import os

# Draft notes (own-review-dec26, one-line review of my 2026):
# - The brief wants a critic reviewing a film they sat through, so I
#   open with a star rating: two stars reads as a verdict instantly,
#   before a single word of explanation is spent.
# - Specificity beats "this year was hard": a gym membership, a
#   meditation app and an AI assistant are three concrete 2026
#   purchases, each one a resolution I paid someone else to keep.
# - The list builds an expectation that one of the three helpers
#   will turn out to have worked; the turn is that none of them
#   showed up, and the only daily visitor was billing.
# - "Auto-renewal email" is the punchline because it is both the
#   most loyal character in the story and the bill for the others.
# - An earlier draft ended on a low-balance alert, but that made
#   the bank the villain; auto-renewal keeps the laugh on me, the
#   man who subscribed to self-improvement and only got receipts.
# - I kept it to one breath: rating, setup, semicolon, turn. Any
#   second sentence would explain a joke that already landed.
# - Length check below mirrors the gate exactly (1 to 200 chars,
#   not only whitespace) so a bad edit fails here, not on grading.

ENTRY = (
    "★★☆☆☆ — I hired a gym, a meditation app and an AI assistant "
    "to fix my 2026; the only one who showed up every day was the "
    "auto-renewal email."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"gate: {len(ENTRY)} chars, need 1-200"
    assert ENTRY.strip(), "gate: entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
