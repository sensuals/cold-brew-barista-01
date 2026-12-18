"""Cold Brew Barista entry.

Writes one short home cold brew concentrate recipe to
/output/entry.txt. The text is fixed, so every run in the
no-network sandbox writes the same bytes. The recipe is a
1:5 concentrate, diluted 1:1 before drinking.
"""

from pathlib import Path

ENTRY = (
    "Jar: 100g medium-roast coffee, coarse like sea salt, "
    "+500g filtered water (1:5). Stir 10s, cover, steep 16h "
    "at 20C. Paper-filter; secret: never squeeze bitter "
    "grounds. Dilute 1:1."
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 180


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
