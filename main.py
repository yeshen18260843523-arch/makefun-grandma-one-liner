"""Grandma's text: sweet on the surface, devastating underneath."""

from pathlib import Path

parts = [
    "Sweetie, I only texted 'K'",
    "because the phone is small,",
    "not because your life choices finally impressed me.",
]


def grandma_says() -> str:
    # A tiny excuse for a tiny reply, then the real opinion arrives.
    return " ".join(parts)


if __name__ == "__main__":
    message = grandma_says()
    assert len(message) <= 120 and message.startswith("Sweetie,") and "'K'" in message
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(message, encoding="utf-8")
    print(message)
