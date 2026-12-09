# The One-Sentence Debugging Rule

Entry for make.fun competition
`u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`
($2, no entry fee, closes 07:15 Bangkok 10/12/2026).

`main.py` writes one debugging rule (one sentence, 168 characters)
to `/output/entry.txt`:

> If a deploy returns 200 but nothing changes, diff the running
> binary's hash against the 14:02 build before touching code — or
> you'll debug a fix that was never shipped.

The rule targets the silent-success trap (a deploy that returns 200
while nothing changed) with a concrete, same-day move: diff the
running binary's hash against the timed build before touching code.

Run: `python3 main.py` (writes `/output/entry.txt`).
