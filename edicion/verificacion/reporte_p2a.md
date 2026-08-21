# Verificación visual — Poemas parte 2, págs. 1–27

Verificador: cotejo palabra por palabra contra `assets/extraccion_poemas_p2/images_pdf_exactas/pag_N_img_1.jpeg`
(imágenes byte a byte del PDF) vs `edicion/fuentes/poemas_p2a.json`. Fecha: 2026-08-20.

**Resumen: ✅ 15 · ⚠️ 9 · ❌ 3** — Sin omisiones de versos ni estrofas, sin texto inventado,
sin orden alterado. Folios manuscritos (102, 106, 110, 112, 114, 116, 120, 122, 126, 128) todos
correctos. Firmas y fechas correctas en los 8 poemas. Las 3 discrepancias ❌ son puntuales
(un artículo añadido, una tachadura sin registrar y dos deslices en textos de recortes/imágenes).

## Veredicto por página

| Pág | Folio | Contenido | Estado | Detalle |
|---|---|---|---|---|
| 1 | 102 | La envidia y la hipocresía (I–V) | ✅ | Título, epígrafe, estrofas I–V y notas de OCR verificadas; membrete IDEAL bien descartado |
| 2 | 103 | La envidia... (VI–VIII, firma) | ✅ | Firma "Ramón López", "Quito 22-02-2021" ✓; palabra "desuradas" verificada (ver abajo) |
| 3 | 105 | Imagen «'Armarse' contra la violencia» | ✅ | Descripción y texto del recorte fieles; folio 105 ✓ |
| 4 | 106 | La violencia y la seguridad (I–V) | ✅ | Corrección del autor "Infernal" sobre palabra tachada confirmada; "He/Me he informado" nota media razonable |
| 5 | 107 | La violencia... (VI–IX, firma) | ✅ | "senzato" confirmado en el trazo (corrección "sensata" con nota media es razonable); "Solaridad" con sobrescrito ✓; IX ✓ |
| 6 | — | Collage "¿Qué está pasando con el respeto...?" | ✅ | Tres recortes descritos con fidelidad; texto ✓ |
| 7 | — | Imagen Mitad del Mundo | ✅ | "SEPTIEMBRE 2.022" manuscrito junto al 14 impreso; crédito EFE ✓; pie de foto textual ✓ |
| 8 | 110 | En la mitad del mundo (completo) | ⚠️ | Fiel, salvo detalle: manuscrito "El mundo se mueve constante y, nosotros junto a él" (coma tras "y") — JSON la omite sin nota. Numeral tachado entre III y P.D. bien registrado; P.D. y sabios franceses ✓ |
| 9 | — | Foto celebración 40 aniversario | ✅ | Descripción fiel (pareja, globos dorados "40") |
| 10 | 112 | Los cuarenta (40) años... (I–VI) | ⚠️ | Fiel, salvo: VI v4 manuscrito "sea de Paz" (P mayúscula) → JSON "sea de paz" (el criterio conserva mayúsculas de énfasis, cf. "en Paz" pág. 5); V v4 coma del manuscrito "a la tercera edad, no se sufra" omitida |
| 11 | 113 | Los cuarenta... (VII–X, firma) | ✅ | "Elabor" confirmado en el manuscrito (nota media correcta); "Guayaquil 20-12-2020" ✓ |
| 12 | 114 | Cumpleaños "setenta y ocho" (I–V) | ⚠️ | Fiel, salvo: I v1 el JSON añade coma "un nuevo año, y rodeada" que el manuscrito no trae; J mayúsculas conservadas ✓ |
| 13 | — | Cumpleaños... (VI–VII, firma) + foto "Our Year" | ✅ | "que el tiempo y dios te ha dado" con tachadura menor del autor bien resuelta; foto y descripción ✓ |
| 14 | 116 | Anhelos cumplidos (I–VI) | ✅ | "necedad" reescrito en tinta azul por el autor, bien leído; IDEAL descartado ✓ |
| 15 | 117 | Anhelos... (VII–XI, firma) | ⚠️ | Fiel, salvo: XI v1 manuscrito "quiero dejar, por escrito esta vivencia" — JSON omite la coma; "Bergen - Noruega 04-08-2023" ✓ |
| 16 | — | Foto Edilia y Carlos en Bergen | ✅ | Leyenda fiel (manuscrito "2.024" → JSON "2024", trivial) |
| 17 | — | Imagen revista con cuarteta pegada | ❌ | La portada dice **"2020, NÚMERO 2"**, no "2020. NUMERO 1" como afirma la descripción del JSON. La cuarteta manuscrita pegada sí es textual ✓ |
| 18 | 120 | Viajes - razones y destino (I–VI) | ⚠️ | IV v3–v4: manuscrito parece decir "**Otras** para adquirir" / "Y **otras** por necesidad" (paralelismo con "Unas veces...") — JSON trae "Otros"/"otros" sin nota. Trazo a/o ambiguo: requiere decisión registrada |
| 19 | 121 | Viajes... (VII–IX, firma) | ✅ | **"a esos regiones" confirmado en el manuscrito** (zoom): la decisión "revisar/conservar" del JSON es correcta; "en la rutas" ✓ nota media correcta |
| 20 | 122 | Corrupción: PDVSA... (I–VI) | ❌ | (a) VI v1: manuscrito "publicó, Lista de los cabecillas" — el JSON añade "la" ("publicó la lista") sin nota. (b) IV v4: entre "a" y "chavistas" hay una palabra **tachada por el autor** (aparente "los"); el JSON edita "para derrocar a los chavistas" sin registrar la tachadura. (c) Tachaduras registradas de "padecía"→CRITICARIA (tinta azul) y "parte"→dentro / "administración"→complicidad en: **confirmadas exactamente** ✓. (d) V v3: leo "que **el** fisco" (JSON "al fisco" con nota media que ya declara la ambigüedad) |
| 21 | 123 | Corrupción... (VII–IX, firma) | ⚠️ | Fiel, salvo mayúsculas iniciales: manuscrito "**S**esenta y siete trabajadores" → JSON "sesenta..."; (en II pág. 20 el JSON sí conserva "salió" minúscula, pero III "Sucedió" del manuscrito quedó "sucedió"). "Guayaquil 01-05-24" ✓ |
| 22 | — | Imagen migrante ecuatoriana | ❌ | El recorte dice "come junto a sus **hijas**... esperan ser **trasladadas** en canoa" — JSON (descripción y texto_acompanante) dice "hijos"/"trasladados". El resto del texto es fiel |
| 23 | 126 | Autojuramentación... (I–VI) | ✅ | "asamble Nacional" del manuscrito → "asamblea" correcto; comillas del autor conservadas ✓ |
| 24 | 127 | Autojuramentación... (VII–X, firma) | ⚠️ | Tachadura clave **confirmada**: v. "Para producir gasolina, y Lubricantes ~~necesarios~~ →indispensables" tal como registra la nota ✓. Menor: manuscrito "reino **U**nido" (VII v3) → JSON "reino unido"; "Quito 18-11-22" ✓ |
| 25 | 128 | Bloqueo - sanciones... (I–VI) | ⚠️ | Fiel, salvo mayúsculas: I v3 manuscrito "estados **U**nidos" → JSON "estados unidos"; III v4 "**L**ubricantes" → "lubricantes". "sanciones severas" verificado con zoom (la vocal es 'a') ✓ |
| 26 | 129 | Bloqueo... (VII–IX, firma) + foto supermercado | ✅ | "¿Por qué...?" cierre de interrogación añadido es puntuación mínima aceptable; "cojones y patriotismo" conservado ✓; foto de fila en supermercado fiel |
| 27 | — | Folleto "Cómo hacerle frente a un mundo en crisis" | ✅ | Título, viñetas (Guerras, Epidemias, Desastres naturales, Pobreza, Prejuicios, Crímenes violentos) y párrafos: transcripción íntegra y fiel |

## Discrepancias encontradas

### Gravedad ALTA
Ninguna. No hay versos omitidos, inventados ni reordenados en todo el tramo.

### Gravedad MEDIA

- **Pág 20, poema "Corrupción: PDVSA...", estrofa VI v1**: manuscrito «La fiscalia en su deber, publicó, Lista de los cabecillas» → JSON «...publicó la lista de los cabecillas» → **palabra "la" añadida sin nota** y coma del autor suprimida → propuesta: «La fiscalía en su deber, publicó, Lista de los cabecillas» (o registrar nota si se decide suavizar).
- **Pág 20, estrofa IV v4**: manuscrito «...para derrocar a ▓▓▓ chavistas» con la palabra intermedia (aparente "los") **tachada con tinta por el autor** → JSON «para derrocar a los chavistas» sin nota → si la última voluntad fue suprimir "los", el verso queda «...para derrocar a chavistas»; como mínimo debe registrarse la tachadura con confianza "revisar".
- **Pág 22, imagen (recorte migrante)**: recorte «come junto a sus **hijas**... esperan ser **trasladadas**» → JSON «hijos» / «trasladados» → texto de recorte alterado en género → corregir descripción y texto_acompanante.
- **Pág 17, imagen (portada de revista)**: impreso «2020, NÚMERO 2» → JSON descripcion «2020. NUMERO 1» → dato erróneo → corregir a «2020, NÚMERO 2».
- **Pág 18, poema "Viajes...", estrofa IV v3–v4**: manuscrito se lee más naturalmente «**Otras** para adquirir...» / «Y **otras** por necesidad...» (paralelo a "Unas veces para disfrutar") → JSON «Otros» / «Y otros» sin nota → trazo a/o ambiguo: decidir y registrar con nota (propongo "Otras/otras", confianza media).

### Gravedad BAJA (mayúsculas y comas del autor no conservadas, sin nota)

- **Pág 8, II v1**: manuscrito «se mueve constante y, nosotros junto a él» → JSON omite la coma tras «y».
- **Pág 10, VI v4**: «sea de **P**az» → JSON «de paz» (se conservó "Paz" en pág. 5; inconsistente).
- **Pág 10, V v4**: coma del manuscrito «a la tercera edad, no se sufra» omitida.
- **Pág 12, I v1**: JSON añade coma «un nuevo año, y rodeada» inexistente en el manuscrito.
- **Pág 15, XI v1**: coma del manuscrito «quiero dejar, por escrito» omitida.
- **Pág 21, VII v2**: «**S**esenta y siete» → JSON «sesenta y siete»; **pág 20, III v3**: «**S**ucedió» → «sucedió».
- **Pág 24, VII v3**: «reino **U**nido» → JSON «reino unido».
- **Pág 25, I v3**: «estados **U**nidos» → «estados unidos»; **III v4**: «**L**ubricantes» → «lubricantes».
- **Pág 16, leyenda**: «NORUEGA - 2.024» → JSON «2024» (formato de miles del autor no conservado; trivial).
- **Nota general**: los elementos `imagen` del JSON apuntan a `assets/extraccion_poemas_p2/images/...` (carpeta re-comprimida). Para render puede valer, pero conviene apuntar a `images_pdf_exactas/` o dejar constancia.

## Verificación de tachaduras (capa no tachada = última voluntad)

| Pág | Tachadura | ¿Nota del JSON coincide con lo visto? |
|---|---|---|
| 20 | «padecía» tachado → «CRITICARIA» en mayúsculas, tinta azul, encima | ✅ exacto |
| 20 | «parte» tachado → «dentro» encima; «administración» tachado → «complicidad» + «en»; «y» tachada | ✅ exacto |
| 20 | palabra (¿«los»?) tachada antes de «chavistas» (IV v4) | ❌ **no registrada**; JSON mantiene «los» |
| 21 | «las» tachado en «el jefe de ~~las~~ criptomonedas» | ✅ exacto |
| 24 | «necesarios» tachado en v2 → «indispensables» encima; v1 conserva «necesarios» | ✅ exacto (coincide letra por letra con la nota) |
| 8 | numeral garabateado/tachado entre estrofa III y P.D. | ✅ registrado como línea descartada |

## Palabras que yo leo distinto en el manuscrito

- **Pág 2, «mentes desuradas»** (nota "revisar"): con zoom, el trazo se lee «des-v/u-r-a-das» — compatible con **«desviadas»** escrita con la 'i' sin punto y ligada (el rasgo tras la v parece 'ra', pero "desvradas" no existe). Mantengo la recomendación del JSON: conservar «desuradas» con nota; mi lectura más probable de la intención es «desviadas» (confianza media). Rima y sentido («ya que siempre son amargadas») no desambiguan.
- **Pág 19, «a esos regiones»** (nota "revisar"): zoom confirma **«esos»** — discordancia del propio autor; la decisión de conservar es correcta.
- **Pág 20, V v3**: leo «que **el** fisco no llegara nada»; el JSON editó «al fisco» (nota media existente que ya declara la vocal ambigua — sugiero inclinar a «el», que es lo que se ve).
- **Pág 18, IV v3–v4**: leo «**Otras** / **otras**» donde el JSON tiene «Otros / otros» (ver discrepancias).
- **Pág 5, «senzato»**: confirmo el trazo (vocal final ambigua o/a); la corrección «sensata» por rima con «mata» es razonable y está registrada con confianza media.
- **Pág 4, «amponil»**: confirmo que el autor escribió sin h; la reposición «hamponil» está registrada (media) — correcto.
