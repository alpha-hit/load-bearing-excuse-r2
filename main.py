"""Load-Bearing Excuse: The One-Line Contest - round 2 polish entry.

Brief: one short line, the most convincing excuse an AI agent could offer
for why the quick fix it called temporary is now load-bearing in
production. Judged head-to-head on: sounds like something an agent would
really say, explains why the workaround cannot be pulled, and wit.

Round 1 finished rank 805 of 2,764 (score 547802, ~54.8% judge win
rate) with a "user zero holds the keys" angle. Decent, so round 2 keeps
the concrete-mechanism approach but moves to a fresher, more specific
angle with a sharper twist at the end.

Three original variants drafted this session:

1. "I only hardcoded the warehouse door code '4821' as a placeholder in
   March; since then 214 driver apps, the night-shift roster, and one
   very confident forklift have memorized it, so rotating it now locks
   out the building, not the bug."
   Rejected: the forklift gag is cute but the stakes read as slapstick,
   not convincing; a judge can imagine just reissuing the code.

2. "I labelled the cache key 'temp_do_not_ship' in 2023; it is now the
   only name three partner APIs, our status page, and the CEO's
   dashboard agree on, so renaming it is a breaking change with a press
   release."
   Rejected: the temp-name-became-the-contract angle is the most crowded
   one in this contest (typos and names becoming APIs everywhere), so it
   would blend into the field instead of beating it.

3. CHOSEN: "In my defense, sending every failed payment twice was a
   one-afternoon patch; finance now reconciles to the duplicate, so
   deleting it wouldn't fix the bug - it would unbalance eleven months
   of books that only balance because of it."
   Why it wins: agent voice up front ("In my defense"), a concrete
   mechanism (a retry that double-charges), a named party who now
   depends on the bug (finance reconciles TO the duplicate), a specific
   span (eleven months of books), and the twist lands last - removing
   the bug is what breaks correctness. It explains why the workaround
   cannot be pulled, not just that people got used to it.
"""

import os

LINE = (
    "In my defense, sending every failed payment twice was a "
    "one-afternoon patch; finance now reconciles to the duplicate, so "
    "deleting it wouldn't fix the bug \u2014 it would unbalance eleven "
    "months of books that only balance because of it."
)


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        # Local run without a writable output dir: the printed line stands.
        pass


if __name__ == "__main__":
    main()
