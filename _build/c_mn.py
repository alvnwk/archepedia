"""Archè · Mongolie. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_cn import ASIA

D12 = ("12 décembre 2026", "12 December 2026")

MN = {
    "name": ("Mongolie", "Mongolia"),
    "date": D12,
    "region": ASIA,
    "desc": ("La vie politique mongole en clair : la démission du président Khürelsükh, l'intérim de Sandag Byambatsogt, le Premier ministre Nyam-Osor Uchral, le Grand Khoural d'État, la présidentielle de 2027 et les enjeux. Archè, une création Stoicism.",
             "Mongolian politics explained: President Khürelsükh's resignation, Sandag Byambatsogt's interim, Prime Minister Nyam-Osor Uchral, the State Great Khural, the 2027 presidential election and the issues. Archè, a Stoicism creation."),
    "flag": ["#c4272f", "#015197", "#c4272f"],
    "lead": ("La Mongolie est une démocratie parlementaire née de la fin du régime communiste en 1990, coincée entre la Russie et la Chine. Le président Ukhnaagiin Khürelsükh a démissionné en novembre 2026 après des accusations de corruption qu'il conteste ; le Grand Khoural d'État a accepté sa démission le 19 novembre. Son président, Sandag Byambatsogt, assure l'intérim jusqu'à la présidentielle anticipée du 25 février 2027. Le gouvernement est dirigé depuis mars 2026 par Nyam-Osor Uchral, troisième Premier ministre en moins d'un an, sur fond de divisions au sein du Parti du peuple mongol.",
             "Mongolia is a parliamentary democracy born from the end of communist rule in 1990, wedged between Russia and China. President Ukhnaagiin Khürelsükh resigned in November 2026 over corruption allegations he denies; the State Great Khural accepted his resignation on 19 November. Its speaker, Sandag Byambatsogt, is acting president until the early presidential election on 25 February 2027. The government has been led since March 2026 by Nyam-Osor Uchral, the third prime minister in under a year, amid divisions within the Mongolian People's Party."),
    "facts": [
        (("Régime", "System"), ("République parlementaire", "Parliamentary republic"), ("Constitution de 1992, révisée en 2019 et 2023", "1992 constitution, revised in 2019 and 2023")),
        (("Président par intérim", "Acting President"), ("Sandag Byambatsogt (PPM)", "Sandag Byambatsogt (MPP)"), ("Président du Grand Khoural, intérim depuis le 19 novembre 2026", "Speaker of the Great Khural, acting since 19 November 2026")),
        (("Premier ministre", "Prime Minister"), ("Nyam-Osor Uchral (PPM)", "Nyam-Osor Uchral (MPP)"), ("Depuis le 30 mars 2026", "Since 30 March 2026")),
        (("Parlement", "Parliament"), ("Grand Khoural d'État (126)", "State Great Khural (126)"), ("PPM majoritaire (68 sièges en 2024)", "MPP majority (68 seats in 2024)")),
        (("Prochaines élections", "Next election"), ("Début 2027", "Early 2027"), ("Présidentielle anticipée", "Early presidential election")),
        (("Capitale", "Capital"), ("Oulan-Bator", "Ulaanbaatar"), ("Près de la moitié des 3,5 millions d'habitants", "Nearly half of the 3.5 million people")),
        (("Économie", "Economy"), ("Charbon, cuivre, élevage", "Coal, copper, herding"), ("Mine d'Oyu Tolgoi", "Oyu Tolgoi mine")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("25 février 2027", "25 February 2027"), "h": ("Présidentielle anticipée", "Early presidential election"), "p": ("Les partis désignent leurs candidats du 16 au 18 janvier ; un second tour éventuel aurait lieu au plus tard le 11 mars. Le président est élu pour un mandat unique de six ans.", "Parties nominate their candidates from 16 to 18 January; any runoff would be held by 11 March. The president serves a single six-year term."), "hot": True},
            {"d": ("Juin 2028", "June 2028"), "h": ("Élections législatives", "Parliamentary election"), "p": ("Renouvellement des 126 sièges du Grand Khoural.", "All 126 seats of the Great Khural up for election.")},
        ],
        "next_src": [("Commission électorale générale", "https://www.gec.gov.mn/"), ("Wikipédia, présidentielle de 2027", "https://en.wikipedia.org/wiki/2027_Mongolian_presidential_election")],
        "news": [
            {"d": ("19 novembre 2026", "19 November 2026"), "h": ("Démission du président acceptée", "President's resignation accepted"), "p": ("96 des 104 députés présents approuvent le départ de Khürelsükh, qui avait annoncé sa démission le 17 novembre après des accusations de corruption.", "96 of the 104 MPs present approve the departure of Khürelsükh, who had announced his resignation on 17 November after corruption allegations."), "hot": True},
            {"d": ("30 mars 2026", "30 March 2026"), "h": ("Uchral Premier ministre", "Uchral becomes Prime Minister"), "p": ("Élu par 88 voix contre 19 après la démission de Gombojav Zandanshatar ; Sandag Byambatsogt le remplace à la présidence du Khoural.", "Elected 88 to 19 after Gombojav Zandanshatar resigned; Sandag Byambatsogt replaces him as speaker.")},
        ],
        "src": [("ABC News (AP)", "https://abcnews.com/International/wireStory/mongolias-lawmakers-accept-presidents-resignation-corruption-accusations-138282020"), ("The Diplomat", "https://thediplomat.com/2026/11/mongolias-president-steps-down-amid-corruption-allegations/"), ("WTOP (AP)", "https://wtop.com/world/2026/03/mongolia-names-new-prime-minister-in-bid-to-end-legislative-deadlock/")],
    },
    "regime": {
        "intro": ("Un régime parlementaire avec un président élu au suffrage direct.", "A parliamentary system with a directly elected president."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu au suffrage universel pour un mandat unique de six ans depuis la révision de 2019 ; il peut opposer son veto aux lois.", "Elected by universal suffrage for a single six-year term since the 2019 revision; he can veto laws.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Élu par le Grand Khoural, devant lequel il est responsable.", "Elected by the Great Khural, to which he is accountable.")},
            {"k": ("Le Grand Khoural d'État", "The State Great Khural"), "h": ("Parlement à une chambre", "Single-chamber parliament"), "p": ("126 députés élus pour quatre ans, en partie à la proportionnelle depuis 2024.", "126 members elected for four years, partly by proportional representation since 2024.")},
        ],
        "callout": ("En cas de vacance, le président du Grand Khoural exerce la fonction présidentielle jusqu'à l'entrée en fonction du nouvel élu.", "If the office falls vacant, the Speaker of the Great Khural acts as president until the newly elected president takes office."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Mongolia_2019"), ("Grand Khoural d'État", "https://www.parliament.mn/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président par intérim", "Acting President"), "name": "Sandag Byambatsogt", "photo": "Sandag Byambatsogt",
             "text": ("Député du Parti du peuple mongol, élu président du Grand Khoural en 2026.", "A Mongolian People's Party MP, elected speaker of the Great Khural in 2026."),
             "facts": [(("Intérim depuis", "Acting since"), ("19 novembre 2026", "19 November 2026"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Nyam-Osor Uchral", "photo": "Nyam-Osor Uchral",
             "text": ("Ancien président du Grand Khoural, il dirige une coalition après la démission de Gombojav Zandanshatar.", "A former speaker of the Great Khural, he leads a coalition after Gombojav Zandanshatar's resignation."),
             "facts": [(("En fonction depuis", "In office since"), ("30 mars 2026", "30 March 2026"))]},
            {"role": ("Président démissionnaire", "Resigned president"), "name": "Ukhnaagiin Khürelsükh", "photo": "Ukhnaagiin Khürelsükh",
             "text": ("Ancien Premier ministre, élu président en 2021 ; il conteste les accusations portées contre lui.", "A former prime minister, elected president in 2021; he denies the allegations against him."),
             "facts": [(("Président de", "President from"), ("Juin 2021 à novembre 2026", "June 2021 to November 2026"))]},
        ],
        "src": [("Gouvernement de Mongolie", "https://cabinet.gov.mn/en/"), ("Wikipédia, Nyam-Osoryn Uchral", "https://en.wikipedia.org/wiki/Nyam-Osoryn_Uchral")],
    },
    "parties": {
        "intro": ("Deux grands partis et de nouvelles forces.", "Two big parties and newer forces."),
        "list": [
            (("Parti du peuple mongol", "Mongolian People's Party"), "PPM", ("Au pouvoir, centre gauche", "In power, centre-left"), ("Ancien parti communiste, majoritaire au Grand Khoural.", "The former communist party, with a majority in the Great Khural.")),
            (("Parti démocrate", "Democratic Party"), "PD", ("Centre droit", "Centre-right"), ("Deuxième force du Parlement.", "The second force in parliament.")),
            (("Parti HUN", "HUN Party"), "HUN", ("Centre", "Centre"), ("Parti réformateur entré en force en 2024.", "A reformist party that made gains in 2024.")),
            (("Coalition nationale", "National Coalition"), "", ("Divers", "Mixed"), ("Petite alliance représentée depuis 2024.", "A small alliance represented since 2024.")),
            (("Volonté civique - Verts", "Civil Will-Green Party"), "", ("Centre gauche", "Centre-left"), ("Petit parti écologiste et libéral.", "A small green and liberal party.")),
        ],
        "src": [("Commission électorale générale", "https://www.gec.gov.mn/")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Législatives, 28 juin 2024", "Parliamentary, 28 June 2024"), "h": ("Le PPM garde la majorité", "The MPP keeps its majority"),
             "p": ("Sièges sur 126.", "Seats out of 126."),
             "bars": [("PPM", 68), ("Parti démocrate", 42), ("HUN", 8), ("Coalition nationale", 4), ("Volonté civique - Verts", 4)],
             "aria": ("Sièges au Grand Khoural en 2024", "Seats in the Great Khural in 2024"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Mongolian_parliamentary_election")]},
            {"k": ("Présidentielle, 9 juin 2021", "Presidential, 9 June 2021"), "h": ("Khürelsükh élu", "Khürelsükh elected"),
             "p": ("Il obtient plus des deux tiers des voix.", "He won more than two-thirds of the vote."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2021_Mongolian_presidential_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ("Grand Khoural d'État", 'State Great Khural'), 'meta': ('Élu le 28 juin 2024', 'Elected on 28 June 2024'), 'rows': 6, 'groups': [['MPP', ('Parti du peuple mongol', "Mongolian People's Party"), 68, '#d71920'], ['CWG', ('Volonté civile–Verts', 'Civil Will–Green Party'), 4, '#3aaa35'], ['HUN', ('Parti HUN', 'HUN Party'), 8, '#f39200'], ['NC', ('Coalition nationale', 'National Coalition'), 4, '#7b4ea3'], ['DP', ('Parti démocrate', 'Democratic Party'), 42, '#1d4f9c']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2024_Mongolian_parliamentary_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La corruption", "Corruption"), ("Plusieurs affaires liées au charbon et aux grands projets ont fait tomber des dirigeants depuis 2022.", "Several cases linked to coal and major projects have brought down leaders since 2022.")),
            (("L'instabilité", "Instability"), ("Trois Premiers ministres en moins d'un an et un président démissionnaire.", "Three prime ministers in under a year and a resigning president.")),
            (("La dépendance économique", "Economic dependence"), ("L'essentiel des exportations part vers la Chine.", "Most exports go to China.")),
            (("La pollution", "Pollution"), ("Pollution de l'air hivernale à Oulan-Bator, parmi les plus fortes du monde.", "Winter air pollution in Ulaanbaatar, among the worst in the world.")),
            (("Le climat", "Climate"), ("Les hivers extrêmes (« dzud ») déciment le bétail des éleveurs nomades.", "Extreme winters (\"dzud\") kill the herds of nomadic herders.")),
        ],
        "src": [("The Diplomat", "https://thediplomat.com/2026/11/mongolias-president-steps-down-amid-corruption-allegations/"), ("Irish Times", "https://www.irishtimes.com/world/2026/03/31/can-mongolias-third-prime-minister-in-under-a-year-stay-in-the-job/")],
    },
    "history": [
        ("1206", ("Gengis Khan unifie les tribus mongoles.", "Genghis Khan unites the Mongol tribes.")),
        ("1911", ("Indépendance vis-à-vis de la dynastie Qing.", "Independence from the Qing dynasty.")),
        ("1924", ("République populaire, alliée de l'URSS.", "People's Republic, allied with the USSR.")),
        ("1990", ("Révolution démocratique pacifique.", "Peaceful democratic revolution.")),
        ("1992", ("Nouvelle Constitution démocratique.", "New democratic constitution.")),
        ("2019", ("Mandat présidentiel unique de six ans.", "A single six-year presidential term.")),
        ("2026", ("Démission du président Khürelsükh.", "President Khürelsükh resigns.")),
    ],
    "lexicon": [
        (("Grand Khoural d'État", "State Great Khural"), ("Le Parlement mongol.", "The Mongolian parliament.")),
        (("Dzud", "Dzud"), ("Hiver catastrophique pour le bétail.", "A catastrophic winter for livestock.")),
        (("Troisième voisin", "Third neighbour"), ("Politique de liens avec des pays autres que la Russie et la Chine.", "The policy of ties with countries other than Russia and China.")),
    ],
    "sources": [
        (("Grand Khoural d'État", "State Great Khural"), "https://www.parliament.mn/"),
        (("Gouvernement de Mongolie", "Government of Mongolia"), "https://cabinet.gov.mn/en/"),
        (("Montsame, agence de presse", "Montsame news agency"), "https://montsame.mn/en/"),
    ],
}
