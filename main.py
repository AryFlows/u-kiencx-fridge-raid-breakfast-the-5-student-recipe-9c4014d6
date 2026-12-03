import os
from pathlib import Path

LINES = [
    "9-Minute Fridge Raid Melt",
    "Serves 1, 9 minutes, one pan, ~45g protein",
    "",
    "Ingredients",
    "3 eggs",
    "2 slices bread",
    "80g frozen peas",
    "30g grated cheddar (any cheese works)",
    "100g Greek yogurt",
    "2 tbsp milk",
    "1 tsp oil or butter",
    "Salt, pepper, chili flakes or hot sauce",
    "",
    "Method",
    "1. Heat oil in a pan on medium. Toast bread in the pan, 1 minute a side, till crisp and golden; set on a plate. Meanwhile whisk eggs, milk, salt and pepper in a mug.",
    "2. Tip in the peas, still frozen. Stir 2 minutes till bright and hot.",
    "3. Pour in the eggs. Stir slowly 2-3 minutes till just set, soft and glossy, then off the heat; they finish in the pan's warmth.",
    "4. Scatter over cheese, cover with a plate 30 seconds to melt.",
    "5. Stir yogurt with chili or hot sauce and a pinch of salt. Pile eggs on toast; spoon the cool, tangy yogurt over.",
    "",
    "Crisp toast, soft eggs, sweet peas, salty cheese, cool heat. Protein ~45g (eggs 18, yogurt 9, cheese 7, bread 6, peas 4, milk 1). About $2; one pan, one mug to wash.",
]


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = "\n".join(LINES) + "\n"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
