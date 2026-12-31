# Palavras de Portugal

A calm word and jigsaw game in European Portuguese. It travels through Portugal's 18 districts, Madeira and the Açores, once in every season. Plain HTML, CSS and JavaScript: no accounts, no outside services.

## The seasons

| | Summer | Autumn | Winter | Spring |
| --- | --- | --- | --- | --- |
| Levels in each district | 6 | 7 | 8 | 9 |
| Levels in all | 120 | 140 | not made yet | not made yet |
| Picture | 6 by 6 tiles | 7 by 7 | 7 by 7 | 8 by 8 |
| Most letters on the plate | 7 | 8 | 8 | 9 |
| Feathers for one hint | 5 | 6 | 7 | 8 |
| Colours | yellow, dark blue | orange, brown | | |

- A season opens when every level of the season before it is finished. The next one shows a lock, the others say *Em breve*.
- Every puzzle starts with 2 hints. The first hint for a word shows 2 letters, each later one a single letter, until 2 letters are still hidden. Every 2 letters of a bonus word are one feather for the rooster, and a full tail is a new hint. Hints and feathers belong to one level: the next one starts with 2 hints and a grey tail, and so does starting again.
- The pieces are grey until they click into the picture.
- `content/seasons.json` holds the number of levels, the size of the picture, the feathers and the order of the districts. `TABLE` in `tools/words.py` holds how hard each level is.

## The home screen

The game opens on the home screen: the rooster in the clothes of the season, one big button that leads to where the player was, and a card for each season. A card leads to the map of that season, a district on the map to its pictures. New pictures in a season that was already finished get a red exclamation mark on the card, the map and the district, until they are played.

## Put it online with GitHub Pages

1. On github.com, create a new **public** repository, for example `palavras-de-portugal`. A free account needs a public one.
2. Upload everything in this folder, so that `index.html` sits at the top level of the repository. GitHub takes at most 100 files at a time in the browser: first upload everything except `pictures`, then add the `pictures` folder in two goes (**Add file > Upload files**, inside a folder called `pictures`). GitHub Desktop does it all in one go.
3. Open **Settings > Pages**. Under "Build and deployment", choose **Deploy from a branch**, then `main` and `/ (root)`, and save.
4. After a minute or two the game is at `https://YOUR-NAME.github.io/palavras-de-portugal/`.

Anyone with that address can open the game. The page asks search engines not to list it. Don't put private photos or names in the repository.

## Put it on the iPhone

1. Open the address in **Safari**.
2. Tap Share, then **Adicionar ao ecrã principal**.
3. Open the game from the new icon while still online, on Wi-Fi: the first time it downloads everything, about 23 MB, and shows how far it is. When the home screen appears, it is ready to play without internet.
4. Turn on flight mode once and open it again, to be sure.

Always play from the icon: progress made in Safari may not move over to it. Progress is kept only on that phone, and deleting the icon deletes it.

**Save a copy of the progress:** open the map of a season, hold the name of the season at the top for 3 seconds and choose **Guardar cópia**. **Repor cópia** brings it back, also on another phone.

If there is no sound, check the silent switch on the side of the phone.

## The two branches

- `staging`: every change goes here first and is tested here. Nothing on it reaches players.
- `main`: production, the version people play. GitHub Pages puts online whatever is on it, within a few minutes.

To release: run `tools/check-all.py` on `staging`, then move `main` up to it. Never commit to `main` directly, so that both always share one history.

```
git switch staging && python3 tools/build.py --check
git switch main && git merge --ff-only staging && git push origin main
```

To go back to an earlier version, undo the change on `staging` (`git revert`), build, test and release again.

## Change something

- **Correct a meaning:** add a line such as `macio: suave ao toque` to `content/corrections.txt`, then run `python3 tools/build.py`. Upload the changed files.
- **Add an autumn level** (the other seasons work the same way):
  1. Choose a place and find a page with a good photo of it. Note in `content/places.txt` the page, what makes the place recognisable, the page that confirms the fact, and what changes there in winter and in spring. The photo itself never goes into the repository.
  2. Draw your own square picture of 900 by 900 pixels and save it as `pictures/NAME-outono.webp`. `python3 tools/check-picture.py pictures/NAME-outono.webp 7` says whether every tile can be recognised, also in black and white.
  3. Run `python3 tools/new-level.py outono guarda 4 castanha muralha`: the season, the district, the level's place in the district, and a few words that suit it. It proposes two sets of letters that are hard enough for that place, but not too hard.
  4. Put the result into `content/levels.json` with an `id` that no level ever had, `season`, `district`, `place`, a short `name`, a `title`, a `fact` and the `picture`. If it takes the place of an older level, add `"replaces"` with the old `id`: players then see an exclamation mark there, and the old `id` is never used again.
  5. Run `python3 tools/build.py`. It says which words still need a meaning; add those to `content/corrections.txt`.
- **Try it on a computer:** `python3 -m http.server` in this folder, then open `http://localhost:8000`.
- **Run the tests** (they need Python with Playwright and Pillow, and Chrome): `python3 tools/check-all.py results/` runs everything and prints one line for each check. It takes about 2 hours, because it also plays all 260 levels twice. In parts: `python3 tools/check-seasons.py N` checks one group (the letters are in the file), `python3 tools/play-test.py` every button, saving and updates, `python3 tools/play-all.py guarda outono` plays one district.

`tools/build.py` needs only Python 3. It writes `levels.js`, `meanings.js` and `sw.js`, so don't change those by hand. It stops when a level is too hard, a word has no meaning, a line is too long or a picture is missing.

Every time the game opens, the loading screen looks for a new version. If there is one, it stays until everything is stored, and the new version starts at once. Without internet, or when the connection drops, the version on the phone opens. Phones only fetch the files that changed, and progress stays.

## What is in the folder

| File | What it does |
| --- | --- |
| `index.html`, `style.css`, `game.js` | The page, its look and the game |
| `levels.js`, `meanings.js`, `sw.js` | Made by `tools/build.py` |
| `map.js` | The map of Portugal, made by `tools/prepare-map.py` |
| `content/` | What the build uses: seasons, levels, meanings, corrections, the sources of the places (`places.txt`) and the two dictionaries. Phones never download it |
| `pictures/`, `icons/`, `manifest.webmanifest` | Original drawings and the Home Screen icon |
| `fonts/` | Baloo 2 |
| `tools/` | The build, the level maker, the picture check and the tests. `tools/phones/` has made-up progress for the tests, from no real phone |
| `workshop/` | The drawing kit, one script per picture and the notes, for drawing the next seasons. Phones never download it |

## Credits and licences

- **Meanings** (`meanings.js`, `content/meanings.tsv`, `content/verbs.tsv`, `content/wiktionary.json.gz`): adapted from [Wikcionário](https://pt.wiktionary.org), shortened and simplified, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Extracted by [kaikki.org](https://kaikki.org/ptwiktionary/) with wiktextract. A few rare words were checked in Cândido de Figueiredo's dictionary of 1913 ([Dicionário Aberto](https://dicionario-aberto.net)).
- **Accepted words** (`content/dictionary.tsv`): from the European Portuguese spelling dictionary by José João de Almeida, Rui Vilela and Alberto Simões, Universidade do Minho (GPL 2.0, LGPL 2.1 or MPL 1.1). How common each word is comes from [wordfreq](https://github.com/rspeer/wordfreq) (data CC BY-SA 4.0).
- **Map:** [Natural Earth](https://www.naturalearthdata.com), public domain.
- **Font:** Baloo 2, SIL Open Font License (`fonts/LICENSE.txt`).
