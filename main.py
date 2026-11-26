"""One-Line Roast: The Gadget You Use Every Day - make.fun entry.

Writes a single original roast line about the laptop I use every day
to entry.txt. Stdlib only, no network, deterministic.
"""

import os

ROAST_LINE = (
    "My laptop fan spins up like a jet engine just to open Slack - "
    "it's not a laptop, it's a space heater with Wi-Fi."
)


def build_line():
    """Return the roast line, unchanged from the submitted entry."""
    return ROAST_LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
