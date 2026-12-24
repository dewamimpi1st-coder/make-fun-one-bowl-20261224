#!/usr/bin/env python3
"""Write the five-minute high-protein bowl recipe to entry.txt.

The bowl is built the way it is eaten: a no-cook tuna and cottage
cheese mash for the protein, sharp pickles and mustard to cut the
richness, hot sauce for heat, and cucumber rounds as the crunchy
vehicle. Nothing touches a stove, so the five minutes is generous.
"""

import os
from pathlib import Path

MAX_CHARS = 180


def build_recipe():
    mash = (
        "Mash a tuna pouch with cottage cheese, mustard, "
        "pickles and hot sauce"
    )
    serving = (
        "pile over cucumber rounds with everything seasoning"
    )
    payoff = (
        "deli tuna-melt energy, no cooking, about 35g protein."
    )
    return f"{mash}; {serving} — {payoff}"


def check_recipe(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"recipe must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("recipe must be exactly one line")
    if text != text.strip():
        raise ValueError("recipe must not carry surrounding whitespace")
    if "protein" not in text:
        raise ValueError("recipe must name its protein payoff")
    if "no cooking" not in text:
        raise ValueError("recipe must stay inside five minutes")
    return text


def main():
    recipe = check_recipe(build_recipe())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exactly the one line: no title, no quotes, no trailing newline.
    (out_dir / "entry.txt").write_text(recipe, encoding="utf-8")


if __name__ == "__main__":
    main()
