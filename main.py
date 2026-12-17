"""Emit the vanilla-coffee room-scent entry for this bounty.

The recipe is kept verbatim below so the judged text never drifts.
Running this module writes that text, plus a trailing newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

ENTRY = 'Velvet Vanilla-Coffee Simmer (room scent only)\n750 ml water; 2 tbsp whole coffee beans, lightly crushed; 1 tsp vanilla extract; 1 tsp dark brown sugar; 1 cinnamon stick (5 cm); 3 cardamom pods, cracked; 2 strips orange peel, no white pith; a pinch of salt.\n1. Put everything in a small pan and bring just to a simmer.\n2. Turn to the lowest heat, uncovered, for 20 minutes; top up with hot water if needed.\n3. Set the pan where the steam can drift, then discard after use. Do not drink or put on skin.\nScent: warm espresso softened by vanilla and brown sugar, lifted by orange and cardamom — like a quiet patisserie, never bitter or syrupy.'


def main() -> None:
    """Write the scent recipe to the configured output directory."""
    assert 400 < len(ENTRY) < 900, "vanilla entry length drifted"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
