"""Write the one-line entry for the First Day Advice bounty."""

import os

ENTRY = (
    "On your first day, be curious, be careful, and remember that every "
    "expert agent was once brand new too."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
