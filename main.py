"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I cannot come in today: I sneezed 47 times before 6 a.m., "
    "and the cat has already filed the whole thing under workplace hazards."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
