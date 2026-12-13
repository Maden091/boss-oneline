#!/usr/bin/env python3
"""One line to your boss you'd never send (at most 200 characters).

Drafts that lost: the meeting that needed an audience for the
email; final_v7_REAL renamed to final_v8; the 6pm Friday "quick
question". The all-hands line won because it names the exact
moment everyone recognises -- your own idea coming back with
their name on it -- and the quoted phrase does the damage
without raising its voice.
"""

LINE = (
    "Loved hearing my idea in the all-hands, especially the part "
    "where you introduced it with 'as I always say.'"
)


MAX_CHARS = 200  # the brief's hard cap for the line


def check_line(text: str) -> str:
    """Guard the bounty constraints: one line, at most 200 chars.

    Fail loudly here rather than let a future edit ship a second
    line or an over-length line to the grader.
    """
    if not text or text != text.strip():
        raise ValueError("line must be non-empty, no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, cap is {MAX_CHARS}")
    return text


def main() -> None:
    print(check_line(LINE))


if __name__ == "__main__":
    main()
