"""Washing machine's one-liner.

Writes a single first-person line in the washing machine's voice to
/output/entry.txt. Deterministic: no input, no randomness, no network.
Python 3.13 standard library only.
"""

import os

ENTRY = (
    # The machine's grievance: the owner lies about the load size,
    # the drum knows the truth, and 1,200 RPM of spin is its therapy.
    "You call it 'just a quick load' and then stuff me with a duvet, "
    "three hoodies, and a towel the size of a small country. "
    "I spin at 1,200 RPM and I am still not over it."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
