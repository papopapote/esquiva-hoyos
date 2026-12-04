#!/usr/bin/env python3
"""Cada alcalde (menos Maipú) tiene figura y acción propias: solo Todonovic (Maipú) es musculoso y hace todas las pegas.
efecto: 'selfie' (en vivo: +churus) · 'transito' (detiene a los pacos) · 'escritorio' (anula partes).
Uso: python3 -I tools/niveles/alcaldes_rasgo.py → agrega efecto, color y sub al cfg de tools/niveles/<slug>.json
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = {  # slug: (efecto, color del terno, descripción en la viñeta)
 'cerrillos': ('transito', '#7f8c8d', 'Pide refuerzos para todo: los pacos se quedan esperando sus órdenes.'),
 'estacion-central': ('escritorio', '#8e44ad', 'Corta cadenas, corrige los carteles de la tele y tiene peluquería canina.'),
 'santiago': ('selfie', '#2c3e50', 'Ensaya cueca en redes con Morochito, su perro jefe de Seguridad.'),
 'quinta-normal': ('escritorio', '#16a085', 'A todo responde "hay una licitación". Pero los partes también se licitan.'),
 'pudahuel': ('transito', '#27ae60', 'Hincha del Audax: le cobra fuera de juego hasta a los pacos.'),
 'padre-hurtado': ('selfie', '#c0392b', 'Todo lo anuncia en redes con TRES signos de exclamación!!!'),
 'lo-espejo': ('escritorio', '#2980b9', 'Economista: todo pasa por su planilla, hasta tus partes.'),
 'pedro-aguirre-cerda': ('escritorio', '#ecf0f1', 'El doctor-alcalde: te receta, te da licencia y te anula el parte.'),
 'cerro-navia': ('selfie', '#d35400', 'Discute en vivo en la tele y manda saludos protocolares a todo el mundo.'),
 'lo-prado': ('transito', '#a0522d', 'Defensor de los perritos: se querella contra los pacos que asusten a un quiltro.'),
 'renca': ('escritorio', '#34495e', 'Le saca letras a los carteles... y a los partes.'),
 'quilicura': ('selfie', '#e84393', 'Cada reclamo, un video viral con la autopista de fondo.'),
 'conchali': ('selfie', '#6c5ce7', 'Alcalde-músico: cada aparición es un show en vivo.'),
 'independencia': ('transito', '#2d3436', 'Fiscalizador de fiestas: a los pacos también les cursa multa.'),
 'recoleta': ('escritorio', '#b71540', 'Todo es popular: farmacia popular, óptica popular, anulación de partes popular.'),
 'huechuraba': ('selfie', '#f39c12', 'Graba noticieros con títeres... sin permiso del noticiero.'),
 'providencia': ('escritorio', '#5f27cd', 'Jurado de la Batalla del Anticucho: evalúa pinchos y anula partes.'),
 'nunoa': ('selfie', '#0984e3', 'Fiscaliza con su propio celular. Ojo con las rejas.'),
 'las-condes': ('transito', '#1e3799', '"Si quieren pelear, salgan de Las Condes": echa a los pacos.'),
 'vitacura': ('transito', '#7bed9f', '"¡Sáquela de aquí!": saca de la calle hasta a los pacos.'),
 'lo-barnechea': ('transito', '#576574', 'Pide Metro todo el día: los pacos se quedan esperando la estación.'),
 'la-reina': ('escritorio', '#9b59b6', 'Preside todo: abre sesión, vota y anula partes por unanimidad.'),
 'penalolen': ('escritorio', '#00b894', 'Ganó por 123 votos: recuenta tus partes hasta que den cero.'),
 'macul': ('transito', '#ffffff', 'Alcalde-DT: pita y los pacos se quedan quietos en la pizarra táctica.'),
 'san-miguel': ('escritorio', '#e17055', 'Le cambia el nombre a todo: tu parte ahora se llama "Salesianos".'),
 'san-joaquin': ('selfie', '#fd79a8', 'Alcalde mago: ¡ta-dá! aparecen churus del sombrero.'),
 'la-cisterna': ('selfie', '#e1b12c', 'Defensor del carrito de sopaipillas: te regala una (+churus).'),
 'la-granja': ('escritorio', '#636e72', 'El alcalde que siempre vuelve: "yo ya anulé partes en 1992".'),
 'san-ramon': ('transito', '#2c2c54', '¿Es el verdadero o el impostor? Los pacos no saben a quién obedecer.'),
 'el-bosque': ('selfie', '#ff6b81', 'Carnaval permanente: cotillón, disfraz y transmisión en vivo.'),
 'la-pintana': ('selfie', '#20bf6b', 'Un tuit y es tendencia: te hace viral (+churus).'),
 'la-florida': ('selfie', '#45aaf2', 'Cueca y Backstreet Boys en vivo desde Vicuña Mackenna.'),
 'puente-alto': ('escritorio', '#eb3b5a', '"¿De dónde más saco plata?": te descuenta el parte para ahorrar.'),
 'san-bernardo': ('transito', '#4b6584', 'Divide la calle en Chile A y Chile B: los pacos se quedan en la B.'),
}
for slug, (ef, col, sub) in R.items():
    p = os.path.join(HERE, slug + '.json')
    if not os.path.exists(p): continue
    d = json.load(open(p, encoding='utf-8')); d['cfg'].update(efecto=ef, color=col, sub=sub)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(R))

# Escena característica de la COMUNA junto al alcalde (pedido 2026-12-03): (color del toldo, objetos, cartel, grito)
E = {  # (toldo, objetos, cartel, grito, gorro): juego literal con el nombre de la comuna
 'santiago': ('#d63031', '🟠🟠🌶️', 'SOPAIPILLAS $300', '¡Sopaipillas calientitas, casera!', ''),
 'estacion-central': ('#1e6fd9', '🧦📱🕶️', 'TODO A LUCA', '¡A luca, a luca, llévelo!', ''),
 'cerrillos': ('#a1887f', '⛰️🧗⛰️', 'EXPEDICIÓN A LOS CERRILLOS', '¡Hicimos cumbre en un cerrillo de 2 metros!', '🪖'),
 'quinta-normal': ('#16a085', '🦕👽🐙', 'AQUÍ TODO NORMAL', '¡Circule, circule, aquí todo normal!', ''),
 'pudahuel': ('#27ae60', '🦌🦌🌿', 'PUDÚ-AHUEL', '¡Adopte un pudú, es el emblema!', ''),
 'padre-hurtado': ('#c0392b', '👶🍼🧸', 'PAPÁ DEL AÑO!!!', '¡¡¡Soy padre de toda la comuna!!!', ''),
 'lo-espejo': ('#90caf9', '🪞🪞✨', 'ESPEJITO, ESPEJITO', '¡Espejito, espejito: ¿quién tiene menos hoyos?', ''),
 'pedro-aguirre-cerda': ('#27ae60', '📚✏️🍎', 'GOBERNAR ES BACHEAR', '¡Gobernar es educar... y bachear!', '🎓'),
 'cerro-navia': ('#d35400', '🚀🛸🌌', 'CERRO NAVE-ESPACIAL', '¡Despegamos desde el cerro, vecinos!', '👨‍🚀'),
 'lo-prado': ('#7cb342', '🐄🌼🐑', 'UN PRADO DE VERDAD', '¡Aquí pastan las vacas, como debe ser!', '👒'),
 'renca': ('#34495e', '⛰️🪧🔤', 'RENCA LA _ _ _ _ _', '¡Vendo letras usadas del cartel del cerro!', ''),
 'quilicura': ('#e84393', '🩹🩹🩹', 'QUILI-CURITAS', '¡Le pongo una curita a cada hoyo!', '👩‍⚕️'),
 'conchali': ('#ffd54f', '🐚🏖️🦀', 'PLAYA DE CONCHALÍ', '¡Hay conchitas pero no hay mar!', '🕶️'),
 'independencia': ('#d52b1e', '🎆🇨🇱🥁', '¡INDEPENDÍZATE!', '¡Viva la independencia... de los hoyos!', ''),
 'recoleta': ('#43a047', '♻️🗑️📦', 'RECOLETA RECOLECTA', '¡Recolecto todo, hasta los hoyos!', '🧢'),
 'huechuraba': ('#6d4c41', '🕳️🕳️🕳️', 'HUECO-RABA: COLECCIÓN DE HUECOS', '¡Tenemos el hueco más grande del norte!', ''),
 'providencia': ('#bbdefb', '😇☁️🌈', 'DIVINA PROVIDENCIA', '¡Que la Providencia tape este hoyo!', '😇'),
 'nunoa': ('#6d8a5a', '🚲🥑☕', 'ÑUÑORK · CAFÉ VEGANO', '¡Bájate del auto y súbete a la bici, vecino!', ''),
 'las-condes': ('#4a148c', '🏰🦇🍷', 'CASTILLO DEL CONDE', '¡Bienvenidos a mi castillo... salgan de mi castillo!', '🧛'),
 'vitacura': ('#ffa726', '🍊💊🥤', 'VITA-CURA: VITAMINAS', '¡Vitamina C para la calle!', ''),
 'lo-barnechea': ('#576574', '⛷️🏔️🚠', 'A FARELLONES (SIN METRO)', '¡Teleférico al Metro que no existe!', '🎿'),
 'la-reina': ('#9b59b6', '👑🏰💎', 'SU MAJESTAD LA REINA', '¡Que les corten la... cinta inaugural!', '👑'),
 'penalolen': ('#8d6e63', '🎸🥟🪕', 'PEÑA-LOLÉN FOLCLÓRICA', '¡Una peña con empanadas y guitarreo!', ''),
 'macul': ('#dfe6e9', '⚽🥅📋', 'ESCUELA DE FÚTBOL', '¡Pásala, pásala! ¡Táctica!', ''),
 'san-miguel': ('#e17055', '🐉⚔️🛡️', 'SAN MIGUEL VS. EL DRAGÓN', '¡Derroto al dragón del bache!', '🪖'),
 'san-joaquin': ('#fd79a8', '🎪🐇🎩', 'CIRCO MUNICIPAL', '¡Damas y caballeros, el hoyo invisible!', '🎩'),
 'la-cisterna': ('#29b6f6', '💧🚰💦', 'LA CISTERNA: AGUA PARA TODOS', '¡Llene su bidón, vecino!', ''),
 'la-granja': ('#8bc34a', '🐔🐄🚜', 'LA GRANJA (LITERAL)', '¡Huevos de campo y leche al pie de la vaca!', '👨‍🌾'),
 'san-ramon': ('#2c2c54', '🪞🎭🪞', '¿CUÁL SOY YO?', '¡Yo soy el original, el del espejo es el otro!', ''),
 'el-bosque': ('#2e7d32', '🌲🐺🧺', 'CUIDADO CON EL LOBO', '¡Caperucita, no te vayas por el atajo!', '🔴'),
 'la-pintana': ('#20bf6b', '🎨🖌️🪣', 'LA PINTANA PINTA', '¡Pinto hasta los hoyos de colores!', ''),
 'la-florida': ('#f48fb1', '🌸🌻🌷', 'LA FLORIDA FLORECE', '¡Florcitas para cada bache!', '🌼'),
 'puente-alto': ('#eb3b5a', '🌉🪜🌉', 'EL PUENTE MÁS ALTO', '¡Súbase al puente, se ve hasta la Luna!', '⛑️'),
 'san-bernardo': ('#4b6584', '🐕🛟🍖', 'RESCATE SAN BERNARDO', '¡El perro San Bernardo rescata conductores!', ''),
}
for slug, (col, items, cartel, grito, gorro) in E.items():
    p = os.path.join(HERE, slug + '.json')
    if not os.path.exists(p): continue
    d = json.load(open(p, encoding='utf-8')); c = d['cfg']
    c['escena'] = dict(toldo=col, items=items, cartel=cartel, gorro=gorro)
    c['mayor'] = [grito, grito] + [m for m in c.get('mayor', []) if m not in [x[3] for x in E.values()] and m != grito]   # el grito sale más seguido
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
ROPA = {'nunoa': dict(ropa='sweater', lentes=True, barba=True, color='#6d8a5a')}   # ñuñoíno: suéter de lana, lentes y barba (ver _fuentes_rm.md)
for slug, r in ROPA.items():
    p = os.path.join(HERE, slug + '.json'); d = json.load(open(p, encoding='utf-8'))
    d['cfg']['escena'].update({k: v for k, v in r.items() if k != 'color'}); d['cfg']['color'] = r['color']
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('escenas', len(E))

# Memes reales de cada alcalde, como frase (fuentes en investigacion/comunas/<slug>.json → alcalde.memes, 2026-12-03)
MEME = {
 'santiago': '¡Esto huele mal! ¡Traigan las hidrolavadoras!',
 'estacion-central': '¡Ese GC no me representa en absoluto!',
 'conchali': '¡Señor bache: váyase pa la casa!',
 'independencia': '¡Usted botó basura: multa en vivo!',
 'huechuraba': '¡Miren, ando en skate! ...¡auch!',
 'nunoa': '¡Grabando reel: vecino, eso no se hace!',
 'lo-barnechea': '¿A Farellones con la ruta cerrada? ¡Viven en Narnia!',
 'la-cisterna': '¡Nadie me decomisa el carro de sopaipillas!',
 'la-pintana': '¡Vi este hoyo y se me perdieron 10 lucas!',
 'puente-alto': '¡Impresentable! ...esto va pa los reels',
}
for slug, f in MEME.items():
    p = os.path.join(HERE, slug + '.json'); d = json.load(open(p, encoding='utf-8')); m = d['cfg']['mayor']
    d['cfg']['mayor'] = m[:2] + [f] + [x for x in m[2:] if x != f]
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('memes', len(MEME))

# Gentilicio para los gritos al pasar por un hoyo ("¡Hoyo sanbernardino!", "¡Evento sanbernardino!") — 2026-12-03
GENT = {   # fuente: es.wikipedia.org, ficha 'Gentilicio' (investigacion/comunas/_gentilicios.md, 2026-12-03) [SIN VERIFICAR con BCN]
'santiago': 'santiaguino', 'cerrillos': 'cerrillano', 'estacion-central': 'centralino', 'quinta-normal': 'quintanormalino',
 'pudahuel': 'pudahuelino', 'padre-hurtado': 'padrehurtadino', 'lo-espejo': 'espejino', 'pedro-aguirre-cerda': 'aguirrino',
 'cerro-navia': 'cerronavino', 'lo-prado': 'lopradino', 'renca': 'renquino', 'quilicura': 'quilicurano', 'conchali': 'conchalino',
 'independencia': 'independencino', 'recoleta': 'recoletano', 'huechuraba': 'huechurabense', 'providencia': 'providenciano', 'nunoa': 'ñuñoíno',
 'las-condes': 'condino', 'vitacura': 'vitacurano', 'lo-barnechea': 'barnecheíno', 'la-reina': 'reinino', 'penalolen': 'peñalolino',
 'macul': 'maculino', 'san-miguel': 'sanmiguelino', 'san-joaquin': 'sanjoaquinense', 'la-cisterna': 'cisternino', 'la-granja': 'granjino',
 'san-ramon': 'sanramonino', 'el-bosque': 'bosquino', 'la-pintana': 'pintanino', 'la-florida': 'floridano', 'puente-alto': 'puentealtino',
 'san-bernardo': 'sambernardino'}
for slug, g in GENT.items():
    p = os.path.join(HERE, slug + '.json'); d = json.load(open(p, encoding='utf-8')); d['cfg']['gent'] = g
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('gentilicios', len(GENT))
