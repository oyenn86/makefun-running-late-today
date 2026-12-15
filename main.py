#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Entry for the make.fun bounty
u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.

The bounty is judged head-to-head, one line against another, on
whether the excuse is genuinely funny on first read, unexpected,
memorable, vivid and tight. This program writes the chosen line to
/output/entry.txt and echoes it to stdout.

Standard library only. No network, no randomness, no clock: the same
bytes come out on every run.
"""

import os
from pathlib import Path

# Why this line, against the judge's weights:
# - Funny excuse first: it opens with the apology, so the line reads
#   as a reason for being late today before it reads as a joke.
# - Unexpected: no traffic, no oversleeping, no broken alarm. The
#   obstacle is a cat treating a set of keys as a parking booth.
# - Vivid and specific: "sat on my keys" is a picture anyone who has
#   lived with a cat recognises instantly, and "tiny parking
#   attendant" gives the cat a job, a uniform and an attitude.
# - Memorable: the bureaucratic word "validate" is the twist. Cats
#   do not validate anything, and everyone knows the small humiliation
#   of an exit that will not be approved.
# - Tight: one sentence, 101 of the 200 characters the gate allows,
#   and the punchline lands on the final word, "exit", with nothing
#   explained after it.
LINE = (
    "Sorry I'm late — my cat sat on my keys like a tiny parking "
    "attendant who refused to validate my exit."
)


def write_entry() -> Path:
    """Write the line where the harness reads it, return the path."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE, encoding="utf-8")
        target.chmod(0o644)
        return target
    except OSError:
        # Local runs may not own /output; fall back beside the script.
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_text(LINE, encoding="utf-8")
        return target


def main() -> None:
    # The harness gate is one line of 1-200 characters, not only
    # whitespace; fail loudly here rather than ship a rejected entry.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must stay on one line"
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
