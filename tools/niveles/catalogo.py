#!/usr/bin/env python3
"""Catálogo de ~50 misiones que rotan entre comunas (pedido del usuario 2026-12-03).
Cada una: id, nombre, carga (tipo existente o 'especial' con emoji), flags, lugares de partida/meta preferidos, historia y final.
{A}=partida {B}=meta {CN}=comuna {ALC}=alcalde. Escribe tools/niveles/catalogo.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
X = ['metro', 'mall', 'feria', 'muni', 'icono', 'parque', 'estadio']          # partida genérica
Y = ['parque', 'icono', 'estadio', 'mall', 'muni', 'metro']                    # meta genérica
def m(id, name, cargo, story, fin, em=None, lab=None, fail=None, fk=X, tk=Y, **fl):
    return dict(id=id, name=name, cargo=cargo, story=story, fin=fin, em=em, lab=lab, fail=fail, fk=fk, tk=tk, **fl)
CAT = [
 m('feria', 'Huevos de {A}', 'huevos', 'La abuela necesita una docena de huevos de {A} y los espera en {B}. Puestos en la calle, carros de feria y hoyos: ¡los huevos se quiebran!', '🥚 ¡Huevos sanos para la abuela!', fk=['feria'], feria=True),
 m('novia', 'La novia atrasada de {CN}', 'novia', 'La novia se quedó dormida en {A}. El novio espera en {B} y se le acaba la paciencia. Hora punta en {CN}: ¡suerte!', '💒 ¡Sí, acepto!', tk=['iglesia'], rush=True),
 m('compl', 'Completos para el partido', 'completos', 'Hay partido en {B} y la galería quiere completos de {A}. Se enfrían con el tiempo y con los charcos.', '🌭 ¡Completos calientes y con palta!', tk=['estadio', 'parque', 'icono', 'mall']),
 m('torta', 'La torta de la tía', 'torta', 'La tía cumple 80 en {B} y llevas la torta de 3 pisos desde {A}. Cada hoyo y cada choque la desarman.', '🎂 ¡Feliz cumpleaños, tía!'),
 m('sopa', 'Sopaipillas con lluvia', 'sopaipillas', 'Llueve en {CN}: tiempo de sopaipillas. Llévalas crocantes de {A} a {B}. Ojo con las calles que se anegan.', '🟠 ¡Sopaipillas crocantes!', rain=True),
 m('michi', 'Michi sin churu', 'gato', 'Un michi se arrancó en {A} y su dueña lo espera en {B} con un churu. Si frenas fuerte o chocas, se asusta... y salta del auto.', '😺 ¡Michi en casa y con su churu!'),
 m('compl2', 'Completos bajo la lluvia', 'completos', 'Llueve en {CN} y en {B} esperan completos de {A}. La lluvia los enfría el doble.', '🌭 ¡Calientitos pese a la lluvia!', rain=True),
 m('torta2', 'La torta en hora punta', 'torta', 'Matrimonio en {B} y la torta sale de {A} en plena hora punta. ¡Que llegue entera!', '🎂 ¡Torta entera y novios felices!', rush=True),
 m('helado', 'Helados antes que se derritan', 'especial', 'Hace 34 grados en {CN}. Lleva los helados de {A} a {B} antes de que sean jugo.', '🍦 ¡Heladitos para todos!', '🍦', 'HELADO SIN DERRETIR', 'Llegó una sopa de helado.'),
 m('pizza', 'Pizza familiar', 'especial', 'La familia espera la pizza en {B}. Sale calientita de {A}: si se ladea, el queso se va pa un lado.', '🍕 ¡Pizza perfecta!', '🍕', 'PIZZA CALIENTE', 'Llegó todo el queso en una esquina.'),
 m('marraqueta', 'Marraquetas para la once', 'especial', 'Son las 6 y en {B} no hay pan. Lleva las marraquetas calientitas de {A}.', '🥖 ¡Once con pan calentito!', '🥖', 'PAN CALENTITO', 'El pan llegó duro como ladrillo.', fk=['feria', 'mall', 'metro']),
 m('mote', 'Mote con huesillo', 'especial', 'Lleva el mote con huesillo de {A} a {B} sin derramar ni una gota de jugo.', '🍑 ¡Mote con huesillo al pie!', '🍑', 'MOTE SIN DERRAMAR', 'Se derramó el jugo. Quedó puro mote.'),
 m('pastel', 'Pastel de choclo', 'especial', 'El almuerzo del domingo es en {B} y el pastel de choclo sale del horno en {A}.', '🥧 ¡Pastel de choclo con azuquita!', '🥧', 'PASTEL ENTERO', 'El pastel se dio vuelta.'),
 m('cazuela', 'Cazuela para el frío', 'especial', 'Llueve y hace frío. Lleva la olla de cazuela de {A} a {B} sin derramar el caldo.', '🍲 ¡Cazuela calentita!', '🍲', 'CALDO EN LA OLLA', 'Se derramó el caldo: llegó pura papa.', rain=True),
 m('humitas', 'Humitas de la abuela', 'especial', 'La abuela hizo humitas en {A} y las esperan en {B}. Que no se desamarren.', '🌽 ¡Humitas con tomate!', '🌽', 'HUMITAS AMARRADAS', 'Se desamarraron todas.'),
 m('kuchen', 'Kuchen de la vecina', 'especial', 'La vecina mandó un kuchen de {A} para la reunión de la junta de vecinos en {B}.', '🍰 ¡Kuchen para la junta!', '🍰', 'KUCHEN ENTERO', 'El kuchen quedó como migas.', tk=['muni', 'parque', 'icono']),
 m('empanadas', 'Empanadas del domingo', 'especial', 'Domingo de empanadas: salen de {A} y la familia espera en {B}. Se enfrían rápido.', '🥟 ¡Empanadas calientitas!', '🥟', 'EMPANADAS CALIENTES', 'Llegaron frías. Drama familiar.'),
 m('chori', 'Choripanes del clásico', 'especial', 'Es el clásico en {B}. Los choripanes salen de {A}: ¡rápido, que parte el partido!', '🥪 ¡Choripán y gol!', '🥪', 'CHORIPANES CALIENTES', 'Llegaron fríos y perdimos.', tk=['estadio', 'parque', 'mall'], rush=True),
 m('churrasco', 'Churrascos con palta', 'especial', 'Pedido de churrascos con palta de {A} a {B}. Si saltas un hoyo, la palta se escapa.', '🍔 ¡Churrasco palta-tomate!', '🍔', 'PALTA EN SU LUGAR', 'La palta quedó en el asiento.'),
 m('calzones', 'Calzones rotos', 'especial', 'La tía frió calzones rotos en {A} para el té de {B}. Ojo con el azúcar flor.', '🍩 ¡Calzones rotos para el té!', '🍩', 'AZÚCAR FLOR', 'Se voló todo el azúcar flor.'),
 m('pez', 'El pez dorado', 'especial', 'El pez dorado se cambia de casa: de {A} a {B}. Cada hoyo bota agua de la pecera.', '🐠 ¡Pez feliz en su nueva casa!', '🐠', 'AGUA EN LA PECERA', 'Quedó el pez sin agua. ¡Rápido, una taza!'),
 m('quiltro', 'El quiltro adoptado', 'especial', 'Un quiltro de {A} fue adoptado y su nueva familia lo espera en {B}. Se marea en las curvas.', '🐶 ¡Quiltro con familia nueva!', '🐶', 'CALMA DEL QUILTRO', 'El quiltro se bajó a perseguir una micro.'),
 m('loro', 'El loro que repite todo', 'especial', 'Lleva al loro de {A} a {B}. Ya aprendió a decir "¡hoyo!" y "¡{ALC}!".', '🦜 ¡Loro entregado (y hablando)!', '🦜', 'CALMA DEL LORO', 'El loro se voló gritando "¡hoyooo!".'),
 m('abuela', 'La abuela al bingo', 'especial', 'El bingo de la parroquia empieza en {B} y la abuela está en {A}. Si llega tarde, pierde el cartón ganador.', '👵 ¡BINGO!', '👵', 'PACIENCIA DE LA ABUELA', 'La abuela se fue en micro y te retó.', rush=True),
 m('guagua', 'La guagua dormida', 'especial', 'La guagua por fin se durmió en {A}. Llévala a {B} sin despertarla: cada hoyo es un riesgo.', '👶 ¡Siguió durmiendo!', '👶', 'GUAGUA DORMIDA', '¡Se despertó! Llanto nivel jefe final.'),
 m('hamster', 'El hámster del curso', 'especial', 'El hámster del curso pasa el fin de semana en {B}. Lo recoges en {A}.', '🐹 ¡Hámster de vacaciones!', '🐹', 'CALMA DEL HÁMSTER', 'El hámster se escapó por el tablero.'),
 m('tortuga', 'La tortuga apurada', 'especial', 'La tortuga de la familia tiene hora en {B}. Por primera vez en su vida va apurada.', '🐢 ¡La tortuga más rápida de {CN}!', '🐢', 'CALMA DE LA TORTUGA', 'La tortuga se escondió y no sale más.', rush=True),
 m('pollitos', 'Los pollitos del colegio', 'especial', 'Los pollitos de la clase de ciencias van de {A} a {B}. Pío, pío, ¡cuidado con los baches!', '🐣 ¡Pollitos a salvo!', '🐣', 'POLLITOS TRANQUILOS', 'Los pollitos se arrancaron por la ventana.'),
 m('globos', 'Globos del cumpleaños', 'especial', 'El cumpleaños es en {B} y los globos están en {A}. Con cada choque revienta uno.', '🎈 ¡Fiesta con globos!', '🎈', 'GLOBOS INFLADOS', 'Reventaron todos. Fiesta fome.'),
 m('tele', 'La tele para la final', 'especial', 'La final es hoy y la tele nueva está en {A}. Llévala a {B} sin trizarla.', '📺 ¡A ver la final!', '📺', 'TELE SIN TRIZAR', 'Pantalla trizada: la final se vio en el celular.'),
 m('sillon', 'La mudanza del sillón', 'especial', 'La tía se cambia de casa: el sillón va de {A} a {B} en el techo.', '🛋️ ¡Sillón instalado!', '🛋️', 'SILLÓN ENTERO', 'El sillón perdió un brazo.'),
 m('plantas', 'Las plantas de la vecina', 'especial', 'La vecina se cambió a {B} y sus plantas siguen en {A}. Que no se caiga la tierra.', '🪴 ¡Plantas felices!', '🪴', 'TIERRA EN LA MACETA', 'Llegaron puros palitos.'),
 m('trofeo', 'El trofeo del campeonato', 'especial', 'El equipo del barrio salió campeón. Lleva la copa de {A} a {B} para la celebración.', '🏆 ¡Campeones!', '🏆', 'TROFEO BRILLANTE', 'La copa quedó abollada.', tk=['estadio', 'parque', 'muni']),
 m('piano', 'El piano del colegio', 'especial', 'El acto del colegio es en {B} y el piano viene desde {A}. Cada hoyo lo desafina.', '🎹 ¡Concierto afinado!', '🎹', 'PIANO AFINADO', 'El piano sonó como bocina de micro.'),
 m('maqueta', 'La maqueta del colegio', 'especial', 'La maqueta del sistema solar se entrega hoy en {B}. Está en {A}: ¡que no se caiga Saturno!', '🪐 ¡Nota 7!', '🪐', 'MAQUETA ENTERA', 'Se cayeron los planetas.'),
 m('remedios', 'Los remedios del tata', 'especial', 'El tata necesita sus remedios en {B} a la hora. Están en {A}.', '💊 ¡A tiempo, tata!', '💊', 'A LA HORA', 'Llegaste tarde y el tata te retó.', rush=True),
 m('lentes', 'Los lentes del tata', 'especial', 'El tata dejó los lentes en {A} y no puede leer el diario en {B}.', '👓 ¡El tata ya puede leer!', '👓', 'LENTES SIN RAYAR', 'Los lentes quedaron rayados.'),
 m('chupallas', 'Chupallas para el 18', 'especial', 'Se viene el 18: las chupallas van de {A} a la ramada en {B}.', '👒 ¡Viva Chile!', '👒', 'CHUPALLAS SIN APLASTAR', 'Quedaron aplastadas como sombrero de copa.', tk=['parque', 'estadio', 'muni']),
 m('volantin', 'El volantín', 'especial', 'Hay viento en {B} y el volantín está en {A}. ¡Que no se rompa el papel!', '🪁 ¡Volantín al cielo!', '🪁', 'PAPEL SIN ROMPER', 'Se rompió el volantín. Quedó la pura cola.', tk=['parque', 'estadio']),
 m('arbolito', 'El arbolito de Pascua', 'especial', 'Se viene la Navidad. El arbolito va de {A} a {B} con todos los adornos puestos.', '🎄 ¡Feliz Navidad!', '🎄', 'ADORNOS EN SU LUGAR', 'Se cayeron todos los adornos.'),
 m('panpascua', 'Pan de Pascua', 'especial', 'El pan de Pascua de {A} es para la cena en {B}. Que no se le caigan las frutas confitadas.', '🍞 ¡Pan de Pascua entero!', '🍞', 'PAN ENTERO', 'Quedó en migas.'),
 m('chocolates', 'Chocolates del día del amor', 'especial', 'Hoy es el día del amor. Los chocolates van de {A} a {B} antes de que se derritan.', '🍫 ¡Amor con chocolate!', '🍫', 'CHOCOLATES ENTEROS', 'Se derritieron. Amor líquido.'),
 m('mariachis', 'Serenata con mariachis', 'especial', 'Serenata sorpresa en {B}. Los mariachis van en el auto desde {A} y no pueden llegar tarde.', '🎺 ¡Ay, ay, ay, ay!', '🎺', 'MARIACHIS AFINADOS', 'Llegaron tarde y desafinados.', rush=True),
 m('confort', 'El confort de emergencia', 'especial', 'Emergencia en {B}: se acabó el papel. Lleva el paquete de {A}. ¡Urgente!', '🧻 ¡Emergencia resuelta!', '🧻', 'ROLLOS EN LA BOLSA', 'Se desarmaron los rollos por toda la calle.', rush=True),
 m('gas', 'El balón de gas', 'especial', 'Hace frío y en {B} se acabó el gas. Lleva el balón desde {A}, bien amarrado.', '🔥 ¡Calefacción para todos!', '🔥', 'BALÓN BIEN AMARRADO', 'El balón se soltó y rodó dos cuadras.', rain=True),
 m('frutillas', 'Frutillas del mercado', 'especial', 'Frutillas recién llegadas a {A}. Llévalas a {B} sin machucarlas.', '🍓 ¡Frutillas con crema!', '🍓', 'FRUTILLAS SIN MACHUCAR', 'Llegó mermelada.', fk=['feria', 'mall', 'metro']),
 m('te', 'Tecito para la once', 'especial', 'El termo de té va de {A} a la once de {B}. Llueve: que llegue calientito.', '🫖 ¡Once con té calentito!', '🫖', 'TÉ CALIENTE', 'Llegó frío como granizado.', rain=True),
 m('pruebas', 'Las pruebas corregidas', 'especial', 'El profe corrigió las pruebas en {A} y la reunión de apoderados es en {B}. ¡Que no se vuelen!', '📄 ¡Todos aprobados!', '📄', 'HOJAS ORDENADAS', 'Se volaron las pruebas. Todos con un 7... dicen.', rush=True),
 m('celular', 'El celular olvidado', 'especial', 'Tu primo dejó el celular en {A} y lo necesita en {B}. Le queda poca batería.', '📱 ¡Con 1% de batería!', '📱', 'BATERÍA', 'Se apagó. Tu primo perdió la racha.', rush=True),
 m('bici', 'La bici del cartero', 'especial', 'Al cartero se le pinchó la rueda. Lleva su bici de {A} a {B}.', '🚲 ¡Cartero sobre ruedas!', '🚲', 'BICI SIN PINCHAR', 'Se pinchó la otra rueda.'),
]
assert len({c['id'] for c in CAT}) == len(CAT)
json.dump(CAT, open(os.path.join(HERE, 'catalogo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('catálogo', len(CAT))
