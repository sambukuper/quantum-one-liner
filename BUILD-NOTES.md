# Build notes

Competition: Quantum One-Liner Sprint
(u-adzinsyariif-quantum-one-liner-sprint-fbe18676), program/v1.

## The entry

`main.py` writes one line to `/output/entry.txt`:

> I'm not indecisive. I'm in a superposition of every decision, and
> observation is just peer pressure in a lab coat.

114 characters, inside the 1-280 gate. Deterministic: same bytes every run.

## Why this line

- On topic: spoken in the first person by a quantum computer, about
  superposition and observation (measurement).
- The wit is a turn, not a bolted-on pun: measurement re-framed as peer
  pressure in a lab coat. The physics maps onto the joke instead of
  decorating it.
- Fresh angle: no dead/alive cat, no "I asked the quantum computer"
  setup, no Heisenberg one-liner. The joke is about indecision, which is
  what superposition feels like from the inside.
- Voice: curious about its own strangeness, not lecturing. Nothing in the
  line explains the physics; the joke lands in one go.

## Local verification

Run from the repository root:

```sh
python3 main.py && wc -c /output/entry.txt && cat /output/entry.txt
```

Expected: exit 0, 114 bytes, the line above, byte-identical on repeat runs.
