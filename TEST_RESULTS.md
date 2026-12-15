# Test results

Entry line:

Status update, day 3: the one-character quick fix is live after a full rewrite. The character was a minus sign, and we now owe customers $4 million.

- Characters: 148 (gate 1-280, pass)
- Words: 27
- Lines: 1

## Local test

Ran `python3 -P -s main.py /tmp/quick-fix2-test` (argument dir +
`/entry.txt`; with no argument it writes `/output/entry.txt`). Exit code 0.
Verified `/tmp/quick-fix2-test/entry.txt`: 149 bytes (148 characters plus a
trailing newline), decodes as UTF-8, exactly one line, character count
inside the 1-280 gate. `main.py` also asserts the length and single-line
rules before writing, and uses only the standard library.

## Selection summary

24 candidates drafted across duplicate-app symmetry, metric spin,
button-loop, self-own callback, numbers, CI, microservices, and
shipped-typo angles, scored in judge order (subject, laugh, voice, gap,
freshness) in CANDIDATES.md. The winner is the only candidate whose
punchline is a concrete financial cost, and it shares no concept or
sentence shape with entry 1 (bug surviving with seniority).
