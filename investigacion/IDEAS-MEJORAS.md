# Esquiva Hoyos — Ideas y mejoras (agente de ideas, 2026-12-03)

Solo propuestas: no se modificó código ni se publicó nada. Fuentes: lectura de `README.md`, `investigacion/DECISIONES-PAPOTE.md`, `tools/niveles/catalogo.py`, `tools/niveles/misiones.py` y grep en `index.html` (2026-12-03). Sin búsquedas web. Lo no probado en el juego va marcado [SUPUESTO].

## 1. Resumen: las 5 que haría primero
1. **Churus que sirvan para algo** (álbum/garaje): hoy se juntan pero no se guardan ni se gastan (`index.html:1764`, `:1946`; solo se guardan `snd`, `prog`, `comuna`, `veh`). Es el arreglo más barato para que la gente vuelva.
2. **Botón "Compartir" con tarjeta de resultado** (Web Share API + imagen del canvas): el juego vive de que lo pasen por WhatsApp; hoy no existe (`navigator.share`: 0 resultados).
3. **Carga "especial" con personalidad**: las 85 misiones especiales (50 del catálogo + 35 propias) usan la misma física (`index.html:174`, `:492`). Tres perfiles (frágil / se enfría / se impacienta) dan variedad sin tocar mapas.
4. **"Pasaporte de SHILE"**: un timbre por comuna terminada y un mapa del Gran Santiago que se va pintando. Motivo claro para recorrer las 35 comunas.
5. **Modo liviano para celulares viejos + carga más rápida**: hay datos de hasta 1,5 MB por comuna (`data/ruta-la-florida-puente-alto.js`) y no hay service worker. Juego más fluido = más partidas terminadas.

## 2. Ideas

### Diversión / jugabilidad
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| Perfiles de carga especial | 3 perfiles en `catalogo.py`/`misiones.py`: **frágil** (hoyo/choque pesan el doble; piano, tele, espejo), **se enfría o se derrite** (decay alto; helado, pizza, cazuela), **se impacienta** (decay por tiempo y por frenazo; abuela, guagua, mariachis). | Alto | S | Volver a pasar el bot por los 272 niveles para revisar la dificultad. |
| Desvío por "obra eterna" | A mitad del nivel se cierra una calle con cartel "Obra: término 2019" y el GPS recalcula. Usa el A* que ya existe. | Medio | M | Que no deje rutas imposibles con calles de un solo sentido. |
| Hoyo que crece | Hoyos que se agrandan si pasas varias veces por la misma calle ("el hoyo te reconoce"). | Bajo | S | Solo en niveles largos. |
| Bocinazo útil | Botón BOCINA: los autos se corren un poco, los pacos se asustan 1 s y la carga "sensible" (guagua, michi) baja. Es un dilema: ¿tocar o no tocar? | Medio | S | Que no tape el botón FRENO en pantallas chicas. |
| Fin del jefe con elección | Al vencer al Gral. Bigotón eliges qué le pasa: "a escribir memorias", "a dirigir el tránsito en Pajaritos" o "a tapar hoyos con el alcalde". Es solo cosmético, pero se puede compartir. | Medio | S | — |
| Misión inversa | Una vez por comuna: llevas a un paco perdido de vuelta a la comisaría, y los otros pacos te persiguen "para ayudar". | Medio | M | Mantener el tono: pacos tontos, sin violencia. |

### Humor y personajes
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| Duelo de alcaldes en Entre comunas | En las 12 etapas, el alcalde de llegada (`cfg.alc2`) no tiene frase final: la pantalla final usa `ALC`/`ORGULLO` de la comuna de salida (`index.html:46`, `:1950`). Propuesta: un remate a dos voces ("¡Mi comuna tiene menos hoyos!" / "¡La mía los tiene más bonitos!"). | Medio | S | [SUPUESTO] que en las rutas `ALC` es siempre el de salida; revisar con una etapa. |
| Radio pirata de SHILE | Locutor en texto (y sin voz) entre niveles con "noticias" del multiverso: "Bagatela decreta que los hoyos son patrimonio", "Bigotón publica tomo 7 de sus memorias". Rota 40–60 frases. | Medio | S | Revisar que no aludan a personas reales con hechos falsos. |
| Fallas con tip según la causa | Hoy todos los fracasos muestran el mismo tip (`index.html:1956`). Que cada causa tenga su tip y su chiste (michi saltó, se enfrió, te pillaron). | Medio | S | — |
| Hoyos con nombre | Algunos hoyos simulados con apodo vecinal ("El Cráter de la Esquina", "Hoyo Fundador 1998") que se muestran al caer. Los reales mantienen su fuente. | Bajo | S | No confundirlos con hoyos reales: usar otro color de etiqueta. |
| Vecino del tutorial | Un personaje propio (p. ej. "Don Bache, conserje del multiverso") que explica las mecánicas nuevas en una viñeta corta, una sola vez. | Medio | S | Debe aparecer pocas veces: hay que cuidar el límite de viñetas. |

### Retención (volver a jugar)
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| Churus persistentes y garaje | Guardar los churus de todas las partidas (`store`) y desbloquear con ellos pinturas, adornos (antena con banderita, peluche en el tablero) y los vehículos 2–5. | Alto | M | Hoy los 5 vehículos están libres (`index.html:1900`): bloquearlos podría molestar. Mejor dejarlos libres y bloquear solo lo cosmético. |
| Pasaporte de SHILE | Timbre por comuna (3★ en el jefe = timbre dorado) y mapa de las 35 comunas que se va pintando. | Alto | M | Es solo localStorage: se pierde al borrar los datos del navegador. Ofrecer "copiar código de respaldo". |
| Misión del día | Un nivel al azar del día (semilla = fecha), igual para todos, con un modificador (lluvia, decreto fijo, carga frágil). Sin ranking: solo "¿lo lograste hoy?". | Alto | S | Cumple la regla de no hacer ranking de tiempos. |
| Álbum de alcaldes y decretos | Cada viñeta vista se guarda como lámina; cada decreto vivido, como "Diario Oficial de SHILE". | Medio | S | — |
| Logros cómicos | 15–20 logros: "Hoyo-fóbico" (nivel sin hoyos), "Amigo del paco" (que te pille 5 veces), "Turista" (10 comunas). Hoy no hay logros. | Medio | S | — |

### Viralidad / compartir
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| Tarjeta de resultado | Botón COMPARTIR en la pantalla final: imagen del canvas con comuna, estrellas, frase del alcalde y enlace `?c=<slug>`. Usa `navigator.share` y, si no existe, copia el texto. | Alto | S | En iOS, compartir archivos requiere `canShare({files})`; si no se puede, compartir solo el texto. |
| "Mi comuna tiene más hoyos" | Al terminar una comuna: "Desafía a alguien de <comuna vecina>", con enlace directo a la vecina. | Medio | S | — |
| Enlace a un nivel | `?c=slug&n=4` abre directo el nivel 4 (ideal para la Misión del día y para memes). | Medio | S | Respetar los niveles bloqueados o desbloquear solo ese. |
| Postal de la comuna | Captura bonita (sin HUD) con el auto en un lugar emblemático; sirve para historias de Instagram. | Bajo | M | — |

### Monetización liviana (sin pagos obligatorios)
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| "Tapa un hoyo" (donación) | Botón discreto en la pantalla final o en Créditos hacia una página de donación voluntaria. Da un adorno cosmético "Vecino solidario" por honor (sin verificar el pago). | Medio | S | **Requiere decisión de Papote** (cuenta, plataforma y comisión). Ver costos antes. [SUPUESTO] que existen plataformas sin costo fijo. |
| Auspicio local por comuna | Un cartel en la calle (botillería, sanguchería, taller de neumáticos) como "lugar real" pagado por el comercio, marcado AUSPICIO. | Medio | M | Venta manual y fuera del juego. Choca con lo de "solo parodia" si el auspiciador quiere su marca real: hay que decidir la regla. |
| Merch digital gratis | Fondos de pantalla y stickers de WhatsApp de los personajes (parodias propias). Sirve para hacer marca, no para cobrar. | Bajo | S | Que los stickers no sean de personas reales: solo las caricaturas. |

### Calidad técnica / rendimiento en celulares viejos
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| Modo liviano automático | Si los FPS bajan de ~40 durante 3 s: DPR 1 (hoy hasta 2, `index.html:62`), menos lluvia/confeti/NPC y la lluvia Matrix simplificada. | Alto | M | [SUPUESTO] que el cuello de botella es el dibujo; medir en un teléfono gama baja. |
| Service worker + manifest | Caché de `index.html` y de los `data/*.js` jugados: abre más rápido y funciona sin señal (en el metro). Hoy no hay ni service worker ni manifest. | Alto | S | Versionar el caché o la gente se queda con la versión vieja. |
| Datos más livianos | Redondear las coordenadas (p. ej. 5 decimales) y, para las rutas grandes, recortar las calles lejos del corredor. Hoy `data/` pesa 19 MB en 46 archivos y el más grande 1,5 MB. | Medio | M | Volver a pasar el bot después. |
| Cachear el ajuste de texto | `txt()` reduce la fuente con `measureText` en un bucle cada cuadro (`index.html:320`). Guardar el tamaño final por texto. | Bajo | S | [SUPUESTO] que el impacto se nota solo en equipos viejos. |

### Accesibilidad
| Idea | Qué es | Impacto | Esfuerzo | Riesgo o nota |
|---|---|---|---|---|
| Viñetas cortas o apagadas | Opción "viñetas: normal / cortas / no" y respetar `prefers-reduced-motion` (lluvia Matrix y giro de cámara). Hoy no se usa esa preferencia. | Medio | S | El README ya anotaba que habría que probar si son demasiadas. |
| Modo tranquilo | Sin pacos y con la carga más resistente, para niños y abuelos. Da estrellas igual, pero con otro sello. | Medio | S | — |
| Contraste y tamaño | Opción de texto grande en el HUD y de alto contraste en hoyos y charcos (borde blanco). | Medio | S | — |
| Controles por un solo toque | Alternativa a arrastrar: tocar la mitad izquierda o derecha de la pantalla para cambiar de pista. | Medio | S | — |
| Vibración opcional | `navigator.vibrate` corto al caer en un hoyo, apagable (no funciona en iPhone). | Bajo | S | Solo Android. |

## 3. Problemas y fricciones detectados

| # | Dónde | Qué | Sugerencia |
|---|---|---|---|
| 1 | `index.html:1944` | El sonido `SFX.coin()` se llama en cada cuadro mientras `menuT` está en una ventana de 0,1 s: suenan unas 6 monedas por estrella en vez de una [SUPUESTO: no se escuchó]. | Disparar el sonido una sola vez por estrella, con una marca. |
| 2 | `index.html:1764`, `:1946` | Los churus solo se muestran: no se guardan ni se gastan. Para el jugador es un número sin sentido. | Ver "Churus persistentes" arriba. |
| 3 | `index.html:174`, `:492` | Todas las misiones especiales comparten la física de `CARGO.especial`: el helado no se derrite más rápido que el piano. Además, la intro promete cosas ("con cada choque revienta uno", "se marea en las curvas") que el juego no hace distinto. | Perfiles por misión. |
| 4 | `index.html:1956` | El tip de falla es siempre el mismo, y "esquiva los hoyos (los pacos no)" se entiende mal: ¿no hay que esquivar a los pacos? | Un tip por causa de falla, con texto claro. |
| 5 | `index.html:46`, `:1950` | En Entre comunas, la frase final la dice siempre el alcalde de salida [SUPUESTO]. | Alternar o hacer un duelo. |
| 6 | `misiones.py` (Conchalí) | El final "¡Chica ricaaa... digo, show perfecto!" puede leerse con tono sexual, cosa que el criterio excluye. | Cambiar por otra línea de canción o de show. |
| 7 | `catalogo.py` + `misiones.py` | Repeticiones: "Empanadas del domingo" (catálogo) y "Empanadas para la peña" (Peñalolén) usan la misma etiqueta, EMPANADAS CALIENTES; el michi del catálogo puede salir en la misma comuna que el michi de noche; el 🐕 se repite en Santiago y San Bernardo; "suena a bocina" aparece en el piano y en Conchalí. Hay 5 misiones con lluvia (sopa, compl2, cazuela, gas, te) que pueden tocar juntas. | Al rotar, evitar que se repita la carga o el emoji en la misma comuna, y poner un máximo de 2 niveles con lluvia por comuna. |
| 8 | `index.html:5` | `user-scalable=no` impide hacer zoom a quien ve poco. | Aceptable en el juego, pero ofrecer la opción de texto grande. |
| 9 | Sin service worker | Cada visita vuelve a descargar 0,2–1,5 MB, y sin señal el juego no abre. | Service worker. |
| 10 | Datos y progreso | Todo el progreso está en localStorage: en Safari privado o al borrar los datos se pierde sin aviso. | Avisar en Créditos y dar un código de respaldo. |
| 11 | `README.md` | El título dice "Esquiva Hoyos — Maipú" y la sección "Próximos pasos" es del 2026-11-30, aunque ya cubre 35 comunas. | Actualizar el encabezado y los próximos pasos. |
