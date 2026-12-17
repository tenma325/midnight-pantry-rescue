"""A recipe card for the hour when shops are shut and hunger is not.

Midnight cooking has rules of its own: no shopping, no second
pan, no ingredient that needed buying today. This card obeys
all three. Its five components — rice, a small tin of tuna,
miso, butter and soy sauce — keep for months in a cupboard
or fridge door, and the method is sequenced so a cook running
on fumes never waits on anything: the rice heats while the
seasoning paste is stirred in a mug, the paste rests on the
hot rice so the butter melts through it, and the tuna folds
in at the end, warmed but not cooked twice.

One ordering decision carries the flavour. Butter placed
under the hot rice melts into the grains themselves, taking
the miso with it, so the bowl tastes seasoned all the way
through instead of wearing a greasy coat on top.

The program keeps the card inside the bounty's character
window, checks the ingredients, the numbered method and the
pro tip are present and in order, and only then writes the
card to /output/entry.txt.
"""

from pathlib import Path

ENTRY = """MIDNIGHT MISO TUNA BUTTER RICE (for one hungry cook)
Ingredients: 200g cooked rice (1 microwave pack or leftover), 1 small tin tuna (70g, drained), 1 tbsp miso, 10g butter, 1 tsp soy sauce, 2 tbsp frozen peas if you have them, black pepper.
Method:
1. Tip the rice into a microwave-safe bowl, sprinkle on 1 tbsp water, cover and heat 2 minutes at 600W until steaming.
2. While it heats, stir the miso, butter and soy sauce in a small mug into a rough paste; do not worry about lumps.
3. Spread the paste over the hot rice, cover again and rest 1 minute so the butter melts through.
4. Add the tuna and peas, fold everything together 10 times with a spoon, rest 30 seconds, then pepper generously.
Pro tip: put the butter under the rice, not on top - the trapped steam melts it into the grains, so every bite tastes seasoned instead of greasy."""

SECTIONS = ("Ingredients:", "Method:", "Pro tip:")


def how_long_is_the_card() -> int:
    """Return the exact character count the judge will measure."""
    return len(ENTRY)


def sections_follow_cooking_order(text: str) -> bool:
    """Check the three labelled sections appear in cooking order.

    A card read top to bottom at midnight should walk the
    cook from shopping the cupboard, through the method,
    to the tip, so this helper compares the positions of
    the three section labels on the submitted text itself.
    """
    positions = [text.index(label) for label in SECTIONS]
    return positions == sorted(positions)


def every_staple_is_on_the_card(text: str) -> bool:
    """Check all five staples are named on the card itself.

    The rescue fails if any staple lives only in a separate
    list, so the helper searches the exact entry text for
    rice, tuna, miso, butter and soy sauce by name.
    """
    lowered = text.lower()
    return all(name in lowered for name in ("rice", "tuna", "miso", "butter", "soy sauce"))


def sink_inventory() -> str:
    """Return the full list of washing-up the recipe creates.

    One bowl, one mug, one spoon: the whole inventory fits
    in a single small sink of hot water, which is part of
    the rescue — a midnight meal that generates a morning
    chore has only moved the problem, not solved it.
    """
    return "Washing-up inventory: one bowl, one mug, one spoon. Nothing else at all."


def main() -> None:
    assert 600 <= how_long_is_the_card() <= 950, "bounty window: 600 to 950 characters"
    assert how_long_is_the_card() <= 1000, "bounty cap: at most 1000 characters"
    assert sections_follow_cooking_order(ENTRY), "sections must stay in cooking order"
    assert every_staple_is_on_the_card(ENTRY), "all five staples must be named"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"[{how_long_is_the_card()} characters]")
    print(sink_inventory())


if __name__ == "__main__":
    main()
