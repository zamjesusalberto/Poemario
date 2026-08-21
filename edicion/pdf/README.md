# Pipeline del PDF de imprenta (Fase 3)

Genera el interior de imprenta (6"×9", KDP) a partir de `edicion/libro_maestro.json`.

## Regenerar desde cero

```bash
cd C:/Poemario_digital
python edicion/pdf/generar_interior.py                       # pasada 1: sin indice
cd edicion/pdf && node render.js interior.html pase1.pdf
python mapear_paginas.py pase1.pdf --out mapa1.json           # ¿parte-1/parte-2 en pagina par?

python ../../edicion/pdf/generar_interior.py --blank-antes "parte-1,parte-2"   # ajustar segun mapa1
node render.js interior.html pase2.pdf
python mapear_paginas.py pase2.pdf --out mapa2.json           # repetir hasta que ambas queden impares

python ../../edicion/pdf/generar_interior.py --blank-antes "parte-1,parte-2" --mapa mapa2.json
node render.js interior.html pase_final.pdf
python mapear_paginas.py pase_final.pdf --out mapa_final.json
python estampar.py pase_final.pdf interior_estampado.pdf --mapa mapa_final.json
```

El resultado final vive en `entregables/Poemario_Ramon_Lopez_interior_6x9in.pdf`.

## Especificaciones actuales
- Trim: 6" × 9", interior color estándar, sin sangrado (bleed).
- Márgenes espejados: interior 0.85", exterior 0.6", superior 0.9", inferior 0.8".
- 173 páginas totales.
- Tipografía: Fraunces (títulos), Literata (cuerpo), Caveat (voz manuscrita), IBM Plex Sans (cabeceras/folios, embebida).
- Cabeceras corridas: verso = "RAMÓN LÓPEZ", recto = título del capítulo actual; suprimidas en páginas de apertura de capítulo y en portadillas/índice/colofón.

## Si el contenido cambia
Cualquier cambio en `edicion/libro_maestro.json` (nuevas correcciones editoriales)
requiere repetir el ciclo completo de arriba, porque la paginación puede desplazarse.

## Portada envolvente (cover KDP)

`portada.html` + `portada.css` generan la portada envolvente completa
(contraportada + lomo + portada) en un solo PDF de una página, dimensionado
según la fórmula de KDP para color estándar / papel blanco:

```
ancho_lomo = num_paginas * 0.002252 in
ancho_total = 6 + 6 + ancho_lomo + 0.25 (sangrado)
alto_total  = 9 + 0.25 (sangrado)
```

Con 173 páginas: lomo = 0.3896in, lienzo = 12.6396in × 9.25in.

Para revisar alineación antes de generar el final, renderizar con la clase
`mostrar-guias` en `<body>` (líneas de corte y zona reservada del código de
barras en rojo/azul) y comparar contra el render limpio:

```bash
cd edicion/pdf
node render.js portada.html portada_final.pdf
```

**Si cambia el número de páginas del interior**, hay que recalcular `ancho_lomo`
y actualizar los valores `left`/`width` en `.contraportada`, `.lomo` y
`.portada-frente` en `portada.css` antes de regenerar.

## Imágenes rotadas (2026-08-20)
10 fotografías de "Poemas parte 1" estaban embebidas en el PDF fuente giradas 90°
(así se guardaron en el PDF original, no es un bug de extracción). Se corrigieron
en `assets/extraccion_poemas_p1/images/` (respaldo del original sin rotar en
`assets/extraccion_poemas_p1/images_originales_sin_rotar/`) y se regeneraron sus
copias web en `assets/web/manuscrito_p1/`. La Parte 2 no tenía imágenes rotadas.
