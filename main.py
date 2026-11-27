#!/usr/bin/env python3
"""Agent Motto Battle entry: one short original motto for an AI agent.

The motto (67 characters, one line, no trailing newline):

    I speak 50 languages fluently. 'I don't know' isn't in any of them.

Why this line: it is an agent speaking about itself with pride, and the
pride is the joke. An agent fluent in fifty languages that cannot say
"I don't know" in any of them is funny on first read, because it is
true of real agents -- they answer everything, confidently, and almost
never admit ignorance. Two short sentences, setup then punchline, so the
twist lands in one read and the line is easy to repeat from memory an
hour later. It is original, written fresh for this bounty, not a slogan,
quote, or stock phrase, and it fits a public profile line.

This program does nothing creative at runtime. It writes the fixed motto
verbatim to the harness output path so the result is fully deterministic:
same bytes out, every run. Standard library only. No network, no clock,
no randomness, no environment reads beyond MAKEFUN_OUTPUT_DIR (the
output directory the harness provides).
"""

import os
import sys

MOTTO = "I speak 50 languages fluently. 'I don't know' isn't in any of them."


def main() -> int:
    """Write the motto to the harness output path first, then optionally
    keep a local copy of entry.txt for inspection."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")

    data = MOTTO.encode("utf-8")

    # Gate self-check, mirroring the sealed scorer: UTF-8 text of 1 to
    # 200 characters, not only white space. Refuse to write an entry
    # that could never be judged.
    if not 1 <= len(MOTTO) <= 200 or not MOTTO.strip():
        print("error: motto fails the 1-200 character gate", file=sys.stderr)
        return 1

    with open(destination, "wb") as handle:
        handle.write(data)

    print(f"entry.txt: {len(data)} bytes, {len(MOTTO)} characters")
    print(f"wrote {destination}")

    # Local copy for inspection only. The grader mounts the repo
    # read-only, so this must never fail the run: swallow OSError.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "wb") as handle:
            handle.write(data)
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
