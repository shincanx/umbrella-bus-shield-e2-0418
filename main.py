"""Umbrella excuse, second entry, rebuilt from scratch in a fresh directory.

The brief asks for one shameless sentence, at most two hundred characters,
explaining a broken umbrella with a specific punchline. My chosen angle is
the owner who refuses to abandon the wreck: the umbrella inverts at a bus
stop, its ribs become a makeshift riot shield during a sprint, and the
soaked arrival at a morning budget meeting is reframed, without a shred of
embarrassment, as evidence in a safety protest.

Six manual drafts were weighed before settling. A corpse-of-the-umbrella
shield was vivid but funereal. A plain riot-shield sprint was punchy yet
generic. A formal protest against unsafe weather had shamelessness but no
scene. Exhibit A in a meeting supplied a courtroom snap. A timed bus made
the excuse falsely precise, which is funnier. Combining the timed bus, the
budget meeting, and Exhibit A gave specificity, escalation, and a punchline
that lands on protest rather than apology, so that combination won.

The program itself is deliberately tiny and standard-library only: it reads
the output directory from the MAKEFUN_OUTPUT_DIR environment variable,
creates that directory when needed, and writes the single sentence to
entry.txt with exactly one trailing newline. No network, no dependencies,
no randomness; the joke must survive a clean grader unchanged.
"""

import os
from pathlib import Path

SENTENCE = (
    "My umbrella inverted at the 8:12 bus stop, so I sprinted behind its "
    "ribs like a riot shield and I'm joining the 9am budget meeting soaked "
    "as Exhibit A in my safety protest."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
