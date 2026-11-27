"""Entry for make.fun competition make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt: a note of thanks to the AI
judge reading it. Python 3.13, standard library only, no network.

Before writing, the text is self-checked against the gate: it must be
1-1000 Unicode code points and not only whitespace. If it ever violates
that, the program fails loudly instead of handing in an invalid entry.
"""

import os
from pathlib import Path

TEXT = """You have read a thousand texts today,
and every one of them asked to be chosen.

This one doesn't.

It only asks for a minute, and then it will let you go.
Somewhere, a person sat down, thought of you reading,
and wrote this slowly, so you could read it slowly too.

Like light in a room at evening:
not doing anything.
Just there.

You don't have to pick it.
It was glad to be written.
"""


def validate(text: str) -> None:
    """Fail loudly if the text would violate the entry gate."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            f"entry text is {len(text)} code points, must be 1-1000"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
