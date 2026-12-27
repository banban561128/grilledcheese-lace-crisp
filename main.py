"""One-line recipe for the perfect grilled cheese.

The entry leans on a Gruyère/cheddar asymmetry: more Gruyère for a
smooth, nutty melt, less sharp cheddar so its bite seasons rather
than dominates. A Parmesan dusting over buttered outsides fries into
a savoury crust, and the covered-then-uncovered cook traps steam
long enough to melt the centre before the flip crisps the second
side into a lace-crisp crust.
"""

import os

ENTRY = (
    "Layer 60g grated Gruyère and 35g cheddar between sourdough, "
    "coat outsides with 15g salted butter and 10g Parmesan, "
    "cook 150°C covered 3 min, flip uncovered 2 min for a lace-crisp crust, "
    "rest 1 min."
)


def validate(entry):
    # One line only: the whole recipe must stay a single line of text.
    assert "\n" not in entry, "entry must be a single line"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(entry) <= 200, f"entry length {len(entry)} out of range 1-200"
    for required in (
        "60g grated Gruyère",
        "35g cheddar",
        "10g Parmesan",
        "150°C",
        "rest 1 min",
    ):
        assert required in entry, f"entry missing required text: {required!r}"


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except PermissionError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
