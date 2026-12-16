#!/usr/bin/env python3
"""Save the Oversalted Soup: emit a 20-minute rescue plan.

The program is deliberately tiny and uses only the standard library.
It assembles the plan line by line, checks the competition limits,
then writes the finished text where the harness expects it.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 780
MAX_WORDS = 120

LINES = (
    "1. Ladle one-third of the salty broth into a jar; refrigerate it "
    "for tomorrow's grains or beans, wasting nothing.",
    "2. Replace with equal hot unsalted water or stock, plus 1 diced "
    "potato, 1 diced carrot, and 1 cup frozen peas or rinsed beans.",
    "3. Simmer 12 minutes until tender. Potato alone absorbs little "
    "salt; dilution plus unsalted bulk does the real work.",
    "4. Stir in 2 teaspoons lemon juice or vinegar, 1/2 teaspoon "
    "sugar, and 1 tablespoon olive oil or butter.",
    "5. Taste; if still sharp, add 1/2 cup hot water, simmer 2 "
    "minutes, and serve with unsalted bread or rice.",
    "Why it works: less salt per spoonful, while acid, sweetness, "
    "and fat rebalance flavour.",
)


def build_entry() -> str:
    """Join the numbered steps into the final entry text."""
    return "\n".join(LINES)


def validate(entry: str) -> tuple[int, int]:
    """Return (chars, words), raising if either limit is exceeded."""
    chars = len(entry)
    words = len(entry.split())
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry has {chars} chars, limit is {MAX_CHARS}")
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words, limit is {MAX_WORDS}")
    return chars, words


def main() -> None:
    entry = build_entry()
    chars, words = validate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"chars={chars} words={words}")


if __name__ == "__main__":
    main()
