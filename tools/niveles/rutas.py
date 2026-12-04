#!/usr/bin/env python3
"""Etapas ENTRE COMUNAS (pedido del usuario 2026-12-03): une calles, lugares e investigación de 2 comunas vecinas y arma 1 nivel largo
desde el puesto del alcalde de la comuna A hasta el de la comuna B. Aparecen los 2 alcaldes (cfg.alc2).
Uso: python3 -I tools/niveles/rutas.py [ruta-id ...]  → data/ruta-<a>-<b>.js y window.RUTAS en comunas.js"""
import json, os, subprocess, sys, re
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); INV = os.path.join(BASE, 'investigacion'); NIV = os.path.join(BASE, 'tools', 'niveles')
RUTAS = [  # (A, B, nombre, carga, emoji, barra, falla, historia)  {A},{B}=lugares {CA},{CB}=comunas {AA},{AB}=alcaldes
 ('santiago', 'providencia', 'Sopaipillas para la Batalla del Anticucho', 'sopaipillas', None, None, None,
  '{AA} le manda sopaipillas a {AB} para la Batalla del Anticucho. Sales del carrito en {A} y cruzas a {CB} hasta {B}. ¡Que lleguen crocantes!'),
 ('nunoa', 'providencia', 'El café vegano cruza la frontera', 'especial', '☕', 'CAFÉ SIN DERRAMAR', 'Se derramó el café de avena en plena frontera.',
  'Ñuñork exporta café de avena a {CB}. Llévalo de {A} a {B} sin derramar: es un tratado internacional.'),
 ('las-condes', 'vitacura', 'El Conde va por vitaminas', 'especial', '🦇', 'CALMA DEL MURCIÉLAGO', 'El murciélago se arrancó y el Conde quedó sin vitaminas.',
  'El Conde está pálido (más que siempre). Lleva a su murciélago de {A} hasta el bar de vitaminas de {CB} en {B}.'),
 ('la-reina', 'penalolen', 'La corona va a la peña', 'especial', '👑', 'CORONA BRILLANTE', 'Se cayeron las joyas en la cueca.',
  'Su Majestad quiere bailar en la peña de {CB}. Lleva la corona de {A} a {B} sin que se caigan las joyas.'),
 ('recoleta', 'independencia', 'Sandías para el desfile', 'especial', '🍉', 'SANDÍA ENTERA', 'La sandía explotó en pleno desfile.',
  'Recoleta recolectó sandías y {CB} tiene desfile. Llévalas de {A} a {B}: ¡que lleguen enteras!'),
 ('la-florida', 'puente-alto', 'Flores para el puente más alto', 'especial', '💐', 'FLORES FRESCAS', 'Llegaron puros tallos al puente.',
  'La Florida florece y {CB} quiere adornar su puente. Lleva el ramo de {A} a {B}.'),
 ('san-bernardo', 'el-bosque', 'El San Bernardo busca a Caperucita', 'especial', '🐕', 'OLFATO DEL PERRO', 'El perro se distrajo con un completo.',
  'Caperucita se perdió en el bosque de {CB}. El perro rescatista sale de {A} y debe llegar a {B} antes que el lobo.'),
 ('la-granja', 'la-florida', 'Huevos de campo a la florería', 'huevos', None, None, None,
  'Las gallinas de La Granja pusieron huevos para la florería de {CB}. Llévalos de {A} a {B} sin hacer omelette.'),
 ('quinta-normal', 'estacion-central', 'El dinosaurio toma el tren', 'especial', '🦕', 'HUESOS EN ORDEN', 'El dinosaurio quedó desarmado en la estación.',
  'El dinosaurio de Quinta Normal quiere viajar en tren. Llévalo de {A} a {B} sin que se le caigan los huesos (ni lo vendan a luca).'),
 ('pudahuel', 'lo-prado', 'El pudú visita el prado', 'especial', '🦌', 'CALMA DEL PUDÚ', 'El pudú se asustó y se volvió al aeropuerto.',
  'Un pudú de Pudú-ahuel quiere conocer un prado de verdad. Llévalo de {A} a {B} en {CB}.'),
 ('lo-espejo', 'pedro-aguirre-cerda', 'Espejito para el doctor', 'especial', '🪞', 'ESPEJO SIN TRIZAR', 'Se trizó el espejo: 7 años de baches.',
  'El Doctor de {CB} necesita un espejo para revisar gargantas. Lleva el de {A} hasta {B} sin trizarlo.'),
 ('renca', 'quilicura', 'Las letras del cerro con curita', 'especial', '🔤', 'LETRAS COMPLETAS', 'Se perdieron letras: dice "RENCA LA LL...".',
  'A una letra del cerro de Renca se le saltó la pintura. Quilicura tiene curitas. Llévala de {A} a {B}.'),
]
def osm(slug, suf): return json.load(open(os.path.join(INV, 'osm', slug + suf), encoding='utf-8'))
def niv(slug): return json.load(open(os.path.join(NIV, slug + '.json'), encoding='utf-8'))
only = set(sys.argv[1:]); lista = []
for A, B, name, cargo, em, lab, fail, story in RUTAS:
    rid = f'ruta-{A}-{B}'; lista.append((rid, A, B))
    if only and rid not in only: continue
    for suf in ('.json', '.pois.json'):
        els = {}
        for s in (A, B):
            for e in osm(s, suf)['elements']: els[(e['type'], e['id'])] = e
        json.dump({'elements': list(els.values())}, open(os.path.join(INV, 'osm', rid + suf), 'w', encoding='utf-8'))
    ia = json.load(open(os.path.join(INV, 'comunas', A + '.json'), encoding='utf-8')); ib = json.load(open(os.path.join(INV, 'comunas', B + '.json'), encoding='utf-8'))
    inv = dict(ia); inv['comuna'] = f"{ia.get('comuna', A)} → {ib.get('comuna', B)}"
    for k, v in ib.items():
        if isinstance(v, list) and isinstance(ia.get(k), list): inv[k] = ia[k] + v
    json.dump(inv, open(os.path.join(INV, 'comunas', rid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    na, nb = niv(A), niv(B); ca, cb = na['cfg'], nb['cfg']
    import math
    def ll(slug, n):
        for e in osm(slug, '.pois.json')['elements']:
            if e['tags'].get('name') and (n == e['tags']['name'] or n.endswith(e['tags']['name'])): return (e.get('lat') or e['center']['lat'], e.get('lon') or e['center']['lon'])
    lugA = {x for L in na['levels'] for x in (L['frm'], L['to'])}; lugB = {x for L in nb['levels'] for x in (L['frm'], L['to'])}
    cand = []
    for x in lugA:
        for y in lugB:
            p1, p2 = ll(A, x), ll(B, y)
            mal = lambda n: 3 if re.search(r'(?i)market|importac|negocios|comercial|templo|minimarket|bazar|distribu|tienda', n) else (0 if re.search(r'(?i)municipalidad|parque|museo|estadio|plaza|metro|cerro|mercado|vega|barrio|catedral|parroquia|iglesia', n) else 1)
            if p1 and p2: cand.append((abs(math.hypot((p1[0] - p2[0]) * 111, (p1[1] - p2[1]) * 93) - 3.6) + mal(x) + mal(y), x, y))
    cand.sort(); pa, pb = cand[0][1], cand[0][2]
    cfg = {k: v for k, v in ca.items() if k not in ('story', 'fin', 'mision', 'metro', 'metroLinea')}
    cfg.update(comuna=f"{ca['comuna']} → {cb['comuna']}", ruta=1, lema="¡ETAPA ENTRE COMUNAS!",
               creditos=f"Hoyos y obras: prensa (ver investigacion/comunas/{A}.json y {B}.json)",
               alc2={k: cb[k] for k in ('alcalde', 'prop', 'color', 'escena', 'sub', 'efecto', 'mayor', 'orgullo', 'comuna') if k in cb},
               orgullo=ca['orgullo'] + cb['orgullo'], gent=ca.get('gent', ''))
    f = lambda t: t.format(A=pa, B=pb, CA=ca['comuna'], CB=cb['comuna'], AA=ca['alcalde'], AB=cb['alcalde'])
    L = dict(id='ruta', name=name, frm=pa, to=pb, cargo=cargo)
    if em: L.update(em=em, lab=lab, failmsg=fail)
    cfg['story'] = {'ruta': f(story)}; cfg['fin'] = {'ruta': f'🛣️ ¡Etapa cumplida! {ca.get("prop", "")}🤝{cb.get("prop", "")}'}
    json.dump({'levels': [L], 'cfg': cfg}, open(os.path.join(NIV, rid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, '-I', os.path.join(BASE, 'tools', 'build_comuna.py'), rid], capture_output=True, text=True)
    km = re.search(r'(\d+\.\d) km', r.stderr)
    print(('OK ' if r.returncode == 0 else 'FALLA ') + rid, km.group(1) + ' km' if km else '', pa, '→', pb, '' if r.returncode == 0 else r.stderr[-200:], flush=True)
NOM = {s: niv(s)['cfg']['comuna'] for _, a, b in lista for s in (a, b)}
js = 'window.RUTAS = [\n' + ',\n'.join(f" {{s:'{r}', n:'{NOM[a]} → {NOM[b]}', ok:{1 if os.path.exists(os.path.join(BASE, 'data', r + '.js')) else 0}}}" for r, a, b in lista) + '\n];\n'
p = os.path.join(BASE, 'comunas.js'); s = open(p, encoding='utf-8').read(); s = re.sub(r'\nwindow\.RUTAS = \[.*?\];\n', '\n', s, flags=re.S); open(p, 'w', encoding='utf-8').write(s.rstrip('\n') + '\n' + js)
