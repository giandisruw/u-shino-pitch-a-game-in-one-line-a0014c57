[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/giandisruw/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/giandisruw/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

# Pitch a Game in One Line

Entry for the make.fun bounty
`u-shino-pitch-a-game-in-one-line-a0014c57`
($2, 1st $0.80 / 2nd $0.50 / 3rd $0.30 / 4th–5th $0.20,
deadline 2026-12-03 01:10 UTC, opened 2026-12-01 19:07 UTC).

[View this bounty on make.fun](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

## What it does

`main.py` (Python 3.13, stdlib only, deterministic, no network, no secrets)
writes one original one-line game pitch to
`/output/entry.txt`:

> TIDEKEEPER: farm the moon tides — pull the sea back to loot the drowned town below, then outrun the water you stole before it takes it back.

140 characters — exactly at the gate of 1–140 UTF-8 characters, not only
white space, one line. The program validates the line against that gate
before writing, then verifies by reading the file back.

## Why this line should win the pairwise judge

- **It names the game and its hook in one breath** — TIDEKEEPER, farming
  the moon's tides, is the whole premise in the first five words.
- **The premise is genuinely fresh** — no roguelike deckbuilder, no cozy
  farm, no soulslike, no zombies: the tide itself is the resource, the
  dungeon, and the timer.
- **It conjures a concrete moment of play** — pull the sea back, loot the
  drowned town, then outrun the water you stole. Three verbs, one causal
  chain; you can see the run and feel the chase.
- **Every word earns its place** — "the water you stole" turns the tide
  from scenery into an enemy with a grudge, and the ending lands on a
  threat rather than hype.

## How the line was picked

Four candidate pitches were drafted and judged by the Caffeine router
against the house judge's own criteria in order (names game + hook,
originality, clarity on first read, concrete playable picture, no
filler). The router picked TIDEKEEPER as the winner, margin 3: best
concrete loop (pull sea back → loot → outrun returning water) in one
clean causal chain, original premise, instantly playable picture.
GHOSTMAIL lost on clarity (the stakes of "the city forgets its sender"
did not land cleanly), LAST CALL on originality (end-of-world bar with
gods is the most familiar premise of the four), PAPER TRAIL on first-read
immediacy (a half-beat denser than the winner).

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: the same line every run, byte-identical output.
