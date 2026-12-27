"""Archè · Caraïbes : République dominicaine, Jamaïque, Bahamas, Trinité-et-Tobago, Dominique, Sainte-Lucie.
Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs
from c_cu import CAR

D16 = ("16 décembre 2026", "16 December 2026")
GOV_I = ("Les principales fonctions au 16 décembre 2026.", "The main offices on 16 December 2026.")
S = secs("lexique")
WEST = ("Un système parlementaire hérité du Royaume-Uni.", "A parliamentary system inherited from the United Kingdom.")


def westminster(gg_fr, gg_en, seats, senate_fr, senate_en, extra=None):
    """Cartes du régime pour une monarchie parlementaire du Commonwealth."""
    return [
        {"k": ("Le roi", "The King"), "h": ("Chef de l'État", "Head of state"), "p": (f"Charles III, représenté par {gg_fr}, au rôle symbolique.", f"Charles III, represented by {gg_en}, in a symbolic role.")},
        {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Chef du parti majoritaire à la chambre élue ; il peut provoquer des élections anticipées.", "Leader of the majority party in the elected house; can call early elections.")},
        {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": (f"{seats} députés élus au scrutin majoritaire pour cinq ans au plus ; {senate_fr}.", f"{seats} members elected by first-past-the-post for up to five years; {senate_en}.")},
    ] + (extra or [])


DO = {
    "name": ("République dominicaine", "Dominican Republic"),
    "date": D16,
    "region": CAR,
    "desc": ("La vie politique dominicaine en clair : le président Luis Abinader, le Parti révolutionnaire moderne, la succession de 2028, les relations avec Haïti et les enjeux. Archè, une création Stoicism.",
             "Dominican politics explained: President Luis Abinader, the Modern Revolutionary Party, the 2028 succession, relations with Haiti and the issues. Archè, a Stoicism creation."),
    "flag": ["#002d62", "#ffffff", "#ce1126"],
    "lead": ("La République dominicaine, qui partage l'île d'Hispaniola avec Haïti, est une république présidentielle. Luis Abinader, du Parti révolutionnaire moderne, a été réélu dès le premier tour en mai 2024 et gouverne jusqu'en août 2028. Il a exclu un troisième mandat, ce qui ouvre la course à sa succession au sein de son parti. La politique migratoire envers les Haïtiens est l'un des grands sujets du débat.",
             "The Dominican Republic, which shares the island of Hispaniola with Haiti, is a presidential republic. Luis Abinader of the Modern Revolutionary Party was re-elected in the first round in May 2024 and governs until August 2028. He has ruled out a third term, opening the race to succeed him within his party. Migration policy towards Haitians is one of the main topics of debate."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2010, révisée en 2024", "2010 constitution, revised in 2024")),
        (("Président", "President"), ("Luis Abinader (PRM)", "Luis Abinader (PRM)"), ("Depuis le 16 août 2020 ; réélu en 2024", "Since 16 August 2020; re-elected in 2024")),
        (("Vice-présidente", "Vice-President"), ("Raquel Peña", "Raquel Peña"), ("Depuis 2020", "Since 2020")),
        (("Parlement", "Parliament"), ("Congrès : Chambre des députés et Sénat", "Congress: Chamber of Deputies and Senate"), ("PRM majoritaire dans les deux chambres", "PRM majority in both chambers")),
        (("Prochaines élections", "Next elections"), ("Mai 2028", "May 2028"), ("Présidentielle et législatives", "Presidential and parliamentary")),
        (("Capitale", "Capital"), ("Saint-Domingue", "Santo Domingo"), ("Environ 11 millions d'habitants", "About 11 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Mai 2028", "May 2028"), "h": ("Élections générales", "General election"), "p": ("Luis Abinader ne peut pas se représenter ; la réforme de 2024 verrouille la limite à deux mandats.", "Luis Abinader cannot run again; the 2024 reform locks in the two-term limit.")}],
        "next_src": [("El Día", "https://eldia.com.do/prm-en-modo-2028-comienza-la-carrera-por-la-sucesion-de-abinader/")],
        "news": [
            {"d": ("2026", "2026"), "h": ("Abinader à la tête du PRM", "Abinader leads the PRM"), "p": ("Le président prend la direction de son parti pour 2026-2028 et assure qu'il n'imposera pas son successeur.", "The president takes over his party for 2026-2028 and says he will not impose his successor."), "hot": True},
            {"d": ("Octobre 2024", "October 2024"), "h": ("Réforme constitutionnelle", "Constitutional reform"), "p": ("La limite de deux mandats présidentiels ne peut plus être modifiée sans référendum.", "The two-term presidential limit can no longer be changed without a referendum.")},
        ],
        "src": [("El Caribe", "https://www.elcaribe.com.do/?p=2022572"), ("El Día", "https://eldia.com.do/luis-abinader-asume-hoy-presidencial-del-prm/")],
    },
    "regime": {
        "intro": ("Un régime présidentiel avec deux chambres.", "A presidential system with two chambers."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour quatre ans, deux mandats consécutifs au plus ; second tour si personne ne dépasse 50 %.", "Elected for four years, at most two consecutive terms; a runoff if no one passes 50 %.")},
            {"k": ("Le Congrès", "Congress"), "h": ("Deux chambres", "Two chambers"), "p": ("Une Chambre des députés et un Sénat de 32 membres, un par province et un pour le District national.", "A Chamber of Deputies and a 32-member Senate, one per province plus one for the National District.")},
            {"k": ("La Junte centrale électorale", "The Central Electoral Board"), "h": ("Organise les scrutins", "Runs elections"), "p": ("Toutes les élections ont lieu le même jour depuis 2024.", "All elections have been held on the same day since 2024.")},
        ],
        "callout": ("Un arrêt de 2013 a privé de nationalité de nombreux Dominicains d'ascendance haïtienne ; une loi de 2014 n'a réglé qu'une partie des cas.", "A 2013 ruling stripped many Dominicans of Haitian descent of their citizenship; a 2014 law resolved only part of the cases."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Dominican_Republic_2015")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Président de la République", "President"), "name": "Luis Abinader", "photo": "Luis Abinader",
             "text": ("Économiste et chef d'entreprise, il a mis fin en 2020 à seize ans de gouvernement du Parti de la libération dominicaine.", "An economist and businessman, he ended sixteen years of Dominican Liberation Party rule in 2020."),
             "facts": [(("En fonction depuis", "In office since"), ("16 août 2020", "16 August 2020"))]},
            {"role": ("Vice-présidente", "Vice-President"), "name": "Raquel Peña", "photo": "Raquel Peña",
             "text": ("Ancienne dirigeante d'université, citée parmi les candidats possibles du PRM pour 2028.", "A former university executive, mentioned among possible PRM candidates for 2028."),
             "facts": [(("En fonction depuis", "In office since"), ("16 août 2020", "16 August 2020"))]},
        ],
        "src": [("Présidence de la République", "https://presidencia.gob.do/")],
    },
    "parties": {
        "intro": ("Trois grandes forces.", "Three main forces."),
        "list": [
            (("Parti révolutionnaire moderne", "Modern Revolutionary Party"), "PRM", ("Centre", "Centre"), ("Au pouvoir depuis 2020.", "In power since 2020.")),
            (("Force du peuple", "People's Force"), "FP", ("Centre gauche", "Centre-left"), ("Parti de l'ancien président Leonel Fernández, principale opposition.", "Former president Leonel Fernández's party, the main opposition.")),
            (("Parti de la libération dominicaine", "Dominican Liberation Party"), "PLD", ("Centre gauche", "Centre-left"), ("Au pouvoir de 2004 à 2020.", "In power from 2004 to 2020.")),
        ],
        "src": [("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Dominican_Republic_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin présidentiel.", "The last presidential vote."),
        "list": [
            {"k": ("Présidentielle, 19 mai 2024", "Presidential, 19 May 2024"), "h": ("Abinader réélu au premier tour", "Abinader re-elected in the first round"), "p": ("Résultats officiels, principaux candidats.", "Official results, main candidates."),
             "bars": [("Luis Abinader", 57.4), ("Leonel Fernández", 28.9), ("Abel Martínez", 10.4)], "aria": ("Résultats de 2024, en %", "2024 results, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Dominican_Republic_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des députés', 'Chamber of Deputies'), 'meta': ('Élue le 19 mai 2024', 'Elected on 19 May 2024'), 'rows': 7, 'groups': [['FP', ('Force du peuple', "People's Force"), 28, '#2e7d32'], ['PLD', ('Parti de la libération dominicaine', 'Dominican Liberation Party'), 13, '#8e24aa'], ['Autres', ('Autres', 'Others'), 3, '#a7a9ac'], ['Alliés', ('Alliés du PRM', 'PRM allies'), 6, '#80aee0'], ['PRM', ('Parti révolutionnaire moderne', 'Modern Revolutionary Party'), 140, '#1e5bc6']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Chamber_of_Deputies_of_the_Dominican_Republic')]},
        {'name': ('Sénat', 'Senate'), 'meta': ('Élu le 19 mai 2024', 'Elected on 19 May 2024'), 'rows': 4, 'groups': [['FP', ('Force du peuple', "People's Force"), 3, '#2e7d32'], ['Ind.', ('Indépendant', 'Independent'), 1, '#a7a9ac'], ['Alliés', ('Alliés du PRM', 'PRM allies'), 2, '#80aee0'], ['PRM', ('Parti révolutionnaire moderne', 'Modern Revolutionary Party'), 26, '#1e5bc6']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Senate_of_the_Dominican_Republic')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Haïti", "Haiti"), ("Expulsions massives de migrants haïtiens et construction d'un mur à la frontière.", "Mass deportations of Haitian migrants and construction of a border wall.")),
            (("La succession", "Succession"), ("Plusieurs ministres se positionnent pour la candidature du PRM en 2028.", "Several ministers are positioning themselves for the PRM nomination in 2028.")),
            (("L'électricité", "Electricity"), ("Coupures fréquentes et pertes du réseau public.", "Frequent outages and losses on the public grid.")),
            (("Le tourisme", "Tourism"), ("Premier pays touristique des Caraïbes, moteur de la croissance.", "The Caribbean's top tourist destination, driving growth.")),
        ],
        "src": [("El Caribe", "https://www.elcaribe.com.do/panorama/sucesion-presidencial-gran-desafio-de-luis-2/")],
    },
    "history": [
        ("1844", ("Indépendance vis-à-vis d'Haïti.", "Independence from Haiti.")),
        ("1930-1961", ("Dictature de Rafael Trujillo.", "Dictatorship of Rafael Trujillo.")),
        ("1965", ("Guerre civile et intervention américaine.", "Civil war and US intervention.")),
        ("1966-1996", ("Joaquín Balaguer domine la vie politique.", "Joaquín Balaguer dominates political life.")),
        ("2020", ("Alternance : Luis Abinader élu.", "Change of power: Luis Abinader elected.")),
    ],
    "sources": [
        (("Junte centrale électorale", "Central Electoral Board"), "https://jce.gob.do/"),
        (("Présidence de la République", "Presidency of the Republic"), "https://presidencia.gob.do/"),
    ],
}

JM = {
    "name": ("Jamaïque", "Jamaica"),
    "date": D16,
    "region": CAR,
    "desc": ("La vie politique jamaïcaine en clair : le Premier ministre Andrew Holness, le Parti travailliste jamaïcain, l'élection de 2025, la reconstruction après l'ouragan Melissa et les enjeux. Archè, une création Stoicism.",
             "Jamaican politics explained: Prime Minister Andrew Holness, the Jamaica Labour Party, the 2025 election, rebuilding after Hurricane Melissa and the issues. Archè, a Stoicism creation."),
    "flag": ["#009b3a", "#fed100", "#000000"],
    "lead": ("La Jamaïque est une monarchie parlementaire du Commonwealth. Andrew Holness, du Parti travailliste jamaïcain, a remporté en septembre 2025 un troisième mandat consécutif, inédit pour son parti, mais avec une majorité réduite face au Parti national du peuple de Mark Golding. Quelques semaines plus tard, l'ouragan Melissa, l'un des plus violents jamais enregistrés dans la région, a dévasté l'ouest de l'île. Le pays prépare depuis plusieurs années une transition vers la république.",
             "Jamaica is a Commonwealth parliamentary monarchy. Andrew Holness of the Jamaica Labour Party won a third consecutive term in September 2025, a first for his party, but with a reduced majority against Mark Golding's People's National Party. A few weeks later Hurricane Melissa, one of the most powerful ever recorded in the region, devastated the west of the island. The country has been preparing a transition to a republic for several years."),
    "facts": [
        (("Régime", "System"), ("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1962", "1962 constitution")),
        (("Chef de l'État", "Head of state"), ("Le roi Charles III", "King Charles III"), ("Représenté par le gouverneur général Patrick Allen", "Represented by Governor-General Patrick Allen")),
        (("Premier ministre", "Prime Minister"), ("Andrew Holness (JLP)", "Andrew Holness (JLP)"), ("Depuis le 3 mars 2016 ; réélu en 2025", "Since 3 March 2016; re-elected in 2025")),
        (("Parlement", "Parliament"), ("Chambre des représentants (63) et Sénat nommé (21)", "House of Representatives (63) and appointed Senate (21)"), ("JLP : 35 sièges en 2025", "JLP: 35 seats in 2025")),
        (("Capitale", "Capital"), ("Kingston", "Kingston"), ("Environ 2,8 millions d'habitants", "About 2.8 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Au plus tard en 2030", "By 2030"), "h": ("Élections générales", "General election"), "p": ("La législature dure au plus cinq ans.", "Parliament sits for at most five years.")}],
        "next_src": [("Commission électorale", "https://ecj.com.jm/")],
        "news": [
            {"d": ("Décembre 2026", "December 2026"), "h": ("Recul des meurtres", "Murders fall"), "p": ("478 meurtres sont recensés au 12 décembre, 25 % de moins qu'un an plus tôt selon les chiffres officiels. Andrew Holness annonce une nouvelle stratégie contre les gangs pour 2027.", "478 murders are recorded by 12 December, 25% fewer than a year earlier according to official figures. Andrew Holness announces a new anti-gang approach for 2027.")},
            {"d": ("Novembre 2026", "November 2026"), "h": ("Congrès du JLP", "JLP conference"), "p": ("Andrew Holness appelle ses militants à répondre à la « désinformation » ; le parti crée un fonds d'aide pour ses membres touchés par l'ouragan.", "Andrew Holness urges activists to push back against \"misinformation\"; the party sets up a relief fund for members hit by the hurricane.")},
            {"d": ("28 octobre 2025", "28 October 2025"), "h": ("Ouragan Melissa", "Hurricane Melissa"), "p": ("Ouragan de catégorie 5 qui frappe l'ouest du pays ; dégâts massifs et des dizaines de morts.", "A Category 5 hurricane strikes the west of the country; massive damage and dozens of deaths.")},
            {"d": ("3 septembre 2025", "3 September 2025"), "h": ("Troisième mandat pour Holness", "Third term for Holness"), "p": ("Le JLP garde la majorité avec 35 sièges sur 63, contre 49 en 2020.", "The JLP keeps its majority with 35 of 63 seats, down from 49 in 2020."), "hot": True},
        ],
        "src": [("Jamaica Observer, 23 décembre 2026", "https://www.jamaicaobserver.com/2026/12/23/stop-glorifying-guns-violence-says-holness/"), ("The Star (Reuters)", "https://www.thestar.com.my/news/world/2025/09/09/jamaica039s-opposition-doubles-seats-in-final-election-tally"), ("Jamaica Observer", "https://www.jamaicaobserver.com/designweek/2026/11/15/holness-urges-labourites-push-back-lies-misinformation/")],
    },
    "regime": {
        "intro": WEST,
        "cards": westminster("un gouverneur général", "a governor-general", 63, "le Sénat est nommé sur proposition du Premier ministre et du chef de l'opposition", "the Senate is appointed on the advice of the prime minister and the opposition leader"),
        "callout": ("Un projet de réforme constitutionnelle prévoit de remplacer le roi par un président jamaïcain ; il doit être approuvé par référendum.", "A constitutional reform bill would replace the King with a Jamaican president; it must be approved by referendum."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Jamaica_2015")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Andrew Holness", "photo": "Andrew Holness",
             "text": ("Chef du JLP depuis 2011 ; déjà brièvement Premier ministre en 2011-2012.", "JLP leader since 2011; briefly prime minister in 2011-2012."),
             "facts": [(("En fonction depuis", "In office since"), ("3 mars 2016", "3 March 2016"))]},
            {"role": ("Chef de l'opposition", "Leader of the Opposition"), "name": "Mark Golding", "photo": "Mark Golding",
             "text": ("Avocat, président du Parti national du peuple depuis 2020.", "A lawyer, president of the People's National Party since 2020."),
             "facts": [(("Chef de l'opposition depuis", "Opposition leader since"), ("Novembre 2020", "November 2020"))]},
        ],
        "src": [("Bureau du Premier ministre", "https://opm.gov.jm/")],
    },
    "parties": {
        "intro": ("Deux grands partis depuis l'indépendance.", "Two main parties since independence."),
        "list": [
            (("Parti travailliste jamaïcain", "Jamaica Labour Party"), "JLP", ("Centre droit", "Centre-right"), ("Au pouvoir depuis 2016.", "In power since 2016.")),
            (("Parti national du peuple", "People's National Party"), "PNP", ("Centre gauche", "Centre-left"), ("Principale opposition.", "The main opposition.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Jamaican_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 3 septembre 2025", "General election, 3 September 2025"), "h": ("Le JLP garde la majorité", "The JLP keeps its majority"), "p": ("Sièges à la Chambre des représentants après le décompte final.", "Seats in the House of Representatives after the final count."),
             "bars": [("JLP", 35), ("PNP", 28)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("The Star (Reuters)", "https://www.thestar.com.my/news/world/2025/09/09/jamaica039s-opposition-doubles-seats-in-final-election-tally")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des représentants', 'House of Representatives'), 'meta': ('Élu le 3 septembre 2025', 'Elected on 3 September 2025'), 'rows': 5, 'groups': [['PNP', ('Parti national du peuple', "People's National Party"), 28, '#f39200'], ['JLP', ('Parti travailliste jamaïcain', 'Jamaica Labour Party'), 35, '#2e7d32']], 'note': ("Le Sénat, nommé, n'est pas représenté ici.", 'The appointed Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Jamaican_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La reconstruction", "Rebuilding"), ("Réparer logements, routes et réseaux après l'ouragan Melissa.", "Repairing homes, roads and networks after Hurricane Melissa.")),
            (("La criminalité", "Crime"), ("Le taux d'homicides a nettement baissé depuis 2024 mais reste parmi les plus élevés au monde.", "The murder rate has fallen sharply since 2024 but remains among the highest in the world.")),
            (("La république", "The republic"), ("Remplacer le roi par un président suppose un référendum.", "Replacing the King with a president requires a referendum.")),
            (("La dette", "Debt"), ("La dette publique a fortement baissé depuis 2013.", "Public debt has fallen sharply since 2013.")),
        ],
        "src": [("Jamaica Observer", "https://www.jamaicaobserver.com/2026/11/16/frugality-and-resilience/")],
    },
    "history": [
        ("1655", ("Conquête anglaise de l'île espagnole.", "English conquest of the Spanish island.")),
        ("1838", ("Fin de l'esclavage.", "End of slavery.")),
        ("1962", ("Indépendance.", "Independence.")),
        ("2016", ("Andrew Holness Premier ministre.", "Andrew Holness becomes prime minister.")),
        ("2025", ("Troisième victoire du JLP ; ouragan Melissa.", "Third JLP win; Hurricane Melissa.")),
    ],
    "sources": [
        (("Bureau du Premier ministre", "Office of the Prime Minister"), "https://opm.gov.jm/"),
        (("Commission électorale de la Jamaïque", "Electoral Commission of Jamaica"), "https://ecj.com.jm/"),
    ],
}

BS = {
    "name": ("Bahamas", "Bahamas"),
    "date": D16,
    "region": CAR,
    "desc": ("La vie politique bahaméenne en clair : le Premier ministre Philip Davis, le Parti libéral progressiste, l'élection de mai 2026 et les enjeux. Archè, une création Stoicism.",
             "Bahamian politics explained: Prime Minister Philip Davis, the Progressive Liberal Party, the May 2026 election and the issues. Archè, a Stoicism creation."),
    "flag": ["#00778b", "#ffc72c", "#000000"],
    "lead": ("Les Bahamas, archipel de quelque 700 îles au large de la Floride, sont une monarchie parlementaire du Commonwealth. Le Premier ministre Philip Davis, du Parti libéral progressiste, a remporté les élections anticipées du 12 mai 2026 : c'est la première fois depuis 1997 qu'un parti gagne deux élections de suite.",
             "The Bahamas, an archipelago of some 700 islands off Florida, is a Commonwealth parliamentary monarchy. Prime Minister Philip Davis of the Progressive Liberal Party won the snap election of 12 May 2026: the first time since 1997 that a party has won two elections in a row."),
    "facts": [
        (("Régime", "System"), ("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1973", "1973 constitution")),
        (("Chef de l'État", "Head of state"), ("Le roi Charles III", "King Charles III"), ("Représenté par une gouverneure générale", "Represented by a governor-general")),
        (("Premier ministre", "Prime Minister"), ("Philip Davis (PLP)", "Philip Davis (PLP)"), ("Depuis le 17 septembre 2021 ; reconduit en 2026", "Since 17 September 2021; returned in 2026")),
        (("Parlement", "Parliament"), ("Chambre d'assemblée (41) et Sénat nommé (16)", "House of Assembly (41) and appointed Senate (16)"), ("PLP : 33 sièges en 2026", "PLP: 33 seats in 2026")),
        (("Capitale", "Capital"), ("Nassau", "Nassau"), ("Environ 400 000 habitants", "About 400,000 people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Au plus tard en 2031", "By 2031"), "h": ("Élections générales", "General election"), "p": ("La législature élue en 2026 siège depuis le 20 mai 2026.", "The parliament elected in 2026 has sat since 20 May 2026.")}],
        "next_src": [("Wikipédia, 15e Parlement", "https://en.wikipedia.org/wiki/15th_Bahamian_Parliament")],
        "news": [
            {"d": ("21 décembre 2026", "21 December 2026"), "h": ("Manifestation à Nassau après un scandale", "Protest in Nassau after a scandal"), "p": ("Des centaines de personnes réclament la démission de Philip Davis et de ministres. L'ancien chef de la police Clayton Fernander, arrêté à Miami le 13 décembre et accusé de trafic de cocaïne, nie les faits. Davis refuse de partir et annonce des enquêtes.", "Hundreds of people call for Philip Davis and several ministers to resign. Former police commissioner Clayton Fernander, arrested in Miami on 13 December and accused of cocaine trafficking, denies the charges. Davis refuses to step down and announces investigations."), "hot": True},
            {"d": ("12 mai 2026", "12 May 2026"), "h": ("Victoire du PLP", "PLP wins"), "p": ("Selon les résultats provisoires, le PLP remporte 33 des 41 sièges ; le chef de l'opposition, Michael Pintard (FNM), reconnaît sa défaite.", "According to provisional results, the PLP wins 33 of the 41 seats; opposition leader Michael Pintard (FNM) concedes."), "hot": True},
        ],
        "src": [("Tribune 242, 22 décembre 2026", "https://www.tribune242.com/news/2026/dec/22/protestors-pepper-sprayed-as-hundreds-gathered-calling-for-ministers-to-resign/"), ("Caribbean360", "https://caribbean360.com/bahamas-pm-refuses-to-resign-i-am-on-the-wall-and-i-m-not-coming-down"), ("Al Jazeera, 13 mai 2026", "https://www.aljazeera.com/amp/news/2026/5/13/philip-davis-and-progressive-liberal-party-win-general-election-in-bahamas"), ("Commonwealth", "https://thecommonwealth.org/news/commonwealth-observers-praise-peaceful-bahamas-election")],
    },
    "regime": {
        "intro": WEST,
        "cards": westminster("un gouverneur général", "a governor-general", 41, "le Sénat est nommé", "the Senate is appointed"),
        "callout": ("Les observateurs du Commonwealth recommandent la création d'une commission électorale indépendante.", "Commonwealth observers recommend creating an independent electoral commission."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Bahamas_2002")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Philip Davis", "photo": "Philip Davis",
             "text": ("Avocat, chef du PLP depuis 2017, ancien vice-Premier ministre.", "A lawyer, PLP leader since 2017 and a former deputy prime minister."),
             "facts": [(("En fonction depuis", "In office since"), ("17 septembre 2021", "17 September 2021"))]},
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Bahamian_general_election")],
    },
    "parties": {
        "intro": ("Deux grands partis.", "Two main parties."),
        "list": [
            (("Parti libéral progressiste", "Progressive Liberal Party"), "PLP", ("Centre gauche", "Centre-left"), ("Au pouvoir depuis 2021.", "In power since 2021.")),
            (("Mouvement national libre", "Free National Movement"), "FNM", ("Centre droit", "Centre-right"), ("Opposition, dirigée par Michael Pintard.", "Opposition, led by Michael Pintard.")),
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Bahamian_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 12 mai 2026", "General election, 12 May 2026"), "h": ("Le PLP reconduit", "PLP returned"), "p": ("Sièges selon les résultats provisoires.", "Seats according to provisional results."),
             "bars": [("PLP", 33), ("FNM", 8)], "aria": ("Sièges en 2026", "Seats in 2026"),
             "src": [("Al Jazeera", "https://www.aljazeera.com/amp/news/2026/5/13/philip-davis-and-progressive-liberal-party-win-general-election-in-bahamas")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ("Chambre d'assemblée", 'House of Assembly'), 'meta': ('Élu le 12 mai 2026', 'Elected on 12 May 2026'), 'rows': 4, 'groups': [['PLP', ('Parti libéral progressiste', 'Progressive Liberal Party'), 33, '#f2c14e'], ['FNM', ('Mouvement national libre', 'Free National Movement'), 8, '#c8102e']], 'note': ("D'après les résultats provisoires. Le Sénat, nommé, n'est pas représenté ici.", 'Based on provisional results. The appointed Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2026_Bahamian_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le climat", "Climate"), ("Archipel très bas, exposé aux ouragans, comme Dorian en 2019.", "A very low-lying archipelago exposed to hurricanes, such as Dorian in 2019.")),
            (("Le coût de la vie", "Cost of living"), ("Économie dépendante du tourisme et des importations.", "An economy dependent on tourism and imports.")),
            (("La migration haïtienne", "Haitian migration"), ("Contrôles renforcés sur l'immigration irrégulière.", "Tighter controls on irregular immigration.")),
        ],
        "src": [("Caribbean 360", "https://caribbean360.com/the-bahamas-breaks-a-30-year-curse-and-sends-the-region-a-message")],
    },
    "history": [
        ("1492", ("Christophe Colomb débarque à San Salvador.", "Christopher Columbus lands on San Salvador.")),
        ("1973", ("Indépendance.", "Independence.")),
        ("2019", ("L'ouragan Dorian ravage Abaco et Grand Bahama.", "Hurricane Dorian devastates Abaco and Grand Bahama.")),
        ("2026", ("Le PLP gagne une deuxième élection d'affilée.", "The PLP wins a second election in a row.")),
    ],
    "sources": [
        (("Gouvernement des Bahamas", "Government of the Bahamas"), "https://www.bahamas.gov.bs/"),
        (("Commonwealth, observateurs", "Commonwealth observers"), "https://thecommonwealth.org/news/commonwealth-observers-praise-peaceful-bahamas-election"),
    ],
}

TT = {
    "name": ("Trinité-et-Tobago", "Trinidad and Tobago"),
    "date": D16,
    "region": CAR,
    "desc": ("La vie politique trinidadienne en clair : la Première ministre Kamla Persad-Bissessar, le Congrès national uni, le Mouvement national du peuple, le budget et les enjeux. Archè, une création Stoicism.",
             "Trinidad and Tobago politics explained: Prime Minister Kamla Persad-Bissessar, the United National Congress, the People's National Movement, the budget and the issues. Archè, a Stoicism creation."),
    "flag": ["#ce1126", "#000000", "#ffffff"],
    "lead": ("Trinité-et-Tobago est une république parlementaire dont l'économie repose sur le gaz et le pétrole. Kamla Persad-Bissessar, du Congrès national uni, est revenue au pouvoir après sa victoire aux élections du 28 avril 2025. Son gouvernement s'est rapproché de Washington, notamment sur la crise vénézuélienne, et défend un plan de relance face à une économie au ralenti.",
             "Trinidad and Tobago is a parliamentary republic whose economy rests on gas and oil. Kamla Persad-Bissessar of the United National Congress returned to power after winning the election of 28 April 2025. Her government has moved closer to Washington, notably on the Venezuelan crisis, and is pushing a recovery plan for a sluggish economy."),
    "facts": [
        (("Régime", "System"), ("République parlementaire", "Parliamentary republic"), ("Constitution de 1976", "1976 constitution")),
        (("Présidente", "President"), ("Christine Kangaloo", "Christine Kangaloo"), ("Élue par le Parlement en 2023", "Elected by parliament in 2023")),
        (("Première ministre", "Prime Minister"), ("Kamla Persad-Bissessar (UNC)", "Kamla Persad-Bissessar (UNC)"), ("Depuis le 1er mai 2025 ; déjà en poste de 2010 à 2015", "Since 1 May 2025; previously in office 2010-2015")),
        (("Parlement", "Parliament"), ("Chambre des représentants (41) et Sénat nommé (31)", "House of Representatives (41) and appointed Senate (31)"), ("UNC : 26 sièges en 2025", "UNC: 26 seats in 2025")),
        (("Capitale", "Capital"), ("Port-d'Espagne", "Port of Spain"), ("Environ 1,4 million d'habitants", "About 1.4 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Au plus tard en 2030", "By 2030"), "h": ("Élections générales", "General election"), "p": ("La législature dure au plus cinq ans.", "Parliament sits for at most five years.")}],
        "next_src": [("Commission des élections", "https://www.ebctt.com/")],
        "news": [
            {"d": ("12 octobre 2026", "12 October 2026"), "h": ("Budget 2027", "2027 budget"), "p": ("Le ministre des Finances présente le budget ; gouvernement et opposition s'opposent sur l'existence d'une récession et sur la vente d'entreprises publiques.", "The finance minister presents the budget; government and opposition disagree over whether there is a recession and over the sale of state companies.")},
            {"d": ("28 avril 2025", "28 April 2025"), "h": ("Retour de Kamla Persad-Bissessar", "Kamla Persad-Bissessar returns"), "p": ("Le Congrès national uni remporte 26 des 41 sièges.", "The United National Congress wins 26 of the 41 seats."), "hot": True},
        ],
        "src": [("Caribbean National Weekly", "https://www.caribbeannationalweekly.com/posts/trinidad-pm-kamla-persad-bissessar-rejects-recession-claims"), ("IDEA", "https://www.idea.int/democracytracker/report/trinidad-and-tobago/april-2025")],
    },
    "regime": {
        "intro": ("Une république parlementaire depuis 1976.", "A parliamentary republic since 1976."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu pour cinq ans par un collège des deux chambres ; rôle surtout protocolaire.", "Elected for five years by both chambers; a largely ceremonial role.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Chef du parti majoritaire à la Chambre des représentants.", "Leader of the majority party in the House of Representatives.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("41 députés élus au scrutin majoritaire et un Sénat nommé. Tobago a sa propre assemblée.", "41 members elected by first-past-the-post and an appointed Senate. Tobago has its own assembly.")},
        ],
        "callout": ("L'Assemblée de Tobago gère une partie des affaires de l'île ; son autonomie est un débat récurrent.", "The Tobago House of Assembly runs part of the island's affairs; its autonomy is a recurring debate."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Trinidad_and_Tobago_2007")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Première ministre", "Prime Minister"), "name": "Kamla Persad-Bissessar", "photo": "Kamla Persad-Bissessar",
             "text": ("Avocate, première femme Première ministre du pays (2010-2015), cheffe du Congrès national uni.", "A lawyer, the country's first woman prime minister (2010-2015) and leader of the United National Congress."),
             "facts": [(("En fonction depuis", "In office since"), ("1er mai 2025", "1 May 2025"))]},
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/trinidad-and-tobago-politics-key-players-2026/")],
    },
    "parties": {
        "intro": ("Deux grands partis, plus un parti propre à Tobago.", "Two main parties, plus a Tobago-based party."),
        "list": [
            (("Congrès national uni", "United National Congress"), "UNC", ("Centre gauche", "Centre-left"), ("Au pouvoir depuis 2025.", "In power since 2025.")),
            (("Mouvement national du peuple", "People's National Movement"), "PNM", ("Centre", "Centre"), ("Au pouvoir de 2015 à 2025.", "In power from 2015 to 2025.")),
            (("Parti des patriotes de Tobago", "Tobago People's Party"), "TPP", ("Régionaliste", "Regionalist"), ("Remporte les deux sièges de Tobago en 2025.", "Won both Tobago seats in 2025.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Trinidad_and_Tobago_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 28 avril 2025", "General election, 28 April 2025"), "h": ("Victoire de l'UNC", "UNC victory"), "p": ("Sièges à la Chambre des représentants.", "Seats in the House of Representatives."),
             "bars": [("UNC", 26), ("PNM", 13), ("TPP", 2)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Trinidad_and_Tobago_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des représentants', 'House of Representatives'), 'meta': ('Élu le 28 avril 2025', 'Elected on 28 April 2025'), 'rows': 4, 'groups': [['UNC', ('Congrès national uni', 'United National Congress'), 26, '#f2c14e'], ['TPP', ('Parti populaire de Tobago', "Tobago People's Party"), 2, '#7b4ea3'], ['PNM', ('Mouvement national du peuple', "People's National Movement"), 13, '#c8102e']], 'note': ("Le Sénat, nommé, n'est pas représenté ici.", 'The appointed Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Trinidad_and_Tobago_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'économie", "The economy"), ("Croissance faible et baisse de la production de gaz.", "Weak growth and falling gas production.")),
            (("La criminalité", "Crime"), ("Le gouvernement fait état d'une forte baisse des meurtres en 2025 après des années record.", "The government reports a sharp drop in murders in 2025 after record years.")),
            (("Le Venezuela", "Venezuela"), ("Le pays, à 11 km des côtes vénézuéliennes, soutient la politique américaine dans la région.", "The country, 11 km off the Venezuelan coast, supports US policy in the region.")),
        ],
        "src": [("Parlement, déclaration du 5 juin 2026", "https://www.ttparliament.org/wp-content/uploads/2026/05/hh20260605u.pdf")],
    },
    "history": [
        ("1797", ("Conquête britannique de Trinité.", "British conquest of Trinidad.")),
        ("1962", ("Indépendance.", "Independence.")),
        ("1976", ("Le pays devient une république.", "The country becomes a republic.")),
        ("1990", ("Tentative de coup d'État du Jamaat al-Muslimeen.", "Coup attempt by the Jamaat al-Muslimeen.")),
        ("2025", ("Retour de l'UNC au pouvoir.", "The UNC returns to power.")),
    ],
    "sources": [
        (("Parlement de Trinité-et-Tobago", "Parliament of Trinidad and Tobago"), "https://www.ttparliament.org/"),
        (("Commission des élections et des circonscriptions", "Elections and Boundaries Commission"), "https://www.ebctt.com/"),
    ],
}

DM = {
    "name": ("Dominique", "Dominica"),
    "date": ("17 décembre 2026", "17 December 2026"),
    "region": CAR,
    "desc": ("La vie politique dominiquaise en clair : le Premier ministre Roosevelt Skerrit, le Parti travailliste de la Dominique, sa victoire aux élections anticipées du 16 décembre 2026 et les enjeux. Archè, une création Stoicism.",
             "Dominica politics explained: Prime Minister Roosevelt Skerrit, the Dominica Labour Party, its win in the snap election of 16 December 2026 and the issues. Archè, a Stoicism creation."),
    "flag": ["#006b3f", "#fcd116", "#d41c30"],
    "lead": ("La Dominique, île volcanique des Petites Antilles, est une république parlementaire. Roosevelt Skerrit, du Parti travailliste de la Dominique, dirige le gouvernement depuis 2004. Aux élections anticipées du 16 décembre 2026, son parti a remporté 16 des 21 sièges élus avec environ 58 % des voix. L'opposition, qui avait boycotté le scrutin de 2022, fait son retour au Parlement avec 4 sièges pour le Parti uni des travailleurs et un élu indépendant.",
             "Dominica, a volcanic island in the Lesser Antilles, is a parliamentary republic. Roosevelt Skerrit of the Dominica Labour Party has led the government since 2004. In the snap election of 16 December 2026 his party won 16 of the 21 elected seats with about 58% of the vote. The opposition, which boycotted the 2022 vote, returns to parliament with 4 seats for the United Workers' Party and one independent."),
    "facts": [
        (("Régime", "System"), ("République parlementaire", "Parliamentary republic"), ("Constitution de 1978", "1978 constitution")),
        (("Présidente", "President"), ("Sylvanie Burton", "Sylvanie Burton"), ("Depuis 2023 ; première présidente d'origine kalinago", "Since 2023; the first Kalinago president")),
        (("Premier ministre", "Prime Minister"), ("Roosevelt Skerrit (DLP)", "Roosevelt Skerrit (DLP)"), ("Depuis le 8 janvier 2004", "Since 8 January 2004")),
        (("Parlement", "Parliament"), ("Chambre d'assemblée (21 élus et 9 sénateurs)", "House of Assembly (21 elected and 9 senators)"), ("DLP : 16 sièges élus sur 21", "DLP: 16 of 21 elected seats")),
        (("Dernière élection", "Last election"), ("16 décembre 2026", "16 December 2026"), ("Législatives anticipées ; participation 80,3 %", "Snap general election; turnout 80.3%")),
        (("Capitale", "Capital"), ("Roseau", "Roseau"), ("Environ 72 000 habitants", "About 72,000 people")),
    ],
    "sections": S,
    "agenda": {
        "next": [
            {"d": ("Janvier 2027", "January 2027"), "h": ("Suite du gouvernement", "Rest of the cabinet"), "p": ("Roosevelt Skerrit doit nommer les autres ministres après les fêtes.", "Roosevelt Skerrit is due to appoint the other ministers after the holidays.")},
{"d": ("Au plus tard en 2031", "By 2031"), "h": ("Élections générales", "General election"), "p": ("La législature dure au plus cinq ans à compter de la première séance.", "Parliament sits for at most five years from its first sitting.")}],
        "next_src": [("IDEA", "https://www.idea.int/country-info/DM")],
        "news": [
            {"d": ("17-21 décembre 2026", "17-21 December 2026"), "h": ("Skerrit prête serment", "Skerrit sworn in"), "p": ("Investi le 17 décembre, le Premier ministre garde les Finances et nomme trois premiers ministres le 21.", "Sworn in on 17 December, the Prime Minister keeps the Finance portfolio and appoints his first three ministers on the 21st.")},
            {"d": ("16 décembre 2026", "16 December 2026"), "h": ("Skerrit reconduit, l'opposition de retour", "Skerrit returned, the opposition is back"), "p": ("Le Parti travailliste gagne 16 des 21 sièges élus (19 en 2022), avec 58,2 % des voix. Le Parti uni des travailleurs en obtient 4, dont celui de son chef Thomson Fontaine, avec 32,3 %. L'indépendant Gregor Nassief l'emporte à Mahaut. Participation : 80,3 %.", "The Labour Party wins 16 of the 21 elected seats (19 in 2022) with 58.2% of the vote. The United Workers' Party takes 4, including that of its leader Thomson Fontaine, with 32.3%. Independent Gregor Nassief wins Mahaut. Turnout: 80.3%."), "hot": True},
            {"d": ("18 novembre 2026", "18 November 2026"), "h": ("Élections anticipées convoquées", "Snap election called"), "p": ("Roosevelt Skerrit demande la dissolution du Parlement et sollicite un nouveau mandat de cinq ans.", "Roosevelt Skerrit asks for parliament to be dissolved and seeks a new five-year term."), "hot": True},
        ],
        "src": [("Dominica News Online", "https://dominicanewsonline.com/news/elections/skerrit-and-three-senior-ministers-sworn-in-as-new-cabinet-takes-shape/"), ("Reuters, 16 décembre 2026", "https://www.reuters.com/world/americas/dominica-heads-polls-skerrit-looks-extend-22-year-premiership-2026-12-16/"), ("Bureau électoral de la Dominique", "https://results2026.electoraloffice.gov.dm/"), ("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Dominican_general_election"), ("Jamaica Gleaner", "https://jamaica-gleaner.com/article/world-news/20261118/pm-names-december-16-date-general-election-dominica")],
    },
    "regime": {
        "intro": ("Une république parlementaire à une chambre.", "A single-chamber parliamentary republic."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu par la Chambre d'assemblée pour cinq ans ; rôle protocolaire.", "Elected by the House of Assembly for five years; a ceremonial role.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Chef du parti majoritaire.", "Leader of the majority party.")},
            {"k": ("La Chambre d'assemblée", "The House of Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("21 représentants élus et 9 sénateurs nommés.", "21 elected representatives and 9 appointed senators.")},
        ],
        "callout": ("L'opposition réclame une réforme électorale, notamment un nettoyage des listes et des cartes d'électeur.", "The opposition demands electoral reform, including cleaned-up rolls and voter ID cards."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Dominica_2014")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Roosevelt Skerrit", "photo": "Roosevelt Skerrit",
             "text": ("Devenu Premier ministre à 31 ans en 2004, il a gagné toutes les élections depuis, dont celle du 16 décembre 2026.", "Became prime minister at 31 in 2004 and has won every election since, including that of 16 December 2026."),
             "facts": [(("En fonction depuis", "In office since"), ("8 janvier 2004", "8 January 2004"))]},
        ],
        "src": [("Gouvernement de la Dominique", "https://www.news.gov.dm/")],
    },
    "parties": {
        "intro": ("Un parti dominant.", "One dominant party."),
        "list": [
            (("Parti travailliste de la Dominique", "Dominica Labour Party"), "DLP", ("Centre gauche", "Centre-left"), ("Au pouvoir depuis 2000.", "In power since 2000.")),
            (("Parti uni des travailleurs", "United Workers' Party"), "UWP", ("Centre droit", "Centre-right"), ("Principale opposition, dirigée par Thomson Fontaine ; 4 sièges en 2026 après avoir boycotté le scrutin de 2022.", "The main opposition, led by Thomson Fontaine; 4 seats in 2026 after boycotting the 2022 vote.")),
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Dominican_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives anticipées, 16 décembre 2026", "Snap general election, 16 December 2026"), "h": ("Victoire du DLP", "DLP victory"), "p": ("Part des voix. Sièges : DLP 16, UWP 4, indépendant 1 (sur 21 élus). Participation : 80,3 % (30 820 votants sur 38 400 inscrits).", "Share of the vote. Seats: DLP 16, UWP 4, independent 1 (of 21 elected). Turnout: 80.3% (30,820 voters out of 38,400 registered)."),
             "bars": [("DLP", 58.18), ("UWP", 32.29), (("Indépendants", "Independents"), 6.12), ("UPP", 3.37)], "aria": ("Voix en 2026", "Votes in 2026"),
             "src": [("Bureau électoral", "https://results2026.electoraloffice.gov.dm/"), ("Wikipédia", "https://en.wikipedia.org/wiki/2026_Dominican_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ("Chambre d'assemblée", 'House of Assembly'), 'meta': ('Élue le 16 décembre 2026', 'Elected on 16 December 2026'), 'rows': 3, 'maj': 11, 'groups': [['DLP', ('Parti travailliste de la Dominique', 'Dominica Labour Party'), 16, '#d7282f'], ['Ind.', ('Indépendant', 'Independent'), 1, '#a7a9ac'], ['UWP', ('Parti uni des travailleurs', "United Workers' Party"), 4, '#2e8b57']], 'note': ("Les 21 élus seulement ; les 9 sénateurs, nommés ou choisis par la Chambre, ne sont pas représentés ici.", 'The 21 elected members only; the 9 senators, appointed or chosen by the House, are not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2026_Dominican_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le passeport contre investissement", "Citizenship by investment"), ("Une part importante des recettes de l'État vient de la vente de la nationalité.", "A large share of state revenue comes from selling citizenship.")),
            (("Le climat", "Climate"), ("L'ouragan Maria a dévasté l'île en 2017 ; le gouvernement veut en faire un pays résilient.", "Hurricane Maria devastated the island in 2017; the government aims to make it climate-resilient.")),
            (("La géothermie", "Geothermal energy"), ("Projet de centrale pour réduire la dépendance au fioul.", "A plant project to reduce dependence on fuel oil.")),
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/dominica-skerrit-pace-community-ministry-plan/")],
    },
    "history": [
        ("1763", ("L'île passe de la France au Royaume-Uni.", "The island passes from France to Britain.")),
        ("1978", ("Indépendance et république.", "Independence as a republic.")),
        ("1980-1995", ("Eugenia Charles, première femme Première ministre des Caraïbes.", "Eugenia Charles, the Caribbean's first woman prime minister.")),
        ("2004", ("Roosevelt Skerrit Premier ministre.", "Roosevelt Skerrit becomes prime minister.")),
        ("2017", ("Ouragan Maria.", "Hurricane Maria.")),
    ],
    "sources": [
        (("Gouvernement de la Dominique", "Government of Dominica"), "https://www.news.gov.dm/"),
        (("Commonwealth", "Commonwealth"), "https://thecommonwealth.org/"),
    ],
}

LC = {
    "name": ("Sainte-Lucie", "Saint Lucia"),
    "date": D16,
    "region": CAR,
    "desc": ("La vie politique saint-lucienne en clair : le Premier ministre Philip J. Pierre, le Parti travailliste, l'élection de décembre 2025 et les enjeux. Archè, une création Stoicism.",
             "Saint Lucia politics explained: Prime Minister Philip J. Pierre, the Labour Party, the December 2025 election and the issues. Archè, a Stoicism creation."),
    "flag": ["#66ccff", "#fcd116", "#000000"],
    "lead": ("Sainte-Lucie, île des Petites Antilles, est une monarchie parlementaire du Commonwealth. Le Premier ministre Philip J. Pierre, du Parti travailliste de Sainte-Lucie, a remporté un deuxième mandat aux élections anticipées du 1er décembre 2025, avec 14 des 17 sièges.",
             "Saint Lucia, an island in the Lesser Antilles, is a Commonwealth parliamentary monarchy. Prime Minister Philip J. Pierre of the Saint Lucia Labour Party won a second term in the snap election of 1 December 2025, taking 14 of the 17 seats."),
    "facts": [
        (("Régime", "System"), ("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1978", "1978 constitution")),
        (("Chef de l'État", "Head of state"), ("Le roi Charles III", "King Charles III"), ("Représenté par un gouverneur général", "Represented by a governor-general")),
        (("Premier ministre", "Prime Minister"), ("Philip J. Pierre (SLP)", "Philip J. Pierre (SLP)"), ("Depuis le 28 juillet 2021 ; réélu en 2025", "Since 28 July 2021; re-elected in 2025")),
        (("Parlement", "Parliament"), ("Chambre d'assemblée (17) et Sénat nommé (11)", "House of Assembly (17) and appointed Senate (11)"), ("SLP : 14 sièges en 2025", "SLP: 14 seats in 2025")),
        (("Capitale", "Capital"), ("Castries", "Castries"), ("Environ 180 000 habitants", "About 180,000 people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Au plus tard en 2030", "By 2030"), "h": ("Élections générales", "General election"), "p": ("La législature dure au plus cinq ans.", "Parliament sits for at most five years.")}],
        "next_src": [("IDEA", "https://www.idea.int/country-info/LC")],
        "news": [
            {"d": ("1er décembre 2025", "1 December 2025"), "h": ("Pierre reconduit", "Pierre returned"), "p": ("Le SLP obtient 14 sièges sur 17, avec près de 56 % des voix ; deux indépendants proches du gouvernement sont élus.", "The SLP wins 14 of 17 seats with nearly 56 % of the vote; two government-aligned independents are elected."), "hot": True},
        ],
        "src": [("Searchlight", "https://www.searchlight.vc/news/2025/12/05/st-lucia-stays-red-slp-secures-14-17-seats-pierre-returns-pm/"), ("Jamaica Gleaner", "https://jamaica-gleaner.com/article/news/20251202/st-lucia-prime-minister-secures-second-term-after-decisive-win-polls")],
    },
    "regime": {
        "intro": WEST,
        "cards": westminster("un gouverneur général", "a governor-general", 17, "le Sénat est nommé", "the Senate is appointed"),
        "callout": ("Sainte-Lucie est membre de l'Organisation des États de la Caraïbe orientale et utilise le dollar des Caraïbes orientales.", "Saint Lucia belongs to the Organisation of Eastern Caribbean States and uses the Eastern Caribbean dollar."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/St_Lucia_1978")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Philip J. Pierre", "photo": "Philip J. Pierre",
             "text": ("Économiste, chef du Parti travailliste de Sainte-Lucie depuis 2016.", "An economist, leader of the Saint Lucia Labour Party since 2016."),
             "facts": [(("En fonction depuis", "In office since"), ("28 juillet 2021", "28 July 2021"))]},
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Saint_Lucian_general_election")],
    },
    "parties": {
        "intro": ("Deux grands partis.", "Two main parties."),
        "list": [
            (("Parti travailliste de Sainte-Lucie", "Saint Lucia Labour Party"), "SLP", ("Centre gauche", "Centre-left"), ("Au pouvoir depuis 2021.", "In power since 2021.")),
            (("Parti uni des travailleurs", "United Workers Party"), "UWP", ("Centre droit", "Centre-right"), ("Opposition, menée par l'ancien Premier ministre Allen Chastanet.", "Opposition, led by former prime minister Allen Chastanet.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Saint_Lucian_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 1er décembre 2025", "General election, 1 December 2025"), "h": ("Victoire du SLP", "SLP victory"), "p": ("Sièges à la Chambre d'assemblée.", "Seats in the House of Assembly."),
             "bars": [("SLP", 14), ("Indépendants", 2), ("UWP", 1)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("ElectionGuide (IFES)", "https://electionguide.org/elections/id/5005")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ("Chambre d'assemblée", 'House of Assembly'), 'meta': ('Élu le 1er décembre 2025', 'Elected on 1 December 2025'), 'rows': 3, 'groups': [['SLP', ('Parti travailliste de Sainte-Lucie', 'Saint Lucia Labour Party'), 14, '#c8102e'], ['Ind.', ('Indépendants alliés au gouvernement', 'Independents allied with the government'), 2, '#a7a9ac'], ['UWP', ('Parti uni des travailleurs', 'United Workers Party'), 1, '#f2c14e']], 'note': ("Le Sénat, nommé, n'est pas représenté ici.", 'The appointed Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Saint_Lucian_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La criminalité", "Crime"), ("Hausse des homicides ces dernières années.", "A rise in murders in recent years.")),
            (("Le tourisme", "Tourism"), ("Principale source de revenus et d'emplois.", "The main source of income and jobs.")),
            (("Le passeport contre investissement", "Citizenship by investment"), ("Programme important pour les finances publiques.", "A significant programme for public finances.")),
        ],
        "src": [("St Lucia Times", "https://stluciatimes.com/176046/2025/12/turnout-results-rejected-ballots-how-saint-lucians-voted")],
    },
    "history": [
        ("1814", ("L'île, longtemps disputée, devient britannique.", "The long-disputed island becomes British.")),
        ("1979", ("Indépendance.", "Independence.")),
        ("1979 et 1992", ("Prix Nobel pour l'économiste Arthur Lewis et le poète Derek Walcott.", "Nobel Prizes for economist Arthur Lewis and poet Derek Walcott.")),
        ("2021", ("Philip J. Pierre Premier ministre.", "Philip J. Pierre becomes prime minister.")),
    ],
    "sources": [
        (("Gouvernement de Sainte-Lucie", "Government of Saint Lucia"), "https://www.govt.lc/"),
        (("IDEA, Sainte-Lucie", "IDEA, Saint Lucia"), "https://www.idea.int/country-info/LC"),
    ],
}
