"""Archè · Bolivie / Bolivia. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, SECTIONS
from c_br import LATAM

D9 = ("9 décembre 2026", "9 December 2026")

BO = {
    "name": ("Bolivie", "Bolivia"),
    "date": D9,
    "region": LATAM,
    "desc": ("La vie politique bolivienne en clair : le président Rodrigo Paz, élu en 2025 après vingt ans de domination du MAS, la crise économique, l'Assemblée législative plurinationale, les élections régionales de 2026 et les partis. Archè, une création Stoicism.",
             "Bolivian politics explained: President Rodrigo Paz, elected in 2025 after twenty years of MAS dominance, the economic crisis, the Plurinational Legislative Assembly, the 2026 regional elections and the parties. Archè, a Stoicism creation."),
    "flag": ["#d52b1e", "#f9e300", "#007934"],
    "lead": ("La Bolivie est un « État plurinational » présidentiel, dont la Constitution de 2008 reconnaît 36 peuples autochtones. De 2006 à 2025, le Mouvement vers le socialisme (MAS) d'Evo Morales puis de Luis Arce a dominé la vie politique. Divisé entre ces deux hommes et usé par une grave pénurie de dollars et de carburant, il s'est effondré aux élections d'août 2025, ne gardant que deux députés. Le centriste Rodrigo Paz, fils d'un ancien président, a été élu au second tour, le premier de l'histoire du pays, face à l'ancien président de droite Jorge « Tuto » Quiroga. Sa première année a été marquée par la fin des subventions aux carburants, des blocages, un gouvernement souvent remanié et un conflit ouvert avec son propre vice-président.",
             "Bolivia is a presidential \"plurinational state\" whose 2008 constitution recognises 36 indigenous peoples. From 2006 to 2025 the Movement for Socialism (MAS) of Evo Morales and then Luis Arce dominated politics. Split between the two men and worn down by severe dollar and fuel shortages, it collapsed in the August 2025 election, keeping just two deputies. Centrist Rodrigo Paz, the son of a former president, won the country's first-ever runoff against former right-wing president Jorge \"Tuto\" Quiroga. His first year was marked by the end of fuel subsidies, road blockades, frequent cabinet changes and an open conflict with his own vice president."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("« État plurinational » depuis la Constitution de 2009", "\"Plurinational state\" since the 2009 constitution")),
        (("Président", "President"), ("Rodrigo Paz (PDC)", "Rodrigo Paz (PDC)"), ("Depuis le 8 novembre 2025", "Since 8 November 2025")),
        (("Vice-président", "Vice President"), ("Edmand Lara", "Edmand Lara"), ("Ancien policier, en conflit avec le président", "A former police officer, at odds with the president")),
        (("Parlement", "Parliament"), ("Députés (130) et Sénat (36)", "Deputies (130) and Senate (36)"), ("Aucun parti n'a la majorité seul", "No party has a majority on its own")),
        (("Prochaines élections", "Next election"), ("2030", "2030"), ("Mandat de cinq ans", "Five-year term")),
        (("Capitales", "Capitals"), ("Sucre et La Paz", "Sucre and La Paz"), ("Sucre est la capitale constitutionnelle, La Paz le siège du gouvernement", "Sucre is the constitutional capital, La Paz the seat of government")),
        (("Population", "Population"), ("Environ 12 millions", "About 12 million"), ("Plus de 40 % se disent autochtones (recensement 2012)", "Over 40% identify as indigenous (2012 census)")),
        (("Ressources", "Resources"), ("Gaz, lithium, minerais", "Gas, lithium, minerals"), ("Parmi les premières réserves de lithium au monde", "Among the world's largest lithium reserves")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("2030", "2030"), "h": ("Élections générales", "General election"), "p": ("Présidence, vice-présidence et Assemblée législative plurinationale.", "Presidency, vice presidency and Plurinational Legislative Assembly.")},
        ],
        "next_src": [("Tribunal suprême électoral", "https://www.oep.org.bo/")],
        "news": [
            {"d": ("24 décembre 2026", "24 December 2026"), "h": ("Vers l'élection d'un procureur général", "Towards electing an attorney general"), "p": ("Une loi prévoit de le désigner dans les 90 jours.", "A law provides for the post to be filled within 90 days.")},
            {"d": ("8 novembre 2026", "8 November 2026"), "h": ("Un an de présidence Paz", "One year of the Paz presidency"), "p": ("Le gouvernement met en avant la stabilisation de l'économie ; l'opposition et la presse soulignent qu'aucune de ses grandes lois n'a été adoptée et que seuls cinq des quatorze ministres de départ sont encore en poste.", "The government highlights the stabilisation of the economy; the opposition and the press point out that none of its major laws has been passed and that only five of the fourteen original ministers are still in office."), "hot": True},
            {"d": ("Mars-avril 2026", "March-April 2026"), "h": ("Élections régionales", "Regional elections"), "p": ("Le camp présidentiel ne remporte que deux des neuf gouvernorats ; Libre, le parti de Tuto Quiroga, gagne Santa Cruz. Le MAS disparaît presque du paysage.", "The president's camp wins only two of the nine governorships; Libre, Tuto Quiroga's party, wins Santa Cruz. MAS all but disappears.")},
            {"d": ("Décembre 2025", "December 2025"), "h": ("Fin des subventions aux carburants", "Fuel subsidies end"), "p": ("Le gouvernement supprime la subvention à l'essence et au diesel, en place depuis vingt ans, et réduit les dépenses publiques, ce qui provoque des grèves et des blocages.", "The government ends the 20-year-old petrol and diesel subsidy and cuts public spending, sparking strikes and road blockades.")},
        ],
        "src": [("La Razón, 24 décembre 2026", "https://larazon.bo/economia-y-empresa/2026/12/24/paz-afirma-que-su-gestion-debe-resolver-el-futuro-del-pais-con-proyectos-e-inversiones/"), ("Correo del Sur, 7 novembre 2026", "https://correodelsur.com/politica/20261107/primer-ano-del-gobierno-de-rodrigo-paz-entre-ajustes-economicos-y-turbulencias-politicas.html"),
                ("Los Tiempos, 21 avril 2026", "https://www.lostiempos.com/actualidad/pais/20260421/subnacionales-dejan-nuevas-figuras-extincion-del-mas-reves-paz"),
                ("Diálogo Político", "https://dialogopolitico.org/agenda/analisis/rodrigo-paz-primer-ano-gobierno-bolivia/")],
    },
    "regime": {
        "intro": ("Un régime présidentiel avec quatre organes de l'État.", "A presidential system with four state organs."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Élu pour cinq ans", "Elected for five years"), "p": ("Chef de l'État et du gouvernement ; une seule réélection consécutive est permise.", "Head of state and government; only one consecutive re-election is allowed.")},
            {"k": ("L'Assemblée législative plurinationale", "Plurinational Legislative Assembly"), "h": ("Deux chambres", "Two chambers"), "p": ("130 députés (dont 7 sièges réservés aux peuples autochtones) et 36 sénateurs, quatre par département.", "130 deputies (including 7 seats reserved for indigenous peoples) and 36 senators, four per department.")},
            {"k": ("L'organe judiciaire", "The judicial organ"), "h": ("Juges élus", "Elected judges"), "p": ("Les juges des plus hautes cours sont élus au suffrage universel, une exception dans le monde.", "Judges of the highest courts are elected by popular vote, a rarity worldwide.")},
            {"k": ("L'organe électoral", "The electoral organ"), "h": ("Tribunal suprême électoral", "Supreme Electoral Tribunal"), "p": ("Il organise les élections et les référendums.", "It runs elections and referendums.")},
        ],
        "callout": ("En 2016, les Boliviens ont rejeté par référendum une nouvelle candidature d'Evo Morales ; une décision de justice la lui a ensuite permise en 2019, déclenchant la crise qui a mené à sa démission.", "In 2016 Bolivians rejected by referendum a new candidacy by Evo Morales; a court ruling then allowed it in 2019, triggering the crisis that led to his resignation."),
        "src": [("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/Bolivia_2009"), ("Organe électoral plurinational", "https://www.oep.org.bo/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Président", "President"), "name": "Rodrigo Paz", "photo": "Rodrigo Paz", "wp": "Rodrigo Paz Pereira",
             "text": ("Sénateur et ancien maire de Tarija, fils de l'ancien président Jaime Paz Zamora, né en exil en Espagne. Il promet un « capitalisme pour tous » et l'ouverture aux investisseurs.", "A senator and former mayor of Tarija, son of former president Jaime Paz Zamora, born in exile in Spain. He promises \"capitalism for all\" and openness to investors."),
             "facts": [(("En fonction depuis", "In office since"), ("8 novembre 2025", "8 November 2025"))]},
            {"role": ("Vice-président", "Vice President"), "name": "Edmand Lara", "photo": "Edmand Lara",
             "text": ("Ancien capitaine de police devenu célèbre en dénonçant la corruption sur les réseaux sociaux. Il critique ouvertement le président depuis les premières semaines du mandat.", "A former police captain who became famous by denouncing corruption on social media. He has openly criticised the president since the first weeks of the term."),
             "facts": [(("En fonction depuis", "In office since"), ("8 novembre 2025", "8 November 2025"))]},
        ],
        "list_h": ("Autres figures", "Other figures"),
        "list": [
            ("Jorge « Tuto » Quiroga", ("Chef de Libre, ancien président", "Libre leader, former president"), "Libre"),
            ("Samuel Doria Medina", ("Chef d'Unidad", "Unidad leader"), "Unidad"),
            ("Evo Morales", ("Ancien président, visé par un mandat d'arrêt", "Former president, subject to an arrest warrant"), ""),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Bolivian_general_election")],
    },
    "parl": {
        "chambers": [
            {"name": ("Chambre des députés", "Chamber of Deputies"), "meta": ("Élue le 17 août 2025", "Elected on 17 August 2025"), "rows": 7, "maj": 66,
             "groups": [["MAS", ("MAS-IPSP", "MAS-IPSP"), 2, "#1e88e5"], ["AP", ("Alianza Popular", "Alianza Popular"), 8, "#43a047"], ["BIA", ("Bia Yuqui (autochtone)", "Bia Yuqui (indigenous)"), 1, "#8d6e63"],
                        ["PDC", ("Parti démocrate-chrétien", "Christian Democratic Party"), 49, "#e53935"], ["Unidad", ("Unidad", "Unity"), 26, "#fb8c00"],
                        ["Sumate", ("APB Súmate", "APB Súmate"), 5, "#8e24aa"], ["Libre", ("Libre", "Libre"), 39, "#ab0d3c"]],
             "note": ("Le PDC et Unidad ont soutenu le gouvernement au début du mandat ; Libre vote au cas par cas. Ces alliances évoluent selon les textes.", "PDC and Unidad backed the government at the start of the term; Libre votes case by case. These alliances shift from bill to bill."),
             "src": [("Organe électoral plurinational", "https://www.oep.org.bo/"), ("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Bolivian_general_election")]},
            {"name": ("Sénat", "Senate"), "meta": ("Élu le 17 août 2025", "Elected on 17 August 2025"), "rows": 3, "maj": 19,
             "groups": [["PDC", ("Parti démocrate-chrétien", "Christian Democratic Party"), 16, "#e53935"], ["Unidad", ("Unidad", "Unity"), 7, "#fb8c00"],
                        ["Sumate", ("APB Súmate", "APB Súmate"), 1, "#8e24aa"], ["Libre", ("Libre", "Libre"), 12, "#ab0d3c"]],
             "note": ("Le MAS n'a plus aucun sénateur.", "MAS no longer has a single senator."),
             "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Bolivian_general_election")]},
        ],
    },
    "parties": {
        "intro": ("Un paysage recomposé après l'effondrement du MAS.", "A reshaped landscape after the collapse of MAS."),
        "list": [
            (("Parti démocrate-chrétien", "Christian Democratic Party"), "PDC", ("Centre", "Centre"), ("Parti du président Paz, premier à l'Assemblée.", "President Paz's party, the largest in the Assembly.")),
            (("Libre (Alliance libre)", "Libre (Free Alliance)"), "Libre", ("Droite", "Right"), ("Coalition de Jorge Quiroga, finaliste de la présidentielle.", "Jorge Quiroga's coalition, runner-up in the presidential election.")),
            (("Unidad", "Unity"), "Unidad", ("Centre droit", "Centre-right"), ("Alliance de l'entrepreneur Samuel Doria Medina.", "Businessman Samuel Doria Medina's alliance.")),
            (("Alianza Popular", "Alianza Popular"), "AP", ("Gauche", "Left"), ("Liste d'Andrónico Rodríguez, ancien dauphin d'Evo Morales.", "Andrónico Rodríguez's list, once seen as Evo Morales's heir.")),
            (("Mouvement vers le socialisme", "Movement for Socialism"), "MAS-IPSP", ("Gauche", "Left"), ("Au pouvoir de 2006 à 2025, réduit à deux députés.", "In power from 2006 to 2025, reduced to two deputies.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Bolivian_general_election")],
    },
    "elections": {
        "intro": ("Les élections de 2025, fin d'un cycle.", "The 2025 election, the end of an era."),
        "list": [
            {"k": ("Présidentielle, second tour, 19 octobre 2025", "Presidential runoff, 19 October 2025"), "h": ("Rodrigo Paz élu", "Rodrigo Paz elected"),
             "p": ("Premier second tour de l'histoire du pays. Participation : 85,3 %.", "The first runoff in the country's history. Turnout: 85.3%."),
             "bars": [("Rodrigo Paz", 54.96), ("Jorge Quiroga", 45.04)],
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Bolivian_general_election")]},
            {"k": ("Chambre des députés, 17 août 2025", "Chamber of Deputies, 17 August 2025"), "h": ("Le MAS s'effondre", "MAS collapses"),
             "p": ("Sièges obtenus, sur 130 :", "Seats won, out of 130:"),
             "stack": [("PDC", 49, "#e53935"), ("Libre", 39, "#ab0d3c"), ("Unidad", 26, "#fb8c00"), ("AP", 8, "#43a047"), ("Súmate", 5, "#8e24aa"), ("MAS", 2, "#1e88e5"), ("Bia Yuqui", 1, "#8d6e63")],
             "aria": ("Sièges à la Chambre des députés", "Seats in the Chamber of Deputies"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Bolivian_general_election")]},
        ],
        "systems": [
            {"k": ("Présidentielle", "Presidential election"), "h": ("Deux tours possibles", "Up to two rounds"), "p": ("Élu au premier tour avec plus de 50 %, ou 40 % et dix points d'avance.", "Elected in the first round with over 50%, or 40% and a ten-point lead.")},
            {"k": ("Députés", "Deputies"), "h": ("Système mixte", "Mixed system"), "p": ("Une partie est élue dans des circonscriptions, le reste à la proportionnelle par département ; le vote pour les listes est lié au vote présidentiel.", "Some are elected in single-member districts, the rest proportionally by department; the list vote is tied to the presidential vote.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La crise économique", "The economic crisis"), ("Pénurie de dollars, inflation et chute de la production de gaz depuis 2023.", "Dollar shortages, inflation and falling gas output since 2023.")),
            (("Les carburants", "Fuel"), ("La fin des subventions a fait monter les prix et provoqué des blocages.", "The end of subsidies pushed up prices and caused blockades.")),
            (("Evo Morales", "Evo Morales"), ("Retranché dans le Chapare, il est visé par un mandat d'arrêt dans une affaire de traite de mineure, qu'il conteste.", "Holed up in the Chapare, he faces an arrest warrant in a case involving the trafficking of a minor, which he disputes.")),
            (("Le lithium", "Lithium"), ("Les contrats signés avec des entreprises chinoise et russe font débat.", "Contracts signed with Chinese and Russian companies are disputed.")),
            (("La justice", "The judiciary"), ("Les élections judiciaires et l'indépendance des juges restent contestées.", "Judicial elections and judges' independence remain contested.")),
        ],
        "src": [("Correo del Sur", "https://correodelsur.com/"), ("Human Rights Watch, Bolivie", "https://www.hrw.org/americas/bolivia")],
    },
    "history": [
        ("1825", ("Indépendance ; le pays prend le nom de Simón Bolívar.", "Independence; the country is named after Simón Bolívar.")),
        ("1879-1884", ("Guerre du Pacifique : perte de l'accès à la mer.", "War of the Pacific: access to the sea lost.")),
        ("1952", ("Révolution nationale : suffrage universel et réforme agraire.", "National revolution: universal suffrage and land reform.")),
        ("1982", ("Retour à la démocratie.", "Return to democracy.")),
        ("2006", ("Evo Morales, premier président autochtone.", "Evo Morales, the first indigenous president.")),
        ("2009", ("Nouvelle Constitution de l'« État plurinational ».", "New constitution of the \"plurinational state\".")),
        ("2019", ("Élection contestée et démission de Morales.", "Disputed election and Morales's resignation.")),
        ("2020", ("Luis Arce (MAS) élu président.", "Luis Arce (MAS) elected president.")),
        ("2025", ("Rodrigo Paz élu : fin de vingt ans de MAS.", "Rodrigo Paz elected: end of twenty years of MAS.")),
    ],
    "lexicon": [
        (("État plurinational", "Plurinational state"), ("Notion de la Constitution de 2009 qui reconnaît plusieurs nations autochtones au sein de l'État.", "A notion in the 2009 constitution recognising several indigenous nations within the state.")),
        (("MAS-IPSP", "MAS-IPSP"), ("Mouvement vers le socialisme, né des syndicats de cultivateurs de coca.", "Movement for Socialism, born of coca growers' unions.")),
        (("Bloqueo", "Bloqueo"), ("Blocage de routes, moyen de protestation très répandu.", "Road blockade, a widespread form of protest.")),
    ],
    "sources": [
        (("Organe électoral plurinational", "Plurinational Electoral Organ"), "https://www.oep.org.bo/"),
        (("Vice-présidence (Assemblée)", "Vice Presidency (Assembly)"), "https://www.vicepresidencia.gob.bo/"),
        (("Correo del Sur", "Correo del Sur"), "https://correodelsur.com/"),
    ],
}
