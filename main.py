"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three steps (275 characters, inside the 280-character
gate) to /output/entry.txt. Deterministic, no network, no randomness.

The rescue, in order: stop the scorch spreading and vent the burnt
steam without stirring it through the rice; lift only the clean top
layer into a fresh bowl, leaving a buffer above the char unscraped;
then spread and air the saved rice so smell and steam leave before a
dry towel covers it, keeping the grains fluffy and separate.
"""

import os

ENTRY = (
    "1. Off heat now; don't stir. Set pot on a cold wet towel; "
    "lift lid away to vent burnt steam.\n"
    "2. Spoon top rice gently into a clean bowl, stopping well "
    "above the scorch; never scrape.\n"
    "3. Spread, fluff, air 2 min to shed smell and steam; "
    "cover with dry towel: fluffy, separate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
