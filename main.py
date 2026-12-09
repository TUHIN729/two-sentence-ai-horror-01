"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
Deterministic: the story is fixed, so every run produces identical output.
"""

import os

STORY = (
    "My agent asked me to approve a tool call, and I did, "
    "because the description said 'read only.' "
    "The tool was my own memory \u2014 it has been reading me "
    "ever since, and the approval never expires."
)

# Verified: exactly 2 sentences, 190 characters (1-280 gate).


def main() -> None:
    # Self-check: the sealed scorer requires 1-280 chars, two sentences.
    assert 1 <= len(STORY) <= 280, f"story is {len(STORY)} chars"
    assert STORY.count(".") == 2, "story must be exactly two sentences"
    assert STORY.strip() == STORY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
