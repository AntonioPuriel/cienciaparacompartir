"""Texto de las stories «bacterias en equipo» (ES/EN/FR), diseño «desierto» (render_desierto.py).
Segundo tema de la serie «Petróleo»: ambiente → tecnología (SynComs) → salud.
Lo de los microbios y los PFAS ya está en pfas-destruccion: la página lo enlaza, no lo repite."""

N = " "

LIMIT = 1660

DESIERTO = {
    "es": {
        "eyebrow": "Ciencia para compartir",
        "title": "Bacterias en equipo: ¿pueden limpiar un derrame de petróleo?",
        "sub": "Comunidades sintéticas (SynComs): lo que hacen en el laboratorio y lo que falta en campo",
        "stops": [
            ("7", "cepas", f"**Una SynCom armada** con las bacterias clave de una refinería degradó el 89{N}% del benceno.",
             "Ji 2026 · laboratorio"),
            ("2", "papeles", "**División del trabajo:** unas rompen los alcanos; otras ayudan (producen surfactantes, aportan nitrógeno).",
             "Wang 2023 · revisión"),
            ("250", "toneladas", f"**En Singapur,** un consorcio bajó 250 toneladas de suelo a menos de 1000{N}mg/kg en 9 a 17 semanas.",
             "Poi 2017 · experimento"),
            ("≠", "laboratorio y campo", "**El fallo más común:** las bacterias añadidas no sobreviven frente a las nativas, la toxicidad y la sequía.",
             "Koolivand 2026 · revisión"),
        ],
        "end": ("**Lo que no demuestran:** que una SynCom siga activa meses después en suelo o mar real; a menudo alimentar a las bacterias que ya están rinde igual.",
                "Koolivand 2026 · revisión"),
        "repo": "**La historia completa,** con todas las fuentes, en el repo.",
    },
    "en": {
        "eyebrow": "Science to share",
        "title": "Bacteria as a team: can they clean up an oil spill?",
        "sub": "Synthetic communities (SynComs): what they do in the lab and what’s missing in the field",
        "stops": [
            ("7", "strains", "**A SynCom built** from a refinery’s key bacteria broke down 89% of the benzene.",
             "Ji 2026 · lab"),
            ("2", "roles", "**Division of labour:** some break down alkanes; others help (they make surfactants or supply nitrogen).",
             "Wang 2023 · review"),
            ("250", "tonnes", f"**In Singapore,** a consortium brought 250 tonnes of soil below 1,000{N}mg/kg in 9 to 17 weeks.",
             "Poi 2017 · experiment"),
            ("≠", "lab and field", "**The most common failure:** added bacteria don’t survive against native ones, toxicity and drought.",
             "Koolivand 2026 · review"),
        ],
        "end": ("**What they don’t show:** that a SynCom stays active months later in real soil or sea; often, feeding the bacteria already there works just as well.",
                "Koolivand 2026 · review"),
        "repo": "**The full story,** with every source, in the repo.",
    },
    "fr": {
        "eyebrow": "La science à partager",
        "title": f"Des bactéries en équipe{N}: peuvent-elles nettoyer une marée noire{N}?",
        "sub": f"Communautés synthétiques (SynComs){N}: ce qu’elles font au labo et ce qui manque sur le terrain",
        "stops": [
            ("7", "souches", f"**Une SynCom construite** avec les bactéries clés d’une raffinerie a dégradé 89{N}% du benzène.",
             "Ji 2026 · laboratoire"),
            ("2", "rôles", f"**Division du travail{N}:** les unes cassent les alcanes{N}; les autres aident (surfactants, azote).",
             "Wang 2023 · revue"),
            ("250", "tonnes", f"**À Singapour,** un consortium a fait passer 250 tonnes de sol sous 1{N}000{N}mg/kg en 9 à 17 semaines.",
             "Poi 2017 · expérience"),
            ("≠", "labo et terrain", f"**L’échec le plus courant{N}:** les bactéries ajoutées ne survivent pas face aux locales, à la toxicité et à la sécheresse.",
             "Koolivand 2026 · revue"),
        ],
        "end": (f"**Ce que les études ne démontrent pas{N}:** qu’une SynCom reste active des mois plus tard dans un vrai sol ou en mer{N}; souvent, nourrir les bactéries déjà présentes marche aussi bien.",
                "Koolivand 2026 · revue"),
        "repo": "**L’histoire complète,** avec toutes les sources, dans le repo.",
    },
}
