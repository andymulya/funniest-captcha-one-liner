"""Write one line for make.fun's "Funniest CAPTCHA One-Liner" bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The line is what a CAPTCHA says to a human proving they are not a
robot. The joke is the CAPTCHA taunting the human: the robots already
finished the puzzle in 0.4 seconds — they just cannot explain why they
clicked what they clicked. The human's proof is not speed but
understanding, and the CAPTCHA knows it. The revision opens with the
challenge itself ("Prove you're not a robot") and swaps "already did
it" for "finished", so the robots' speed lands harder against their
failure to explain.
"""

import os
from pathlib import Path

LINE = (
    "Prove you're not a robot: click every traffic light. The robots "
    "finished in 0.4 seconds, but they still can't explain why."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-200")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
