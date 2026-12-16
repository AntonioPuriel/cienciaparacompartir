# Herramientas para generar stories y páginas

Scripts con los que se generaron los temas de la serie «disruptores endocrinos» (agua y PFAS). Los temas anteriores se hicieron a mano con la misma plantilla.

## Requisitos

- Python 3 con `playwright` y `Pillow`, y un Chromium. Ajusta `CHROME` en `render_stories.py` a tu ruta.
- Las fuentes Fraunces y DM Sans van en `tools/fonts/` (no se versionan). Se descargan de npm:

```bash
cd tools && mkdir -p fonts && cd fonts
npm pack @fontsource/fraunces @fontsource/dm-sans
for t in *.tgz; do tar xzf "$t" && mv package "${t%%-5*}"; done
```

## Uso (desde `tools/`)

```bash
# 1. Stories 1080×1920 (ES/EN/FR) + preview.png 1600×900
python3 render_stories.py ../ciencia-tecnologia/pfas-destruccion story_pfas

# 2. Página de fuentes (index.html)
python3 build_pfas_page.py ../ciencia-tecnologia/pfas-destruccion

# 3. Bloque «Serie» (desde la raíz del repo; es idempotente)
cd .. && python3 tools/add_serie.py
```

- `story_<tema>.py`: el texto de la story. Cada punto es (icono, texto con `**negritas**`, cita abreviada). Lleva 9 puntos repartidos en franjas `BANDS` = 3 sobre el cielo y 2 + 3 + 1 sobre las dunas, con el texto en blanco.
- `render_stories.py`: si el texto no cabe, reduce la escala sola. Las dunas se colocan después de que carguen las fuentes.
- `pagekit.py`: funciones comunes `t(es, en, fr)`, `section()`, `ref()` y el horizonte del encabezado.
- `build_<tema>_page.py`: referencias, notas de «lo que no demuestra» y la tabla de regulación.
- `add_serie.py`: inserta o actualiza el bloque que enlaza los temas de la serie. Vuelve a ejecutarlo después de regenerar una página.

## Serie «intestino» (salud)

```bash
# desde tools/
python3 render_stories.py ../ciencia-salud/oxigeno-intestino story_oxigeno
python3 render_stories.py ../ciencia-salud/dieta-inflamacion story_dieta_inflamacion
python3 build_oxigeno_page.py ../ciencia-salud/oxigeno-intestino
python3 build_dieta_page.py ../ciencia-salud/dieta-inflamacion
# desde la raíz del repo
python3 tools/add_serie_intestino.py
```

- `healthkit.py`: etiquetas de evidencia de salud (Síntesis, Guía, Ensayo, Observacional, Ratón, Revisión, «Anterior a 2020») y la plantilla de página.
- En los textos de las stories, `*cursiva*` sirve para los nombres de especie.

## Dieta ancestral (salud) · diseño «desierto al atardecer»

```bash
# desde tools/
python3 render_desierto.py ../ciencia-salud/dieta-ancestral story_dieta_ancestral   # stories ES/EN/FR + preview
python3 build_dieta_ancestral_page.py ../ciencia-salud/dieta-ancestral
```

- `render_desierto.py`: diseño propio de este tema (cielo al atardecer, roca roja y saguaros a contraluz) con una cifra grande por punto. Lee `DESIERTO` del módulo: `stops` = (cifra, unidad, texto, cita), más `end` (lo que no demuestran) y `repo`. Usa el Chromium de Playwright, sin ruta fija.
- Si el texto no cabe por encima de la roca (`LIMIT`), reduce la escala sola.

## Fritos e inflamación (salud) · diseño «desierto al atardecer»

```bash
# desde tools/
python3 render_desierto.py ../ciencia-salud/fritos-inflamacion story_fritos
python3 build_fritos_page.py ../ciencia-salud/fritos-inflamacion
cd .. && python3 tools/add_serie_intestino.py   # después de regenerar la página
```

- La página lleva los bloques «Serie: intestino» (cuarto tema) y «Serie: colon»; el tema de cáncer de colon en jóvenes aparece como «Próximamente» hasta que se publique.
- `healthkit.py` incluye la etiqueta «Laboratorio» (análisis de alimentos) además de «Ratón».

## README del repo

Cada categoría va en un bloque `<details>` (Ciencia y salud abierta por defecto) con una tabla `Fecha | Tema | Fuentes`: título solo en español y enlaces cortos `[ES](…) · [EN](…#en) · [FR](…#fr)`. Al añadir un tema, la fila nueva va arriba de su categoría y hay que actualizar el número de temas del `<summary>`.

## Semillas (salud) · diseño «desierto al atardecer»

```bash
# desde tools/
python3 render_desierto.py ../ciencia-salud/semillas story_semillas
python3 build_semillas_page.py ../ciencia-salud/semillas
```

- Miniserie en una sola story: ancestral, antiinflamatorio, intestino y moda, una cifra por ángulo.
- La página añade la etiqueta «Arqueología», una tabla de siete semillas y un bloque «Temas relacionados» (dieta ancestral, dieta e inflamación, serie intestino) en lugar de un bloque de serie.

## Imagen «Las fuentes» y botones de guardar

```bash
# desde tools/ (en Windows, con PYTHONUTF8=1)
python render_fuentes.py ../ciencia-salud/semillas   # un tema
python render_fuentes.py --todos                     # todos
```

- `render_fuentes.py`: lee la página de fuentes ya generada y crea `fuentes-es.png`, `fuentes-en.png` y `fuentes-fr.png` (1080 px de ancho, alto variable): referencias por sección con autor y año, revista, tipo de evidencia y DOI, más la leyenda de los tipos usados. Volver a ejecutarlo cada vez que cambie la página.
- `assets/guardar.js` (lo carga `lang.js` en las páginas de tema): bajo el preview pone «Guardar story» y «Guardar fuentes», que guardan una sola imagen en el idioma elegido. En el iPhone abren el menú de compartir («Guardar imagen», Instagram); en la computadora la descargan.

## Serie «Petróleo» · diseño «desierto al atardecer»

Tres temas: ambiente (`ciencia-ambiente/petroleo-derrames`) → tecnología (`ciencia-tecnologia/bacterias-petroleo`) → salud (`ciencia-salud/petroleo-salud`).

```bash
# desde tools/ (en Windows, con PYTHONUTF8=1)
python render_desierto.py ../ciencia-ambiente/petroleo-derrames story_petroleo_derrames
python build_petroleo_derrames_page.py ../ciencia-ambiente/petroleo-derrames
cd .. && python tools/add_serie_petroleo.py && cd tools   # después de regenerar cualquier página de la serie
python render_fuentes.py ../ciencia-ambiente/petroleo-derrames

# tema 2
python render_desierto.py ../ciencia-tecnologia/bacterias-petroleo story_bacterias_petroleo
python build_bacterias_petroleo_page.py ../ciencia-tecnologia/bacterias-petroleo
cd .. && python tools/add_serie_petroleo.py && cd tools
python render_fuentes.py ../ciencia-tecnologia/bacterias-petroleo

# tema 3
python render_desierto.py ../ciencia-salud/petroleo-salud story_petroleo_salud
python build_petroleo_salud_page.py ../ciencia-salud/petroleo-salud
cd .. && python tools/add_serie_petroleo.py && cd tools
python render_fuentes.py ../ciencia-salud/petroleo-salud
```

- `add_serie_petroleo.py` pone el bloque solo en los temas que ya tienen `index.html`; los que faltan salen como «Próximamente». Al publicar cada tema, vuelve a ejecutarlo.
- `healthkit.page()` acepta `cat='salud' | 'ambiente' | 'tecnologia'` (enlace de vuelta a la categoría) y escribe `?v=ASSET_V` y el script del modo claro. Al subir la versión de `assets/`, cambia también `ASSET_V`.
- En ambiente, las etiquetas son «Medición» (`med`) y «Revisión» (`revamb`); en el tema 2, «Laboratorio» (`labx`), «Experimento» (`exp`) y «Revisión». En el tema 3 se usan las de salud más «Revisión de alcance» (`scop`). Se definen en cada generador.
