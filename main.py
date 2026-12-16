#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack recipe entry."""

import os
from pathlib import Path

ENTRY = """The 2 AM Peanut-Butter-Chocolate Quesadilla
Exactly 3 ingredients: 1 flour tortilla, 2 tablespoons peanut butter, and 2 tablespoons chocolate chips (or chopped chocolate).
Spread peanut butter over half the tortilla, scatter the chocolate on top, fold into a half-moon, and press the edge shut. Toast in a dry pan over medium heat, 45 seconds per side, until crisp and spotted with the chocolate just melted. Rest 30 seconds — molten peanut butter is lava — then eat over the sink. Salty, sweet, crisp, gooey: a warm candy bar in a tortilla, done in 2 minutes, no plate, one pan to wipe.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 600
    print(written, end="")
    print(f"[{len(written)} characters]")


if __name__ == "__main__":
    main()
