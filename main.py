#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Bounty: u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b

The program writes one sentence to /output/entry.txt: a funny error
message about an everyday human problem, with a realistic error code.

The joke: you have searched everywhere for your keys, checked the same
jacket twice, and sworn the pocket was empty — and the keys were in that
very pocket all along. The error code KEY-404 is deadpan and real (404
is the classic "not found"), and the punchline lands on the last words:
the pocket you swore was empty. Anyone who has ever lost their keys
recognises the scene instantly, and the humour pokes at the situation,
not at any person.

Deterministic: the same bytes on every run. Stdlib only, no network,
no environment secrets, no input data. An optional argv[1] overrides
the output path for local testing only; the harness runs it with no
arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "Error KEY-404: Keys not found \u2014 they are in the jacket you checked twice, in the pocket you swore was empty."


def main():
    # Gate the sealed scorer enforces: /output/entry.txt must be UTF-8
    # text of 1 to 180 characters, not only whitespace. The entry is one
    # sentence of at most 25 words. Fail loudly instead of shipping an
    # invalid entry. The file holds the line plus one trailing newline.
    assert 1 <= len(LINE) <= 179, "entry line outside 1-179 chars"
    assert len(LINE.split()) <= 25, "entry line over 25 words"
    assert LINE.strip(), "entry line must not be blank"
    assert LINE == LINE.strip(), "entry line must not carry surrounding whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 180, "entry.txt outside 1-180 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
