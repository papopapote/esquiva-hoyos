#!/usr/bin/env python3
"""Actualiza solo el bloque cfg (parodia/textos) de data/<slug>.js desde tools/niveles/<slug>.json, sin regenerar el mapa.
Uso: python3 -I tools/patch_cfg.py [slug ...]  (sin argumentos: todas las comunas con data/)"""
import json, os, sys, glob
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
slugs = sys.argv[1:] or [os.path.basename(f)[:-3] for f in glob.glob(os.path.join(BASE, 'data', '*.js'))]
for s in slugs:
    p = os.path.join(BASE, 'data', s + '.js'); head, js = open(p, encoding='utf-8').read().split('window.MAIPU=', 1)
    d = json.loads(js.rstrip().rstrip(';')); cfg = json.load(open(os.path.join(BASE, 'tools', 'niveles', s + '.json'), encoding='utf-8'))['cfg']
    keep = {k: d['cfg'][k] for k in ('metro', 'metroLinea') if k in d['cfg']}; d['cfg'] = dict(cfg, **keep)
    open(p, 'w', encoding='utf-8').write(head + 'window.MAIPU=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('ok', len(slugs))
