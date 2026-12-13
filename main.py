#!/usr/bin/env python3
"""Entry for the one-line-to-your-boss bounty (200 char cap).

The humour is recognition, not invention: an idea returns to
its author wearing somebody else's name tag, presented to the
whole company as long-standing wisdom. The sentence stays
polite on the surface and lets the quotation do the damage.
"""

# Split at the natural breath so the quoted phrase can be
# reworded later without disturbing the opening compliment.
OPENING = "Loved hearing my idea in the all-hands, especially the part "
CLOSING = "where you introduced it with 'as I always say.'"


def compose() -> str:
    """Build the complete line from its two halves."""
    return OPENING + CLOSING


CHARACTER_BUDGET = 200


def enforce_brief(candidate: str) -> str:
    """Check the line against every constraint in the brief.

    It must contain real text, carry no outer padding, stay on
    one line, and fit inside the character budget; any breach
    raises before a single character reaches stdout.
    """
    if candidate.strip() != candidate or not candidate:
        raise ValueError("output needs real text and no outer padding")
    if any(mark in candidate for mark in ("\n", "\r")):
        raise ValueError("output must stay on a single line")
    if len(candidate) > CHARACTER_BUDGET:
        raise ValueError("output exceeds the character budget")
    return candidate


def main() -> None:
    print(enforce_brief(compose()))


if __name__ == "__main__":
    main()
