"""Genera ciencia-salud/radicales-antioxidantes/index.html (ES/EN/FR), con tabla de regulación.
Segundo tema de la serie «Estrés oxidativo». Las pastillas (USPSTF, ejercicio) y las alegaciones de la UE para
vitaminas y minerales ya están en estres-oxidativo: aquí se enlazan, no se repiten.
Después: python tools/add_serie_oxidativo.py (desde la raíz) y python render_fuentes.py <carpeta>."""
import sys, pathlib
import healthkit
from healthkit import t, section, ref, legend, page

healthkit.CH['ag'] = ('rev', t('Agencia', 'Agency', 'Agence'))
healthkit.LEGEND_ITEMS['ag'] = t('Informe o aviso de una agencia pública (aquí, el Departamento de Agricultura de EE. UU.).',
                                 'Report or notice from a public agency (here, the US Department of Agriculture).',
                                 'Rapport ou avis d’une agence publique (ici, le ministère de l’Agriculture des États-Unis).')

OUT = pathlib.Path(sys.argv[1])
S = []

L1_ES = '<a href="../estres-oxidativo/">Radicales libres: ¿son el enemigo?</a>'
L1_EN = '<a href="../estres-oxidativo/#en">Free radicals: are they the enemy?</a>'
L1_FR = '<a href="../estres-oxidativo/#fr">Radicaux libres : sont-ils l’ennemi ?</a>'

S.append(section(t('Los «puntos antioxidantes» de la etiqueta', 'The “antioxidant points” on the label', 'Les « points antioxydants » de l’étiquette'), '\n'.join([
    ref('Departamento de Agricultura de EE. UU. (USDA), Nutrient Data Laboratory · 2012',
        'Oxygen Radical Absorbance Capacity (ORAC) of Selected Foods, Release 2 (2010) — aviso de retirada',
        t('En 2012 el USDA retiró su base de datos ORAC, que daba la «capacidad antioxidante» de cientos de alimentos, porque cada vez había más pruebas de que esos valores no tienen relación con los efectos en la salud. Añade que los valores se usaban mal para vender alimentos y suplementos, y que no hay pruebas de que los beneficios de los alimentos ricos en polifenoles se deban a sus propiedades antioxidantes: podrían actuar por otros mecanismos.',
          'In 2012 the USDA withdrew its ORAC database, which gave the “antioxidant capacity” of hundreds of foods, because of mounting evidence that those values have no relevance to health effects. It adds that the values were misused to sell foods and supplements, and that there’s no evidence the benefits of polyphenol-rich foods are due to their antioxidant properties: they may act through other mechanisms.',
          'En 2012, l’USDA a retiré sa base de données ORAC, qui donnait la « capacité antioxydante » de centaines d’aliments, car de plus en plus de preuves montraient que ces valeurs n’ont pas de rapport avec les effets sur la santé. Il ajoute que ces valeurs servaient à tort à vendre aliments et compléments, et que rien ne prouve que les bienfaits des aliments riches en polyphénols viennent de leurs propriétés antioxydantes : ils pourraient agir par d’autres mécanismes.'),
        ['ag'], old=True,
        url='https://web.archive.org/web/20190428093131/https://www.ars.usda.gov/northeast-area/beltsville-md-bhnrc/beltsville-human-nutrition-research-center/nutrient-data-laboratory/docs/oxygen-radical-absorbance-capacity-orac-of-selected-foods-release-2-2010/',
        label='ars.usda.gov (archivo)'),
]), t('La página original del USDA ya no está en línea; enlazamos la copia de Internet Archive. Que el ORAC no sirva no quiere decir que estos alimentos no sirvan: quiere decir que un número de tubo de ensayo no predice lo que pasa en tu cuerpo.',
      'The original USDA page is no longer online; we link the Internet Archive copy. ORAC being useless doesn’t mean these foods are: it means a test-tube number doesn’t predict what happens in your body.',
      'La page originale de l’USDA n’est plus en ligne ; nous renvoyons à la copie d’Internet Archive. Que l’ORAC ne serve à rien ne veut pas dire que ces aliments ne servent à rien : cela veut dire qu’un chiffre d’éprouvette ne prédit pas ce qui se passe dans ton corps.')))

S.append(section(t('Lo que sí se asocia con vivir más', 'What is linked to living longer', 'Ce qui est associé à une vie plus longue'), '\n'.join([
    ref('Wang DD, Li Y, Bhupathiraju SN, et al. · Circulation · 2021; 143(17): 1642–1654',
        'Fruit and Vegetable Intake and Mortality: Results From 2 Prospective Cohort Studies of US Men and Women and a Meta-Analysis of 26 Cohort Studies',
        t('Dos cohortes de EE. UU. (108 735 personas seguidas hasta 30 años) y un metaanálisis de 26 cohortes con 1 892 885 participantes. Comparado con 2 porciones al día, comer unas 5 (2 de fruta y 3 de verdura) se asoció con un 13 % menos de mortalidad total (HR 0,87), un 12 % menos cardiovascular, un 10 % menos por cáncer y un 35 % menos respiratoria. Por encima de 5 porciones no hubo más beneficio. Los jugos de fruta y las papas no se asociaron con menor mortalidad, ni las verduras con almidón como chícharos y elote.',
          'Two US cohorts (108,735 people followed up to 30 years) and a meta-analysis of 26 cohorts with 1,892,885 participants. Compared with 2 servings a day, eating about 5 (2 of fruit and 3 of vegetables) was associated with 13% lower total mortality (HR 0.87), 12% lower cardiovascular, 10% lower cancer and 35% lower respiratory mortality. Above 5 servings there was no further benefit. Fruit juices and potatoes weren’t associated with lower mortality, nor were starchy vegetables such as peas and corn.',
          'Deux cohortes américaines (108 735 personnes suivies jusqu’à 30 ans) et une méta-analyse de 26 cohortes avec 1 892 885 participants. Par rapport à 2 portions par jour, en manger environ 5 (2 de fruits et 3 de légumes) était associé à une mortalité totale 13 % plus basse (HR 0,87), 12 % plus basse pour le cardiovasculaire, 10 % pour le cancer et 35 % pour les maladies respiratoires. Au-delà de 5 portions, aucun bénéfice supplémentaire. Les jus de fruits et les pommes de terre n’étaient pas associés à une mortalité plus basse, pas plus que les légumes féculents comme les petits pois et le maïs.'),
        ['meta', 'obs'], doi='10.1161/CIRCULATIONAHA.120.048996'),
]), t('Es una asociación: quienes comen más frutas y verduras suelen fumar menos y moverse más, y aunque el análisis lo ajusta, no puede descartarlo del todo. Tampoco dice qué parte del beneficio viene de los antioxidantes y cuál de la fibra, el potasio o lo que esos alimentos sustituyen. Que el jugo no se asocie apunta a que no basta con los compuestos: cuenta el alimento entero.',
      'It’s an association: people who eat more fruit and vegetables tend to smoke less and move more, and although the analysis adjusts for this, it can’t fully rule it out. Nor does it say how much of the benefit comes from antioxidants and how much from fibre, potassium or what those foods replace. That juice isn’t associated suggests the compounds alone aren’t enough: the whole food counts.',
      'C’est une association : ceux qui mangent plus de fruits et légumes fument souvent moins et bougent plus, et même si l’analyse en tient compte, elle ne peut pas l’exclure totalement. Elle ne dit pas non plus quelle part du bénéfice vient des antioxydants et quelle part des fibres, du potassium ou de ce que ces aliments remplacent. Que le jus ne soit pas associé suggère que les composés seuls ne suffisent pas : c’est l’aliment entier qui compte.')))

S.append(section(t('Qué pasa con los polifenoles al comerlos', 'What happens to polyphenols when you eat them', 'Ce que deviennent les polyphénols quand on les mange'), '\n'.join([
    ref('Williamson G · Annual Review of Food Science and Technology · 2025; 16: 315–332',
        'Bioavailability of Food Polyphenols: Current State of Knowledge',
        t('Los polifenoles (flavonoides, ácidos fenólicos y taninos) están en frutas, verduras, té, café o cacao. Algunos se absorben intactos en el intestino delgado, pero la mayoría llega al colon, donde la microbiota los descompone en otras moléculas que sí pasan a la sangre. Sumando todo, la absorción puede acercarse al 100 % en algunos casos y en algunas personas, y cambia mucho de una persona a otra según sus bacterias.',
          'Polyphenols (flavonoids, phenolic acids and tannins) are found in fruit, vegetables, tea, coffee and cocoa. Some are absorbed intact in the small intestine, but most reach the colon, where the microbiota breaks them down into other molecules that do enter the blood. Adding it all up, absorption can approach 100% in some cases and some people, and it varies a lot between people depending on their bacteria.',
          'Les polyphénols (flavonoïdes, acides phénoliques et tanins) se trouvent dans les fruits, les légumes, le thé, le café ou le cacao. Certains sont absorbés intacts dans l’intestin grêle, mais la plupart arrivent au côlon, où le microbiote les décompose en d’autres molécules qui, elles, passent dans le sang. Au total, l’absorption peut approcher 100 % dans certains cas et chez certaines personnes, et elle varie beaucoup d’une personne à l’autre selon ses bactéries.'),
        ['rev'], doi='10.1146/annurev-food-060721-023817'),
]), t('Que se absorban no quiere decir que actúen como antioxidantes en la sangre: lo que llega son otras moléculas, transformadas por las bacterias. El «casi 100 %» es el mejor caso, no la media.',
      'Being absorbed doesn’t mean they act as antioxidants in the blood: what arrives are other molecules, transformed by bacteria. The “almost 100%” is the best case, not the average.',
      'Être absorbés ne veut pas dire agir comme antioxydants dans le sang : ce qui arrive, ce sont d’autres molécules, transformées par les bactéries. Le « presque 100 % » est le meilleur cas, pas la moyenne.')))

S.append(section(t('Tus antioxidantes, y el otro extremo', 'Your own antioxidants, and the other extreme', 'Tes propres antioxydants, et l’autre extrême'), '\n'.join([
    ref('Kennedy L, Sandhu JK, Harper ME, Cuperlovic-Culf M · Biomolecules · 2020; 10(10): 1429',
        'Role of Glutathione in Cancer: From Mechanisms to Therapies',
        t('El glutatión, que fabrican tus propias células, está en los tejidos en concentraciones milimolares: es el tiol no proteico más abundante y un antioxidante clave dentro de la célula. Protege del daño de peróxidos y especies reactivas, pero también regula señales de división, muerte celular e inmunidad. Y tiene doble cara: los tumores con mucho glutatión resisten mejor la quimioterapia.',
          'Glutathione, made by your own cells, is present in tissues at millimolar concentrations: it’s the most abundant non-protein thiol and a key antioxidant inside the cell. It protects from damage by peroxides and reactive species, but it also regulates signals for cell division, cell death and immunity. And it cuts both ways: tumours with a lot of glutathione resist chemotherapy better.',
          'Le glutathion, fabriqué par tes propres cellules, est présent dans les tissus à des concentrations millimolaires : c’est le thiol non protéique le plus abondant et un antioxydant clé à l’intérieur de la cellule. Il protège des dommages causés par les peroxydes et les espèces réactives, mais il régule aussi des signaux de division, de mort cellulaire et d’immunité. Et il est à double tranchant : les tumeurs riches en glutathion résistent mieux à la chimiothérapie.'),
        ['rev'], doi='10.3390/biom10101429'),
    ref('Zhang S, Wang N, Gao Z, et al. · Journal of Advanced Research · 2025; 77: 569–584',
        'Reductive stress: The key pathway in metabolic disorders induced by overnutrition',
        t('El estrés reductivo es el lado contrario: un exceso de moléculas reductoras (NADH, NADPH, glutatión) frente a sus formas oxidadas. Puede trabar la mitocondria, que paradójicamente produce entonces más especies reactivas, y alterar el plegado de proteínas, lo que se relaciona con resistencia a la insulina. La revisión plantea que tomar antioxidantes en exceso puede empujar en esa dirección, sobre todo en personas con obesidad.',
          'Reductive stress is the opposite side: an excess of reducing molecules (NADH, NADPH, glutathione) over their oxidized forms. It can jam the mitochondria, which paradoxically then produce more reactive species, and disrupt protein folding, which is linked to insulin resistance. The review argues that excess antioxidant intake may push in that direction, especially in people with obesity.',
          'Le stress réducteur est le côté opposé : un excès de molécules réductrices (NADH, NADPH, glutathion) par rapport à leurs formes oxydées. Il peut gripper la mitochondrie, qui produit alors paradoxalement plus d’espèces réactives, et perturber le repliement des protéines, ce qui est lié à la résistance à l’insuline. La revue avance qu’un excès d’antioxydants peut pousser dans ce sens, surtout chez les personnes obèses.'),
        ['rev'], doi='10.1016/j.jare.2025.01.012'),
]), t(f'El estrés reductivo es un concepto más reciente y se apoya sobre todo en estudios celulares y animales; en personas aún no hay forma estándar de medirlo. Lo que los ensayos sí mostraron con las pastillas antioxidantes está en el primer tema de la serie, {L1_ES}.',
      f'Reductive stress is a more recent concept, supported mostly by cell and animal studies; there’s still no standard way to measure it in people. What trials did show with antioxidant pills is in the first topic of the series, {L1_EN}.',
      f'Le stress réducteur est un concept plus récent, appuyé surtout sur des études cellulaires et animales ; chez l’humain, il n’existe pas encore de mesure standard. Ce que les essais ont montré avec les comprimés antioxydants se trouve dans le premier sujet de la série, {L1_FR}.')))


def row(where, what, status, links):
    a = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in links)
    cls, label = status
    return f'        <tr><td>{where}</td><td>{what} {a}</td><td><span class="st {cls}">{label}</span></td></tr>'


EU = t('Unión Europea', 'European Union', 'Union européenne')
US = t('EE. UU.', 'USA', 'États-Unis')
OK = ('ok', t('Vigente', 'In force', 'En vigueur'))
reg_rows = [
    row(EU, t('Alegaciones de salud de plantas y extractos, entre ellas las que prometen efecto antioxidante: la Comisión Europea pidió a la EFSA que dejara de evaluarlas y siguen en pausa. Mientras tanto, su uso depende de las normas de transición y de cada país. Las únicas alegaciones antioxidantes autorizadas (vitaminas, minerales y polifenoles del aceite de oliva) están en el tema anterior.',
              'Health claims for plants and extracts, including those promising an antioxidant effect: the European Commission asked EFSA to stop assessing them and they remain on hold. Meanwhile, their use depends on transitional rules and on each country. The only authorised antioxidant claims (vitamins, minerals and olive oil polyphenols) are in the previous topic.',
              'Allégations de santé des plantes et extraits, dont celles qui promettent un effet antioxydant : la Commission européenne a demandé à l’EFSA d’arrêter de les évaluer et elles restent en suspens. En attendant, leur usage dépend des règles transitoires et de chaque pays. Les seules allégations antioxydantes autorisées (vitamines, minéraux et polyphénols de l’huile d’olive) sont dans le sujet précédent.'),
        ('part', t('En pausa', 'On hold', 'En suspens')),
        [('GOV.UK', 'https://www.gov.uk/government/publications/update-on-health-claims-on-botanical-substances-used-in-foods'),
         (t('Tema anterior', 'Previous topic', 'Sujet précédent'), '../estres-oxidativo/')]),
    row(US, t('Norma 21 CFR 101.54(g): «alto en antioxidantes» solo vale para nutrientes con ingesta diaria de referencia. Los polifenoles y las puntuaciones ORAC no la tienen, así que no pueden sostener esa frase en la etiqueta.',
              'Rule 21 CFR 101.54(g): “high in antioxidants” only applies to nutrients with a reference daily intake. Polyphenols and ORAC scores don’t have one, so they can’t back that phrase on the label.',
              'Règle 21 CFR 101.54(g) : « riche en antioxydants » ne vaut que pour des nutriments ayant un apport quotidien de référence. Les polyphénols et les scores ORAC n’en ont pas, ils ne peuvent donc pas justifier cette mention sur l’étiquette.'),
        OK, [('LII / Cornell', 'https://www.law.cornell.edu/cfr/text/21/101.54')]),
    row(US, t('Caso POM Wonderful: el 16 de enero de 2013 la Comisión Federal de Comercio (FTC) concluyó que la empresa anunció sin pruebas suficientes que su jugo y sus extractos de granada trataban o prevenían enfermedades del corazón, cáncer de próstata y disfunción eréctil. Le exigió dos ensayos aleatorizados en personas antes de volver a hacer afirmaciones sobre enfermedades.',
              'POM Wonderful case: on 16 January 2013 the Federal Trade Commission (FTC) found the company had advertised without adequate evidence that its pomegranate juice and extracts treated or prevented heart disease, prostate cancer and erectile dysfunction. It required two randomized human trials before any new disease claims.',
              'Affaire POM Wonderful : le 16 janvier 2013, la Commission fédérale du commerce (FTC) a conclu que l’entreprise avait affirmé sans preuves suffisantes que son jus et ses extraits de grenade traitaient ou prévenaient les maladies cardiaques, le cancer de la prostate et la dysfonction érectile. Elle a exigé deux essais randomisés chez l’humain avant toute nouvelle allégation sur des maladies.'),
        ('ok', t('Resuelto', 'Decided', 'Tranché')),
        [('FTC', 'https://www.ftc.gov/legal-library/browse/cases-proceedings/082-3122-pom-wonderful-llc-roll-global-llc-matter')]),
    row(t('México', 'Mexico', 'Mexique'), t('NOM-051 (modificación publicada en el DOF el 27 de marzo de 2020), numeral 6.3: un alimento o bebida con cualquier sello de advertencia no puede hacer ninguna declaración de propiedades saludables. Un jugo con «exceso de azúcares» no puede decir que «protege tus células». Las declaraciones nutrimentales solo pueden referirse a nutrientes con valor de referencia, como vitaminas y minerales, no a los polifenoles.',
              'NOM-051 (amendment published in the DOF on 27 March 2020), section 6.3: a food or drink with any warning seal may not make any health claim. A juice labelled “excess sugars” can’t say it “protects your cells”. Nutrition claims can only refer to nutrients with a reference value, such as vitamins and minerals, not polyphenols.',
              'NOM-051 (modification publiée au DOF le 27 mars 2020), point 6.3 : un aliment ou une boisson portant un sceau d’avertissement ne peut faire aucune allégation de santé. Un jus marqué « excès de sucres » ne peut pas dire qu’il « protège tes cellules ». Les allégations nutritionnelles ne peuvent porter que sur des nutriments ayant une valeur de référence, comme les vitamines et les minéraux, pas sur les polyphénols.'),
        OK, [('DOF', 'https://dof.gob.mx/2020/SEECO/NOM_051.pdf')]),
]

S.append(f'''  <section>
    <div class="frame"><h2>{t('Regulación en Europa y América', 'Regulation in Europe and the Americas', 'Réglementation en Europe et en Amérique')}</h2></div>
    <p class="note">{t('Aquí la pregunta es cómo se venden los antioxidantes de la comida: puntuaciones, extractos de plantas y frases en la etiqueta. Lo que se permite decir de las vitaminas y los suplementos está en el tema anterior de la serie.',
                       'The question here is how food antioxidants are sold: scores, plant extracts and phrases on the label. What may be said about vitamins and supplements is in the previous topic of the series.',
                       'La question ici est de savoir comment on vend les antioxydants des aliments : scores, extraits de plantes et mentions sur l’étiquette. Ce qu’on peut dire des vitamines et des compléments se trouve dans le sujet précédent de la série.')}</p>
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
    title_tag='Radicales libres vs antioxidantes',
    description='Las fuentes detrás de la story «Radicales libres vs antioxidantes»: los puntos ORAC, frutas y verduras, qué pasa con los polifenoles, el glutatión, el estrés reductivo y la regulación en Europa y América. / The sources behind the story on free radicals vs antioxidants.',
    h1=t('Radicales vs antioxidantes: <em>las fuentes</em>', 'Radicals vs antioxidants: <em>the sources</em>', 'Radicaux vs antioxydants&nbsp;: <em>les sources</em>'),
    lede=t('Mucha gente elige bando: los radicales son el enemigo y los antioxidantes, los buenos. La biología no funciona así. Aquí están los estudios detrás de cada cifra de la story, con el tipo de evidencia de cada uno y lo que no demuestran.',
           'Many people pick a side: radicals are the enemy and antioxidants are the good guys. Biology doesn’t work that way. Here are the studies behind each number in the story, with the type of evidence for each and what they don’t show.',
           'Beaucoup de gens choisissent un camp : les radicaux sont l’ennemi et les antioxydants, les gentils. La biologie ne fonctionne pas comme ça. Voici les études derrière chaque chiffre de la story, avec le type de preuve de chacune et ce qu’elles ne montrent pas.'),
    legend_html=legend(['meta', 'obs', 'rev', 'ag']),
    sections=S,
    alt='Las stories en español, inglés y francés: Radicales libres vs antioxidantes: ¿de qué lado estás? / Free radicals vs antioxidants: whose side are you on? / Radicaux libres vs antioxydants : de quel côté es-tu ?',
    footer=t('Contenido divulgativo; no sustituye el consejo médico.',
             'For general information only, not medical advice.',
             'Contenu de vulgarisation, pas un avis médical.'),
)
html = html.replace(t('Evidencia revisada: oct 2026', 'Evidence reviewed: Oct 2026', 'Preuves revues : oct. 2026'),
                    t('Evidencia revisada: dic 2026', 'Evidence reviewed: Dec 2026', 'Preuves revues : déc. 2026'), 1)
assert 'dic 2026' in html
(OUT / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(html))
