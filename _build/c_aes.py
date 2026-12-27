"""Archè · Alliance des États du Sahel / Alliance of Sahel States. Vérifié le 8 décembre 2026."""
from common import ISSUES_I
from c_g7 import S
from c_regorgs_common import D8, REG

AES = {
    "name": ("Alliance des États du Sahel", "Alliance of Sahel States"),
    "date": D8,
    "region": REG,
    "own_titles": True,
    "desc": ("L'AES en clair : la confédération du Mali, du Burkina Faso et du Niger, dirigés par des militaires, sortie de la Cédéao, présidée par Abdourahamane Tiani, avec sa force unifiée, sa banque et son passeport. Archè, une création Stoicism.",
             "The AES explained: the confederation of Mali, Burkina Faso and Niger, all led by the military, which left ECOWAS, chaired by Abdourahamane Tiani, with its unified force, its bank and its passport. Archè, a Stoicism creation."),
    "flag": ["#2e7d32", "#c8a400", "#2e7d32"],
    "lead": ("Trois pays du Sahel central, tous gouvernés par des militaires arrivés au pouvoir par des coups d'État entre 2020 et 2023, ont d'abord signé un pacte de défense en 2023 puis fondé une confédération en 2024. Ils ont rompu avec la Cédéao et la France et se sont rapprochés de la Russie. L'AES veut mutualiser leur armée, leur diplomatie et une partie de leur économie face aux groupes djihadistes, qui contrôlent de vastes zones.",
             "Three countries of the central Sahel, all ruled by soldiers who came to power in coups between 2020 and 2023, first signed a defence pact in 2023 and then founded a confederation in 2024. They broke with ECOWAS and France and moved closer to Russia. The AES aims to pool their armies, diplomacy and part of their economies against jihadist groups, which control vast areas."),
    "facts": [
        (("Nature", "Nature"), ("Confédération", "Confederation"), ("Traité de Niamey, 6 juillet 2024", "Treaty of Niamey, 6 July 2024")),
        (("Membres", "Members"), ("3 États", "3 states"), ("Mali, Burkina Faso, Niger", "Mali, Burkina Faso, Niger")),
        (("Président", "President"), ("Abdourahamane Tiani", "Abdourahamane Tiani"), ("Chef de l'État nigérien, depuis le 23 décembre 2026", "Niger's head of state, since 23 December 2026")),
        (("Mandat", "Term"), ("Un an", "One year"), ("Tournant", "Rotating")),
        (("Origine", "Origin"), ("Charte du Liptako-Gourma", "Liptako-Gourma Charter"), ("16 septembre 2023, pacte de défense", "16 September 2023, defence pact")),
        (("Force unifiée", "Unified force"), ("Environ 5 000 soldats", "About 5,000 troops"), ("État-major à Niamey", "Headquarters in Niamey")),
        (("Habitants", "Population"), ("Environ 75 millions", "About 75 million"), ("Sur 2,8 millions de km²", "Over 2.8 million km²")),
        (("Cédéao", "ECOWAS"), ("Quittée", "Left"), ("Le 29 janvier 2025", "On 29 January 2025")),
    ],
    "sections": S(None, ("Les organes", "The bodies"), ("Sessions et présidences", "Sessions and presidencies")),
    "agenda": {
        "next": [
            {"d": ("Décembre 2027", "December 2027"), "h": ("Fin de la présidence d'Abdourahamane Tiani", "End of Abdourahamane Tiani's presidency"), "p": ("Le Collège des chefs d'État désigne son président pour un an.", "The College of Heads of State appoints its president for one year.")},
        ],
        "next_src": [("APA News, décembre 2025", "https://fr.apanews.net/diplomacy/a-bamako-les-chefs-detat-de-laes-resserrent-les-rangs/")],
        "news": [
            {"d": ("23 décembre 2026", "23 December 2026"), "h": ("Sommet de Ouagadougou", "Ouagadougou summit"), "p": ("Abdourahamane Tiani succède à Ibrahim Traoré pour un an. Trois protocoles sont adoptés, dont un sur la banque commune, ainsi qu'un cadre de négociation avec la Cédéao.", "Abdourahamane Tiani succeeds Ibrahim Traoré for one year. Three protocols are adopted, including one on the joint bank, along with a framework for talks with ECOWAS."), "hot": True},
            {"d": ("Août 2026", "August 2026"), "h": ("Session du Parlement confédéral", "Confederal parliament session"), "p": ("Les députés des trois pays se réunissent à Niamey.", "Members from the three countries meet in Niamey.")},
            {"d": ("Juillet 2026", "July 2026"), "h": ("Passeport biométrique AES", "Biometric AES passport"), "p": ("Le Niger délivre le passeport commun, qui remplace celui de la Cédéao.", "Niger issues the common passport, which replaces the ECOWAS one.")},
            {"d": ("23 décembre 2025", "23 December 2025"), "h": ("Session de Bamako", "Bamako session"), "p": ("Ibrahim Traoré succède à Assimi Goïta ; lancement de la force unifiée et de la banque confédérale.", "Ibrahim Traoré succeeds Assimi Goïta; launch of the unified force and the confederal bank."), "hot": True},
        ],
        "src": [("Afrik.com, décembre 2026", "https://www.afrik.com/aes-tiani-prend-la-presidence-un-cadre-officiel-de-negociations-avec-la-cedeao-adopte"), ("allAfrica, 24 décembre 2026", "https://fr.allafrica.com/stories/202612240200.html"), ("AllAfrica, août 2026", "https://fr.allafrica.com/stories/202608270500.html"), ("Model Diplomat", "https://modeldiplomat.com/story/niger-launches-aes-biometric-passport"),
                ("Al Jazeera, décembre 2025", "https://www.aljazeera.com/features/2025/12/31/a-marriage-of-three-will-mali-niger-burkina-faso-bloc-reshape-the-sahel")],
    },
    "regime": {
        "intro": ("Une confédération : chaque État reste souverain, mais délègue défense, diplomatie et certains projets.", "A confederation: each state stays sovereign but delegates defence, diplomacy and some projects."),
        "cards": [
            {"k": ("Le Collège des chefs d'État", "The College of Heads of State"), "h": ("L'organe suprême", "The supreme body"), "p": ("Les trois présidents ; l'un d'eux préside la confédération pour un an.", "The three presidents; one of them chairs the confederation for a year.")},
            {"k": ("Le Parlement confédéral", "The Confederal Parliament"), "h": ("À Niamey", "In Niamey"), "p": ("Des députés désignés par les organes législatifs de transition.", "Members appointed by the transitional legislatures.")},
            {"k": ("La force unifiée", "The unified force"), "h": ("FU-AES", "FU-AES"), "p": ("Une armée commune contre les groupes djihadistes, lancée en décembre 2025.", "A joint army against jihadist groups, launched in December 2025.")},
            {"k": ("La BCID-AES", "BCID-AES"), "h": ("Banque confédérale", "Confederal bank"), "p": ("Banque d'investissement et de développement, capital annoncé de 500 milliards de francs CFA.", "Investment and development bank, announced capital of 500 billion CFA francs.")},
        ],
        "callout": ("Les trois pays restent dans l'UEMOA et gardent le franc CFA, malgré des discours sur la souveraineté monétaire.", "The three countries remain in WAEMU and keep the CFA franc, despite talk of monetary sovereignty."),
        "src": [("ISS, mars 2026", "https://issafrica.org/iss-today/will-the-aes-unified-force-succeed-where-the-g5-sahel-failed")],
    },
    "gov": {
        "intro": ("Les trois dirigeants au 27 décembre 2026.", "The three leaders on 27 December 2026."),
        "people": [
            {"role": ("Président de la Confédération AES, président du Niger", "President of the AES Confederation, President of Niger"), "name": "Abdourahamane Tiani", "photo": "Abdourahamane Tiani",
             "text": ("Général, au pouvoir au Niger depuis le coup d'État de juillet 2023.", "A general, in power in Niger since the July 2023 coup."),
             "facts": [(("Depuis", "Since"), ("23 décembre 2026", "23 December 2026"))]},
            {"role": ("Président du Faso", "President of Faso"), "name": "Ibrahim Traoré", "photo": "Capitaine Ibrahim Traoré",
             "text": ("Capitaine, au pouvoir depuis le coup d'État de septembre 2022. Il a présidé l'AES de décembre 2025 à décembre 2026.", "A captain, in power since the September 2022 coup. He chaired the AES from December 2025 to December 2026."),
             "facts": []},
            {"role": ("Président de la transition du Mali", "Transitional President of Mali"), "name": "Assimi Goïta", "photo": "Assimi Goïta",
             "text": ("Premier président de l'AES, de 2024 à 2025.", "First AES president, from 2024 to 2025."),
             "facts": []},
        ],
        "src": [("APA News", "https://fr.apanews.net/diplomacy/a-bamako-les-chefs-detat-de-laes-resserrent-les-rangs/")],
    },
    "parties": {
        "intro": ("Les trois membres.", "The three members."),
        "list": [
            (("Mali", "Mali"), "", ("Coups de 2020 et 2021", "Coups of 2020 and 2021"), ("Capitale Bamako, dirigé par le général Assimi Goïta.", "Capital Bamako, led by General Assimi Goïta.")),
            (("Burkina Faso", "Burkina Faso"), "", ("Coups de 2022", "Coups of 2022"), ("Capitale Ouagadougou, dirigé par le capitaine Ibrahim Traoré.", "Capital Ouagadougou, led by Captain Ibrahim Traoré.")),
            (("Niger", "Niger"), "", ("Coup de 2023", "Coup of 2023"), ("Capitale Niamey, dirigé par le général Abdourahamane Tiani.", "Capital Niamey, led by General Abdourahamane Tiani.")),
        ],
        "src": [("Al Jazeera", "https://www.aljazeera.com/features/2025/12/31/a-marriage-of-three-will-mali-niger-burkina-faso-bloc-reshape-the-sahel")],
    },
    "elections": {
        "intro": ("Aucun des trois dirigeants n'a été élu ; leurs transitions ont été prolongées jusqu'en 2029 ou 2030.", "None of the three leaders was elected; their transitions have been extended to 2029 or 2030."),
        "list": [
            {"k": ("Sommet de Ouagadougou, décembre 2026", "Ouagadougou summit, December 2026"), "h": ("Abdourahamane Tiani président", "Abdourahamane Tiani president"),
             "p": ("Le Collège désigne le dirigeant nigérien pour un an.", "The College appoints the Nigerien leader for one year."),
             "src": [("Afrik.com", "https://www.afrik.com/aes-tiani-prend-la-presidence-un-cadre-officiel-de-negociations-avec-la-cedeao-adopte")]},
            {"k": ("Session de Bamako, décembre 2025", "Bamako session, December 2025"), "h": ("Ibrahim Traoré président", "Ibrahim Traoré president"),
             "p": ("Le Collège désigne le dirigeant burkinabè pour un an.", "The College appoints the Burkinabè leader for one year."),
             "src": [("APA News", "https://fr.apanews.net/diplomacy/a-bamako-les-chefs-detat-de-laes-resserrent-les-rangs/")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le djihadisme", "Jihadism"), ("Le JNIM et l'État islamique gagnent du terrain ; blocus du carburant au Mali en 2025.", "JNIM and Islamic State are gaining ground; fuel blockade in Mali in 2025.")),
            (("Les libertés", "Freedoms"), ("Partis dissous, médias suspendus, élections repoussées.", "Parties dissolved, media suspended, elections postponed.")),
            (("La Russie", "Russia"), ("Les instructeurs russes, dont l'Africa Corps, ont remplacé les forces françaises.", "Russian instructors, including the Africa Corps, have replaced French forces.")),
            (("Les voisins", "Neighbours"), ("Relations à reconstruire avec la Cédéao et les pays côtiers pour le commerce et l'accès à la mer.", "Relations to rebuild with ECOWAS and coastal countries for trade and sea access.")),
        ],
        "src": [("ISS", "https://issafrica.org/iss-today/will-the-aes-unified-force-succeed-where-the-g5-sahel-failed")],
    },
    "history": [
        ("2020", ("Premier coup d'État au Mali.", "First coup in Mali.")),
        ("2022", ("Deux coups d'État au Burkina Faso ; départ des forces françaises du Mali.", "Two coups in Burkina Faso; French forces leave Mali.")),
        ("2023", ("Coup d'État au Niger ; charte du Liptako-Gourma le 16 septembre.", "Coup in Niger; Liptako-Gourma Charter on 16 September.")),
        ("2024", ("Annonce du retrait de la Cédéao ; traité confédéral de Niamey.", "Withdrawal from ECOWAS announced; confederal treaty of Niamey.")),
        ("2025", ("Retrait effectif de la Cédéao ; lancement de la force unifiée.", "Formal exit from ECOWAS; unified force launched.")),
    ],
    "lexicon": [
        (("Liptako-Gourma", "Liptako-Gourma"), ("Zone des trois frontières entre Mali, Burkina Faso et Niger.", "Tri-border area between Mali, Burkina Faso and Niger.")),
        (("JNIM", "JNIM"), ("Groupe de soutien à l'islam et aux musulmans, lié à Al-Qaïda.", "Group for the Support of Islam and Muslims, linked to al-Qaeda.")),
    ],
    "sources": [
        (("ISS Africa", "ISS Africa"), "https://issafrica.org/"),
        (("APA News", "APA News"), "https://fr.apanews.net/"),
        (("Wikipédia : Alliance des États du Sahel", "Wikipedia: Alliance of Sahel States"), "https://en.wikipedia.org/wiki/Alliance_of_Sahel_States"),
    ],
}
