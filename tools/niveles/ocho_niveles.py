#!/usr/bin/env python3
"""Deja cada comuna (menos Maipú) con 8 niveles: niveles hechos a mano de la tanda 1 + 5 (o 3) del catálogo rotativo
+ misión propia + puesto del alcalde + michi de noche. Uso: python3 -I tools/niveles/ocho_niveles.py [slug ...]"""
import json, os, re, subprocess, sys
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
TANDA1 = {'cerrillos', 'estacion-central', 'santiago', 'quinta-normal', 'pudahuel', 'padre-hurtado', 'lo-espejo', 'pedro-aguirre-cerda'}
slugs = [s for s in re.findall(r"s:'([a-z-]+)'", open(os.path.join(BASE, 'comunas.js'), encoding='utf-8').read()) if s != 'maipu']
only = set(sys.argv[1:])
for i, s in enumerate(slugs):
    if only and s not in only: continue
    p = os.path.join(BASE, 'tools', 'niveles', s + '.json'); d = json.load(open(p, encoding='utf-8'))
    nn = [L for L in d['levels'] if L['id'] == 'noche']
    d['levels'] = ([L for L in d['levels'] if L['id'] != 'noche'][:2] if s in TANDA1 else []) + nn   # tanda 1: sus 2 niveles hechos a mano
    keep = {L['id'] for L in d['levels']}
    for k in ('story', 'fin'): d['cfg'][k] = {a: b for a, b in d['cfg'].get(k, {}).items() if a in keep}
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, '-I', os.path.join(BASE, 'tools', 'build_comuna.py'), s], env=dict(os.environ, EXTRA='8', ROT=str(i * 5)), capture_output=True, text=True)
    n = len(json.load(open(p, encoding='utf-8'))['levels'])
    print(('OK ' if r.returncode == 0 and n == 8 else 'FALLA ') + s, n, '|', ' / '.join(L['name'] for L in json.load(open(p, encoding='utf-8'))['levels']), '' if r.returncode == 0 else r.stderr[-300:], flush=True)
