"""Good Girl Inspired Kitchen Perfumery recipe entry.

Writes the recipe text (<= 1000 characters) to /output/entry.txt,
falling back to entry.txt in the current directory, and prints it.
"""

import os

RECIPE = """Good Girl-Inspired Kitchen Perfume - 30g Batch

Only the public notes: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla. Almond-coffee top, creamy white-floral heart, warm gourmand base.

Weigh (g): almond 0.9, coffee 0.8, tuberose 1.1, jasmine sambac 1.0, tonka bean 0.8, cacao 0.6, vanilla 0.8, perfumer alcohol 96% 24.0. Total 30.0g (6.0g oils, 20%).

Mix in a beaker on a 0.1g scale:
1. Base: vanilla, tonka, cacao. Stir 1 minute.
2. Heart: tuberose, jasmine sambac. Stir until even.
3. Top: almond, coffee. Stir gently.
4. Add alcohol slowly, stir 2 minutes. Funnel into dark glass spray bottle, cap, label date + ingredients.

Macerate: dark, cool cupboard 3-4 weeks; swirl every 2-3 days, then rest 48 hours before wearing. Florals round out; coffee-cacao deepens; almond-vanilla softens.

Safety: patch-test 1 spray inside elbow, wait 24h; stop if red/itchy. Keep off broken skin, eyes, face. Flammable: away from flame/heat. Skin-safe oils only, within supplier limits."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
