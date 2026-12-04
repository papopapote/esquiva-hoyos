#!/usr/bin/env python3
"""Misión inversa (una por comuna, nivel 4): llevar a un paco perdido; sus colegas te persiguen "para ayudar".
Reemplaza en el lugar el nivel 4 (del catálogo) sin cambiar su id (para no borrar el progreso) ni su ruta.
Uso: python3 -I tools/niveles/inversa.py  (correr de nuevo si se regeneran los niveles con ocho_niveles.py)"""
import json, os, glob, re
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
STORY = 'Un paco se perdió persiguiendo a un michi y terminó en {A}. Llévalo a {B}, donde lo espera su patrulla. Sus colegas te persiguen... para «ayudar».'
FIN = '👮 ¡Paco devuelto! Te dieron las gracias... y un parte de cortesía.'
n = 0
for p in sorted(glob.glob(os.path.join(BASE, 'tools', 'niveles', '*.json'))):
    slug = os.path.basename(p)[:-5]
    if slug.startswith('ruta-') or slug == 'catalogo': continue
    for f in (p, os.path.join(BASE, 'data', slug + '.js')):
        txt = open(f, encoding='utf-8').read(); js = f.endswith('.js')
        head, body = txt.split('window.MAIPU=', 1) if js else ('', txt)
        d = json.loads(body.rstrip().rstrip(';')) if js else json.loads(body)
        if len(d['levels']) < 8: break
        L = d['levels'][3]
        L.update(name='El paco perdido', cargo='especial', em='👮', lab='PACIENCIA DEL PACO', failmsg='El paco se bajó a pedir indicaciones y se perdió de nuevo.', pacos=True)
        for k in ('rain', 'rush', 'feria', 'night'):
            if k in L: L[k] = False
        d['cfg'].setdefault('story', {})[L['id']] = STORY.format(A=L['frm'], B=L['to'])
        d['cfg'].setdefault('fin', {})[L['id']] = FIN
        out = head + 'window.MAIPU=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ';\n' if js else json.dumps(d, ensure_ascii=False, indent=1)
        open(f, 'w', encoding='utf-8').write(out)
    else: n += 1
print('misión inversa en', n, 'comunas')
