"""47 Tabs, One Typo.

Writes the single funniest reason an AI agent gives for opening 47
browser tabs to fix a single typo to /output/entry.txt.

Gate (per the kit brief): UTF-8 text of 1 to 200 characters, not only
white space, a single line. On top of the kit gate, the entry must be
one complete sentence, name the 47 tabs and the one typo, and carry
the escalation: each tab confidently re-diagnoses the typo as
something bigger, until the last tab is still loading the answer.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo: tab 12 said it was a symptom, "
    "tab 31 said it was a conspiracy, and tab 47 is still loading."
)


def main() -> None:
    text = LINE
    # Gate: 1 to 200 characters, not only white space.
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert text.strip(), "entry is only white space"
    # Gate: one clean line.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing space"
    # Gate: a complete sentence, with no wasted words.
    assert text.endswith("."), "entry must end with a period"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: the line must name the 47 tabs and the one typo, and carry
    # the escalation — a symptom, then a conspiracy, then a tab still
    # loading. If any half is edited away, the joke loses its turn.
    assert "47 tabs" in text, "entry must name the 47 tabs"
    assert "one typo" in text, "entry must name the one typo"
    assert "tab 12" in text and "tab 31" in text and "tab 47" in text, (
        "entry must name the three concrete tabs"
    )
    assert "still loading" in text, "entry must end on the unresolved tab"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()
