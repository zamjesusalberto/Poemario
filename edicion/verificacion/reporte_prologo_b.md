# Verificación visual — Prólogo B, págs. 21–39

Verificador: cotejo directo de las fotografías exactas (`assets/extraccion_poemario_p1/images/pag_N_img_1.jpeg`,
rotadas y ampliadas con PIL) contra `edicion/fuentes/prologo_editado.json` ("prologo"."parrafos" con
paginas_fuente 21–39 y sus "notas"). Fecha: 2026-08-20.

## Veredicto por página

| Pág | Estado | Detalle |
|-----|--------|---------|
| 21 | ❌ | El ms dice "nos sorprendimos por el acto, pero creímos que se trataba de una broma"; el JSON invirtió el sentido ("y no creímos"). Además "a tres diputados"→"otros diputados" y "cámaras"→"camarógrafos". |
| 22 | ⚠️ | "las empresas antes nombradas"→JSON "antes indicadas". Tras "(Nicolás Maduro)" hay una palabra retocada/tachada que el JSON lee "tuvo" sin nota. Resto fiel (tachadura tras "soberanía" bien omitida). |
| 23 | ❌ | Tres graves: interlineado "continuar" sobre tachado "paralizar" mal resuelto (JSON creó "SANCIONES… CONTINUAS" y conservó la capa tachada); "con las potencias indicadas"→JSON inventa "con esa potencia Norteamericana"; "incluyendo préstamos en el F.M.I."→JSON "millones". |
| 24 | ❌ | El ms dice "causaron un 'JAQUEO' al sistema eléctrico"; el JSON lo sustituyó por "SABOTEO". Además "residían"→"residen" (menor). |
| 25 | ⚠️ | "las estamos sufriendo todavía"→JSON "padeciendo". Menores: "en detalles"→"en detalle", "y además"→"además". |
| 26 | ⚠️ | "a raíz de la fundación de la OPEP"→JSON "creación"; JSON añade "Antonio" a "general Guzmán Blanco". Confirmado en foto: "como pre-sidente" (arbitraje correcto). |
| 27 | ❌ | Dentro de la cita de Uslar Pietri el ms dice "para desarrollarlo"; el JSON puso "para distribuirlo". Resto de la página fiel. |
| 28 | ⚠️ | "había salvado su vida en el atentado septembrino"→JSON parafrasea "la vida del Libertador"; "sus méritos personales de su aporte"→JSON "su mérito personal o su aporte". Confirmado "ante el contagio" ✓. |
| 29 | ✅ | Fiel. Zoom confirma "su ardor y admiración" (el JSON acierta). "CABALLEREZA"→"CABALLERESA" y "carga"→"cargas" (normalizaciones menores). |
| 30 | ❌ | Fecha del complot: ms "29 de Julio de 1828" (JSON: 25). Conspiradores: ms "Santander, Córdoba, Carujo y Serena" (JSON: "Santander, Padilla, Carujo y otros"). Además ms "Bolívar que se encuentra en Lima" (JSON: "enfermo"). "ella organiza"←ms "Manuela organiza" (menor). |
| 31 | ⚠️ | Fiel salvo: "no llega a Quito"→JSON "no llega a entrar"; "la hace detener en Guaranda"→JSON "la hace prisionera". |
| 32 | ⚠️ | Interlineado vigente: "la del POLÍTICO COLOMBIANO CARLOS HOLGUÍN"→JSON "poeta colombiano". Caso "Simón Rodríguez" RESUELTO: no está tachado (ver abajo). "GUSIEPE" (sic ms)→"GIUSEPPE" sin nota (menor). |
| 33 | ✅ | Fiel. "donde" ante "se construyó" aparece tachado con marca ambigua (posible restitución); nombres Bouger/Condomine normalizados a Bouguer/Condamine sin nota (menores). |
| 34 | ⚠️ | Pasaje de la base militar de Bergen confirmado ÍNTEGRO en el ms (restauración correcta) pero: ms "hay instala-dos varios equipos" (JSON "instalada" atribuye al autor un error que no cometió); ms "visten ropaje" (JSON "traje"); ms "y otros equipos" (JSON "otro equipo"). "cuando era estudiante" ✓ y orden "cuando menos la esperaba" al final ✓; JSON añade "la oportunidad" tras "nunca se me dio" (menor). |
| 35 | ⚠️ | Caso resuelto: el ms dice "charlas sobre la vida, costumbres y guerras de dichos VIKINGOS"; el JSON mantiene "creencias" (OCR). Resto fiel: "CASTILLO DE ROSENBORG" ✓, "las 'Coronas', las joyas… y algunas joyas y objetos" ✓, revólver de Lincoln ✓, curiosidades de Bergen ✓. |
| 36 | ⚠️ | JSON omite "contagio": ms "que por su contagio, prolongación en el mundo, no tener cura inmediata…". Menores: "pudiese… durante el tiempo"→"pudiera… en el tiempo"; "me abrieron las puertas"→"me abrirían". |
| 37 | ⚠️ | Arbitraje confirmado en foto: "la 'crisis' o Tragedia continúa y para finales del año 2025 había aumentado tanto, que ya había una amenaza de invasión" ✓. Única duda: ms parece "el TSI etc.." (JSON "TSJ"); trazo ambiguo. |
| 38 | ⚠️ | Pasaje de la pandemia confirmado ÍNTEGRO ("…sobre la 'Pandemia', y para cubrir el tiempo que duró la misma, desde la aparición de la misma, hasta la fabricación de la 'vacuna'…") ✓. Pero ms "nos 'agarró' la 'PANDEMIA'" (JSON "me agarró") y ms "dar a conocer cosas y casos" (JSON "hechos y casos"; la foto arbitra "cosas"). |
| 39 | ✅ | Fiel: "…que no se pierdan en el tiempo y que sean conocidos por las nuevas generaciones." (tachaduras del autor bien resueltas). Resto de la página en blanco. |

**Conteo: ✅ 3 · ⚠️ 11 · ❌ 5**

## Discrepancias

### Gravedad ALTA (cambian sentido, fechas, nombres o citas)

- **Pág 21**: ms «nos sorprendimos por el acto, pero creímos que se trataba de una broma» → JSON «nos sorprendimos por el hecho, y no creímos que se trataba de una broma» → **alta** (invierte el sentido; el ms concuerda con la pág. 22 "estábamos muy equivocados los que así pensamos") → corregir a: «nos sorprendimos por el acto, pero creímos que se trataba de una broma».
- **Pág 23**: ms «"SANCIONES UNILATERALES", que prohibían a sus empresas petroleras, [tachado: paralizar] [interlineado: continuar] sus operaciones de producir petróleo» → JSON «"SANCIONES UNILATERALES" CONTINUAS, que prohibieron a sus empresas petroleras, paralizar sus operaciones» → **alta** (el interlineado "continuar" sustituye al tachado "paralizar"; el JSON lo leyó como adjetivo "CONTINUAS" y conservó la capa tachada, dejando la frase sin sentido) → corregir a: «…sometieron al país a unas "SANCIONES UNILATERALES", que prohibían a sus empresas petroleras, continuar sus operaciones de producir petróleo en Venezuela…».
- **Pág 23**: ms «con las potencias indicadas» → JSON «con esa potencia Norteamericana» → **alta** (texto inventado, no está en el ms) → corregir a: «…relaciones diplomáticas con las potencias indicadas, que le vendieran repuestos…».
- **Pág 23**: ms «incluyendo préstamos en el fondo Monetario internacional (F.M.I)» → JSON «incluyendo millones en el fondo Monetario internacional (F.M.I)» → **alta** (dato salvado CONFIRMADO en foto: la palabra es "préstamos") → corregir a «préstamos» y cerrar la nota "revisar".
- **Pág 24**: ms «causaron un "JAQUEO" al sistema eléctrico Nacional» → JSON «causaron un "SABOTEO"» → **alta** (voz del autor sustituida; "jaqueo" = hackeo) → corregir a «"JAQUEO"», con nota editorial si se desea aclarar.
- **Pág 27**: ms (cita de Uslar Pietri) «…que le ha entrado al país… para desarrollarlo, cuando la cantidad ha sido más grande…» → JSON «para distribuirlo» → **alta** (palabra cambiada dentro de cita textual) → corregir a «para desarrollarlo» (zoom confirmado).
- **Pág 30**: ms «Manuela, el 29 de Julio de 1828, descubre un complot» → JSON «el 25 de Julio de 1828» → **alta** (fecha; dato salvado CONFIRMADO en foto) → corregir a «29 de Julio».
- **Pág 30**: ms «los implicados son Santander, Córdoba, Carujo y Serena» → JSON «Santander, Padilla, Carujo y otros» → **alta** (nombres alterados e "y otros" inventado; dato salvado CONFIRMADO en foto con zoom) → corregir a «Santander, Córdoba, Carujo y Serena» y cerrar la nota "revisar".

### Gravedad MEDIA (palabra cambiada u omitida sin alterar el relato global)

- **Pág 21**: ms «junto a tres diputados» → JSON «junto a otros diputados» → media → corregir a «a tres diputados».
- **Pág 21**: ms «algunos periodistas y cámaras de televisión» → JSON «camarógrafos de televisión» → media → corregir a «cámaras».
- **Pág 22**: ms «las empresas antes nombradas» → JSON «antes indicadas» → media → corregir a «nombradas».
- **Pág 25**: ms «las estamos sufriendo todavía» → JSON «las estamos padeciendo todavía» → media → corregir a «sufriendo».
- **Pág 26**: ms «y de el general Guzmán Blanco» → JSON «y del general Antonio Guzmán Blanco» → media (añade "Antonio") → eliminar «Antonio» o registrarlo en nota como adición editorial.
- **Pág 26**: ms «a raíz de la fundación de la "OPEP"» → JSON «a raíz de la creación» → media (zoom confirmado) → corregir a «fundación».
- **Pág 28**: ms «y que había salvado su vida en el atentado septembrino» → JSON «que había salvado la vida del Libertador en el atentado septembrino» → media (parafraseo) → corregir a la letra del ms.
- **Pág 28**: ms «pero nada más sobre sus méritos personales de su aporte al ejército de independencia» → JSON «sobre su mérito personal o su aporte» → media → corregir a la letra del ms.
- **Pág 30**: ms «Bolívar que se encuentra en Lima, y se entera de un levantamiento en Quito» → JSON «Bolívar que se encuentra enfermo y se entera…» → media (zoom confirma "en Lima"; coherente con el posterior "Desde Lima le pide…") → corregir a «en Lima».
- **Pág 31/32**: ms «pero no llega a Quito pues el presidente VICENTE ROCAFUERTE la hace detener en "Guaranda"» → JSON «pero no llega a entrar… la hace prisionera en "Guaranda"» → media → corregir a la letra del ms.
- **Pág 32**: ms (interlineado vigente sobre tachadura) «la del POLÍTICO COLOMBIANO CARLOS HOLGUÍN» → JSON «la del poeta colombiano CARLOS HOLGUÍN» → media → corregir a «político colombiano».
- **Pág 34**: ms «Alrededor del local hay instala-dos varios equipos» → JSON «hay instalada varios equipos» (la nota lo atribuye a "concordancia del autor") → media (el autor escribió "instalados"; el error es de transcripción) → corregir a «instalados» y ajustar la nota.
- **Pág 34**: ms «los habitantes visten ropaje también original» → JSON «visten traje» → media (zoom confirmado "ropaje") → corregir a «ropaje».
- **Pág 35**: ms «charlas sobre la vida, costumbres y guerras de dichos VIKINGOS» → JSON «costumbres y creencias» → media → corregir a «guerras» y cerrar la nota "revisar".
- **Pág 36**: ms «que por su contagio, prolongación en el mundo, no tener cura inmediata y la mortandad causada» → JSON «que por su prolongación en el mundo, al no tener cura inmediata…» → media (omite "contagio," y añade "al") → restaurar la enumeración del ms.
- **Pág 38**: ms «nos "agarró" la "PANDEMIA del coronavirus"» → JSON «me "agarró" la pandemia» → media → corregir a «nos».
- **Pág 38**: ms «dar a conocer cosas y casos de interés general» → JSON «hechos y casos» (la nota existente eligió el OCR) → media (la foto arbitra: "cosas") → corregir a «cosas» y actualizar la nota.

### Gravedad BAJA (registrar; no urgente)

- Pág 22: palabra retocada tras «(Nicolás Maduro)» leída como «tuvo» — plausible pero sin nota; añadir nota "revisar".
- Pág 23: «satisfaciera» (ms) → «satisficiera» (JSON): normalización que toca la voz del autor; registrar.
- Pág 24: «residían» → «residen»; «Gury» → «Guri» (topónimo, ok).
- Pág 25: «en detalles» → «en detalle»; «y además» → «además».
- Pág 29: «CABALLEREZA» → «CABALLERESA»; «dos mulas con carga» → «con cargas».
- Pág 30: «Manuela organiza un escándalo» → JSON «ella organiza».
- Pág 32: «GUSIEPE» (sic) → «GIUSEPPE»; «Jonatás/Jonathás» inconsistente en el JSON (el ms escribe «Jonathás» ambas veces).
- Pág 33: «donde» ante «se construyó» tiene tachón con marca ambigua; «BOUGER/CONDOMINE» (ms) normalizados a «BOUGUER/CONDAMINE» sin nota; «me llamaron la atención» (ms) → «llamaran» (JSON).
- Pág 34: JSON añade «la oportunidad» tras «pero nunca se me dio» (el ms corta ahí); «y otros equipos» → «otro equipo».
- Pág 36: «pudiese… durante el tiempo» → «pudiera… en el tiempo»; «me abrieron las puertas» → «me abrirían».
- Pág 37: «el TSI etc..» (trazo del ms) → JSON «TSJ»: probable intención "TSJ" (Tribunal Supremo de Justicia) pero el trazo parece "TSI"; añadir nota.

## Casos "revisar" — resolución visual

1. **Pág 21 — "no creímos que se trataba de una broma"**: RESUELTO. La foto (zoom) lee con claridad
   «nos sorprendi-mos por el acto, pero creímos que se trataba de una broma». No existe el "no": el autor
   escribió "pero creímos", coherente con la pág. 22 («Pero estábamos muy equivocados los que así
   pensamos»). Corregir el JSON y cerrar la nota "revisar" con confianza alta.
2. **Pág 23 — caso F.M.I.**: CONFIRMADO el dato salvado. El ms dice «incluyendo préstamos en el fondo
   Monetario internacional (F.M.I)». No es "retenidos" ni "millones": es «préstamos». Cerrar nota.
3. **Pág 30 — conspiradores y fecha**: CONFIRMADO el dato salvado con zoom. «Manuela, el 29 de Julio de
   1828 … los implicados son Santander, Córdoba, Carujo y Serena». El JSON (25 de julio; "Padilla… y
   otros") debe corregirse. Cerrar nota.
4. **Pág 32 — inciso "maestro de Bolívar, Simón Rodríguez"**: RESUELTO. En el zoom se ve que «la del
   maestro de Bolívar, SIMÓN RODRÍGUEZ» NO está tachado. Las tachaduras de esa línea son otras: «JOSÉ»
   (sustituido por el interlineado «GUSIEPE» antes de GARIBALDI), la palabra previa a «CARLOS HOLGUÍN»
   (sustituida por el interlineado «POLÍTICO COLOMBIANO») y «CARLOS HOLGUÍN» repetido al final (sustituido
   por «RICARDO PALMA»). El inciso se conserva en el texto; cerrar la nota "revisar". De paso: el JSON dice
   "poeta colombiano" donde el interlineado vigente dice "POLÍTICO".
5. **Pág 35 — "creencias vs guerras" vikingos**: RESUELTO. La foto lee con claridad «charlas sobre la
   vida, costumbres y guerras de dichos VIKINGOS». El JSON (que siguió el OCR "creencias") debe corregirse
   a «guerras». Cerrar nota.

## Correcciones arbitradas — verificación fotográfica

- **Pág 23, arranque «No conformes…»**: CONFIRMADO. El ms abre «NO conformes con el mal antes indicado, los
  estados Unidos y la Unión europea, sometieron…» y el 2º párrafo abre «No conformes con la maldad de las
  sanciones…». Las restauraciones del JSON son correctas (pero ver discrepancia ALTA "CONTINUAS/continuar").
- **Pág 23, prohibición de venta de repuestos**: CONFIRMADO que la oración existe en el ms: «Así mismo se les
  prohibió a los países que tenían relaciones diplomáticas con las potencias indicadas, que le vendieran
  repuestos para todo tipo de equipos provenientes de dichos países.» — con la salvedad ALTA ya indicada:
  es «con las potencias indicadas», no «con esa potencia Norteamericana».
- **Pág 26, Pérez Alfonzo**: CONFIRMADO en foto: «con Juan Pablo Pérez Alfonzo como pre-sidente» (partido
  entre líneas). El JSON acierta; mantener la nota histórica (fue promotor/cofundador, no presidente) tal
  como está.
- **Pág 34, base militar de Bergen**: CONFIRMADO. Todo el pasaje omitido por el OCR está en el ms tal como se
  restauró («La base está ubicada en una colina estratégica… a través de túneles en varias direcciones»),
  con dos salvedades: el ms dice «hay instalados varios equipos» (no "instalada") y «otros equipos» (no
  "otro equipo").
- **Pág 37, continúa/finales/había**: CONFIRMADO en foto: «pero la "crisis" o Tragedia continúa y para
  finales del año 2025 había aumentado tanto, que ya había una amenaza de invasión…». El arbitraje del JSON
  es correcto.
- **Pág 38, pasaje de la pandemia**: CONFIRMADO. El ms trae completo: «tomé la decisión de escribir sobre la
  "Pandemia", y para cubrir el tiempo que duró la misma, desde la aparición de la misma, hasta la fabricación
  de la "Vacuna", cubriendo, no sólo el sufrimiento de la gente, sino el "pánico" que causaba el "contagio"…».
  La restauración del JSON es correcta; únicas salvedades: «nos agarró» (no "me") y «cosas y casos» (no
  "hechos y casos").
