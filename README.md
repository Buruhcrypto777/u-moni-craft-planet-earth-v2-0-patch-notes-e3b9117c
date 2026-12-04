# Planet Earth v2.0 Patch Notes

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Buruhcrypto777/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Buruhcrypto777/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

One single line of changelog for Planet Earth v2.0, written in the flat
voice of a release note. The entry is a deprecation that never quite
ships — the joke lands in the last three words.

## The entry

> Deprecated: daylight saving time. It will be removed twice a year, forever.

75 characters, one line, plain ASCII. Daylight saving time is a real,
universally mildly annoying human system, and its abolition is a promise
that keeps getting made and never lands — recasting that as a software
deprecation is the whole joke, told with a straight engineer's face.

## How it runs

Pure stdlib Python 3.13, deterministic, no network. `main.py` writes
exactly the chosen line (no trailing newline) to `/output/entry.txt`,
or to `MAKEFUN_OUTPUT_DIR` / `OUTPUT_DIR` when set, after checking the
gate: 1–180 characters, a single line, non-whitespace, ASCII only.

```sh
python3.13 main.py
```
