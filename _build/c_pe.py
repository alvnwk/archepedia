"""Archè · Pérou / Peru. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D8 = ("8 décembre 2026", "8 December 2026")

PE = {
    "name": ("Pérou", "Peru"),
    "date": D8,
    "region": LATAM,
    "desc": ("La vie politique péruvienne en clair : la présidente Keiko Fujimori depuis juillet 2026, le retour d'un Congrès à deux chambres, le Premier ministre Luis Galarreta, l'instabilité politique et les enjeux. Archè, une création Nova Civic.",
             "Peruvian politics explained: President Keiko Fujimori since July 2026, the return of a two-chamber Congress, Prime Minister Luis Galarreta, political instability and the issues. Archè, a Nova Civic creation."),
    "flag": ["#d91023", "#ffffff", "#d91023"],
    "lead": ("Le Pérou sort d'une décennie d'instabilité : Keiko Fujimori, investie le 28 juillet 2026, est la neuvième personne à présider le pays en dix ans. Fille de l'ancien président Alberto Fujimori, battue trois fois au second tour, elle a cette fois devancé le candidat de gauche Roberto Sánchez de moins de 50 000 voix. Le Congrès retrouve deux chambres, un Sénat et une Chambre des députés, pour la première fois depuis 1992. Son parti, Fuerza Popular, y est le premier groupe, sans majorité seul.",
             "Peru is emerging from a decade of instability: Keiko Fujimori, sworn in on 28 July 2026, is the ninth person to lead the country in ten years. The daughter of former President Alberto Fujimori, beaten three times in runoffs, she this time edged out left-wing candidate Roberto Sánchez by fewer than 50,000 votes. Congress has two chambers again, a Senate and a Chamber of Deputies, for the first time since 1992. Her party, Fuerza Popular, is the largest group in both, without a majority of its own."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1993", "1993 constitution")),
        (("Présidente", "President"), ("Keiko Fujimori", "Keiko Fujimori"), ("Fuerza Popular, depuis le 28 juillet 2026", "Fuerza Popular, since 28 July 2026")),
        (("Président du Conseil des ministres", "Prime minister"), ("Luis Galarreta", "Luis Galarreta"), ("Aussi premier vice-président", "Also first vice-president")),
        (("Mandat", "Term"), ("Cinq ans", "Five years"), ("Jusqu'en 2031", "Until 2031")),
        (("Sénat", "Senate"), ("60 sièges", "60 seats"), ("Fuerza Popular : 22", "Fuerza Popular: 22")),
        (("Chambre des députés", "Chamber of Deputies"), ("130 sièges", "130 seats"), ("Fuerza Popular : 41", "Fuerza Popular: 41")),
        (("Capitale", "Capital"), ("Lima", "Lima"), ("Environ 34 millions d'habitants", "About 34 million people")),
        (("Présidents depuis 2016", "Presidents since 2016"), ("Neuf", "Nine"), ("Destitutions et démissions en série", "A series of removals and resignations")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("2031", "2031"), "h": ("Élections générales", "General election"), "p": ("Présidentielle et renouvellement des deux chambres, à la fin du mandat de cinq ans.", "Presidential election and renewal of both chambers, at the end of the five-year term.")},
        ],
        "next_src": [("JNE", "https://portal.jne.gob.pe/")],
        "news": [
            {"d": ("28 juillet 2026", "28 July 2026"), "h": ("Investiture de Keiko Fujimori", "Keiko Fujimori sworn in"), "p": ("Elle nomme 18 ministres, avec Luis Galarreta à la tête du gouvernement et Elmer Cuba à l'Économie. Priorité affichée : la sécurité.", "She appoints 18 ministers, with Luis Galarreta heading the government and Elmer Cuba at the economy ministry. Stated priority: security."), "hot": True},
            {"d": ("Juillet 2026", "July 2026"), "h": ("Installation du Sénat", "The Senate is installed"), "p": ("Miguel Torres, de Fuerza Popular, est élu président du Sénat avec 30 voix sur 60.", "Miguel Torres of Fuerza Popular is elected Senate president with 30 votes out of 60.")},
            {"d": ("3 juillet 2026", "3 July 2026"), "h": ("Victoire proclamée", "Victory declared"), "p": ("Le Jury national des élections proclame Keiko Fujimori élue ; Roberto Sánchez dénonce une fraude.", "The National Elections Jury declares Keiko Fujimori elected; Roberto Sánchez alleges fraud.")},
        ],
        "src": [("Andina, juillet 2026", "https://andina.pe/ingles/noticia-peru-president-keiko-fujimori-swears-in-new-cabinet-1085463.aspx"), ("ABC News / AP, juillet 2026", "https://abcnews.com/International/wireStory/keiko-fujimoris-party-wins-senate-presidency-peru-ahead-135105581"),
                ("Al Jazeera, juillet 2026", "https://www.aljazeera.com/news/2026/7/3/keiko-fujimori-officially-declared-winner-of-peru-presidential-race")],
    },
    "regime": {
        "intro": ("Un régime présidentiel où le Congrès peut destituer le président.", "A presidential system in which Congress can remove the president."),
        "cards": [
            {"k": ("La présidence", "The presidency"), "h": ("Cinq ans", "Five years"), "p": ("La présidente est élue au suffrage direct avec deux vice-présidents, sans réélection immédiate.", "The president is directly elected with two vice-presidents, without immediate re-election.")},
            {"k": ("Le Conseil des ministres", "The Council of Ministers"), "h": ("Un Premier ministre", "A prime minister"), "p": ("Il doit obtenir la confiance du Congrès dans les 30 jours.", "It must win a confidence vote in Congress within 30 days.")},
            {"k": ("Le Congrès", "Congress"), "h": ("De nouveau bicaméral", "Bicameral again"), "p": ("Une réforme de 2024 a rétabli le Sénat, supprimé par Alberto Fujimori en 1992.", "A 2024 reform restored the Senate, abolished by Alberto Fujimori in 1992.")},
            {"k": ("La « vacance »", "“Vacancy”"), "h": ("Destitution", "Removal"), "p": ("Le Congrès peut déclarer la vacance de la présidence pour « incapacité morale permanente » ; ce mécanisme a fait tomber plusieurs présidents.", "Congress can declare the presidency vacant for “permanent moral incapacity”; the mechanism has toppled several presidents.")},
        ],
        "callout": ("Pedro Castillo, Dina Boluarte et d'autres présidents ont été destitués ou poussés à la démission par le Congrès depuis 2018.", "Pedro Castillo, Dina Boluarte and other presidents have been removed or forced to resign by Congress since 2018."),
        "src": [("Constitution du Pérou", "https://www.constituteproject.org/constitution/Peru_2021")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Présidente de la République", "President"), "name": "Keiko Fujimori", "photo": "Keiko Fujimori",
             "text": ("Cheffe de Fuerza Popular, candidate en 2011, 2016, 2021 et 2026 ; elle a été placée en détention provisoire entre 2018 et 2020 dans une enquête sur le financement de ses campagnes.", "Leader of Fuerza Popular, candidate in 2011, 2016, 2021 and 2026; she was held in pre-trial detention between 2018 and 2020 in an investigation into her campaign financing."),
             "facts": [(("En fonction depuis", "In office since"), ("28 juillet 2026", "28 July 2026"))]},
            {"role": ("Président du Conseil des ministres", "President of the Council of Ministers"), "name": "Luis Galarreta", "photo": "Luis Galarreta",
             "text": ("Cadre de Fuerza Popular, ancien président du Congrès.", "A Fuerza Popular figure and former president of Congress."),
             "facts": []},
            {"role": ("Président du Sénat", "President of the Senate"), "name": "Miguel Torres",
             "text": ("Élu en juillet 2026.", "Elected in July 2026."),
             "facts": []},
        ],
        "src": [("AS/COA, gouvernement Fujimori", "https://www.as-coa.org/articles/peru-whos-who-keiko-fujimoris-cabinet")],
    },
    "parl": {
        "chambers": [
            {"name": ("Chambre des députés", "Chamber of Deputies"), "meta": ("Élue le 12 avril 2026", "Elected on 12 April 2026"), "rows": 6, "maj": 66,
             "groups": [["JP", ("Juntos por el Perú", "Juntos por el Perú"), 32, "#c8102e"],
                        ["AN", ("Ahora Nación", "Ahora Nación"), 10, "#e67e22"],
                        ["PBG", ("Parti du bon gouvernement", "Good Government Party"), 18, "#2e86c1"],
                        ["PCO", ("Parti civique Obras", "Civic Party Obras"), 14, "#16a085"],
                        ["RP", ("Renovación Popular", "Renovación Popular"), 15, "#1c2e6e"],
                        ["FP", ("Fuerza Popular", "Fuerza Popular"), 41, "#f28c00"]],
             "note": ("Six partis seulement ont franchi le seuil. Fuerza Popular et son allié Renovación Popular totalisent 56 sièges, sous la majorité de 66.", "Only six parties cleared the threshold. Fuerza Popular and its ally Renovación Popular total 56 seats, short of the 66 majority."),
             "src": [("El Peruano", "https://elperuano.pe/noticia/298347-seis-partidos-en-el-nuevo-congreso")]},
        ],
    },
    "parties": {
        "intro": ("Une droite majoritaire face à une gauche menée par Juntos por el Perú.", "A right-wing majority facing a left led by Juntos por el Perú."),
        "list": [
            (("Fuerza Popular", "Fuerza Popular"), "FP", ("Droite, au pouvoir", "Right, in power"), ("Le parti fujimoriste.", "The Fujimorist party.")),
            (("Renovación Popular", "Renovación Popular"), "RP", ("Droite conservatrice, alliée", "Conservative right, ally"), ("Le parti de l'ancien maire de Lima Rafael López Aliaga.", "Former Lima mayor Rafael López Aliaga's party.")),
            (("Juntos por el Perú", "Juntos por el Perú"), "JP", ("Gauche, opposition", "Left, opposition"), ("Le parti de Roberto Sánchez, deuxième force du Congrès.", "Roberto Sánchez's party, the second force in Congress.")),
        ],
        "src": [("La República, juin 2026", "https://larepublica.pe/politica/2026/06/18/la-camara-de-diputados-toma-forma-alianzas-definiran-el-proximo-quinquenio-hnews-801180")],
    },
    "elections": {
        "intro": ("Les élections générales de 2026.", "The 2026 general election."),
        "list": [
            {"k": ("Présidentielle, 12 avril et 7 juin 2026", "Presidential, 12 April and 7 June 2026"), "h": ("Keiko Fujimori élue de justesse", "Keiko Fujimori narrowly elected"),
             "p": ("L'une des élections les plus serrées de l'histoire récente : moins de 50 000 voix d'écart, le vote des Péruviens de l'étranger ayant compté.", "One of the closest elections in recent history: fewer than 50,000 votes apart, with Peruvians abroad making a difference."),
             "src": [("Intellinews", "https://www.intellinews.com/fujimori-wins-peru-on-votes-from-peruvians-who-don-t-live-there-448643/")]},
        ],
        "systems": [
            {"k": ("Présidence", "Presidency"), "h": ("Majoritaire à deux tours", "Two-round majority"), "p": ("Vote obligatoire.", "Compulsory voting.")},
            {"k": ("Congrès", "Congress"), "h": ("Proportionnelle avec seuil", "Proportional with threshold"), "p": ("Élu en même temps que la présidente.", "Elected at the same time as the president.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'insécurité", "Insecurity"), ("Extorsions et assassinats liés au crime organisé ont provoqué de grandes grèves à Lima.", "Extortion and killings linked to organised crime have triggered big strikes in Lima.")),
            (("La stabilité", "Stability"), ("La présidente dispose avec ses alliés d'assez de sièges au Sénat pour se protéger d'une destitution.", "With her allies, the president has enough Senate seats to shield herself from removal.")),
            (("Le passé fujimoriste", "The Fujimori legacy"), ("Le régime d'Alberto Fujimori (1990-2000) reste source de division : fin du terrorisme pour les uns, corruption et violations des droits humains pour les autres.", "Alberto Fujimori's regime (1990-2000) remains divisive: the end of terrorism for some, corruption and human rights abuses for others.")),
            (("Les mines", "Mining"), ("Cuivre et or font vivre l'économie, avec des conflits sociaux récurrents.", "Copper and gold drive the economy, with recurring social conflicts.")),
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/peru-politics-key-players-2026/")],
    },
    "history": [
        ("1821", ("Indépendance.", "Independence.")),
        ("1980", ("Retour de la démocratie ; début de la guérilla du Sentier lumineux.", "Return to democracy; Shining Path insurgency begins.")),
        ("1992", ("« Autocoup » d'Alberto Fujimori.", "Alberto Fujimori's “self-coup”.")),
        ("2000", ("Chute de Fujimori.", "Fujimori falls.")),
        ("2018", ("Démission de Pedro Pablo Kuczynski ; début de l'instabilité.", "Pedro Pablo Kuczynski resigns; instability begins.")),
        ("2022", ("Pedro Castillo tente de dissoudre le Congrès et est destitué.", "Pedro Castillo tries to dissolve Congress and is removed.")),
        ("2026", ("Keiko Fujimori présidente ; retour du Sénat.", "Keiko Fujimori president; the Senate returns.")),
    ],
    "lexicon": [
        (("Vacance présidentielle", "Presidential vacancy"), ("Procédure de destitution pour « incapacité morale ».", "Removal procedure for “moral incapacity”.")),
        (("JNE", "JNE"), ("Jury national des élections.", "National Elections Jury.")),
        (("ONPE", "ONPE"), ("Office national des processus électoraux, qui compte les voix.", "National Office of Electoral Processes, which counts votes.")),
    ],
    "sources": [
        (("Jury national des élections", "National Elections Jury"), "https://portal.jne.gob.pe/"),
        (("Andina", "Andina"), "https://andina.pe/ingles/"),
        (("Congrès du Pérou", "Congress of Peru"), "https://www.congreso.gob.pe/"),
    ],
}
