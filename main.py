"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to /output/entry.txt.
Standard library only, no network, no file reads, deterministic.
"""

import os

ENTRY = """Peanut-Lime Miso Butter Noodles

Broth: 1 pack in 350 ml water, the sachet, 1 tsp white miso, 1 tsp peanut butter, whisked silky.
Protein: 60 g sliced chicken thigh or 80 g tofu. Vegetables: 1 spring onion, 40 g peas, 1 carrot ribboned. Egg: 1 soft-boiled egg. Toppings: 1 tsp chilli crisp, toasted sesame, ½ lime.

Method: dry-toast sesame 30 seconds till it smells of popcorn. Boil 350 ml water, high heat. Whisk in sachet, miso, peanut butter. Add chicken and noodles; simmer on medium 3 minutes. Stir in peas, carrot; 1 more minute. Boil the egg alongside 6 minutes; cool, halve. Bowl it up with egg, spring onion, chilli crisp, sesame; squeeze lime. Eat at once: this bowl waits for no one.

Variations: 1) Tahini, lemon for peanut butter, lime. 2) 60 g prawns for chicken, final minute.

Tips: 1) Skip the full 500 ml; a smaller broth stays rich. 2) Noodles 1 minute under pack time, so they stay springy. 3) Lime and chilli crisp at the table: acid bright, heat on top.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
