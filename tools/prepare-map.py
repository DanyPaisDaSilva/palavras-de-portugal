"""Makes map.js, the drawing of Portugal, from Natural Earth (public domain). Only needed again to change the shapes.

  python3 tools/prepare-map.py PROVINCES COUNTRIES

PROVINCES  ne_10m_admin_1_states_provinces.geojson, COUNTRIES  ne_10m_admin_0_countries.geojson
           from https://github.com/nvkelso/natural-earth-vector/tree/master/geojson
Needs: pip install shapely, and npx mapshaper (it simplifies shared borders only once, so no gaps appear)"""
import json, math, os, subprocess, sys, tempfile
from shapely import affinity
from shapely.geometry import box, shape
from shapely.ops import polylabel, unary_union
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = math.cos(math.radians(39.6)); S = 190; W, H = 760, 1040
IDS = {'Évora': 'evora', 'Portalegre': 'portalegre', 'Viana do Castelo': 'viana', 'Castelo Branco': 'castelo-branco', 'Guarda': 'guarda', 'Bragança': 'braganca', 'Vila Real': 'vila-real', 'Braga': 'braga', 'Faro': 'faro', 'Beja': 'beja', 'Setúbal': 'setubal',
       'Lisboa': 'lisboa', 'Santarém': 'santarem', 'Leiria': 'leiria', 'Coimbra': 'coimbra', 'Aveiro': 'aveiro', 'Porto': 'porto', 'Madeira': 'madeira', 'Azores': 'acores', 'Viseu': 'viseu'}
tmp = tempfile.mkdtemp(); P = json.load(open(sys.argv[1], encoding='utf8')); C = json.load(open(sys.argv[2], encoding='utf8'))
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'id': IDS[f['properties']['name']]}, 'geometry': f['geometry']} for f in P['features'] if f['properties']['adm0_a3'] == 'PRT']}, open(tmp + '/a.json', 'w'))
subprocess.run(['npx', 'mapshaper', tmp + '/a.json', '-simplify', 'visvalingam', 'weighted', '32%', 'keep-shapes', '-o', tmp + '/b.json', 'format=geojson'], check=True, capture_output=True)
G = {f['properties']['id']: shape(f['geometry']).buffer(0) for f in json.load(open(tmp + '/b.json'))['features']}
land = lambda g: affinity.affine_transform(g, [S * K, 0, 0, -S, 248 + 9.5 * S * K, 30 + 42.16 * S])
def islands(g, x, y, w, grow):                       # each island keeps its shape and place, a little larger than in reality so a finger finds it
    ps = [p for p in getattr(g, 'geoms', [g]) if p.centroid.y > 32.3]; k = math.cos(math.radians(ps[0].centroid.y)); u = unary_union(ps); a, b, c, d = u.bounds; s = w / ((c - a) * k)
    return unary_union([affinity.scale(affinity.affine_transform(p, [s * k, 0, 0, -s, x - a * s * k, y + d * s]), grow, grow) for p in ps])
D = {k: land(g) for k, g in G.items() if k not in ('madeira', 'acores')}
D['acores'] = islands(G['acores'], 34, 74, 262, 1.4); D['madeira'] = islands(G['madeira'], 60, 872, 150, 1)
spain = shape(next(f for f in C['features'] if f['properties']['ADM0_A3'] == 'ESP')['geometry']); spain = land(max(spain.geoms, key=lambda p: p.area)).intersection(box(-400, -700, 1200, 1800)).simplify(1.5)
def path(g):
    out = ''
    for p in sorted(getattr(g, 'geoms', [g]), key=lambda p: -p.area):
        for ring in [p.exterior] + [r for r in p.interiors if r.length > 20]:
            c = [(round(x), round(y)) for x, y in ring.coords]; c = [q for i, q in enumerate(c) if i == 0 or q != c[i - 1]]
            if len(c) > 3: out += 'M' + 'L'.join(f'{x} {y}' for x, y in c[:-1]) + 'Z'
    return out
COL = {}                                             # colour 0 to 3: neighbours never get the same one
def paint(todo):
    if not todo: return True
    k = max(todo, key=lambda k: (len({COL[o] for o in COL if D[o].distance(D[k]) < 3}), k))
    for c in range(4):
        if all(COL[o] != c for o in COL if D[o].distance(D[k]) < 3):
            COL[k] = c
            if paint([t for t in todo if t != k]): return True
            del COL[k]
    return False
assert paint(sorted(D))
rows = []
for k, g in D.items():
    big = max(getattr(g, 'geoms', [g]), key=lambda p: p.area); c = polylabel(big, 2) if k not in ('madeira', 'acores') else unary_union(g).envelope.centroid
    rows.append(f'  {json.dumps(k)}: {{ x: {c.x:.0f}, y: {c.y:.0f}, c: {COL[k]}, d: "{path(g)}" }}'); print(k, f'{c.x:.0f},{c.y:.0f}', [round(v) for v in g.bounds])
open(ROOT + '/map.js', 'w', encoding='utf8').write('/* Made by tools/prepare-map.py from Natural Earth (public domain). x and y are the middle of a district, c is its colour. */\nconst MAP = {\n  w: %d, h: %d,\n  spain: "%s",\n  districts: {\n%s\n  }\n};\n' % (W, H, path(spain), ',\n'.join(rows)))
print(os.path.getsize(ROOT + '/map.js'), 'bytes')
