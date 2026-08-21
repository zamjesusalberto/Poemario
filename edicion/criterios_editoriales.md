# Criterios Editoriales — Edición Maestra
## «Por los caminos y acontecimientos vividos» — Ramón López

Este documento rige la construcción de la edición maestra (`edicion/libro_maestro.json`).
Toda corrección aplicada al texto debe poder justificarse con estas reglas y quedar
registrada en las notas editoriales.

---

## 1. Regla de Oro — Integridad del relato

- **NO se cambia el relato.** Ni una idea, ni un verso, ni el orden de nada.
- No se resume, no se parafrasea, no se omite, no se añade contenido.
- Cada verso, párrafo y línea del manuscrito debe existir en la edición maestra.
- La voz del autor se conserva íntegra: sus giros, su sintaxis, sus expresiones
  coloquiales y regionales, su manera de enfatizar con mayúsculas y comillas.

## 2. Correcciones permitidas (únicas)

| Tipo | Ejemplo (original → editado) |
|---|---|
| Ortografía inequívoca | `culquier` → `cualquier` |
| Acentuación | `corazon` → `corazón`, `Japon` → `Japón` |
| Separación de palabras pegadas | `ENEL` → `EN EL`, `Sele arrebató` → `Se le arrebató`, `Yen` → `Y en` |
| Duplicación por trazo manuscrito | `en mi mi vida` → `en mi vida`, `qupes la es la vida` → `que es la vida` |
| Puntuación mínima | cierre de comillas abiertas, coma evidente faltante |
| Palabra ilegible completada por contexto | solo si la intención es **inequívoca**; siempre registrada en notas |

## 3. Correcciones prohibidas

- Cambiar una palabra comprensible por un "sinónimo mejor".
- "Mejorar" la métrica, la rima o el estilo.
- Modernizar expresiones ("lideriza", "farra", "trabasando"→ojo: esta es errata de
  *trabajando*, sí se corrige; pero "lideriza" es la voz del autor, se conserva).
- Reordenar estrofas, versos o párrafos.
- Eliminar repeticiones intencionales del autor (anáforas como "El CAMINO...").

## 4. Registro de decisiones

Cada corrección **no trivial** (todo lo que no sea acento u ortografía estándar)
se registra así en el campo `notas` del elemento correspondiente:

```json
{ "pagina": 1, "original": "Llermada tesoro", "editado": "llamada tesoro",
  "razon": "lectura del manuscrito; 'edad llamada tesoro de sublime juventud'",
  "confianza": "alta" }
```

- `confianza: "alta"` — corrección inequívoca.
- `confianza: "media"` — probable; conviene confirmar con el autor.
- `confianza: "revisar"` — no se pudo resolver: el texto editado conserva la
  palabra original y la nota queda pendiente para Ramón / el editor humano.

## 5. Jerarquía de fuentes

0. **Los 3 PDFs fotográficos** (`contenido_fuente_original_manuscrita/*.pdf`) son
   la FUENTE REAL de la obra (39 + 62 + 57 páginas, una fotografía por página).
   Auditados el 2026-08-19: sin páginas perdidas ni orden alterado.
1. **Imágenes de página extraídas byte a byte de los PDFs** — árbitro visual final:
   - `assets/extraccion_poemario_p1/images/` (39 págs, prólogo)
   - `assets/extraccion_poemas_p1/images/` (62 págs, íntegra byte a byte)
   - `assets/extraccion_poemas_p2/images_pdf_exactas/` (57 págs; la carpeta
     `images/` vieja era re-comprimida — no usarla para verificación fina)
2. **JSON literales** (`data/poemas/*.json`, `data/prologo/*.json`) — extracción
   textual página por página sin correcciones. Fuente de trabajo del *contenido*.
3. **Transcripciones .md** (`contenido_fuente_original_manuscrita/`) — borradores
   con lecturas alternativas útiles; se usan para desempatar palabras dudosas.

Toda edición debe poder cerrarse contra el nivel 0/1: la verificación final coteja
cada página fotográfica contra el texto maestro.

## 6. Estructura de la obra (secuencia del autor)

El manuscrito tiene **numeración continua**: el autor lo concibió como un solo libro.

1. **Preliminares** (Poemario parte 1, págs. 1–6): portada, fotografía del autor,
   ilustración "Selección del camino más apropiado", portadilla con lema
   ("Siempre escuchando, siempre aprendiendo, siempre agradecido"), definiciones
   del CAMINO, Factores que destruyen al ser humano (Gandhi) y Estampa de guerrero.
2. **Prólogo** (págs. 7–39): memoria en prosa del autor.
3. **Poemas — Parte 1** (62 págs. del PDF "Poemas parte 1").
4. **Poemas — Parte 2** (57 págs. del PDF "poemas parte 2", numeración manuscrita 102–158).

## 7. Tratamiento de imágenes del manuscrito

- Las páginas que son solo imagen (fotos, recortes de prensa, ilustraciones que el
  **autor mismo** incluyó en su libro) forman parte de la obra: se asocian al poema
  o pasaje adyacente con su descripción, posición (antes/después) y archivo.
- Las fotos de CamScanner de páginas de texto **no** son ilustraciones: jamás se
  insertan como contenido; solo sirven de referencia de verificación.

## 8. Normalización tipográfica (presentación, no contenido)

- Los títulos se almacenan en dos formas: `titulo_original` (tal cual, en mayúsculas
  del manuscrito) y `titulo` (capitalización editorial). El motor de render decide.
- Las mayúsculas *internas* de énfasis del autor (CAMINO, "CUMPLE", ONU) se conservan
  en el texto.
- Números de estrofa en romanos (I, II, III…) se conservan como los escribió.
