#!/usr/bin/env python3
"""Genera data/<slug>.js para una comuna (mismo patrón que build_data.py de Maipú).

Uso:  python3 -I tools/build_comuna.py <slug>      (desde ~/esquiva-hoyos)
Lee:  investigacion/osm/<slug>.json (calles OSM), investigacion/osm/<slug>.pois.json (lugares OSM),
      investigacion/comunas/<slug>.json (hoyos, obras, anegamientos con su fuente), tools/niveles/<slug>.json (niveles + parodia).
"""
import json, math, heapq, re, os, sys, unicodedata
SLUG = sys.argv[1]
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
INV = os.path.join(BASE, 'investigacion')
def load(f): return json.load(open(os.path.join(INV, f), encoding='utf-8'))
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'\b(avenida|av\.?|calle|pasaje|camino a|camino|general|gral\.?|presidente|pdte\.?)\b', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
CLS = {'motorway':1, 'motorway_link':1, 'trunk':1, 'trunk_link':1, 'primary':2, 'primary_link':2, 'secondary':3, 'secondary_link':3,
       'tertiary':4, 'tertiary_link':4, 'residential':5, 'unclassified':5, 'living_street':6}
DEF_LANES = {1:3, 2:2, 3:2, 4:1, 5:1, 6:1}
PEN = {1:1, 2:1, 3:1.05, 4:1.1, 5:1.3, 6:1.6}
DEF_V = {1:100, 2:60, 3:50, 4:50, 5:40, 6:30}
CONF = json.load(open(os.path.join(BASE, 'tools', 'niveles', SLUG + '.json'), encoding='utf-8'))
INVC = load(f'comunas/{SLUG}.json')
LEVELS = CONF['levels']
# ---------- Lugares (OSM) ----------
def cat(t):
    if t.get('station') == 'subway' or t.get('subway') == 'yes': return 'metro'
    if t.get('railway') == 'station': return 'tren'
    if t.get('shop') in ('mall', 'marketplace'): return 'comercio'
    if t.get('tourism') == 'museum' or t.get('amenity') == 'theatre': return 'cultura'
    if t.get('amenity') in ('university', 'college'): return 'educacion'
    if t.get('amenity') in ('hospital', 'clinic'): return 'salud'
    if t.get('leisure') in ('park',): return 'parque'
    if t.get('leisure') in ('stadium', 'sports_centre'): return 'deporte'
    if t.get('amenity') == 'marketplace': return 'comercio'
    if t.get('amenity') in ('fast_food', 'restaurant'): return 'comercio'
    if t.get('shop') == 'supermarket': return 'super'
    return 'icono'
inRM = lambda la, lo: -34.0 < la < -33.0 and -71.2 < lo < -70.3
POIS = []
for el in load(f'osm/{SLUG}.pois.json')['elements']:
    t = el['tags']; la = el.get('lat') or el.get('center', {}).get('lat'); lo = el.get('lon') or el.get('center', {}).get('lon')
    if la is None or not inRM(la, lo): continue
    c = cat(t); n = t['name']
    if c == 'metro' and not n.lower().startswith(('metro', 'estación')): n = 'Metro ' + n
    if c == 'tren':
        c = 'icono'
        if not n.lower().startswith('estación'): n = 'Estación ' + n
    POIS.append(dict(nombre=n, categoria=c, lat=la, lon=lo, osm=t))
for p in CONF.get('extra_pois', []): POIS.append(dict(p, categoria=p.get('categoria', 'icono')))
def poi(n):
    for p in POIS:
        if p['nombre'] == n: return (p['lat'], p['lon'])
    cand = [p['nombre'] for p in POIS if norm(n)[:6] in norm(p['nombre'])][:12]
    raise SystemExit(f'lugar no encontrado: {n!r}; parecidos: {cand}')
pts = [poi(L['frm']) for L in LEVELS] + [poi(L['to']) for L in LEVELS] + [poi(n) for pr in os.environ.get('TRY', '').split(';') if pr for n in pr.split('|')]
inRM = lambda la, lo: -34.0 < la < -33.0 and -71.2 < lo < -70.3   # el nombre de la comuna se repite en otros países
WAYS_ALL = [w for w in load(f'osm/{SLUG}.json')['elements'] if w['type'] == 'way' and w['tags'].get('highway') in CLS and inRM(w['geometry'][0]['lat'], w['geometry'][0]['lon'])]
lats = [p['lat'] for w in WAYS_ALL for p in w['geometry']]; lons = [p['lon'] for w in WAYS_ALL for p in w['geometry']]
MARGIN = 0.004
BB = dict(s=max(min(lats), min(p[0] for p in pts) - 0.03), n=min(max(lats), max(p[0] for p in pts) + 0.03),
          w=max(min(lons), min(p[1] for p in pts) - 0.035), e=min(max(lons), max(p[1] for p in pts) + 0.035)) if pts else dict(s=min(lats), n=max(lats), w=min(lons), e=max(lons))
LAT0, LON0 = (BB['s'] + BB['n']) / 2, (BB['w'] + BB['e']) / 2
KX = math.cos(math.radians(LAT0)) * 111320; KY = 110540
def xy(lat, lon): return ((lon - LON0) * KX, -(lat - LAT0) * KY)
inBB = lambda la, lo: BB['s'] < la < BB['n'] and BB['w'] < lo < BB['e']
# ---------- Grafo ----------
ways = [w for w in WAYS_ALL if any(inBB(p['lat'], p['lon']) for p in w['geometry'])]
key = lambda p: (round(p['lat'], 7), round(p['lon'], 7))
use = {}
for w in ways:
    g = [key(p) for p in w['geometry']]
    for i, p in enumerate(g): use[p] = use.get(p, 0) + (2 if 0 < i < len(g) - 1 else 1)
names = []; name_idx = {}
def nid(s):
    if s not in name_idx: name_idx[s] = len(names); names.append(s)
    return name_idx[s]
node_id = {}; NODES = []
def node(p):
    if p not in node_id: node_id[p] = len(NODES); NODES.append(xy(*p))
    return node_id[p]
EDGES = []    # dict(a, b, pts, name, cls, lf, lb, v, ow)
for w in ways:
    t = w['tags']; c = CLS[t['highway']]; g = [key(p) for p in w['geometry']]
    ow = t.get('oneway') in ('yes', '1', 'true') or t.get('junction') == 'roundabout' or c == 1 and t.get('oneway') != 'no'
    rev = t.get('oneway') == '-1'
    if rev: g = g[::-1]; ow = True
    tl = int(t['lanes']) if str(t.get('lanes', '')).isdigit() else 0
    if ow: lf, lb = max(1, min(4, tl or DEF_LANES[c] + (1 if c <= 3 else 0))), 0
    else:
        lf = lb = max(1, min(3, (tl // 2) if tl >= 2 else DEF_LANES[c]))
    v = int(t['maxspeed']) if str(t.get('maxspeed', '')).isdigit() else DEF_V[c]
    name = t.get('name') or ('Pasaje sin nombre' if c >= 5 else 'Calle sin nombre')
    cur = [g[0]]
    for p in g[1:]:
        cur.append(p)
        if use.get(p, 0) >= 3 or p == g[-1] or (p in node_id and p != g[-1]):
            if len(cur) >= 2 and cur[0] != cur[-1]:
                EDGES.append(dict(a=node(cur[0]), b=node(cur[-1]), pts=[xy(*q) for q in cur], name=nid(name), cls=c, lf=lf, lb=lb, v=v, ow=ow))
            cur = [p]
# largo de cada arco
for e in EDGES:
    e['len'] = sum(math.dist(p, q) for p, q in zip(e['pts'], e['pts'][1:]))
EDGES = [e for e in EDGES if e['len'] > 0.5]
# componente conexa mayor (ignorando sentidos)
adjU = {}
for i, e in enumerate(EDGES): adjU.setdefault(e['a'], []).append(e['b']); adjU.setdefault(e['b'], []).append(e['a'])
seen = set(); best = set()
for s in adjU:
    if s in seen: continue
    comp = {s}; st = [s]
    while st:
        u = st.pop()
        for v in adjU[u]:
            if v not in comp: comp.add(v); st.append(v)
    seen |= comp
    if len(comp) > len(best): best = comp
EDGES = [e for e in EDGES if e['a'] in best]
# renumerar nodos
used = sorted({e['a'] for e in EDGES} | {e['b'] for e in EDGES}); ren = {o: i for i, o in enumerate(used)}
NODES = [NODES[o] for o in used]
for e in EDGES: e['a'] = ren[e['a']]; e['b'] = ren[e['b']]
print(len(ways), 'calles OSM →', len(EDGES), 'tramos,', len(NODES), 'nodos,', sum(e['ow'] for e in EDGES), 'de un sentido', file=sys.stderr)

# adyacencia dirigida (respeta sentido)
adj = [[] for _ in NODES]
for i, e in enumerate(EDGES):
    cost = e['len'] * PEN[e['cls']]
    adj[e['a']].append((e['b'], cost, i))
    if not e['ow']: adj[e['b']].append((e['a'], cost, i))
def dijkstra(s, t):
    D = {s: 0}; prev = {}; pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == t: break
        if d > D[u]: continue
        for v, L, ei in adj[u]:
            nd = d + L
            if nd < D.get(v, 1e18): D[v] = nd; prev[v] = (u, ei); heapq.heappush(pq, (nd, v))
    if t not in prev: return None
    path = [t]; eis = []
    while path[-1] != s: u, ei = prev[path[-1]]; eis.append(ei); path.append(u)
    return path[::-1], eis[::-1]

def snap(x, y, maxd=60, cls_max=6):
    """Punto más cercano sobre un arco: (edge, s, lateral con signo, distancia)."""
    best = None
    for i, e in enumerate(EDGES):
        if e['cls'] > cls_max: continue
        acc = 0
        for p, q in zip(e['pts'], e['pts'][1:]):
            dx, dy = q[0] - p[0], q[1] - p[1]; L2 = dx * dx + dy * dy or 1e-9
            u = max(0, min(1, ((x - p[0]) * dx + (y - p[1]) * dy) / L2))
            px, py = p[0] + u * dx, p[1] + u * dy; d = math.hypot(x - px, y - py)
            if best is None or d < best[3]:
                side = (dx * (y - p[1]) - dy * (x - p[0])) / math.sqrt(L2)   # >0: a la derecha del sentido del arco (y hacia abajo)
                best = (i, acc + u * math.sqrt(L2), side, d)
            acc += math.sqrt(L2)
    return best if best and best[3] <= maxd else None

def near_nodes(x, y, k=6, cls_max=5):   # nunca en autopista (cls 1): ni partida ni meta
    cand = sorted((math.hypot(NODES[n][0] - x, NODES[n][1] - y), n) for n in range(len(NODES)) if len(adj[n]) > 0
            and all(EDGES[ei]['cls'] >= 2 for _, _, ei in adj[n]) and any(EDGES[ei]['cls'] <= cls_max for _, _, ei in adj[n]))
    return [n for _, n in cand[:k]]
def near_node(x, y, cls_max=5):
    cand = [(math.hypot(NODES[n][0] - x, NODES[n][1] - y), n) for n in range(len(NODES)) if len(adj[n]) > 0
            and any(EDGES[ei]['cls'] <= cls_max for _, _, ei in adj[n])]
    return min(cand)[1]

# ---------- Eventos reales (por cruce de calles, con su fuente) ----------
REAL = []
def cross_point(a, b):
    na, nb = norm(a), norm(b)
    if len(na) < 3 or len(nb) < 3: return None
    A = {(e['a'], e['b']) for e in EDGES if na in norm(names[e['name']])}
    B = {(e['a'], e['b']) for e in EDGES if nb in norm(names[e['name']])}
    c = {n for ab in A for n in ab} & {n for ab in B for n in ab}
    return NODES[min(c)] if c else None
def fuente(it):
    f = it.get('fuente') or ''; return (f if isinstance(f, str) else str(f))[:80]
cnt = {}
for key_, tp in (('hoyos', 'hoyo'), ('obras_y_cierres', 'obra'), ('anegamientos', 'agua')):
    for it in INVC.get(key_, []) or []:
        if not isinstance(it, dict): continue
        cr = it.get('cruce') or []
        if not isinstance(cr, list) or not cr: continue
        pt = None
        for i in range(len(cr) - 1):
            pt = cross_point(re.sub(r'\(.*?\)', '', str(cr[i])).strip(), re.sub(r'\(.*?\)', '', str(cr[i + 1])).strip())
            if pt: break
        if not pt and tp == 'hoyo':   # sin cruce: a mitad del tramo más largo de la calle nombrada
            na = norm(re.sub(r'\(.*?\)', '', str(cr[0])))
            cand = [e for e in EDGES if len(na) >= 4 and na in norm(names[e['name']])] if na else []
            if cand:
                e = max(cand, key=lambda e: e['len']); pt = e['pts'][len(e['pts']) // 2]
        if not pt: continue
        sn = snap(pt[0] + 8, pt[1] + 8, maxd=30)
        if sn:
            REAL.append(dict(t=tp, e=sn[0], s=round(sn[1], 1), side=0 if tp == 'agua' else (1 if sn[2] > 0 else -1), n=it.get('lugar', ''), src=fuente(it)))
            cnt[tp] = cnt.get(tp, 0) + 1
print('eventos reales en el mapa:', cnt, file=sys.stderr)

# ---------- Niveles ----------
if os.environ.get('TRY'):   # TRY="A|B;C|D" → imprime km de ruta de cada par y sale
    for pr in os.environ['TRY'].split(';'):
        a_, b_ = pr.split('|'); A = xy(*poi(a_)); B = xy(*poi(b_)); r = None
        for na in near_nodes(*A):
            for nb in near_nodes(*B):
                r = dijkstra(na, nb)
                if r: break
            if r: break
        print(f"{a_} → {b_}: " + (f"{sum(EDGES[ei]['len'] for ei in r[1]) / 1000:.1f} km" if r else 'sin ruta'))
    sys.exit()
# ---------- Niveles automáticos (AUTO=1): elige lugares y escribe historias con plantillas ----------
NMAX = int(os.environ.get('EXTRA') or 0); EXTRA = NMAX and len(LEVELS) < NMAX   # EXTRA=8: agrega niveles hasta 8, sin tocar los existentes
if (os.environ.get('AUTO') and not LEVELS) or EXTRA:
    import zlib
    cfg = CONF['cfg']; ALC = cfg['alcalde']; CN = cfg['comuna']
    def kind(p):
        t = p.get('osm', {}); n = p['nombre']
        if p['categoria'] == 'metro': return 'metro'
        if t.get('amenity') == 'marketplace' or n.lower().startswith('feria'): return 'feria'
        if t.get('shop') == 'mall': return 'mall'
        if t.get('amenity') == 'townhall' and 'municipalidad' in n.lower(): return 'muni'
        if t.get('leisure') == 'stadium': return 'estadio'
        if t.get('leisure') == 'park' and re.match(r'(?i)parque ', n): return 'parque'
        if t.get('amenity') == 'place_of_worship' and re.match(r'(?i)(parroquia|iglesia|catedral|santuario|templo)', n) and not re.search(r'(?i)evang|pentec|adventista|testigos|mormón|últimos días|metodista|bautista', n): return 'iglesia'
        if t.get('tourism') in ('museum', 'attraction') or t.get('historic'): return 'icono'
        if p['categoria'] == 'icono' and n.startswith('Estación '): return 'metro'
        return None
    C = {}
    for p in POIS:
        k = kind(p)
        if k not in ('metro', 'muni') and len(p['nombre'].split()) < 2: k = None   # nombres genéricos ('Tren', 'Lincoln')
        if p.get('osm', {}).get('historic') == 'memorial' or p.get('osm', {}).get('memorial'): k = None
        if re.search(r'(?i)cementerio|recuerdo|memorial|sitio de memoria|cárcel|penitenciari|hospital|cesfam|cuartel|comisar', p['nombre']): k = None
        if k and inBB(p['lat'], p['lon']) and p['nombre'] not in C and len(p['nombre']) < 48: C[p['nombre']] = (k, p)
    munis = sorted((n for n, v in C.items() if v[0] == 'muni'), key=lambda n: (not n.startswith('Ilustre'), len(n)))
    for n in munis[1:]: del C[n]
    node_of = {n: near_nodes(*xy(v[1]['lat'], v[1]['lon']), k=3) for n, v in C.items()}
    def dist_from(n):   # Dijkstra completo desde el lugar n → {nodo: m}
        D = {}; pq = []
        for s0 in node_of[n]: D[s0] = 0; pq.append((0, s0))
        heapq.heapify(pq)
        while pq:
            d, u = heapq.heappop(pq)
            if d > D[u] or d > 4200: continue
            for v, L, ei in adj[u]:
                nd = d + EDGES[ei]['len']
                if nd < D.get(v, 1e18): D[v] = nd; heapq.heappush(pq, (nd, v))
        return D
    used = {x for L in LEVELS for x in (L['frm'], L['to'])} if EXTRA else set(); out = []
    h = zlib.crc32(SLUG.encode())
    plan = [('dia', ['feria'] if any(v[0] == 'feria' for v in C.values()) else ['muni', 'mall', 'metro'], ['parque', 'estadio', 'mall', 'icono', 'muni']),
            ('lluvia' if h % 2 == 0 else 'novia', ['metro', 'mall', 'feria', 'icono', 'estadio', 'parque', 'muni'], ['iglesia'] if h % 2 else ['parque', 'estadio', 'icono', 'mall']),
            ('noche', ['muni', 'metro', 'mall', 'estadio', 'feria', 'parque', 'icono'], ['estadio', 'parque', 'mall', 'icono', 'metro'])]
    if plan[1][0] == 'novia' and not any(v[0] == 'iglesia' for v in C.values()): plan[1] = ('lluvia', plan[1][1], ['parque', 'estadio', 'icono', 'mall'])
    if EXTRA:   # catálogo rotativo (tools/niveles/catalogo.json) desde la posición ROT + misión propia + puesto del alcalde
        CATL = json.load(open(os.path.join(BASE, 'tools', 'niveles', 'catalogo.json'), encoding='utf-8')); CATD = {c['id']: c for c in CATL}
        have = {L['id'] for L in LEVELS}; need = NMAX - len(LEVELS)
        esp = [k for k in ('propia', 'puesto') if k not in have and cfg.get('mision' if k == 'propia' else 'escena')]
        haskind = lambda k: any(v[0] == k for v in C.values())
        rot = int(os.environ.get('ROT') or 0); order = CATL[rot % len(CATL):] + CATL[:rot % len(CATL)]
        cat = [c for c in order if c['id'] not in have and all(haskind(k) for k in c['fk'][:1] if k in ('feria', 'iglesia')) and (c['tk'] != ['iglesia'] or haskind('iglesia'))]
        plan = [(k, ['icono', 'parque', 'mall', 'metro', 'muni', 'feria', 'estadio'], ['icono', 'parque', 'estadio', 'mall', 'muni', 'metro']) if k == 'propia' else
                (k, ['feria', 'mall', 'metro', 'estadio', 'parque'], ['muni', 'icono', 'parque', 'mall', 'metro']) for k in esp]
        plan = plan + [('cat:' + c['id'], c['fk'], c['tk']) for c in cat]
    cache = {}
    for slot, fk, tk in plan:
        best = None
        for lo_, hi_ in ((1600, 3200), (1200, 3800), (800, 4200)):
            for fi, kf in enumerate(fk):
                for a_, (ka, pa) in C.items():
                    if ka != kf or a_ in used: continue
                    if a_ not in cache: cache[a_] = dist_from(a_)
                    D = cache[a_]
                    for ti, kt in enumerate(tk):
                        for b_, (kb, pb) in C.items():
                            if kb != kt or b_ in used or b_ == a_: continue
                            d = min((D.get(nb, 1e9) for nb in node_of[b_]), default=1e9)
                            if lo_ <= d <= hi_:
                                sc = fi * 3 + ti * 2 + abs(d - 2300) / 600
                                if best is None or sc < best[0]: best = (sc, a_, b_, d)
            if best: break
        if not best and slot == 'novia':   # sin iglesia a buena distancia → nivel con lluvia
            slot = 'lluvia'; tk = ['parque', 'estadio', 'icono', 'mall']
            for lo_, hi_ in ((1600, 3200), (1200, 3800), (800, 4200)):
                for fi, kf in enumerate(fk):
                    for a_, (ka, pa) in C.items():
                        if ka != kf or a_ in used: continue
                        if a_ not in cache: cache[a_] = dist_from(a_)
                        for ti, kt in enumerate(tk):
                            for b_, (kb, pb) in C.items():
                                if kb != kt or b_ in used or b_ == a_: continue
                                d = min((cache[a_].get(nb, 1e9) for nb in node_of[b_]), default=1e9)
                                if lo_ <= d <= hi_:
                                    sc = fi * 3 + ti * 2 + abs(d - 2300) / 600
                                    if best is None or sc < best[0]: best = (sc, a_, b_, d)
                if best: break
        if not best and EXTRA:   # sin lugares nuevos: reutiliza lugares (cualquier tipo) con un par partida→meta nuevo
            pairs = {(L['frm'], L['to']) for L in LEVELS} | {(o[1], o[2]) for o in out}; nuse = {}
            for L in LEVELS: nuse[L['frm']] = nuse.get(L['frm'], 0) + 1; nuse[L['to']] = nuse.get(L['to'], 0) + 1
            for o in out: nuse[o[1]] = nuse.get(o[1], 0) + 1; nuse[o[2]] = nuse.get(o[2], 0) + 1
            for lo_, hi_ in ((1600, 3200), (1200, 3800)):
                for a_, (ka, pa) in C.items():
                    if ka in ('iglesia',) or (slot.startswith('cat:') and CATD[slot[4:]]['fk'] == ['feria'] and ka != 'feria'): continue
                    if a_ not in cache: cache[a_] = dist_from(a_)
                    for b_, (kb, pb) in C.items():
                        if b_ == a_ or (a_, b_) in pairs or (b_, a_) in pairs: continue
                        if slot.startswith('cat:') and CATD[slot[4:]]['tk'] == ['iglesia'] and kb != 'iglesia': continue
                        d = min((cache[a_].get(nb, 1e9) for nb in node_of[b_]), default=1e9)
                        if lo_ <= d <= hi_:
                            sc = (nuse.get(a_, 0) + nuse.get(b_, 0)) * 2 + abs(d - 2300) / 600
                            if best is None or sc < best[0]: best = (sc, a_, b_, d)
                if best: break
        if not best:
            if EXTRA: continue
            raise SystemExit(f'AUTO: sin par para {slot}')
        _, a_, b_, d = best; used |= {a_, b_}; out.append((slot, a_, b_, round(d)))
        if EXTRA and len(out) >= need: break
    P = cfg.get('prop', '')
    def lv(slot, A, B):
        if slot.startswith('cat:'):
            c = CATD[slot[4:]]; f = lambda t: t.format(A=A, B=B, CN=CN, ALC=ALC)
            L = dict(id=c['id'], name=f(c['name']), frm=A, to=B, cargo=c['cargo'], story=f(c['story']), fin=c['fin'].format(CN=CN) + ' ' + P)
            L.update({k: True for k in ('rain', 'rush', 'feria') if c.get(k)})
            if c['cargo'] == 'especial': L.update(em=c['em'], lab=c['lab'], failmsg=c['fail'])
            return L
        if slot == 'propia':
            m = cfg['mision']; f = lambda t: t.format(A=A, B=B, ALC=ALC)
            return dict(id='propia', name=m['name'], frm=A, to=B, cargo='especial', em=m['em'], lab=m['lab'], failmsg=m['fail'], story=f(m['story']), fin=m['fin'] + ' ' + P)
        if slot == 'puesto':
            e = cfg['escena']; it = list(e['items'])[0]; grito = cfg['mayor'][0]
            return dict(id='puesto', name=f'El puesto de {ALC}', frm=A, to=B, cargo='especial', em=it, lab='MERCADERÍA DEL PUESTO', failmsg='Llegó todo machucado. El alcalde tuvo que cerrar el puesto.',
                story=f'{ALC} instaló su puesto "{e["cartel"]}" en {B} y se le acabó la mercadería. Llévala desde {A}: "{grito}"', fin=f'{it} ¡Puesto abastecido! {P}')
        if slot == 'compl2':
            return dict(id='compl2', name=f'Completos bajo la lluvia en {CN}', frm=A, to=B, cargo='completos', rain=True,
                story=f'Llueve en {CN} y en {B} esperan completos de {A}. La lluvia los enfría el doble: ¡rápido y sin charcos!', fin=f'🌭 ¡Calientitos pese a la lluvia! {P}')
        if slot == 'torta2':
            return dict(id='torta2', name=f'La torta en hora punta de {CN}', frm=A, to=B, cargo='torta', rush=True,
                story=f'Matrimonio en {B} y la torta sale de {A} en plena hora punta. Taco, bocinazos y hoyos: ¡que llegue entera!', fin=f'🎂 ¡Torta entera y novios felices! {P}')
        if slot == 'compl':
            return dict(id='compl', name=f'Completos calientes en {CN}', frm=A, to=B, cargo='completos',
                story=f'El equipo del barrio juega en {B} y encargó completos italianos de {A}. Llévalos calientes: cada hoyo les bota la palta. {ALC} ya pidió uno... sin pagar.',
                fin=f'🌭 ¡Completos calientes y con palta! {P}')
        if slot == 'torta':
            return dict(id='torta', name=f'La torta de {CN}', frm=A, to=B, cargo='torta',
                story=f'La tía cumple 80 en {B} y tú llevas la torta de 3 pisos desde {A}. Cada hoyo y cada choque la desarman. {ALC} promete llegar a cortar la cinta... de la torta.',
                fin=f'🎂 ¡Feliz cumpleaños, tía! {P}')
        if slot == 'michi':
            return dict(id='michi', name=f'Michi sin churu en {CN}', frm=A, to=B, cargo='gato',
                story=f'Un michi se arrancó en {A} y su dueña lo espera en {B} con un churu. Si frenas fuerte o chocas, el michi se asusta... y se escapa.',
                fin=f'😺 ¡Michi en casa y con su churu! {P}')
        if slot == 'feria' or (slot == 'dia' and C[A][0] == 'feria'):
            return dict(id='feria', name=f'Huevos de {A}', frm=A, to=B, cargo='huevos', feria=True,
                story=f'La abuela necesita una docena de huevos de {A} y los espera en {B}. Puestos en la calle, carros de feria y hoyos: ¡los huevos se quiebran! {ALC} anda por ahí haciendo de todo.',
                fin=f'🥚 ¡Huevos sanos para la abuela! {P}')
        if slot == 'dia':
            return dict(id='torta', name=f'La torta de {CN}', frm=A, to=B, cargo='torta',
                story=f'La tía cumple 80 en {B} y tú llevas la torta de 3 pisos desde {A}. Cada hoyo y cada choque la desarman. {ALC} prometió tapar los baches... él mismo.',
                fin=f'🎂 ¡Feliz cumpleaños, tía! {P}')
        if slot == 'lluvia':
            return dict(id='sopa', name=f'Sopaipillas con lluvia en {CN}', frm=A, to=B, cargo='sopaipillas', rain=True,
                story=f'Llueve en {CN}: tiempo de sopaipillas. Llévalas crocantes de {A} a {B} sin que se pongan aguachentas. Ojo con las calles que se anegan.',
                fin=f'🟠 ¡Sopaipillas crocantes! {P}')
        if slot == 'novia':
            return dict(id='novia', name=f'La novia atrasada de {CN}', frm=A, to=B, cargo='novia', rush=True,
                story=f'La novia se quedó dormida en {A}. El novio espera en {B} y se le acaba la paciencia. Hora punta en {CN}: ¡suerte!',
                fin=f'💒 ¡Sí, acepto! {P}')
        return dict(id='noche', name=f'El michi de noche en {CN}', frm=A, to=B, cargo='gato', night=True,
            story=f'De noche, un michi sin churu se escapó a {A} y su dueña lo espera en {B}. Hay pacos por todos lados... y a mitad de camino aparece el JEFE FINAL: el General Bigotón.',
            fin=f'😼 ¡Michi rescatado y General sin medallas! {P}')
    LV_ = [lv(sl, a_, b_) for sl, a_, b_, _ in out]
    for x in out: print('AUTO', x, file=sys.stderr)
    pth = os.path.join(BASE, 'tools', 'niveles', SLUG + '.json'); dj = json.load(open(pth, encoding='utf-8'))
    LV_ = [L for L in LV_ if L['id'] not in ('propia', 'puesto')] + [L for L in LV_ if L['id'] in ('propia', 'puesto')]
    NEW = [{k: v for k, v in L.items() if k not in ('story', 'fin')} for L in LV_]
    if EXTRA:   # el michi de noche (jefe final) queda al final
        old = dj['levels']; nn = [L for L in old if L['id'] == 'noche']; dj['levels'] = [L for L in old if L['id'] != 'noche'] + NEW + nn
        dj['cfg'].setdefault('story', {}).update({L['id']: L['story'] for L in LV_}); dj['cfg'].setdefault('fin', {}).update({L['id']: L['fin'] for L in LV_})
    else:
        dj['levels'] = NEW
        dj['cfg']['story'] = {L['id']: L['story'] for L in LV_}; dj['cfg']['fin'] = {L['id']: L['fin'] for L in LV_}
    json.dump(dj, open(pth, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    CONF['cfg'] = dj['cfg']; LEVELS = dj['levels']
levels = []
for L in LEVELS:
    A = xy(*poi(L['frm'])); B = xy(*poi(L['to']))
    r = None
    for na in near_nodes(*A):
        for nb in near_nodes(*B):
            r = dijkstra(na, nb)
            if r: break
        if r: break
    if not r: raise SystemExit('sin ruta ' + L['name'])
    path, eis = r
    cum = [0]
    for ei in eis: cum.append(cum[-1] + EDGES[ei]['len'])
    total = cum[-1]
    # controles policiales: nodos de la ruta a ~35 % y ~70 % (en calles grandes si se puede)
    ctrl = []
    for f in (0.35, 0.7):
        i = min(range(1, len(path) - 1), key=lambda k: abs(cum[k] - total * f) + (0 if EDGES[eis[k]]['cls'] <= 4 else 150))
        ctrl.append(path[i])
    # arco de partida: el primero de la ruta
    L2 = dict(id=L['id'], name=L['name'], frm=L['frm'], to=L['to'], cargo=L['cargo'], night=bool(L.get('night')), rain=bool(L.get('rain')),
              rush=bool(L.get('rush')), feria=bool(L.get('feria')), start=dict(e=eis[0], dir=1 if EDGES[eis[0]]['a'] == path[0] else -1),
              A=[round(A[0]), round(A[1])], B=[round(B[0]), round(B[1])], goal=nb, ctrl=ctrl, best=round(total))
    L2.update({k: L[k] for k in ('em', 'lab', 'failmsg', 'pacos') if k in L})
    levels.append(L2)
    print(f"{L['name']:24s} {total/1000:4.1f} km  calles: " + ' → '.join(dict.fromkeys(names[EDGES[ei]['name']] for ei in eis)), file=sys.stderr)

# ---------- Exportar compacto ----------
N = [v for p in NODES for v in (round(p[0], 1), round(p[1], 1))]
E = []; P = []
for e in EDGES:
    # puntos intermedios (sin extremos) simplificados: se descartan puntos casi colineales a < 1 m
    mid = [q for q in e['pts'][1:-1]]
    E.append([e['a'], e['b'], e['name'], e['cls'], e['lf'], e['lb'], e['v'], 1 if e['ow'] else 0])
    P.append([v for q in mid for v in (round(q[0], 1), round(q[1], 1))])
seenp = set()
pois = [dict(n=p['nombre'], c=p['categoria'], x=round(xy(p['lat'], p['lon'])[0]), y=round(xy(p['lat'], p['lon'])[1])) for p in POIS if inBB(p['lat'], p['lon']) and p['categoria'] != 'super' and not (p['nombre'] in seenp or seenp.add(p['nombre']))]
cfg = dict(CONF['cfg'])
if 'metro' not in cfg: cfg['metro'] = [p['n'] for p in pois if p['c'] == 'metro']
cfg.setdefault('metroLinea', 'Metro')
data = dict(generated='2026-12-03', cfg=cfg, origin=[LAT0, LON0], names=names, N=N, E=E, P=P, real=REAL, pois=pois, levels=levels)
os.makedirs(os.path.join(BASE, 'data'), exist_ok=True)
out = os.path.join(BASE, 'data', SLUG + '.js')
with open(out, 'w', encoding='utf-8') as fh:
    fh.write('// Generado por tools/build_comuna.py — calles © OpenStreetMap contributors (ODbL); eventos: ver investigacion/comunas/' + SLUG + '.json\n')
    fh.write('window.MAIPU=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('data.js', os.path.getsize(out) // 1024, 'KB', file=sys.stderr)
