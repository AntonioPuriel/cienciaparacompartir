"""Genera ciencia-salud/estres-oxidativo/index.html (ES/EN/FR), con tabla de regulación.
Las ROS como señal y la vía NRF2 ya están en estres-envejecimiento: aquí se enlazan, no se repiten."""
import sys, pathlib
from healthkit import t, section, ref, legend, page

OUT = pathlib.Path(sys.argv[1])
NB = '&nbsp;'
S = []

LE_ES = '<a href="../estres-envejecimiento/">El estrés envejece… cuando no hay recuperación</a>'
LE_EN = '<a href="../estres-envejecimiento/#en">Stress ages you… when there’s no recovery</a>'
LE_FR = '<a href="../estres-envejecimiento/#fr">Le stress fait vieillir… quand il n’y a pas de récupération</a>'

S.append(section(t('Para qué los fabrica tu cuerpo', 'Why your body makes them', 'Pourquoi ton corps les fabrique'), '\n'.join([
    ref('Mortimer PM, Svetitsky S, Thomas DC · Clinical and Experimental Immunology · 2025; 219(1): uxaf031',
        'Chronic granulomatous disease: lessons in cell biology from monogenic immunodeficiency',
        t('Los neutrófilos y otras células de defensa tienen una enzima, la NADPH oxidasa (NOX2), que fabrica especies reactivas de oxígeno a propósito para matar microbios. Cuando falla uno de los genes que la forman aparece la enfermedad granulomatosa crónica: infecciones graves y repetidas desde la infancia y, además, inflamación descontrolada, porque esas mismas moléculas también sirven de señal para apagarla.',
          'Neutrophils and other immune cells have an enzyme, NADPH oxidase (NOX2), that makes reactive oxygen species on purpose to kill microbes. When one of the genes that build it fails, the result is chronic granulomatous disease: severe, repeated infections from childhood and also uncontrolled inflammation, because those same molecules act as signals to switch it off.',
          'Les neutrophiles et d’autres cellules de défense possèdent une enzyme, la NADPH oxydase (NOX2), qui fabrique exprès des espèces réactives de l’oxygène pour tuer les microbes. Quand l’un des gènes qui la composent est défaillant, apparaît la granulomatose septique chronique : des infections graves et répétées dès l’enfance et, en plus, une inflammation incontrôlée, car ces mêmes molécules servent aussi de signal pour l’éteindre.'),
        ['rev'], doi='10.1093/cei/uxaf031'),
]), t(f'Es una enfermedad rara: sirve para ver qué pasa cuando faltan los radicales, no para medir cuántos necesita una persona sana. Que en dosis bajas funcionen como señales, y cómo responde la célula con la vía NRF2, ya lo contamos en {LE_ES}.',
      f'It’s a rare disease: it shows what happens when radicals are missing, not how many a healthy person needs. How they act as signals at low doses, and how the cell responds through the NRF2 pathway, is covered in {LE_EN}.',
      f'C’est une maladie rare : elle montre ce qui se passe quand les radicaux manquent, pas combien il en faut à une personne en bonne santé. Leur rôle de signal à faible dose, et la réponse de la cellule par la voie NRF2, sont expliqués dans {LE_FR}.')))

S.append(section(t('Ejercicio: el estrés que entrena', 'Exercise: the stress that trains you', 'Le sport : le stress qui entraîne'), '\n'.join([
    ref('Ristow M, Zarse K, Oberbach A, et al. · PNAS · 2009; 106(21): 8665–8670',
        'Antioxidants prevent health-promoting effects of physical exercise in humans',
        t('39 hombres jóvenes sanos, con y sin entrenamiento previo, hicieron 4 semanas de ejercicio tomando 1000 mg de vitamina C y 400 UI de vitamina E al día, o nada. Sin las vitaminas, la sensibilidad a la insulina mejoró y el músculo aumentó sus propias defensas antioxidantes. Con las vitaminas, ninguna de las dos cosas pasó. Los autores lo explican como mitohormesis: un poco de estrés oxidativo es la señal que dispara la adaptación.',
          '39 healthy young men, trained and untrained, did 4 weeks of exercise taking 1,000 mg of vitamin C and 400 IU of vitamin E a day, or nothing. Without the vitamins, insulin sensitivity improved and muscle boosted its own antioxidant defences. With the vitamins, neither happened. The authors explain it as mitohormesis: a little oxidative stress is the signal that triggers adaptation.',
          '39 jeunes hommes en bonne santé, entraînés ou non, ont fait 4 semaines de sport en prenant 1 000 mg de vitamine C et 400 UI de vitamine E par jour, ou rien. Sans les vitamines, la sensibilité à l’insuline s’est améliorée et le muscle a renforcé ses propres défenses antioxydantes. Avec les vitamines, ni l’un ni l’autre. Les auteurs parlent de mitohormèse : un peu de stress oxydatif est le signal qui déclenche l’adaptation.'),
        ['rct'], doi='10.1073/pnas.0903485106', old=True),
    ref('Rogers DR, Lawlor DJ, Moeller JL · Current Sports Medicine Reports · 2023; 22(7): 255–259',
        'Vitamin C Supplementation and Athletic Performance: A Review',
        t('Revisa 14 ensayos aleatorizados de los últimos 10 años, casi todos con vitamina C junto con otro suplemento, sobre todo vitamina E. Solo 3 encontraron menos marcadores de daño muscular; los otros 11 dieron efectos nulos o negativos sobre el daño, el rendimiento, las agujetas o la adaptación al entrenamiento. No recomiendan dosis altas de vitamina C durante mucho tiempo: los antioxidantes, de la comida.',
          'Reviews 14 randomized trials from the past 10 years, almost all with vitamin C plus another supplement, mainly vitamin E. Only 3 found fewer markers of muscle damage; the other 11 showed neutral or negative effects on damage, performance, soreness or training adaptation. They don’t recommend long-term high-dose vitamin C: get antioxidants from food.',
          'Passe en revue 14 essais randomisés des 10 dernières années, presque tous avec de la vitamine C associée à un autre complément, surtout la vitamine E. Seuls 3 ont trouvé moins de marqueurs de lésion musculaire ; les 11 autres ont montré des effets nuls ou négatifs sur les lésions, la performance, les courbatures ou l’adaptation à l’entraînement. Ils ne recommandent pas de fortes doses de vitamine C sur la durée : les antioxydants, par l’alimentation.'),
        ['rev'], doi='10.1249/JSR.0000000000001083'),
    ref('Martinez-Ferran M, Sanchis-Gomar F, Lavie CJ, et al. · Antioxidants · 2020; 9(5): 372',
        'Do Antioxidant Vitamins Prevent Exercise-Induced Muscle Damage? A Systematic Review',
        t('21 estudios sobre si las vitaminas C y E evitan el daño muscular del ejercicio, medido con la enzima CK en sangre. Los resultados van en las dos direcciones: con C y E juntas durante semanas, 2 estudios vieron menos CK y 4 no. Conclusión: hay algún indicio de protección, pero los datos no son concluyentes.',
          '21 studies on whether vitamins C and E prevent exercise-induced muscle damage, measured by the enzyme CK in blood. Results go both ways: with C and E together for weeks, 2 studies saw less CK and 4 didn’t. Conclusion: there’s some hint of protection, but the data aren’t conclusive.',
          '21 études sur la question de savoir si les vitamines C et E évitent les lésions musculaires dues au sport, mesurées par l’enzyme CK dans le sang. Les résultats vont dans les deux sens : avec C et E ensemble pendant des semaines, 2 études ont vu moins de CK et 4 non. Conclusion : il y a quelques indices de protection, mais les données ne sont pas concluantes.'),
        ['meta'], doi='10.3390/antiox9050372'),
]), t('El estudio de Ristow es pequeño, solo con hombres jóvenes, y está registrado como ensayo controlado, no aleatorizado; otros ensayos posteriores no siempre encontraron que las vitaminas frenen la adaptación. Lo que sí es constante es que tampoco la mejoran: no hay razón para tomarlas para entrenar.',
      'Ristow’s study is small, only in young men, and is indexed as a controlled, not randomized, trial; later trials haven’t always found that vitamins blunt adaptation. What is consistent is that they don’t improve it either: there’s no reason to take them for training.',
      'L’étude de Ristow est petite, uniquement chez de jeunes hommes, et elle est classée comme essai contrôlé, non randomisé ; d’autres essais ultérieurs n’ont pas toujours trouvé que les vitamines freinent l’adaptation. Ce qui est constant, c’est qu’elles ne l’améliorent pas non plus : aucune raison d’en prendre pour s’entraîner.')))

S.append(section(t('Antioxidantes en pastilla: lo que dicen los grandes ensayos', 'Antioxidant pills: what the big trials say', 'Antioxydants en comprimés : ce que disent les grands essais'), '\n'.join([
    ref('O’Connor EA, Evans CV, Ivlev I, et al. · JAMA · 2022; 327(23): 2334–2347',
        'Vitamin and Mineral Supplements for the Primary Prevention of Cardiovascular Disease and Cancer: Updated Evidence Report and Systematic Review for the US Preventive Services Task Force',
        t('84 estudios con 739 803 adultos sin enfermedad cardiovascular ni cáncer. El betacaroteno (con o sin vitamina A) se asoció con un 20 % más de cáncer de pulmón (OR 1,20; 4 ensayos, 94 830 personas) y un 10 % más de mortalidad cardiovascular (OR 1,10). La vitamina E no cambió la mortalidad total (OR 1,02; 9 ensayos, 107 772 personas), ni los eventos cardiovasculares, ni el cáncer. Los multivitamínicos se asociaron con algo menos de cáncer (OR 0,93), con limitaciones importantes.',
          '84 studies with 739,803 adults without cardiovascular disease or cancer. Beta-carotene (with or without vitamin A) was associated with 20% more lung cancer (OR 1.20; 4 trials, 94,830 people) and 10% higher cardiovascular mortality (OR 1.10). Vitamin E didn’t change total mortality (OR 1.02; 9 trials, 107,772 people), cardiovascular events or cancer. Multivitamins were associated with slightly less cancer (OR 0.93), with important limitations.',
          '84 études portant sur 739 803 adultes sans maladie cardiovasculaire ni cancer. Le bêta-carotène (avec ou sans vitamine A) était associé à 20 % de cancers du poumon en plus (OR 1,20 ; 4 essais, 94 830 personnes) et à une mortalité cardiovasculaire 10 % plus élevée (OR 1,10). La vitamine E n’a changé ni la mortalité totale (OR 1,02 ; 9 essais, 107 772 personnes), ni les événements cardiovasculaires, ni le cancer. Les multivitamines étaient associées à un peu moins de cancers (OR 0,93), avec des limites importantes.'),
        ['meta'], doi='10.1001/jama.2021.15650'),
    ref('US Preventive Services Task Force; Mangione CM, Barry MJ, Nicholson WK, et al. · JAMA · 2022; 327(23): 2326–2333',
        'Vitamin, Mineral, and Multivitamin Supplementation to Prevent Cardiovascular Disease and Cancer: US Preventive Services Task Force Recommendation Statement',
        t('El panel de prevención de EE. UU. recomienda no tomar betacaroteno ni vitamina E para prevenir enfermedades del corazón o cáncer (recomendación D): con el betacaroteno, el daño supera al beneficio; con la vitamina E, no hay beneficio neto. Para los multivitamínicos y el resto de suplementos, la evidencia no basta para decidir.',
          'The US prevention panel recommends against beta-carotene or vitamin E to prevent heart disease or cancer (grade D): with beta-carotene, harm outweighs benefit; with vitamin E, there’s no net benefit. For multivitamins and other supplements, the evidence isn’t enough to decide.',
          'Le panel américain de prévention déconseille le bêta-carotène et la vitamine E pour prévenir les maladies cardiaques ou le cancer (recommandation D) : pour le bêta-carotène, le risque dépasse le bénéfice ; pour la vitamine E, aucun bénéfice net. Pour les multivitamines et les autres compléments, les preuves ne suffisent pas pour trancher.'),
        ['gui'], doi='10.1001/jama.2022.8970'),
    ref('Wiel C, Le Gal K, Ibrahim MX, et al. · Cell · 2019; 178(2): 330–345.e22',
        'BACH1 Stabilization by Antioxidants Stimulates Lung Cancer Metastasis',
        t('En ratones con cáncer de pulmón, dar durante mucho tiempo N-acetilcisteína o vitamina E aumentó las metástasis. Al bajar el estrés oxidativo se estabiliza la proteína BACH1, que acelera el consumo de glucosa de las células tumorales y las ayuda a diseminarse.',
          'In mice with lung cancer, long-term N-acetylcysteine or vitamin E increased metastasis. Lowering oxidative stress stabilizes the protein BACH1, which speeds up glucose use by tumour cells and helps them spread.',
          'Chez des souris atteintes d’un cancer du poumon, la N-acétylcystéine ou la vitamine E données longtemps ont augmenté les métastases. Faire baisser le stress oxydatif stabilise la protéine BACH1, qui accélère la consommation de glucose des cellules tumorales et les aide à se disséminer.'),
        ['lab'], doi='10.1016/j.cell.2019.06.005', old=True),
]), t('Los ensayos que más pesan en el aumento de cáncer de pulmón con betacaroteno se hicieron en fumadores y en trabajadores expuestos al asbesto: no se sabe si el riesgo es igual en el resto. Lo de las metástasis es en ratones que ya tenían cáncer. Nada de esto habla de los antioxidantes de la comida: frutas y verduras no son lo mismo que dosis altas en pastilla.',
      'The trials that weigh most in the beta-carotene lung cancer increase were in smokers and asbestos-exposed workers: it’s not known whether the risk is the same for everyone else. The metastasis finding is in mice that already had cancer. None of this is about antioxidants in food: fruit and vegetables aren’t the same as high-dose pills.',
      'Les essais qui pèsent le plus dans la hausse du cancer du poumon avec le bêta-carotène portaient sur des fumeurs et des travailleurs exposés à l’amiante : on ne sait pas si le risque est le même pour les autres. Les métastases ont été vues chez des souris déjà atteintes d’un cancer. Rien de tout cela ne concerne les antioxydants des aliments : fruits et légumes, ce n’est pas la même chose que de fortes doses en comprimés.')))

S.append(section(t('¿Se puede medir tu «estrés oxidativo»?', 'Can your “oxidative stress” be measured?', 'Peut-on mesurer ton « stress oxydatif » ?'), '\n'.join([
    ref('Murphy MP, Bayir H, Belousov V, et al. · Nature Metabolism · 2022; 4(6): 651–662',
        'Guidelines for measuring reactive oxygen species and oxidative damage in cells and in vivo',
        t('Consenso de más de 30 especialistas. Advierte que muchos kits y sondas comerciales se usan mal y tratan «ROS» como si fuera una sola molécula, cuando son especies distintas con reacciones distintas. Eso ha llevado a afirmaciones engañosas en la literatura científica. Proponen qué medir y cómo para cada especie y cada tipo de daño.',
          'Consensus of more than 30 specialists. It warns that many commercial kits and probes are misused and treat “ROS” as if it were a single molecule, when they’re different species with different reactions. That has led to misleading claims in the scientific literature. They propose what to measure, and how, for each species and each type of damage.',
          'Consensus de plus de 30 spécialistes. Il avertit que beaucoup de kits et de sondes commerciaux sont mal utilisés et traitent les « ROS » comme une seule molécule, alors que ce sont des espèces différentes aux réactions différentes. Cela a introduit des affirmations trompeuses dans la littérature scientifique. Ils proposent quoi mesurer, et comment, pour chaque espèce et chaque type de dommage.'),
        ['gui'], doi='10.1038/s42255-022-00591-z'),
]), t('El consenso está escrito para laboratorios, no para pruebas comerciales al público. Pero si ni en investigación hay un número único de «estrés oxidativo», desconfía de un análisis o una app que te lo dé.',
      'The consensus is written for laboratories, not for consumer tests. But if even research has no single “oxidative stress” number, be wary of a test or an app that gives you one.',
      'Le consensus s’adresse aux laboratoires, pas aux tests grand public. Mais si même la recherche n’a pas de chiffre unique de « stress oxydatif », méfie-toi d’une analyse ou d’une appli qui t’en donne un.')))


def row(where, what, status, links):
    a = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in links)
    cls, label = status
    return f'        <tr><td>{where}</td><td>{what} {a}</td><td><span class="st {cls}">{label}</span></td></tr>'


EU = t('Unión Europea', 'European Union', 'Union européenne')
US = t('EE. UU.', 'USA', 'États-Unis')
OK = ('ok', t('Vigente', 'In force', 'En vigueur'))
reg_rows = [
    row(EU, t('Reglamento (UE) 432/2012: la única alegación autorizada sobre radicales es «contribuye a la protección de las células frente al daño oxidativo», y solo para la vitamina C, la vitamina E, la riboflavina, el selenio, el zinc, el cobre y el manganeso, si el alimento es al menos «fuente» de ese nutriente. Para los polifenoles del aceite de oliva se admite la protección de los lípidos de la sangre, con al menos 5 mg de hidroxitirosol y derivados por cada 20 g de aceite.',
              'Regulation (EU) 432/2012: the only authorised claim about radicals is “contributes to the protection of cells from oxidative stress”, and only for vitamin C, vitamin E, riboflavin, selenium, zinc, copper and manganese, if the food is at least a “source” of that nutrient. Olive oil polyphenols may claim protection of blood lipids, with at least 5 mg of hydroxytyrosol and derivatives per 20 g of oil.',
              'Règlement (UE) 432/2012 : la seule allégation autorisée sur les radicaux est « contribue à protéger les cellules contre le stress oxydatif », et seulement pour la vitamine C, la vitamine E, la riboflavine, le sélénium, le zinc, le cuivre et le manganèse, si l’aliment en est au moins une « source ». Les polyphénols de l’huile d’olive peuvent revendiquer la protection des lipides sanguins, avec au moins 5 mg d’hydroxytyrosol et dérivés pour 20 g d’huile.'),
        OK, [('EUR-Lex', 'https://eur-lex.europa.eu/eli/reg/2012/432/oj'),
             (t('Registro de la UE', 'EU Register', 'Registre de l’UE'), 'https://ec.europa.eu/food/food-feed-portal/backend/claims/files/euregister.pdf')]),
    row(EU, t('Alegaciones genéricas como «los antioxidantes protegen de los radicales libres» para plantas y otros ingredientes: la EFSA las evaluó y la Comisión las rechazó por falta de pruebas. No pueden ponerse en la etiqueta.',
              'Generic claims such as “antioxidants protect from free radicals” for plants and other ingredients: EFSA assessed them and the Commission rejected them for lack of evidence. They can’t go on the label.',
              'Allégations génériques du type « les antioxydants protègent des radicaux libres » pour des plantes et d’autres ingrédients : l’EFSA les a évaluées et la Commission les a rejetées faute de preuves. Elles ne peuvent pas figurer sur l’étiquette.'),
        ('rev', t('Rechazadas', 'Rejected', 'Rejetées')),
        [(t('Registro de la UE', 'EU Register', 'Registre de l’UE'), 'https://ec.europa.eu/food/food-feed-portal/backend/claims/files/euregister.pdf')]),
    row(US, t('Norma 21 CFR 101.54(g) de la FDA: «alto en antioxidantes» solo puede decirse de nutrientes con ingesta diaria de referencia y actividad antioxidante reconocida (por ejemplo, vitaminas C y E), en la cantidad que exige «alto» o «buena fuente», y nombrándolos.',
              'FDA rule 21 CFR 101.54(g): “high in antioxidants” may only be said of nutrients with a reference daily intake and recognized antioxidant activity (e.g. vitamins C and E), at the amount required for “high” or “good source”, and naming them.',
              'Règle 21 CFR 101.54(g) de la FDA : « riche en antioxydants » ne peut se dire que de nutriments ayant un apport quotidien de référence et une activité antioxydante reconnue (par exemple les vitamines C et E), à la quantité exigée pour « riche » ou « bonne source », et en les nommant.'),
        OK, [('LII / Cornell', 'https://www.law.cornell.edu/cfr/text/21/101.54')]),
    row(US, t('Suplementos (ley DSHEA de 1994 y 21 CFR 101.93): no necesitan aprobación antes de venderse. Pueden decir que algo «protege las células» si añaden que la FDA no ha evaluado esa frase y que el producto no sirve para diagnosticar, tratar, curar ni prevenir ninguna enfermedad, y lo notifican a la FDA en un plazo de 30 días.',
              'Supplements (DSHEA, 1994, and 21 CFR 101.93): no approval needed before sale. They may say something “protects cells” if they add that the FDA hasn’t evaluated the statement and that the product isn’t intended to diagnose, treat, cure or prevent any disease, and notify the FDA within 30 days.',
              'Compléments (loi DSHEA de 1994 et 21 CFR 101.93) : aucune autorisation avant la vente. Ils peuvent dire qu’un produit « protège les cellules » s’ils ajoutent que la FDA n’a pas évalué cette affirmation et que le produit ne sert ni à diagnostiquer, ni à traiter, ni à guérir, ni à prévenir une maladie, et s’ils le notifient à la FDA sous 30 jours.'),
        ('part', t('Vigente, sin revisión previa', 'In force, no prior review', 'En vigueur, sans examen préalable')),
        [('LII / Cornell', 'https://www.law.cornell.edu/cfr/text/21/101.93')]),
    row(t('México', 'Mexico', 'Mexique'), t('Reglamento de Control Sanitario de Productos y Servicios (DOF, 9 de agosto de 1999; capítulo de suplementos reformado el 28 de noviembre de 2012), arts. 168–174: los suplementos alimenticios no pueden presentar indicaciones preventivas, rehabilitatorias ni terapéuticas, ni mencionar enfermedades o síntomas. No hay una lista de alegaciones permitidas como la europea.',
              'Regulation on Sanitary Control of Products and Services (DOF, 9 August 1999; supplements chapter amended 28 November 2012), arts. 168–174: food supplements may not make preventive, rehabilitative or therapeutic claims, or mention diseases or symptoms. There’s no list of permitted claims like the EU one.',
              'Règlement de contrôle sanitaire des produits et services (DOF, 9 août 1999 ; chapitre des compléments modifié le 28 novembre 2012), art. 168–174 : les compléments alimentaires ne peuvent revendiquer d’effet préventif, de réadaptation ou thérapeutique, ni mentionner de maladies ou de symptômes. Il n’existe pas de liste d’allégations autorisées comme dans l’UE.'),
        ('part', t('Vigente, sin lista de alegaciones', 'In force, no claims list', 'En vigueur, sans liste d’allégations')),
        [('Orden Jurídico Nacional', 'https://www.ordenjuridico.gob.mx/Documentos/Federal/html/wo88301.html')]),
    row(t('Brasil', 'Brazil', 'Brésil'), t('ANVISA, RDC 243/2018 e IN 28/2018: lista cerrada de alegaciones para suplementos. Para la vitamina E y algunos minerales admite que son antioxidantes que ayudan a proteger del daño de los radicales libres, con una cantidad mínima por porción.',
              'ANVISA, RDC 243/2018 and IN 28/2018: closed list of claims for supplements. For vitamin E and some minerals it allows saying they are antioxidants that help protect against free-radical damage, with a minimum amount per serving.',
              'ANVISA, RDC 243/2018 et IN 28/2018 : liste fermée d’allégations pour les compléments. Pour la vitamine E et certains minéraux, elle permet de dire qu’ils sont des antioxydants qui aident à protéger des dommages des radicaux libres, avec une quantité minimale par portion.'),
        OK, [('Imprensa Nacional', 'https://www.in.gov.br/materia/-/asset_publisher/Kujrw0TZC2Mb/content/id/34380639/do1-2018-07-27-instrucao-normativa-in-n-28-de-26-de-julho-de-2018-34380550')]),
]

S.append(f'''  <section>
    <div class="frame"><h2>{t('Regulación en Europa y América', 'Regulation in Europe and the Americas', 'Réglementation en Europe et en Amérique')}</h2></div>
    <p class="note">{t('Nadie regula los radicales libres: lo que se regula es qué puede prometer la etiqueta de un alimento o un suplemento «antioxidante». Europa tiene una lista cerrada; en Estados Unidos y México los suplementos se venden sin evaluación previa de lo que dicen.',
                       'No one regulates free radicals: what’s regulated is what the label of an “antioxidant” food or supplement may promise. Europe has a closed list; in the US and Mexico supplements are sold with no prior review of what they claim.',
                       'Personne ne réglemente les radicaux libres : ce qui est encadré, c’est ce que l’étiquette d’un aliment ou d’un complément « antioxydant » peut promettre. L’Europe a une liste fermée ; aux États-Unis et au Mexique, les compléments sont vendus sans examen préalable de ce qu’ils affirment.')}</p>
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
    title_tag='Radicales libres y estrés oxidativo',
    description='Las fuentes detrás de la story sobre radicales libres: para qué los fabrica el cuerpo, el ejercicio, los antioxidantes en pastilla, cómo se mide el estrés oxidativo y la regulación en Europa y América. / The sources behind the story on free radicals and oxidative stress.',
    h1=t('Radicales libres: <em>las fuentes</em>', 'Free radicals: <em>the sources</em>', 'Radicaux libres&nbsp;: <em>les sources</em>'),
    lede=t('«Estrés oxidativo» suena a algo que hay que combatir con antioxidantes. Pero el cuerpo fabrica radicales a propósito, y bloquearlos con pastillas no ha salido bien en los ensayos. Aquí están los estudios detrás de cada cifra de la story, con el tipo de evidencia de cada uno y lo que no demuestran.',
           '“Oxidative stress” sounds like something to fight with antioxidants. But the body makes radicals on purpose, and blocking them with pills hasn’t gone well in trials. Here are the studies behind each number in the story, with the type of evidence for each and what they don’t show.',
           '« Stress oxydatif » sonne comme quelque chose à combattre avec des antioxydants. Mais le corps fabrique des radicaux exprès, et les bloquer avec des comprimés n’a pas bien réussi dans les essais. Voici les études derrière chaque chiffre de la story, avec le type de preuve de chacune et ce qu’elles ne montrent pas.'),
    legend_html=legend(['meta', 'gui', 'rct', 'rev', 'lab']),
    sections=S,
    alt=f'Las stories en español, inglés y francés: Radicales libres: ¿son el enemigo? / Free radicals: are they the enemy? / Radicaux libres : sont-ils l’ennemi ?',
    footer=t('Contenido divulgativo; no sustituye el consejo médico. Si tomas suplementos o vas a empezar, coméntalo con tu médico, sobre todo si fumas o tienes cáncer.',
             'For general information only, not medical advice. If you take supplements or plan to, talk to your doctor, especially if you smoke or have cancer.',
             'Contenu de vulgarisation, pas un avis médical. Si tu prends des compléments ou comptes en prendre, parles-en à ton médecin, surtout si tu fumes ou as un cancer.'),
)
html = html.replace(t('Evidencia revisada: oct 2026', 'Evidence reviewed: Oct 2026', 'Preuves revues : oct. 2026'),
                    t('Evidencia revisada: dic 2026', 'Evidence reviewed: Dec 2026', 'Preuves revues : déc. 2026'), 1)
assert 'dic 2026' in html
(OUT / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(html))
