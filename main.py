"""make.fun entry: The Midnight Toast Recipe Contest.

Writes one short toast recipe to /output/entry.txt: one slice of bread,
at most four ordinary pantry ingredients, and the steps that bring it
together fast. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Genuine toast recipe: exactly one slice of white sourdough + exactly
   four ordinary pantry ingredients (salted butter, mature cheddar,
   runny honey, chilli flakes) -- nothing else is added.
2. Mouthwatering: butter "until it glistens", cheese that "smells
   nutty", honey going "glossy", chilli "blooming", and the cheese
   that "still stretches" -- sight, smell, heat and pull in one bite.
3. Inventive: hot honey + chilli flakes on molten cheddar -- a surprising
   sweet-heat twist that still fits an ordinary pantry.
4. Beginner friendly and quick: one dry frying pan, lid on, 2 minutes;
   no special equipment, no failure mode a first-time cook can hit.
5. Enough detail: exact quantities (10 g butter, 40 g cheddar,
   1 teaspoon honey, a pinch of chilli flakes) in the order they happen.
"""

import os
import sys

RECIPE = (
    "Midnight Hot-Honey Cheddar Toast. One thick slice of white sourdough, "
    "buttered edge to edge with 10 g salted butter until it glistens. "
    "Pile on 40 g mature cheddar, torn into rough shards so it melts into "
    "every crater. Lay it in a dry frying pan over medium heat, lid on, "
    "2 minutes, until the cheese bubbles, browns at the edges and smells "
    "nutty. Drizzle over 1 teaspoon runny honey, scatter a pinch of chilli "
    "flakes, and watch the honey go glossy as the chilli blooms in the "
    "heat. Sweet, salty, slow burn \u2014 pull it apart and eat it standing "
    "in the kitchen, while the cheese still stretches."
)

MAX_CHARS = 600

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(recipe: str) -> str | None:
    if not (1 <= len(recipe) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(recipe), MAX_CHARS)
    if not recipe.strip():
        return "entry is only whitespace"
    return None


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    error = validate_entry(RECIPE)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
