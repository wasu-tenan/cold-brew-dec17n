"""Cold brew concentrate recipe entry.

Writes one recipe (at most 180 characters) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
The formula: 100g coffee to 500g water is a 1:5 concentrate, and
diluting 1 part concentrate with 2 parts water gives 1:15 strength.
"""

import os
from pathlib import Path


def build_entry() -> str:
    """Return the recipe text, with every quantity stated exactly."""
    coffee = "100g med. Brazil Cerrado, coarse sea-salt grind"
    steep = "+500g 4°C water +0.5g salt (1:5); stir 10s, lid, fridge 16h."
    strain = "Rinse paper, strain, no squeeze."
    serve = "Dilute 1:2 water (1:15): not bitter."
    return f"{coffee} {steep} {strain} {serve}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = build_entry()
    assert 1 <= len(entry) <= 180, len(entry)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)
    print(f"{len(entry)} characters")


if __name__ == "__main__":
    main()

# Recipe ratios verified: 1:5 concentrate diluted 1:2 to 1:15.
# Salt is dosed at 0.5 grams per batch, never per glass.
