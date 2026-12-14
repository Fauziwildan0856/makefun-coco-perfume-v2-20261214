#!/usr/bin/env python3
"""The Two-Vial Ledger: a Coco Mademoiselle-inspired perfume recipe.

The premise is a ledger kept in two vials. Citrus never sits in the
base, so the opening stays bright; the main vial carries the heart and
base, the cap vial carries the sparkle, and the wearer dials the final
balance with a simple roll-to-dab ratio.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Coco Mademoiselle-inspired, as a two-vial ledger: citrus never sits "
    "in the base, so it still opens bright. Buy skin-safe fragrance oils "
    "for May rose, lychee and white musk; bergamot FCF only. Kit: 10 ml "
    "roller, 5 ml dab vial, dropper, funnel, labels. 1) Main vial: 7 ml "
    "fractionated coconut oil. Base: 6 drops patchouli, 3 vetiver, 8 "
    "vanilla, 10 white musk. Roll 20x. 2) Heart into it: 8 May rose, 6 "
    "jasmine, 5 lychee. Roll 20x, rest 10 min — no maceration. 3) Cap "
    "vial: 4 ml carrier, 12 Sicilian orange, 8 bergamot. Shake, label "
    "both. Patch-test inner elbow 30 min. Wear: 3 rolls main, 1 dab cap "
    "on top. First: orange-bergamot sparkle; 15 min: "
    "rose-jasmine-lychee; evening: patchouli-vetiver-vanilla musk. Too "
    "sharp? Wear 4 rolls to 1 dab; too soft, reverse — the ratio is "
    "the recipe."
)

REQUIRED_NOTES = (
    "Sicilian orange",
    "bergamot",
    "May rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
)

# The ledger behind the recipe: every drop is accounted for, vial by
# vial, so a beginner can audit the blend before wearing it.
DROP_LEDGER = {
    "base": {"patchouli": 6, "vetiver": 3, "vanilla": 8, "white musk": 10},
    "heart": {"May rose": 8, "jasmine": 6, "lychee": 5},
    "cap": {"Sicilian orange": 12, "bergamot": 8},
}
EXPECTED_TOTAL_DROPS = 66  # 27 base + 19 heart + 20 cap


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("error: read-back does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 800:
        print(f"error: entry length {len(written)} outside 1-800", file=sys.stderr)
        return 1
    missing = [note for note in REQUIRED_NOTES if note not in written]
    if missing:
        print(f"error: missing notes: {', '.join(missing)}", file=sys.stderr)
        return 1
    total_drops = sum(
        drops for vial in DROP_LEDGER.values() for drops in vial.values()
    )
    if total_drops != EXPECTED_TOTAL_DROPS:
        print(
            f"error: drop ledger totals {total_drops}, "
            f"expected {EXPECTED_TOTAL_DROPS}",
            file=sys.stderr,
        )
        return 1

    print(f"entry.txt written: {len(written)} characters, all 9 notes present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
