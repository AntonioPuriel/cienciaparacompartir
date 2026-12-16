"""Genera ciencia-ambiente/petroleo-derrames/index.html (ES/EN/FR), con tabla de regulación.
Primer tema de la serie «Petróleo» (ambiente → tecnología → salud). Qué técnicas limpian (bacterias, SynComs)
va en el tema 2 y los efectos en la salud en el tema 3: aquí se anuncian, no se adelantan.
Después: python tools/add_serie_petroleo.py (desde la raíz) y python render_fuentes.py <carpeta>."""
import sys, pathlib
import healthkit
from healthkit import t, section, ref, legend, page

# Etiquetas de ambiente (como en sargazo): medición y revisión, con su propia leyenda.
healthkit.CH['med'] = ('obs', t('Medición', 'Measurement', 'Mesures'))
healthkit.CH['revamb'] = ('rev', t('Revisión', 'Review', 'Revue'))
healthkit.LEGEND_ITEMS['med'] = t('Datos medidos en el mar o en la costa: muestras de agua, sedimento, playa o bacterias.',
                                  'Data measured at sea or on the shore: samples of water, sediment, beach or bacteria.',
                                  'Données mesurées en mer ou sur la côte : échantillons d’eau, de sédiment, de plage ou de bactéries.')
healthkit.LEGEND_ITEMS['revamb'] = t('Síntesis de expertos sobre lo publicado.',
                                     'Expert synthesis of the published work.',
                                     'Synthèse d’experts sur les travaux publiés.')

OUT = pathlib.Path(sys.argv[1])
S = []

S.append(section(t('A dónde va el crudo', 'Where the oil goes', 'Où va le brut'), '\n'.join([
    ref('Passow U, Overton EB · Annual Review of Marine Science · 2021; 13: 109-136',
        'The complexity of spills: the fate of the <i>Deepwater Horizon</i> oil',
        t('Revisión de una década de estudios sobre el mayor derrame marino de EE. UU. El pozo Macondo, a 1500 metros de profundidad, soltó crudo al golfo de México durante 87 días de 2010. Una parte subió a la superficie y llegó a la costa, otra quedó disuelta en una pluma profunda y otra se hundió pegada a partículas y moco de plancton (la «nieve marina de petróleo»). En el fondo, frío, oscuro y con poco oxígeno, ese crudo se degrada muy despacio.',
          'A review of a decade of studies on the largest marine spill in US history. The Macondo well, 1,500 metres deep, released oil into the Gulf of Mexico for 87 days in 2010. Some rose to the surface and reached the coast, some stayed dissolved in a deep plume and some sank stuck to particles and plankton mucus (“marine oil snow”). On the cold, dark, low-oxygen seafloor, that oil breaks down very slowly.',
          'Revue d’une décennie d’études sur la plus grande marée noire marine des États-Unis. Le puits Macondo, à 1 500 mètres de profondeur, a libéré du brut dans le golfe du Mexique pendant 87 jours en 2010. Une partie est remontée en surface et a atteint la côte, une autre est restée dissoute dans un panache profond et une autre a coulé, collée à des particules et au mucus du plancton (la « neige marine pétrolière »). Sur le fond, froid, sombre et pauvre en oxygène, ce brut se dégrade très lentement.'),
        ['revamb'], doi='10.1146/annurev-marine-032320-095153'),
    ref('Hazen TC, Dubinsky EA, DeSantis TZ, et al. · Science · 2010; 330: 204-208',
        'Deep-sea oil plume enriches indigenous oil-degrading bacteria',
        t('Midieron la pluma de crudo que se formó a unos 1100 metros de profundidad durante el derrame de Deepwater Horizon. Ahí se multiplicaron bacterias que ya vivían en el agua fría del golfo, sobre todo γ-proteobacterias adaptadas al frío, sin que nadie las añadiera. Calcularon que los alcanos, la parte más fácil de comer del petróleo, bajaban a la mitad en 1,2 a 6,1 días.',
          'They measured the oil plume that formed about 1,100 metres deep during the Deepwater Horizon spill. Bacteria already living in the Gulf’s cold water multiplied there, mostly cold-adapted γ-proteobacteria, without anyone adding them. They estimated that the alkanes, the easiest part of oil to eat, halved in 1.2 to 6.1 days.',
          'Ils ont mesuré le panache de brut formé vers 1 100 mètres de profondeur pendant la marée noire de Deepwater Horizon. Des bactéries qui vivaient déjà dans l’eau froide du golfe s’y sont multipliées, surtout des γ-protéobactéries adaptées au froid, sans que personne ne les ajoute. Ils ont estimé que les alcanes, la partie du pétrole la plus facile à manger, diminuaient de moitié en 1,2 à 6,1 jours.'),
        ['med'], doi='10.1126/science.1195979', old=True),
]), t('Hazen mide los alcanos de la pluma profunda, no todo el petróleo: los compuestos pesados, como los hidrocarburos aromáticos policíclicos (HAP) y los asfaltenos, se degradan mucho más despacio. Cuánto crudo acabó en cada sitio (superficie, costa, agua, fondo) son estimaciones con márgenes amplios.',
      'Hazen measures the alkanes in the deep plume, not all of the oil: heavy compounds such as polycyclic aromatic hydrocarbons (PAHs) and asphaltenes break down far more slowly. How much oil ended up where (surface, coast, water, seafloor) are estimates with wide margins.',
      'Hazen mesure les alcanes du panache profond, pas tout le pétrole : les composés lourds, comme les hydrocarbures aromatiques polycycliques (HAP) et les asphaltènes, se dégradent beaucoup plus lentement. La quantité de brut arrivée à chaque endroit (surface, côte, eau, fond) repose sur des estimations aux marges larges.')))

S.append(section(t('Lo que se queda', 'What stays behind', 'Ce qui reste'), '\n'.join([
    ref('Heintz R, McCarrel A, Lindeberg M · Exxon Valdez Oil Spill Trustee Council · 2023 · proyecto 21200114-P',
        'Extending the Timeline for Lingering Oil in Prince William Sound',
        t('Informe final de un proyecto que vuelve a muestrear las playas de Prince William Sound (Alaska), donde encalló el Exxon Valdez en 1989. Más de tres décadas después, todavía encontraron crudo enterrado bajo las piedras y la grava de algunas playas, protegido del oxígeno y de las olas, y poco cambiado respecto al de los primeros años.',
          'Final report of a project that resampled the beaches of Prince William Sound (Alaska), where the Exxon Valdez ran aground in 1989. More than three decades later, they still found oil buried under the stones and gravel of some beaches, shielded from oxygen and waves, and little changed from the early years.',
          'Rapport final d’un projet qui a de nouveau échantillonné les plages de Prince William Sound (Alaska), où l’Exxon Valdez s’est échoué en 1989. Plus de trois décennies après, ils ont encore trouvé du brut enfoui sous les galets et le gravier de certaines plages, à l’abri de l’oxygène et des vagues, et peu changé par rapport aux premières années.'),
        ['med'], url='https://evostc.state.ak.us/media/7983/21200114-p_lingering-oil-final-report.pdf',
        label='evostc.state.ak.us (informe final, PDF)'),
]), t('Es un informe técnico, no un artículo revisado por pares. Que quede crudo en unas cuantas playas protegidas no quiere decir que toda la costa siga igual: la mayor parte del petróleo superficial desapareció en los primeros años. Lo que muestra es que, enterrado y sin oxígeno, el petróleo puede durar décadas.',
      'It’s a technical report, not a peer-reviewed paper. Oil remaining on a few sheltered beaches doesn’t mean the whole coast is unchanged: most of the surface oil was gone within the first years. What it shows is that, buried and without oxygen, oil can last for decades.',
      'C’est un rapport technique, pas un article évalué par les pairs. Qu’il reste du brut sur quelques plages abritées ne veut pas dire que toute la côte est restée la même : l’essentiel du pétrole de surface a disparu dans les premières années. Ce qu’il montre, c’est qu’enfoui et sans oxygène, le pétrole peut durer des décennies.')))

S.append(section(t('México: el Ixtoc I', 'Mexico: Ixtoc I', 'Le Mexique : Ixtoc I'), '\n'.join([
    ref('Soto LA, Botello AV, Licea-Durán S, et al. · Frontiers in Marine Science · 2014; 1: 57',
        'The environmental legacy of the Ixtoc-I oil spill in Campeche Sound, southwestern Gulf of Mexico',
        t('Revisión de lo que se sabe del derrame del pozo Ixtoc I, en la sonda de Campeche. Reventó en junio de 1979 y no se cerró hasta marzo de 1980: unos 9 meses en los que salieron más de 3,4 millones de barriles. Fue uno de los mayores derrames de la historia, pero apenas se estudiaron sus efectos a largo plazo en el sur del golfo de México.',
          'A review of what is known about the Ixtoc I well blowout in Campeche Sound. It blew out in June 1979 and was not capped until March 1980: about 9 months in which more than 3.4 million barrels escaped. It was one of the largest spills in history, yet its long-term effects in the southern Gulf of Mexico were barely studied.',
          'Revue de ce que l’on sait de l’éruption du puits Ixtoc I, dans la sonde de Campeche. Il a éclaté en juin 1979 et n’a été fermé qu’en mars 1980 : environ 9 mois pendant lesquels plus de 3,4 millions de barils se sont échappés. Ce fut l’une des plus grandes marées noires de l’histoire, mais ses effets à long terme dans le sud du golfe du Mexique ont été à peine étudiés.'),
        ['revamb'], doi='10.3389/fmars.2014.00057', old=True),
]), t('Que se haya estudiado poco no quiere decir que no dejara huella: quiere decir que no sabemos cuánta. Los volúmenes del Ixtoc I son estimaciones de la época.',
      'Being little studied doesn’t mean it left no mark: it means we don’t know how much. Ixtoc I volumes are estimates from the time.',
      'Avoir été peu étudiée ne veut pas dire qu’elle n’a pas laissé de trace : cela veut dire qu’on ne sait pas laquelle. Les volumes d’Ixtoc I sont des estimations de l’époque.')))


def row(where, what, status, links):
    a = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in links)
    cls, label = status
    return f'        <tr><td>{where}</td><td>{what} {a}</td><td><span class="st {cls}">{label}</span></td></tr>'


OK = ('ok', t('Vigente', 'In force', 'En vigueur'))
MX = t('México', 'Mexico', 'Mexique')
EU = t('Unión Europea', 'European Union', 'Union européenne')
# VERIFICAR (Antonio): fechas y enlaces de NOM-138, LFRA y CONAMA 420 antes del commit.
reg_rows = [
    row(MX, t('NOM-138-SEMARNAT/SSA1-2012 (DOF, 10 de septiembre de 2013): límites máximos de hidrocarburos en suelo según su uso (agrícola, residencial o industrial) y cómo muestrear y remediar un suelo contaminado.',
              'NOM-138-SEMARNAT/SSA1-2012 (DOF, 10 September 2013): maximum limits for hydrocarbons in soil by land use (agricultural, residential or industrial) and how to sample and remediate contaminated soil.',
              'NOM-138-SEMARNAT/SSA1-2012 (DOF, 10 septembre 2013) : limites maximales d’hydrocarbures dans les sols selon leur usage (agricole, résidentiel ou industriel) et comment échantillonner et dépolluer un sol contaminé.'),
        OK, [('DOF', 'https://www.dof.gob.mx/nota_detalle.php?codigo=5313544&fecha=10/09/2013')]),
    row(MX, t('Ley Federal de Responsabilidad Ambiental (DOF, 7 de junio de 2013): quien daña el ambiente debe repararlo o, si no se puede, compensarlo.',
              'Federal Environmental Liability Law (DOF, 7 June 2013): whoever damages the environment must repair it or, if that’s not possible, compensate for it.',
              'Loi fédérale de responsabilité environnementale (DOF, 7 juin 2013) : qui endommage l’environnement doit le réparer ou, si ce n’est pas possible, compenser.'),
        OK, [('Cámara de Diputados', 'https://www.diputados.gob.mx/LeyesBiblio/pdf/LFRA.pdf')]),
    row(t('EE. UU.', 'US', 'États-Unis'), t('Oil Pollution Act (1990), aprobada tras el Exxon Valdez: quien derrama paga la limpieza y los daños, crea un fondo para cuando no paga y obliga a los petroleros nuevos a llevar doble casco.',
              'Oil Pollution Act (1990), passed after the Exxon Valdez: the spiller pays for clean-up and damages, it creates a fund for when they don’t, and it requires new tankers to have double hulls.',
              'Oil Pollution Act (1990), adoptée après l’Exxon Valdez : le pollueur paie le nettoyage et les dommages, elle crée un fonds pour quand il ne paie pas et impose la double coque aux nouveaux pétroliers.'),
        OK, [('EPA', 'https://www.epa.gov/laws-regulations/summary-oil-pollution-act')]),
    row(EU, t('Directiva 2004/35/CE de responsabilidad medioambiental: «quien contamina, paga», con obligación de reparar los daños al suelo, al agua y a las especies protegidas.',
              'Environmental Liability Directive 2004/35/EC: “polluter pays”, with a duty to repair damage to soil, water and protected species.',
              'Directive 2004/35/CE sur la responsabilité environnementale : « pollueur-payeur », avec l’obligation de réparer les dommages au sol, à l’eau et aux espèces protégées.'),
        OK, [('EUR-Lex', 'https://eur-lex.europa.eu/eli/dir/2004/35/oj')]),
    row(EU, t('Directiva 2013/30/UE sobre la seguridad de las operaciones de petróleo y gas mar adentro, aprobada tras Deepwater Horizon: planes de emergencia y responsabilidad de las empresas por los daños.',
              'Directive 2013/30/EU on the safety of offshore oil and gas operations, adopted after Deepwater Horizon: emergency plans and company liability for damage.',
              'Directive 2013/30/UE relative à la sécurité des opérations pétrolières et gazières en mer, adoptée après Deepwater Horizon : plans d’urgence et responsabilité des entreprises pour les dommages.'),
        OK, [('EUR-Lex', 'https://eur-lex.europa.eu/eli/dir/2013/30/oj')]),
    row(t('Brasil', 'Brazil', 'Brésil'), t('Resolución CONAMA 420/2009: valores de referencia de calidad del suelo, incluidos hidrocarburos, y cómo gestionar las áreas contaminadas.',
              'CONAMA Resolution 420/2009: soil quality reference values, including hydrocarbons, and how to manage contaminated sites.',
              'Résolution CONAMA 420/2009 : valeurs de référence de qualité des sols, hydrocarbures compris, et gestion des sites contaminés.'),
        OK, [('CONAMA', 'https://conama.mma.gov.br/?option=com_sisconama&task=arquivo.download&id=620')]),
]

S.append(f'''  <section>
    <div class="frame"><h2>{t('Regulación en Europa y América', 'Regulation in Europe and the Americas', 'Réglementation en Europe et en Amérique')}</h2></div>
    <p class="note">{t('Varias de estas normas nacieron después de un gran derrame: la Oil Pollution Act tras el Exxon Valdez y la directiva europea de 2013 tras Deepwater Horizon. Dicen quién paga y hasta dónde hay que limpiar; qué técnicas sirven para hacerlo, bacterias incluidas, es el tema siguiente de la serie.',
                       'Several of these rules were born after a major spill: the Oil Pollution Act after the Exxon Valdez and the 2013 European directive after Deepwater Horizon. They say who pays and how far clean-up must go; which techniques work, bacteria included, is the next topic in the series.',
                       'Plusieurs de ces règles sont nées après une grande marée noire : l’Oil Pollution Act après l’Exxon Valdez et la directive européenne de 2013 après Deepwater Horizon. Elles disent qui paie et jusqu’où il faut dépolluer ; quelles techniques marchent, bactéries comprises, c’est le sujet suivant de la série.')}</p>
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
    title_tag='Petróleo derramado: ¿a dónde va y cuánto tarda en irse?',
    description='Las fuentes detrás de la story sobre el petróleo derramado: Deepwater Horizon, las bacterias de la pluma profunda, el crudo que sigue en Alaska, el Ixtoc I en Campeche y la regulación en Europa y América. / The sources behind the story on spilled oil.',
    h1=t('Petróleo derramado: <em>las fuentes</em>', 'Spilled oil: <em>the sources</em>', 'Pétrole déversé&nbsp;: <em>les sources</em>'),
    lede=t('Cuando se derrama petróleo, una parte se la comen las bacterias del mar en días y otra se queda décadas en el fondo o enterrada en la costa. Aquí están los estudios detrás de cada cifra de la story, de Deepwater Horizon al Ixtoc I de Campeche, con el tipo de evidencia de cada uno y lo que no demuestran.',
           'When oil is spilled, sea bacteria eat some of it within days and some stays for decades on the seafloor or buried on the coast. Here are the studies behind each number in the story, from Deepwater Horizon to Ixtoc I in Campeche, with the type of evidence for each and what they don’t show.',
           'Quand du pétrole est déversé, les bactéries marines en mangent une partie en quelques jours et une autre reste des décennies au fond ou enfouie sur la côte. Voici les études derrière chaque chiffre de la story, de Deepwater Horizon à Ixtoc I à Campeche, avec le type de preuve de chacune et ce qu’elles ne montrent pas.'),
    legend_html=legend(['revamb', 'med']),
    sections=S,
    alt='Las stories en español, inglés y francés: Petróleo derramado: ¿a dónde va y cuánto tarda en irse? / Spilled oil: where does it go and how long does it take to leave? / Pétrole déversé : où va-t-il et combien de temps met-il à partir ?',
    footer=t('Contenido divulgativo; no sustituye el consejo profesional.',
             'For general information only, not professional advice.',
             'Contenu de vulgarisation, pas un avis professionnel.'),
    cat='ambiente',
)
html = html.replace(t('Evidencia revisada: oct 2026', 'Evidence reviewed: Oct 2026', 'Preuves revues : oct. 2026'),
                    t('Evidencia revisada: dic 2026', 'Evidence reviewed: Dec 2026', 'Preuves revues : déc. 2026'), 1)
assert 'dic 2026' in html
(OUT / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(html))
