"""Texto de las stories «petróleo derramado» (ES/EN/FR), diseño «desierto» (render_desierto.py).
Primer tema de la serie «Petróleo»: ambiente → tecnología (SynComs) → salud."""

N = " "

LIMIT = 1660

DESIERTO = {
    "es": {
        "eyebrow": "Ciencia para compartir",
        "title": "Petróleo derramado: ¿a dónde va y cuánto tarda en irse?",
        "sub": "Una parte se la comen las bacterias; otra se queda décadas",
        "stops": [
            ("87", "días de fuga", "**Deepwater Horizon (2010):** el crudo salió al golfo de México casi tres meses. Una parte se hundió al fondo, donde casi no se degrada.",
             "Passow 2021 · revisión"),
            ("1–6", "días para la mitad", "**Las bacterias que ya vivían ahí** se multiplicaron en la pluma profunda y redujeron los alcanos a la mitad en días.",
             "Hazen 2010 · medición"),
            ("32", "años después", "**Exxon Valdez (1989):** aún quedan manchas enterradas bajo las piedras de Alaska, casi sin cambiar.",
             "Heintz 2023 · medición"),
            ("9", "meses de fuga", "**Ixtoc I (1979), Campeche:** el gran derrame mexicano duró 9 meses y casi nadie estudió qué dejó.",
             "Soto 2014 · revisión"),
        ],
        "end": ("**Lo que no demuestran:** que «se degrada solo» sea rápido. Los alcanos se van en días; lo pesado (HAP, asfaltenos) se queda décadas en sedimentos y suelos.",
                "Hazen 2010 · Heintz 2023"),
        "repo": "**La historia completa,** con todas las fuentes, en el repo.",
    },
    "en": {
        "eyebrow": "Science to share",
        "title": "Spilled oil: where does it go and how long does it take to leave?",
        "sub": "Bacteria eat some of it; some stays for decades",
        "stops": [
            ("87", "days of leaking", "**Deepwater Horizon (2010):** oil gushed into the Gulf of Mexico for almost three months. Some of it sank to the seafloor, where it barely breaks down.",
             "Passow 2021 · review"),
            ("1–6", "days to halve", "**Bacteria already living there** multiplied in the deep plume and cut the alkanes by half within days.",
             "Hazen 2010 · measurement"),
            ("32", "years later", "**Exxon Valdez (1989):** patches of oil are still buried under Alaska’s beach stones, almost unchanged.",
             "Heintz 2023 · measurement"),
            ("9", "months of leaking", "**Ixtoc I (1979), Campeche:** Mexico’s great spill lasted 9 months, and hardly anyone studied what it left behind.",
             "Soto 2014 · review"),
        ],
        "end": ("**What they don’t show:** that “it breaks down on its own” means fast. Alkanes go in days; the heavy part (PAHs, asphaltenes) stays for decades in sediments and soils.",
                "Hazen 2010 · Heintz 2023"),
        "repo": "**The full story,** with every source, in the repo.",
    },
    "fr": {
        "eyebrow": "La science à partager",
        "title": f"Pétrole déversé{N}: où va-t-il et combien de temps met-il à partir{N}?",
        "sub": f"Les bactéries en mangent une partie{N}; une autre reste des décennies",
        "stops": [
            ("87", "jours de fuite", f"**Deepwater Horizon (2010){N}:** le brut s’est échappé dans le golfe du Mexique pendant près de trois mois. Une partie a coulé au fond, où elle se dégrade à peine.",
             "Passow 2021 · revue"),
            ("1–6", "jours pour la moitié", "**Les bactéries qui vivaient déjà là** se sont multipliées dans le panache profond et ont réduit les alcanes de moitié en quelques jours.",
             "Hazen 2010 · mesures"),
            ("32", "ans après", f"**Exxon Valdez (1989){N}:** des taches restent enfouies sous les galets de l’Alaska, presque inchangées.",
             "Heintz 2023 · mesures"),
            ("9", "mois de fuite", f"**Ixtoc I (1979), Campeche{N}:** la grande marée noire mexicaine a duré 9 mois, et presque personne n’a étudié ce qu’elle a laissé.",
             "Soto 2014 · revue"),
        ],
        "end": (f"**Ce que les études ne démontrent pas{N}:** que «{N}ça se dégrade tout seul{N}» soit rapide. Les alcanes partent en quelques jours{N}; le lourd (HAP, asphaltènes) reste des décennies dans les sédiments et les sols.",
                "Hazen 2010 · Heintz 2023"),
        "repo": "**L’histoire complète,** avec toutes les sources, dans le repo.",
    },
}
