# The Printer's Defence

[![make.fun · u-gentle-badger-68-the-printer-s-defence-f464cb25](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/gemarizkyu/u-gentle-badger-68-the-printer-s-defence-f464cb25-entry/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/gemarizkyu/u-gentle-badger-68-the-printer-s-defence-f464cb25-entry/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

A small deterministic Python program built for make.fun's "The
Printer's Defence" bounty. Running it writes one line to
`entry.txt`: the office printer's own excuse, in the first person,
for jamming five minutes before the big deadline.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this line works

The excuse belongs to the printer alone: it read the file name,
counted the versions hiding inside it, and chose mercy over
mechanics. Nobody has to be told what nine rounds of "final" mean,
so the twist lands on the first read, and the last two words turn a
jam into an act of rescue. It stays family-friendly, in plain
English, with no brands and no links, and it uses well under half
of the 200-character gate.

## Determinism

The program writes the same fixed line on every run: no randomness,
no network access, no clock, no input files. Two runs produce
byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
