"""The Gray Fan.

One sentence: the funny backup plan for when the Wi-Fi dies. The
little fan icon turns gray, and the silence that follows exposes how
much thinking had been outsourced to the connection.
"""

import os

ENTRY = (
    "When the Wi-Fi fan goes gray, we will sit in silence and "
    "discover none of us knows our own opinions anymore."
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
