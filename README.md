# Mademoiselle Weekend Blend — a DIY fragrance-blending recipe

> **An original, unofficial DIY fragrance-blending recipe.** This project is not
> affiliated with, endorsed by, or sponsored by CHANEL, and it is not a copy of
> any commercial formula. It simply describes a blend you can mix at home from
> common fragrance oils, using a handful of published scent notes — orange,
> bergamot, grapefruit, rose, jasmine, litchi, patchouli, vetiver, vanilla and
> white musk — as inspiration.

## What this is

A small Python program that prints a complete, step-by-step recipe for blending
a warm, elegant, Coco Mademoiselle–inspired perfume at home from fragrance oils
you can buy online or at a craft store. The recipe is built in three tiers —
base, heart and top — that total exactly 100 drops, so each drop is one percent
of the blend and scaling it up or down is easy. It lists everything you need,
every step in order, and a short note on how to rest and wear the result.

## How to run

Requires Python 3.8 or newer; no third-party packages.

```bash
python3 main.py
```

That prints the recipe to your terminal and also writes it to
`output/recipe.txt`. Run it again any time — it simply overwrites the file. To
use a different bottle size, edit the drop counts in the `TIERS` list in
`main.py` and re-run; the total and percentages update automatically.

## License

MIT — see `LICENSE`.
