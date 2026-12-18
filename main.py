"""Emit the vanilla espresso room-scent recipe for the make.fun entry."""

from pathlib import Path

RECIPE = (
    "Vanilla Bean Espresso Steam. Split 1 vanilla bean (3 g) and scrape the "
    "seeds into 600 ml water with the pod, 16 g coarsely cracked coffee beans, "
    "14 g dark brown sugar, 4 g cocoa powder, 3 g dried orange peel, 1 star "
    "anise (1 g) and 0.3 g fine salt. Heat to 82 C, hold at the barest simmer "
    "for 45 minutes, and top up with 100 ml hot water every 15 minutes; never "
    "boil. Room scent only, never on skin. Vanilla custard and espresso crema "
    "rise together, cocoa deepens the base, and orange with star anise leaves "
    "a polished, hotel-lounge glow."
)


def checked_recipe() -> str:
    """Return the recipe after confirming it fits the entry rules."""
    text = RECIPE.strip()
    if not text:
        raise ValueError("recipe must not be empty")
    if len(text) > 800:
        raise ValueError("recipe exceeds the 800-character limit")
    return text


def main() -> None:
    text = checked_recipe()

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
