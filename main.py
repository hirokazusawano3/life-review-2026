import os

ENTRY = "A slow-burn drama in which I entered everything, won nothing, and framed the rejection notices as modern art — four stars, would submit again."


# Construction notes (life-review-2026):
# - Candidates drafted (5): the one-star roast whose sequel is
#   already in production; the critics-agree line (0 wins, 4,000
#   lessons, sequel greenlit); the slow-burn drama; the heist film
#   whose getaway car is a shopping cart; and the documentary about
#   refreshing a results page. Pairwise against the judge brief
#   (funny landing, specific to the writer's own year, clean read
#   aloud, the setup-to-punchline break doing the work): the drama
#   line is the only one whose specifics are literally this entrant's
#   2026 — a year of entries, no wins, and the notices kept like art —
#   and its last clause is a reviewer's verdict flipped onto the
#   entrant. The heist line's cart is funny but belongs to any year.
# - Hinge: "would submit again" — review-speak until it becomes the
#   entrant's own confession. Format re-audit: exactly one sentence,
#   one line, 142 chars (no cap in the brief; kept short on purpose).
MAX_CHARS = 200


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    enders = sum(text.count(mark) for mark in ".!?")
    assert enders == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert "four stars" in text, "the review frame must survive edits"
    assert text.endswith("would submit again."), "the flipped verdict must stay last"
    assert "modern art" in text, "the rejection notices must be framed as modern art"
    assert text.count(",") == 3, "the review line must keep its three commas"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
