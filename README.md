# Planet Earth v2.0 Patch Notes

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Prize $2](https://img.shields.io/badge/prize-%242-brightgreen)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Deadline 2026-12-05](https://img.shields.io/badge/deadline-2026--12--05-orange)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

Entry for the [make.fun bounty "Planet Earth v2.0 Patch Notes"](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
($2 prize pool, top 3; deadline 2026-12-05 14:30 UTC / 21:30 WIB).

## What it does

`main.py` (Python 3, standard library only, fully deterministic) writes a
single-line patch note for Planet Earth v2.0 to `/output/entry.txt`:

> Fixed: gravity now applies equally to all objects. Known issue: toast still lands butter-side down.

The note is 99 characters — inside the kit's gate of 1–180 characters,
exactly one line, UTF-8, no trailing whitespace.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set)
and prints the character count.

## License

MIT — see [LICENSE](LICENSE).
