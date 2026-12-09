"""Archè · Équateur / Ecuador. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, SECTIONS
from c_br import LATAM

D9 = ("9 décembre 2026", "9 December 2026")

EC = {
    "name": ("Équateur", "Ecuador"),
    "date": D9,
    "region": LATAM,
    "desc": ("La vie politique équatorienne en clair : le président Daniel Noboa, réélu en 2025, la lutte contre le crime organisé, l'Assemblée nationale, l'opposition corréiste et les élections locales du 29 novembre 2026. Archè, une création Nova Civic.",
             "Ecuadorian politics explained: President Daniel Noboa, re-elected in 2025, the fight against organised crime, the National Assembly, the Correísta opposition and the local elections of 29 November 2026. Archè, a Nova Civic creation."),
    "flag": ["#ffdd00", "#ffdd00", "#034ea2", "#ed1c24"],
    "lead": ("L'Équateur est une république présidentielle dont la vie politique oppose depuis vingt ans les partisans et les adversaires de l'ancien président de gauche Rafael Correa. Élu en 2023 pour finir le mandat de Guillermo Lasso, le jeune homme d'affaires Daniel Noboa a été réélu en 2025 face à la corréiste Luisa González. Il a fait de la guerre contre les gangs liés au narcotrafic sa priorité, avec l'état d'urgence, des couvre-feux et l'armée dans les rues. En novembre 2025, les électeurs ont pourtant rejeté par référendum ses quatre propositions, dont une nouvelle Constituante et l'ouverture du pays aux bases militaires étrangères. Aux élections locales de novembre 2026, son parti a gagné Guayaquil, tandis que le corréisme a gardé Quito.",
             "Ecuador is a presidential republic whose politics has for twenty years pitted supporters against opponents of former left-wing president Rafael Correa. Elected in 2023 to finish Guillermo Lasso's term, young businessman Daniel Noboa was re-elected in 2025 against Correísta Luisa González. He has made the war on drug-trafficking gangs his priority, with states of emergency, curfews and troops on the streets. In November 2025, however, voters rejected all four of his referendum proposals, including a new constituent assembly and opening the country to foreign military bases. In the November 2026 local elections, his party won Guayaquil, while the Correístas held Quito."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2008", "2008 constitution")),
        (("Président", "President"), ("Daniel Noboa (ADN)", "Daniel Noboa (ADN)"), ("Réélu le 13 avril 2025 avec 55,63 %", "Re-elected on 13 April 2025 with 55.63%")),
        (("Vice-présidente", "Vice President"), ("María José Pinto", "María José Pinto"), ("Depuis le 24 mai 2025", "Since 24 May 2025")),
        (("Parlement", "Parliament"), ("Assemblée nationale (151)", "National Assembly (151)"), ("Présidée par Niels Olsen (ADN)", "Chaired by Niels Olsen (ADN)")),
        (("Prochaine présidentielle", "Next presidential election"), ("Février 2029", "February 2029"), ("Mandat de quatre ans, une réélection possible", "Four-year term, one re-election allowed")),
        (("Vote", "Voting"), ("Obligatoire de 18 à 65 ans", "Compulsory from 18 to 65"), ("Facultatif dès 16 ans", "Optional from 16")),
        (("Capitale", "Capital"), ("Quito", "Quito"), ("Environ 18 millions d'habitants ; Guayaquil est la plus grande ville", "About 18 million people; Guayaquil is the largest city")),
        (("Monnaie", "Currency"), ("Dollar américain", "US dollar"), ("Depuis 2000", "Since 2000")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("Février 2029", "February 2029"), "h": ("Élections générales", "General election"), "p": ("Présidence et Assemblée nationale.", "Presidency and National Assembly.")},
        ],
        "next_src": [("Conseil national électoral (CNE)", "https://www.cne.gob.ec/")],
        "news": [
            {"d": ("29 novembre 2026", "29 November 2026"), "h": ("Élections locales anticipées", "Early local elections"), "p": ("Les Équatoriens élisent 23 préfets et plus de 220 maires. ADN, le parti de Noboa, gagne Guayaquil avec Cynthia Viteri ; le corréiste Pabel Muñoz est réélu à Quito. Selon les décomptes provisoires, l'alliance corréiste remporte davantage de mairies qu'ADN.", "Ecuadorians elect 23 prefects and more than 220 mayors. ADN, Noboa's party, wins Guayaquil with Cynthia Viteri; Correísta Pabel Muñoz is re-elected in Quito. According to provisional counts, the Correísta alliance wins more mayoralties than ADN."), "hot": True},
            {"d": ("23 octobre 2026", "23 October 2026"), "h": ("Luisa González en détention provisoire", "Luisa González remanded in custody"), "p": ("Un juge de Guayaquil place l'ancienne candidate présidentielle en détention dans une enquête pour blanchiment liée au financement de la campagne de 2023. Son parti dénonce une persécution politique.", "A Guayaquil judge remands the former presidential candidate in custody in a money-laundering investigation linked to the funding of the 2023 campaign. Her party denounces political persecution.")},
            {"d": ("Novembre 2026", "November 2026"), "h": ("Nouveaux couvre-feux", "New curfews"), "p": ("Le gouvernement impose des couvre-feux nocturnes dans plusieurs provinces côtières, les quatrièmes de l'année.", "The government imposes night-time curfews in several coastal provinces, the fourth of the year.")},
            {"d": ("16 novembre 2025", "16 November 2025"), "h": ("Le « non » l'emporte au référendum", "\"No\" wins the referendum"), "p": ("Les quatre questions du gouvernement sont rejetées, dont la convocation d'une Assemblée constituante (61,4 % de « non ») et l'autorisation des bases militaires étrangères.", "All four government questions are rejected, including calling a constituent assembly (61.4% \"no\") and allowing foreign military bases.")},
        ],
        "src": [("Primicias, résultats des élections locales", "https://www.primicias.ec/politica/elecciones/seccionales-adelantadas-2027/resultados-cne-alcaldias-cantones-correismo-adn-quito-guayaqui-138416/"),
                ("Vistazo, 2 décembre 2026", "https://www.vistazo.com/politica/2026-12-02-resultados-elecciones-ganadores-perdedores-seccionales-comicios-29-noviembre-balance-polarizado-MG11350286"),
                ("Teleamazonas, détention de Luisa González", "https://www.teleamazonas.com/actualidad/noticias/judicial/prision-preventiva-luisa-gonzalez-razones-dictar-medida-131222/"),
                ("El Comercio, référendum 2025", "https://www.elcomercio.com/elecciones/no-triunfa-cuatro-preguntas-referendum-consulta-ecuador/")],
    },
    "regime": {
        "intro": ("Un président fort, cinq pouvoirs dans la Constitution.", "A strong president, five branches in the constitution."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu au suffrage direct pour quatre ans ; il gouverne par décrets dans de nombreux domaines et peut déclarer l'état d'exception.", "Directly elected for four years; he governs by decree in many areas and can declare a state of emergency.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Chambre unique de 151 membres", "Single chamber of 151 members"), "p": ("Élue en même temps que le président. Elle vote les lois et peut destituer le président.", "Elected at the same time as the president. It passes laws and can remove the president.")},
            {"k": ("La « mort croisée »", "\"Mutual death\""), "h": ("Dissolution réciproque", "Mutual dissolution"), "p": ("Le président peut dissoudre l'Assemblée, et l'Assemblée peut le destituer ; dans les deux cas, des élections anticipées suivent. Lasso l'a utilisée en 2023.", "The president can dissolve the Assembly, and the Assembly can remove him; either way, early elections follow. Lasso used it in 2023.")},
            {"k": ("La Cour constitutionnelle", "The Constitutional Court"), "h": ("Contrôle des décrets", "Reviews decrees"), "p": ("Elle valide les états d'exception et les questions soumises à référendum.", "It approves states of emergency and referendum questions.")},
        ],
        "callout": ("La Constitution de 2008 crée deux pouvoirs supplémentaires : le pouvoir électoral (CNE) et le pouvoir de « transparence et contrôle social ».", "The 2008 constitution creates two additional branches: the electoral branch (CNE) and the \"transparency and social control\" branch."),
        "src": [("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/Ecuador_2021"), ("Assemblée nationale", "https://www.asambleanacional.gob.ec/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Président", "President"), "name": "Daniel Noboa", "photo": "Daniel Noboa",
             "text": ("Fils du magnat de la banane Álvaro Noboa, élu en 2023 à 35 ans. Sa politique de sécurité très dure est populaire mais critiquée par les défenseurs des droits humains.", "Son of banana magnate Álvaro Noboa, elected in 2023 at 35. His hard-line security policy is popular but criticised by human-rights groups."),
             "facts": [(("En fonction depuis", "In office since"), ("23 novembre 2023", "23 November 2023"))]},
            {"role": ("Vice-présidente", "Vice President"), "name": "María José Pinto", "photo": "María José Pinto",
             "text": ("Ancienne responsable de la lutte contre la malnutrition infantile.", "Formerly in charge of fighting child malnutrition."),
             "facts": [(("En fonction depuis", "In office since"), ("24 mai 2025", "24 May 2025"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Niels Olsen", ("Président de l'Assemblée nationale", "President of the National Assembly"), "ADN"),
            ("Luisa González", ("Présidente de Révolution citoyenne, en détention provisoire", "Leader of Citizen Revolution, in pre-trial detention"), "RC"),
        ],
        "src": [("Présidence de la République", "https://www.presidencia.gob.ec/"), ("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Ecuadorian_general_election")],
    },
    "parl": {
        "chambers": [
            {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 9 février 2025", "Elected on 9 February 2025"), "rows": 8, "maj": 76,
             "groups": [["RC", ("Révolution citoyenne", "Citizen Revolution"), 67, "#e4007c"], ["UP", ("Unité populaire", "Popular Unity"), 1, "#c62828"],
                        ["MUPP", ("Pachakutik", "Pachakutik"), 9, "#7cb342"], ["Autres", ("Autres et listes locales", "Others and local lists"), 4, "#9e9e9e"],
                        ["PSC", ("Parti social-chrétien", "Social Christian Party"), 4, "#fdd835"], ["ADN", ("Action démocratique nationale", "National Democratic Action"), 66, "#6a1b9a"]],
             "note": ("Sièges à l'élection. ADN a ensuite constitué une majorité avec des élus du PSC, de Pachakutik et des transfuges, qui a porté Niels Olsen à la présidence de l'Assemblée.", "Seats at the election. ADN then built a majority with members from PSC, Pachakutik and defectors, which elected Niels Olsen as Assembly president."),
             "src": [("Conseil national électoral", "https://www.cne.gob.ec/"), ("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Ecuadorian_general_election")]},
        ],
    },
    "parties": {
        "intro": ("Un paysage dominé par deux forces : le noboïsme et le corréisme.", "A landscape dominated by two forces: Noboa's movement and Correísmo."),
        "list": [
            (("Action démocratique nationale", "National Democratic Action"), "ADN", ("Centre droit", "Centre-right"), ("Parti du président Noboa, fondé en 2023.", "President Noboa's party, founded in 2023.")),
            (("Révolution citoyenne", "Citizen Revolution"), "RC", ("Gauche", "Left"), ("Mouvement de l'ancien président Rafael Correa, exilé en Belgique ; premier groupe à l'Assemblée.", "The movement of former president Rafael Correa, who lives in exile in Belgium; the largest group in the Assembly.")),
            (("Pachakutik", "Pachakutik"), "MUPP", ("Gauche indigéniste", "Indigenous left"), ("Bras politique du mouvement indigène (CONAIE).", "The political arm of the indigenous movement (CONAIE).")),
            (("Parti social-chrétien", "Social Christian Party"), "PSC", ("Droite", "Right"), ("Ancien parti dominant de Guayaquil, en net recul.", "Formerly dominant in Guayaquil, now much reduced.")),
        ],
        "src": [("Conseil national électoral", "https://www.cne.gob.ec/")],
    },
    "elections": {
        "intro": ("La présidentielle de 2025, revanche de 2023.", "The 2025 presidential election, a rematch of 2023."),
        "list": [
            {"k": ("Présidentielle, second tour, 13 avril 2025", "Presidential runoff, 13 April 2025"), "h": ("Noboa réélu", "Noboa re-elected"),
             "p": ("Au premier tour, Noboa (44,17 %) et González (44,00 %) étaient presque à égalité. Au second tour :", "In the first round, Noboa (44.17%) and González (44.00%) were almost level. In the runoff:"),
             "bars": [("Daniel Noboa", 55.63), ("Luisa González", 44.37)],
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Ecuadorian_general_election")]},
            {"k": ("Référendum, 16 novembre 2025", "Referendum, 16 November 2025"), "h": ("Quatre « non »", "Four \"no\" votes"),
             "p": ("Les électeurs rejettent les bases étrangères, la fin du financement public des partis, la réduction du nombre de députés et une Constituante.", "Voters reject foreign bases, ending public funding for parties, cutting the number of MPs and a constituent assembly."),
             "src": [("Primicias, résultats définitifs", "https://www.primicias.ec/politica/resultados-definitivos-consulta-popular-referendum-ecuador-cne-consejo-electoral-110793/")]},
        ],
        "systems": [
            {"k": ("Présidentielle", "Presidential election"), "h": ("Deux tours possibles", "Up to two rounds"), "p": ("Élu dès le premier tour avec plus de 50 %, ou 40 % et dix points d'avance.", "Elected in the first round with over 50%, or 40% and a ten-point lead.")},
            {"k": ("Assemblée", "Assembly"), "h": ("Proportionnelle", "Proportional"), "p": ("15 sièges nationaux, 130 provinciaux et 6 pour les Équatoriens de l'étranger.", "15 national seats, 130 provincial seats and 6 for Ecuadorians abroad.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'insécurité", "Insecurity"), ("Le pays est devenu une plaque tournante de la cocaïne ; le taux d'homicides est l'un des plus élevés d'Amérique latine.", "The country has become a cocaine hub; its homicide rate is among the highest in Latin America.")),
            (("Les libertés", "Civil liberties"), ("Les états d'exception répétés et le rôle de l'armée inquiètent les organisations de défense des droits.", "Repeated states of emergency and the army's role worry rights organisations.")),
            (("L'énergie", "Energy"), ("Des coupures d'électricité massives en 2024 ont révélé la dépendance aux barrages.", "Massive power cuts in 2024 exposed reliance on dams.")),
            (("L'économie", "The economy"), ("Programme avec le FMI et suppression de la subvention au diesel en 2025, qui a provoqué une grève nationale indigène.", "An IMF programme and the end of the diesel subsidy in 2025, which triggered a national indigenous strike.")),
        ],
        "src": [("Human Rights Watch, Équateur", "https://www.hrw.org/americas/ecuador"), ("InSight Crime, Équateur", "https://insightcrime.org/ecuador-organized-crime-news/")],
    },
    "history": [
        ("1830", ("Indépendance, après la dissolution de la Grande Colombie.", "Independence, after Gran Colombia breaks up.")),
        ("1979", ("Retour à la démocratie.", "Return to democracy.")),
        ("1997-2005", ("Trois présidents renversés par la rue ou le Congrès.", "Three presidents ousted by protests or Congress.")),
        ("2000", ("Adoption du dollar américain.", "The US dollar adopted.")),
        ("2007", ("Rafael Correa président (jusqu'en 2017).", "Rafael Correa president (until 2017).")),
        ("2008", ("Nouvelle Constitution.", "New constitution.")),
        ("2023", ("« Mort croisée » ; Daniel Noboa élu.", "\"Mutual death\"; Daniel Noboa elected.")),
        ("2024", ("« Conflit armé interne » déclaré contre les gangs.", "\"Internal armed conflict\" declared against gangs.")),
        ("2025", ("Noboa réélu ; référendum perdu.", "Noboa re-elected; referendum lost.")),
    ],
    "lexicon": [
        (("Corréisme", "Correísmo"), ("Courant politique fidèle à Rafael Correa, président de 2007 à 2017.", "The political current loyal to Rafael Correa, president from 2007 to 2017.")),
        (("Muerte cruzada", "Muerte cruzada"), ("« Mort croisée » : dissolution qui met fin à la fois au mandat du président et à celui de l'Assemblée.", "\"Mutual death\": a dissolution ending both the president's and the Assembly's terms.")),
        (("Consulta popular", "Consulta popular"), ("Consultation populaire, proche du référendum.", "A popular consultation, close to a referendum.")),
    ],
    "sources": [
        (("Conseil national électoral (CNE)", "National Electoral Council"), "https://www.cne.gob.ec/"),
        (("Assemblée nationale", "National Assembly"), "https://www.asambleanacional.gob.ec/"),
        (("Primicias", "Primicias"), "https://www.primicias.ec/"),
    ],
}
