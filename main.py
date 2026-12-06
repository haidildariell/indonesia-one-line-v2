"""Indonesia in One Line (v2) — entry printer.

Prints the single competition line to stdout. Deterministic:
same output on every run, no input, no files, no network.
"""

ENTRY_PARTS = [
    "Off Derawan Island, you wade into a pitch-black sea at night and",
    "watch sparks of living light blink around your arms like underwater",
    "fireflies, while a green sea turtle the size of a wheelbarrow",
    "surfaces to breathe beside your kayak.",
]

ENTRY = " ".join(ENTRY_PARTS)

MAX_CHARS = 280


def main():
    assert len(ENTRY) <= MAX_CHARS, "entry exceeds 280 characters"
    print(ENTRY)


if __name__ == "__main__":
    main()
