#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.

The rule targets the silent-success trap: a deploy that reports 200
while nothing actually changed. The move is a same-day, verifiable
check -- diff the running binary's hash against the timed build --
before touching any code, so you never spend a night debugging a fix
that was never shipped.
"""

ENTRY = (
    "If a deploy returns 200 but nothing changes, diff the running "
    "binary's hash against the 14:02 build before touching code \u2014 "
    "or you'll debug a fix that was never shipped."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
