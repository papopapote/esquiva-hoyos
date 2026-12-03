#!/usr/bin/env python3
"""Niveles de la tanda 1: 3 por comuna (día · lluvia/hora punta/feria · noche con el Gral. Bigotón).
Los extremos A/B son nombres de lugares de OpenStreetMap (investigacion/osm/<slug>.pois.json).
Uso: python3 -I tools/niveles/tanda1_niveles.py  → escribe "levels", "cfg.story" y "cfg.fin" en tools/niveles/<slug>.json
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
N = {
 'pudahuel': [
  dict(id='compl', name='Completos para el Audax', frm='Feria El Anillo', to='Estadio Modelo de Pudahuel', cargo='completos',
       story='El alcalde armó una pichanga "para analizar el fichaje" y la galería exige completos calientes. Llévalos de la Feria El Anillo al Estadio Modelo antes de que se enfríen.',
       fin='🌭 ¡Completos calientes y comentario técnico del alcalde!'),
  dict(id='sopa', name='Sopaipillas al parque inundable', frm='Mall Chino', to='Parque Claudio Arrau', cargo='sopaipillas', rain=True,
       story='Llueve en Pudahuel y el Parque Claudio Arrau hace lo que mejor sabe: inundarse. Lleva sopaipillas crocantes desde el Mall Chino. Ojo con los charcos.',
       fin='🟠 ¡Sopaipillas crocantes en el parque inundable!'),
  dict(id='noche', name='El michi hincha del Audax', frm='Ilustre Municipalidad de Pudahuel', to='Laguna Sur', cargo='gato', night=True,
       story='De noche, el michi verde del alcalde (hincha del Audax, obvio) se escapó de la Muni y su dueña lo espera en Laguna Sur. A mitad de camino aparece el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi en casa y General sin medallas!'),
 ],
 'padre-hurtado': [
  dict(id='torta', name='La torta con exclamación!!!', frm='Plaza Padre Hurtado', to='Parque Las Compuertas', cargo='torta',
       story='El alcalde cumple años y quiere su torta "¡¡¡YA!!!". Llévala de la Plaza al Parque Las Compuertas. Cada hoyo la desarma, y él lo va a twittear con tres signos de exclamación.',
       fin='🎂 ¡¡¡Feliz cumpleaños, alcalde!!!'),
  dict(id='novia', name='La novia del tren que no llega', frm='Estación Padre Hurtado', to='Terminal de Buses Servi Expres', cargo='novia', rush=True,
       story='La novia esperó el tren a Santiago... que todavía no llega. Ahora es hora punta y el novio la espera en el Terminal de Buses para arrancarse de luna de miel. ¡Suerte con el taco de la única salida!',
       fin='💒 ¡Sí, acepto!!! (el tren sigue sin llegar)'),
  dict(id='noche', name='El michi de la Muni', frm='Ilustre Municipalidad de Padre Hurtado', to='Laguna del Sol', cargo='gato', night=True,
       story='El michi de la Muni se escapó por la ventana y lo esperan en Laguna del Sol. De noche hay patrullas... y aparece el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡¡¡Michi rescatado!!!'),
 ],
 'santiago': [
  dict(id='compl', name='Completo italiano para Morochito', frm='Mercado Central de Santiago', to='Barrio Lastarria', cargo='completos',
       story='Morochito, el perro jefe honorario de Seguridad, tiene antojo de completo italiano. Llévalo calientito del Mercado Central a Lastarria, donde el alcalde ensaya su pie de cueca.',
       fin='🌭 ¡Morochito feliz! El alcalde celebró con un zapateo'),
  dict(id='novia', name='La novia de la Catedral', frm='Metro Los Héroes', to='Catedral Metropolitana de Santiago de Chile', cargo='novia', rush=True,
       story='La novia salió del Metro Los Héroes en plena hora punta y el novio la espera en la Catedral. Alameda con taco, desvíos y pacos: ¡que no se arranque el novio!',
       fin='💒 ¡Sí, acepto! (y pie de cueca a la salida)'),
  dict(id='noche', name='El michi del Santa Lucía', frm='Barrio Brasil', to='Cerro Santa Lucía', cargo='gato', night=True,
       story='De noche, un michi del Barrio Brasil quiere ver la ciudad desde el Cerro Santa Lucía. Morochito ladra, los pacos persiguen... y aparece el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi en el cerro y General sin medallas!'),
 ],
 'cerrillos': [
  dict(id='feria', name='Huevos para el Lolla', frm='Feria Modelo Aeropuerto', to='Parque Bicentenario Cerrillos', cargo='huevos', feria=True,
       story='El alcalde le ganó el gallito a Santiago y el Lolla es suyo: ahora quiere huevos de la Feria Modelo Aeropuerto para el backstage del Parque Bicentenario. Esquiva puestos, carros y hoyos: ¡se quiebran!',
       fin='🥚 ¡Huevos sanos para el Lolla! «¡Gallito ganado!»'),
  dict(id='sopa', name='Sopaipillas con aterrizaje forzoso', frm='Ilustre Municipalidad de Cerrillos', to='Centro Nacional de Arte Contemporáneo de Los Cerrillos', cargo='sopaipillas', rain=True,
       story='Llueve sobre el ex aeródromo y el alcalde pidió refuerzos... de sopaipillas. Llévalas crocantes desde la Muni al Centro de Arte Contemporáneo. Ojo con los charcos.',
       fin='🟠 ¡Sopaipillas crocantes con aterrizaje perfecto!'),
  dict(id='noche', name='El michi aviador', frm='Metro Cerrillos', to='Parque Bicentenario Cerrillos', cargo='gato', night=True,
       story='De noche, un michi se subió a la Línea 6 creyéndose piloto. Llévalo del Metro Cerrillos al Parque Bicentenario. A mitad de camino aparece el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi aterrizado y General sin medallas!'),
 ],
 'estacion-central': [
  dict(id='michi', name='El michi va en tren', frm='Metro Ecuador', to='Estación Alameda', cargo='gato',
       story='Un michi del Metro Ecuador quiere tomar el tren en la Estación Alameda (dice que no es perro y no quiere ir a la peluquería canina municipal). Cada hoyo lo asusta: si se asusta mucho, ¡salta del auto!',
       fin='😻 ¡Michi a bordo! «Ese cartel no me representa»'),
  dict(id='sopa', name='Sopaipillas de Meiggs', frm='Comunidad Centro Comercial Persa Estación', to='Museo Artequin', cargo='sopaipillas', rain=True,
       story='Llueve en Estación Central y en el Persa Estación salieron sopaipillas recién fritas. Llévalas crocantes al Museo Artequin. Charcos, buses y pasos bajo nivel: ¡ojo!',
       fin='🟠 ¡Sopaipillas crocantes en el Artequin!'),
  dict(id='noche', name='El michi de la USACH', frm='Metro Universidad de Santiago', to='Estadio Las Rejas', cargo='gato', night=True,
       story='De noche, el michi mascota de la USACH se fue de carrete y lo esperan en el Estadio Las Rejas. Pacos, guanaco... y el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi universitario rescatado!'),
 ],
 'lo-espejo': [
  dict(id='feria', name='Huevos con planilla', frm='Feria La Habana', to='Parque Violeta Parra', cargo='huevos', feria=True,
       story='La alcaldesa calculó en su planilla que el picnic del Parque Violeta Parra necesita exactamente 12 huevos de la Feria La Habana. Si se quiebra uno, ¡no cuadra el Excel!',
       fin='🥚 ¡12 huevos, 0 quebrados: la planilla cuadra!'),
  dict(id='sopa', name='Sopaipillas del Metrotren', frm='Estación Lo Espejo', to='Parque Las Américas', cargo='sopaipillas', rain=True,
       story='Llueve y se anegan los pasos bajo nivel. Lleva sopaipillas crocantes de la Estación Lo Espejo al Parque Las Américas sin que se pongan aguachentas.',
       fin='🟠 ¡Sopaipillas crocantes, retorno social positivo!'),
  dict(id='noche', name='El michi del estadio', frm='Ilustre Municipalidad de Lo Espejo', to='Estadio Clara Estrella', cargo='gato', night=True,
       story='De noche, el michi de la Muni se arrancó al Estadio Clara Estrella. Hay patrullas por todos lados... y aparece el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi en casa! (anotado en la planilla)'),
 ],
 'pedro-aguirre-cerda': [
  dict(id='feria', name='Huevos de Lo Valledor', frm='Mercado Mayorista Lo Valledor', to='Estadio Corvi', cargo='huevos', feria=True,
       story='El Doctor Asturreceta recetó "un huevo diario" a todo el Estadio Corvi. Llévalos del Mercado Lo Valledor entre puestos, carros y paltas voladoras.',
       fin='🥚 ¡Receta cumplida: huevos sanos!'),
  dict(id='sopa', name='Sopaipillas al parque inundable', frm='Metro Lo Valledor', to='Parque Inundable Víctor Jara', cargo='sopaipillas', rain=True,
       story='Llueve y el Parque Inundable Víctor Jara cumple su función. Lleva sopaipillas crocantes desde el Metro Lo Valledor sin que se pongan aguachentas.',
       fin='🟠 ¡Sopaipillas crocantes! Receta: dos cada ocho horas'),
  dict(id='noche', name='El michi del doctor', frm='Ilustre Municipalidad de Pedro Aguirre Cerda', to='Portal Ochagavía', cargo='gato', night=True,
       story='De noche, el michi del doctor-alcalde se escapó con el estetoscopio y lo esperan en el Portal Ochagavía. Pacos, zorrillo... y el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi rescatado y dado de alta!'),
 ],
 'quinta-normal': [
  dict(id='torta', name='La torta licitada', frm='Ilustre Municipalidad Quinta Normal', to='Parque de la Familia', cargo='torta',
       story='La torta del cumpleaños del Parque de la Familia se licitó, se adjudicó y por fin salió de la Muni. Llévala entera: cada hoyo de Radal la desarma ("hay una licitación para eso").',
       fin='🎂 ¡Torta entregada! (sin licitación)'),
  dict(id='sopa', name='Sopaipillas de la Gruta', frm='Metro Gruta de Lourdes', to='Parque Lo Franco', cargo='sopaipillas', rain=True,
       story='Llueve en Quinta Normal: tiempo de sopaipillas. Llévalas crocantes del Metro Gruta de Lourdes al Parque Lo Franco. Ojo con los charcos y las obras de la Línea 7.',
       fin='🟠 ¡Sopaipillas crocantes! Licitación aprobada'),
  dict(id='noche', name='El michi animalista', frm='Estadio Esparta', to='Metro Gruta de Lourdes', cargo='gato', night=True,
       story='De noche, el michi del municipio animalista se escapó al Estadio Esparta. Llévalo al Metro Gruta de Lourdes. Pacos, guanaco... y el JEFE FINAL: el General Bigotón.',
       fin='😼 ¡Michi animalista rescatado!'),
 ],
}
only = sys.argv[1:] or list(N)
for slug in only:
    p = os.path.join(HERE, slug + '.json'); d = json.load(open(p, encoding='utf-8'))
    d['levels'] = [{k: v for k, v in L.items() if k not in ('story', 'fin')} for L in N[slug]]
    d['cfg']['story'] = {L['id']: L['story'] for L in N[slug]}
    d['cfg']['fin'] = {L['id']: L['fin'] for L in N[slug]}
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', only)
