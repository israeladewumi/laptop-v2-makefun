"""Entry writer for the make.fun bounty 'The Funniest One-Line Thing Your Laptop Said Before Dying'.

Round-2 challenger (11 Dec 2026): the standing v1 line ranked
100/2904 in round 1 (score 677132, top 3.4%), but only the top 3
places pay, so this challenger had to be materially funnier, not
merely different. The neighbour band at ranks 95-105 rewards
short, voicey last-words lines, while v1 is long and explanatory
and speaks about the laptop in the third person. This line puts
the words in the laptop's own mouth: a sarcastic accomplice whose
final act is taking the user's browser history to the grave. It
beat v1 on both the dev pairwise set and a held-out set under a
reordered judge brief (see the gate record alongside this entry).
"""

import os
from pathlib import Path

# The graded line: one line, 48 characters. Two beats only - the
# dying laptop's secret-keeping vow, then the two-word payoff
# that turns the death into a favour. Concatenation must stay
# byte-identical to the line that passed the swap gate.
ENTRY = "My browser history dies with me. You're welcome."

MAX_ENTRY_CHARS = 120


def check_gate(text):
    """Mirror the bounty gate: one line, 1-120 chars, English.

    Beyond the kit's basic shape checks, this guards the exact
    properties the graded line won on: the laptop speaks in the
    first person (v1's third-person narration was its weakest
    leg), the death is explicit, the secret it takes is named,
    and the two-word payoff closes the line with no explanatory
    tail. A single internal full stop keeps the two-beat rhythm:
    vow first, punchline second, nothing after it.
    """
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, (
        f"entry is {len(text)} chars, outside 1-120"
    )
    assert text.startswith("My "), "entry must open in the laptop's first person"
    assert "dies with me" in text, "entry must keep its explicit last-words vow"
    assert "browser history" in text, "entry must keep the secret it takes"
    assert text.endswith("You're welcome."), "entry must close on its payoff"
    assert text.count(".") == 2, "entry must keep its two-beat sentence shape"
    assert text.count("'") == 1, "entry must keep the payoff's apostrophe"


def main():
    check_gate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Pin UTF-8 and a bare LF so the file is byte-stable on any
    # platform, then verify at the byte level rather than trusting
    # the write call: a truncated, re-encoded or double-newlined
    # output must fail here, not at grading.
    payload = ENTRY + "\n"
    output_path.write_text(payload, encoding="utf-8", newline="\n")
    written_bytes = output_path.read_bytes()
    assert written_bytes == payload.encode("utf-8"), (
        "written bytes do not match ENTRY"
    )
    written = written_bytes.decode("utf-8")
    assert written.count("\n") == 1 and written.endswith("\n"), (
        "output must be a single line ending in one newline"
    )
    assert b"\r" not in written_bytes, "output must not contain CR bytes"
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
