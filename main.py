"""Luxury Vanilla Coffee Room Scent Recipe.

Writes one short English room-scent recipe (exact quantities, simple
steps, a scent description; room-only, no skin use, no flammable
solvents) to /output/entry.txt, as the bounty harness expects.
The recipe is at most 800 characters.
"""

from pathlib import Path

RECIPE = """\
VANILLA-COFFEE SIMMER POT, "Cafe at Dusk" (room scent only)

YOU NEED
500 ml water · 3 tbsp coffee beans, cracked
1 vanilla pod, split (or 2 tsp extract)
1 tbsp dark brown sugar · 1 cinnamon stick
2 strips orange peel, no pith · 3 cardamom pods, cracked
1 pinch sea salt · 1 tsp cocoa

METHOD
1. Everything into a small pan. Salt and cocoa round off coffee bitterness so vanilla can be smelled.
2. Gentlest simmer, small bubbles, lid off. Boiling cooks vanilla flat.
3. Lowest heat 20-30 min; top up 100 ml hot water if below halfway.
4. Off, let steam drift. Re-simmer twice; refrigerate between uses, discard after 2 days.

SCENT: warm espresso softened by vanilla cream, orange and cardamom lifting it like spiced latte. Luxurious, never sweet-shop. Room only, never on skin or unattended.
"""


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 800, f"recipe is {len(text)} characters"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"\n[{len(text)} characters -> {target}]")


if __name__ == "__main__":
    main()
