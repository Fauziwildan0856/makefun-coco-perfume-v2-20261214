# The Two-Vial Ledger

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/Fauziwildan0856/makefun-coco-perfume-v2-20261214/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/Fauziwildan0856/makefun-coco-perfume-v2-20261214/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A homemade, Coco Mademoiselle-inspired perfume recipe kept as a
two-vial ledger: the citrus never sits in the base, so the opening
still sparkles bright.

## The recipe in brief

- **Kit:** a 10 ml roller, a 5 ml dab vial, a dropper, a funnel, and
  labels. Buy skin-safe fragrance oils for May rose, lychee, and white
  musk; use bergamot FCF only.
- **Main vial:** 7 ml fractionated coconut oil. Base first — 6 drops
  patchouli, 3 vetiver, 8 vanilla, 10 white musk; roll 20 times. Then
  the heart into it — 8 May rose, 6 jasmine, 5 lychee; roll 20 times
  and rest 10 minutes. No maceration.
- **Cap vial:** 4 ml carrier with 12 drops Sicilian orange and 8
  bergamot. Shake and label both vials.
- **Wear:** patch-test on the inner elbow for 30 minutes, then wear
  3 rolls of the main vial with 1 dab of the cap vial on top. The
  orange-bergamot sparkle opens first, rose-jasmine-lychee follows at
  15 minutes, and the evening settles into patchouli-vetiver-vanilla
  musk. Too sharp? Wear 4 rolls to 1 dab; too soft, reverse — the
  ratio is the recipe.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` (stdlib only) writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, reads it back, and verifies it is
byte-identical, within the 1–800 character gate, and contains all nine
notes: Sicilian orange, bergamot, May rose, jasmine, lychee,
patchouli, vetiver, vanilla, and white musk.

## License

MIT — see [LICENSE](LICENSE).
