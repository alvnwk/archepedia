"""Archè · Nigeria. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, secs
from c_sn import WAF

D9 = ("9 décembre 2026", "9 December 2026")

NG = {
    "name": ("Nigeria", "Nigeria"),
    "date": D9,
    "region": WAF,
    "desc": ("La vie politique nigériane en clair : le président Bola Tinubu et l'APC, les élections générales du 16 janvier 2027, les candidatures d'Atiku Abubakar et de Peter Obi, le fédéralisme, l'insécurité et les réformes économiques. Archè, une création Nova Civic.",
             "Nigerian politics explained: President Bola Tinubu and the APC, the general election of 16 January 2027, the candidacies of Atiku Abubakar and Peter Obi, federalism, insecurity and economic reforms. Archè, a Nova Civic creation."),
    "flag": ["#008751", "#ffffff", "#008751"],
    "lead": ("Pays le plus peuplé d'Afrique, avec plus de 220 millions d'habitants, le Nigeria est une république fédérale présidentielle de 36 États, inspirée du modèle américain. Revenu à la démocratie en 1999 après des décennies de régimes militaires, il a connu en 2015 la première alternance pacifique de son histoire. Le président Bola Tinubu, élu en 2023, a supprimé la subvention aux carburants et laissé flotter la monnaie, provoquant une forte inflation. Il brigue un second mandat lors des élections générales avancées au 16 janvier 2027, face notamment à Atiku Abubakar et Peter Obi.",
             "Africa's most populous country, with more than 220 million people, Nigeria is a presidential federal republic of 36 states modelled on the United States. Back to democracy in 1999 after decades of military rule, it saw its first peaceful transfer of power in 2015. President Bola Tinubu, elected in 2023, scrapped the fuel subsidy and floated the currency, triggering high inflation. He is seeking a second term in the general election brought forward to 16 January 2027, against Atiku Abubakar and Peter Obi among others."),
    "facts": [
        (("Régime", "System"), ("République fédérale présidentielle", "Federal presidential republic"), ("Constitution de 1999", "1999 constitution")),
        (("Président", "President"), ("Bola Tinubu (APC)", "Bola Tinubu (APC)"), ("Depuis le 29 mai 2023", "Since 29 May 2023")),
        (("Vice-président", "Vice-President"), ("Kashim Shettima", "Kashim Shettima"), ("Élu avec le président", "Elected on the president's ticket")),
        (("Parlement", "Parliament"), ("Assemblée nationale", "National Assembly"), ("Sénat (109) et Chambre des représentants (360)", "Senate (109) and House of Representatives (360)")),
        (("Prochaines élections", "Next election"), ("16 janvier 2027", "16 January 2027"), ("Présidentielle et Assemblée nationale", "Presidential and National Assembly")),
        (("Fédération", "Federation"), ("36 États et le territoire d'Abuja", "36 states and the Abuja territory"), ("Gouverneurs élus le 6 février 2027", "Governors elected on 6 February 2027")),
        (("Capitale", "Capital"), ("Abuja", "Abuja"), ("Lagos, première ville d'Afrique", "Lagos, Africa's largest city")),
        (("Dans le monde", "In the world"), ("CEDEAO, Union africaine, OPEP", "ECOWAS, African Union, OPEC"), ("Partenaire des BRICS depuis 2025", "BRICS partner since 2025")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("16 janvier 2027", "16 January 2027"), "h": ("Présidentielle et élections à l'Assemblée nationale", "Presidential and National Assembly elections"), "p": ("18 candidats à la présidence, dont Bola Tinubu (APC), Atiku Abubakar (ADC), Peter Obi (NDC) et Sandy Onor (PDP). Pour gagner au premier tour, il faut arriver en tête et obtenir au moins 25 % des voix dans deux tiers des États.", "18 presidential candidates, including Bola Tinubu (APC), Atiku Abubakar (ADC), Peter Obi (NDC) and Sandy Onor (PDP). To win in the first round, a candidate needs the most votes and at least 25% in two-thirds of the states."), "hot": True},
            {"d": ("6 février 2027", "6 February 2027"), "h": ("Élections des gouverneurs et des assemblées d'État", "Governorship and state assembly elections"), "p": ("Dans la plupart des 36 États.", "In most of the 36 states.")},
            {"d": ("29 mai 2027", "29 May 2027"), "h": ("Investiture présidentielle", "Presidential inauguration"), "p": ("Fin du premier mandat de Bola Tinubu.", "End of Bola Tinubu's first term.")},
        ],
        "next_src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Nigerian_general_election"), ("Commission électorale (INEC)", "https://inecnigeria.org/")],
        "news": [
            {"d": ("19 août 2026", "19 August 2026"), "h": ("Ouverture de la campagne", "Campaign opens"), "p": ("La campagne pour la présidentielle et l'Assemblée nationale commence officiellement.", "The presidential and National Assembly campaign officially begins.")},
            {"d": ("Mai 2026", "May 2026"), "h": ("Peter Obi rejoint le NDC", "Peter Obi joins the NDC"), "p": ("Le candidat arrivé troisième en 2023 quitte la coalition de l'ADC et fait équipe avec Rabiu Kwankwaso ; l'opposition part divisée.", "The third-placed candidate in 2023 leaves the ADC coalition and teams up with Rabiu Kwankwaso; the opposition goes in divided.")},
            {"d": ("18 février 2026", "18 February 2026"), "h": ("Nouvelle loi électorale", "New Electoral Act"), "p": ("Bola Tinubu promulgue l'Electoral Act 2026 ; la commission électorale avance les scrutins de février-mars à janvier-février 2027.", "Bola Tinubu signs the Electoral Act 2026; the electoral commission brings the votes forward from February-March to January-February 2027.")},
        ],
        "src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Nigerian_general_election")],
    },
    "regime": {
        "intro": ("Un régime présidentiel et fédéral calqué sur celui des États-Unis.", "A presidential, federal system modelled on that of the United States."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour quatre ans, renouvelable une fois. Il nomme les ministres avec l'accord du Sénat.", "Elected for four years, renewable once. He appoints ministers with the Senate's approval.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("109 sénateurs", "109 senators"), "p": ("Trois par État et un pour Abuja.", "Three per state and one for Abuja.")},
            {"k": ("La Chambre des représentants", "The House of Representatives"), "h": ("360 députés", "360 members"), "p": ("Élus au scrutin majoritaire à un tour pour quatre ans.", "Elected by first-past-the-post for four years.")},
            {"k": ("Les États", "The states"), "h": ("36 gouverneurs", "36 governors"), "p": ("Très puissants, ils contrôlent une grande partie des recettes pétrolières redistribuées et pèsent sur les candidatures.", "Very powerful, they control a large share of redistributed oil revenue and weigh on candidacies.")},
            {"k": ("Le « zonage »", "\"Zoning\""), "h": ("Règle non écrite", "An unwritten rule"), "p": ("Les grands partis alternent en principe la présidence entre le nord, majoritairement musulman, et le sud, majoritairement chrétien.", "The main parties in principle rotate the presidency between the mainly Muslim north and the mainly Christian south.")},
        ],
        "callout": ("Douze États du nord appliquent la charia en matière pénale depuis 2000, à côté du droit fédéral.", "Twelve northern states have applied sharia in criminal matters since 2000, alongside federal law."),
        "src": [("Constitution de 1999 (Nigeria Law)", "https://nigerian-constitution.com/"), ("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Nigerian_general_election")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Bola Tinubu", "photo": "Bola Tinubu",
             "text": ("Ancien gouverneur de Lagos (1999-2007), artisan de la fusion qui a créé l'APC en 2013.", "Former governor of Lagos (1999-2007), architect of the merger that created the APC in 2013."),
             "facts": [(("En fonction depuis", "In office since"), ("29 mai 2023", "29 May 2023"))]},
            {"role": ("Vice-président", "Vice-President"), "name": "Kashim Shettima", "photo": "Kashim Shettima",
             "text": ("Ancien gouverneur de l'État de Borno.", "Former governor of Borno State."),
             "facts": [(("En fonction depuis", "In office since"), ("29 mai 2023", "29 May 2023"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Godswill Akpabio", ("Président du Sénat", "Senate President"), "APC"),
            ("Tajudeen Abbas", ("Président de la Chambre des représentants", "Speaker of the House"), "APC"),
            ("Yusuf Tuggar", ("Affaires étrangères", "Foreign Affairs"), "APC"),
        ],
        "table": {"h": ("Les présidents depuis 1999", "Presidents since 1999"), "head": [("Nom", "Name"), ("Période", "Period"), ("Parti", "Party")],
                  "rows": [["Olusegun Obasanjo", "1999 - 2007", "PDP"], ["Umaru Musa Yar'Adua", "2007 - 2010", "PDP"], ["Goodluck Jonathan", "2010 - 2015", "PDP"],
                           ["Muhammadu Buhari", "2015 - 2023", "APC"], ["Bola Tinubu", ("depuis 2023", "since 2023"), "APC"]]},
        "src": [("Wikipédia, 10e Assemblée nationale", "https://en.wikipedia.org/wiki/10th_Nigerian_National_Assembly"), ("Présidence du Nigeria", "https://statehouse.gov.ng/")],
    },
    "parties": {
        "intro": ("Des partis souvent fondés sur des alliances de personnalités ; les changements d'étiquette sont fréquents.", "Parties are often built on alliances between personalities; defections are frequent."),
        "list": [
            (("Congrès de tous les progressistes", "All Progressives Congress"), "APC", ("Au pouvoir", "In power"), ("Né en 2013 d'une fusion de l'opposition ; renforcé en 2025-2026 par le ralliement de gouverneurs et d'élus du PDP.", "Born in 2013 from an opposition merger; strengthened in 2025-2026 by governors and lawmakers defecting from the PDP.")),
            (("Parti démocratique du peuple", "Peoples Democratic Party"), "PDP", ("Opposition", "Opposition"), ("Au pouvoir de 1999 à 2015, affaibli par les départs ; candidat : Sandy Onor.", "In power from 1999 to 2015, weakened by defections; candidate: Sandy Onor.")),
            (("Congrès démocratique africain", "African Democratic Congress"), "ADC", ("Coalition d'opposition", "Opposition coalition"), ("Choisi en 2025 comme véhicule commun d'opposants ; candidat : Atiku Abubakar, avec Rotimi Amaechi.", "Chosen in 2025 as a joint vehicle for opponents; candidate: Atiku Abubakar, with Rotimi Amaechi.")),
            (("Congrès national démocratique", "National Democratic Congress"), "NDC", ("Opposition", "Opposition"), ("Rejoint en 2026 par Peter Obi et Rabiu Kwankwaso.", "Joined in 2026 by Peter Obi and Rabiu Kwankwaso.")),
            (("Parti travailliste", "Labour Party"), "LP", ("Centre gauche", "Centre-left"), ("Porté par Peter Obi en 2023, affaibli par son départ.", "Carried by Peter Obi in 2023, weakened by his departure.")),
            (("Nouveau parti du peuple du Nigeria", "New Nigeria Peoples Party"), "NNPP", ("Populiste, ancré à Kano", "Populist, rooted in Kano"), ("Ancien parti de Rabiu Kwankwaso.", "Rabiu Kwankwaso's former party.")),
        ],
        "src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Nigerian_general_election")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The latest presidential election."),
        "list": [
            {"k": ("Présidentielle, 25 février 2023", "Presidential, 25 February 2023"), "h": ("Bola Tinubu élu", "Bola Tinubu elected"),
             "p": ("En % des voix, avec 27 % de participation, la plus faible depuis 1999. Les résultats ont été contestés jusqu'à la Cour suprême, qui les a confirmés.", "In % of votes, on 27% turnout, the lowest since 1999. The results were challenged up to the Supreme Court, which upheld them."),
             "bars": [("Bola Tinubu (APC)", 36.61), ("Atiku Abubakar (PDP)", 29.07), ("Peter Obi (LP)", 25.40), ("Rabiu Kwankwaso (NNPP)", 6.40)],
             "src": [("Wikipédia, d'après l'INEC", "https://en.wikipedia.org/wiki/2023_Nigerian_presidential_election")]},
        ],
        "systems": [
            {"k": ("Présidentielle", "Presidential"), "h": ("Majorité et répartition", "Plurality plus spread"), "p": ("Il faut arriver en tête et obtenir au moins 25 % des voix dans au moins 24 des 36 États (et à Abuja) ; sinon, second tour.", "A candidate must come first and win at least 25% in at least 24 of the 36 states (and Abuja); otherwise, a run-off.")},
            {"k": ("Assemblée nationale", "National Assembly"), "h": ("Scrutin majoritaire à un tour", "First-past-the-post"), "p": ("Dans 109 circonscriptions sénatoriales et 360 circonscriptions fédérales.", "In 109 senatorial districts and 360 federal constituencies.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'insécurité", "Insecurity"), ("Jihadistes de Boko Haram et de l'ISWAP dans le nord-est, bandits et enlèvements dans le nord-ouest, violences entre éleveurs et agriculteurs dans le centre.", "Boko Haram and ISWAP jihadists in the north-east, bandits and kidnappings in the north-west, herder-farmer violence in the centre.")),
            (("Le coût de la vie", "Cost of living"), ("La fin de la subvention aux carburants et la dévaluation du naira ont fait flamber les prix ; le gouvernement met en avant le retour des investisseurs.", "Ending the fuel subsidy and devaluing the naira sent prices soaring; the government points to investors returning.")),
            (("Le pétrole", "Oil"), ("Premier producteur d'Afrique subsaharienne ; la raffinerie Dangote doit réduire les importations de carburant.", "Sub-Saharan Africa's top producer; the Dangote refinery is meant to cut fuel imports.")),
            (("Les relations avec les États-Unis", "Relations with the United States"), ("Washington accuse le pays de ne pas protéger les chrétiens ; Abuja rejette l'accusation de persécution religieuse.", "Washington accuses the country of failing to protect Christians; Abuja rejects the charge of religious persecution.")),
            (("La crédibilité des élections", "Election credibility"), ("Faible participation et contestations en 2023 ; la loi de 2026 encadre la transmission électronique des résultats.", "Low turnout and disputes in 2023; the 2026 law governs electronic transmission of results.")),
        ],
        "src": [("International Crisis Group, Nigeria", "https://www.crisisgroup.org/africa/west-africa/nigeria"), ("Banque mondiale, Nigeria", "https://www.worldbank.org/en/country/nigeria/overview")],
    },
    "history": [
        ("1960", ("Indépendance vis-à-vis du Royaume-Uni.", "Independence from the United Kingdom.")),
        ("1966", ("Premiers coups d'État militaires.", "First military coups.")),
        ("1967", ("Guerre du Biafra (jusqu'en 1970).", "Biafran war (until 1970).")),
        ("1991", ("Abuja devient capitale.", "Abuja becomes the capital.")),
        ("1993", ("Annulation de la présidentielle ; dictature de Sani Abacha.", "Presidential election annulled; Sani Abacha's dictatorship.")),
        ("1999", ("Retour à la démocratie ; Obasanjo président.", "Return to democracy; Obasanjo president.")),
        ("2009", ("Début de l'insurrection de Boko Haram.", "Boko Haram insurgency begins.")),
        ("2015", ("Première alternance : Buhari bat Jonathan.", "First transfer of power: Buhari defeats Jonathan.")),
        ("2023", ("Élection de Bola Tinubu.", "Bola Tinubu elected.")),
    ],
    "lexicon": [
        (("Zonage", "Zoning"), ("Alternance non écrite de la présidence entre le nord et le sud.", "The unwritten rotation of the presidency between north and south.")),
        (("INEC", "INEC"), ("Independent National Electoral Commission, la commission électorale.", "Independent National Electoral Commission.")),
        (("Godfather", "Godfather"), ("Parrain politique qui finance et impose des candidats.", "A political patron who funds and imposes candidates.")),
        (("Japa", "Japa"), ("Mot yoruba pour l'émigration massive des jeunes diplômés.", "A Yoruba word for the mass emigration of young graduates.")),
    ],
    "sources": [
        (("Présidence du Nigeria", "State House Nigeria"), "https://statehouse.gov.ng/"),
        (("Commission électorale (INEC)", "Independent National Electoral Commission"), "https://inecnigeria.org/"),
        (("Premium Times", "Premium Times"), "https://www.premiumtimesng.com/"),
    ],
}
