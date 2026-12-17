#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Candidates considered (different premises, screened for a final reversal,
a specific mechanism/number, and deadpan brevity):
1. Finale/cliffhanger: after 4,000 hours of movie nights, the router
   learned suspense and becomes the cliffhanger.
2. Spoiler/power: after 1,800 movie nights, it dies before the killer
   is revealed because spoilers are its only power.
3. Unplug loop: being unplugged to be fixed taught it to break first
   for a 30-second vacation.
4. Attention: after nine years of thanks going to the TV and couch,
   it dies so everyone finally looks at it.
5. Rewatch breath: it holds its breath through the 47th rewatch and
   exhales at the finale.
6. Unpaid break: it resigns for exactly 90 seconds at midnight, the
   only time nobody asks it to carry the whole house.
7. Guest passwords: it reboots to forget 312 guest passwords from
   people who never brought snacks.
8. Microwave grudge: six years blinking behind the TV while the
   microwave gets called the reliable one.

Head-to-head, the two strongest were 1 and 2. Candidate 1 has a clean
cliffhanger reversal, but candidate 2 is more specific and absurd:
the worst moment is precise, the grudge comes from movie nights, and
the last word reverses "power" from electricity into control.
The final line keeps that reversal as the very last beat and drops
every word that does not sharpen it.
"""

import os

LINE = (
    "After 1,800 movie nights, I die right before the killer is "
    "revealed — spoilers are the only power I have left."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
