"""One-Liner Laughs entry.

Writes a single original joke, at most 200 characters, to /output/entry.txt.

The joke: a setup with a clear payoff in one line.
  Setup:  I bought a standing desk to be healthier...
  Payoff: ...now I just sit on the floor next to it.
The twist lands on the last clause: the healthier purchase changes
nothing, because the sitter simply moves to the floor beside it.
One sentence, no setup wasted, nothing after the punchline.
"""

import os

JOKE = "I bought a standing desk to be healthier; now I just sit on the floor next to it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE + "\n"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(JOKE)


if __name__ == "__main__":
    main()
