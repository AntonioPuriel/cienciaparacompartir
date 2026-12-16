"""Genera ciencia-salud/petroleo-salud/index.html (ES/EN/FR), con tabla de regulación.
Tercer tema de la serie «Petróleo» (ambiente → tecnología → salud).
Después: python tools/add_serie_petroleo.py (desde la raíz) y python render_fuentes.py <carpeta>."""
import sys, pathlib
import healthkit
from healthkit import t, section, ref, legend, page

healthkit.CH['scop'] = ('rev', t('Revisión de alcance', 'Scoping review', 'Revue de portée'))
healthkit.LEGEND_ITEMS['scop'] = t('Reúne y ordena lo publicado sobre un tema sin combinar los resultados en una cifra.',
                                   'Gathers and maps what has been published on a topic without pooling the results into one number.',
                                   'Rassemble et classe ce qui a été publié sur un sujet sans combiner les résultats en un chiffre.')

OUT = pathlib.Path(sys.argv[1])
S = []

S.append(section(t('Quienes limpiaron Deepwater Horizon', 'Those who cleaned up Deepwater Horizon', 'Ceux qui ont nettoyé Deepwater Horizon'), '\n'.join([
    ref('Lawrence KG, Niehoff NM, Keil AP, et al. · Environment International · 2022; 167: 107433',
        'Associations between airborne crude oil chemicals and symptom-based asthma',
        t('El estudio GuLF sigue a casi 25 000 personas que trabajaron en la limpieza del derrame de 2010 y a 7671 que se capacitaron pero no trabajaron. Entre 19 018 trabajadores sin asma previa, el asma nueva de 1 a 3 años después (definida por silbidos en el pecho o diagnóstico médico) fue un 60 % más frecuente que entre quienes no trabajaron (RR 1,60; IC 95 %: 1,38-1,85). El riesgo subía con la exposición estimada a hidrocarburos totales y a benceno, tolueno, etilbenceno, xilenos y hexano (BTEX-H).',
          'The GuLF Study follows almost 25,000 people who worked on the 2010 spill clean-up and 7,671 who were trained but didn’t work. Among 19,018 workers without prior asthma, new asthma 1 to 3 years later (defined by wheezing or a doctor’s diagnosis) was 60% more common than among those who didn’t work (RR 1.60; 95% CI 1.38-1.85). Risk rose with estimated exposure to total hydrocarbons and to benzene, toluene, ethylbenzene, xylenes and hexane (BTEX-H).',
          'L’étude GuLF suit près de 25 000 personnes qui ont travaillé au nettoyage de la marée noire de 2010 et 7 671 qui ont été formées sans travailler. Parmi 19 018 travailleurs sans asthme préalable, l’asthme nouveau 1 à 3 ans après (défini par des sifflements ou un diagnostic médical) était 60 % plus fréquent que chez ceux qui n’ont pas travaillé (RR 1,60 ; IC 95 % : 1,38-1,85). Le risque augmentait avec l’exposition estimée aux hydrocarbures totaux et au benzène, toluène, éthylbenzène, xylènes et hexane (BTEX-H).'),
        ['obs'], doi='10.1016/j.envint.2022.107433'),
    ref('Cowan KN, Werder EJ, Lawrence KG, et al. · Science of the Total Environment · 2025; 998: 180159',
        'Associations between airborne crude oil chemicals and neurological symptoms among workers in the Gulf Long-term Follow-up Study',
        t('En 23 641 trabajadores del mismo estudio GuLF, preguntaron por síntomas del último mes, de 1 a 3 años después del derrame: mareos, migrañas, hormigueo o entumecimiento, visión borrosa y otros. Quienes estuvieron en la cuarta parte más expuesta a hidrocarburos tenían casi el doble de probabilidad de tener dos o más síntomas que la cuarta parte menos expuesta (razón de prevalencias 1,94; IC 95 %: 1,75-2,15). La relación aparecía con exposiciones por debajo de los límites laborales recomendados.',
          'In 23,641 workers from the same GuLF Study, they asked about symptoms in the past month, 1 to 3 years after the spill: dizziness, migraines, tingling or numbness, blurred vision and others. Those in the most exposed quarter for hydrocarbons were almost twice as likely to have two or more symptoms as the least exposed quarter (prevalence ratio 1.94; 95% CI 1.75-2.15). The link appeared at exposures below recommended occupational limits.',
          'Chez 23 641 travailleurs de la même étude GuLF, ils ont demandé les symptômes du dernier mois, 1 à 3 ans après la marée noire : vertiges, migraines, fourmillements ou engourdissements, vision floue et d’autres. Le quart le plus exposé aux hydrocarbures avait presque deux fois plus de chances d’avoir deux symptômes ou plus que le quart le moins exposé (rapport de prévalence 1,94 ; IC 95 % : 1,75-2,15). Le lien apparaissait à des expositions inférieures aux limites professionnelles recommandées.'),
        ['obs'], doi='10.1016/j.scitotenv.2025.180159'),
    ref('Rusiecki JA, Denic-Roberts H, Thomas DL, et al. · Environmental Research · 2022; 203: 111824',
        'Incidence of chronic respiratory conditions among oil spill responders: Five years of follow-up in the Deepwater Horizon Oil Spill Coast Guard Cohort study',
        t('Siguieron 5 años los registros médicos de 45 193 miembros de la Guardia Costera de EE. UU. Comparando a quienes participaron en la respuesta con quienes no, las diferencias fueron débiles. Pero entre los que participaron, quienes dijeron haber respirado vapores de crudo tuvieron más sinusitis crónica (HR 1,55) y más EPOC y enfermedades afines (HR 1,43) que quienes no.',
          'They followed the medical records of 45,193 US Coast Guard members for 5 years. Comparing responders with non-responders, differences were weak. But among responders, those who reported breathing crude oil vapours had more chronic sinusitis (HR 1.55) and more COPD and related conditions (HR 1.43) than those who didn’t.',
          'Ils ont suivi pendant 5 ans les dossiers médicaux de 45 193 membres de la Garde côtière des États-Unis. En comparant ceux qui ont participé à la réponse aux autres, les différences étaient faibles. Mais parmi les participants, ceux qui ont déclaré avoir respiré des vapeurs de brut avaient plus de sinusite chronique (HR 1,55) et plus de BPCO et affections apparentées (HR 1,43).'),
        ['obs'], doi='10.1016/j.envres.2021.111824'),
]), t('Son cohortes grandes y con mediciones de aire, pero los síntomas y buena parte del asma se basan en lo que contó cada persona, y la exposición de cada trabajador se estimó a partir de su puesto, no se midió en él. Con el diagnóstico médico de asma solo, la asociación fue menos clara. Muestran asociación y una relación dosis-respuesta, no causa demostrada.',
      'These are large cohorts with air measurements, but the symptoms and much of the asthma are based on what each person reported, and each worker’s exposure was estimated from their job, not measured on them. With doctor-diagnosed asthma alone, the association was less clear. They show association and a dose-response relationship, not proven cause.',
      'Ce sont de grandes cohortes avec des mesures de l’air, mais les symptômes et une bonne partie de l’asthme reposent sur ce que chacun a déclaré, et l’exposition de chaque travailleur a été estimée à partir de son poste, pas mesurée sur lui. Avec le seul diagnostic médical d’asthme, l’association était moins nette. Elles montrent une association et une relation dose-réponse, pas une cause démontrée.')))

S.append(section(t('Quienes viven cerca', 'Those who live nearby', 'Ceux qui vivent à côté'), '\n'.join([
    ref('Bruederle A, Hodler R · PNAS · 2019; 116: 5467-5471',
        'Effect of oil spills on infant mortality in Nigeria',
        t('Cruzaron el registro de derrames en tierra del delta del Níger con encuestas de salud. Compararon hermanos de la misma madre concebidos antes y después de un derrame cercano. Un derrame cerca de casa antes de la concepción aumentó la mortalidad neonatal en 38 muertes por cada 1000 nacidos vivos, alrededor del doble de la media. Los derrames durante el embarazo no mostraron efecto, y el aumento se mantenía varios años.',
          'They linked the record of onshore spills in the Niger Delta with health surveys. They compared siblings born to the same mother, conceived before and after a nearby spill. A spill near home before conception raised neonatal mortality by 38 deaths per 1,000 live births, about double the average. Spills during pregnancy showed no effect, and the increase persisted for several years.',
          'Ils ont croisé le registre des marées noires à terre du delta du Niger avec des enquêtes de santé. Ils ont comparé des frères et sœurs de la même mère, conçus avant et après une marée noire proche. Une marée noire près de chez soi avant la conception a augmenté la mortalité néonatale de 38 décès pour 1 000 naissances vivantes, environ le double de la moyenne. Les marées noires pendant la grossesse n’ont pas montré d’effet, et la hausse durait plusieurs années.'),
        ['obs'], doi='10.1073/pnas.1818303116', old=True),
    ref('Lin CK, Hsu YT, Brown KD, et al. · Environmental Pollution · 2020; 258: 113476',
        'Residential exposure to petrochemical industrial complexes and the risk of leukemia: A systematic review and exposure-response meta-analysis',
        t('Metaanálisis de 7 estudios observacionales con 2322 casos de leucemia. Vivir a menos de 8 km de un complejo petroquímico se asoció con un 36 % más de leucemia (RR 1,36; IC 95 %: 1,14-1,62), sin diferencias por sexo ni edad. La asociación aparecía a partir de 10 años de seguimiento y crecía con el tiempo.',
          'A meta-analysis of 7 observational studies with 2,322 leukaemia cases. Living less than 8 km from a petrochemical complex was associated with 36% more leukaemia (RR 1.36; 95% CI 1.14-1.62), with no differences by sex or age. The association appeared after 10 years of follow-up and grew over time.',
          'Méta-analyse de 7 études observationnelles avec 2 322 cas de leucémie. Vivre à moins de 8 km d’un complexe pétrochimique était associé à 36 % de leucémies en plus (RR 1,36 ; IC 95 % : 1,14-1,62), sans différence selon le sexe ou l’âge. L’association apparaissait après 10 ans de suivi et augmentait avec le temps.'),
        ['meta'], doi='10.1016/j.envpol.2019.113476'),
    ref('Onyije FM, Hosseini B, Togawa K, Schüz J, Olsson A · IJERPH · 2021; 18: 4343',
        'Cancer Incidence and Mortality among Petroleum Industry Workers and Residents Living in Oil Producing Communities: A Systematic Review and Meta-Analysis',
        t('Revisión sistemática de la Agencia Internacional de Investigación sobre el Cáncer (IARC). En los trabajadores del petróleo encontró más mesotelioma, mieloma múltiple, melanoma y cánceres de próstata y vejiga. Vivir cerca de instalaciones petroleras se asoció con casi el doble de leucemia infantil (ES 1,90; IC 95 %: 1,34-2,70). Los autores advierten que muy pocos estudios midieron la exposición real.',
          'A systematic review by the International Agency for Research on Cancer (IARC). Among petroleum workers it found more mesothelioma, multiple myeloma, melanoma and prostate and bladder cancers. Living near petroleum facilities was associated with almost double the childhood leukaemia (ES 1.90; 95% CI 1.34-2.70). The authors warn that very few studies measured actual exposure.',
          'Revue systématique du Centre international de recherche sur le cancer (CIRC). Chez les travailleurs du pétrole, elle trouve plus de mésothéliomes, de myélomes multiples, de mélanomes et de cancers de la prostate et de la vessie. Vivre près d’installations pétrolières était associé à presque deux fois plus de leucémies de l’enfant (ES 1,90 ; IC 95 % : 1,34-2,70). Les auteurs préviennent que très peu d’études ont mesuré l’exposition réelle.'),
        ['meta'], doi='10.3390/ijerph18084343'),
]), t('Bruederle compara hermanos, lo que descarta muchas diferencias entre familias, pero sigue siendo un estudio observacional. Los metaanálisis usan la distancia como medida de exposición: no saben cuánto benceno respiró cada persona, y reúnen pocos estudios.',
      'Bruederle compares siblings, which rules out many differences between families, but it’s still an observational study. The meta-analyses use distance as the measure of exposure: they don’t know how much benzene each person breathed, and they pool few studies.',
      'Bruederle compare des frères et sœurs, ce qui écarte beaucoup de différences entre familles, mais cela reste une étude observationnelle. Les méta-analyses utilisent la distance comme mesure de l’exposition : elles ne savent pas combien de benzène chacun a respiré, et elles regroupent peu d’études.')))

S.append(section(t('Latinoamérica: la Amazonía de Ecuador', 'Latin America: Ecuador’s Amazon', 'Amérique latine : l’Amazonie équatorienne'), '\n'.join([
    ref('Uyttersprot T, Janssens F, Fernandes D, Zhang WH · IJERPH · 2022; 19: 2674',
        'Exploring the Link between Oil Exploitation and Cancer in the Indigenous Population of Ecuador: A Scoping Review',
        t('Revisión de lo publicado sobre cáncer en pueblos indígenas de la Amazonía ecuatoriana, donde se extrae petróleo desde los años 70. Encontraron una asociación clara pero inconsistente entre la exposición al petróleo y el cáncer: unos estudios ven un exceso y otros no. Los autores lo relacionan también con la pobreza, el acceso a la salud y otras fuentes de compuestos cancerígenos.',
          'A review of what has been published on cancer among Indigenous peoples of Ecuador’s Amazon, where oil has been extracted since the 1970s. They found a clear but inconsistent association between oil exposure and cancer: some studies see an excess and others don’t. The authors also link it to poverty, access to healthcare and other sources of carcinogenic compounds.',
          'Revue de ce qui a été publié sur le cancer chez les peuples autochtones de l’Amazonie équatorienne, où l’on extrait du pétrole depuis les années 1970. Ils trouvent une association nette mais incohérente entre l’exposition au pétrole et le cancer : certaines études voient un excès, d’autres non. Les auteurs la relient aussi à la pauvreté, à l’accès aux soins et à d’autres sources de composés cancérogènes.'),
        ['scop'], doi='10.3390/ijerph19052674'),
]), t('Es la región de Latinoamérica más estudiada y aun así la respuesta no está clara: hay estudios que ven un exceso de cáncer y reanálisis que no lo encuentran.',
      'It’s the most studied region in Latin America and the answer still isn’t clear: some studies see excess cancer and reanalyses don’t find it.',
      'C’est la région la plus étudiée d’Amérique latine et la réponse reste floue : certaines études voient un excès de cancers, des réanalyses ne le retrouvent pas.')))


def row(where, what, status, links):
    a = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in links)
    cls, label = status
    return f'        <tr><td>{where}</td><td>{what} {a}</td><td><span class="st {cls}">{label}</span></td></tr>'


OK = ('ok', t('Vigente', 'In force', 'En vigueur'))
EU = t('Unión Europea', 'European Union', 'Union européenne')
# VERIFICAR (Antonio): fechas de 2022/431 (0,5 ppm desde el 5/4/2024 y 0,2 ppm desde el 5/4/2026),
# enlace de la IARC, límite de benceno y enlace de la NOM-010-STPS-2014.
reg_rows = [
    row(t('Internacional', 'International', 'International'),
        t('La IARC clasifica el benceno en el grupo 1, «cancerígeno para los humanos»: causa leucemia mieloide aguda.',
          'IARC classifies benzene in Group 1, “carcinogenic to humans”: it causes acute myeloid leukaemia.',
          'Le CIRC classe le benzène dans le groupe 1, « cancérogène pour l’homme » : il cause la leucémie aiguë myéloïde.'),
        ('ok', t('Clasificación', 'Classification', 'Classification')), [('IARC', 'https://publications.iarc.who.int/576')]),
    row(EU, t('Directiva (UE) 2022/431: baja el límite de benceno en el trabajo de 1 ppm a 0,5 ppm (desde el 5 de abril de 2024) y a 0,2 ppm (desde el 5 de abril de 2026).',
              'Directive (EU) 2022/431: lowers the workplace benzene limit from 1 ppm to 0.5 ppm (from 5 April 2024) and to 0.2 ppm (from 5 April 2026).',
              'Directive (UE) 2022/431 : abaisse la limite de benzène au travail de 1 ppm à 0,5 ppm (depuis le 5 avril 2024) puis à 0,2 ppm (depuis le 5 avril 2026).'),
        OK, [('EUR-Lex', 'https://eur-lex.europa.eu/eli/dir/2022/431/oj')]),
    row(EU, t('Directiva 2008/50/CE de calidad del aire: límite anual de benceno de 5 µg/m³ en el aire que respira la población, no solo en el trabajo.',
              'Air quality Directive 2008/50/EC: annual benzene limit of 5 µg/m³ in the air the public breathes, not only at work.',
              'Directive 2008/50/CE sur la qualité de l’air : limite annuelle de benzène de 5 µg/m³ dans l’air que respire la population, pas seulement au travail.'),
        OK, [('EUR-Lex', 'https://eur-lex.europa.eu/eli/dir/2008/50/oj')]),
    row(t('EE. UU.', 'US', 'États-Unis'), t('OSHA, 29 CFR 1910.1028: 1 ppm de benceno de media en 8 horas y 5 ppm en 15 minutos.',
              'OSHA, 29 CFR 1910.1028: 1 ppm of benzene averaged over 8 hours and 5 ppm over 15 minutes.',
              'OSHA, 29 CFR 1910.1028 : 1 ppm de benzène en moyenne sur 8 heures et 5 ppm sur 15 minutes.'),
        OK, [('OSHA', 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1028')]),
    row(t('México', 'Mexico', 'Mexique'), t('NOM-010-STPS-2014: valores límite de exposición a sustancias químicas en el trabajo, benceno incluido, y cómo vigilar la salud de quien las respira.',
              'NOM-010-STPS-2014: workplace exposure limits for chemicals, benzene included, and how to monitor the health of those who breathe them.',
              'NOM-010-STPS-2014 : valeurs limites d’exposition aux substances chimiques au travail, benzène compris, et suivi de la santé des personnes exposées.'),
        OK, [('DOF', 'https://www.dof.gob.mx/nota_detalle.php?codigo=5341334&fecha=28/04/2014')]),
]

S.append(f'''  <section>
    <div class="frame"><h2>{t('Regulación en Europa y América', 'Regulation in Europe and the Americas', 'Réglementation en Europe et en Amérique')}</h2></div>
    <p class="note">{t('Casi todos los límites de benceno son para el trabajo. Cowan encontró síntomas en trabajadores expuestos por debajo de los límites laborales recomendados, y los vecinos de un derrame o una refinería no tienen la protección de una norma laboral.',
                       'Almost all benzene limits are for the workplace. Cowan found symptoms in workers exposed below recommended occupational limits, and the neighbours of a spill or a refinery aren’t covered by any workplace rule.',
                       'Presque toutes les limites de benzène concernent le travail. Cowan a trouvé des symptômes chez des travailleurs exposés en dessous des limites professionnelles recommandées, et les riverains d’une marée noire ou d’une raffinerie ne sont couverts par aucune règle du travail.')}</p>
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
    title_tag='¿Qué le hace el petróleo a quien lo limpia o vive cerca?',
    description='Las fuentes detrás de la story sobre petróleo y salud: asma y síntomas neurológicos en quienes limpiaron Deepwater Horizon, mortalidad neonatal en Nigeria, leucemia cerca de complejos petroquímicos, Ecuador y la regulación del benceno en Europa y América. / The sources behind the story on oil and health.',
    h1=t('Petróleo y salud: <em>las fuentes</em>', 'Oil and health: <em>the sources</em>', 'Pétrole et santé&nbsp;: <em>les sources</em>'),
    lede=t('Quien limpia un derrame respira vapores de crudo y benceno; quien vive junto a un pozo o una refinería, también, aunque en menos cantidad y durante años. Aquí están los estudios detrás de cada cifra de la story, con el tipo de evidencia de cada uno y lo que no demuestran.',
           'Those who clean up a spill breathe crude oil vapours and benzene; those who live next to a well or a refinery do too, in smaller amounts but for years. Here are the studies behind each number in the story, with the type of evidence for each and what they don’t show.',
           'Ceux qui nettoient une marée noire respirent des vapeurs de brut et du benzène ; ceux qui vivent près d’un puits ou d’une raffinerie aussi, en moindre quantité mais pendant des années. Voici les études derrière chaque chiffre de la story, avec le type de preuve de chacune et ce qu’elles ne montrent pas.'),
    legend_html=legend(['meta', 'obs', 'scop']),
    sections=S,
    alt='Las stories en español, inglés y francés: ¿Qué le hace el petróleo a quien lo limpia o vive cerca? / What does oil do to those who clean it up or live nearby? / Que fait le pétrole à ceux qui le nettoient ou vivent à côté ?',
    footer=t('Contenido divulgativo; no sustituye el consejo médico.',
             'For general information only, not medical advice.',
             'Contenu de vulgarisation, pas un avis médical.'),
    cat='salud',
)
html = html.replace(t('Evidencia revisada: oct 2026', 'Evidence reviewed: Oct 2026', 'Preuves revues : oct. 2026'),
                    t('Evidencia revisada: dic 2026', 'Evidence reviewed: Dec 2026', 'Preuves revues : déc. 2026'), 1)
assert 'dic 2026' in html
(OUT / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(html))
