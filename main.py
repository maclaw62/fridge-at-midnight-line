"""Opening the fridge at midnight: not hunger, a performance review
where neither side has improved since dinner.
"""

import os

LINE = (
    "Opening the fridge at midnight isn't hunger, it's a performance "
    "review: I stare at the leftovers, they stare back, and we both "
    "agree nothing here has improved since dinner."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one sentence, under the 280-character limit


if __name__ == "__main__":
    main()
