# Line of Battle

An unofficial fan rulebook for *Total War: ROME - The Board Game*, for phones, tablets and print.

It uses the cards, dice, map and pieces from the original box. Battles take five steps, the rules are organized by phase, and every page has diagrams. This is playtest version 1.

- `line-of-battle-rulebook.pdf` is the printable rulebook.
- `quick-reference.pdf` is the one-page table sheet. It is built from the quick reference section.
- `combat-test-sheet.pdf` is a four-page sheet for testing battles on their own.

## Working on it

The site is static and has no dependencies. `index.html` and the rulebook PDF are generated:

- `content/` holds the rules text
- `tools/data.py` and `tools/cards.py` hold faction, event and card data
- `tools/diagrams.py` holds the drawings

```
pip install weasyprint playwright
python3 tools/build.py --pdf
python3 test/smoke.py
```

## Credits

Game design by Simon Hall, published by CCC Games. Built on Rosetta v3.4, the community rules rewrite. Unplayed faction rules adapted from zolobolo on BoardGameGeek. Made by [Ivan](https://boardgamegeek.com/profile/slyfoxbgg) with Claude.

This project isn't affiliated with or endorsed by CCC Games, Creative Assembly or SEGA. You need the original game to play. The rules are written in our own words. `assets/img` holds cropped pictures of the cards, boards, map and pieces, used as rules examples and page art. `assets/video` holds the battle video, which shows the same cards. That artwork belongs to its owners, and no licence is granted for it. If you own the rights and want something changed, write to skirmishgames.app@gmail.com.

`python3 tools/images.py <scan folder> <component folder>` rebuilds those pictures from scans that aren't in this repository.

Contact: skirmishgames.app@gmail.com
