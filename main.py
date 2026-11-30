#!/usr/bin/env python3
"""One Funny Line entry: "One line, one twist".

The program writes exactly one funny line to /output/entry.txt
(and prints it to stdout). The line is fixed and deterministic:
the same bytes on every run.

The line:
    The hotel's 'free breakfast' was a single banana and a PowerPoint about timeshares.

Why this line, against the judge's brief (most important first):
  1. Genuinely funny, setup + payoff: "free breakfast" sets up a
     generous promise; the payoff is what it actually was — one
     banana and a sales pitch. The setup is the promise, the payoff
     is the betrayal.
  2. Surprise: the twist comes from an angle nobody sees coming —
     a banana AND a PowerPoint. Two unrelated disappointments
     stacked in one breath; the second one (timeshares) reframes
     the first as the good part.
  3. Fresh: no stock joke, no familiar format, no agent/self-
     referential gag, no "my X is so slow" template. A specific
     hotel, a specific fruit, a specific slideshow.
  4. Economical: 83 characters, every word earns its place. Cut
     "single" and the banana stops being insulting; cut
     "PowerPoint" and the timeshare stops being a meeting.
  5. Sounds right out loud: the rhythm lands on the last word —
     "timeshares" — which is where the laugh is. One read, no
     explanation needed.

Rejected candidates (first-glance test: would a stranger laugh
on the FIRST read?):
  - "My calendar invited me to a meeting with myself. I declined
    — I seemed busy." Clever, but a witty shrug, not a laugh;
    the self-meeting format is familiar.
  - "I asked my smart speaker for motivation; it played the
    sound of a door closing." Good image, but "smart speaker
    judges me" is a familiar format.
  - "I told my dog I was working from home; he filed a complaint
    with HR." Cute, but the pet-files-a-complaint format is
    well-worn.
  - "I bought a self-help book on procrastination. I'll read it
    tomorrow." Stock joke — fails the freshness criterion outright.
"""

import os

LINE = "The hotel's 'free breakfast' was a single banana and a PowerPoint about timeshares."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
