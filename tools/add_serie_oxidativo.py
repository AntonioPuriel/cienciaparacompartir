"""Inserta (o actualiza) el bloque «Serie: estrés oxidativo» en las páginas de la serie.
Se ejecuta desde la raíz del repo, después de los generadores. Es idempotente."""
import re, os
NB = '&nbsp;'
def t(es, en, fr): return f'<span class="es">{es}</span><span class="en">{en}</span><span class="fr">{fr}</span>'
SERIE = [
    ('ciencia-salud/estres-oxidativo',
     t('Radicales libres: ¿son el enemigo?', 'Free radicals: are they the enemy?', f'Radicaux libres{NB}: sont-ils l’ennemi{NB}?'),
     t('Radicales y pastillas', 'Radicals and pills', 'Radicaux et comprimés')),
    ('ciencia-salud/radicales-antioxidantes',
     t('Radicales libres vs antioxidantes: ¿de qué lado estás?', 'Free radicals vs antioxidants: whose side are you on?', f'Radicaux libres vs antioxydants{NB}: de quel côté es-tu{NB}?'),
     t('Los dos bandos', 'Both sides', 'Les deux camps')),
]
HERE = t('Estás aquí', 'You are here', 'Vous êtes ici')
OPEN, CLOSE = '  <!-- serie:oxidativo -->', '<!-- /serie:oxidativo -->'


def block(current):
    items = []
    for i, (path, title, angle) in enumerate(SERIE, 1):
        rel = os.path.relpath(path, current).replace(os.sep, '/') + '/'
        thumb = f'<img src="{rel}story-es.png" alt="" width="40" height="71" loading="lazy">'
        txt = f'<span><span class="cat-name">{i} · {angle}</span><span class="t">{title}'
        if path == current:
            items.append(f'      <li class="here"><div aria-current="page">{thumb}{txt}<span class="here-tag">{HERE}</span></span></span></div></li>')
        else:
            items.append(f'      <li><a href="{rel}">{thumb}{txt}</span></span></a></li>')
    return (f'{OPEN}\n  <nav class="serie" aria-label="Serie">\n'
            f'    <p class="serie-label">{t("Serie: estrés oxidativo", "Series: oxidative stress", "Série : le stress oxydatif")}</p>\n'
            '    <ol>\n' + '\n'.join(items) + f'\n    </ol>\n  </nav>\n  {CLOSE}\n')


for path, *_ in SERIE:
    f = f'{path}/index.html'
    s = open(f, encoding='utf-8').read()
    s = re.sub(re.escape(OPEN) + r'.*?' + re.escape(CLOSE) + r'\n', '', s, flags=re.S)
    assert s.count('  </header>\n') == 1, f
    s = s.replace('  </header>\n', '  </header>\n\n' + block(path), 1)
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f)
