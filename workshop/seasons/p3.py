"""P3: one line for each older check: unchanged, or the old result, the new result and the rule behind it. Reads the output of the last play-test run."""
import re,sys
new=[l.rstrip() for l in open(sys.argv[1]) if l.startswith(('PASS ','FAIL '))]
C={'2':('240 sets, 36 tiles','520 sets, 36 tiles in summer and 49 in autumn','autumn adds 140 levels with a 7 by 7 picture'),
'3':('3 letters for each short bonus word, 9 letters a hint','1 feather for every 2 letters, 5 feathers a hint','two letters are one feather (rooster)'),
'5b':('all 240 sets','the same 240 summer sets; T10 does all 520','the new sets are checked by T10'),
'6':('starting again gives 3 hints','starting again gives 2 hints','every puzzle starts with 2 hints'),
'6b':('2 letters at a time','first 2 letters, then one at a time','new hint rule'),
'6c':('240 sets, 1 or 2 letters stay hidden','520 sets, always 2 letters stay hidden','new hint rule'),
'1':('Continuar on the map went on with a replay that had no word yet','it leads to the level she had reached; the replay goes on from its picture','the button leads to where she last found something'),
'8':('no set of letters had an S','some do; a plural still counts as its singular','longer words need an S now and then'),
'M1':('4,600 words','11,364 words','more levels'),
'M2':('message: letras para o galo','message: penas para o galo, a tail of 4 fills up','feathers in place of letters'),
'M4':None,'M5':('the next puzzle starts with 3','it starts with 2','every puzzle starts with 2 hints'),
'M6':('9 spare letters gave a hint and an empty tail','9 feathers give a hint and leave 4','5 feathers are a hint in summer'),
'S1':('4 spare letters stay 4','4 spare letters become 2 feathers','two letters are one feather, also in old progress'),
'K2':('Aveiro stayed half coloured, as 2 of 6 pictures were done','it is full, because this made-up Aveiro has only 2 levels, and the message about Coimbra comes 4.5 seconds later','a district is as big as its levels, and it is celebrated first'),
'K4':('a tail of 5 in the copy','a tail of 3 in the copy','5 feathers would already be a hint'),
'H1':('opens on the map','opens on the home screen','new home screen'),'H3':('120 pictures','260 pictures','autumn'),
'10':('120 pictures without internet','260 pictures without internet','autumn'),'13':('120 levels, facts on the smallest screen','260 levels','autumn'),
'4':('9 letters started the show','5 feathers start it','two letters are one feather'),'15':None}
for l in new:
    n=re.match(r'(PASS|FAIL) (\w+)\.',l); k=n[2] if n else ''; t=re.sub(r'  \[.*','',l[5:]); c=C.get(k)
    print(f'{l[:4]} {t} | '+(f'was: {c[0]}. Now: {c[1]}. Rule: {c[2]}' if c else 'unchanged'))
print(len(new),'lines')
