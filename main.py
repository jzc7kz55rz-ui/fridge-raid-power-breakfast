"""Fridge Raid Breakfast entry: writes the 10-minute cheesy veggie breakfast wrap recipe to /output/entry.txt."""

import os

ENTRY = """The 10-Minute Cheesy Veggie Breakfast Wrap

Ingredients (1 serving):
- 2 eggs
- 1 large tortilla or flatbread
- 1/2 cup frozen mixed veg
- 1/4 cup grated cheese
- 2 tbsp Greek yogurt
- 1 tsp oil, salt, pepper, hot sauce

Steps:
1. Heat the oil in a pan; cook the frozen veg 2 minutes until hot and dry.
2. Beat the eggs with salt and pepper, pour over the veg and scramble 2 minutes until just set.
3. Warm the tortilla in the same pan 30 seconds a side, then pile on the eggs.
4. Top with cheese and yogurt, add hot sauce, roll up and eat on the walk to class.

Protein: about 24 g per serving. Time: 10 minutes, one pan, one wrap."""
MAX_CHARS = 1000  # the gate accepts 1..1000 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
