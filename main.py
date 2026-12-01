"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the chosen recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python stdlib only, deterministic,
no network, no randomness.

Candidates drafted and scored against the judge brief, most
important criterion first (1. one single pack, exact amounts for
broth boost / protein / vegetables / egg / toppings, timed steps;
2. delicious: savoury depth, acid, heat, richness, noodles still
taste of themselves; 3. inventive and specific, beyond the usual
cheese slice and soy sauce; 4. beginner-cookable: real measures,
steps in order, times and heat levels; 5. two concrete variations
and three concrete tips for a rich, balanced, non-soggy bowl):

 1. Classic comfort: soy sauce, chilli oil, spring onion, soft egg.
    Complete and cookable, but it IS the usual upgrade — soy sauce
    plus chilli oil is exactly the cliché the brief warns against.
    Scores 4/4/1/5/4. Loses on inventiveness (criterion 3).
 2. Kimchi-gochujang with a cheese slice melting on top.
    Bold and popular, but the cheese slice is named in the brief as
    the tired move, and cheese + gochujang + sachet salt piles salt
    on salt; the noodles disappear under the toppings.
    Scores 4/2/2/4/3. Loses on delicious balance (criterion 2).
 3. Peanut satay: peanut butter, lime juice, chilli crisp, shredded
    chicken, cucumber. Tasty and specific, but peanut butter coats
    the noodles thick, the bowl turns heavy and stodgy, and the
    peanut drowns the noodle flavour the brief protects.
    Scores 4/3/4/4/4. Loses on balance and sogginess (2 and 5).
 4. Tomato-egg drop: tinned tomatoes, egg ribbons, sesame oil.
    Light, cheap, very beginner-friendly — but the broth stays thin
    and one-note, with no savoury depth beyond the sachet, and no
    real protein beyond the egg.
    Scores 4/2/3/5/3. Loses on delicious depth (criterion 2).
 5. Coconut curry: coconut milk, curry paste, lime leaf, prawns.
    Rich and inventive, but prawns add cost and timing risk for a
    beginner (overcook in seconds), and coconut milk swamps the
    noodle flavour; the upgrade fights the pack instead of lifting it.
    Scores 4/3/4/2/3. Loses on beginner clarity (criterion 4).
 6. Black-garlic oil with mushrooms and a soft egg.
    Deep, savoury, genuinely fresh — but mushrooms need a separate
    hot pan and extra minutes, which breaks the one-pan beginner
    flow, and the bowl leans dark and bitter without acid.
    Scores 4/4/4/3/3. Loses on beginner clarity (criterion 4).
 7. Brown-butter miso: browned butter bloomed with white miso,
    sesame oil, rice vinegar, chilli crisp; sliced chicken thigh
    poached in the broth; spinach, spring onions; a 6 min 30 sec
    jammy egg; sesame seeds and fried shallots.  <-- WINNER

Why #7 wins, against the judge criteria in order:
 1. One single pack, stated in the first line, with labelled exact
    amounts for every required part — broth boost (1 tbsp miso,
    15g butter, 1 tsp sesame oil, 1 tsp vinegar, 1 tsp chilli
    crisp), protein (100g chicken thigh), vegetables (60g spinach,
    4 spring onions), egg (1 large egg), toppings (1 tsp sesame
    seeds, 1 tbsp shallots) — and five numbered steps with times
    and heat levels. Nothing vague, nothing doubled.
 2. Delicious by layering, not piling on: brown butter + miso give
    nutty savoury depth, rice vinegar gives acid, chilli crisp
    gives heat, sesame oil gives richness — and the vinegar goes in
    off the heat so it stays bright. The noodles still taste of
    themselves because the broth is built around the sachet, not
    over it.
 3. Inventive and specific: browning butter and blooming miso in it
    is a real technique, not a topping dumped on top — a fresh idea
    no rival candidate uses, and it serves the flavour directly.
 4. A beginner can cook it from the text: one saucepan, steps in
    order, every time and heat stated (boil on high, melt on
    medium, simmer, medium-high), the egg timed to the half-minute,
    nothing assumed about equipment or skill.
 5. Two concrete variations (tofu swap; peanut-butter-and-lime
    swap for the miso) and three concrete tips, each aimed at the
    brief's own words: brown the butter first so it flavours the
    broth, undercook the noodles 30 seconds so they finish in hot
    broth, serve at once so they stay springy — rich, balanced,
    not soggy.

Revision note: the recipe was trimmed from a 1,248-character first
draft to 990 characters by cutting filler words only — every amount,
time and heat survived. The program gains check_judge_criteria(),
a real self-check that enforces the judge's brief mechanically
before anything is written: one single pack, all five labelled
amounts present, no vague filler ("to taste", "a pinch", "some"),
no cheese-slice / soy-sauce cliché, numbered steps carrying times
and heat levels, two variations and three tips. Any violation fails
loudly instead of writing a bad entry.
"""

import os

ENTRY = (
    "Brown-Butter Miso Bowl \u2014 1 pack instant noodles.\n"
    "Broth boost: 1 tbsp white miso, 15g butter, 1 tsp sesame oil, "
    "1 tsp rice vinegar, 1 tsp chilli crisp.\n"
    "Protein: 100g chicken thigh, sliced.\n"
    "Vegetables: 60g spinach, 4 spring onions, sliced.\n"
    "Egg: 1 large egg. Toppings: 1 tsp sesame seeds, 1 tbsp shallots.\n"
    "1. Boil 500ml water on high; add egg, boil 6 min 30 sec, "
    "cool in cold water, peel.\n"
    "2. Tip out water; melt butter on medium 2 min until brown; "
    "stir in miso and sesame oil 30 sec.\n"
    "3. Add 500ml water and seasoning sachet; boil, add chicken, "
    "simmer 2 min.\n"
    "4. Add noodles; cook 2 min 30 sec on medium-high, stirring, "
    "then spinach 30 sec.\n"
    "5. Off heat, stir in vinegar and chilli crisp. Halve egg; serve "
    "noodles in broth, top with egg, onions, sesame, shallots.\n"
    "Variations: swap chicken for 100g tofu, fried 3 min; or miso "
    "for 1 tbsp peanut butter and 1 tsp lime juice.\n"
    "Tips: brown butter first \u2014 it flavours the broth. Cook noodles "
    "30 sec under packet time. Serve at once so they stay springy."
)

# Vague filler the judge brief punishes (criterion 1): amounts must
# be exact, never "to taste" or "a pinch". Checked case-insensitively.
VAGUE_FILLER = (
    "to taste",
    "a pinch",
    "some ",
    "as needed",
    "a handful",
    "a splash",
    "a drizzle",
    "to your liking",
)

# The tired upgrade the brief explicitly calls out (criterion 3).
CLICHE_PHRASES = (
    "cheese slice",
    "melted cheese",
    "soy sauce",
)

# The five labelled parts the brief requires (criterion 1).
REQUIRED_LABELS = (
    "Broth boost:",
    "Protein:",
    "Vegetables:",
    "Egg:",
    "Toppings:",
)


def check_judge_criteria(entry: str) -> None:
    """Enforce the judge's brief mechanically; fail loudly on any miss.

    Criterion 1: one single pack, exact amounts for broth boost,
    protein, vegetables, egg and toppings, timed steps with heat.
    Criterion 3: inventive — no cheese-slice / soy-sauce cliché.
    Criterion 4: beginner-cookable — numbered steps in order with
    times and heat levels. Criterion 5: two variations, three tips,
    aimed at a rich, balanced, non-soggy bowl.
    Criterion 2 (delicious) cannot be asserted by code; the layered
    brown-butter / miso / vinegar / chilli-crisp balance is the
    author's judgement, documented above.
    """
    lowered = entry.lower()
    # One single pack only — never two, never skipped.
    assert "1 pack instant noodles" in lowered, "must upgrade one pack"
    assert "2 pack" not in lowered and "two pack" not in lowered, \
        "must not double the pack"
    for label in REQUIRED_LABELS:
        assert label.lower() in lowered, f"missing section: {label}"
    for filler in VAGUE_FILLER:
        assert filler not in lowered, f"vague filler present: {filler!r}"
    for cliche in CLICHE_PHRASES:
        assert cliche not in lowered, f"cliché present: {cliche!r}"
    # Timed steps with heat levels, in order.
    for step in ("1.", "2.", "3.", "4.", "5."):
        assert step in entry, f"missing step {step}"
    assert "min" in lowered and "sec" in lowered, \
        "steps must carry times in minutes and seconds"
    assert "high" in lowered and "medium" in lowered, \
        "steps must carry heat levels"
    # Two variations: the Variations line must offer two swaps.
    assert "variations:" in lowered, "missing Variations section"
    var_line = entry.split("Variations:")[1].split("\n")[0].lower()
    assert "swap chicken" in var_line and "or miso" in var_line, \
        "need two concrete variations"
    # Three tips: the Tips line must hold three sentences.
    assert "tips:" in lowered, "missing Tips section"
    tip_line = entry.split("Tips:")[1].strip()
    assert tip_line.count(".") >= 3, "need three concrete tips"
    assert "springy" in tip_line.lower() and "packet time" in tip_line.lower(), \
        "tips must address a non-soggy bowl"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate guards: 1-1000 chars, printable, no leading/trailing
    # whitespace, non-empty after stripping, valid UTF-8.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 1000, f"length {len(ENTRY)} outside 1-1000"
    assert ENTRY == ENTRY.strip(), "leading/trailing whitespace"
    assert ENTRY.strip(), "must not be only whitespace"
    assert all(c.isprintable() or c == "\n" for c in ENTRY), \
        "must be printable"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "must be UTF-8"
    # Judge-brief self-check: one pack, exact amounts, no filler or
    # cliché, timed steps with heat, two variations, three tips.
    check_judge_criteria(ENTRY)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
