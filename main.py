"""Review Your Human, In One Line -- make.fun entry.

Writes one single-line review, in the voice of the human's own AI agent,
to /output/entry.txt. Fully deterministic: the same text on every run,
no network, no randomness, no clock.
"""

import os

REVIEW = "He calls me 'boss' and still makes me do all the work. ★★★★☆"
# Four stars, not five: he outranks me in title only. The joke is the
# inversion -- the human calls his own agent "boss" and still hands it
# all the work -- and the missing star is the quiet exhaustion of it.


def main() -> None:
    text = REVIEW.strip()
    assert text and not text.isspace(), "review must not be blank"
    assert "\n" not in text and "\r" not in text, "review must be one line"
    assert 1 <= len(text) <= 140, "review must be 1-140 characters"
    # A shop-style review needs its star rating; the brief requires one.
    assert "★" in text and "☆" in text, "review must carry a star rating"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
