"""Archè · Guyana, Suriname, Groenland, Papouasie-Nouvelle-Guinée, Sahara occidental.
Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM
from c_au import OC
from c_dz import NAF

D16 = ("16 décembre 2026", "16 December 2026")
GOV_I = ("Les principales fonctions au 16 décembre 2026.", "The main offices on 16 December 2026.")
S = secs("lexique")

GY = {
    "name": ("Guyana", "Guyana"),
    "date": D16,
    "region": LATAM,
    "desc": ("La vie politique guyanienne en clair : le président Irfaan Ali, le Parti progressiste du peuple, le chef de l'opposition Azruddin Mohamed, le pétrole, l'Essequibo et les enjeux. Archè, une création Stoicism.",
             "Guyanese politics explained: President Irfaan Ali, the People's Progressive Party, opposition leader Azruddin Mohamed, oil, the Essequibo and the issues. Archè, a Stoicism creation."),
    "flag": ["#009e49", "#fcd116", "#ce1126"],
    "lead": ("Le Guyana, seul pays anglophone d'Amérique du Sud, connaît la croissance la plus rapide du monde grâce au pétrole découvert en mer en 2015. Le président Irfaan Ali, du Parti progressiste du peuple, a été réélu en septembre 2025. Le nouveau parti WIN de l'homme d'affaires Azruddin Mohamed est devenu la première force d'opposition ; son chef, visé par une demande d'extradition des États-Unis, a été arrêté en octobre 2026. Le Venezuela revendique la région de l'Essequibo, soit les deux tiers du territoire.",
             "Guyana, the only English-speaking country in South America, has the world's fastest-growing economy thanks to oil discovered offshore in 2015. President Irfaan Ali of the People's Progressive Party was re-elected in September 2025. Businessman Azruddin Mohamed's new WIN party became the main opposition force; its leader, sought for extradition by the United States, was arrested in October 2026. Venezuela claims the Essequibo region, two-thirds of the territory."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1980", "1980 constitution")),
        (("Président", "President"), ("Irfaan Ali (PPP/C)", "Irfaan Ali (PPP/C)"), ("Depuis le 2 août 2020 ; réélu en 2025", "Since 2 August 2020; re-elected in 2025")),
        (("Vice-président", "Vice-President"), ("Bharrat Jagdeo", "Bharrat Jagdeo"), ("Ancien président (1999-2011)", "Former president (1999-2011)")),
        (("Parlement", "Parliament"), ("Assemblée nationale (65)", "National Assembly (65)"), ("PPP/C : 36 sièges en 2025", "PPP/C: 36 seats in 2025")),
        (("Chef de l'opposition", "Opposition leader"), ("Azruddin Mohamed (WIN)", "Azruddin Mohamed (WIN)"), ("Depuis janvier 2026", "Since January 2026")),
        (("Capitale", "Capital"), ("Georgetown", "Georgetown"), ("Environ 830 000 habitants", "About 830,000 people")),
    ],
    "sections": S,
    "agenda": {
        "next": [
            {"d": ("4 janvier 2027", "4 January 2027"), "h": ("Reprise de l'audience d'extradition", "Extradition hearing resumes"), "p": ("La procédure demandée par les États-Unis contre Azruddin Mohamed et son père se poursuit.", "The proceedings sought by the United States against Azruddin Mohamed and his father continue.")},
{"d": ("2030", "2030"), "h": ("Élections générales", "General election"), "p": ("Le président est le chef de la liste arrivée en tête ; mandat de cinq ans, deux mandats au plus.", "The president is the head of the winning list; five-year term, two terms at most.")}],
        "next_src": [("Constitute Project", "https://www.constituteproject.org/constitution/Guyana_2016")],
        "news": [
            {"d": ("17 décembre 2026", "17 December 2026"), "h": ("Extradition : décision sur les frais de justice", "Extradition: ruling on legal costs"), "p": ("La Cour de justice des Caraïbes annule les frais mis à la charge d'Azruddin Mohamed et de son père ; la procédure d'extradition continue.", "The Caribbean Court of Justice cancels the costs orders against Azruddin Mohamed and his father; the extradition proceedings continue.")},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Arrestation du chef de l'opposition", "Opposition leader arrested"), "p": ("Azruddin Mohamed est arrêté après des coups de feu près du domicile d'un policier qui témoigne dans la procédure d'extradition demandée par les États-Unis, où il est inculpé de blanchiment et de fraude. Il conteste les accusations.", "Azruddin Mohamed is arrested after gunfire near the home of a police officer testifying in the extradition case sought by the United States, where he is charged with money laundering and fraud. He denies the charges."), "hot": True},
            {"d": ("Janvier 2026", "January 2026"), "h": ("Mohamed chef de l'opposition", "Mohamed becomes opposition leader"), "p": ("Élu sans opposition par les députés de l'opposition.", "Elected unopposed by the opposition members.")},
            {"d": ("1er septembre 2025", "1 September 2025"), "h": ("Irfaan Ali réélu", "Irfaan Ali re-elected"), "p": ("Le PPP/C obtient 36 des 65 sièges ; WIN, créé quelques mois plus tôt, devance l'ancienne opposition.", "The PPP/C wins 36 of the 65 seats; WIN, founded a few months earlier, overtakes the former opposition.")},
        ],
        "src": [("Guyana Chronicle, 19 décembre 2026", "https://guyanachronicle.com/2026/12/19/special-branch-head-completes-testimony-in-mohameds-extradition-hearing-case-adjourned-to-january-4/"), ("The Rio Times", "https://www.riotimesonline.com/guyana-ccj-wipes-legal-costs-orders-mohameds-extradition"), ("TimesLIVE (Reuters), octobre 2026", "https://www.timeslive.co.za/news/world/2026-10-15-guyanese-opposition-leader-arrested-after-gunfire-outside-top-cops-home/"), ("Newsroom Guyana", "https://newsroom.gy/2026/01/26/azruddin-mohamed-formally-declared-leader-of-the-opposition")],
    },
    "regime": {
        "intro": ("Un président issu des élections législatives.", "A president chosen through the parliamentary election."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Candidat en tête de la liste qui obtient le plus de voix ; il nomme un Premier ministre.", "The top candidate of the list with the most votes; appoints a prime minister.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("65 députés élus à la proportionnelle pour cinq ans.", "65 members elected by proportional representation for five years.")},
            {"k": ("Le chef de l'opposition", "The opposition leader"), "h": ("Fonction constitutionnelle", "A constitutional office"), "p": ("Consulté pour certaines nominations, dont celles de la commission électorale.", "Consulted on some appointments, including the electoral commission.")},
        ],
        "callout": ("La vie politique a longtemps suivi un clivage entre électeurs d'origine indienne et africaine.", "Politics has long followed a divide between voters of Indian and African descent."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Guyana_2016")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Président de la République", "President"), "name": "Irfaan Ali", "photo": "Irfaan Ali",
             "text": ("Urbaniste et ancien ministre du Logement, il gère la manne pétrolière depuis 2020.", "An urban planner and former housing minister, he has managed the oil boom since 2020."),
             "facts": [(("En fonction depuis", "In office since"), ("2 août 2020", "2 August 2020"))]},
            {"role": ("Chef de l'opposition", "Leader of the Opposition"), "name": "Azruddin Mohamed", "photo": "Azruddin Mohamed",
             "text": ("Homme d'affaires, fondateur de WIN en 2025 ; sanctionné par les États-Unis en 2024 et inculpé en Floride.", "A businessman who founded WIN in 2025; sanctioned by the United States in 2024 and indicted in Florida."),
             "facts": [(("Chef de l'opposition depuis", "Opposition leader since"), ("Janvier 2026", "January 2026"))]},
        ],
        "src": [("Wikipédia, Azruddin Mohamed", "https://en.wikipedia.org/wiki/Azruddin_Mohamed")],
    },
    "parties": {
        "intro": ("Un parti au pouvoir et une opposition recomposée.", "A ruling party and a reshaped opposition."),
        "list": [
            (("Parti progressiste du peuple/Civique", "People's Progressive Party/Civic"), "PPP/C", ("Centre gauche", "Centre-left"), ("Au pouvoir depuis 2020.", "In power since 2020.")),
            (("Nous investissons dans la nation", "We Invest in Nationhood"), "WIN", ("Populiste", "Populist"), ("Fondé en 2025 par Azruddin Mohamed.", "Founded in 2025 by Azruddin Mohamed.")),
            (("Partenariat pour l'unité nationale", "A Partnership for National Unity"), "APNU", ("Centre", "Centre"), ("Au pouvoir de 2015 à 2020.", "In power from 2015 to 2020.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Guyanese_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Élections générales, 1er septembre 2025", "General election, 1 September 2025"), "h": ("Le PPP/C reconduit", "PPP/C returned"), "p": ("Sièges à l'Assemblée nationale.", "Seats in the National Assembly."),
             "bars": [("PPP/C", 36), ("WIN", 16), ("APNU", 12), ("FGM", 1)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Guyanese_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée nationale', 'National Assembly'), 'meta': ('Élue le 1er septembre 2025', 'Elected on 1 September 2025'), 'rows': 5, 'groups': [['PPP/C', ('Parti progressiste du peuple/Civique', "People's Progressive Party/Civic"), 36, '#d71920'], ['FGM', ('Forward Guyana Movement', 'Forward Guyana Movement'), 1, '#7b4ea3'], ['APNU', ("Partenariat pour l'unité nationale", 'A Partnership for National Unity'), 12, '#2e7d32'], ['WIN', ('We Invest in Nationhood', 'We Invest in Nationhood'), 16, '#1e5bc6']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Guyanese_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le pétrole", "Oil"), ("Production en forte hausse ; débat sur le partage des revenus et le contrat avec ExxonMobil.", "Production rising fast; debate over how revenue is shared and over the ExxonMobil contract.")),
            (("L'Essequibo", "The Essequibo"), ("Le Venezuela revendique la région ; la Cour internationale de justice examine l'affaire.", "Venezuela claims the region; the International Court of Justice is examining the case.")),
            (("La justice et l'opposition", "Justice and the opposition"), ("La procédure d'extradition visant le chef de l'opposition divise le pays.", "The extradition case against the opposition leader divides the country.")),
        ],
        "src": [("Cour internationale de justice", "https://www.icj-cij.org/case/171")],
    },
    "history": [
        ("1966", ("Indépendance vis-à-vis du Royaume-Uni.", "Independence from the United Kingdom.")),
        ("1970", ("République coopérative.", "Cooperative republic.")),
        ("1992", ("Premières élections jugées libres depuis l'indépendance.", "First elections judged free since independence.")),
        ("2015", ("Découverte de pétrole en mer.", "Offshore oil discovered.")),
        ("2020", ("Irfaan Ali président après une longue crise électorale.", "Irfaan Ali becomes president after a long electoral crisis.")),
    ],
    "sources": [
        (("Parlement du Guyana", "Parliament of Guyana"), "https://parliament.gov.gy/"),
        (("Commission électorale", "Guyana Elections Commission"), "https://gecom.org.gy/"),
    ],
}

SR = {
    "name": ("Suriname", "Suriname"),
    "date": D16,
    "region": LATAM,
    "desc": ("La vie politique surinamaise en clair : la présidente Jennifer Geerlings-Simons, le Parti national démocratique, l'Assemblée nationale, le pétrole et les enjeux. Archè, une création Stoicism.",
             "Surinamese politics explained: President Jennifer Geerlings-Simons, the National Democratic Party, the National Assembly, oil and the issues. Archè, a Stoicism creation."),
    "flag": ["#377e3f", "#b40a2d", "#ecc81d"],
    "lead": ("Le Suriname, ancienne colonie néerlandaise, est une république où le président est élu par l'Assemblée nationale. Jennifer Geerlings-Simons, du Parti national démocratique, est devenue en juillet 2025 la première femme à diriger le pays, à la tête d'une coalition formée après les élections de mai 2025. Le pays attend le début de la production pétrolière en mer, prévue en 2028.",
             "Suriname, a former Dutch colony, is a republic where the president is elected by the National Assembly. Jennifer Geerlings-Simons of the National Democratic Party became the first woman to lead the country in July 2025, heading a coalition formed after the May 2025 election. The country awaits the start of offshore oil production, expected in 2028."),
    "facts": [
        (("Régime", "System"), ("République, président élu par le Parlement", "Republic, president elected by parliament"), ("Constitution de 1987", "1987 constitution")),
        (("Présidente", "President"), ("Jennifer Geerlings-Simons (NDP)", "Jennifer Geerlings-Simons (NDP)"), ("Depuis le 16 juillet 2025", "Since 16 July 2025")),
        (("Vice-président", "Vice-President"), ("Gregory Rusland (NPS)", "Gregory Rusland (NPS)"), ("Depuis juillet 2025", "Since July 2025")),
        (("Parlement", "Parliament"), ("Assemblée nationale (51)", "National Assembly (51)"), ("NDP : 18 sièges en 2025", "NDP: 18 seats in 2025")),
        (("Capitale", "Capital"), ("Paramaribo", "Paramaribo"), ("Environ 620 000 habitants", "About 620,000 people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Mai 2030", "May 2030"), "h": ("Élections législatives", "Parliamentary election"), "p": ("L'Assemblée élue choisit ensuite le président à la majorité des deux tiers.", "The elected Assembly then chooses the president by a two-thirds majority.")}],
        "next_src": [("Constitute Project", "https://www.constituteproject.org/constitution/Surinam_1992")],
        "news": [
            {"d": ("14 décembre 2026", "14 December 2026"), "h": ("Protestation contre le Guyana", "Protest to Guyana"), "p": ("Le Suriname remet une note de protestation après une visite présumée du président guyanien dans la région disputée de Tigri.", "Suriname sends a protest note over an alleged visit by Guyana's president to the disputed Tigri area.")},
            {"d": ("Mars 2026", "March 2026"), "h": ("Prix des carburants", "Fuel prices"), "p": ("Le gouvernement ajuste les prix à la pompe après consultation des compagnies pétrolières.", "The government adjusts pump prices after consulting oil companies.")},
            {"d": ("6 juillet 2025", "6 July 2025"), "h": ("Première femme présidente", "First woman president"), "p": ("L'Assemblée élit Jennifer Geerlings-Simons, soutenue par une coalition de six partis.", "The Assembly elects Jennifer Geerlings-Simons, backed by a six-party coalition."), "hot": True},
        ],
        "src": [("Suriname Herald, 18 décembre 2026", "https://www.srherald.com/suriname/2026/12/18/president-simons-geeft-geen-duidelijk-antwoord-over-prioriteit-tigri/"), ("Al Jazeera, juillet 2025", "https://www.aljazeera.com/economy/2025/7/7/suriname-elects-first-female-president-amid-economic-uncertainty"), ("Gouvernement du Suriname", "https://gov.sr/")],
    },
    "regime": {
        "intro": ("Un président choisi par le Parlement.", "A president chosen by parliament."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour cinq ans par l'Assemblée nationale à la majorité des deux tiers, à défaut par une Assemblée populaire élargie.", "Elected for five years by the National Assembly by a two-thirds majority, or else by a wider People's Assembly.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("51 députés élus à la proportionnelle.", "51 members elected by proportional representation.")},
            {"k": ("Le vice-président", "The vice-president"), "h": ("Gère les affaires courantes", "Runs day-to-day government"), "p": ("Il dirige le conseil des ministres au quotidien.", "Chairs the council of ministers day to day.")},
        ],
        "callout": ("Le pays a connu deux coups d'État, en 1980 et 1990, menés par Dési Bouterse, élu président en 2010 et mort en 2024.", "The country went through two coups, in 1980 and 1990, led by Dési Bouterse, who was elected president in 2010 and died in 2024."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Surinam_1992")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Présidente de la République", "President"), "name": "Jennifer Geerlings-Simons", "photo": "Jennifer Geerlings-Simons",
             "text": ("Médecin, ancienne présidente de l'Assemblée nationale (2010-2020), cheffe du NDP.", "A physician, former speaker of the National Assembly (2010-2020) and NDP leader."),
             "facts": [(("En fonction depuis", "In office since"), ("16 juillet 2025", "16 July 2025"))]},
        ],
        "src": [("Wikipédia, Jennifer Geerlings-Simons", "https://en.wikipedia.org/wiki/Jennifer_Geerlings-Simons")],
    },
    "parties": {
        "intro": ("Des partis souvent liés aux communautés.", "Parties often tied to communities."),
        "list": [
            (("Parti national démocratique", "National Democratic Party"), "NDP", ("Centre gauche", "Centre-left"), ("Fondé par Dési Bouterse, au pouvoir depuis 2025.", "Founded by Dési Bouterse, in power since 2025.")),
            (("Parti de la réforme progressiste", "Progressive Reform Party"), "VHP", ("Centre", "Centre"), ("Parti de l'ancien président Chan Santokhi, au pouvoir de 2020 à 2025.", "Former president Chan Santokhi's party, in power from 2020 to 2025.")),
            (("Parti national du Suriname", "National Party of Suriname"), "NPS", ("Centre", "Centre"), ("Membre de la coalition, vice-présidence.", "Coalition member, holds the vice-presidency.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Surinamese_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 25 mai 2025", "General election, 25 May 2025"), "h": ("Le NDP de justesse en tête", "NDP narrowly ahead"), "p": ("Sièges à l'Assemblée nationale.", "Seats in the National Assembly."),
             "bars": [("NDP", 18), ("VHP", 17), ("Autres partis", 16)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Surinamese_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée nationale', 'National Assembly'), 'meta': ('Élue le 25 mai 2025', 'Elected on 25 May 2025'), 'rows': 5, 'groups': [['NDP', ('Parti national démocratique', 'National Democratic Party'), 18, '#2e7d32'], ['ABOP', ('ABOP', 'ABOP'), 6, '#f39200'], ['NPS', ('Parti national du Suriname', 'National Party of Suriname'), 6, '#1b5e20'], ['Autres', ('PL, BEP, A20', 'PL, BEP, A20'), 4, '#8d6e63'], ['VHP', ('Parti progressiste de la réforme', 'Progressive Reform Party'), 17, '#ef6c00']], 'note': ("Le NDP gouverne avec l'ABOP, le NPS et les petits partis ; le VHP est dans l'opposition.", 'The NDP governs with ABOP, the NPS and the small parties; the VHP is in opposition.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/National_Assembly_(Suriname)')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le pétrole", "Oil"), ("Le gisement exploité par TotalEnergies doit entrer en production en 2028 ; la présidente promet que la richesse profitera à tous.", "The field operated by TotalEnergies is due to start production in 2028; the president promises the wealth will benefit everyone.")),
            (("La dette", "Debt"), ("Sortie d'une grave crise financière avec l'aide du FMI.", "Emerging from a severe financial crisis with IMF support.")),
            (("La forêt", "The forest"), ("Plus de 90 % du territoire est couvert de forêt.", "More than 90 % of the land is forest.")),
        ],
        "src": [("Bloomberg", "https://www.bloomberg.com/news/articles/2025-07-06/suriname-s-president-vows-to-make-oil-wealth-available-to-all")],
    },
    "history": [
        ("1667", ("Le territoire passe aux Pays-Bas.", "The territory passes to the Netherlands.")),
        ("1975", ("Indépendance.", "Independence.")),
        ("1980", ("Coup d'État de Dési Bouterse.", "Dési Bouterse's coup.")),
        ("1987", ("Nouvelle Constitution et retour à un régime civil.", "New constitution and return to civilian rule.")),
        ("2025", ("Jennifer Geerlings-Simons présidente.", "Jennifer Geerlings-Simons becomes president.")),
    ],
    "sources": [
        (("Gouvernement du Suriname", "Government of Suriname"), "https://gov.sr/"),
        (("IDEA, Suriname", "IDEA, Suriname"), "https://www.idea.int/democracytracker/report/suriname/july-2025"),
    ],
}

GL = {
    "name": ("Groenland", "Greenland"),
    "date": D16,
    "region": ("Arctique, royaume de Danemark", "Arctic, Kingdom of Denmark"),
    "desc": ("La vie politique groenlandaise en clair : le Premier ministre Jens-Frederik Nielsen, l'autonomie au sein du royaume de Danemark, les pressions des États-Unis, l'indépendance et les enjeux. Archè, une création Stoicism.",
             "Greenlandic politics explained: Prime Minister Jens-Frederik Nielsen, self-rule within the Kingdom of Denmark, pressure from the United States, independence and the issues. Archè, a Stoicism creation."),
    "flag": ["#ffffff", "#d00c33", "#ffffff"],
    "lead": ("Le Groenland, plus grande île du monde, est un territoire autonome du royaume de Danemark, peuplé d'environ 57 000 habitants, en grande majorité inuits. Son gouvernement gère la plupart des affaires intérieures ; Copenhague garde la défense et la politique étrangère. Depuis avril 2025, le Premier ministre Jens-Frederik Nielsen, du parti Demokraatit, dirige une large coalition. Les déclarations de Donald Trump sur une prise de contrôle de l'île ont dominé la vie politique ; en novembre 2026, le Parlement groenlandais a approuvé un accord de sécurité avec les États-Unis et le Danemark.",
             "Greenland, the world's largest island, is a self-governing territory of the Kingdom of Denmark with about 57,000 people, most of them Inuit. Its government runs most domestic affairs; Copenhagen keeps defence and foreign policy. Since April 2025, Prime Minister Jens-Frederik Nielsen of the Demokraatit party has led a broad coalition. Donald Trump's statements about taking control of the island have dominated politics; in November 2026, Greenland's parliament approved a security agreement with the United States and Denmark."),
    "facts": [
        (("Statut", "Status"), ("Territoire autonome du royaume de Danemark", "Self-governing territory of the Kingdom of Denmark"), ("Loi sur l'autonomie de 2009", "2009 Self-Government Act")),
        (("Chef de l'État", "Head of state"), ("Le roi Frédéric X", "King Frederik X"), ("Représenté par un haut-commissaire danois", "Represented by a Danish high commissioner")),
        (("Premier ministre", "Prime Minister"), ("Jens-Frederik Nielsen (Demokraatit)", "Jens-Frederik Nielsen (Demokraatit)"), ("Depuis le 7 avril 2025", "Since 7 April 2025")),
        (("Parlement", "Parliament"), ("Inatsisartut (31)", "Inatsisartut (31)"), ("Demokraatit : 10 sièges en 2025", "Demokraatit: 10 seats in 2025")),
        (("Au Danemark", "In Denmark"), ("2 députés au Folketing", "2 members of the Folketing"), ("Le Parlement danois", "The Danish parliament")),
        (("Capitale", "Capital"), ("Nuuk", "Nuuk"), ("Environ 57 000 habitants sur l'île", "About 57,000 people on the island")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Au plus tard en 2029", "By 2029"), "h": ("Élections à l'Inatsisartut", "Inatsisartut election"), "p": ("Le Parlement groenlandais est élu pour quatre ans.", "Greenland's parliament is elected for four years.")}],
        "next_src": [("Inatsisartut", "https://ina.gl/")],
        "news": [
            {"d": ("21 décembre 2026", "21 December 2026"), "h": ("Un plan en cas de capture du Premier ministre", "A plan in case the Prime Minister was seized"), "p": ("Jens-Frederik Nielsen dit que son gouvernement s'était préparé à son éventuelle capture par les États-Unis, après celle de Nicolás Maduro en janvier. Un responsable américain juge ces propos absurdes.", "Jens-Frederik Nielsen says his government had prepared for his possible capture by the United States, after that of Nicolás Maduro in January. A US official calls the remarks absurd."), "hot": True},
            {"d": ("9 décembre 2026", "9 December 2026"), "h": ("« Les Groenlandais ne veulent pas être Américains »", "\"Greenlanders do not want to be American\""), "p": ("Jens-Frederik Nielsen affirme que des tentatives d'influence américaine se poursuivent et que Copenhague est prêt à renégocier la loi sur l'autonomie.", "Jens-Frederik Nielsen says US influence efforts continue and that Copenhagen is willing to renegotiate the self-rule law.")},
            {"d": ("3 novembre 2026", "3 November 2026"), "h": ("Accord de sécurité approuvé", "Security agreement approved"), "p": ("L'Inatsisartut approuve un accord avec les États-Unis et le Danemark ; le Groenland reste sous souveraineté danoise, et l'accord continuerait de s'appliquer en cas d'indépendance.", "The Inatsisartut approves an agreement with the United States and Denmark; Greenland remains under Danish sovereignty, and the deal would still apply if it became independent."), "hot": True},
            {"d": ("Janvier 2026", "January 2026"), "h": ("« Nous choisissons le Danemark »", "\"We choose Denmark\""), "p": ("Face aux pressions de Washington, le Premier ministre déclare à Copenhague que le Groenland choisit le Danemark plutôt que les États-Unis.", "Facing pressure from Washington, the prime minister says in Copenhagen that Greenland chooses Denmark over the United States.")},
        ],
        "src": [("ABC News (Australie), 22 décembre 2026", "https://www.abc.net.au/news/2026-12-22/greenland-prepared-for-us-to-capture-its-prime-minister/107526626"), ("The Star (Reuters), 10 décembre 2026", "https://www.thestar.com.my/news/world/2026/12/10/greenland-prefers-denmark-ties-over-us-but-pm-says-he-cannot-rule-out-us-influence-efforts"), ("Al Jazeera, 3 novembre 2026", "https://aljazeera.com/news/2026/11/3/greenland-parliament-approves-security-deal-with-us-denmark"), ("Irish Times", "https://www.irishtimes.com/world/europe/2026/01/15/greenland-unity-frays-as-denmark-resists-us-push-for-arctic-control")],
    },
    "regime": {
        "intro": ("Une large autonomie au sein du royaume.", "Broad self-rule within the kingdom."),
        "cards": [
            {"k": ("Le Naalakkersuisut", "The Naalakkersuisut"), "h": ("Gouvernement", "Government"), "p": ("Dirigé par un Premier ministre élu par le Parlement ; il gère l'éducation, la santé, la pêche et les ressources minières.", "Led by a prime minister elected by parliament; runs education, health, fisheries and mineral resources.")},
            {"k": ("L'Inatsisartut", "The Inatsisartut"), "h": ("Parlement", "Parliament"), "p": ("31 députés élus à la proportionnelle pour quatre ans.", "31 members elected by proportional representation for four years.")},
            {"k": ("Le Danemark", "Denmark"), "h": ("Défense et diplomatie", "Defence and diplomacy"), "p": ("Copenhague garde la défense, la politique étrangère et la monnaie, et verse une subvention annuelle.", "Copenhagen keeps defence, foreign policy and currency, and pays an annual grant.")},
        ],
        "callout": ("La loi de 2009 reconnaît au peuple groenlandais le droit à l'indépendance, qui devrait être approuvée par référendum puis par le Parlement danois.", "The 2009 law recognises the Greenlandic people's right to independence, which would need approval by referendum and then by the Danish parliament."),
        "src": [("Gouvernement du Groenland", "https://naalakkersuisut.gl/"), ("eNCA, explication", "https://www.enca.com/opinion/greenlands-road-independence-explained")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Jens-Frederik Nielsen", "photo": "Jens-Frederik Nielsen",
             "text": ("Ancien champion de badminton et ministre de l'Industrie, chef de Demokraatit ; plus jeune Premier ministre du Groenland.", "A former badminton champion and industry minister, leader of Demokraatit; Greenland's youngest prime minister."),
             "facts": [(("En fonction depuis", "In office since"), ("7 avril 2025", "7 April 2025"))]},
        ],
        "src": [("CIDOB, portrait", "https://www.cidob.org/ca/lider-politico/jens-frederik-nielsen")],
    },
    "parties": {
        "intro": ("Tous les partis souhaitent l'indépendance à terme ; ils divergent sur le rythme.", "All parties want independence eventually; they differ on the pace."),
        "list": [
            (("Demokraatit", "Demokraatit"), "D", ("Centre droit", "Centre-right"), ("Parti du Premier ministre ; indépendance progressive.", "The prime minister's party; gradual independence.")),
            (("Naleraq", "Naleraq"), "N", ("Indépendantiste", "Pro-independence"), ("Veut une indépendance rapide ; seul parti d'opposition.", "Wants rapid independence; the only opposition party.")),
            (("Inuit Ataqatigiit", "Inuit Ataqatigiit"), "IA", ("Gauche", "Left"), ("Au pouvoir de 2021 à 2025, membre de la coalition.", "In power from 2021 to 2025, a coalition member.")),
            (("Siumut", "Siumut"), "S", ("Centre gauche", "Centre-left"), ("Parti historique de l'autonomie, membre de la coalition.", "The historic self-rule party, a coalition member.")),
        ],
        "src": [("Arctic Today", "https://www.arctictoday.com/greenland-wants-more-control-over-foreign-policy-during-coalition-talks/")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 11 mars 2025", "General election, 11 March 2025"), "h": ("Demokraatit en tête", "Demokraatit comes first"), "p": ("Sièges à l'Inatsisartut.", "Seats in the Inatsisartut."),
             "bars": [("Demokraatit", 10), ("Naleraq", 8), ("Inuit Ataqatigiit", 7), ("Siumut", 4), ("Atassut", 2)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Greenlandic_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Inatsisartut', 'Inatsisartut'), 'meta': ('Élu le 11 mars 2025', 'Elected on 11 March 2025'), 'rows': 4, 'groups': [['IA', ('Inuit Ataqatigiit', 'Inuit Ataqatigiit'), 7, '#c8102e'], ['S', ('Siumut', 'Siumut'), 4, '#e57373'], ['D', ('Demokraatit', 'Democrats'), 10, '#1e88e5'], ['A', ('Atassut', 'Atassut'), 2, '#0d47a1'], ['N', ('Naleraq', 'Naleraq'), 8, '#f39200']], 'note': ("Les Démocrates gouvernent avec IA, Siumut et Atassut ; Naleraq est dans l'opposition.", 'The Democrats govern with IA, Siumut and Atassut; Naleraq is in opposition.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Greenlandic_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les États-Unis", "The United States"), ("Donald Trump a répété vouloir contrôler l'île ; les partis groenlandais rejettent toute annexion.", "Donald Trump has repeatedly said he wants control of the island; Greenland's parties reject any annexation.")),
            (("L'indépendance", "Independence"), ("Objectif partagé, mais l'économie dépend de la pêche et de la subvention danoise.", "A shared goal, but the economy depends on fishing and the Danish grant.")),
            (("Les ressources minières", "Mineral resources"), ("Terres rares et autres minerais suscitent l'intérêt étranger ; l'uranium est interdit depuis 2021.", "Rare earths and other minerals attract foreign interest; uranium mining has been banned since 2021.")),
            (("Le climat", "Climate"), ("La fonte de la calotte modifie l'accès aux ressources et aux routes arctiques.", "The melting ice sheet is changing access to resources and Arctic routes.")),
        ],
        "src": [("Bruegel", "https://www.bruegel.org/first-glance/denmarks-diplomatic-victory-greenland")],
    },
    "history": [
        ("1721", ("Début de la colonisation danoise.", "Danish colonisation begins.")),
        ("1953", ("Fin du statut colonial, intégration au royaume.", "End of colonial status, integration into the kingdom.")),
        ("1979", ("Autonomie interne.", "Home rule.")),
        ("1985", ("Sortie de la Communauté européenne.", "Leaves the European Community.")),
        ("2009", ("Loi sur l'autonomie élargie.", "Self-Government Act.")),
        ("2025", ("Jens-Frederik Nielsen Premier ministre.", "Jens-Frederik Nielsen becomes prime minister.")),
    ],
    "sources": [
        (("Naalakkersuisut, gouvernement du Groenland", "Naalakkersuisut, Government of Greenland"), "https://naalakkersuisut.gl/"),
        (("Inatsisartut, Parlement", "Inatsisartut, Parliament"), "https://ina.gl/"),
    ],
}

PG = {
    "name": ("Papouasie-Nouvelle-Guinée", "Papua New Guinea"),
    "date": D16,
    "region": OC,
    "desc": ("La vie politique papouasienne en clair : le Premier ministre James Marape, le Parlement national, les élections de 2027, Bougainville et les enjeux. Archè, une création Stoicism.",
             "Papua New Guinea politics explained: Prime Minister James Marape, the National Parliament, the 2027 election, Bougainville and the issues. Archè, a Stoicism creation."),
    "flag": ["#000000", "#ce1126", "#fcd116"],
    "lead": ("La Papouasie-Nouvelle-Guinée, qui partage l'île de Nouvelle-Guinée avec l'Indonésie, est une monarchie parlementaire du Commonwealth comptant plus de 800 langues. Le Premier ministre James Marape, du Pangu Pati, gouverne depuis 2019 à la tête d'une coalition. Les prochaines élections générales sont prévues en 2027, avec la promesse d'un vote plus fiable. L'avenir de Bougainville, qui a voté à 97,7 % pour l'indépendance en 2019, reste à négocier.",
             "Papua New Guinea, which shares the island of New Guinea with Indonesia, is a Commonwealth parliamentary monarchy with more than 800 languages. Prime Minister James Marape of the Pangu Pati has governed since 2019 at the head of a coalition. The next general election is due in 2027, with promises of a more reliable vote. The future of Bougainville, which voted 97.7 % for independence in 2019, is still to be negotiated."),
    "facts": [
        (("Régime", "System"), ("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1975", "1975 constitution")),
        (("Chef de l'État", "Head of state"), ("Le roi Charles III", "King Charles III"), ("Représenté par le gouverneur général Bob Dadae", "Represented by Governor-General Bob Dadae")),
        (("Premier ministre", "Prime Minister"), ("James Marape (Pangu Pati)", "James Marape (Pangu Pati)"), ("Depuis le 30 mai 2019", "Since 30 May 2019")),
        (("Parlement", "Parliament"), ("Parlement national (118)", "National Parliament (118)"), ("Pangu Pati : 39 sièges en 2022", "Pangu Pati: 39 seats in 2022")),
        (("Prochaines élections", "Next elections"), ("2027", "2027"), ("Générales", "General")),
        (("Capitale", "Capital"), ("Port Moresby", "Port Moresby"), ("Plus de 10 millions d'habitants selon l'ONU", "More than 10 million people according to the UN")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("2027", "2027"), "h": ("Élections générales", "General election"), "p": ("Le gouvernement promet un vote biométrique et une identification des électeurs ; Nicole Haley a été nommée commissaire électorale.", "The government promises biometric voting and voter identification; Nicole Haley has been appointed electoral commissioner.")}],
        "next_src": [("NBC PNG", "https://www.nbc.com.pg/post/31160/government-tightens-focus-on-2027-election-readiness"), ("Wikipédia, prochaines élections", "https://www.Wikipedia.org/wiki/Next_Papua_New_Guinean_general_election")],
        "news": [
            {"d": ("Janvier 2026", "January 2026"), "h": ("Préparation des élections", "Election preparations"), "p": ("Lancement d'un comité interministériel chargé des élections de 2027 et d'une campagne contre les armes illégales.", "An inter-government committee for the 2027 election is launched, along with a campaign against illegal guns."), "hot": True},
            {"d": ("Octobre 2025", "October 2025"), "h": ("Traité de défense avec l'Australie", "Defence treaty with Australia"), "p": ("Signature d'un traité de défense mutuelle, le traité Pukpuk.", "A mutual defence treaty, the Pukpuk Treaty, is signed.")},
            {"d": ("16 septembre 2025", "16 September 2025"), "h": ("Cinquante ans d'indépendance", "Fifty years of independence"), "p": ("Le pays célèbre le cinquantenaire de son indépendance.", "The country celebrates fifty years of independence.")},
        ],
        "src": [("RNZ", "https://www.rnz.co.nz/news/pacific/584420/war-on-guns-at-centre-of-png-govt-plan-to-reassert-authority"), ("Bureau du Premier ministre", "https://www.pmnec.gov.pg/prime-minister-marape-reaffirms-full-government-commitment-to-electoral-reform-ahead-of-2027-elections/")],
    },
    "regime": {
        "intro": ("Un parlementarisme de coalitions changeantes.", "Parliamentary rule through shifting coalitions."),
        "cards": [
            {"k": ("Le roi", "The King"), "h": ("Chef de l'État", "Head of state"), "p": ("Représenté par un gouverneur général élu par le Parlement.", "Represented by a governor-general elected by parliament.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Élu par le Parlement ; les motions de censure sont fréquentes.", "Elected by parliament; no-confidence motions are frequent.")},
            {"k": ("Le Parlement national", "The National Parliament"), "h": ("Une chambre", "Single chamber"), "p": ("118 députés élus pour cinq ans au vote préférentiel limité.", "118 members elected for five years by limited preferential vote.")},
        ],
        "callout": ("Bougainville est une région autonome ; son indépendance doit être ratifiée par le Parlement national.", "Bougainville is an autonomous region; its independence must be ratified by the National Parliament."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Papua_New_Guinea_2016")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "James Marape", "photo": "James Marape",
             "text": ("Ancien ministre des Finances, originaire des Hautes-Terres, chef du Pangu Pati.", "A former finance minister from the Highlands and leader of the Pangu Pati."),
             "facts": [(("En fonction depuis", "In office since"), ("30 mai 2019", "30 May 2019"))]},
        ],
        "src": [("Bureau du Premier ministre", "https://www.pmnec.gov.pg/")],
    },
    "parties": {
        "intro": ("Des dizaines de partis ; les alliances se font souvent après le vote.", "Dozens of parties; alliances are often formed after the vote."),
        "list": [
            (("Pangu Pati", "Pangu Pati"), "Pangu", ("Centre", "Centre"), ("Parti du Premier ministre, premier parti au Parlement.", "The prime minister's party, the largest in parliament.")),
            (("Congrès national du peuple", "People's National Congress"), "PNC", ("Centre droit", "Centre-right"), ("Parti de l'ancien Premier ministre Peter O'Neill.", "Former prime minister Peter O'Neill's party.")),
        ],
        "src": [("Wikipédia, élections de 2022", "https://en.wikipedia.org/wiki/2022_Papua_New_Guinean_general_election")],
    },
    "parl": {"chambers": [
        {'name': ('Parlement national', 'National Parliament'), 'meta': ('Élu en juillet 2022', 'Elected in July 2022'), 'rows': 6, 'groups': [['Pangu', ('Pangu Pati', 'Pangu Pati'), 42, '#e3a12a'], ['Maj.', ('Autres partis et indépendants de la majorité', 'Other majority parties and independents'), 60, '#f2d07a'], ['Opp.', ('Opposition', 'Opposition'), 13, '#4a6fa5'], ['Vac.', ('Sièges vacants', 'Vacant seats'), 3, '#d5d0c6']], 'note': ('Composition actuelle, après de nombreux ralliements : la majorité réunit une vingtaine de partis.', 'Current composition, after many defections: the majority brings together some twenty parties.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/National_Parliament_of_Papua_New_Guinea')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Bougainville", "Bougainville"), ("Les dirigeants de Bougainville visent l'indépendance vers 2027 ; Port Moresby insiste sur la ratification parlementaire.", "Bougainville's leaders aim for independence around 2027; Port Moresby insists on parliamentary ratification.")),
            (("La violence tribale", "Tribal violence"), ("Conflits meurtriers dans les Hautes-Terres, alimentés par les armes à feu.", "Deadly conflicts in the Highlands, fuelled by firearms.")),
            (("Les élections", "Elections"), ("Le scrutin de 2022 a été marqué par des violences et des listes électorales défaillantes.", "The 2022 vote was marred by violence and flawed voter rolls.")),
            (("Les ressources", "Resources"), ("Or, cuivre et gaz naturel liquéfié dominent les exportations.", "Gold, copper and liquefied natural gas dominate exports.")),
        ],
        "src": [("Islands Business", "https://islandsbusiness.com/news-break/png-launches-2027-election-readiness-drive/")],
    },
    "history": [
        ("1906", ("La partie sud passe sous administration australienne.", "The southern part comes under Australian administration.")),
        ("1975", ("Indépendance.", "Independence.")),
        ("1988-1998", ("Guerre civile à Bougainville.", "Civil war in Bougainville.")),
        ("2019", ("Référendum à Bougainville ; James Marape Premier ministre.", "Bougainville referendum; James Marape becomes prime minister.")),
        ("2022", ("Réélection de Marape après les élections générales.", "Marape re-elected after the general election.")),
    ],
    "sources": [
        (("Bureau du Premier ministre", "Office of the Prime Minister"), "https://www.pmnec.gov.pg/"),
        (("Parlement national", "National Parliament"), "https://www.parliament.gov.pg/"),
    ],
}

EH = {
    "name": ("Sahara occidental", "Western Sahara"),
    "date": D16,
    "region": NAF,
    "desc": ("Le Sahara occidental en clair : un territoire au statut non réglé, contrôlé en majorité par le Maroc et revendiqué par le Front Polisario, le plan d'autonomie, la fin de la MINURSO et les enjeux. Archè, une création Stoicism.",
             "Western Sahara explained: a territory whose status is unresolved, mostly controlled by Morocco and claimed by the Polisario Front, the autonomy plan, the end of MINURSO and the issues. Archè, a Stoicism creation."),
    "flag": ["#c8a96e", "#9aa1ab", "#c8a96e"],
    "lead": ("Le Sahara occidental, ancienne colonie espagnole, est inscrit par l'ONU sur la liste des territoires non autonomes. Le Maroc en contrôle et en administre environ 80 % et le considère comme ses provinces du Sud. Le Front Polisario, qui a proclamé la République arabe sahraouie démocratique en 1976, contrôle la partie à l'est du mur de défense et revendique un référendum d'autodétermination ; des dizaines de milliers de réfugiés vivent dans des camps près de Tindouf, en Algérie. En 2025, le Conseil de sécurité a pris le plan d'autonomie marocain comme base de négociation. La mission de l'ONU sur place, la MINURSO, a pris fin le 31 octobre 2026, faute de renouvellement de son mandat.",
             "Western Sahara, a former Spanish colony, is listed by the UN as a non-self-governing territory. Morocco controls and administers about 80 % of it and considers it its Southern Provinces. The Polisario Front, which proclaimed the Sahrawi Arab Democratic Republic in 1976, controls the area east of the defensive wall and calls for a self-determination referendum; tens of thousands of refugees live in camps near Tindouf, in Algeria. In 2025 the Security Council took Morocco's autonomy plan as the basis for negotiations. The UN mission on the ground, MINURSO, ended on 31 October 2026 after its mandate was not renewed."),
    "facts": [
        (("Statut", "Status"), ("Territoire non autonome selon l'ONU", "Non-self-governing territory according to the UN"), ("Statut final non réglé", "Final status unresolved")),
        (("Contrôle", "Control"), ("Maroc : environ 80 % du territoire", "Morocco: about 80 % of the territory"), ("À l'ouest du mur de défense construit dans les années 1980", "West of the defensive wall built in the 1980s")),
        (("Revendication", "Claim"), ("Front Polisario, RASD", "Polisario Front, SADR"), ("Contrôle la zone à l'est du mur ; la RASD est membre de l'Union africaine", "Controls the area east of the wall; the SADR is an African Union member")),
        (("Médiation", "Mediation"), ("Envoyé personnel de l'ONU", "UN Personal Envoy"), ("Staffan de Mistura", "Staffan de Mistura")),
        (("Mission de l'ONU", "UN mission"), ("MINURSO, de 1991 à 2026", "MINURSO, 1991 to 2026"), ("Mandat expiré le 31 octobre 2026", "Mandate expired on 31 October 2026")),
        (("Ville principale", "Main city"), ("Laâyoune", "Laayoune"), ("Environ 600 000 habitants dans le territoire", "About 600,000 people in the territory")),
    ],
    "sections": secs("parlement", "partis", "elections", "lexique"),
    "agenda": {
        "next": [{"d": ("Non fixée", "Not set"), "h": ("Suite des négociations", "Further negotiations"), "p": ("L'ONU dit poursuivre la médiation par son envoyé personnel ; aucun calendrier n'est annoncé.", "The UN says it is pursuing mediation through its personal envoy; no timetable has been announced.")}],
        "next_src": [("ONU Info, novembre 2026", "https://news.un.org/en/story/2026/11/1168717")],
        "news": [
            {"d": ("Mi-décembre 2026", "Mid-December 2026"), "h": ("Départ des derniers observateurs", "Last observers leave"), "p": ("L'ONU retire ses derniers observateurs militaires. Le siège de Laâyoune et le bureau de Tindouf restent en place, et la médiation de Staffan de Mistura continue.", "The UN withdraws its last military observers. The Laayoune headquarters and the Tindouf office remain in place, and Staffan de Mistura's mediation continues."), "hot": True},
            {"d": ("31 octobre 2026", "31 October 2026"), "h": ("Fin de la MINURSO", "MINURSO ends"), "p": ("Le Conseil de sécurité rejette deux projets de résolution concurrents, américain et russe ; le mandat de la mission expire et son retrait commence. Le Maroc salue une évolution « significative », le Front Polisario se dit « préoccupé ». Le secrétaire général met en garde contre un risque d'escalade.", "The Security Council rejects two rival draft resolutions, from the United States and Russia; the mission's mandate expires and its withdrawal begins. Morocco welcomes a \"significant development\"; the Polisario Front says it is \"concerned\". The Secretary-General warns of a risk of escalation."), "hot": True},
            {"d": ("Janvier et février 2026", "January and February 2026"), "h": ("Pourparlers sous l'égide de l'ONU", "UN-led talks"), "p": ("Le Maroc et le Front Polisario se rencontrent, en présence de l'Algérie et de la Mauritanie ; les deux parties lisent différemment le cadre des discussions.", "Morocco and the Polisario Front meet, with Algeria and Mauritania attending; the two sides read the framework of the talks differently.")},
            {"d": ("31 octobre 2025", "31 October 2025"), "h": ("Résolution 2797", "Resolution 2797"), "p": ("Le Conseil de sécurité estime qu'une véritable autonomie sous souveraineté marocaine pourrait être la solution la plus réaliste ; trois membres s'abstiennent.", "The Security Council says genuine autonomy under Moroccan sovereignty could be the most feasible outcome; three members abstain.")},
        ],
        "src": [("The Defense Post, 15 décembre 2026", "https://thedefensepost.com/2026/12/15/un-military-observers-western-sahara/"), ("Al Jazeera, 1er novembre 2026", "https://aljazeera.com/news/2026/11/1/un-warns-of-security-risks-in-western-sahara-as-peacekeeping-mission-ends"), ("Nations unies, Conseil de sécurité", "https://press.un.org/en/2026/sc16498.doc.htm"), ("Chatham House", "https://kalam.chathamhouse.org/?p=5404"), ("ONU, résolution 2797", "https://digitallibrary.un.org/record/4093660")],
    },
    "regime": {
        "intro": ("Deux positions opposées sur l'avenir du territoire.", "Two opposing positions on the territory's future."),
        "cards": [
            {"k": ("La position du Maroc", "Morocco's position"), "h": ("Autonomie sous souveraineté marocaine", "Autonomy under Moroccan sovereignty"), "p": ("Le plan présenté en 2007 et révisé depuis prévoit un parlement et un gouvernement régionaux, le Maroc gardant défense, diplomatie et religion. Le territoire vote aux élections marocaines.", "The plan presented in 2007 and revised since provides for a regional parliament and government, with Morocco keeping defence, diplomacy and religion. The territory votes in Moroccan elections.")},
            {"k": ("La position du Front Polisario", "The Polisario Front's position"), "h": ("Référendum d'autodétermination", "Self-determination referendum"), "p": ("Il demande un vote incluant l'option de l'indépendance, prévu par le plan de règlement de 1991 et jamais organisé.", "It calls for a vote that includes the option of independence, provided for in the 1991 settlement plan and never held.")},
            {"k": ("L'ONU", "The UN"), "h": ("Médiation", "Mediation"), "p": ("Le processus politique est conduit par l'envoyé personnel du secrétaire général.", "The political process is led by the Secretary-General's personal envoy.")},
        ],
        "callout": ("Les États-Unis (2020), l'Espagne (2022), la France (2024) et le Royaume-Uni (2025) soutiennent le plan d'autonomie marocain ; l'Algérie soutient le Front Polisario. Le cessez-le-feu de 1991 a été rompu en 2020.", "The United States (2020), Spain (2022), France (2024) and the United Kingdom (2025) back Morocco's autonomy plan; Algeria supports the Polisario Front. The 1991 ceasefire broke down in 2020."),
        "src": [("Crisis Group", "https://www.crisisgroup.org/sites/default/files/2025-10/b096-western-sahara-window-for-diplomacy.pdf"), ("Washington Institute", "https://www.washingtoninstitute.org/policy-analysis/time-pull-plug-minurso-not-quite")],
    },
    "gov": {
        "intro": ("Les principaux acteurs au 16 décembre 2026.", "The main actors on 16 December 2026."),
        "people": [
            {"role": ("Secrétaire général du Front Polisario, président de la RASD", "Polisario Front Secretary-General, SADR President"), "name": "Brahim Ghali", "photo": "Brahim Ghali",
             "text": ("Ancien commandant militaire, à la tête du Front Polisario depuis 2016.", "A former military commander, head of the Polisario Front since 2016."),
             "facts": [(("En fonction depuis", "In office since"), ("Juillet 2016", "July 2016"))]},
            {"role": ("Envoyé personnel du secrétaire général de l'ONU", "UN Secretary-General's Personal Envoy"), "name": "Staffan de Mistura", "photo": "Staffan de Mistura",
             "text": ("Diplomate italo-suédois, ancien envoyé de l'ONU pour la Syrie.", "An Italian-Swedish diplomat and former UN envoy for Syria."),
             "facts": [(("En fonction depuis", "In office since"), ("Octobre 2021", "October 2021"))]},
        ],
        "src": [("ONU Info", "https://news.un.org/en/story/2026/11/1168717")],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le statut", "Status"), ("Autonomie sous souveraineté marocaine ou référendum avec option d'indépendance : les deux positions restent inconciliables.", "Autonomy under Moroccan sovereignty or a referendum including independence: the two positions remain irreconcilable.")),
            (("La sécurité", "Security"), ("Affrontements de faible intensité depuis 2020 ; l'ONU n'a plus d'observateurs sur le terrain.", "Low-intensity clashes since 2020; the UN no longer has observers on the ground.")),
            (("Les réfugiés", "Refugees"), ("Les camps de Tindouf dépendent de l'aide humanitaire depuis près de cinquante ans.", "The Tindouf camps have depended on humanitarian aid for nearly fifty years.")),
            (("Les ressources", "Resources"), ("Phosphates, pêche et énergies renouvelables ; la Cour de justice de l'UE a annulé en 2024 des accords UE-Maroc appliqués au territoire sans le consentement de sa population.", "Phosphates, fisheries and renewable energy; the EU Court of Justice annulled EU-Morocco agreements in 2024 that applied to the territory without its people's consent.")),
            (("La région", "The region"), ("Le conflit pèse sur les relations entre le Maroc et l'Algérie, rompues depuis 2021.", "The conflict weighs on relations between Morocco and Algeria, broken off since 2021.")),
        ],
        "src": [("Kuwait Times (AFP)", "https://kuwaittimes.com/article/53220/world/what-the-end-of-un-peacekeeping-in-western-sahara-means/amp"), ("Crisis Group", "https://www.crisisgroup.org/sites/default/files/2025-10/b096-western-sahara-window-for-diplomacy.pdf")],
    },
    "history": [
        ("1884", ("Début de la colonisation espagnole.", "Spanish colonisation begins.")),
        ("1975", ("Avis de la Cour internationale de justice ; Marche verte ; accords de Madrid.", "International Court of Justice opinion; Green March; Madrid Accords.")),
        ("1976", ("Départ de l'Espagne ; le Front Polisario proclame la RASD.", "Spain leaves; the Polisario Front proclaims the SADR.")),
        ("1991", ("Cessez-le-feu et création de la MINURSO.", "Ceasefire and creation of MINURSO.")),
        ("2007", ("Le Maroc présente son plan d'autonomie.", "Morocco presents its autonomy plan.")),
        ("2020", ("Rupture du cessez-le-feu ; les États-Unis reconnaissent la souveraineté marocaine.", "Ceasefire breaks down; the United States recognises Moroccan sovereignty.")),
        ("2026", ("Fin de la MINURSO.", "MINURSO ends.")),
    ],
    "sources": [
        (("Nations unies, territoires non autonomes", "United Nations, non-self-governing territories"), "https://www.un.org/dppa/decolonization/en/nsgt"),
        (("ONU Info, fin de la MINURSO", "UN News, end of MINURSO"), "https://news.un.org/en/story/2026/11/1168717"),
        (("Crisis Group, Sahara occidental", "Crisis Group, Western Sahara"), "https://www.crisisgroup.org/sites/default/files/2025-10/b096-western-sahara-window-for-diplomacy.pdf"),
    ],
}
