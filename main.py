"""Write one grandma-friendly job explanation to /output/entry.txt.

The competition asks for a single sentence, at most 25 words, that
explains a modern job so a grandmother both understands it and laughs.
The chosen job is prompt engineering, translated into plain words:
asking a robot nicely, then rephrasing "please" until it works.
"""

import os

LINE = (
    "Grandma, I'm a prompt engineer: my whole job is asking a robot "
    "nicely, then saying 'please' in forty different fonts until it works."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    """Hold the line to the competition's own caps before writing it."""
    words = line.split()
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, cap is {MAX_WORDS}")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry has {len(line)} characters, cap is {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def output_path() -> str:
    """Prefer the grader's /output, fall back to a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> None:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
