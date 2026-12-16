"""Texto de las stories «petróleo y salud» (ES/EN/FR), diseño «desierto» (render_desierto.py).
Tercer tema de la serie «Petróleo»: ambiente → tecnología (SynComs) → salud."""

N = " "

LIMIT = 1660

DESIERTO = {
    "es": {
        "eyebrow": "Ciencia para compartir",
        "title": "¿Qué le hace el petróleo a quien lo limpia o vive cerca?",
        "sub": "Benceno, vapores y derrames: lo que muestran las cohortes",
        "stops": [
            (f"1,6×", "más asma", "**Asma:** quienes limpiaron Deepwater Horizon tuvieron más asma que quienes no.",
             "Lawrence 2022 · cohorte"),
            (f"1,9×", "más síntomas", "**Mareos, migrañas, hormigueo:** el doble de trabajadores con dos o más síntomas neurológicos entre los más expuestos.",
             "Cowan 2025 · cohorte"),
            ("2×", "mortalidad neonatal", "**Nigeria:** un derrame cerca de casa antes del embarazo duplicó la mortalidad de recién nacidos.",
             "Bruederle 2019 · observacional"),
            (f"+36{N}%", "leucemia", f"**Leucemia** en quienes viven a menos de 8{N}km de complejos petroquímicos.",
             "Lin 2020 · metaanálisis"),
        ],
        "end": ("**Lo que no demuestran:** causa directa; son asociaciones y muchos síntomas son autorreportados. En Latinoamérica (Amazonía de Ecuador) los estudios se contradicen.",
                "Uyttersprot 2022 · revisión"),
        "repo": "**La historia completa,** con todas las fuentes, en el repo.",
    },
    "en": {
        "eyebrow": "Science to share",
        "title": "What does oil do to those who clean it up or live nearby?",
        "sub": "Benzene, fumes and spills: what the cohorts show",
        "stops": [
            ("1.6×", "more asthma", "**Asthma:** Deepwater Horizon clean-up workers had more asthma than those who didn’t take part.",
             "Lawrence 2022 · cohort"),
            ("1.9×", "more symptoms", "**Dizziness, migraines, tingling:** twice as many workers with two or more neurological symptoms among the most exposed.",
             "Cowan 2025 · cohort"),
            ("2×", "newborn deaths", "**Nigeria:** a spill near home before pregnancy doubled newborn mortality.",
             "Bruederle 2019 · observational"),
            ("+36%", "leukaemia", f"**Leukaemia** among people living less than 8{N}km from petrochemical complexes.",
             "Lin 2020 · meta-analysis"),
        ],
        "end": ("**What they don’t show:** direct cause; these are associations and many symptoms are self-reported. In Latin America (Ecuador’s Amazon) the studies contradict each other.",
                "Uyttersprot 2022 · review"),
        "repo": "**The full story,** with every source, in the repo.",
    },
    "fr": {
        "eyebrow": "La science à partager",
        "title": f"Que fait le pétrole à ceux qui le nettoient ou vivent à côté{N}?",
        "sub": f"Benzène, vapeurs et marées noires{N}: ce que montrent les cohortes",
        "stops": [
            ("1,6×", "plus d’asthme", f"**Asthme{N}:** ceux qui ont nettoyé Deepwater Horizon ont eu plus d’asthme que les autres.",
             "Lawrence 2022 · cohorte"),
            ("1,9×", "plus de symptômes", f"**Vertiges, migraines, fourmillements{N}:** deux fois plus de travailleurs avec deux symptômes neurologiques ou plus chez les plus exposés.",
             "Cowan 2025 · cohorte"),
            ("2×", "mortalité néonatale", f"**Nigeria{N}:** une marée noire près de chez soi avant la grossesse a doublé la mortalité des nouveau-nés.",
             "Bruederle 2019 · observationnelle"),
            (f"+36{N}%", "leucémie", f"**Leucémie** chez les personnes vivant à moins de 8{N}km de complexes pétrochimiques.",
             "Lin 2020 · méta-analyse"),
        ],
        "end": (f"**Ce que les études ne démontrent pas{N}:** une cause directe{N}; ce sont des associations et beaucoup de symptômes sont déclarés par les personnes elles-mêmes. En Amérique latine (Amazonie équatorienne), les études se contredisent.",
                "Uyttersprot 2022 · revue"),
        "repo": "**L’histoire complète,** avec toutes les sources, dans le repo.",
    },
}
