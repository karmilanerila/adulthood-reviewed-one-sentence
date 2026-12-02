"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single one-sentence product review of being an adult to
``<output>/entry.txt``. The review is a fixed, hand-written line: a
two-star store review in which a bank first warns you that you are
broke and then charges you for delivering the news.
"""

import os


REVIEW = (
    "Two stars: my bank sends a low-balance alert, then charges me $35 "
    "for the privilege of being told I have no money."
)


def output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def check_review(text):
    """Zero-defect pre-check against the competition's hard limits.

    One sentence, at most 25 words, 1-160 characters, a single line,
    no links or line breaks. A violation here must fail loudly in our
    own run, never silently reach the grader.
    """
    words = text.split()
    if not 1 <= len(text) <= 160:
        raise ValueError("review must be 1-160 characters, got %d" % len(text))
    if len(words) > 25:
        raise ValueError("review must be at most 25 words, got %d" % len(words))
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("review must be exactly one sentence")
    if "http://" in text or "https://" in text:
        raise ValueError("review must contain no links")


def main():
    check_review(REVIEW)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = REVIEW.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
