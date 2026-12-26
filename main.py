import os
from pathlib import Path

EXCUSE = (
    "After a hundred drizzles, I assumed we'd agreed I was "
    "decorative, so when that gust flipped me inside out mid-puddle, "
    "I retired on the spot rather than die for a meeting you were "
    "already late for."
)


def emit() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
