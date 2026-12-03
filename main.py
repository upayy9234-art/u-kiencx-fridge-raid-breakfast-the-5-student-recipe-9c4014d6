"""Write one student breakfast recipe to the harness output file.

The program is deterministic and uses only the Python standard library.
It writes UTF-8 text to entry.txt inside MAKEFUN_OUTPUT_DIR, which the
grader sets to /output.
"""

import os
from pathlib import Path


RECIPE_LINES = (
    "Crispy Oat-Egg Skillet with Cool Chilli Yogurt",
    "Serves 1 | 10 min | 1 pan",
    "",
    "Ingredients",
    "3 eggs",
    "40g rolled oats",
    "60ml milk or water",
    "80g frozen peas",
    "50g frozen spinach",
    "20g grated cheddar",
    "100g Greek yogurt",
    "1 tsp oil",
    "1/2 tsp smoked paprika",
    "1/4 tsp garlic powder",
    "1/4 tsp chilli flakes",
    "1 tsp lemon juice",
    "1/4 tsp salt",
    "",
    "Steps",
    "1. Whisk eggs, oats, milk, paprika, garlic and salt in a bowl or large mug. Rest 2 min so the oats soften.",
    "2. Heat oil in a pan over medium heat. Cook peas and spinach 2 min until hot and dry.",
    "3. Pour in the oat mix, spread it out and scatter cheddar. Cover with a lid or plate, lower the heat and cook 4 min until just set, with crisp edges.",
    "4. While it cooks, stir yogurt, lemon juice and chilli flakes in the same bowl.",
    "5. Slide onto a plate, spoon over the cool yogurt and rest 1 min.",
    "",
    "Protein: about 42g per serving (eggs 18g, yogurt 10g, oats 5g, cheddar 5g, peas 4g).",
)


def recipe_text() -> str:
    """Return the complete recipe as one newline-terminated text."""
    return "\n".join(RECIPE_LINES) + "\n"


def output_path() -> Path:
    """Return the entry file path inside the harness output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(recipe_text(), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
