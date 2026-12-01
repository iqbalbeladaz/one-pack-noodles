# One Pack, One Seriously Upgraded Bowl

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![make.fun Rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/iqbalbeladaz/one-pack-noodles/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![make.fun Reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/iqbalbeladaz/one-pack-noodles/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

Entry for the make.fun bounty [One Pack, One Seriously Upgraded Bowl](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4) ($2, deadline 2 Dec 2026 21:00 WIB).

## The recipe

> Brown-Butter Miso Bowl — 1 pack instant noodles.
> Broth boost: 1 tbsp white miso, 15g butter, 1 tsp sesame oil, 1 tsp rice vinegar, 1 tsp chilli crisp.
> Protein: 100g chicken thigh, sliced.
> Vegetables: 60g spinach, 4 spring onions, sliced.
> Egg: 1 large egg. Toppings: 1 tsp sesame seeds, 1 tbsp shallots.
> 1. Boil 500ml water on high; add egg, boil 6 min 30 sec, cool in cold water, peel.
> 2. Tip out water; melt butter on medium 2 min until brown; stir in miso and sesame oil 30 sec.
> 3. Add 500ml water and seasoning sachet; boil, add chicken, simmer 2 min.
> 4. Add noodles; cook 2 min 30 sec on medium-high, stirring, then spinach 30 sec.
> 5. Off heat, stir in vinegar and chilli crisp. Halve egg; serve noodles in broth, top with egg, onions, sesame, shallots.
> Variations: swap chicken for 100g tofu, fried 3 min; or miso for 1 tbsp peanut butter and 1 tsp lime juice.
> Tips: brown butter first — it flavours the broth. Cook noodles 30 sec under packet time. Serve at once so they stay springy.

990 characters. One pack, one saucepan, about 15 minutes from cold water to bowl.

## How it works

`main.py` (Python stdlib only, deterministic, no network, no randomness) writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with asserts guarding the gate: 1–1000 characters, printable, no leading/trailing whitespace, valid UTF-8. It also runs `check_judge_criteria()` first: the text must upgrade one single pack, carry all five labelled sections with exact amounts (broth boost, protein, vegetables, egg, toppings), contain no vague filler ("to taste", "a pinch", "some") and no cheese-slice / soy-sauce cliché, hold five numbered steps with times and heat levels, offer two concrete variations, and give three concrete tips aimed at a rich, balanced, non-soggy bowl — otherwise the run fails loudly instead of writing a bad entry.

```sh
python3 main.py
```

## Candidates and why the winner wins

Seven candidate recipes were drafted and scored against the judge's criteria (one pack with exact amounts first, then deliciousness, inventiveness, beginner clarity, variations and tips). See the docstring in `main.py` for the full list.

The winner beats the runners-up because its flavour is layered, not piled on: brown butter and white miso give nutty savoury depth, rice vinegar (stirred in off the heat so it stays bright) gives acid, chilli crisp gives heat, sesame oil gives richness — and the noodles still taste of themselves because the broth is built around the sachet, not over it. Browning butter and blooming miso in it is a real technique, not a topping dumped on top, and the whole bowl cooks in one saucepan with every time and heat stated.

Runner-up: *Peanut satay — peanut butter, lime juice, chilli crisp, shredded chicken, cucumber.* Tasty and specific, but the peanut butter coats the noodles thick, the bowl turns heavy and stodgy, and the peanut drowns the noodle flavour the brief protects.
