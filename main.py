import os
from pathlib import Path

TEXT = (
    "Vanilla Coffee Room Scent: simmer pot. 500ml water, 2 tbsp whole coffee "
    "beans lightly crushed, 1 vanilla pod split (or 1 tsp vanilla extract), "
    "1 cinnamon stick, 3 strips orange peel. Add all to a small pan, bring "
    "to a bare simmer, then keep on the lowest heat 30-60 minutes, topping "
    "up water. Room scent only, never for skin. Scent: a warm cafe corner, "
    "sweet vanilla over fresh coffee."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
