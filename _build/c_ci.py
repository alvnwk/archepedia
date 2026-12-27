"""Archè · Côte d'Ivoire. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_bf import WAF

D12 = ("12 décembre 2026", "12 December 2026")

CI = {
    "name": ("Côte d'Ivoire", "Côte d'Ivoire"),
    "date": D12,
    "region": WAF,
    "desc": ("La vie politique ivoirienne en clair : le quatrième mandat d'Alassane Ouattara, le gouvernement Beugré Mambé, le RHDP majoritaire, l'opposition de Tidjane Thiam et Laurent Gbagbo et les enjeux. Archè, une création Stoicism.",
             "Ivorian politics explained: Alassane Ouattara's fourth term, the Beugré Mambé government, the ruling RHDP, the opposition of Tidjane Thiam and Laurent Gbagbo and the issues. Archè, a Stoicism creation."),
    "flag": ["#f77f00", "#ffffff", "#009e60"],
    "lead": ("La Côte d'Ivoire est une république présidentielle. Alassane Ouattara, au pouvoir depuis 2011, a été réélu pour un quatrième mandat le 25 octobre 2025, avec près de 90 % des voix, lors d'un scrutin dont les principaux opposants, Tidjane Thiam et Laurent Gbagbo, avaient été écartés. Son parti, le RHDP, a gardé la majorité aux législatives de décembre 2025, et Robert Beugré Mambé a été reconduit Premier ministre en janvier 2026.",
             "Côte d'Ivoire is a presidential republic. Alassane Ouattara, in power since 2011, was re-elected for a fourth term on 25 October 2025 with nearly 90% of the vote, in an election from which the main opposition figures, Tidjane Thiam and Laurent Gbagbo, had been excluded. His party, the RHDP, kept its majority in the December 2025 parliamentary election, and Robert Beugré Mambé was reappointed prime minister in January 2026."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2016", "2016 constitution")),
        (("Président", "President"), ("Alassane Ouattara (RHDP)", "Alassane Ouattara (RHDP)"), ("Depuis 2011, quatrième mandat", "Since 2011, fourth term")),
        (("Vice-président", "Vice President"), ("Tiémoko Meyliet Koné", "Tiémoko Meyliet Koné"), ("Depuis avril 2022", "Since April 2022")),
        (("Premier ministre", "Prime Minister"), ("Robert Beugré Mambé", "Robert Beugré Mambé"), ("Depuis octobre 2023, reconduit en 2026", "Since October 2023, reappointed in 2026")),
        (("Parlement", "Parliament"), ("Assemblée nationale et Sénat", "National Assembly and Senate"), ("Majorité RHDP", "RHDP majority")),
        (("Prochaine présidentielle", "Next presidential election"), ("Octobre 2030", "October 2030"), ("Mandat de cinq ans", "Five-year term")),
        (("Capitale", "Capital"), ("Yamoussoukro (Abidjan, capitale économique)", "Yamoussoukro (Abidjan, economic capital)"), ("Environ 32 millions d'habitants", "About 32 million people")),
        (("Économie", "Economy"), ("Premier producteur mondial de cacao", "World's largest cocoa producer"), ("Croissance d'environ 6 % par an", "Growth of about 6% a year")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Octobre 2030", "October 2030"), "h": ("Élection présidentielle", "Presidential election"), "p": ("La question de la succession d'Alassane Ouattara, né en 1942, domine la vie politique.", "The question of who will succeed Alassane Ouattara, born in 1942, dominates political life.")},
        ],
        "next_src": [("Commission électorale indépendante", "https://www.cei.ci/")],
        "news": [
            {"d": ("16 décembre 2026", "16 December 2026"), "h": ("Projet de nouveau Code électoral", "New electoral code planned"), "p": ("Le Conseil des ministres adopte un projet de loi organique portant Code électoral.", "The cabinet adopts a draft organic law on the electoral code.")},
            {"d": ("23 janvier 2026", "23 January 2026"), "h": ("Nouveau gouvernement", "New government"), "p": ("Robert Beugré Mambé forme un gouvernement de 34 membres ; Téné Birahima Ouattara, frère du président, devient vice-Premier ministre chargé de la Défense.", "Robert Beugré Mambé forms a 34-member government; Téné Birahima Ouattara, the president's brother, becomes deputy prime minister for defence.")},
            {"d": ("27 décembre 2025", "27 December 2025"), "h": ("Législatives", "Parliamentary election"), "p": ("Le RHDP conserve la majorité à l'Assemblée nationale.", "The RHDP keeps its majority in the National Assembly.")},
            {"d": ("25 octobre 2025", "25 October 2025"), "h": ("Quatrième mandat pour Ouattara", "Fourth term for Ouattara"), "p": ("Réélu dès le premier tour face à quatre candidats mineurs ; la candidature de Tidjane Thiam avait été rejetée pour une question de nationalité, celle de Laurent Gbagbo pour une condamnation.", "Re-elected in the first round against four minor candidates; Tidjane Thiam's candidacy had been rejected over a nationality issue, Laurent Gbagbo's over a conviction."), "hot": True},
        ],
        "src": [("Présidence ivoirienne", "https://www.presidence.ci/communiques-ministres/communique-du-conseil-des-ministres-du-mercredi-16-decembre-2026/"), ("Agence Ecofin", "https://www.agenceecofin.com/actualites/2401-135144-cote-d-ivoire-le-premier-ministre-robert-beugre-mambe-a-forme-un-nouveau-gouvernement"), ("Présidence de la République", "https://www.presidence.ci/")],
    },
    "regime": {
        "intro": ("Un régime présidentiel fort, avec un vice-président et un Premier ministre nommés.", "A strong presidential system, with an appointed vice president and prime minister."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État et de l'exécutif", "Head of state and of the executive"), "p": ("Élu pour cinq ans, rééligible une fois selon la Constitution de 2016 ; le Conseil constitutionnel a estimé que ce texte remettait le compteur à zéro.", "Elected for five years, re-electable once under the 2016 constitution; the Constitutional Council ruled that this text reset the count.")},
            {"k": ("Le vice-président", "The Vice President"), "h": ("Successeur désigné", "Designated successor"), "p": ("Nommé par le président avec l'accord du Parlement, il termine le mandat en cas de vacance.", "Appointed by the president with parliament's approval, he completes the term if the post falls vacant.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Nommé et révoqué par le président, il coordonne l'action du gouvernement.", "Appointed and dismissed by the president, he coordinates the government's work.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("L'Assemblée nationale, élue pour cinq ans, et le Sénat, dont un tiers des membres est nommé par le président.", "The National Assembly, elected for five years, and the Senate, a third of whose members are appointed by the president.")},
        ],
        "callout": ("La crise post-électorale de 2010-2011 a fait environ 3 000 morts ; elle reste la référence de toutes les inquiétudes à chaque élection.", "The 2010-2011 post-election crisis left about 3,000 dead; it remains the reference point for fears at every election."),
        "src": [("Constitution de 2016", "https://www.presidence.ci/"), ("Gouvernement de Côte d'Ivoire", "https://www.gouv.ci/gouvernement")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Alassane Ouattara", "photo": "Alassane Ouattara",
             "text": ("Économiste, ancien directeur adjoint du FMI et Premier ministre de Félix Houphouët-Boigny, il a pris le pouvoir à l'issue de la crise de 2011.", "An economist, former IMF deputy managing director and Félix Houphouët-Boigny's prime minister, he took power at the end of the 2011 crisis."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("Mai 2011", "May 2011"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Robert Beugré Mambé", "photo": "Robert Beugré Mambé",
             "text": ("Ancien gouverneur du district d'Abidjan, il a organisé la Coupe d'Afrique des nations 2024.", "A former governor of the Abidjan district, he organised the 2024 Africa Cup of Nations."),
             "facts": [(("En fonction depuis", "In office since"), ("17 octobre 2023", "17 October 2023"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Tiémoko Meyliet Koné", ("Vice-président", "Vice President"), "RHDP"),
            ("Téné Birahima Ouattara", ("Vice-Premier ministre, Défense", "Deputy Prime Minister, Defence"), "RHDP"),
        ],
        "table": {"h": ("Les présidents depuis l'indépendance", "Presidents since independence"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Félix Houphouët-Boigny", "1960 - 1993"], ["Henri Konan Bédié", "1993 - 1999"], ["Robert Guéï", "1999 - 2000"], ["Laurent Gbagbo", "2000 - 2011"], ["Alassane Ouattara", ("depuis 2011", "since 2011")]]},
        "src": [("Gouvernement de Côte d'Ivoire", "https://www.gouv.ci/gouvernement"), ("Wikipédia, gouvernement Beugré Mambé II", "https://fr.wikipedia.org/wiki/Gouvernement_Beugr%C3%A9_Mamb%C3%A9_II")],
    },
    "parties": {
        "intro": ("Trois forces héritières des grandes figures politiques du pays.", "Three forces descended from the country's great political figures."),
        "list": [
            (("Rassemblement des houphouëtistes pour la démocratie et la paix", "Rally of Houphouëtists for Democracy and Peace"), "RHDP", ("Au pouvoir, centre droit", "In power, centre-right"), ("Le parti d'Alassane Ouattara, majoritaire au Parlement.", "Alassane Ouattara's party, with a majority in parliament.")),
            (("Parti démocratique de Côte d'Ivoire", "Democratic Party of Côte d'Ivoire"), "PDCI-RDA", ("Opposition, centre droit", "Opposition, centre-right"), ("Ancien parti unique d'Houphouët-Boigny, présidé par Tidjane Thiam.", "Houphouët-Boigny's former single party, chaired by Tidjane Thiam.")),
            (("Parti des peuples africains - Côte d'Ivoire", "African Peoples' Party - Côte d'Ivoire"), "PPA-CI", ("Opposition, gauche", "Opposition, left"), ("Fondé en 2021 par Laurent Gbagbo, acquitté par la CPI.", "Founded in 2021 by Laurent Gbagbo, acquitted by the ICC.")),
        ],
        "src": [("Wikipédia, présidentielle 2025", "https://en.wikipedia.org/wiki/2025_Ivorian_presidential_election")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The last presidential election."),
        "list": [
            {"k": ("Présidentielle, 25 octobre 2025", "Presidential, 25 October 2025"), "h": ("Alassane Ouattara réélu", "Alassane Ouattara re-elected"),
             "p": ("Résultats provisoires de la Commission électorale indépendante ; participation d'environ 50 %.", "Provisional results from the Independent Electoral Commission; turnout of about 50%."),
             "bars": [("Alassane Ouattara", 89.77), ("Jean-Louis Billon", 3.09), ("Simone Ehivet Gbagbo", 2.42)],
             "aria": ("Résultats de la présidentielle de 2025", "2025 presidential results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Ivorian_presidential_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée nationale', 'National Assembly'), 'meta': ('Élue le 27 décembre 2025', 'Elected on 27 December 2025'), 'rows': 9, 'groups': [['FPI', ('Front populaire ivoirien', 'Ivorian Popular Front'), 1, '#1e3f99'], ['PDCI', ('PDCI-RDA', 'PDCI-RDA'), 32, '#0f7a3b'], ['Autres', ('Autres partis', 'Other parties'), 2, '#8d6e63'], ['Ind.', ('Indépendants', 'Independents'), 24, '#a7a9ac'], ['RHDP', ('Rassemblement des houphouëtistes', 'Rally of Houphouëtists'), 196, '#f28c28']], 'note': ("Le Sénat n'est pas représenté ici.", 'The Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Ivorian_parliamentary_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession", "The succession"), ("Aucun dauphin désigné pour l'après-Ouattara.", "No designated heir for after Ouattara.")),
            (("L'inclusion de l'opposition", "Including the opposition"), ("Exclusions de candidats et manifestations interdites en 2025.", "Candidates excluded and protests banned in 2025.")),
            (("Le cacao", "Cocoa"), ("Prix aux planteurs, déforestation et nouvelles règles européennes.", "Prices paid to farmers, deforestation and new EU rules.")),
            (("Le voisinage sahélien", "The Sahel next door"), ("Risque d'extension des attaques jihadistes au nord, accueil de réfugiés du Burkina et du Mali.", "Risk of jihadist attacks spreading to the north, refugees from Burkina and Mali.")),
            (("Les inégalités", "Inequality"), ("Forte croissance, mais pauvreté persistante dans les campagnes.", "Strong growth, but lasting rural poverty.")),
        ],
        "src": [("ICG, Côte d'Ivoire", "https://www.crisisgroup.org/africa/west-africa/cote-divoire")],
    },
    "history": [
        ("1960", ("Indépendance ; Félix Houphouët-Boigny président.", "Independence; Félix Houphouët-Boigny president.")),
        ("1990", ("Retour du multipartisme.", "Multiparty politics restored.")),
        ("1999", ("Premier coup d'État, du général Guéï.", "First coup, by General Guéï.")),
        ("2002", ("Rébellion et partition du pays en deux.", "Rebellion splits the country in two.")),
        ("2011", ("Crise post-électorale ; arrestation de Gbagbo, Ouattara au pouvoir.", "Post-election crisis; Gbagbo arrested, Ouattara takes power.")),
        ("2016", ("Nouvelle Constitution, création du Sénat et de la vice-présidence.", "New constitution creates the Senate and vice presidency.")),
        ("2025", ("Quatrième mandat d'Alassane Ouattara.", "Alassane Ouattara's fourth term.")),
    ],
    "lexicon": [
        (("Houphouëtisme", "Houphouëtism"), ("Héritage politique du père de l'indépendance, revendiqué par le RHDP comme par le PDCI.", "The political legacy of the father of independence, claimed by both the RHDP and the PDCI.")),
        (("Ivoirité", "Ivoirité"), ("Notion identitaire des années 1990 qui a servi à exclure des candidats.", "An identity concept of the 1990s used to exclude candidates.")),
        (("CEI", "CEI"), ("Commission électorale indépendante.", "Independent Electoral Commission.")),
    ],
    "sources": [
        (("Présidence de la République", "Presidency"), "https://www.presidence.ci/"),
        (("Gouvernement de Côte d'Ivoire", "Government of Côte d'Ivoire"), "https://www.gouv.ci/"),
        (("Agence Ecofin", "Agence Ecofin"), "https://www.agenceecofin.com/"),
        (("International Crisis Group", "International Crisis Group"), "https://www.crisisgroup.org/africa/west-africa/cote-divoire"),
    ],
}
