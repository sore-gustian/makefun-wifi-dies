"""Candlelit Vigil for the Router.

One sentence: the funny backup plan for when the Wi-Fi dies. The
household treats the outage as a small ceremony instead of a crisis.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, we will hold a candlelit vigil around the "
    "router and finally learn the names of the people we live with."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "the gate caps the sentence at 240 characters"
    assert "\n" not in ENTRY, "the plan must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
