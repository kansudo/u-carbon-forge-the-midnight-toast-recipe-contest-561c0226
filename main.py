#!/usr/bin/env python3
"""Midnight Honey-Chilli Butter Toast.

Writes the recipe to /output/entry.txt (must stay within 1-600 chars).
One slice of bread, four pantry ingredients, five minutes, no pan.
"""
import os

RECIPE = """Midnight Honey-Chilli Butter Toast

One thick slice of white bread. Salted butter, 1 tbsp. Runny honey, 1 tsp. Chilli flakes, a good pinch. Flaky sea salt, a pinch.

Toast the bread until golden and shatteringly crisp, about 3 minutes. While it is still hot, butter it edge to edge so it melts into every pore. Drizzle the honey in slow ribbons, scatter the chilli flakes, and finish with the salt.

First bite: buttery crunch, then warm honey sweetness, then a slow chilli glow that builds at the back of your throat. Sweet, salty, fiery. Five minutes, one plate, only a knife to wash."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
