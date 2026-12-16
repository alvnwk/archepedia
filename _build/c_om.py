"""Archè · Oman. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_iq import ME

D12 = ("12 décembre 2026", "12 December 2026")

OM = {
    "name": ("Oman", "Oman"),
    "date": D12,
    "region": ME,
    "desc": ("La vie politique omanaise en clair : le sultan Haitham ben Tariq, le Conseil d'Oman et sa Choura élue, la médiation régionale, les réformes de 2026 et les enjeux. Archè, une création Nova Civic.",
             "Omani politics explained: Sultan Haitham bin Tariq, the Council of Oman and its elected Shura, regional mediation, the 2026 reforms and the issues. Archè, a Nova Civic creation."),
    "flag": ["#db161b", "#ffffff", "#db161b", "#008000"],
    "lead": ("Oman est une monarchie absolue : le sultan Haitham ben Tariq, au pouvoir depuis janvier 2020, est à la fois chef de l'État et du gouvernement. Le Conseil d'Oman associe un Conseil d'État nommé et un Conseil de la Choura élu, qui examine les lois sans pouvoir les imposer ; les partis n'existent pas. Connu pour sa neutralité, le sultanat a servi d'intermédiaire entre l'Iran et les États-Unis et a été le pays du Golfe le moins visé par les frappes iraniennes de 2026.",
             "Oman is an absolute monarchy: Sultan Haitham bin Tariq, in power since January 2020, is both head of state and head of government. The Council of Oman combines an appointed State Council and an elected Shura Council, which reviews laws without being able to impose them; there are no parties. Known for its neutrality, the sultanate has acted as a go-between for Iran and the United States and was the Gulf country least targeted by Iranian strikes in 2026."),
    "facts": [
        (("Régime", "System"), ("Monarchie absolue (sultanat)", "Absolute monarchy (sultanate)"), ("Loi fondamentale de 1996, révisée en 2021", "1996 Basic Law, revised in 2021")),
        (("Sultan", "Sultan"), ("Haitham ben Tariq", "Haitham bin Tariq"), ("Depuis le 11 janvier 2020 ; aussi Premier ministre", "Since 11 January 2020; also prime minister")),
        (("Prince héritier", "Crown Prince"), ("Theyazin ben Haitham", "Theyazin bin Haitham"), ("Fonction créée en 2021", "Office created in 2021")),
        (("Conseil de la Choura", "Shura Council"), ("90 membres élus", "90 elected members"), ("Mandat de quatre ans, élu en octobre 2023", "Four-year term, elected in October 2023")),
        (("Conseil d'État", "State Council"), ("Membres nommés par le sultan", "Members appointed by the sultan"), ("Chambre haute du Conseil d'Oman", "Upper chamber of the Council of Oman")),
        (("Partis politiques", "Political parties"), ("Aucun", "None"), ("Candidats indépendants", "Independent candidates")),
        (("Capitale", "Capital"), ("Mascate", "Muscat"), ("Environ 5 millions d'habitants, dont 40 % d'étrangers", "About 5 million people, 40% of them foreigners")),
    ],
    "sections": secs("partis"),
    "agenda": {
        "next": [
            {"d": ("Octobre 2027", "October 2027"), "h": ("Élections au Conseil de la Choura", "Shura Council election"), "p": ("Onzième mandat ; vote électronique, avec de nouvelles règles sur la place des femmes.", "Eleventh term; electronic voting, with new rules on women's representation.")},
        ],
        "next_src": [("ARY News", "https://arynews.tv/oman-moves-to-regulate-womens-representation-in-shura-council-elections")],
        "news": [
            {"d": ("Octobre 2026", "October 2026"), "h": ("Choura : présence et budget", "Shura: attendance and budget"), "p": ("Un décret royal durcit les règles de présence des membres et élargit le contrôle du budget par le Conseil d'Oman.", "A royal decree tightens attendance rules for members and widens the Council of Oman's oversight of the budget."), "hot": True},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Représentation des femmes", "Women's representation"), "p": ("Un autre décret encadre la candidature et la représentation des femmes aux prochaines élections à la Choura.", "Another decree sets rules on women's candidacy and representation at the next Shura election.")},
            {"d": ("2026", "2026"), "h": ("Médiation et frappes", "Mediation and strikes"), "p": ("Oman garde un canal ouvert avec Téhéran pendant la guerre ; des drones visent tout de même la province de Moussandam en juillet.", "Oman keeps a channel open to Tehran during the war; drones nonetheless target Musandam province in July.")},
        ],
        "src": [("Gulf News", "https://gulfnews.com/world/gulf/oman/oman-tightens-shura-council-attendance-rules-expands-budget-oversight-1.500731920"), ("Times of Oman", "https://timesofoman.com/article/174072-shura-council-receives-royal-orders-for-conclusion-of-session"), ("Khaleej Times", "https://www.khaleejtimes.com/mena/explained-iran-attacks-gcc-arab-countries-ceasefire-violation")],
    },
    "regime": {
        "intro": ("Le sultan concentre les pouvoirs ; le Conseil d'Oman est consultatif.", "The sultan concentrates powers; the Council of Oman is advisory."),
        "cards": [
            {"k": ("Le sultan", "The sultan"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Il préside le Conseil des ministres, légifère par décrets royaux et commande les forces armées.", "He chairs the Council of Ministers, legislates by royal decree and commands the armed forces.")},
            {"k": ("Le prince héritier", "The Crown Prince"), "h": ("Succession fixée", "A set succession"), "p": ("La révision de 2021 a créé la fonction de prince héritier, réservée au fils aîné du sultan.", "The 2021 revision created the office of crown prince, reserved for the sultan's eldest son.")},
            {"k": ("Le Conseil de la Choura", "The Shura Council"), "h": ("Chambre élue", "Elected chamber"), "p": ("90 membres élus par circonscription ; il propose et examine les lois et peut interroger les ministres.", "90 members elected by district; it proposes and reviews laws and can question ministers.")},
            {"k": ("Le Conseil d'État", "The State Council"), "h": ("Chambre nommée", "Appointed chamber"), "p": ("Ses membres, choisis par le sultan, sont d'anciens hauts responsables, universitaires ou notables.", "Its members, chosen by the sultan, are former senior officials, academics or notables.")},
        ],
        "callout": ("Le sultan Qabous, qui a régné de 1970 à 2020, n'avait pas désigné publiquement d'héritier : sa succession s'est faite par une lettre ouverte après sa mort.", "Sultan Qaboos, who reigned from 1970 to 2020, never publicly named an heir: his successor was chosen through a letter opened after his death."),
        "src": [("Conseil de la Choura", "https://www.shura.om/"), ("Constitute Project, Loi fondamentale", "https://www.constituteproject.org/constitution/Oman_2021")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Sultan et Premier ministre", "Sultan and Prime Minister"), "name": "Haitham ben Tariq", "photo": "Haitham ben Tariq",
             "text": ("Cousin du sultan Qabous, ancien ministre du Patrimoine et de la Culture, il a lancé la stratégie « Vision 2040 ».", "A cousin of Sultan Qaboos and former heritage and culture minister, he launched the \"Vision 2040\" strategy."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("11 janvier 2020", "11 January 2020"))]},
            {"role": ("Prince héritier", "Crown Prince"), "name": "Theyazin ben Haitham", "photo": "Theyazin ben Haitham",
             "text": ("Fils aîné du sultan, également ministre de la Culture, des Sports et de la Jeunesse.", "The sultan's eldest son, also minister of culture, sports and youth."),
             "facts": [(("Prince héritier depuis", "Crown Prince since"), ("Janvier 2021", "January 2021"))]},
        ],
        "src": [("Agence de presse d'Oman", "https://omannews.gov.om/")],
    },
    "elections": {
        "intro": ("La dernière élection à la Choura.", "The last Shura election."),
        "list": [
            {"k": ("Conseil de la Choura, 29 octobre 2023", "Shura Council, 29 October 2023"), "h": ("Premier vote électronique", "First electronic vote"),
             "p": ("90 sièges ; aucune femme élue.", "90 seats; no women elected."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Omani_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Conseil de la Choura', 'Consultative Assembly (Majlis al-Shura)'), 'meta': ('Élu le 29 octobre 2023', 'Elected on 29 October 2023'), 'rows': 5, 'groups': [['Ind.', ('Membres élus, sans parti', 'Elected members, non-partisan'), 90, '#8a6d3b']], 'note': ("Les partis politiques ne sont pas autorisés. Le Conseil d'État, nommé par le sultan, n'est pas représenté ici.", 'Political parties are not allowed. The State Council, appointed by the sultan, is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2023_Omani_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La neutralité", "Neutrality"), ("Mascate entretient des relations avec l'Iran comme avec les États-Unis et les monarchies du Golfe.", "Muscat keeps ties with Iran as well as with the United States and the Gulf monarchies.")),
            (("L'emploi des jeunes", "Youth jobs"), ("L'« omanisation » vise à remplacer la main-d'œuvre étrangère par des citoyens.", "\"Omanisation\" aims to replace foreign workers with citizens.")),
            (("Les finances", "Public finances"), ("Après des années de déficit, l'État a introduit une TVA et prévoit un impôt sur le revenu des hauts salaires.", "After years of deficits, the state introduced VAT and plans an income tax on high earners.")),
            (("Le rôle de la Choura", "The Shura's role"), ("Les réformes de 2026 renforcent son contrôle budgétaire, sans lui donner le dernier mot.", "The 2026 reforms strengthen its budget oversight, without giving it the final say.")),
        ],
        "src": [("Gulf News", "https://gulfnews.com/world/gulf/oman/oman-tightens-shura-council-attendance-rules-expands-budget-oversight-1.500731920"), ("Vision Oman 2040", "https://www.oman2040.om/")],
    },
    "history": [
        ("1744", ("Début de la dynastie Al Saïd.", "Start of the Al Said dynasty.")),
        ("1970", ("Qabous ben Saïd renverse son père et modernise le pays.", "Qaboos bin Said deposes his father and modernises the country.")),
        ("1976", ("Fin de la rébellion du Dhofar.", "End of the Dhofar rebellion.")),
        ("1996", ("Première Loi fondamentale.", "First Basic Law.")),
        ("2011", ("Manifestations ; la Choura reçoit des pouvoirs législatifs.", "Protests; the Shura gains legislative powers.")),
        ("2020", ("Mort de Qabous ; Haitham ben Tariq sultan.", "Death of Qaboos; Haitham bin Tariq becomes sultan.")),
        ("2021", ("Création de la fonction de prince héritier.", "Office of crown prince created.")),
    ],
    "lexicon": [
        (("Choura", "Shura"), ("« Consultation » : le conseil élu.", "\"Consultation\": the elected council.")),
        (("Omanisation", "Omanisation"), ("Quotas d'emplois réservés aux citoyens omanais.", "Job quotas reserved for Omani citizens.")),
        (("Ibadisme", "Ibadism"), ("Courant de l'islam majoritaire à Oman, distinct du sunnisme et du chiisme.", "The branch of Islam followed by most Omanis, distinct from Sunni and Shia Islam.")),
    ],
    "sources": [
        (("Conseil de la Choura", "Shura Council"), "https://www.shura.om/"),
        (("Agence de presse d'Oman", "Oman News Agency"), "https://omannews.gov.om/"),
        (("Times of Oman", "Times of Oman"), "https://timesofoman.com/"),
    ],
}
