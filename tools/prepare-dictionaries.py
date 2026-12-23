"""Turns the two big dictionaries into the small files in content/. Only needed again when a dictionary gets a new version.

  python3 tools/prepare-dictionaries.py SPELLING_FOLDER WIKTIONARY_FILE

SPELLING_FOLDER  the npm package "dictionary-pt-pt" (index.aff, index.dic)
WIKTIONARY_FILE  raw-wiktextract-data.jsonl.gz from https://kaikki.org/ptwiktionary/rawdata.html
Needs: pip install spylls wordfreq

Writes
  content/dictionary.tsv      every word of 3 to 7 letters: word, how common it is (0 to 8), the verbs it is a form of, other kinds
  content/wiktionary.json.gz  the senses of those words and of their verbs"""
import collections, gzip, json, os, re, sys, unicodedata
from spylls.hunspell import Dictionary
from spylls.hunspell.algo.capitalization import Type
from wordfreq import zipf_frequency
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content')
plain = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w) if not unicodedata.combining(c))
base = os.path.join(sys.argv[1], 'index'); D = Dictionary.from_files(base); aff = D.aff; look = D.lookuper

# 1. every form: each dictionary word with each ending and beginning it allows, then checked with the real spelling check
def ends(stem, flags):
    for f in flags:
        for s in aff.SFX.get(f, []):
            if stem.endswith(s.strip) and s.cond_regexp.search(stem): yield stem[:len(stem) - len(s.strip)] + s.add, s
def starts(stem, flags):
    for f in flags:
        for p in aff.PFX.get(f, []):
            if stem.startswith(p.strip) and p.cond_regexp.search(stem): yield p.add + stem[len(p.strip):]
seen = set()
for w in D.dic.words:
    if not w.stem.isalpha() or not w.stem.islower(): continue
    flags = w.flags or set(); one = [w.stem]
    for x, s in ends(w.stem, flags):
        one.append(x)
        if s.flags: one += [y for y, _ in ends(x, s.flags)]
    for x in one:
        if x.isalpha() and len(plain(x)) <= 7: seen.add(x)
        if len(plain(x)) <= 5: seen.update(y for y in starts(x, flags) if y.isalpha() and len(plain(y)) <= 7)
seen = {w for w in seen if len(plain(w)) >= 3 and D.lookup(w)}

# 2. where each form comes from
kinds = collections.defaultdict(set)
for l in open(base + '.dic', encoding='utf8'):
    l = l.rstrip('\n'); stem = re.split(r'[/\t ]', l)[0]; info = l.split('\t')[-1] if '\t' in l else ''
    cat = re.search(r'CAT=(\w+)', info); root = re.search(r'\$([^$\]=]+)\$CAT', info)
    kinds[stem].add((root.group(1) if root else stem, cat.group(1) if cat else ''))
rows = {}
for w in seen:
    verbs, other = set(), set()
    for f in look.affix_forms(w, captype=Type.NO):
        for root, cat in kinds.get(f.in_dictionary.stem if f.in_dictionary else f.stem, ()):
            if cat == 'v': verbs.add(root)
            elif cat: other.add(cat)
    rows[w] = (zipf_frequency(w, 'pt'), sorted(verbs, key=lambda v: (-zipf_frequency(v, 'pt'), v)), sorted(other))
with open(f'{OUT}/dictionary.tsv', 'w', encoding='utf8') as f:
    f.write('# word\thow common (0-8)\tverbs, most common first\tother kinds\n')
    for w in sorted(rows, key=lambda w: (plain(w), w)): z, v, o = rows[w]; f.write(f'{w}\t{z:g}\t{",".join(v)}\t{",".join(o)}\n')

# 3. the senses
need = set(rows) | {v for _, vs, _ in rows.values() for v in vs}; need |= {v + '-se' for v in need if v.endswith('r')}; S = {}
for n in ('meanings.tsv', 'verbs.tsv', 'words.txt'):      # and every word named by hand
    if os.path.exists(f'{OUT}/{n}'):
        for l in open(f'{OUT}/{n}', encoding='utf8'):
            if not l.startswith('# '): need |= set(re.findall(r'^[+=]?\s*([\w-]+)', l)) | set(re.findall(r'\| ([\w-]+): ', l))
FORM = re.compile(r'^(primeira|segunda|terceira|infinitivo|particípio|gerúndio)\b.*\b(verbo|pessoa|de \w+r)\b')
for l in gzip.open(sys.argv[2], 'rt', encoding='utf8'):
    d = json.loads(l)
    if d.get('lang_code') != 'pt' or d['word'] not in need: continue
    for s in d.get('senses', []):
        if s.get('form_of') or 'form-of' in s.get('tags', []): continue
        tags = s.get('tags', []) + s.get('raw_tags', [])
        for g in s.get('glosses', []):
            if g and not FORM.match(g): S.setdefault(d['word'], []).append([d['pos'], ', '.join(tags), g])
with gzip.GzipFile(f'{OUT}/wiktionary.json.gz', 'wb', mtime=0) as f:
    f.write(json.dumps(dict(sorted(S.items())), ensure_ascii=False, separators=(',', ':')).encode())
print(len(rows), 'words,', len(S), 'of them or their verbs with senses')
