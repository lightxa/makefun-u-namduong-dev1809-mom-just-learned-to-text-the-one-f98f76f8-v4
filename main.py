"""One-line text from a mom who just learned to text.

Candidates considered:
1. HI HONEY, THIS IS MOM. I SENT A THUMBS UP BUT IT WAS THE MIDDLE ONE.
   DINNER SUNDAY. LOVE MOM
2. Hello dear, I am typing this on the phone you gave me. How do I make
   the letters stop being so big.
3. HONEY THE PHONE KEEPS CORRECTING MY WORDS. ALSO YOUR FATHER SAYS HI
   BUT HE IS IN THE SAME ROOM.

Judge simulation: candidate 2 explains the joke instead of performing
it, and candidate 3 is two smaller gags sharing one line. Candidate 1
performs the whole character in the formatting alone: all caps, signing
her name twice, a cheerful emoji mix-up with an accidental rude gesture,
and dinner plans delivered like an official notice. It reads instantly
as a real mom text, so candidate 1 is the entry.
"""

import os
from pathlib import Path

LINE = (
    "HI HONEY, THIS IS MOM. I SENT A THUMBS UP BUT IT WAS THE MIDDLE ONE. "
    "DINNER SUNDAY. LOVE MOM"
)


def output_dir():
    """Return the directory the entry file belongs in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry():
    """Write the chosen one-liner to entry.txt and return its path."""
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main():
    assert "\n" not in LINE and LINE.strip() == LINE
    write_entry()


if __name__ == "__main__":
    main()
