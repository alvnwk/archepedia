"""Archè · Singapour. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_bn import SEA

D12 = ("12 décembre 2026", "12 December 2026")

SG = {
    "name": ("Singapour", "Singapore"),
    "date": D12,
    "region": SEA,
    "desc": ("La vie politique singapourienne en clair : le Premier ministre Lawrence Wong, le Parti d'action populaire au pouvoir depuis 1959, le Parti des travailleurs dans l'opposition, le remaniement de 2026 et les enjeux. Archè, une création Nova Civic.",
             "Singaporean politics explained: Prime Minister Lawrence Wong, the People's Action Party in power since 1959, the Workers' Party in opposition, the 2026 reshuffle and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ef3340", "#ffffff", "#ef3340"],
    "lead": ("Singapour est une cité-État et une république parlementaire, gouvernée sans interruption par le Parti d'action populaire (PAP) depuis 1959. Lawrence Wong a succédé à Lee Hsien Loong comme Premier ministre en mai 2024, puis a mené le PAP à une large victoire aux élections du 3 mai 2025 (87 sièges sur 97). En juillet 2026, il a remanié son gouvernement après deux démissions et promu une nouvelle génération de ministres.",
             "Singapore is a city-state and a parliamentary republic, governed without interruption by the People's Action Party (PAP) since 1959. Lawrence Wong succeeded Lee Hsien Loong as prime minister in May 2024, then led the PAP to a large win in the election of 3 May 2025 (87 of 97 seats). In July 2026, he reshuffled his cabinet after two resignations and promoted a new generation of ministers."),
    "facts": [
        (("Régime", "System"), ("République parlementaire", "Parliamentary republic"), ("Constitution de 1965", "1965 constitution")),
        (("Premier ministre", "Prime Minister"), ("Lawrence Wong (PAP)", "Lawrence Wong (PAP)"), ("Depuis le 15 mai 2024", "Since 15 May 2024")),
        (("Président", "President"), ("Tharman Shanmugaratnam", "Tharman Shanmugaratnam"), ("Élu au suffrage direct en 2023", "Directly elected in 2023")),
        (("Parlement", "Parliament"), ("97 députés élus", "97 elected MPs"), ("PAP 87, Parti des travailleurs 10", "PAP 87, Workers' Party 10")),
        (("Parti au pouvoir", "Ruling party"), ("PAP, depuis 1959", "PAP, since 1959"), ("65,6 % des voix en 2025", "65.6% of the vote in 2025")),
        (("Prochaines élections", "Next election"), ("Au plus tard en 2030", "By 2030"), ("Date fixée par le Premier ministre", "Date set by the prime minister")),
        (("Population", "Population"), ("Environ 6 millions d'habitants", "About 6 million people"), ("Dont près de 30 % d'étrangers", "Nearly 30% of them foreign nationals")),
        (("Économie", "Economy"), ("Finance, commerce, port", "Finance, trade, port"), ("L'un des PIB par habitant les plus élevés au monde", "One of the world's highest GDPs per head")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Au plus tard 2030", "By 2030"), "h": ("Élections législatives", "General election"), "p": ("Le Parlement est élu pour cinq ans au plus ; le Premier ministre choisit la date.", "Parliament is elected for at most five years; the prime minister picks the date.")},
            {"d": ("2029", "2029"), "h": ("Élection présidentielle", "Presidential election"), "p": ("Le mandat de Tharman Shanmugaratnam, élu en 2023, dure six ans.", "Tharman Shanmugaratnam's term, won in 2023, lasts six years.")},
        ],
        "next_src": [("Département des élections", "https://www.eld.gov.sg/")],
        "news": [
            {"d": ("1er octobre 2026", "1 October 2026"), "h": ("Nouveau ministère de l'Énergie, du Commerce et de l'Industrie", "New Ministry of Energy, Trade and Industry"), "p": ("Codirigé par Gan Kim Yong (commerce) et Tan See Leng (énergie et industrie).", "Co-led by Gan Kim Yong (trade) and Tan See Leng (energy and industry).")},
            {"d": ("22 juillet 2026", "22 July 2026"), "h": ("Remaniement", "Cabinet reshuffle"), "p": ("Après les démissions inattendues de Koh Poh Koon et Faishal Ibrahim, David Neo et Jeffrey Siow deviennent ministres de plein exercice ; K. Shanmugam devient ministre d'État senior.", "After the unexpected resignations of Koh Poh Koon and Faishal Ibrahim, David Neo and Jeffrey Siow become full ministers; K. Shanmugam becomes senior minister."), "hot": True},
            {"d": ("3 mai 2025", "3 May 2025"), "h": ("Victoire du PAP", "PAP victory"), "p": ("Le PAP obtient 65,6 % des voix et 87 sièges ; le Parti des travailleurs garde 10 sièges.", "The PAP wins 65.6% of the vote and 87 seats; the Workers' Party keeps 10 seats.")},
        ],
        "src": [("Bloomberg, remaniement", "https://www.bloomberg.com/news/articles/2026-07-22/singapore-s-wong-elevates-younger-ministers-in-cabinet-reshuffle"), ("AsiaOne", "https://www.asiaone.com/singapore/singapore-cabinet-reshuffle-lawrence-wong-jeffrey-siow-david-neo")],
    },
    "regime": {
        "intro": ("Un régime parlementaire de type britannique, dominé par un parti depuis l'indépendance.", "A British-style parliamentary system, dominated by one party since independence."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu au suffrage direct pour six ans, il garde les réserves financières de l'État et certaines nominations.", "Directly elected for six years, he guards the state's financial reserves and certain appointments.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Chef du parti majoritaire, il dirige le cabinet.", "The leader of the majority party, he runs the cabinet.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Une chambre", "One chamber"), "p": ("97 députés élus, surtout dans des circonscriptions de groupe (GRC) où une liste gagne tous les sièges, plus des membres non élus.", "97 elected MPs, mostly in group constituencies (GRCs) where one slate wins all the seats, plus non-elected members.")},
        ],
        "callout": ("Les circonscriptions de groupe doivent compter au moins un candidat d'une minorité (malaise, indienne ou autre) ; leur découpage, revu avant chaque scrutin, est critiqué par l'opposition.", "Group constituencies must include at least one minority candidate (Malay, Indian or other); their boundaries, redrawn before each election, are criticised by the opposition."),
        "src": [("Parlement de Singapour", "https://www.parliament.gov.sg/"), ("Département des élections", "https://www.eld.gov.sg/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Lawrence Wong", "photo": "Lawrence Wong",
             "text": ("Économiste, ancien ministre des Finances, il est le quatrième Premier ministre et le premier qui n'est ni un Lee ni Goh Chok Tong.", "An economist and former finance minister, he is the fourth prime minister and the first who is neither a Lee nor Goh Chok Tong."),
             "facts": [(("En fonction depuis", "In office since"), ("15 mai 2024", "15 May 2024"))]},
            {"role": ("Président de la République", "President"), "name": "Tharman Shanmugaratnam", "photo": "Tharman Shanmugaratnam",
             "text": ("Ancien vice-Premier ministre, élu en 2023 avec 70,4 % des voix.", "A former deputy prime minister, elected in 2023 with 70.4% of the vote."),
             "facts": [(("En fonction depuis", "In office since"), ("14 septembre 2023", "14 September 2023"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Gan Kim Yong", ("Vice-Premier ministre, Commerce", "Deputy Prime Minister, Trade"), "PAP"),
            ("K. Shanmugam", ("Ministre d'État senior", "Senior Minister"), "PAP"),
            ("Pritam Singh", ("Chef de l'opposition", "Leader of the Opposition"), ("Parti des travailleurs", "Workers' Party")),
        ],
        "table": {"h": ("Les Premiers ministres", "Prime ministers"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Lee Kuan Yew", "1959 - 1990"], ["Goh Chok Tong", "1990 - 2004"], ["Lee Hsien Loong", "2004 - 2024"], ["Lawrence Wong", ("depuis 2024", "since 2024")]]},
        "src": [("Cabinet de Singapour", "https://www.pmo.gov.sg/The-Cabinet"), ("The Edge, remaniement", "https://theedgemalaysia.com/node/811683")],
    },
    "parties": {
        "intro": ("Un parti dominant et une opposition qui progresse lentement.", "One dominant party and a slowly growing opposition."),
        "list": [
            (("Parti d'action populaire", "People's Action Party"), "PAP", ("Au pouvoir, centre droit", "In power, centre-right"), ("Au pouvoir depuis 1959, fondé par Lee Kuan Yew.", "In power since 1959, founded by Lee Kuan Yew.")),
            (("Parti des travailleurs", "Workers' Party"), "WP", ("Opposition, centre gauche", "Opposition, centre-left"), ("Seul parti d'opposition élu, dirigé par Pritam Singh.", "The only elected opposition party, led by Pritam Singh.")),
            (("Parti du progrès de Singapour", "Progress Singapore Party"), "PSP", ("Opposition", "Opposition"), ("Fondé en 2019 par un ancien député du PAP ; sans élu depuis 2025.", "Founded in 2019 by a former PAP MP; without elected members since 2025.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Singaporean_general_election")],
    },
    "elections": {
        "intro": ("Les dernières élections législatives.", "The last general election."),
        "list": [
            {"k": ("Législatives, 3 mai 2025", "General election, 3 May 2025"), "h": ("Large victoire du PAP", "Large PAP victory"),
             "p": ("Le premier scrutin mené par Lawrence Wong.", "The first election led by Lawrence Wong."),
             "stack": [("PAP", 87, "#d9232e"), (("Parti des travailleurs", "Workers' Party"), 10, "#1f5fa8")],
             "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("Département des élections", "https://www.eld.gov.sg/")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Parlement', 'Parliament'), 'meta': ('Élu le 3 mai 2025', 'Elected on 3 May 2025'), 'rows': 6, 'groups': [['WP', ('Parti des travailleurs', "Workers' Party"), 12, '#3a5fcd'], ['NMP', ('Députés nommés, sans parti', 'Nominated MPs, non-partisan'), 9, '#a7a9ac'], ['PAP', ("Parti d'action populaire", "People's Action Party"), 86, '#d7191c'], ['Vac.', ('Siège vacant', 'Vacant seat'), 1, '#d5d0c6']], 'note': ("Le Parti des travailleurs compte 10 élus et 2 députés « hors circonscription » (NCMP) attribués aux meilleurs perdants de l'opposition.", "The Workers' Party has 10 elected MPs and 2 Non-Constituency MPs (NCMPs) given to the best-placed opposition losers."), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Parliament_of_Singapore')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le coût de la vie", "The cost of living"), ("Logement, transports et santé pèsent sur les ménages.", "Housing, transport and healthcare weigh on households.")),
            (("Le commerce mondial", "Global trade"), ("Économie très ouverte, exposée aux droits de douane américains.", "A very open economy, exposed to US tariffs.")),
            (("Le renouvellement", "Renewal"), ("Préparer une nouvelle génération de dirigeants au sein du PAP.", "Preparing a new generation of leaders within the PAP.")),
            (("Les libertés", "Freedoms"), ("Lois strictes sur les manifestations, la presse et les « fausses informations ».", "Strict laws on protests, the press and \"falsehoods\".")),
            (("Le vieillissement", "Ageing"), ("Natalité parmi les plus basses du monde.", "One of the lowest birth rates in the world.")),
        ],
        "src": [("Straits Times", "https://www.straitstimes.com/singapore/politics")],
    },
    "history": [
        ("1819", ("Comptoir britannique fondé par Stamford Raffles.", "British trading post founded by Stamford Raffles.")),
        ("1959", ("Autonomie interne ; Lee Kuan Yew Premier ministre.", "Self-government; Lee Kuan Yew prime minister.")),
        ("1963", ("Entrée dans la Malaisie.", "Joins Malaysia.")),
        ("1965", ("Expulsion de la Malaisie et indépendance.", "Expelled from Malaysia, independence.")),
        ("1991", ("Présidence élue au suffrage direct.", "Directly elected presidency created.")),
        ("2024", ("Lawrence Wong Premier ministre.", "Lawrence Wong prime minister.")),
    ],
    "lexicon": [
        (("GRC", "GRC"), ("Circonscription de groupe : une liste de 3 à 5 candidats emporte tous les sièges.", "Group Representation Constituency: a slate of 3 to 5 candidates wins every seat.")),
        (("NCMP", "NCMP"), ("Député non élu de circonscription, siège accordé aux meilleurs perdants de l'opposition.", "Non-Constituency MP, a seat given to the best-placed losing opposition candidates.")),
        (("HDB", "HDB"), ("Logements publics, où vit près de 80 % de la population.", "Public housing, home to nearly 80% of the population.")),
    ],
    "sources": [
        (("Département des élections", "Elections Department"), "https://www.eld.gov.sg/"),
        (("Cabinet de Singapour", "Cabinet of Singapore"), "https://www.pmo.gov.sg/The-Cabinet"),
        (("Bloomberg, remaniement 2026", "Bloomberg, 2026 reshuffle"), "https://www.bloomberg.com/news/articles/2026-07-22/singapore-s-wong-elevates-younger-ministers-in-cabinet-reshuffle"),
    ],
}
