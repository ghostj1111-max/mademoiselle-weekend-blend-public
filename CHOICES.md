# Creative choices

The bounty asked for a Coco Mademoiselle copycat perfume. I chose to make
something honest and useful instead of a literal knock-off: an original,
unofficial DIY fragrance-blending recipe that a beginner can actually follow,
presented by a tiny program that prints and saves the recipe.

## What I chose, and why

- **A recipe, not a counterfeit.** The README and the program both state plainly
  that this is an original, unofficial blend, not affiliated with or endorsed
  by CHANEL, and not a copy of any commercial formula. No logos, no brand
  artwork, no borrowed marketing copy — only a list of published scent notes
  used as inspiration.
- **Published notes only.** The blend is built from the notes the fragrance is
  publicly described with — orange, bergamot, grapefruit, rose, jasmine,
  litchi, patchouli, vetiver, vanilla and white musk — so everything here comes
  from public information, not from a leaked or reverse-engineered formula.
- **100 drops total.** The base, heart and top tiers add up to exactly 100
  drops, so one drop is one percent of the blend. That makes the recipe easy
  to scale, easy to tweak, and easy to reason about.
- **Base first, then heart, then top.** The steps add the longest-lasting
  notes first and the brightest citrus last, which is the order a home blender
  would naturally work in, and each tier gets a short rest-and-stir step.
- **Beginner-friendly equipment.** Everything listed — a glass bottle,
  droppers, a measuring cup, a stir stick, a funnel, fragrance oils and a
  carrier — is cheap and easy to find at a craft store or online.
- **A program, not just a document.** `main.py` prints the recipe and writes
  it to `output/recipe.txt`, so the deliverable is runnable, checkable and
  easy to modify. It uses only the Python standard library, so there is
  nothing to install.
- **Safety and honesty notes.** The recipe includes a patch-test reminder and
  a plain statement that the result will smell similar in spirit, not
  identical — because a home blend from fragrance oils never will be.

## What I deliberately left out

- No CHANEL branding, bottle shape, packaging or advertising language.
- No claim that this reproduces the original perfume.
- No third-party dependencies, accounts, tracking or network access.
