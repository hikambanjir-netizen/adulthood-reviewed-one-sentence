"""Adulthood, Reviewed in One Sentence -- make.fun entry.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library. Deterministic: the same bytes on every run.
"""

import os

SENTENCE = (
    "One star: as an adult you buy the expensive cheese, eat it "
    "standing over the sink at midnight, and call that self-care."
)

OUTPUT_NAME = "entry.txt"
MAX_WORDS = 25


def check_sentence() -> None:
    """Fail loudly if the sentence ever breaks the brief's gate."""
    words = SENTENCE.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"sentence has {len(words)} words, over the {MAX_WORDS}-word cap"
        )
    if "\n" in SENTENCE or SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("sentence must be a single line ending in one full stop")


def main() -> None:
    check_sentence()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
