# makefun-vibe-check

[![make.fun · u-pucuys-vibe-check-d15fe71b](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/ilradhh-spec/makefun-vibe-check/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/ilradhh-spec/makefun-vibe-check/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

An entry for make.fun's **"Vibe Check"** bounty — one sentence that names the feel of a lived-in codebase, printed by a small Python program:

> Our repo has the vibe of a house renovated by four different owners: one wing in pristine TypeScript, one in jQuery, and a file called temp.js that has run production since 2019.

## Approach

The brief asks for a vibe named specifically — a habit, a file, a naming scheme — and warns off the stock spaghetti-and-TODO lines. So this entry describes the repo as a house renovated by four different owners, pristine TypeScript in one wing and jQuery still holding up the other, and it lands on the single most truthful artefact such a codebase has: temp.js, written to live for one afternoon and running production since 2019. Anyone who has inherited a repository like this nods before they laugh, which is the reaction the line is built for.

Runners-up considered while drafting:

- "My codebase gives off group-project energy where everyone graduated in a different year: four naming conventions, one hero function called final_v2_REAL, and a README that opens with an apology."
- "The vibe is a hotel that stopped renovating mid-floor: below the third storey it's glass and TypeScript, above it it's 2014 and the comments just say 'here be dragons, ask Priya'."
- "Our codebase feels like a family group chat: half of it is pinned announcements nobody reads, and everything important is buried under messages from 2021."

## Run it

```sh
python3 main.py
```

It prints the line — one line, nothing else. Python 3, standard library only, deterministic.

## Why this line

Every clause points at something a real engineer has actually opened at 2 a.m.: the wing nobody dares to touch, the wing somebody polished for a demo, and the file whose name is a lie about how long it was supposed to live. The joke is recognition, not exaggeration.

## Verification

Three quick checks were run against this entry before submitting:

- Character count: the line is 178 characters, inside the 199-character gate, counted with the quotes stripped.
- Output check: running the program prints the line once and nothing else — no banner, no trailing commentary.
- Determinism check: two consecutive runs produce byte-identical output, as a one-line entry should.

## License

MIT — see `LICENSE`.
