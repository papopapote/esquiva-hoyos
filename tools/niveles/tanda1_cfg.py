#!/usr/bin/env python3
"""Parodias y textos de la tanda 1 (decididos con el criterio de investigacion/DECISIONES-PAPOTE.md).
Personajes ficticios: el rasgo cómico se basa en la anécdota/rasgo público anotado en investigacion/comunas/<slug>.json.
Uso: python3 -I tools/niveles/tanda1_cfg.py  → escribe/actualiza el bloque "cfg" de tools/niveles/<slug>.json
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ORDENES_GEN = ['¡Prioridad máxima: multar palomas en la Plaza de Armas!', '¡Todos a contar conos en la avenida!', 'Urgente: revisen si el pasto está muy verde',
               'Vayan a medir la altura de los lomos de toro', '¡Escolten mi maletín, quedó solito!', 'Necesito un informe sobre el color de las micros']

CFG = {
 'cerrillos': dict(prop='🐓', comuna='Cerrillos', alcalde='Alcalde Johnny Gallitez', lema='¡CERRILLOS: TIERRA DE AVIONES Y DE GALLITOS!',
   creditos='Hoyos, obras y encerronas: prensa local (ver investigacion/comunas/cerrillos.json)',
   mayor=['¡Que manden refuerzos! ...para tapar este hoyo', 'Le gané el gallito a Santiago: ¡el Lolla es nuestro!', '¿Alguien puede bajarle el volumen a la toma?', '¡Pido militares hasta para el bingo!'],
   orgullo=['¡Cerrillos: el único aeropuerto con plaza!', 'Aquí aterrizaron los aviones... y el Lolla', 'Si Santiago tiene Lolla, nosotros tenemos MÁS Lolla',
            'Cerrillos: el gallito más gallito de Chile', 'Próxima obra: paso bajo nivel hasta la Luna', '¡Refuerzos para todos, vecinos!']),
 'estacion-central': dict(prop='✂️', comuna='Estación Central', alcalde='Alcalde Pelukín Vallejos', lema='¡ESTACIÓN CENTRAL: AQUÍ PARAN TODOS LOS TRENES!',
   creditos='Hoyos, obras y anegamientos: prensa local (ver investigacion/comunas/estacion-central.json)',
   mayor=['¡Ese cartel NO me representa en absoluto!', '¡Corte de cadenas gratis!', 'Peluquería canina municipal: ¡pase con su quiltro!', 'Aquí no hay carne de perro, vecino: hay anticucho'],
   orgullo=['¡Estación Central: el centro del centro!', 'Todos los buses del país llegan aquí... a saludarme', 'Primera peluquería canina municipal de Chile, ¡guau!',
            'Si el tren no para aquí, no es tren', 'Meiggs tiene de todo, incluso un alcalde', '¡Corté las cadenas y ahora corto la cinta!']),
 'santiago': dict(prop='🐕', comuna='Santiago', alcalde='Alcalde Cuecabordes', lema='¡SANTIAGO: EL CENTRO DE TODO (Y DE LOS TACOS)!',
   creditos='Hoyos, obras y anegamientos: prensa (ver investigacion/comunas/santiago.json)',
   mayor=['¡Un, dos, tres... y vuelta! Ensayando la cueca', 'Mi perro Morochito es jefe de seguridad', '¡Fuera los toldos azules! ...menos el de Morochito', 'Pañuelo arriba, vecinos'],
   orgullo=['¡Santiago: la comuna más capital de Chile!', 'Aquí está La Moneda... y mi pie de cueca', 'Morochito aprobó este hoyo como patrimonio',
            'No bailo con el Presidente: bailo con los vecinos', 'Plaza de Armas: punto cero del taco nacional', '¡Zapateo, zapateo y tapo el hoyo!']),
 'quinta-normal': dict(prop='📄', comuna='Quinta Normal', alcalde='Alcaldesa Licitino', lema='¡QUINTA NORMAL: DE NORMAL NO TIENE NADA!',
   creditos='Hoyos y obras: Chao Baches y prensa (ver investigacion/comunas/quinta-normal.json)',
   mayor=['¿Ese hoyo? Tranquilo: ¡hay una licitación!', 'Lo arreglamos después... después de la licitación', 'Municipio animalista: el hoyo es hogar de un sapito', 'Firmé las bases, falta el oferente'],
   orgullo=['¡Quinta Normal: la quinta más normal del mundo!', 'Aquí está el parque con más museos por metro cuadrado', 'Radal se arregla... en la próxima licitación',
            'Hay un dinosaurio en el Museo: lo licitamos', 'Línea 7 llegando... licitación mediante', '¡Somos verdes, animalistas y licitadores!']),
 'pudahuel': dict(prop='⚽', comuna='Pudahuel', alcalde='Alcalde Ítalo Audaxvo', lema='¡PUDAHUEL: LA PUERTA DE CHILE AL MUNDO!',
   creditos='Obras, anegamientos y encerronas: prensa local (ver investigacion/comunas/pudahuel.json)',
   mayor=['¿Ese fichaje lo pidió el técnico o los representantes?', '¡Golazo de bacheo!', 'Con este charco, el Audax entrena natación', 'Formación 4-4-2: cuatro palas, cuatro escobas y dos conos'],
   orgullo=['¡Pudahuel: aquí aterriza todo Chile!', 'Tenemos aeropuerto y no lo cambiamos por nada', 'Audax campeón y Pudahuel sin hoyos (algún día)',
            'Este hoyo es fuera de juego', 'El VAR revisó el bache: ¡es penal!', 'Primero la comuna, después el Audax... bueno, empate']),
 'padre-hurtado': dict(prop='❗', comuna='Padre Hurtado', alcalde='Alcalde Exclamaciónez', lema='¡¡¡PADRE HURTADO: CONTENTO, SEÑOR, CONTENTO!!!',
   creditos='Hoyos y anegamientos: prensa local (ver investigacion/comunas/padre-hurtado.json)',
   mayor=['¡¡¡Estamos cansados de los hoyos!!!', '¡¡¡Tengo el ADN de la comuna!!!', '¡¡¡¿¿Y el tren cuándo llega??!!!', 'Lo voy a twittear con TRES signos!!!'],
   orgullo=['¡¡¡Padre Hurtado: la mejor comuna del universo!!!', 'Leche fresca y un alcalde con ADN local!!!', 'El tren llega... algún día!!!',
            'Una sola salida, pero qué salida!!!', 'Aquí hasta las vacas gritan con exclamación!!!', '¡¡¡Contento, vecino, contento!!!']),
 'lo-espejo': dict(prop='📊', comuna='Lo Espejo', alcalde='Alcaldesa Planillez', lema='¡LO ESPEJO: REFLEJO DE CHILE (CON PLANILLA)!',
   creditos='Obras, anegamientos y robos: prensa (ver investigacion/comunas/lo-espejo.json)',
   mayor=['Según mi planilla, este hoyo cuesta 3 lucas', 'Fila 14, columna B: ¡hoyo tapado!', 'El bache tiene retorno social positivo', 'Hago la compensación y vuelvo'],
   orgullo=['¡Lo Espejo: la comuna que se mira y se gusta!', 'Todo cuadra en mi Excel, hasta los hoyos', 'Terminal Pesquero: el pescado más fresco de Chile',
            'Si te miras en un charco, ves Lo Espejo', 'Planilla al día, vecinos', 'Economía y bacheo: mi especialidad']),
 'pedro-aguirre-cerda': dict(prop='🩺', comuna='Pedro Aguirre Cerda', alcalde='Doctor Asturreceta', lema='¡PAC: GOBERNAR ES BACHEAR!',
   creditos='Obras, anegamientos y robos: prensa (ver investigacion/comunas/pedro-aguirre-cerda.json)',
   mayor=['Tome dos cuadrillas cada ocho horas', 'Diagnóstico: bache crónico. Receta: asfalto', 'Abra la boca y diga "¡bacheo!"', 'Licencia médica para este hoyo'],
   orgullo=['¡PAC: gobernar es bachear!', 'Lo Valledor: la palta más barata de Chile', 'Aquí el alcalde te atiende y te receta',
            'Este hoyo ya tiene hora al especialista', 'La Victoria: historia pura de Santiago', 'Receta del día: vecinos felices']),
}

for slug, c in CFG.items():
    c.setdefault('ordenes', ORDENES_GEN)
    p = os.path.join(HERE, slug + '.json')
    d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {'levels': []}
    d['cfg'] = dict(d.get('cfg', {}), **c)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(CFG))
