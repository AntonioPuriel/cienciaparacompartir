"""Texto de las stories «radicales libres vs antioxidantes» (ES/EN/FR), diseño «desierto» (render_desierto.py).
Segundo tema de la serie «Estrés oxidativo». Lo de las pastillas (USPSTF, Ristow) ya está en estres-oxidativo: aquí no se repite."""

N = "\u00a0"

LIMIT = 1660

DESIERTO = {
    "es": {
        "eyebrow": "Ciencia para compartir",
        "title": "Radicales libres vs antioxidantes: ¿de qué lado estás?",
        "sub": "Spoiler: de ninguno; tu cuerpo necesita a los dos",
        "stops": [
            ("2012", "adiós al ORAC", "**El USDA retiró su tabla de «puntos antioxidantes»** de los alimentos: no hay pruebas de que ese valor de laboratorio explique sus beneficios.",
             "USDA 2012 · agencia"),
            (f"5", "porciones al día", f"**Dos de fruta y tres de verdura** se asociaron con un 13{N}% menos de mortalidad en casi 2{N}millones de personas. Los jugos y las papas, no.",
             "Wang 2021 · cohortes y metaanálisis"),
            (f"~100{N}%", "gracias a tus bacterias", "**La mayoría de los polifenoles llega al colon** sin absorberse. Ahí tus bacterias los transforman y, en algunas personas, se aprovecha casi todo.",
             "Williamson 2025 · revisión"),
            ("2", "lados del desequilibrio", "**Tus células fabrican sus propios antioxidantes,** como el glutatión. Y el exceso de ese lado también daña: se llama estrés reductivo.",
             "Kennedy 2020 · Zhang 2025 · revisiones"),
        ],
        "end": ("**Lo que no demuestran:** que frutas y verduras protejan por ser antioxidantes. Es una asociación, y puede deberse a la fibra o a otros hábitos. **Tu bando:** el equilibrio.",
                "Wang 2021 · USDA 2012"),
        "repo": "**La historia completa,** con todas las fuentes, en el repo.",
    },
    "en": {
        "eyebrow": "Science to share",
        "title": "Free radicals vs antioxidants: whose side are you on?",
        "sub": "Spoiler: neither; your body needs both",
        "stops": [
            ("2012", "goodbye ORAC", "**The USDA pulled its table of “antioxidant points”** for foods: there’s no evidence that this lab value explains their benefits.",
             "USDA 2012 · agency"),
            ("5", "servings a day", f"**Two of fruit and three of vegetables** were linked to 13% lower mortality in almost 2{N}million people. Juices and potatoes weren’t.",
             "Wang 2021 · cohorts and meta-analysis"),
            ("~100%", "thanks to your bacteria", "**Most polyphenols reach the colon** unabsorbed. There your bacteria transform them and, in some people, almost all of it gets used.",
             "Williamson 2025 · review"),
            ("2", "sides of imbalance", "**Your cells make their own antioxidants,** like glutathione. And too much on that side also does harm: it’s called reductive stress.",
             "Kennedy 2020 · Zhang 2025 · reviews"),
        ],
        "end": ("**What they don’t show:** that fruit and vegetables protect because they’re antioxidants. It’s an association, and it may be down to fibre or other habits. **Your side:** balance.",
                "Wang 2021 · USDA 2012"),
        "repo": "**The full story,** with every source, in the repo.",
    },
    "fr": {
        "eyebrow": "La science à partager",
        "title": f"Radicaux libres vs antioxydants{N}: de quel côté es-tu{N}?",
        "sub": f"Spoiler{N}: d’aucun{N}; ton corps a besoin des deux",
        "stops": [
            ("2012", "adieu l’ORAC", f"**L’USDA a retiré son tableau de «{N}points antioxydants{N}»** des aliments{N}: rien ne prouve que cette valeur de laboratoire explique leurs bienfaits.",
             "USDA 2012 · agence"),
            ("5", "portions par jour", f"**Deux de fruits et trois de légumes** ont été associées à une mortalité 13{N}% plus basse chez près de 2{N}millions de personnes. Pas les jus ni les pommes de terre.",
             "Wang 2021 · cohortes et méta-analyse"),
            (f"~100{N}%", "grâce à tes bactéries", "**La plupart des polyphénols arrivent au côlon** sans être absorbés. Là, tes bactéries les transforment et, chez certaines personnes, presque tout est utilisé.",
             "Williamson 2025 · revue"),
            ("2", "côtés du déséquilibre", f"**Tes cellules fabriquent leurs propres antioxydants,** comme le glutathion. Et l’excès de ce côté-là abîme aussi{N}: c’est le stress réducteur.",
             "Kennedy 2020 · Zhang 2025 · revues"),
        ],
        "end": (f"**Ce que les études ne démontrent pas{N}:** que fruits et légumes protègent parce qu’ils sont antioxydants. C’est une association, qui peut venir des fibres ou d’autres habitudes. **Ton camp{N}:** l’équilibre.",
                "Wang 2021 · USDA 2012"),
        "repo": "**L’histoire complète,** avec toutes les sources, dans le repo.",
    },
}
