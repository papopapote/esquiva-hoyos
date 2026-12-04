# Esquiva Hoyos — Gran Santiago (35 comunas, multiverso de SHILE)

Juego 2D de misiones por **calles reales de Maipú** (con su sentido real): rescata michis, reparte tortas, completos y sopaipillas, esquiva hoyos de verdad y arráncate de pacos que siempre hacen el ridículo.

**Jugar:** https://papopapote.github.io/esquiva-hoyos/ (en iPhone: Safari → Compartir → "Agregar a pantalla de inicio").

## Qué es real
- **Calles, cruces, pistas y velocidades máximas:** OpenStreetMap (© colaboradores de OpenStreetMap, licencia ODbL).
- **55 lugares de interés** (metro, malls, hospitales, Templo Votivo, etc.): OpenStreetMap.
- **Hoyos reales** con dirección: denuncias publicadas por *La Batalla de Maipú* (2025-2026).
- **Obras y desvíos:** Transporte Informa (MTT), Red Movilidad, Municipalidad de Maipú / SERVIU, y cierres vistos en el mapa en vivo de Waze (07-11-2026).
- **Calles que se anegan con lluvia:** catastro de 43 puntos de Senapred (Programa Invierno 2026) + reportes vecinales.
- **Zonas de encerronas/portonazos:** análisis de la Fiscalía Nacional y Carabineros (enlace Vespucio – Ruta 78; horario 20:00–23:00).
- **Tráfico:** simulado, más denso en hora punta y en Av. Los Pajaritos frente a la Plaza (Waze: 12 km/h).

Además de los hoyos reales hay hoyos simulados para que el juego sea entretenido; los reales se marcan como **HOYO REAL** con su fuente.

## Niveles (v2, 2026-11-08)
1. Michi sin churu — Plaza Coronel Santiago Bueras → Mercado de Maipú (1,8 km)
2. La torta de la tía — Mall Arauco Maipú → Boulevard Terrazas (2,4 km)
3. Completos calientes — Metro Santiago Bueras → Estadio Santiago Bueras (2,1 km)
4. La novia atrasada — Boulevard Terrazas → Templo Votivo (2,2 km, hora punta)
5. Sopaipillas con lluvia — Polideportivo Martín Vargas → Parque Tres Poniente (1,6 km, lluvia + Senapred)
6. El michi de noche — Metro Las Parcelas → Puesto de Mando de San Martín (3,2 km, noche)

Cada nivel tiene una barra de carga (susto del michi, torta, calorcito, paciencia del novio, crocancia). Estrellas: 1 por llegar, +1 por llegar bajo la meta de tiempo y +1 si la barra está sobre 50 %.
Pacos: controles policiales en 2 puntos de la ruta; al pasar te persiguen (nombres ACAB, 1312, PACOS QL, Cabo Donut, etc.). Caen en los hoyos, paran por sopaipillas y se pierden; si te pillan, parte de +8 s.

Personajes del estallido 2019 (fuentes en `investigacion/autoridades.md`):
- Aliados: **Negro Matapacos** (lo recoges y muerde a los pacos ~28 s), **Tía Pikachu** (pone a bailar a los pacos), **Pareman** (los hace parar), **Primera Línea** (los pacos rebotan en los escudos).
- Vehículos de Carabineros: **guanaco** (chorro que cruza la calle; niveles 4 y 6) y **zorrillo** (nubes de gas; niveles 3, 5 y 6). También mojan y gasean a los pacos.
- Patrullas en blanco y verde (colores de Carabineros desde 1996). Balizas rojo/azul [SUPUESTO].

**Alcalde Todonovic** (parodia, personaje ficticio): aparece 4 veces por nivel haciendo él mismo las pegas de la muni: tapa hoyos con pala (desaparecen), pinta la calle (pintura fresca = patinazo), corta el pasto, barre, cambia ampolletas (de noche ilumina), dirige el tránsito (detiene a los pacos), atiende en un escritorio en la vereda (anula partes) y transmite en vivo (+churus). Frases de orgullo: "¡Maipú: el mejor país de Chile!".
Aviso en portada: parodia, nombres ficticios, cualquier similitud con personas reales es no intencional.

**Ministro Bagatela, de Temas Poco Importantes** (parodia, ficticio): chiquitito, chistera gigante, monóculo y maletín colosal.
- Decretos absurdos cada ~30 s por 14 s: prohibido doblar a la izquierda (+3 s), hoyos patrimonio (+2 s al pisarlos), pacos a 30 km/h, zigzag obligatorio, churus dobles, cumbia obligatoria, Día de la Bocina.
- Inauguración en plena calle (cinta roja): hay que frenar hasta que corte la cinta; si la rompes, +3 s.
- Órdenes por radio a los pacos ("¡multar palomas!"): dejan de perseguirte un rato.

**Gráfica (desde 2026-11-08 noche): maqueta 2.5D**: cámara inclinada, casas y edificios con altura, ventanas, techos a dos aguas, sombras y autos con volumen. Personajes con rasgos exagerados según su rol (pacos de gorra gigante, bigotón, medallas y donut; Todonovic con casco, capa y brazos extra).

**Jefe final: General Bigotón** (parodia, ficticio) en el nivel 8: furgón enorme que te persigue, pide refuerzos y toma atajos. Pierde una medalla (de 3) cuando cae en hoyos o trampas de tus aliados; si te pilla, +12 s.

**Más (2026-11-08 noche):**
- 2 niveles nuevos: *Huevos de la feria* (feria libre de Av. El Descanso / Longitudinal, con puestos y carros en la calle) y *El Abrazo de Maipú* (5-4-1818, O'Higgins herido hacia el Monumento al Abrazo; los "realistas" andan en patrulla).
- Metro Línea 5 como atajo: cerca de una estación aparece el botón 🚇 (+3 s por estación, los pacos se quedan en el torniquete).
- 5 vehículos: Tico amarillo, colectivo, micro RED, moto delivery y furgón escolar (cambian velocidad, agilidad y cuánto sufre la carga).
- Música: cumbia sintetizada distinta por nivel; más intensa en persecución.

## Ampliación a todo el Gran Santiago (desde 2026-12-03)
Decisión del usuario: las 34 comunas del Gran Santiago (32 de la provincia de Santiago + Puente Alto + San Bernardo; Padre Hurtado se agregó en la tanda 1). 3 niveles por comuna (día · lluvia/hora punta · noche con el Gral. Bigotón). Se publica por tandas.
- Criterios para decidir sin preguntar: `investigacion/DECISIONES-PAPOTE.md` ("Agente Papote": mismo criterio que Maipú).
- Investigación por comuna (alcalde y anécdota cómica de prensa, hoyos, obras, anegamientos, robos, lugares; cada dato con URL): `investigacion/comunas/<slug>.json`; fuentes RM: `_fuentes_rm.md`; avance: `_avance.md`, `_avance2.md`.
- Calles y lugares de OSM por comuna: `investigacion/osm/<slug>.json` y `.pois.json` (Overpass; el nombre "Santiago" trae lugares de otros países → el generador filtra por la caja de la RM).
- Parodias (alcalde, frases, lema) en `tools/niveles/tanda1_cfg.py`; niveles en `tools/niveles/tanda1_niveles.py` → `tools/niveles/<slug>.json`.
- Generar una comuna: `python3 -I tools/build_comuna.py <slug>` → `data/<slug>.js`. Medir rutas candidatas: `TRY="Lugar A|Lugar B;..." python3 -I tools/build_comuna.py <slug>`.
- El juego carga `data/<slug>.js` según `?c=<slug>` (o la última comuna jugada); Maipú sigue en `data.js`. Lista de comunas en `comunas.js` (ok:1 = disponible). Progreso guardado por comuna.
- Prueba: `python3 -m http.server 8765` y `tools/run_bot.sh <slug> [n niveles]` (Chrome headless; el bot esquiva hoyos y autos, mantiene la carga para probar el recorrido).
- Pedido 2026-12-03: calles más anchas (pista 3,3 → 4,4 m) y línea del GPS más gruesa (1,8 → 3,2). Afecta también a Maipú; bot OK en Maipú (3 niveles).
- Hallazgo: casi no se publican hoyos con calle y cruce fuera de Maipú; donde no hay fuente, los hoyos son simulados (igual que en Maipú).


### Cierre 2026-12-03: Gran Santiago completo (35 comunas)
- **En línea:** Maipú + 34 comunas (32 de la provincia de Santiago + Puente Alto, San Bernardo, Padre Hurtado), 3 niveles cada una, todas probadas con el bot (`tools/run_bot.sh <slug>`).
- **Multiverso de SHILE:** portada y aviso dejan claro que son caricaturas ficticias. **Contador:** GoatCounter `esquivahoyos` (sin cookies, ruta por comuna).
- **Alcaldes:** solo Todonovic (Maipú) es musculoso y hace todas las pegas. Los demás tienen terno/banda, una escena literal de su comuna (Caperucita en El Bosque, granjero en La Granja, sopaipillas en Santiago, toldo azul en Estación Central, conde en Las Condes, ñuñoíno con suéter en Ñuñoa...), una sola acción (en vivo / detiene pacos / anula partes) y 2 apariciones por nivel. Datos en `tools/niveles/alcaldes_rasgo.py`.
- **Memes reales** de 12 alcaldes en `investigacion/comunas/<slug>.json` → `alcalde.memes` (con URL; los vistos solo en resumen del buscador van [SIN VERIFICAR]); 10 usados como frase. Excluidos: físico, sexual, salud, personas en situación de calle.
- **Niveles automáticos** (`AUTO=1` en `tools/build_comuna.py`) para la tanda 2: puntos de partida y meta elegidos de los lugares OSM a 1,6–3,2 km. Para cambiar solo textos/parodias sin regenerar el mapa: `python3 -I tools/patch_cfg.py <slug>`.
- **Calles más anchas** (LW 4.4) y línea GPS más gruesa.

**Próximos pasos:** revisar a mano los puntos de partida y meta automáticos para usar lugares más emblemáticos; buscar hoyos reales fuera de Maipú (hoy la mayoría son simulados); monetización opcional (botón de donación, espacio para auspiciador), pendiente de confirmar.


### 2026-12-03 (noche): 8 niveles por comuna y catálogo de 50 misiones
- Cada comuna (fuera de Maipú) tiene 8 niveles: misiones del catálogo rotativo (`tools/niveles/catalogo.py`, 50 misiones; cada una sale en 3–4 comunas) + misión propia de la comuna (`tools/niveles/misiones.py`) + puesto del alcalde + michi de noche (jefe final). La tanda 1 conserva sus 2 niveles hechos a mano.
- Carga nueva `especial` en `index.html`: usa el emoji, la barra y el mensaje de falla de cada misión.
- Regenerar: `python3 -I tools/niveles/ocho_niveles.py [slug ...]` (usa `EXTRA=8 ROT=n` en `build_comuna.py`; si faltan lugares nuevos, reutiliza lugares con un par partida→meta distinto).
- Bot: 34 comunas × 8 niveles OK (272/272).


### 2026-12-03 (noche): Etapas ENTRE COMUNAS
- Modo nuevo (botón "🛣️ ENTRE COMUNAS" en la portada y en la lista de comunas): 12 etapas largas (4–7 km) de una comuna a la vecina, con el alcalde de salida y el de llegada (`cfg.alc2`).
- Se arman con `python3 -I tools/niveles/rutas.py` (une calles/lugares/investigación de las 2 comunas → `data/ruta-<a>-<b>.js` y `window.RUTAS` en `comunas.js`). Extremos: lugares de los niveles de cada comuna a ~3,6 km en línea recta, prefiriendo parques, museos, metro, estadios y munis.
- "¡Hoyo <gentilicio>!" / "¡Evento <gentilicio>!" según la comuna ("maipucino" solo en Maipú).
- Bot: 12/12 etapas OK.
- Pendiente opcional: etapas desde/hacia Maipú (su mapa usa otro generador, `tools/build_data.py`).


### 2026-12-03 (noche): Compartir, desafío del día y ranking
- **📤 Compartir** en la pantalla final: usa el menú de compartir del celular (o copia el texto) con el resultado y el enlace `?c=<comuna>`.
- **📅 Desafío del día:** comuna + nivel elegidos con un hash de la fecha (igual para todos); enlace `?c=<comuna>&reto=AAAA-MM-DD` abre directo el nivel; guarda tu mejor tiempo del día.
- **🏆 Ranking de comunas:** lee el contador público de GoatCounter por comuna. **Requiere activar** en GoatCounter → Settings → "Allow adding visitor counts on your website" (hoy responde 403; mientras tanto muestra "aún no tiene datos").
- Ideas del agente en `investigacion/IDEAS-MEJORAS.md` (28 ideas + 11 problemas).


### 2026-12-03 (noche): Mejoras tanda 1 (ideas del agente)
- ⚙️ Opciones (portada, arriba a la izquierda): viñetas normales/cortas/apagadas (por defecto cortas si el sistema pide menos movimiento), texto grande, modo tranquilo (sin pacos, carga 40 % más resistente), cambiar de pista tocando izquierda/derecha, vibración, gráficos auto/alta/liviana (auto baja la resolución si caen los FPS).
- Cargas especiales con personalidad según su emoji: frágil, se enfría o se impacienta (`PERFIL` en index.html). Tip de falla según la carga.
- Etapas entre comunas: frase final de los 2 alcaldes. Moneda de estrella suena una vez. Textos repetidos corregidos (piano, empanadas de Peñalolén).


### 2026-12-03 (noche): Mejoras tanda 2 (volver a jugar)
- Progreso global en `localStorage` (`eh2_glob`): los churus se guardan entre partidas.
- 🛠️ **Garaje** (pantalla de niveles): 10 pinturas y 8 adornos que se compran con churus.
- 📒 **Mi SHILE:** pasaporte con mapa de las 35 comunas (timbre = 8 niveles; dorado = 24 ★), 20 logros y álbum de alcaldes y decretos. El centro de cada comuna (`la`, `lo`) y su ícono (`window.PROPS`) están en `comunas.js`.
- Enlace directo a un nivel: `?c=<comuna>&n=4`.
- Opciones: copiar o pegar un **código de respaldo** del progreso.


### 2026-12-03 (noche): Mejoras tanda 3 (técnica)
- `sw.js` (service worker, solo en github.io): responde desde el caché y en paralelo baja la versión nueva, así abre rápido y funciona sin señal en las comunas ya jugadas. **Ojo:** los cambios se ven en la *segunda* visita; si un cambio grande rompe la compatibilidad, subir `CACHE` (`eh-v1` → `eh-v2`).
- `manifest.json` + `icon.svg`: se puede "Agregar a pantalla de inicio".
- Gráficos "auto" baja la resolución y la lluvia si caen los FPS (<38 durante 3 s). Caché del ajuste de texto (`TXTFIT`).
- Datos: no se redondean más (GitHub Pages ya los comprime: el más grande descarga 0,49 MB; redondear arriesga calles de largo 0).


### 2026-12-03 (noche): Mejoras tanda 4 (humor y juego)
- 📯 **Bocina** (botón sobre FRENO o tecla H, cada 4 s): frena los autos cercanos y asusta a los pacos, pero estresa al michi y a las cargas impacientes.
- 🚧 **Obra eterna** en los niveles 2, 5 y 8: a mitad de camino se cierra una calle de la ruta y el GPS recalcula. Entrar igual cuesta +3 s.
- 👮 **Misión inversa** "El paco perdido" (nivel 4 de cada comuna, `tools/niveles/inversa.py`; **correrla de nuevo** si se regenera con `ocho_niveles.py`): las patrullas te persiguen "para ayudar".
- 🕳️ Hoyos con apodo (solo los simulados, marcados "(apodo)") y hoyos que crecen si caes 2 veces en el mismo.
- 📻 Radio SHILE (40 titulares) en la presentación de cada nivel. 👷 Don Bache explica lo básico la primera vez.
- 🎖️ Al vencer al General Bigotón eliges a qué se dedica.
- 📤 Compartir ahora adjunta una **tarjeta con imagen** del resultado; en el último nivel de una comuna, desafía a la **comuna vecina**.
- 📸 **Postal** desde la pausa (imagen sin HUD). 📲 **Sticker** del alcalde de tu comuna en Mi SHILE → Álbum.
- Corregido: el viaje en metro decía "LÍNEA 5" en todas las comunas.
- **Pendiente de decisión de Papote:** donación ("Tapa un hoyo") y auspicio local.

## Controles
- **Táctil:** el auto acelera solo. Arrastra el dedo para moverte de pista. En cada cruce aparecen ⬅ ⬆ ➡ con el nombre de la calle; si no eliges, sigue el GPS (que respeta los sentidos). Botón **FRENO** (o dos dedos).
- **Teclado:** ← → pista · ↑ acelerar · ↓ / Espacio frenar · A / W / D girar en el cruce · P pausa · M sonido.

## Regenerar los datos
```
python3 -I tools/build_data.py
```
Lee `investigacion/` y escribe `data.js` (red de 12.973 tramos de OSM, 3.012 de un sentido; ~750 KB).

## Bitácora
- **2026-11-07:** v1 (corredor por rutas fijas, 5 vehículos).
- **2026-11-08:** v2: mundo abierto sobre la red real con sentidos, cámara cercana (auto 3× más grande), 6 misiones como niveles, pacos tontos, tráfico, GPS A*. Probado en Chrome con bot: los 6 niveles se completan. La v1 se respaldó solo en git (commit 08b2982).

- **2026-11-08 (tarde):** pacos más insistentes (más rápidos, menos torpezas, refuerzos tras perderlos, 2 patrullas por control desde el nivel 3), colores de Carabineros, personajes del estallido, guanaco y zorrillo. Bot: los 6 niveles se completan; arreglado un error que mostraba "FALLASTE" vacío al reiniciar.

- **2026-11-30:** viñetas estilo cómic: cuando aparece el alcalde, una patrulla, el General, el ministro (inauguración, decretos y órdenes por radio), el Negro Matapacos o la Tía Pikachu, el juego pasa a cámara lenta, se congela con giro de cámara y lluvia verde estilo Matrix, y el personaje aparece en grande con globo de texto y recuadro de narrador. Dura de 3,4 a 7 s según el texto; se salta tocando la pantalla (o Espacio). Los avisos menores (patrulla de refuerzo, decretos, órdenes) quedan como texto normal si hubo una viñeta hace menos de 6 s, para no cortar el juego a cada rato. El reloj del nivel no corre durante la viñeta. Alcalde Todonovic con chaleco abierto, torso en V y six pack marcado. Probado en Chrome headless (4 viñetas, el reloj se detiene y la cámara vuelve a su lugar).

## Próximos pasos (al 2026-11-30)
- Probar en iPhone las viñetas: si son muchas o muy largas, ajustar duración o la regla de 6 s.
- **Pendiente:** el usuario prueba en iPhone la versión con General, feria, Abrazo, metro, vehículos y música; ajustar dificultad, controles y rendimiento según sus comentarios.
- Ranking de tiempos: descartado por ahora (decisión del usuario, 2026-11-08).
- Solo nombres de parodia.
- Ideas sueltas: más niveles, micros RED como tráfico.
- 30 de los 43 puntos de Senapred siguen sin ubicar en la red.
