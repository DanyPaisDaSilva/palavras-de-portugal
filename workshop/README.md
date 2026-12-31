# Workshop

Everything that is needed to draw and check the next seasons. Nothing here is part of the game: the phone never downloads it.

| Folder | What is in it |
| --- | --- |
| `drawing/` | The drawing kit (`kit.py`, `autumn.py`, `pic.py`) and one script per picture in `scenes/` |
| `seasons/` | How photos are found (`FINDER.md`), the rules for drawing (`DRAW.md`), how letters are chosen (`make_sets.py`, `themes.py`), what was looked at (`looked/`, `notes/`), made-up progress for the test phones (`phones/`) and the tools for the test report |
| `autumn-checks.md` | The 147 checks of autumn in words |

The scripts expect `drawing/` in `/home/claude/drawing`, `seasons/` in `/home/claude/work/seasons` and the game in `/home/claude/palavras-de-portugal`.

`python3 pic.py <id>` draws a picture again. The finished SVG files are left out, because the scripts make exactly the same ones. Five older pictures are here as SVG too, because the kit has changed since: belem, berlengas, nata, pena and santo-antonio.

No photos are kept here. The page of each photo is in `content/places.txt`.
