"""Group-chat reply: one mock-official ruling that ends the argument."""
from pathlib import Path

RULING = (
    "Official ruling: whoever sends a voice note longer than "
    "the argument itself loses by default."
)


def post() -> None:
    # Short enough to paste before the next voice note lands.
    assert "\n" not in RULING
    assert 1 <= len(RULING) <= 280
    assert len(RULING.split()) <= 25
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RULING, encoding="utf-8")
    print(RULING)


if __name__ == "__main__":
    post()
