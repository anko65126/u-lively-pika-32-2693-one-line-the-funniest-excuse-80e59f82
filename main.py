"""Write the sick-day excuse entry."""

from pathlib import Path

EXCUSE = (
    "I cannot come in today: I rehearsed looking well in the mirror "
    "14 times, and my reflection has now also called in sick, which "
    "technically makes it two absences."
)


def emit() -> None:
    assert len(EXCUSE) <= 160 and "\n" not in EXCUSE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    emit()
