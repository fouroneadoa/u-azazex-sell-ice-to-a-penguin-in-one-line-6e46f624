"""Sell Ice to a Penguin in One Line -- make.fun entry.

Writes a single one-line pitch (137 characters, one line) that sells
ice to a penguin, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
$OUT_DIR, then /output).

The line is built from named parts so the three beats stay visible:
the penguin's pebble courtship, the numbered glacier cube, then a
final clause that reframes the whole line -- the cube is the pebble
that the neighbours cannot steal.

Why this line won the coordinator's duel (scored against the judge
brief's five criteria in order, plus L1-L5 and L-TW2-06, 7 drafts,
both orders):
- 2 anchors: the proper name "Penny" and the count "number 47 of 50"
  (L2: specific number + proper name).
- 3 beats: pebble won her smile / numbered glacier cube wins the yes /
  theft-proof punch in the final clause (L1, L3).
- The punch reframes the ice itself (a proposal pebble that cannot be
  stolen -- real penguin behaviour: neighbours steal pebbles), not a
  borrowed authority joke (L-FC2: the food-combo post-mortem showed a
  generic "Dr. Patel asks who hurt me" punch loses to a punch that
  reframes the subject itself).
- Originality (judge criterion 4): no snow, cold or fish words at all
  -- the line sidesteps the three joke families the brief says a
  hundred other lines will reach for, and no visible field entry uses
  the pebble-proposal angle.
- First-read punch (L5): the theft joke lands without a second parse.
- Rejected drafts: heatwave ("Antarctica hit 18 degrees..." -- the
  temperature is a cold-joke cousin and the "fits in your beak" punch
  does not reframe); dealer arbitrage ("Buy this cube for two krill,
  sell it to the seals for ten..." -- funnier than the heatwave line
  but its "Buy this cube" opening collides with the field's strongest
  visible line, and krill-as-currency sits next to the fish jokes);
  scarcity ("Forty-nine penguins already own cubes 1 to 49..." --
  solid salesmanship but a standard numbered-edition trope, and the
  seal-exclusion punch is one beat weaker than the theft punch);
  v1 pebble ("propose on one knee before the floe melts" -- urgency,
  not a reframe; superseded by the theft punch).

Duel verdict: winner A3 (the submitted line) beat runner-up B (dealer
arbitrage) -- A3 wins on originality (pebble courtship is the only
angle in the field that uses real penguin behaviour) and on a final
clause that reframes the ice itself, while B's dealer trope is generic
and its opening collides with a field entry. D2 (scarcity + refused
seal) placed third; C (heatwave) last.
"""

import hashlib
import os
import sys

# --- Named parts of the line -------------------------------------------
# Beat 1 (the setup, named): the penguin's pebble won Penny's smile --
# real penguin courtship: a male offers a pebble, and neighbours steal
# pebbles. "Penny" is the proper name L2 demands (and a small-coin pun).
SETUP = "Your pebble won Penny's smile"

# Beat 2 (the product): a glacier cube, numbered 47 of 50 -- the count
# is the second anchor, and "number 47 of 50" makes the cube a limited
# edition, which is the reason to want THIS ice (judge criterion 3).
PRODUCT = "this glacier cube, number 47 of 50, wins the yes"

# Beat 3 (the punch, final clause): unlike your pebbles, the neighbours
# can't steal it -- the cube is the pebble upgrade that cannot be
# stolen, which reframes the whole line (L3) and gives the penguin a
# second reason to buy (L-FC2: the punch reframes the ice itself).
PUNCH = "and unlike your pebbles, the neighbours can't steal it"


def buildEntry():
    """Assemble the single pitch from its named parts."""
    return "{0}; {1} \u2014 {2}.".format(SETUP, PRODUCT, PUNCH)


# --- Gate checks (mirror the competition gate) -------------------------
MAX_CHARS = 199


def validateEntry(text):
    """Check the entry against the gate: UTF-8, 1-199 chars, 1 line,
    no trailing newline, not whitespace-only. Returns a list of
    failure messages (empty when the entry is valid)."""
    problems = []
    if not isinstance(text, str) or not text.strip():
        problems.append("entry is empty or whitespace-only")
        return problems
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not UTF-8 encodable")
    if len(text) < 1:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append("entry is {} chars, must be at most {}".format(
            len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    # Byte-economy guard: the entry deliberately carries exactly ONE
    # non-ASCII character -- the em dash U+2014 joining PRODUCT to
    # PUNCH -- so it is 137 chars / 139 bytes (136 ASCII + 3-byte dash).
    # Reject any further non-ASCII glyph: ties are broken on fewer
    # bytes, so every extra multi-byte character costs the tie-break.
    non_ascii = [ch for ch in text if ord(ch) > 127]
    if len(non_ascii) > 1:
        problems.append(
            "entry has {} non-ASCII chars, at most 1 allowed "
            "(the deliberate em dash)".format(len(non_ascii)))
    # Originality guard (judge criterion 4): the brief punishes the
    # snow, cold and fish jokes a hundred other lines will reach for.
    # Reject the line if any of those families slipped back in.
    for word in ("snow", "cold", "fish", "floe", "freeze", "frozen",
                 "chill", "winter"):
        if word in text.lower():
            problems.append(
                "entry uses a banned cliche word: " + word)
    return problems


def verify_written(path):
    """Re-read the written file and re-validate it. Returns the text."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")  # raises if the file is not UTF-8
    problems = validateEntry(text)
    if problems:
        raise ValueError("written entry failed validation: " +
                         "; ".join(problems))
    digest = hashlib.sha256(raw).hexdigest()
    print("verified {} ({} chars, {} bytes, sha256 {})".format(
        path, len(text), len(raw), digest))
    return text


def main():
    """Build the line, validate it, write it to entry.txt, then
    re-verify the written file."""
    entry = buildEntry()
    problems = validateEntry(entry)
    if problems:
        print("entry failed validation: " + "; ".join(problems),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or \
        os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)  # no trailing newline: exactly one line
    verify_written(out_path)
    print("wrote {} chars to {}".format(len(entry), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
