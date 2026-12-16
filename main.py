"""Write the 2 AM three-ingredient snack recipe to /output/entry.txt."""

import os

TITLE = "The Fridge-Door Kimchi Cheese Crisp"

INGREDIENTS = [
    "1 large flour tortilla",
    "1 cup shredded cheese",
    "1/3 cup kimchi, drained and chopped",
]

STEPS = [
    "Squeeze the kimchi dry in your fist; wet kimchi means soggy.",
    "Tortilla in pan, medium-low. Half the cheese to the edges, "
    "kimchi, then the rest of the cheese.",
    "Fold, press, cook 2 minutes per side until deep golden and oozing.",
    "Rest 1 minute to set crisp. Wedge it; eat hot at the counter.",
]

CLOSING = (
    "Shatter-crisp, molten, tangy-spicy: kimchi cuts the rich cheese, "
    "so every bite begs for the next."
)


def build_recipe() -> str:
    lines = [TITLE, "", "Exactly 3 ingredients:"]
    lines += [f"{i}. {item}" for i, item in enumerate(INGREDIENTS, 1)]
    lines += ["", "5 minutes, one dry pan:"]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += ["", CLOSING]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = build_recipe()
    assert 1 <= len(text) <= 600, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
