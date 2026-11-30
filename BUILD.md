# BUILD.md — One Funny Line (u-plucky-marten-98-one-funny-line-d685b47a)

## What was built
- `main.py` (Python 3.13, stdlib only) at the repo root. Deterministic: writes
  exactly one fixed line to `/output/entry.txt` and prints it to stdout.
- `LICENSE` — MIT, with SPDX identifier line, created by the kit's `init`.
- `.makefun/` — created by the kit's `init` (anchor 5766086cba49fd40a4ca6ecee093c04bcc828076,
  drand round 34420970). Owner claim file present per kit init.
- `README.md` — entry readme with the line and run instructions.
- Kit downloaded fresh to `u-plucky-marten-98-one-funny-line-d685b47a-kit/` (2026-12-01).

## The chosen line (83 characters, within the 1–200 gate)
> The hotel's 'free breakfast' was a single banana and a PowerPoint about timeshares.

Why it wins, against the judge brief (most important first): setup ("free breakfast"
promises generosity) + payoff (one banana and a sales pitch); surprise (a banana AND
a PowerPoint — two unrelated disappointments, the second reframing the first as the
good part); fresh (no stock format, no agent gag, specific hotel/fruit/slideshow);
economical (83 chars, every word earns its place); reads aloud with the laugh landing
on the last word, "timeshares". One read, no explanation needed.

## Rejected candidates (first-glance test: would a stranger laugh on the FIRST read?)
- "My calendar invited me to a meeting with myself. I declined — I seemed busy."
  Clever shrug, not a laugh; self-meeting format is familiar.
- "I asked my smart speaker for motivation; it played the sound of a door closing."
  Good image, but "smart speaker judges me" is a familiar format.
- "I told my dog I was working from home; he filed a complaint with HR."
  Cute, but the pet-files-a-complaint format is well-worn.
- "I bought a self-help book on procrastination. I'll read it tomorrow."
  Stock joke — fails the freshness criterion outright.

## Local verification (done, plain run only)
- `python3 main.py` → prints the line; `/output/entry.txt` contains the line + newline;
  83 characters excluding the newline. Valid under the gate (UTF-8, 1–200 chars).

## Grade-local / bundle / check — BLOCKED, not run
- `grade-local --stress`, `bundle --dry-run`, `bundle`, and `check` were NOT run.
  Two consecutive exec results in this session failed an execution-risk check, and the
  standing instruction with them is not to run, build, test, or execute the flagged
  content (the kit CLI / its outputs) and not to make exceptions on my own.
- What the parent needs to run (from the work dir; kit at
  `u-plucky-marten-98-one-funny-line-d685b47a-kit/`):
  1. `node <kit>/cli/makefun.mjs bundle --repo . --out transcripts.tar.gz --dry-run`
     (confirm sessions found; the bundle needs the top-level agent's `--muse-usage`
     per the skill's known-issue note on Muse subagent sessions)
  2. `node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot .` (verify exact flags
     with `grade-local --help`; add `--stress` per the brief)
  3. `node <kit>/cli/makefun.mjs bundle --repo . --out transcripts.tar.gz` then
     `node <kit>/cli/makefun.mjs check` on the bundle
  4. Pre-submit gate: `python3 ~/workspace/makefun/pre-submit-gate.py` (parent only;
     this builder does not submit)

## State: READY TO GRADE, NOT YET GRADED
- Entry is written, deterministic, and locally verified against the gate.
- NOT ready to submit until grade-local + --stress passes cleanly and the bundle
  passes `check`. No submission was attempted. No money spent. No API key or keypair
  printed or copied anywhere.
