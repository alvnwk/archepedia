"""Archè · Uruguay. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D12 = ("12 décembre 2026", "12 December 2026")

UY = {
    "name": ("Uruguay", "Uruguay"),
    "date": D12,
    "region": LATAM,
    "desc": ("La vie politique uruguayenne en clair : le président Yamandú Orsi (Frente Amplio), un Parlement partagé, la Coalition républicaine dans l'opposition, le Mercosur et les enjeux. Archè, une création Nova Civic.",
             "Uruguayan politics explained: President Yamandú Orsi (Frente Amplio), a split parliament, the Republican Coalition in opposition, Mercosur and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ffffff", "#0038a8", "#fcd116"],
    "lead": ("L'Uruguay est une république présidentielle et l'une des démocraties les mieux classées du monde. Yamandú Orsi, du Frente Amplio (gauche), a battu Álvaro Delgado (Parti national) au second tour du 24 novembre 2024 et gouverne depuis le 1er mars 2025. Son camp a la majorité au Sénat, mais pas à la Chambre des représentants. En décembre 2026, il a présidé le sommet du Mercosur à Montevideo.",
             "Uruguay is a presidential republic and one of the world's best-rated democracies. Yamandú Orsi, of the left-wing Frente Amplio, beat Álvaro Delgado (National Party) in the run-off of 24 November 2024 and has governed since 1 March 2025. His camp has a majority in the Senate but not in the Chamber of Representatives. In December 2026, he chaired the Mercosur summit in Montevideo."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1967", "1967 constitution")),
        (("Président", "President"), ("Yamandú Orsi (Frente Amplio)", "Yamandú Orsi (Frente Amplio)"), ("Depuis le 1er mars 2025", "Since 1 March 2025")),
        (("Vice-présidente", "Vice President"), ("Carolina Cosse", "Carolina Cosse"), ("Préside le Sénat", "Presides over the Senate")),
        (("Sénat", "Senate"), ("30 sièges + la vice-présidente", "30 seats + the vice president"), ("Frente Amplio majoritaire (16)", "Frente Amplio majority (16)")),
        (("Chambre des représentants", "Chamber of Representatives"), ("99 sièges", "99 seats"), ("Frente Amplio 48, sans majorité", "Frente Amplio 48, no majority")),
        (("Prochaines élections", "Next election"), ("Octobre 2029", "October 2029"), ("Présidentielle et législatives", "Presidential and parliamentary")),
        (("Capitale", "Capital"), ("Montevideo", "Montevideo"), ("Environ 3,5 millions d'habitants", "About 3.5 million people")),
        (("Économie", "Economy"), ("Viande, soja, cellulose", "Beef, soy, pulp"), ("Électricité presque entièrement renouvelable", "Electricity almost entirely renewable")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Mai 2030", "May 2030"), "h": ("Élections départementales", "Departmental elections"), "p": ("Intendants et assemblées des 19 départements.", "Governors and assemblies of the 19 departments.")},
            {"d": ("Octobre 2029", "October 2029"), "h": ("Élections générales", "General election"), "p": ("Président (non rééligible immédiatement) et Parlement ; second tour en novembre si besoin.", "President (not immediately re-electable) and parliament; run-off in November if needed.")},
        ],
        "next_src": [("Cour électorale", "https://www.corteelectoral.gub.uy/")],
        "news": [
            {"d": ("Décembre 2026", "December 2026"), "h": ("Vers un ministère de la Justice", "Towards a Justice Ministry"), "p": ("Orsi confirme l'envoi au Parlement d'un projet de ministère de la Justice et des Droits humains, soutenu selon lui par les trois grands partis.", "Orsi confirms a bill to create a Ministry of Justice and Human Rights, which he says the three main parties support.")},
            {"d": ("4 décembre 2026", "4 December 2026"), "h": ("Sommet du Mercosur à Montevideo", "Mercosur summit in Montevideo"), "p": ("Orsi plaide pour un Mercosur « plus moderne » et ouvert au monde, puis passe la présidence tournante à l'Argentine.", "Orsi calls for a \"more modern\" Mercosur open to the world, then hands the rotating presidency to Argentina."), "hot": True},
            {"d": ("Fin 2026", "Late 2026"), "h": ("Censure rejetée", "Censure motion fails"), "p": ("La motion de l'opposition contre la ministre de la Santé Cristina Lustemberg échoue à l'Assemblée générale.", "The opposition's motion against health minister Cristina Lustemberg fails in the General Assembly.")},
        ],
        "src": [("la diaria", "https://ladiaria.com.uy/politica/articulo/2026/12/orsi-confirmo-que-el-gobierno-enviara-al-parlamento-el-proyecto-para-crear-un-ministerio-de-justicia/"), ("El Observador", "https://www.elobservador.com.uy/nacional/orsi-uruguay-cree-el-mercosur-uno-mas-moderno-mas-dinamico-y-abierto-al-mundo-n6066188")],
    },
    "regime": {
        "intro": ("Un régime présidentiel avec un Parlement fort et une démocratie directe vivante.", "A presidential system with a strong parliament and lively direct democracy."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour cinq ans, il ne peut pas se représenter immédiatement.", "Elected for five years, he cannot immediately run again.")},
            {"k": ("L'Assemblée générale", "The General Assembly"), "h": ("Deux chambres", "Two chambers"), "p": ("Sénat de 30 membres élus sur une liste nationale et Chambre de 99 représentants, tous à la proportionnelle.", "A 30-member Senate elected on a national list and a 99-member Chamber, all by proportional representation.")},
            {"k": ("La censure", "Censure"), "h": ("Contrôle des ministres", "Holding ministers to account"), "p": ("Le Parlement peut censurer un ministre à la majorité absolue des deux chambres réunies.", "Parliament can censure a minister by an absolute majority of both chambers sitting together.")},
            {"k": ("Le référendum", "Referendums"), "h": ("Démocratie directe", "Direct democracy"), "p": ("Les citoyens peuvent provoquer des référendums et des réformes constitutionnelles par pétition.", "Citizens can trigger referendums and constitutional reforms by petition.")},
        ],
        "callout": ("Le vote est obligatoire. Les partis présentent plusieurs listes internes (« sublemas »), une tradition du système électoral uruguayen.", "Voting is compulsory. Parties run several internal lists (\"sublemas\"), a tradition of Uruguay's electoral system."),
        "src": [("Parlement de l'Uruguay", "https://parlamento.gub.uy/"), ("Présidence", "https://www.gub.uy/presidencia/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Yamandú Orsi", "photo": "Yamandú Orsi",
             "text": ("Ancien professeur d'histoire et intendant du département de Canelones, proche de l'ancien président José Mujica.", "A former history teacher and governor of Canelones department, close to former president José Mujica."),
             "facts": [(("En fonction depuis", "In office since"), ("1er mars 2025", "1 March 2025"))]},
            {"role": ("Vice-présidente", "Vice President"), "name": "Carolina Cosse", "photo": "Carolina Cosse",
             "text": ("Ingénieure, ancienne maire de Montevideo et ministre de l'Industrie.", "An engineer, former mayor of Montevideo and industry minister."),
             "facts": [(("En fonction depuis", "In office since"), ("1er mars 2025", "1 March 2025"))]},
        ],
        "table": {"h": ("Les présidents depuis le retour de la démocratie", "Presidents since the return to democracy"), "head": [("Nom", "Name"), ("Parti", "Party"), ("Période", "Period")],
                  "rows": [["Julio María Sanguinetti", ("Colorado", "Colorado"), "1985 - 1990"], ["Luis Alberto Lacalle", ("National", "National"), "1990 - 1995"], ["Julio María Sanguinetti", ("Colorado", "Colorado"), "1995 - 2000"], ["Jorge Batlle", ("Colorado", "Colorado"), "2000 - 2005"], ["Tabaré Vázquez", "Frente Amplio", "2005 - 2010"], ["José Mujica", "Frente Amplio", "2010 - 2015"], ["Tabaré Vázquez", "Frente Amplio", "2015 - 2020"], ["Luis Lacalle Pou", ("National", "National"), "2020 - 2025"], ["Yamandú Orsi", "Frente Amplio", ("depuis 2025", "since 2025")]]},
        "src": [("Présidence de l'Uruguay", "https://www.gub.uy/presidencia/"), ("Wikipédia, Yamandú Orsi", "https://en.wikipedia.org/wiki/Yamand%C3%BA_Orsi")],
    },
    "parties": {
        "intro": ("La gauche unie face à une coalition de droite et de centre droit.", "A united left against a coalition of the right and centre-right."),
        "list": [
            (("Frente Amplio", "Broad Front"), "FA", ("Au pouvoir, gauche", "In power, left"), ("Coalition de gauche fondée en 1971.", "Left-wing coalition founded in 1971.")),
            (("Parti national", "National Party"), "PN", ("Opposition, centre droit", "Opposition, centre-right"), ("Les « Blancos », parti de Luis Lacalle Pou.", "The \"Blancos\", Luis Lacalle Pou's party.")),
            (("Parti colorado", "Colorado Party"), "PC", ("Opposition, centre droit", "Opposition, centre-right"), ("Parti historique, allié des Blancos dans la Coalition républicaine.", "A historic party, allied with the Blancos in the Republican Coalition.")),
            (("Identité souveraine", "Sovereign Identity"), "", ("Opposition, droite populiste", "Opposition, populist right"), ("Entré au Parlement en 2024.", "Entered parliament in 2024.")),
        ],
        "src": [("Cour électorale", "https://www.corteelectoral.gub.uy/")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The last presidential election."),
        "list": [
            {"k": ("Présidentielle, 24 novembre 2024 (second tour)", "Presidential, 24 November 2024 (run-off)"), "h": ("Yamandú Orsi élu", "Yamandú Orsi elected"),
             "p": ("Pourcentages des voix valables.", "Share of valid votes."),
             "bars": [("Yamandú Orsi (FA)", 52.0), ("Álvaro Delgado (PN)", 48.0)],
             "aria": ("Résultats du second tour de 2024", "2024 run-off results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Uruguayan_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des représentants', 'Chamber of Representatives'), 'meta': ('Élue le 27 octobre 2024', 'Elected on 27 October 2024'), 'rows': 5, 'groups': [['FA', ('Front large', 'Broad Front'), 48, '#2a52be'], ['PI', ('Parti indépendant', 'Independent Party'), 1, '#7b4ea3'], ['PC', ('Parti Colorado', 'Colorado Party'), 17, '#c8102e'], ['PN', ('Parti national', 'National Party'), 29, '#5dade2'], ['CA', ('Cabildo Abierto', 'Cabildo Abierto'), 2, '#e3a12a'], ['IS', ('Identité souveraine', 'Sovereign Identity'), 2, '#555555']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Chamber_of_Representatives_of_Uruguay')]},
        {'name': ('Sénat', 'Senate'), 'meta': ('Élu le 27 octobre 2024', 'Elected on 27 October 2024'), 'rows': 4, 'groups': [['FA', ('Front large', 'Broad Front'), 16, '#2a52be'], ['PC', ('Parti Colorado', 'Colorado Party'), 5, '#c8102e'], ['PN', ('Parti national', 'National Party'), 9, '#5dade2']], 'note': ('La vice-présidente de la République, Carolina Cosse, préside le Sénat et y vote.', 'The Vice-President, Carolina Cosse, presides over the Senate and votes in it.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Senate_of_Uruguay')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Hausse des homicides liés au narcotrafic.", "Rising drug-related homicides.")),
            (("Les finances publiques", "Public finances"), ("Déficit à réduire sans couper dans les dépenses sociales.", "A deficit to cut without slashing social spending.")),
            (("Le commerce", "Trade"), ("Accord Mercosur-UE, négociations avec l'AELE et Singapour.", "The Mercosur-EU deal, talks with EFTA and Singapore.")),
            (("La popularité du gouvernement", "Government popularity"), ("Selon Opción Consultores, environ un Uruguayen sur cinq approuve le gouvernement fin 2026.", "According to Opción Consultores, about one Uruguayan in five approved of the government in late 2026.")),
            (("La pauvreté infantile", "Child poverty"), ("Plus élevée que chez les adultes.", "Higher than among adults.")),
        ],
        "src": [("En Perspectiva", "https://enperspectiva.uy/en-perspectiva-programa/noticias-del-jueves-3-de-diciembre-de-2026/")],
    },
    "history": [
        ("1828", ("Indépendance, entre l'Argentine et le Brésil.", "Independence, between Argentina and Brazil.")),
        ("1903", ("Présidence de José Batlle y Ordóñez, bâtisseur de l'État-providence.", "Presidency of José Batlle y Ordóñez, builder of the welfare state.")),
        ("1973", ("Coup d'État et dictature civico-militaire.", "Coup and civic-military dictatorship.")),
        ("1985", ("Retour de la démocratie.", "Return to democracy.")),
        ("2005", ("Première victoire du Frente Amplio.", "First Frente Amplio victory.")),
        ("2025", ("Yamandú Orsi président.", "Yamandú Orsi president.")),
    ],
    "lexicon": [
        (("Blancos et Colorados", "Blancos and Colorados"), ("Les deux partis traditionnels, nés au XIXe siècle.", "The two traditional parties, born in the 19th century.")),
        (("Coalition républicaine", "Republican Coalition"), ("Alliance de l'opposition de droite et de centre droit.", "The alliance of the right and centre-right opposition.")),
        (("Intendant", "Intendente"), ("Chef élu d'un département.", "Elected head of a department.")),
    ],
    "sources": [
        (("Parlement de l'Uruguay", "Parliament of Uruguay"), "https://parlamento.gub.uy/"),
        (("Cour électorale", "Electoral Court"), "https://www.corteelectoral.gub.uy/"),
        (("la diaria", "la diaria"), "https://ladiaria.com.uy/"),
        (("El Observador", "El Observador"), "https://www.elobservador.com.uy/"),
    ],
}
