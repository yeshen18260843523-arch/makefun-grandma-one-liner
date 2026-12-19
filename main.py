"""Grandma is the original search engine."""
import pathlib

GRANDMA_SAYS = (
    "My grandma doesn't need Google; she raised the people who keep "
    "asking her where everything is."
)
CAP = 120

class TooWordy(Exception):
    pass

def sanity(text):
    if len(text) > CAP:
        raise TooWordy(f"{len(text)} chars beats the {CAP} cap")
    if "\n" in text or "\r" in text:
        raise TooWordy("one liner means one line")
    if "\t" in text or any(ord(c) < 32 for c in text):
        raise TooWordy("no tabs or control characters")
    if "grandma" not in text.lower():
        raise TooWordy("grandma must be in the joke")
    if "Google" not in text:
        raise TooWordy("the search engine she replaces must be named")
    if not text.endswith("."):
        raise TooWordy("grandma finishes her sentences")
    return text

def run():
    line = sanity(GRANDMA_SAYS)
    folder = pathlib.Path("/output") if pathlib.Path("/output").is_dir() else pathlib.Path(__file__).parent
    (folder / "entry.txt").write_text(line, encoding="utf-8")
    print(line)
    print(len(line))

if __name__ == "__main__":
    run()
