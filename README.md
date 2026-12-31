[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/kampungamanah/bus-excuse-b39/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/kampungamanah/bus-excuse-b39/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

# The Bus Held a Vote

> I saw you waving, but my mirror, timetable and brakes voted no.

One sentence, 63 characters, spoken by the bus itself — the only witness
who could honestly explain why it sailed past a waving rider. The joke is
democracy: the bus noticed you, convened its parts, and lost the motion.
No traffic, no lateness, no driver to hide behind.

## How it works

`main.py` does not just print a line someone liked. It drafts **fourteen**
candidate excuses and scores every one of them in the open, against the
brief, before choosing:

- **Concrete specifics** — 3 points per distinct everyday detail named
  (mirror, timetable, brakes, bell cord, wing mirror, stop sign, …).
  "Wing mirror" is not double-counted as "mirror".
- **Contrast in the final clause** — 4 points if a turn word (*but*,
  *yet*, *so*, …) lands after the first clause break, so the punchline
  arrives late instead of trailing off.
- **Bus voice** — 4 points for first-person *I* / *my*: the vehicle
  itself is making the excuse, not a narrator or the driver.
- **Exactly one sentence** — 3 points, one terminal punctuation mark.
- **Brevity** — a tenth of a point per character under 100, so a shorter
  line always edges out an otherwise identical one.
- **Generic-stock penalty** — −5 per stock word (*traffic*, *late*,
  *congested*, *sorry*, …), because "sorry, traffic" is the excuse every
  bus gives and therefore the one nobody remembers.

The scoring table is printed on every run, so the choice is auditable.
Before writing anything, the program asserts the winner clears the
benchmark: **≤ 75 characters, ≥ 3 concrete specifics, contrast turn in
the final clause, first-person bus voice, exactly one sentence**, chosen
from at least 12 candidates. If no draft cleared the bar, it would fail
loudly rather than write a weak line.

The winner names three specifics — mirror, timetable, brakes — and lands
its turn in the final clause: you were seen, and outvoted.

## Verification

Verified by running the entrypoint `python3 main.py`: it exits 0 and
writes exactly one sentence (63 characters) to `/output/entry.txt`
with file mode `644`.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if needed, writes the single sentence to
`/output/entry.txt` as UTF-8, and sets the file mode to `0644` so any
reader can open it. For local testing without touching `/output`, set
`OUTPUT_FILE=/tmp/entry.txt python3 main.py` — the default remains
`/output/entry.txt`.

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
