"""Archè · Paraguay. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D12 = ("12 décembre 2026", "12 December 2026")

PY = {
    "name": ("Paraguay", "Paraguay"),
    "date": D12,
    "region": LATAM,
    "desc": ("La vie politique paraguayenne en clair : la destitution de Santiago Peña après la faillite de la banque Ueno, le président Pedro Alliana, le Parti colorado, le Congrès et les enjeux. Archè, une création Stoicism.",
             "Paraguayan politics explained: Santiago Peña's removal after the Ueno bank collapse, President Pedro Alliana, the Colorado Party, Congress and the issues. Archè, a Stoicism creation."),
    "flag": ["#d52b1e", "#ffffff", "#0038a8"],
    "lead": ("Le Paraguay est une république présidentielle dominée depuis des décennies par le Parti colorado. Le 6 novembre 2026, le Sénat a destitué à l'unanimité des présents le président Santiago Peña, jugé coupable de « mauvaise exécution de ses fonctions » après la faillite de la banque Ueno ; il a été placé en résidence surveillée. Le vice-président Pedro Alliana, lui aussi colorado, lui a succédé et doit gouverner jusqu'au 15 août 2028.",
             "Paraguay is a presidential republic dominated for decades by the Colorado Party. On 6 November 2026, the Senate unanimously (of those present) removed President Santiago Peña, found guilty of \"poor performance of his duties\" after the collapse of Ueno bank; he was placed under house arrest. Vice President Pedro Alliana, also a Colorado, succeeded him and is due to govern until 15 August 2028."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1992", "1992 constitution")),
        (("Président", "President"), ("Pedro Alliana (Parti colorado)", "Pedro Alliana (Colorado Party)"), ("Depuis le 6 novembre 2026", "Since 6 November 2026")),
        (("Président destitué", "Removed president"), ("Santiago Peña", "Santiago Peña"), ("Destitué par le Sénat le 6 novembre 2026", "Removed by the Senate on 6 November 2026")),
        (("Sénat", "Senate"), ("45 sièges", "45 seats"), ("Majorité colorado", "Colorado majority")),
        (("Chambre des députés", "Chamber of Deputies"), ("80 sièges", "80 seats"), ("Majorité colorado", "Colorado majority")),
        (("Prochaines élections", "Next election"), ("Avril 2028", "April 2028"), ("Élections générales", "General election")),
        (("Capitale", "Capital"), ("Asunción", "Asunción"), ("Environ 6,9 millions d'habitants dans le pays", "About 6.9 million people in the country")),
        (("Économie", "Economy"), ("Soja, viande, hydroélectricité", "Soy, beef, hydropower"), ("Barrages d'Itaipú (avec le Brésil) et de Yacyretá (avec l'Argentine)", "Itaipú (with Brazil) and Yacyretá (with Argentina) dams")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Avril 2028", "April 2028"), "h": ("Élections générales", "General election"), "p": ("Président, vice-président, Congrès et gouverneurs ; le président n'est pas rééligible.", "President, vice-president, Congress and governors; the president cannot be re-elected.")},
            {"d": ("15 août 2028", "15 August 2028"), "h": ("Fin du mandat", "End of term"), "p": ("Passation de pouvoir au président élu.", "Handover to the president-elect.")},
        ],
        "next_src": [("Tribunal supérieur de justice électorale", "https://www.tsje.gov.py/")],
        "news": [
            {"d": ("23 décembre 2026", "23 December 2026"), "h": ("« Catastrophe climatique » déclarée", "“Climate catastrophe” declared"), "p": ("Le gouvernement réagit aux intempéries et à la crue du fleuve Paraguay.", "The government responds to storms and the flooding of the Paraguay river."), "hot": True},
            {"d": ("8 décembre 2026", "8 December 2026"), "h": ("Alliana demande pardon", "Alliana apologises"), "p": ("Le nouveau président demande pardon aux clients de la banque Ueno et promet une solution.", "The new president apologises to Ueno bank's customers and promises a solution."), "hot": True},
            {"d": ("6 novembre 2026", "6 November 2026"), "h": ("Peña destitué", "Peña removed"), "p": ("Après la mise en accusation votée par les députés, le Sénat destitue Santiago Peña par 44 voix. Sa démission, présentée pour éviter le procès, n'a pas été retenue. Le procureur général ouvre trois procédures pénales.", "After impeachment by the deputies, the Senate removes Santiago Peña with 44 votes. His resignation, offered to avoid the trial, was not accepted. The attorney general opens three criminal cases.")},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Faillite de la banque Ueno", "Ueno bank collapse"), "p": ("La chute de la banque, liée à des proches du pouvoir selon l'accusation, déclenche la crise politique.", "The bank's collapse, linked to people close to the government according to the prosecution, triggers the political crisis.")},
        ],
        "src": [("ABC Color, 23 décembre 2026", "https://www.abc.com.py/politica/2026/12/23/gobierno-declara-catastrofe-climatica-por-temporal-y-crecida-del-rio-paraguay/"), ("CNN en español", "https://cnnespanol.cnn.com/2026/11/06/latinoamerica/live-news/ultima-hora-juicio-politico-santiago-pena-paraguay-banco-ueno-orix"), ("Elonce", "https://www.elonce.com/politica/el-senado-de-paraguay-destituyo-por-unanimidad-a-santiago-pena-asumira-pedro-alliana.htm"), ("Cooperativa", "https://cooperativa.cl/noticias/mundo/paraguay/politica/ueno-bank-presidente-de-paraguay-pidio-perdon-y-prometio-dar-solucion/2026-12-08/182152.html")],
    },
    "regime": {
        "intro": ("Un régime présidentiel où le Congrès peut destituer le président.", "A presidential system in which Congress can remove the president."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour cinq ans à un seul tour, à la majorité relative ; il ne peut jamais être réélu.", "Elected for five years in a single round by plurality; he can never be re-elected.")},
            {"k": ("Le vice-président", "The Vice President"), "h": ("Successeur désigné", "Designated successor"), "p": ("Élu sur le même ticket, il termine le mandat en cas de vacance.", "Elected on the same ticket, he completes the term if the office falls vacant.")},
            {"k": ("Le Congrès", "Congress"), "h": ("Deux chambres", "Two chambers"), "p": ("Sénat de 45 membres élus sur une liste nationale et Chambre de 80 députés élus par département.", "A 45-member Senate elected on a national list and an 80-member Chamber elected by department.")},
            {"k": ("Le procès politique", "Impeachment"), "h": ("Article 225", "Article 225"), "p": ("Les députés accusent à la majorité des deux tiers, le Sénat juge à la même majorité. La procédure avait déjà servi contre Fernando Lugo en 2012.", "Deputies impeach by a two-thirds majority and the Senate tries by the same majority. The procedure was used against Fernando Lugo in 2012.")},
        ],
        "callout": ("Le Paraguay est l'un des rares pays à reconnaître Taïwan plutôt que la République populaire de Chine.", "Paraguay is one of the few countries that recognise Taiwan rather than the People's Republic of China."),
        "src": [("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/Paraguay_2011"), ("Congrès du Paraguay", "https://www.congreso.gov.py/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Pedro Alliana", "photo": "Pedro Alliana",
             "text": ("Ancien député et ancien président du Parti colorado, élu vice-président en 2023 aux côtés de Santiago Peña.", "A former deputy and former Colorado Party chairman, elected vice-president in 2023 alongside Santiago Peña."),
             "facts": [(("En fonction depuis", "In office since"), ("6 novembre 2026", "6 November 2026"))]},
            {"role": ("Ancien président (destitué)", "Former president (removed)"), "name": "Santiago Peña", "photo": "Santiago Peña",
             "text": ("Économiste, ancien ministre des Finances, président du 15 août 2023 au 6 novembre 2026 ; il est assigné à résidence.", "An economist and former finance minister, president from 15 August 2023 to 6 November 2026; he is under house arrest."),
             "facts": [(("Destitué le", "Removed on"), ("6 novembre 2026", "6 November 2026"))]},
        ],
        "table": {"h": ("Les présidents depuis la fin de la dictature", "Presidents since the end of the dictatorship"), "head": [("Nom", "Name"), ("Parti", "Party"), ("Période", "Period")],
                  "rows": [["Andrés Rodríguez", ("Colorado", "Colorado"), "1989 - 1993"], ["Juan Carlos Wasmosy", ("Colorado", "Colorado"), "1993 - 1998"], ["Raúl Cubas", ("Colorado", "Colorado"), "1998 - 1999"], ["Luis González Macchi", ("Colorado", "Colorado"), "1999 - 2003"], ["Nicanor Duarte", ("Colorado", "Colorado"), "2003 - 2008"], ["Fernando Lugo", ("Alliance patriotique", "Patriotic Alliance"), "2008 - 2012"], ["Federico Franco", ("Libéral", "Liberal"), "2012 - 2013"], ["Horacio Cartes", ("Colorado", "Colorado"), "2013 - 2018"], ["Mario Abdo Benítez", ("Colorado", "Colorado"), "2018 - 2023"], ["Santiago Peña", ("Colorado", "Colorado"), "2023 - 2026"], ["Pedro Alliana", ("Colorado", "Colorado"), ("depuis 2026", "since 2026")]]},
        "src": [("Présidence du Paraguay", "https://www.presidencia.gov.py/"), ("Wikipédia, Pedro Alliana", "https://en.wikipedia.org/wiki/Pedro_Alliana")],
    },
    "parties": {
        "intro": ("Deux partis historiques et de nouvelles forces.", "Two historic parties and newer forces."),
        "list": [
            (("Parti colorado (ANR)", "Colorado Party (ANR)"), "ANR", ("Au pouvoir, droite", "In power, right"), ("Au pouvoir presque sans interruption depuis 1947, y compris sous la dictature de Stroessner.", "In power almost continuously since 1947, including under the Stroessner dictatorship.")),
            (("Parti libéral radical authentique", "Authentic Radical Liberal Party"), "PLRA", ("Opposition, centre", "Opposition, centre"), ("Principal parti d'opposition historique.", "The main historic opposition party.")),
            (("Croisade nationale", "National Crusade"), "", ("Opposition, populiste", "Opposition, populist"), ("Parti de Paraguayo « Payo » Cubas, troisième en 2023.", "Paraguayo \"Payo\" Cubas's party, third in 2023.")),
            (("Frente Guasu", "Frente Guasu"), "", ("Opposition, gauche", "Opposition, left"), ("Coalition de gauche de l'ancien président Fernando Lugo.", "Left-wing coalition of former president Fernando Lugo.")),
        ],
        "src": [("Tribunal supérieur de justice électorale", "https://www.tsje.gov.py/")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The last presidential election."),
        "list": [
            {"k": ("Présidentielle, 30 avril 2023", "Presidential, 30 April 2023"), "h": ("Santiago Peña élu", "Santiago Peña elected"),
             "p": ("Pourcentages des voix valables, à un seul tour.", "Share of valid votes, single round."),
             "bars": [("Santiago Peña (ANR)", 42.7), ("Efraín Alegre (Concertation)", 27.5), ("Paraguayo Cubas (Croisade nationale)", 22.9)],
             "aria": ("Résultats de la présidentielle de 2023", "2023 presidential election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Paraguayan_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des députés', 'Chamber of Deputies'), 'meta': ('Élue le 30 avril 2023', 'Elected on 30 April 2023'), 'rows': 5, 'groups': [['PLRA', ('Parti libéral radical authentique', 'Authentic Radical Liberal Party'), 22, '#1e5bc6'], ['PCN', ('Croisade nationale', 'National Crusade Party'), 4, '#f39200'], ['Autres', ('Autres partis', 'Other parties'), 6, '#8d6e63'], ['ANR', ('Parti Colorado (ANR)', 'Colorado Party (ANR)'), 48, '#c8102e']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Chamber_of_Deputies_of_Paraguay')]},
        {'name': ('Sénat', 'Senate'), 'meta': ('Élu le 30 avril 2023', 'Elected on 30 April 2023'), 'rows': 4, 'groups': [['PLRA', ('Parti libéral radical authentique', 'Authentic Radical Liberal Party'), 7, '#1e5bc6'], ['PCN', ('Croisade nationale', 'National Crusade Party'), 2, '#f39200'], ['Autres', ('Autres partis', 'Other parties'), 6, '#8d6e63'], ['Ind.', ('Indépendants', 'Independents'), 6, '#a7a9ac'], ['ANR', ('Parti Colorado (ANR)', 'Colorado Party (ANR)'), 24, '#c8102e']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Senate_of_Paraguay')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'affaire Ueno", "The Ueno affair"), ("Remboursement des épargnants et procédures pénales contre l'ancien président.", "Repaying savers and criminal cases against the former president.")),
            (("La corruption et le crime organisé", "Corruption and organised crime"), ("Le pays est une route du trafic de cocaïne et de contrebande, selon l'ONU.", "The country is a route for cocaine trafficking and smuggling, according to the UN.")),
            (("Itaipú", "Itaipú"), ("Renégociation avec le Brésil du prix de l'électricité du barrage.", "Renegotiation with Brazil of the price of the dam's electricity.")),
            (("La pauvreté", "Poverty"), ("Forte inégalité entre villes et campagnes, et concentration des terres.", "Sharp gaps between cities and countryside, and concentrated land ownership.")),
        ],
        "src": [("ABC Color", "https://www.abc.com.py/"), ("ONUDC", "https://www.unodc.org/")],
    },
    "history": [
        ("1811", ("Indépendance vis-à-vis de l'Espagne.", "Independence from Spain.")),
        ("1870", ("Fin de la guerre de la Triple Alliance, qui a dévasté le pays.", "End of the War of the Triple Alliance, which devastated the country.")),
        ("1935", ("Fin de la guerre du Chaco contre la Bolivie.", "End of the Chaco War against Bolivia.")),
        ("1954", ("Début de la dictature d'Alfredo Stroessner.", "Start of Alfredo Stroessner's dictatorship.")),
        ("1989", ("Chute de Stroessner.", "Stroessner overthrown.")),
        ("2012", ("Destitution de Fernando Lugo.", "Fernando Lugo removed from office.")),
        ("2026", ("Destitution de Santiago Peña ; Pedro Alliana président.", "Santiago Peña removed; Pedro Alliana becomes president.")),
    ],
    "lexicon": [
        (("Juicio político", "Juicio político"), ("Procès politique : la procédure de destitution.", "Political trial: the impeachment procedure.")),
        (("Colorados", "Colorados"), ("Membres de l'Association nationale républicaine.", "Members of the National Republican Association.")),
        (("Guaraní", "Guaraní"), ("Langue officielle avec l'espagnol, parlée par la majorité ; c'est aussi le nom de la monnaie.", "Official language alongside Spanish, spoken by most people; also the name of the currency.")),
    ],
    "sources": [
        (("Congrès du Paraguay", "Congress of Paraguay"), "https://www.congreso.gov.py/"),
        (("Tribunal supérieur de justice électorale", "Superior Tribunal of Electoral Justice"), "https://www.tsje.gov.py/"),
        (("ABC Color", "ABC Color"), "https://www.abc.com.py/"),
        (("ContraPunto", "ContraPunto"), "https://www.contrapunto.com.sv/paraguay-destituye-a-santiago-pena-y-ordena-su-detencion-pedro-alliana-asume-la-presidencia/"),
    ],
}
