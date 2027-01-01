# The checks of autumn

What the scripts in tools/ test, in words. tools/check-all.py runs them.

Each check tests one thing. A script decides it, unless it ends with **(look)** or (report). With “look”, Claude looks at the pictures or lines named there, one by one, and writes down what it saw. With “report”, the final report shows it after the last run, with the version, the command and its result. All 147 checks passed on 31 December 2026. After a small change only the checks it touches run again, and the whole list runs once more right before autumn goes online.

The checks use these test phones. The first five hold progress that was really played and saved with the version online today.

| Phone | Progress before the update |
| --- | --- |
| NEW | Nothing |
| DONE | All 120 finished, 8 letters in the tail, sound off. |
| HALF | The first 60 finished. Ponta da Piedade, the 61st, has 2 words found and 2 hints left. 3 letters in the tail |
| MIDDLE | The first 10 finished. Queima das Fitas, the 11th, has 3 words found |
| ALMOST | All finished except Máscaras de Lazarim |
| AUTUMN | The new version: summer 120 de 120, autumn 30 de 140, the 31st level half done |

The screens are 375 × 667, 390 × 844, 393 × 852 and 430 × 932.


#### Proof

- **P1.** One command runs every script check and prints one line per check: its name, passed or failed, and the measured value. The report contains this whole list. (report)
- **P2.** The last full run was made on one version of `staging`, named in the report. Nothing changed after it. (report)
- **P3.** The report has one line for each of the 38 older checks: unchanged, or the old result, the new result and the rule behind it. **(look, 38 lines)**
- **P4.** Six checks were each seen to fail once when the rule was broken on purpose: hints, feathers, season lock, exclamation mark, black and white, and conversion of old progress. (report)
- **P5.** No limit in this list was loosened. **(look, this list against the test scripts)**


#### Loading screen

- **L1.** NEW opens the game: rooster, name of the game, bar and the loading text are there.
- **L2.** The bar goes from empty to full and never back.
- **L3.** The rooster starts with 5 grey feathers. They get their colours one by one, and all 5 have them when the bar is full.
- **L4.** When everything is stored, the home screen opens within 2 seconds, without a tap.
- **L5.** The connection drops half way: within 10 seconds the text says *Sem internet*.
- **L6.** The connection returns: loading goes on within 10 seconds without a tap, and no stored file is downloaded again.
- **L7.** One file fails three times while the phone is online: the game tries again by itself, finishes, and never says *Sem internet*.
- **L8.** The game is closed half way and opened again: loading goes on, and no stored file is downloaded again.
- **L9.** The phone refuses to store files, once because it has no offline storage and once because it is full: the home screen opens within 2 seconds of the refusal, and the first level can be finished.
- **L10.** A phone with today’s version, 3 levels finished and a first download that never ended gets the update: the loading screen appears, and afterwards summer shows *3 de 120*.


#### The update

- **U1.** DONE gets the update while the version from before the seasons is open: when everything is stored, the new version starts by itself, with the progress.
- **U2.** Opened again without a new version: the loading screen, then the home screen within 3 seconds, also without internet.
- **U3.** The update downloads none of the 74 unchanged summer pictures.
- **U4.** The connection drops half way through the update: the old version still works, and the next opening continues without repeating a file.
- **U5.** All files for the phone together are at most 25 MB.
- **U6.** A phone with this version opens the game and there is a new one: the loading screen says *Há novidades no teu jogo!*, then the new version starts without closing the game. A half-done level is still there.
- **U7.** The connection drops half way through such an update: within 12 seconds she can play the version she has, and the next opening finishes the update.
- **U8.** Back in the game after 20 seconds: nothing happens. Back after 5 minutes: the new version starts, and a half-done level is still there.
- **U9.** The new version is stored but hasn’t started, and there is no internet: she plays on undisturbed. The next opening, or coming back after 5 minutes, starts the new version within 5 seconds, and a level can be finished.


#### Home screen

- **H1.** NEW: the button says *Começar* with *Verão, Buçaco* under it. Summer has a covered tile and *0 de 120*.
- **H2.** NEW taps *Começar*: the Buçaco puzzle opens with *Desliza o dedo pelas letras* and the moving hand.
- **H3.** DONE: summer shows *109 de 120* and the picture of Aldeia da Pena. The button says *Verão, Barra*.
- **H4.** AUTUMN: summer shows *120 de 120* and the Ecopista do Dão. Autumn shows *30 de 140* and its 30th picture.
- **H5.** For every number of finished levels from 0 to 260, no card shows an unfinished picture.
- **H6.** DONE: autumn has a padlock and *Depois do verão*. A tap says *Termina o verão primeiro* and opens nothing.
- **H7.** NEW, DONE and AUTUMN: winter and spring have a padlock and *Em breve*. A tap says *Em breve* and opens nothing.
- **H8.** A tap on an open season opens the map of that season.
- **H9.** The sound button on the home screen silences everything, and the choice is still there after opening the game again.


#### Where Continuar leads

- **C1.** The game is closed and opened again after 1 word, after 1 hint, with all words found, after 3 pieces, and in a half-done replay. Each time the home button brings back exactly the same state.
- **C2.** AUTUMN with a 31st level that was only opened: the button leads to the 31st level.
- **C3.** A replay of Buçaco is half done, then another level is opened without finding a word: the button leads to Buçaco.
- **C4.** Autumn is open and a made-up summer level is replaced: the button leads to autumn’s next level.
- **C5.** As C4, with all 140 autumn levels finished: the button leads to that summer level.
- **C6.** As C5, with that level finished too and an older replay half done: the button leads to the replay.
- **C7.** All 260 levels are finished and nothing is half done: there is no button, and the home screen has autumn’s colour and rooster.
- **C8.** From C7, a replay with one word found: the button is back.
- **C9.** AUTUMN opens the summer map: there is no *Continuar*.
- **C10.** AUTUMN opens the autumn map: *Continuar* leads to the 31st autumn level.
- **C11.** AUTUMN replays a summer picture to the end: *Continuar* leads to the summer pictures of that district, without a celebration.
- **C12.** While a replay is half done, the button under the large picture says *Continuar* and goes on with it.
- **C13.** Autumn is open and a half-done summer replay was played last: the home screen is yellow, and the rooster wears sunglasses.


#### Autumn opens

- **S1.** DONE with 10 of the 11 new levels finished: summer shows *119 de 120*, and autumn is still locked.
- **S2.** The 11th is finished and *Continuar* tapped: the full summer map appears, nothing glows, and it says *Percorreste Portugal inteiro!*.
- **S3.** *Continuar* there leads to the home screen, also when an old summer replay is half done: the padlock springs open and *O outono chegou!* appears.
- **S4.** After that, the button leads to autumn’s first level, and the home screen has autumn’s colour.
- **S5.** Opened twice more: the opening doesn’t play again.
- **S6.** The game is closed on the last picture, and in a second run on the full map: autumn is open afterwards, and the opening plays exactly once.
- **S7.** The game is closed during the opening: autumn is open afterwards, and the opening doesn’t play again.
- **S8.** Autumn is open and a made-up seventh level is added to Aveiro in summer: autumn stays open, and summer shows *120 de 121*.
- **S9.** The last autumn level is finished: the map says *Percorreste Portugal inteiro!*, and winter stays locked with *Em breve*.


#### New summer levels and the exclamation mark

- **N1.** DONE opens the new version: *O verão tem 11 imagens novas!* stands under the cards. The next time it doesn’t.
- **N2.** DONE: the sign is on the summer card and on 10 districts: Coimbra, Leiria, Castelo Branco, Faro, Madeira, Açores, Vila Real, Bragança, Guarda and Viseu. Aveiro has the flag with 5 of 6 dots.
- **N3.** DONE: the line under the map says *Tens 11 imagens novas para descobrir*.
- **N4.** DONE opens Guarda: five pictures, and Loriga covered with the sign.
- **N5.** DONE plays Loriga first: it opens at once. Afterwards summer shows *110 de 120*, the line says 10, and Guarda has no sign.
- **N6.** After Loriga, *Continuar* shows the map first and then leads to Praia da Barra.
- **N7.** With one new level left, the line says *Tens 1 imagem nova para descobrir*.
- **N8.** With all 11 finished, there is no sign on the card, the map or in a district.
- **N9.** ALMOST: *109 de 120*, 10 new pictures, no sign in Viseu. The Ecopista do Dão stays closed until it is the next level.
- **N10.** HALF: *56 de 120* and *O verão tem 4 imagens novas!*.
- **N11.** HALF: the button leads to Ponta da Piedade with its 2 words and 2 hints, and Faro can be tapped on the map.
- **N12.** HALF finishes Ponta da Piedade: the map says *Próxima paragem: Aveiro*, and *Continuar* opens Praia da Barra.
- **N13.** MIDDLE: *9 de 120* and *O verão tem 1 imagem nova!*. The puzzle of Queima das Fitas is gone, and Canoagem no Mondego has no sign.
- **N14.** NEW, and a phone with only the first 5 levels finished: no sign, and no text about new pictures.
- **N15.** The 6 colour corrections and every summer picture corrected after a photo cause no sign and change no count.
- **N16.** DONE opens Aveiro: Praia da Barra is covered, carries the word *Continuar* and has a small sign in the corner.
- **N17.** HALF opens Faro: Ponta da Piedade opens with its 2 words, and Castelo de Silves is closed.


#### Old progress and backups

- **O1.** DONE: all 109 kept pictures are finished, with the same found words as before.
- **O2.** The letters, pieces and accepted words of the 109 kept levels are the same as today, in all 218 sets.
- **O3.** 0, 1, 3 and 8 letters in the old tail become 0, 0, 1 and 4 feathers of the half-done level. 9 letters give one hint. Without a half-done level, the next one starts with a grey tail.
- **O4.** After three more openings, the feathers haven’t changed again.
- **O5.** A level that was only opened in the old version starts with 2 hints.
- **O6.** The newest copy of the progress is damaged right after the first save: the game uses the other one, and the feathers are right.
- **O7.** The two older formats of saved progress still load.
- **O8.** A half-done replay of a replaced level, Neve na Serra da Estrela, is gone after the update. Loriga has the sign, and the feathers of that replay are gone with it.
- **O9.** A backup of DONE made with today’s version is restored on NEW: the game asks first, then shows the same as H3 and N2.
- **O10.** The same backup is restored on AUTUMN: *Não* changes nothing. *Sim, repor* gives *109 de 120* with autumn locked.
- **O11.** A backup of AUTUMN is restored on NEW: both seasons, the feathers and the half-done puzzle are back, and the opening doesn’t play again.
- **O12.** Holding the name of the season on the map for 3 seconds opens the backup buttons. Holding it for 1 second doesn’t.
- **O13.** A wrong or cut-off file gives *Este ficheiro não é uma cópia deste jogo.* and changes nothing.


#### Hints and starting again

- **D1.** Every new puzzle, replay and restart begins with 2 hints, in both seasons.
- **D2.** Words of 4, 5, 6, 7 and 8 letters take exactly 1, 2, 3, 4 and 5 hints until 2 letters are hidden. The first hint shows 2 letters, each later one 1.
- **D3.** No word gets a second hint before every missing word has its first.
- **D4.** In all 520 sets of letters, hints stop when every missing word has 2 letters hidden. That takes 12, 12 or 15 hints for the three summer rows of the difficulty table, and 19, 22 or 22 for the autumn rows.
- **D5.** With no hints left, the button says *Recomeçar* and asks first. *Não* changes nothing.
- **D6.** *Sim* keeps the picture, gives the other letters, 2 hints and a grey tail, and clears the found words.
- **D7.** The button says *Recomeçar*, a 6-letter word is still open, and the rooster gives a hint: the button says *Dica* with 1.
- **D8.** Every missing word has 2 letters hidden and the rooster gives a hint: the show plays, the button stays *Recomeçar*, and the next puzzle starts with 2.


#### The rooster

- **R1.** Bonus words of 3, 4, 5, 6, 7 and 8 letters colour 1, 2, 2, 3, 3 and 4 feathers, and the message names the right number, with *pena* or *penas*. A made-up level may be used.
- **R2.** Summer, 5 feathers: 3 and a 3-letter word give no hint. 4 and a 3-letter word give one hint and an empty tail. 4 and a 5-letter word give one hint and 1 spare feather.
- **R3.** Autumn, 6 feathers: 4 and a 3-letter word give no hint. 5 and a 3-letter word give one hint and an empty tail. 5 and a 4-letter word give one hint and 1 spare feather.
- **R4.** After 4 feathers in a summer level, the next level starts with a grey tail and 2 hints. A feather that is still in the air when she leaves doesn’t land there.
- **R5.** Back in a half-done level with 4 feathers and 1 hint: both are still there.
- **R6.** A level is finished with 3 feathers and 4 hints left: the next level, and the same one played again, start with a grey tail and 2 hints.
- **R7.** The show takes between 2.3 and 3.9 seconds, a tap ends it, and it waits while a finger is on the letters.
- **R8.** The game is closed in the middle of the show: the hint is there afterwards.
- **R9.** The golden feather flies to the hint button, also when it says *Recomeçar*.
- **R10.** In summer he wears sunglasses, in autumn a flat cap and scarf: beside the plate, on the home screen and in the show. **(look, 6 screenshots)**


#### Black-and-white pieces

- **B1.** In both seasons every waiting piece is grey, also while it is dragged and after opening the game again.
- **B2.** A piece dropped in the wrong place goes back and stays grey.
- **B3.** A piece that clicks in has its full colours after 0.3 to 0.7 seconds.
- **B4.** Another piece can be picked up 0.1 seconds after the last one clicked in.
- **B5.** All 260 pictures pass the picture check in the table “How a level is made”, in black and white and in colour, with both sets of pieces.
- **B6.** The empty 7 by 7 frame gives nothing away, and nothing lights up after 5 misses.


#### Look and size

- **V1.** Home, map, district, words, picture and arrival have autumn’s colours: orange in light mode, dark brown in dark mode. **(look, 12 screenshots)**
- **V2.** The same screens in summer keep yellow and dark blue. **(look, 12 screenshots)**
- **V3.** Every text on every screen has a contrast of at least 4.5 to 1, in both seasons and both modes, also on the darker shapes of the background.
- **V4.** On all four screens nothing scrolls, overlaps or is cut off: loading, home, both maps, districts with 6 and 7 levels, puzzles with 9 and 10 pieces, the 7 by 7 picture, and arrival. Only the large finished picture may scroll.
- **V5.** Every button is at least 44 by 44 pixels, and every letter on the 8-letter plate is at least 44 wide.
- **V6.** The words under the pieces are 18 pixels high on every screen, as today, and none is cut off.
- **V7.** The screens of V4 look tidy at 375 × 667: nothing squeezed, no odd line breaks. **(look, one screenshot each)**
- **V8.** With reduced motion, the loading screen, the opening of a season, the rooster’s show and a full puzzle still work.
- **V9.** A quick double tap on *Continuar*, *Dica*, *Sim* or a season card does its thing once.


#### The new levels

- **T1.** Autumn has 140 levels: 20 districts in the order of this document, 7 in each.
- **T2.** 115 of them are returning places and 25 are new, as described under “The 120 summer levels”.
- **T3.** The first level is the treading of the grapes, Vindima no Douro is level 5, 6 or 7 of Vila Real, and the last level is from the Mealhada area.
- **T4.** Of the 15 festivals and special moments, autumn has only Vindima no Douro. Summer has only its own five.
- **T5.** Every level has a name for saving that no other level has or ever had.
- **T6.** All 260 levels can be played from the first letter to the finished picture, with both sets of letters.
- **T7.** The 14 levels of Vila Real and Bragança use the first autumn row of the difficulty table. All other levels follow the table.
- **T8.** In all 280 autumn sets the pieces cover 49 tiles, fit in 3 by 3, and no two have the same shape.
- **T9.** No two of the 520 sets have the same letters, in any order.
- **T10.** In all 520 sets, no word of 5 or more letters can be read around the plate, at the start or after *Baralhar*.
- **T11.** All 302 sets of the 151 new levels pass “Not too hard” with at least 90%. The report names the ten lowest.
- **T12.** The 151 new levels pass “Enough words”, “Fair restart” and “Right words”. No plural fills a piece of its own.


#### Pictures, facts and meanings

- **X1.** Each of the 151 pictures of the new levels was looked at alone and full size. One line for each says what shows the place, what shows the season or why it looks the same all year, and that nothing is broken, such as cut-off people or floating things. The report names the pictures that stayed as they are. **(look, 151)**
- **X2.** Each of the 151 pictures was compared side by side with a real photo, also the ones that stayed as they are. A building needs a photo of that exact building, a landscape one of that exact place, and food, a craft, an animal or a costume one of the real thing. The line names the page and two details that match. A picture without such a line fails. **(look, 151)**
- **X3.** No autumn picture shows snow, a crowded beach, blossom or a festival of another season. **(look, 140, together with X1)**
- **X4.** Vindima no Douro and the lighthouse of São Vicente are new drawings, not the old ones in other colours. **(look, 2 pairs side by side)**
- **X5.** None of the 11 old summer drawings is among the files for the phone.
- **X6.** Coimbra, Tomar, Rio de Onor, Remédios, Arado and Vinhas do Dão have green leaves in summer, and the Dão has no harvest. **(look, 6 pairs)**
- **X7.** Each of the 151 new facts has the address of a page and a note of what that page confirms. **(look, 151)**
- **X8.** No autumn fact is the same as the summer fact of that place.
- **X9.** Every accepted word of all 520 sets has a meaning that fits on one line at 375 pixels wide, and is based on a dictionary entry or marked as written for the game.
- **X10.** 200 random new meanings were read again: the right sense, in European Portuguese. If more than 4 are wrong, all new ones are read again. **(look, 200 lines)**
- **X11.** Every text in the table “What the game says” appears word for word at its moment. The six that wait for winter and spring are checked with made-up seasons: Depois do outono, Depois do inverno, Termina o outono primeiro, Termina o inverno primeiro, O inverno chegou! and A primavera chegou!. No text says *você*.
- **X12.** Each of the 52 summer pictures without a photo note was compared with a real photo. One line for each names the page and two details, and says that it matches or what was corrected. **(look, 52)**
- **X13.** Every one of the 151 new levels leads to a complete entry in `content/places.txt`: the page, two details, the fact with its page, and what looks different in winter and spring. No photo from a web page is in the repository.
- **X14.** The 7 autumn pictures of each district were looked at next to each other, together with Vila Real’s: they look as if one person drew them all, and no two look alike. **(look, 20 sheets)**


#### Everything else

- **E1.** The 38 older checks pass, with the changes listed under P3.
- **E2.** With the internet off, the game opens, one district of each season can be finished, and all 260 pictures, the fonts and the sounds are there.
- **E3.** Every finished picture of both seasons lists its words, and a tap on one shows its meaning.
- **E4.** One command prepares all content. It stops with a clear message for a missing meaning, a missing picture and a level that is too hard.
- **E5.** The README describes the seasons, the home screen and how to add an autumn level. **(look)**
- **E6.** No file, saved test progress or commit message in the repository contains a private name outside the web address, a private photo or a backup from a real phone. The new files are looked at one by one. (look)
- **E7.** Everything is on `staging`, `main` hasn’t moved, and the private preview shows the new version. (report)
