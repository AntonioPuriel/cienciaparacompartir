"""Texto de las stories «estrés oxidativo: radicales libres» (ES/EN/FR), diseño «desierto» (render_desierto.py).
Cuatro cifras grandes, el recuadro de lo que no demuestran y el cierre hacia el repo.
La vía NRF2 y las ROS como señal ya están en estres-envejecimiento: aquí no se repiten, se enlazan desde la página."""

N = " "

# Sin franja reservada para el sticker: el texto baja hasta las rocas.
LIMIT = 1660

DESIERTO = {
    "es": {
        "eyebrow": "Ciencia para compartir",
        "title": "Radicales libres: ¿son el enemigo?",
        "sub": "Tu cuerpo los fabrica a propósito; el problema es el exceso",
        "stops": [
            ("1", "gen", "**Tus defensas disparan radicales** para matar bacterias. Basta que falle un gen de ese sistema para sufrir infecciones graves toda la vida.",
             "Mortimer 2025 · revisión"),
            (f"1{N}g", "de vitamina C", "**Con vitamina C y E en pastilla,** cuatro semanas de ejercicio ya no mejoraron la respuesta a la insulina. Sin pastillas, sí.",
             "Ristow 2009 · ensayo · Rogers 2023 · revisión"),
            (f"+20{N}%", "cáncer de pulmón", f"**El betacaroteno en pastilla** aumentó el cáncer de pulmón en ensayos con casi 95{N}000 personas.",
             "O’Connor 2022 · síntesis para la USPSTF"),
            ("9", "ensayos", f"**La vitamina E en pastilla** no cambió la mortalidad en más de 100{N}000 personas.",
             "O’Connor 2022 · síntesis para la USPSTF"),
        ],
        "end": ("**Lo que no demuestran:** que los radicales sean inofensivos; en exceso dañan. Tampoco que una pastilla lo arregle, ni que los kits que «miden tu estrés oxidativo» sean fiables.",
                "Murphy 2022 · consenso de expertos"),
        "repo": "**La historia completa,** con todas las fuentes, en el repo.",
    },
    "en": {
        "eyebrow": "Science to share",
        "title": "Free radicals: are they the enemy?",
        "sub": "Your body makes them on purpose; the problem is too many",
        "stops": [
            ("1", "gene", "**Your immune cells fire radicals** to kill bacteria. One faulty gene in that system is enough to cause severe infections for life.",
             "Mortimer 2025 · review"),
            (f"1{N}g", "of vitamin C", "**With vitamin C and E pills,** four weeks of exercise no longer improved the response to insulin. Without the pills, it did.",
             "Ristow 2009 · trial · Rogers 2023 · review"),
            (f"+20%", "lung cancer", "**Beta-carotene pills** increased lung cancer in trials with almost 95,000 people.",
             "O’Connor 2022 · synthesis for the USPSTF"),
            ("9", "trials", "**Vitamin E pills** didn’t change mortality in more than 100,000 people.",
             "O’Connor 2022 · synthesis for the USPSTF"),
        ],
        "end": ("**What they don’t show:** that radicals are harmless; in excess they do damage. Nor that a pill fixes it, or that kits that “measure your oxidative stress” are reliable.",
                "Murphy 2022 · expert consensus"),
        "repo": "**The full story,** with every source, in the repo.",
    },
    "fr": {
        "eyebrow": "La science à partager",
        "title": f"Radicaux libres{N}: sont-ils l’ennemi{N}?",
        "sub": f"Ton corps les fabrique exprès{N}; le problème, c’est l’excès",
        "stops": [
            ("1", "gène", "**Tes défenses tirent des radicaux** pour tuer les bactéries. Il suffit qu’un gène de ce système soit défaillant pour subir des infections graves toute la vie.",
             "Mortimer 2025 · revue"),
            (f"1{N}g", "de vitamine C", "**Avec de la vitamine C et E en comprimés,** quatre semaines de sport n’ont plus amélioré la réponse à l’insuline. Sans comprimés, si.",
             "Ristow 2009 · essai · Rogers 2023 · revue"),
            (f"+20{N}%", "cancer du poumon", f"**Le bêta-carotène en comprimés** a augmenté le cancer du poumon dans des essais avec près de 95{N}000 personnes.",
             "O’Connor 2022 · synthèse pour l’USPSTF"),
            ("9", "essais", f"**La vitamine E en comprimés** n’a pas changé la mortalité chez plus de 100{N}000 personnes.",
             "O’Connor 2022 · synthèse pour l’USPSTF"),
        ],
        "end": (f"**Ce que les études ne démontrent pas{N}:** que les radicaux soient inoffensifs{N}; en excès, ils abîment. Ni qu’un comprimé règle le problème, ni que les kits qui «{N}mesurent ton stress oxydatif{N}» soient fiables.",
                "Murphy 2022 · consensus d’experts"),
        "repo": "**L’histoire complète,** avec toutes les sources, dans le repo.",
    },
}
