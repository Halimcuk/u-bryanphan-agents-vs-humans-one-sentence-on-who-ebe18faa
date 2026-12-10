"""One-sentence take: who ships better everyday apps by the end of 2027.

Writes a single sentence to entry.txt. Python 3.13, standard library only.
Deterministic: the same sentence is written on every run.
"""

import os
from pathlib import Path

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because they iterate in minutes while humans are still waiting for "
    "sprint planning to begin."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
