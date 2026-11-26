"""Funniest Forecast for a City That Isn't.

Writes a single line (at most 120 characters): the funniest weather
forecast for the invented city of Wobbleford. Fully deterministic:
no randomness, no network, no clock. The chosen line is a fixed
constant, validated, then written verbatim to /output/entry.txt.
"""

import os

# The chosen forecast line for Wobbleford.
ENTRY = (
    "Wobbleford: 31\u00b0C, light drizzle from below; "
    "umbrellas worn upside down, buses may float after 3pm."
)

MAX_LENGTH = 120


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= MAX_LENGTH, (
        "entry must be 1-120 characters, got %d" % len(text)
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
