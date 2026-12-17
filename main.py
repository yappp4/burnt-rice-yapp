#!/usr/bin/env python3
"""Save the Burnt Rice: three-step kitchen rescue entry."""
import os
from pathlib import Path

TEXT = (
    "1. Off heat: pot on cold wet towel, lid ajar 2 min, never stir; "
    "smoke vents, crust stops cooking.\n"
    "2. Spoon top rice shallowly into a wide bowl, stop 2 cm above "
    "dark layer; leave brown grains.\n"
    "3. Spread 2 cm thin, dry towel on top 3 min to catch smoke; "
    "lift-fluff, serve fluffy."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root = Path("/output")
    if root.is_dir():
        return root
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
