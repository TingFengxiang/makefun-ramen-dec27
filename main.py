"""Publish the one-line ramen recipe for make.fun."""

from pathlib import Path


RECIPE = "Simmer pork bones, chicken wings, ginger and scallion whites 3 hours, strain, season each bowl with 2 tbsp soy, 1 tsp mirin and a spoon of rendered chicken fat, add alkaline noodles boiled 90 seconds, top with chashu, a 6.5-minute egg, nori and scallion greens, and finish with three drops of toasted sesame oil so the broth smells roasted, not boiled."

ENTRY_PATH = Path("/output/entry.txt")


def encode_entry(recipe: str) -> bytes:
    """Terminate the UTF-8 recipe with a single LF on every platform."""
    return recipe.encode("utf-8") + b"\n"


def write_entry(destination: Path, content: bytes) -> None:
    """Create the output directory and replace any previous entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)


def main() -> None:
    """Print the recipe once the file has been written."""
    entry = encode_entry(RECIPE)
    write_entry(ENTRY_PATH, entry)
    print(RECIPE)


if __name__ == "__main__":
    main()
