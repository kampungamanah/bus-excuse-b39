#!/usr/bin/env python3
"""One-sentence excuse, spoken by the bus itself.

The program drafts fourteen candidate lines, scores every one of them
against the brief in the open (so the choice is auditable, not a vibe),
asserts the winner clears the benchmark, and writes exactly that one
sentence to /output/entry.txt.

Benchmark the winner must meet:
  * at most 75 characters
  * at least 3 concrete everyday specifics (mirror, timetable, brakes...)
  * a contrast / punchline turn in the final clause
  * first-person bus voice ("I" / "my ...")
  * exactly one sentence

Why bus voice matters: the brief asks why the bus drove past, and the
funniest honest witness is the bus itself. Scoring therefore rewards
first-person "I" / "my" lines and penalises generic stock excuses
(traffic, lateness), so a narrator's apology cannot outscore the
vehicle confessing in its own voice. Candidate scoring is printed in
full on every run, making the winning line reproducible and auditable.
"""

import os
import re
import stat

# ---------------------------------------------------------------- candidates
# Fourteen original drafts. Deliberately mixed: some generic, some voiceless,
# some overlong, so the scoring below has something real to reject.
CANDIDATES = [
    # The democratic-bus line: mirror + timetable + brakes all vote.
    "I saw you waving, but my mirror, timetable and brakes voted no.",
    "Sorry, traffic was terrible and I was already running late today.",
    "The bus could not stop because the road ahead was very congested.",
    "I meant to brake, but my driver's phone buzzed at your stop sign.",
    "My bell cord tingled, yet my warm engine whispered, keep rolling.",
    "I waved back with my wing mirror, which legally counts as stopping.",
    "You waved so nicely that my doors got shy and refused to open up.",
    "My timetable is a jealous spouse; it saw your wave and sped me up.",
    "I would have stopped, but seat three was telling a story about soup.",
    "Blame my diesel heart: it only brakes for passengers holding chips.",
    "I saw your hand, but my route number promised the depot a curfew.",
    "My brakes filed a complaint about your stop being uphill, sorry.",
    "I honked in my heart, but my indicator had already chosen the lane.",
    "Your wave reached my mirror, yet my timetable turned it into a rumour.",
]

# ------------------------------------------------------------- scoring rules
# Concrete everyday specifics: physical bus parts and daily-service objects.
# A candidate earns one point per distinct specific it actually names.
SPECIFICS = [
    "mirror", "timetable", "brakes", "brake", "bell cord", "engine",
    "doors", "driver's phone", "phone", "stop sign", "seat", "diesel",
    "route number", "indicator", "depot", "wing mirror", "curfew",
]

# Contrast / turn markers. The punchline must arrive in the final clause,
# i.e. in the tail of the line after its first comma, semicolon or dash.
CONTRAST_MARKERS = ["but", "yet", "so", "though", "still", "only", "which"]

# Stock excuses the brief ranks last: generic traffic / lateness apologising.
GENERIC_STOCK = ["traffic", "late", "congested", "sorry", "delay", "roadworks"]


def count_specifics(text):
    """Distinct concrete specifics named in the line (longest match wins,
    so 'wing mirror' is not double-counted as 'mirror' too)."""
    lowered = text.lower()
    found = []
    for term in sorted(SPECIFICS, key=len, reverse=True):
        if term in lowered and not any(term in kept for kept in found):
            found.append(term)
    return found


def has_contrast_final_clause(text):
    """True if a contrast marker appears after the first clause break."""
    parts = re.split(r"[,;—-]", text, maxsplit=1)
    tail = parts[1].lower() if len(parts) > 1 else ""
    return any(re.search(rf"\b{marker}\b", tail) for marker in CONTRAST_MARKERS)


def has_bus_voice(text):
    """First-person bus: the vehicle itself says I / my."""
    return bool(re.search(r"\b(I|my)\b", text))


def is_one_sentence(text):
    """Exactly one terminal punctuation mark, at the very end."""
    return text[-1:] in ".!?" and len(re.findall(r"[.!?]", text)) == 1


def score(text):
    """Auditable score breakdown for one candidate."""
    specifics = count_specifics(text)
    breakdown = {
        "specifics": specifics,
        "specifics_pts": 3 * len(specifics),
        "contrast_pts": 4 if has_contrast_final_clause(text) else 0,
        "bus_voice_pts": 4 if has_bus_voice(text) else 0,
        "one_sentence_pts": 3 if is_one_sentence(text) else 0,
        # Brevity: a tenth of a point per character under 100, so a
        # shorter line always edges out an otherwise identical one.
        "brevity_pts": max(0, 100 - len(text)) / 10,
        "generic_penalty": -5 * sum(
            1 for word in GENERIC_STOCK if word in text.lower()
        ),
    }
    breakdown["total"] = sum(
        value for key, value in breakdown.items() if key.endswith(("_pts", "_penalty"))
    )
    return breakdown


def main():
    scored = [(score(line), line) for line in CANDIDATES]
    for breakdown, line in scored:
        print(f"{breakdown['total']:>5.1f}  ({len(line):>3} ch, "
              f"specifics={breakdown['specifics']})  {line}")

    best_score, winner = max(scored, key=lambda pair: pair[0]["total"])
    print(f"\nWinner ({best_score['total']} pts, {len(winner)} chars, "
          f"{len(best_score['specifics'])} specifics): {winner}")

    # Benchmark gate: refuse to write anything that misses it.
    assert len(CANDIDATES) >= 12, "need at least 12 drafted candidates"
    assert 1 <= len(winner) <= 75, "winner must be 1-75 characters"
    assert len(best_score["specifics"]) >= 3, "winner needs >=3 specifics"
    assert has_contrast_final_clause(winner), "punchline must turn late"
    assert has_bus_voice(winner), "the bus itself must be speaking"
    assert is_one_sentence(winner), "exactly one sentence"

    # Default is the grader path; OUTPUT_FILE exists only for local testing.
    output_path = os.environ.get("OUTPUT_FILE", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(winner + "\n")
    # The grader reads as another user: never leave the file owner-only.
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"Wrote {output_path} (mode 0644)")


if __name__ == "__main__":
    main()
