"""Inserta (o actualiza) el bloque «Serie: petróleo» en las páginas publicadas de la serie.
Los temas sin index.html salen como «Próximamente». Se ejecuta desde la raíz del repo,
después de los generadores. Es idempotente: vuelve a ejecutarlo al publicar cada tema."""
import re, os
NB = '&nbsp;'
def t(es, en, fr): return f'<span class="es">{es}</span><span class="en">{en}</span><span class="fr">{fr}</span>'
SERIE = [
    ('ciencia-ambiente/petroleo-derrames',
     t('Petróleo derramado: ¿a dónde va y cuánto tarda en irse?', 'Spilled oil: where does it go and how long does it take to leave?',
       f'Pétrole déversé{NB}: où va-t-il et combien de temps met-il à partir{NB}?'),
     t('El derrame', 'The spill', 'La marée noire')),
    ('ciencia-tecnologia/bacterias-petroleo',
     t('Bacterias en equipo: ¿pueden limpiar un derrame de petróleo?', 'Bacteria as a team: can they clean up an oil spill?',
       f'Des bactéries en équipe{NB}: peuvent-elles nettoyer une marée noire{NB}?'),
     t('Las bacterias', 'The bacteria', 'Les bactéries')),
    ('ciencia-salud/petroleo-salud',
     t('¿Qué le hace el petróleo a quien lo limpia o vive cerca?', 'What does oil do to those who clean it up or live nearby?',
       f'Que fait le pétrole à ceux qui le nettoient ou vivent à côté{NB}?'),
     t('La salud', 'Health', 'La santé')),
]
HERE = t('Estás aquí', 'You are here', 'Vous êtes ici')
SOON = t('Próximamente', 'Coming soon', 'Bientôt')
OPEN, CLOSE = '  <!-- serie:petroleo -->', '<!-- /serie:petroleo -->'


def published(path):
    return os.path.exists(f'{path}/index.html')


def block(current):
    items = []
    for i, (path, title, angle) in enumerate(SERIE, 1):
        rel = os.path.relpath(path, current).replace(os.sep, '/') + '/'
        if not published(path):
            items.append(f'      <li><div><span></span><span><span class="cat-name">{i} · {SOON}</span><span class="t">{title}</span></span></div></li>')
            continue
        thumb = f'<img src="{rel}story-es.png" alt="" width="40" height="71" loading="lazy">'
        txt = f'<span><span class="cat-name">{i} · {angle}</span><span class="t">{title}'
        if path == current:
            items.append(f'      <li class="here"><div aria-current="page">{thumb}{txt}<span class="here-tag">{HERE}</span></span></span></div></li>')
        else:
            items.append(f'      <li><a href="{rel}">{thumb}{txt}</span></span></a></li>')
    return (f'{OPEN}\n  <nav class="serie" aria-label="Serie">\n'
            f'    <p class="serie-label">{t("Serie: petróleo", "Series: oil", "Série : le pétrole")}</p>\n'
            '    <ol>\n' + '\n'.join(items) + f'\n    </ol>\n  </nav>\n  {CLOSE}\n')


for path, *_ in SERIE:
    if not published(path):
        continue
    f = f'{path}/index.html'
    s = open(f, encoding='utf-8').read()
    s = re.sub(re.escape(OPEN) + r'.*?' + re.escape(CLOSE) + r'\n', '', s, flags=re.S)
    assert s.count('  </header>\n') == 1, f
    s = s.replace('  </header>\n', '  </header>\n\n' + block(path), 1)
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f)
