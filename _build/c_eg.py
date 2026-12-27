"""Archè · Égypte / Egypt. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_dz import NAF

D8 = ("8 décembre 2026", "8 December 2026")

EG = {
    "name": ("Égypte", "Egypt"),
    "date": D8,
    "region": NAF,
    "desc": ("La vie politique égyptienne en clair : le président Abdel Fattah al-Sissi, le gouvernement de Moustafa Madbouli, le Parlement élu en 2025, le rôle de l'armée, la médiation sur Gaza et la crise économique. Archè, une création Stoicism.",
             "Egyptian politics explained: President Abdel Fattah el-Sisi, Mostafa Madbouly's government, the parliament elected in 2025, the army's role, mediation on Gaza and the economic crisis. Archè, a Stoicism creation."),
    "flag": ["#ce1126", "#ffffff", "#000000"],
    "lead": ("Pays arabe le plus peuplé, avec plus de 100 millions d'habitants, l'Égypte est dirigée depuis 2014 par Abdel Fattah al-Sissi, ancien chef de l'armée arrivé au pouvoir après avoir renversé le président islamiste Mohamed Morsi en 2013. Réélu en 2023, il peut rester jusqu'en 2030. Le Parlement, élu fin 2025, est dominé par des partis favorables au président. Médiateur central sur Gaza, le pays traverse une crise économique soutenue par le FMI et les monarchies du Golfe.",
             "The most populous Arab country, with more than 100 million people, Egypt has been led since 2014 by Abdel Fattah el-Sisi, a former army chief who came to power after overthrowing Islamist President Mohamed Morsi in 2013. Re-elected in 2023, he can stay until 2030. Parliament, elected in late 2025, is dominated by parties that back the president. A central mediator on Gaza, the country is going through an economic crisis supported by the IMF and the Gulf monarchies."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2014, révisée en 2019", "2014 constitution, amended in 2019")),
        (("Président", "President"), ("Abdel Fattah al-Sissi", "Abdel Fattah el-Sisi"), ("Depuis 2014, mandat jusqu'en 2030", "Since 2014, term until 2030")),
        (("Premier ministre", "Prime minister"), ("Moustafa Madbouli", "Mostafa Madbouly"), ("Depuis 2018", "Since 2018")),
        (("Chambre des représentants", "House of Representatives"), ("596 sièges", "596 seats"), ("Dont 28 nommés par le président", "Including 28 appointed by the president")),
        (("Président de la Chambre", "Speaker"), ("Hisham Badawi", "Hisham Badawi"), ("Élu le 12 janvier 2026", "Elected on 12 January 2026")),
        (("Sénat", "Senate"), ("300 sièges", "300 seats"), ("Élu en août 2025", "Elected in August 2025")),
        (("Capitale", "Capital"), ("Le Caire", "Cairo"), ("Plus de 100 millions d'habitants", "More than 100 million people")),
        (("Canal de Suez", "Suez Canal"), ("Ressource clé", "Key resource"), ("Revenus réduits par les attaques en mer Rouge", "Revenue cut by Red Sea attacks")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("2030", "2030"), "h": ("Élection présidentielle", "Presidential election"), "p": ("Fin du troisième mandat d'Abdel Fattah al-Sissi, le dernier autorisé par la Constitution révisée en 2019.", "End of Abdel Fattah el-Sisi's third term, the last allowed by the constitution amended in 2019.")},
        ],
        "next_src": [("Ahram Online", "https://english.ahram.org.eg/")],
        "news": [
            {"d": ("24 décembre 2026", "24 December 2026"), "h": ("Programme économique 2027-2030", "2027-2030 economic programme"), "p": ("Le gouvernement lance son Programme national de transformation économique.", "The government launches its National Economic Transformation Program.")},
            {"d": ("10 février 2026", "10 February 2026"), "h": ("Remaniement économique", "Economy-focused reshuffle"), "p": ("Le Parlement approuve un large remaniement du gouvernement Madbouli : 13 nouveaux ministres et un vice-Premier ministre chargé de l'économie, Hussein Eissa.", "Parliament approves a broad reshuffle of the Madbouly government: 13 new ministers and a deputy prime minister for the economy, Hussein Eissa.")},
            {"d": ("12 janvier 2026", "12 January 2026"), "h": ("Nouvelle Chambre des représentants", "New House of Representatives"), "p": ("Ancien président de la Cour des comptes, Hisham Badawi est élu président de la Chambre avec 521 voix sur 570.", "Former head of the audit authority Hisham Badawi is elected speaker with 521 votes out of 570.")},
            {"d": ("13 octobre 2025", "13 October 2025"), "h": ("Sommet de Charm el-Cheikh sur Gaza", "Sharm el-Sheikh summit on Gaza"), "p": ("L'Égypte accueille, avec les États-Unis, le sommet qui entérine le cessez-le-feu à Gaza.", "Egypt co-hosts with the United States the summit that endorses the Gaza ceasefire.")},
        ],
        "src": [("SIS", "https://sis.gov.eg/en/media-center/news/pm-attends-launch-of-national-economic-transformation-program-for-2027-2030/"), ("Al Jazeera, février 2026", "https://www.aljazeera.com/news/2026/2/10/egypts-parliament-backs-economy-focused-cabinet-reshuffle"), ("Daily News Egypt, janvier 2026", "https://www.dailynewsegypt.com/2026/01/12/former-audit-chief-hisham-badawi-elected-egypt-house-speaker-with-521-votes/"),
                ("Egypt Today", "https://www.egypttoday.com/Article/1/144427/WRAP-UP-Egypt-concludes-its-longest-parliamentary-elections-after-reruns")],
    },
    "regime": {
        "intro": ("Un régime présidentiel fort, appuyé sur l'armée.", "A strong presidential system, backed by the army."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Six ans", "Six years"), "p": ("Élu au suffrage direct, il nomme le Premier ministre, commande les forces armées et peut dissoudre la Chambre.", "Directly elected, he appoints the prime minister, commands the armed forces and can dissolve the House.")},
            {"k": ("La Chambre des représentants", "The House of Representatives"), "h": ("Cinq ans", "Five years"), "p": ("Elle vote les lois et approuve le gouvernement. Élue en 2025 par listes fermées et scrutins individuels, elle est dominée par le parti Avenir de la nation et ses alliés.", "It passes laws and approves the government. Elected in 2025 by closed lists and individual seats, it is dominated by the Nation's Future party and its allies.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("Consultatif", "Advisory"), "p": ("Rétabli en 2019, il donne son avis sur les lois.", "Restored in 2019, it gives opinions on laws.")},
            {"k": ("L'armée", "The army"), "h": ("Pilier du régime", "Pillar of the regime"), "p": ("Gardienne de la Constitution selon le texte de 2019, elle contrôle aussi une grande partie de l'économie.", "Guardian of the constitution under the 2019 text, it also controls a large part of the economy.")},
        ],
        "callout": ("Les Frères musulmans, vainqueurs des élections de 2011-2012, sont interdits et classés comme organisation terroriste depuis 2013.", "The Muslim Brotherhood, winners of the 2011-2012 elections, has been banned and listed as a terrorist organisation since 2013."),
        "src": [("Constitution de l'Égypte", "https://www.constituteproject.org/constitution/Egypt_2019"), ("IDEA International", "https://www.idea.int/democracytracker/report/egypt/november-2025")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Abdel Fattah al-Sissi", "photo": "Abdel Fattah al-Sissi",
             "text": ("Maréchal, ancien ministre de la Défense ; élu en 2014, réélu en 2018 et en décembre 2023.", "A field marshal and former defence minister; elected in 2014, re-elected in 2018 and in December 2023."),
             "facts": [(("En fonction depuis", "In office since"), ("8 juin 2014", "8 June 2014"))]},
            {"role": ("Premier ministre", "Prime minister"), "name": "Moustafa Madbouli", "photo": "Moustafa Madbouli",
             "text": ("Ingénieur urbaniste, ancien ministre du Logement.", "An urban-planning engineer and former housing minister."),
             "facts": [(("En fonction depuis", "In office since"), ("Juin 2018", "June 2018"))]},
            {"role": ("Président de la Chambre des représentants", "Speaker of the House"), "name": "Hisham Badawi",
             "text": ("Ancien juge et ancien président de l'Autorité de contrôle des comptes.", "A former judge and former head of the audit authority."),
             "facts": []},
        ],
        "src": [("Ahram Online, février 2026", "https://english.ahram.org.eg/NewsContent/1/64/562224/Egypt/Politics-/UPDATED-ElSisi-swears-in--cabinet-members-in-wider.aspx")],
    },
    "parties": {
        "intro": ("Les principaux partis, presque tous favorables au président.", "The main parties, almost all supportive of the president."),
        "list": [
            (("Avenir de la nation", "Nation's Future"), "", ("Pro-présidentiel", "Pro-presidential"), ("Premier parti de la Chambre.", "The largest party in the House.")),
            (("Défenseurs de la patrie", "Homeland Defenders"), "", ("Pro-présidentiel", "Pro-presidential"), ("Fondé par d'anciens militaires.", "Founded by former military officers.")),
            (("Front national", "National Front"), "", ("Pro-présidentiel", "Pro-presidential"), ("Créé en 2024, troisième force de la Chambre.", "Created in 2024, the third force in the House.")),
            (("Parti social-démocrate égyptien", "Egyptian Social Democratic Party"), "", ("Centre gauche, opposition modérée", "Centre-left, moderate opposition"), ("Son candidat a affronté Hisham Badawi pour la présidence de la Chambre.", "Its candidate ran against Hisham Badawi for speaker.")),
        ],
        "src": [("Al Manassa", "https://almanassa.com/en/news/29661")],
    },
    "elections": {
        "intro": ("Les derniers scrutins.", "The latest votes."),
        "list": [
            {"k": ("Législatives, novembre 2025 à janvier 2026", "Parliamentary, November 2025 to January 2026"), "h": ("Victoire de la « Liste nationale »", "Victory for the “National List”"),
             "p": ("Les plus longues élections de l'histoire moderne du pays, avec des scrutins annulés puis refaits. La liste unique des partis pro-présidentiels remporte tous les sièges de liste.", "The longest elections in the country's modern history, with votes annulled and rerun. The single list of pro-presidential parties wins all list seats."),
             "src": [("Egypt Today", "https://www.egypttoday.com/Article/1/144427/WRAP-UP-Egypt-concludes-its-longest-parliamentary-elections-after-reruns")]},
            {"k": ("Présidentielle, décembre 2023", "Presidential, December 2023"), "h": ("Sissi réélu", "Sisi re-elected"),
             "p": ("Environ 89,6 % des voix, sans adversaire de poids.", "About 89.6% of the vote, without a serious opponent."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Egyptian_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'économie", "The economy"), ("Inflation, dévaluation et dette : un prêt du FMI de 8 milliards de dollars et des investissements des Émirats depuis 2024.", "Inflation, devaluation and debt: an $8 billion IMF loan and UAE investment since 2024.")),
            (("Gaza", "Gaza"), ("Médiateur avec le Qatar et voisin direct, l'Égypte refuse tout déplacement des Gazaouis vers le Sinaï.", "A mediator alongside Qatar and a direct neighbour, Egypt rejects any displacement of Gazans into Sinai.")),
            (("Le Nil", "The Nile"), ("Le grand barrage éthiopien, inauguré en 2025, inquiète Le Caire pour son approvisionnement en eau.", "Ethiopia's great dam, inaugurated in 2025, worries Cairo about its water supply.")),
            (("Les libertés", "Freedoms"), ("Des milliers de prisonniers politiques selon les ONG ; le gouvernement a lancé un dialogue national.", "Thousands of political prisoners according to NGOs; the government launched a national dialogue.")),
        ],
        "src": [("FMI, Égypte", "https://www.imf.org/en/Countries/EGY")],
    },
    "history": [
        ("1952", ("Révolution des officiers libres ; fin de la monarchie.", "Free Officers' revolution; end of the monarchy.")),
        ("1956", ("Nasser nationalise le canal de Suez.", "Nasser nationalises the Suez Canal.")),
        ("1979", ("Traité de paix avec Israël.", "Peace treaty with Israel.")),
        ("1981", ("Assassinat de Sadate ; Hosni Moubarak au pouvoir.", "Sadat assassinated; Hosni Mubarak in power.")),
        ("2011", ("Révolution ; chute de Moubarak.", "Revolution; Mubarak falls.")),
        ("2012", ("Mohamed Morsi, premier président élu librement.", "Mohamed Morsi, the first freely elected president.")),
        ("2013", ("L'armée renverse Morsi.", "The army overthrows Morsi.")),
        ("2014", ("Abdel Fattah al-Sissi élu président.", "Abdel Fattah el-Sisi elected president.")),
    ],
    "lexicon": [
        (("Liste nationale", "National List"), ("Liste unique des partis pro-présidentiels aux législatives.", "Single list of pro-presidential parties in parliamentary elections.")),
        (("Frères musulmans", "Muslim Brotherhood"), ("Mouvement islamiste fondé en Égypte en 1928, interdit depuis 2013.", "Islamist movement founded in Egypt in 1928, banned since 2013.")),
    ],
    "sources": [
        (("Présidence égyptienne", "Egyptian Presidency"), "https://www.presidency.eg/"),
        (("Ahram Online", "Ahram Online"), "https://english.ahram.org.eg/"),
        (("IDEA International, Égypte", "International IDEA, Egypt"), "https://www.idea.int/democracytracker/report/egypt/november-2025"),
    ],
}
