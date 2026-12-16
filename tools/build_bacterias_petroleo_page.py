"""Genera ciencia-tecnologia/bacterias-petroleo/index.html (ES/EN/FR), con tabla de regulación.
Segundo tema de la serie «Petróleo» (ambiente → tecnología → salud). Lo de los microbios y los PFAS
está en pfas-destruccion (Smorada 2024): aquí se enlaza, no se repite.
Después: python tools/add_serie_petroleo.py (desde la raíz) y python render_fuentes.py <carpeta>."""
import sys, pathlib
import healthkit
from healthkit import t, section, ref, legend, page

healthkit.CH['labx'] = ('lab', t('Laboratorio', 'Lab', 'Laboratoire'))
healthkit.CH['exp'] = ('rct', t('Experimento', 'Experiment', 'Expérience'))
healthkit.CH['revamb'] = ('rev', t('Revisión', 'Review', 'Revue'))
healthkit.LEGEND_ITEMS['labx'] = t('Experimento en el laboratorio, con condiciones controladas: sin la competencia, el clima ni la escala del campo.',
                                   'Lab experiment under controlled conditions: without the competition, weather or scale of the field.',
                                   'Expérience en laboratoire, en conditions contrôlées : sans la concurrence, le climat ni l’échelle du terrain.')
healthkit.LEGEND_ITEMS['exp'] = t('Prueba a escala real, con suelo contaminado de verdad.',
                                  'Full-scale test, with real contaminated soil.',
                                  'Essai à échelle réelle, avec un vrai sol contaminé.')
healthkit.LEGEND_ITEMS['revamb'] = t('Síntesis de expertos sobre lo publicado.',
                                     'Expert synthesis of the published work.',
                                     'Synthèse d’experts sur les travaux publiés.')

OUT = pathlib.Path(sys.argv[1])
S = []
PFAS = t('<a href="../pfas-destruccion/">¿Se pueden destruir los PFAS?</a>',
         '<a href="../pfas-destruccion/#en">Can PFAS be destroyed?</a>',
         '<a href="../pfas-destruccion/#fr">Peut-on détruire les PFAS&nbsp;?</a>')

S.append(section(t('Por qué en equipo', 'Why as a team', 'Pourquoi en équipe'), '\n'.join([
    ref('Ji X, Wang Y, Guo Z, Jiang T, Mo J, Zhang J, Guan X · Journal of Environmental Sciences · 2026; 161: 536-544',
        'Synthetic bacterial community based on microbial interactions for bioremediation of petroleum contaminated sites',
        t('Analizaron las bacterias del suelo y del agua subterránea de una refinería contaminada. Con una red de co-ocurrencia (qué bacterias aparecen siempre juntas) eligieron siete cepas clave que degradan petróleo y armaron con ellas comunidades sintéticas en tres proporciones distintas. La que respetaba las proporciones de la red fue la mejor: degradó el 88,8 % del benceno, frente a cerca del 80 % de las otras dos. Según los autores, las cepas se complementan, la comunidad es más estable y se acumulan menos productos intermedios.',
          'They analysed the bacteria in the soil and groundwater of a contaminated refinery. Using a co-occurrence network (which bacteria always show up together), they picked seven key oil-degrading strains and built synthetic communities from them in three different ratios. The one that kept the network’s ratios did best: it broke down 88.8% of the benzene, against about 80% for the other two. According to the authors, the strains complement each other, the community is more stable and fewer intermediate products build up.',
          'Ils ont analysé les bactéries du sol et des eaux souterraines d’une raffinerie contaminée. Grâce à un réseau de co-occurrence (quelles bactéries apparaissent toujours ensemble), ils ont choisi sept souches clés qui dégradent le pétrole et en ont fait des communautés synthétiques dans trois proportions différentes. Celle qui respectait les proportions du réseau a été la meilleure : elle a dégradé 88,8 % du benzène, contre environ 80 % pour les deux autres. Selon les auteurs, les souches se complètent, la communauté est plus stable et les produits intermédiaires s’accumulent moins.'),
        ['labx'], doi='10.1016/j.jes.2025.05.028'),
    ref('Wang M, Ding M, Yuan Y · Bioengineering · 2023; 10: 347',
        'Bioengineering for the Microbial Degradation of Petroleum Hydrocarbon Contaminants',
        t('Revisión sobre cómo degradan las bacterias los alcanos, la parte más abundante del petróleo: rutas, genes, enzimas y cepas modificadas. Distingue dos tipos de equipo: varios degradadores que se reparten los alcanos, y un degradador con «ayudantes» que no comen petróleo pero producen surfactantes, que lo vuelven más accesible, o aportan nitrógeno, que suele faltar en un suelo contaminado.',
          'A review of how bacteria break down alkanes, the most abundant part of oil: pathways, genes, enzymes and engineered strains. It describes two kinds of team: several degraders that share out the alkanes, and a degrader with “helpers” that don’t eat oil but make surfactants, which make it easier to reach, or supply nitrogen, which is often lacking in contaminated soil.',
          'Revue sur la façon dont les bactéries dégradent les alcanes, la partie la plus abondante du pétrole : voies, gènes, enzymes et souches modifiées. Elle distingue deux types d’équipe : plusieurs dégradeurs qui se partagent les alcanes, et un dégradeur avec des « aides » qui ne mangent pas le pétrole mais produisent des surfactants, qui le rendent plus accessible, ou apportent de l’azote, qui manque souvent dans un sol contaminé.'),
        ['revamb'], doi='10.3390/bioengineering10030347'),
    ref('Rezaei Z, Moghimi H · Ecotoxicology and Environmental Safety · 2024; 280: 116543',
        'Fungal-bacterial consortia: A promising strategy for the removal of petroleum hydrocarbons',
        t('Revisión de los equipos de hongos y bacterias. Las hifas de los hongos sirven de camino para que las bacterias lleguen al petróleo, y entre los dos producen más enzimas y degradan compuestos que ninguno degrada solo. También pueden competir o inhibirse, así que el equipo no siempre suma.',
          'A review of fungus–bacteria teams. Fungal hyphae act as highways that carry bacteria to the oil, and together they make more enzymes and break down compounds neither breaks down alone. They can also compete or inhibit each other, so the team doesn’t always add up.',
          'Revue des équipes champignons-bactéries. Les hyphes des champignons servent de chemin aux bactéries pour atteindre le pétrole, et à deux ils produisent plus d’enzymes et dégradent des composés qu’aucun ne dégrade seul. Ils peuvent aussi se concurrencer ou s’inhiber : l’équipe ne s’additionne pas toujours.'),
        ['revamb'], doi='10.1016/j.ecoenv.2024.116543'),
]), t('Ji mide la degradación en el laboratorio, con agua y cepas de un solo sitio, y compara tres proporciones de la misma comunidad, no la comunidad contra las bacterias que ya había. Que una SynCom funcione en un matraz no dice cuánto aguanta en un suelo con miles de especies nativas.',
      'Ji measures degradation in the lab, with water and strains from a single site, and compares three ratios of the same community, not the community against the bacteria already there. A SynCom working in a flask says nothing about how long it lasts in soil with thousands of native species.',
      'Ji mesure la dégradation en laboratoire, avec l’eau et les souches d’un seul site, et compare trois proportions de la même communauté, pas la communauté face aux bactéries déjà présentes. Qu’une SynCom marche dans un flacon ne dit pas combien de temps elle tient dans un sol aux milliers d’espèces locales.')))

# VERIFICAR (Antonio): ¿Poi 2017 tuvo un control sin inocular? Si no, ajustar la nota de esta sección y la story.
S.append(section(t('Del laboratorio al campo', 'From the lab to the field', 'Du labo au terrain'), '\n'.join([
    ref('Poi G, Aburto-Medina A, Mok PC, Ball AS, Shahsavari E · Ecological Engineering · 2017; 102: 64-71',
        'Large scale bioaugmentation of soil contaminated with petroleum hydrocarbons using a mixed microbial consortium',
        t('Prueba a gran escala en Singapur: 250 toneladas de suelo contaminado con hidrocarburos tratadas con un consorcio mixto de microbios. Los hidrocarburos bajaron a menos de 1000 mg/kg en 9, 12 y 17 semanas según el lote.',
          'A large-scale test in Singapore: 250 tonnes of hydrocarbon-contaminated soil treated with a mixed microbial consortium. Hydrocarbons dropped below 1,000 mg/kg in 9, 12 and 17 weeks depending on the batch.',
          'Essai à grande échelle à Singapour : 250 tonnes de sol contaminé aux hydrocarbures traitées avec un consortium microbien mixte. Les hydrocarbures sont passés sous 1 000 mg/kg en 9, 12 et 17 semaines selon le lot.'),
        ['exp'], doi='10.1016/j.ecoleng.2017.01.048', old=True),
    ref('Koolivand A, Coulon F, Ball AS, et al. · Indian Journal of Microbiology · 2026; 66: 479-495 (en línea en 2024)',
        'Challenges with Bioaugmentation and Field-Scale Application of Bioremediation Processes for Petroleum-Contaminated Sites: A Review',
        t('Revisión de por qué falla la bioaumentación (añadir bacterias) cuando se pasa del laboratorio al campo. Una sola cepa no basta para la mezcla de compuestos del petróleo, y los consorcios mejoran el resultado, pero las bacterias añadidas a menudo no sobreviven: compiten con las nativas y sufren la toxicidad, la sequía o la falta de nutrientes. Proponen protegerlas fijándolas a soportes como el biocarbón y, en muchos casos, estimular a las nativas con compost y ajustando el suelo.',
          'A review of why bioaugmentation (adding bacteria) fails when moving from the lab to the field. A single strain isn’t enough for oil’s mix of compounds, and consortia improve results, but added bacteria often don’t survive: they compete with native ones and suffer from toxicity, drought or lack of nutrients. The authors propose protecting them by fixing them to carriers such as biochar and, in many cases, stimulating the native ones with compost and soil adjustments.',
          'Revue des raisons pour lesquelles la bioaugmentation (ajouter des bactéries) échoue en passant du labo au terrain. Une seule souche ne suffit pas pour le mélange de composés du pétrole, et les consortiums améliorent le résultat, mais les bactéries ajoutées survivent souvent mal : elles sont en concurrence avec les bactéries locales et souffrent de la toxicité, de la sécheresse ou du manque de nutriments. Les auteurs proposent de les protéger en les fixant sur des supports comme le biochar et, dans bien des cas, de stimuler les bactéries locales avec du compost et en ajustant le sol.'),
        ['revamb'], doi='10.1007/s12088-024-01408-1'),
]), t('Para saber cuánto aporta el consorcio hace falta comparar con el mismo suelo tratado igual (removido, aireado, con nutrientes) pero sin bacterias añadidas; sin ese control, la bajada puede deberse en parte a las bacterias que ya estaban. Y ni las SynComs ni los consorcios sirven para los PFAS: el enlace carbono-flúor casi ningún microbio lo rompe. Lo contamos en ',
      'To know how much the consortium contributes, you need to compare it with the same soil treated the same way (turned, aerated, fertilised) but without added bacteria; without that control, part of the drop may be due to the bacteria already there. And neither SynComs nor consortia work on PFAS: hardly any microbe can break the carbon–fluorine bond. We cover it in ',
      'Pour savoir ce qu’apporte le consortium, il faut comparer avec le même sol traité de la même façon (retourné, aéré, fertilisé) mais sans bactéries ajoutées ; sans ce témoin, une partie de la baisse peut venir des bactéries déjà présentes. Et ni les SynComs ni les consortiums ne marchent sur les PFAS : presque aucun microbe ne casse la liaison carbone-fluor. Nous en parlons dans ') + PFAS + '.'))


def row(where, what, status, links):
    a = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in links)
    cls, label = status
    return f'        <tr><td>{where}</td><td>{what} {a}</td><td><span class="st {cls}">{label}</span></td></tr>'


OK = ('ok', t('Vigente', 'In force', 'En vigueur'))
NO = ('part', t('No aplica a consorcios naturales', 'Doesn’t cover natural consortia', 'Ne couvre pas les consortiums naturels'))
# VERIFICAR (Antonio): fechas y enlaces de LBOGM, TSCA (40 CFR 725) y la frase sobre NOM-138.
reg_rows = [
    row(t('Unión Europea', 'European Union', 'Union européenne'),
        t('Directiva 2001/18/CE sobre la liberación intencional de organismos modificados genéticamente: una cepa modificada necesita evaluación de riesgo y autorización antes de salir al ambiente. Las bacterias aisladas de la naturaleza, aunque se mezclen en una SynCom, no entran.',
          'Directive 2001/18/EC on the deliberate release of genetically modified organisms: a modified strain needs a risk assessment and authorisation before release into the environment. Bacteria isolated from nature, even when mixed into a SynCom, aren’t covered.',
          'Directive 2001/18/CE relative à la dissémination volontaire d’organismes génétiquement modifiés : une souche modifiée doit être évaluée et autorisée avant d’être libérée dans l’environnement. Les bactéries isolées de la nature, même mélangées dans une SynCom, n’en relèvent pas.'),
        NO, [('EUR-Lex', 'https://eur-lex.europa.eu/eli/dir/2001/18/oj')]),
    row(t('México', 'Mexico', 'Mexique'),
        t('Ley de Bioseguridad de Organismos Genéticamente Modificados (DOF, 18 de marzo de 2005): pide permiso para liberar organismos modificados, también para biorremediación. Los consorcios de bacterias naturales quedan fuera.',
          'Biosafety Law on Genetically Modified Organisms (DOF, 18 March 2005): a permit is needed to release modified organisms, including for bioremediation. Consortia of natural bacteria fall outside it.',
          'Loi de biosécurité sur les organismes génétiquement modifiés (DOF, 18 mars 2005) : il faut un permis pour libérer des organismes modifiés, y compris pour la biorémédiation. Les consortiums de bactéries naturelles n’en relèvent pas.'),
        NO, [('Cámara de Diputados', 'https://www.diputados.gob.mx/LeyesBiblio/pdf/LBOGM.pdf')]),
    row(t('México', 'Mexico', 'Mexique'),
        t('NOM-138-SEMARNAT/SSA1-2012: fija cuántos hidrocarburos puede tener un suelo al terminar la limpieza, no con qué técnica se llega. La biorremediación vale si alcanza esos límites.',
          'NOM-138-SEMARNAT/SSA1-2012: it sets how much hydrocarbon a soil may contain after clean-up, not which technique gets it there. Bioremediation counts if it meets those limits.',
          'NOM-138-SEMARNAT/SSA1-2012 : elle fixe la teneur en hydrocarbures qu’un sol peut garder après dépollution, pas la technique pour y arriver. La biorémédiation est valable si elle atteint ces limites.'),
        OK, [(t('Tema anterior', 'Previous topic', 'Sujet précédent'), '../../ciencia-ambiente/petroleo-derrames/')]),
    row(t('EE. UU.', 'US', 'États-Unis'),
        t('Ley de Control de Sustancias Tóxicas (TSCA), 40 CFR parte 725: la EPA revisa antes de su uso los microbios «intergenéricos», con genes de otro género. Las bacterias naturales no necesitan ese aviso.',
          'Toxic Substances Control Act (TSCA), 40 CFR part 725: the EPA reviews “intergeneric” microbes, carrying genes from another genus, before they are used. Natural bacteria don’t need that notice.',
          'Loi sur le contrôle des substances toxiques (TSCA), 40 CFR partie 725 : l’EPA examine avant usage les microbes « intergénériques », porteurs de gènes d’un autre genre. Les bactéries naturelles n’ont pas besoin de cette notification.'),
        NO, [('eCFR', 'https://www.ecfr.gov/current/title-40/chapter-I/subchapter-R/part-725')]),
]

S.append(f'''  <section>
    <div class="frame"><h2>{t('Regulación en Europa y América', 'Regulation in Europe and the Americas', 'Réglementation en Europe et en Amérique')}</h2></div>
    <p class="note">{t('Las normas de bioseguridad se escribieron para organismos modificados genéticamente. Una SynCom hecha con bacterias aisladas de la naturaleza no necesita ese permiso; lo que sí se regula es el resultado, los hidrocarburos que quedan en el suelo.',
                       'Biosafety rules were written for genetically modified organisms. A SynCom made from bacteria isolated from nature doesn’t need that permit; what is regulated is the result, the hydrocarbons left in the soil.',
                       'Les règles de biosécurité ont été écrites pour les organismes génétiquement modifiés. Une SynCom faite de bactéries isolées de la nature n’a pas besoin de ce permis ; ce qui est réglementé, c’est le résultat : les hydrocarbures qui restent dans le sol.')}</p>
    <div class="reg-wrap">
    <table class="reg">
      <thead><tr><th>{t('Dónde', 'Where', 'Où')}</th><th>{t('Qué', 'What', 'Quoi')}</th><th>{t('Estado', 'Status', 'Statut')}</th></tr></thead>
      <tbody>
{chr(10).join(reg_rows)}
      </tbody>
    </table>
    </div>
  </section>
''')

html = page(
    title_tag='Bacterias en equipo: ¿pueden limpiar un derrame de petróleo?',
    description='Las fuentes detrás de la story sobre comunidades sintéticas de bacterias (SynComs) para limpiar petróleo: cómo se arman, el reparto de tareas, una prueba con 250 toneladas de suelo, por qué fallan en campo y la regulación en Europa y América. / The sources behind the story on bacterial teams that clean up oil.',
    h1=t('Bacterias en equipo: <em>las fuentes</em>', 'Bacteria as a team: <em>the sources</em>', 'Des bactéries en équipe&nbsp;: <em>les sources</em>'),
    lede=t('Una sola bacteria no puede con todo el petróleo, así que se arman equipos: comunidades sintéticas (SynComs) o consorcios que se reparten el trabajo. En el laboratorio funcionan; en campo, no siempre. Aquí están los estudios detrás de cada cifra de la story, con el tipo de evidencia de cada uno y lo que no demuestran.',
           'No single bacterium can handle all of oil, so teams are built: synthetic communities (SynComs) or consortia that share the work. In the lab they work; in the field, not always. Here are the studies behind each number in the story, with the type of evidence for each and what they don’t show.',
           'Aucune bactérie ne vient seule à bout de tout le pétrole, alors on forme des équipes : communautés synthétiques (SynComs) ou consortiums qui se partagent le travail. Au labo, ça marche ; sur le terrain, pas toujours. Voici les études derrière chaque chiffre de la story, avec le type de preuve de chacune et ce qu’elles ne montrent pas.'),
    legend_html=legend(['revamb', 'labx', 'exp']),
    sections=S,
    alt='Las stories en español, inglés y francés: Bacterias en equipo: ¿pueden limpiar un derrame de petróleo? / Bacteria as a team: can they clean up an oil spill? / Des bactéries en équipe : peuvent-elles nettoyer une marée noire ?',
    footer=t('Contenido divulgativo; no sustituye el consejo profesional.',
             'For general information only, not professional advice.',
             'Contenu de vulgarisation, pas un avis professionnel.'),
    cat='tecnologia',
)
html = html.replace(t('Evidencia revisada: oct 2026', 'Evidence reviewed: Oct 2026', 'Preuves revues : oct. 2026'),
                    t('Evidencia revisada: dic 2026', 'Evidence reviewed: Dec 2026', 'Preuves revues : déc. 2026'), 1)
assert 'dic 2026' in html
(OUT / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(html))
