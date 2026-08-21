# Verificación visual — Poemas parte 2B, págs. 43–57

Verificador de fidelidad editorial. Cotejo página por página de
`edicion/fuentes/poemas_p2b.json` contra las imágenes exactas
`assets/extraccion_poemas_p2/images_pdf_exactas/pag_N_img_1.jpeg` (nivel 1 de la
jerarquía de fuentes). Fecha: 2026-08-20.

## Veredicto por página

| Pág | Folio | Contenido | Estado | Detalle |
|---|---|---|---|---|
| 43 | 145 | Miranda EEUU/Europa XII–XIII + firma + Hoja de vida (inicio) | ✅ | Estrofas, firma y fecha (Guayaquil 28-03-2.023) fieles. 12 primeras líneas de la cronología cotejadas una a una: fieles. "IDEAL" al pie correctamente eliminado. |
| 44 | 146 | Hoja de vida (resto) + 3 líneas de cierre | ✅ | 11 filas restantes fieles; tachadura de "VENEZUELA" en fila Diciembre/1813 confirmada; 3 líneas de cierre exactas ("ARCO DEL TRIUNFO" DE PARIS incluido). |
| 45 | 147 | Expedición libertaria I–V + epígrafe | ✅ | Título, epígrafe y estrofas fieles. Enmienda del autor confirmada (ver casos). Leve: I.1 manuscrito "estados Unidos" (U mayúscula) → JSON "unidos". |
| 46 | 148 | Expedición libertaria VI–XI | ⚠️ | Texto fiel en sustancia. Leves: VI.1 manuscrito "declarada la indipendencia" → JSON "declarado la independencia" (ajuste gramatical no registrado en notas); VI.2 enmienda del autor "Francia (tachado) → LONDRES" aplicada correctamente pero SIN nota (la análoga de pág. 45 sí la tiene). IX.1 "pertechos"→"pertrechos" ok (ortografía estándar). |
| 47 | 149 | Expedición libertaria XII–XIII + firma | ✅ | Fiel. El año de la datación está sobrescrito por el autor (2022→2023); JSON toma la capa corregida "14-07-2023": correcto. Leve: XIII.3 manuscrito "Sus restos" → JSON "sus restos". IDEAL eliminado con nota OK. |
| 48 | 150 | Imagen collage bélico | ✅ | Descripción exacta (soldado sobre ruinas + tanque sobre rostros de refugiados). Folio 150 OK. Sin texto acompañante OK. |
| 49 | 151 | Europa: guerras I–VI | ✅ | Fiel. "SERVIA" confirmado literal (ver casos). "servía" (III.4) y "valla→vaya" confirmados. Leves de mayúsculas: II.3 "Sometiendolos", IV.2 "La primera", VI.3 "Siendo" → JSON en minúscula; V.4 coma del manuscrito → ";" en JSON. |
| 50 | 152 | Europa: guerras VII–IX + firma | ⚠️ | IX.3: el JSON omite la "y" de la capa corregida del autor (ver discrepancia 1). VIII.2 manuscrito "el PLan" → JSON "el Plan" (leve). Firma y "Bergen - Noruega 22-07-2023" OK. |
| 51 | 153 | Recorte LA ATALAYA | ✅ | Todo lo transcrito coincide con lo legible (titular, cita de Amina Mohammed exacta, tres secciones, "LA ATALAYA" al pie). Leves: omite "de todo el mundo" (114 millones de personas de todo el mundo) sin elipsis; no se registran los subrayados a lápiz del autor en "Problemas de salud…". |
| 52 | 154 | Recorte "Un mundo sin guerras ES POSIBLE" | ✅ | Texto exacto; descripción (mujer abrazando a su hija entre escombros) exacta. |
| 53 | 155 | Europa: desarrollo I–VI | ✅ | Título y 6 estrofas fieles; notas (Hablábamos, repercusión/extensión, IDEAL) confirmadas. |
| 54 | 156 | Europa: desarrollo VII–VIII + firma + imagen | ✅ | Fiel. "batuta" legible en manuscrito. "Bergen-Noruego 31-08-2023" confirmado tal cual (nota OK). Imagen del taller al pie OK. Leve: VIII.3 "Siendo" → "siendo". |
| 55 | 157 | Yucatán: título, epígrafe, I–IV | ⚠️ | Manuscrito "ciudad de Mejico" (I.1) y "estado Mejicano" (epígrafe y II.4) → JSON los moderniza a "México/Mexicano" sin nota (ver discrepancia 2). Resto fiel; IDEAL eliminado OK. |
| 56 | 158 | Yucatán V–VIII + firma | ✅ | Fiel, incluida la fórmula "(91x4 = 364+1 = 365)". Datación "Ciudad de Mejico 22-07-1971" OK. Leve: VII.4 el manuscrito parece leer "Jean Joques Rivard", no "Jaques" (ver discrepancia 3). |
| 57 | — | Recorte "Fenómeno astronómico en México" | ✅ | Titular, caja "52 AÑOS…" y pasajes citados coinciden con el recorte. Leve: el pie de foto "México. Personas visitan la pirámide para recibir la energía solar." no fue transcrito. |

Balance: 12 ✅ · 3 ⚠️ · 0 ❌

## Discrepancias

Orden de gravedad: media → baja. Ninguna alta.

1. **Pág. 50, "Europa: guerras — imperios y colonias", estrofa IX, v.3** —
   manuscrito (capa no tachada): el autor tachó un tramo ilegible y sobrescribió
   claramente "y JAPON," → JSON: "En europa, china, JAPON, dejando miles
   incapacitados" → gravedad media (omisión de una palabra de la capa
   corregida) → corrección propuesta: "En europa, china, y JAPON, dejando
   miles incapacitados" + nota registrando la tachadura del autor.

2. **Pág. 55, "Zona arqueológica de Yucatán", epígrafe + estrofas I y II** —
   manuscrito: "ciudad de Mejico" (I.1), "estado Mejicano" (epígrafe y
   II.4) → JSON: "México" / "Mexicano" → gravedad media (modernización de la
   grafía del autor, sin nota, e inconsistente con la propia decisión del JSON
   de conservar "Ciudad de Mejico" en la datación de pág. 56) → corrección
   propuesta: conservar "Mejico/Mejicano" en verso y epígrafe, o al menos
   registrar la normalización en notas con su razón.

3. **Pág. 56, estrofa VII, v.4** — manuscrito: se lee "Jean Joques Rivard"
   (la vocal parece "o") → JSON: "Jean Jaques Rivard" con nota que afirma
   conservar la grafía del autor → gravedad baja → verificar la lectura
   Joques/Jaques con el manuscrito físico; dato de apoyo: el recorte de la
   pág. 57 imprime "Jean Jacques Rivard".

4. **Pág. 46, estrofa VI, v.1** — manuscrito: "cuando ya se habia declarada
   la indipendencia" → JSON: "declarado la independencia" → gravedad baja →
   "indipendencia→independencia" es ortografía inequívoca; "declarada→declarado"
   es ajuste gramatical que convendría registrar en notas (o confirmar lectura).

5. **Pág. 46, estrofa VI, v.2** — enmienda del autor "fueron enviados a
   Francia (tachado) → LONDRES" (reescritura encima): el JSON aplica bien
   la capa corregida ("LONDRES") pero sin nota, a diferencia del caso
   análogo de pág. 45 → gravedad baja → añadir nota de enmienda.

6. **Pág. 50, estrofa VIII, v.2** — manuscrito: "no sea el PLan" (P y L
   mayúsculas de énfasis) → JSON: "el Plan" → gravedad baja → considerar "PLan"
   o "PLAN" para conservar el énfasis del autor.

7. **Pág. 51, texto_acompanante (LA ATALAYA)** — omite "de todo el mundo" en
   la cifra de 114 millones sin marcar elipsis; no consta que el autor subrayó
   a lápiz el pasaje "Vivir bajo amenaza de guerra… servicios médicos es
   limitado" (marca de lectura del autor) → gravedad baja → añadir "de todo el
   mundo" y, opcionalmente, mencionar el subrayado en la descripción.

8. **Mayúsculas iniciales de verso (global, gravedad baja)** — casos donde el
   JSON baja a minúscula una mayúscula inicial del manuscrito: p45 I.1
   "estados Unidos"→"unidos"; p47 XIII.3 "Sus"→"sus"; p49 II.3
   "Sometiendolos"→"sometiéndolos", IV.2 "La primera"→"la primera", VI.3 y
   p54 VIII.3 "Siendo"→"siendo". No alteran el relato; conviene unificar el
   criterio (los criterios piden conservar mayúsculas/minúsculas del autor).

Texto inventado: no se detectó. Orden de estrofas y versos: correcto en
las 15 páginas. Números de estrofa: correctos (p43: XII–XIII; p45–47: I–XIII;
p49–50: I–IX; p53–54: I–VIII; p55–56: I–VIII). Firmas y fechas: todas presentes
y fieles. Folios manuscritos 145–158 confirmados (145–150, 151, 152, 155, 156,
157, 158 legibles; 153–154 cubiertos por los recortes, como indica el JSON).

## Casos "revisar" — resolución visual

1. **Cronología de Miranda (págs. 43–44, "HOJA DE VIDA")** — RESUELTO ✅.
   Las 23 filas y las 3 líneas de cierre del JSON se cotejaron una a una contra
   las imágenes: todas existen, en el mismo orden y con el mismo texto
   (incluidos "George Washinton" sin g, "Reina catalina" en minúscula,
   "ESTAD. UNIDOS", fechas "1.771/1.780/1.785/1.786/1.791", "30-7-1812",
   "04-07-1813", "Julio/1816"). La tachadura de "VENEZUELA" bajo
   "Diciembre/1813" es visible tal como registra la nota. "IDEAL" al pie de la
   pág. 43 es la marca de agua impresa, bien eliminada. La reconstrucción desde
   el borrador es fiel al manuscrito; la nota puede darse por verificada.

2. **Enmienda pág. 45 (estrofa V, v.1)** — RESUELTO ✅. Se ve con claridad:
   el autor escribió "regresa de nuevo a Nueva York", tachó "York" y
   sobrescribió "Europa" encima. "Nueva" no está tachado pero pertenece al
   topónimo abandonado; la lectura final del JSON "regresa de nuevo a Europa"
   es la capa corregida correcta y la nota lo documenta bien.

3. **"SERVIA" (pág. 49, estrofa V)** — RESUELTO ✅. El manuscrito lee
   inequívocamente "le declara la guerra a SERVIA", en mayúsculas de énfasis.
   Es la grafía antigua castellana de Serbia; conservar tal cual, como hace el
   JSON. La nota "media" es adecuada.

4. **Recortes con texto (págs. 51–52)** — RESUELTO ✅ con matices. Todo el
   texto transcrito en texto_acompanante coincide con lo legible del recorte
   de LA ATALAYA (titular, cita literal de Amina Mohammed con fecha, tres
   secciones tituladas) y con "Un mundo sin guerras ES POSIBLE" (exacto).
   Únicos matices: la omisión no marcada de "de todo el mundo" y los
   subrayados a lápiz del autor (discrepancia 7).

5. **Pág. 57, recorte de Chichén Itzá** — RESUELTO ✅. Titular "Fenómeno
   astronómico en México", caja "52 AÑOS tardan los ciclos mayas en repetirse,
   según la cultura prehispánica" y los dos pasajes citados coinciden palabra
   por palabra con el recorte (agencia EFE). Falta solo el pie de foto
   "México. Personas visitan la pirámide para recibir la energía solar."
   (baja). El recorte confirma además los datos del poema (Arcadio Salazar,
   registro en 1971, "Jean Jacques Rivard", 91 escalones, patrimonio 1988,
   maravilla 2007), y sirve de desempate para la discrepancia 3.

6. **Extra (fuera de lupa) — pág. 47, año de la datación**: el autor
   sobrescribió el año (se lee 2023 sobre 2022). El JSON toma "14-07-2023",
   capa corregida: correcto; convendría nota de enmienda.
