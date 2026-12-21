"""Write the cat's excuse for the snow globe incident.

The field is saturated with gravity tests, sunbeam evictions and
inspection audits, so this line goes somewhere else entirely: a
rescue. The tiny man in the red scarf has been waving for help
since Christmas 2019, nobody ever shoveled his roof, and the cat
is not sorry -- the flood set him free, and overtime is owed.
"""

import os

LINE = (
    "I knocked the snow globe off the shelf because the tiny man "
    "in the red scarf has been waving for help since Christmas 2019 "
    "and nobody shoveled his roof once; the flood was a rescue, "
    "he's free now, and you owe me tuna for the overtime."
)


def main() -> None:
    # Gate: /output/entry.txt, UTF-8, 1-280 characters, one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
