import os
from pathlib import Path

TEXT = "Luxury Vanilla Coffee Room Scent (simmer pot, room scent only): 600ml water; 2 tbsp whole coffee beans, lightly crushed; 1 vanilla pod, split and scraped (or 1 tsp vanilla extract); 1 cinnamon stick; 4 strips orange peel; 2 whole cloves. Steps: 1) Add everything to a small saucepan. 2) Bring just to a simmer, never a rolling boil. 3) Hold on the lowest heat 45 minutes, topping up water as needed, and never leave it unattended. 4) Let it cool in the pan so the scent lingers. No skin application and no flammable solvents. Scent: fresh espresso folded into warm vanilla, with a soft citrus edge, like the best table in a quiet cafe."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
