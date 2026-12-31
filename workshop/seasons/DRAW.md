# Drawing the pictures of one district (for the subagent that draws)
You draw the new puzzle pictures of ONE district of Palavras de Portugal, a calm word and jigsaw game for an older lady. Vila Real is finished and is your example: same style, same quality, same richness.

## Look first
1. /home/claude/work/seasons/lists/<district>.txt: your pictures. Ids ending in -outono are autumn pictures. Ids without -outono are new SUMMER pictures (7/8 months of sun, no autumn colours). "CHECK ONLY" and "GREEN" lines: see below.
2. /home/claude/work/seasons/notes/<district>.txt: for each picture the real photo, its details, the fact, what autumn changes.
3. The photos: /home/claude/work/seasons/photos/<id>.png (and -2). All together: `cd /home/claude/work/seasons && python3 cover.py <district>` writes /tmp/sheet-<district>.png. Look at each photo LARGE before you draw it.
4. The example pictures: /tmp/pics/mateus-outono.png, chaves-outono.png, vindima-outono.png, bisalhaes-outono.png, douro-outono.png, pedras-salgadas.png (summer), and their sources in /home/claude/drawing/scenes/<id>.py. Read at least mateus, vindima and douro.
5. The drawing kit: /home/claude/drawing/lib.py, kit.py (everything a scene can use) and autumn.py (autumn: skies, trees ft(), woods(), leaves litter() pile() blowing(), basket(), crate(), burr(), shroom(), pumpkin(), umbrella(), rain(), puddle(), smoke(), bonfire(), person(...,neck=,hat='wool'|'flat'|'cap'|'wide'|'straw'), back() = seen from behind, schist(), vrow(), group()+mirror() for reflections in water, robin(), hedgehog(), squirrel(), vee(), starlings()).
6. The old summer drawing of the same place, if there is one: /home/claude/drawing/scenes/<id without -outono>.py and pictures/<id without -outono>.jpg in /home/claude/palavras-de-portugal/. Reuse careful pieces of code from it (a tower, a boat), but only when they match the photo.

## How a picture is made
Write /home/claude/drawing/scenes/<id>.py (900 x 900, y down). An autumn scene starts with skyf('fall'|'fallgold'|'mist'|'rainy'|'falldusk'|'night', seed, height) and sets GR ('grass','lake','sea','floor','night','table','none') and SK = how many of the 7 rows of tiles (128 px each) are sky; IN=1 for a room. A summer scene starts with start('blue'|'day'|..., seed, height) and has 6 x 6 tiles of 150 px. Then
`cd /home/claude/drawing && python3 pic.py <id> [<id> ...] --fresh`
draws them, checks every tile (not plain, no two alike, also in black and white), puts small fillers in plain tiles, and writes pictures/<id>.webp, /tmp/pics/<id>.png and a sheet /tmp/pics/sheet-<first id>.png. Look at every result with Read, full size, and correct it until it is right. "STILL …" in the output means a tile is plain or like another one: draw something real there.
Greens turn into autumn colours by themselves after an autumn scene (deciduous trees gold, orange, red; grass olive). Things that stay green in reality (pines, cypresses, olive trees, cork oaks, palms, ivy, moss, heather, laurel) are kept if you use pine(), cyp(), olive(), oak(), palm() or wrap your own shapes in `with evergreen():`. GREEN=.0 to 1 sets how many crowns stay green. FALL=False switches it off (indoors, or where nothing changes, such as the laurel forest of Madeira).

## What a picture must be
- The place must be recognised by somebody who knows it. Buildings follow the photo: number and place of towers, windows, doors, roof shape and colour, what stands left and right, colours of the walls, view from the same side. Never a generic church or castle. Food, crafts, animals and costumes follow the photo of the real thing.
- The composition follows the photo where that makes a good puzzle picture; crop rather than squash.
- Autumn (October, November) is visible: leaves, warm low light or mist, coats, scarves and woollen hats, an umbrella, chestnuts, mushrooms, harvest work, smoke from a chimney. Where nothing changes in reality (lighthouse, pastry, crafts) show it with light, sea, clothes or table things, not with nonsense.
- Autumn pictures NEVER show snow, a crowded beach, people in swimwear, blossom, daisies in green meadows, or a festival of another season. Summer pictures show no autumn colours.
- Cheerful and calm: friendly faces, no accidents, no cemetery, no bullfight, no weapons in use, no brand names, no cartoon characters. No writing apart from a real sign on the building.
- Nothing broken: no people cut in half (unless they sit in a boat or stand behind something), nothing floating in the air, nobody standing in water by accident, no head hidden by a leaf, no filler thing in a wrong place (a boat on land, a pumpkin in the sky, a gull in the mountains). Fillers follow SK and GR: correct those two if a filler is wrong, or draw something in that tile yourself.
- Rich: something nice in each of the 49 (summer 36) tiles, clear shapes, strong colours. The sky takes at most 2 rows of autumn tiles when the photo allows it.
- Different: your pictures don't look like each other, nor like the summer picture of the same place (another view, light, people, work).
- Don't put the letters of the game or any help in the picture.

## Other lines on your list
- "GREEN": the old SUMMER picture <id> (id without -outono) shows autumn leaves. Copy scenes/<id>.py to scenes/<id>-verde.py, change only what is needed so that all trees, vines and hills are green as in July (and no harvest in the Dão picture), run `python3 pic.py <id>-verde --fresh`, compare with pictures/<id>.jpg.
- "CHECK ONLY": the old summer picture stays. Compare pictures/<id>.jpg with the photo; if something that identifies the place is wrong, make a corrected scene <id>-novo.py the same way; if it is right, change nothing.

- "OLD": an old SUMMER picture that was drawn without a photo. Put pictures/<id>.jpg next to the photo of the same place or thing (photos/<id>-outono.png or photos/<id>.png). If it shows the real thing rightly (shape, colours, parts, what stands where), change nothing. If something that a local would call wrong is there (a wrong building, wrong roof, wrong costume, wrong shape of a boat or cheese), copy scenes/<id>.py to scenes/<id>-novo.py, correct only that, keep it a SUMMER picture with the same composition, and run pic.py <id>-novo --fresh. In looked/<district>.txt write for each: OLD <id> | page or photo file | two details that match | matches (or: corrected: what)
- The fact that is shown under each picture is in /home/claude/work/seasons/facts.json. Let the picture fit it where that is easy (never at the cost of the photo).

## Rules
Write only: scenes/<your ids>.py, their pictures, and /home/claude/work/seasons/looked/<district>.txt. Don't change kit.py, lib.py, autumn.py, pic.py or anything of another district; a helper you need goes in your own scene file. No web, no other subagents. The machine is shared: run pic.py for one to three pictures at a time.
In looked/<district>.txt write one line for each picture, exactly:
<id> | shows the place by: two details that match the photo | season by: what shows the season (or why it looks the same all year) | looked at full size, nothing broken
Write that line only after you have really looked at the final picture alone, full size, next to the photo.
When you are done, answer in at most 12 lines: per picture one short line, and anything that you are not sure about.
