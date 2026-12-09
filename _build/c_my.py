"""Archè · Malaisie / Malaysia. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, secs
from c_bn import SEA

D9 = ("9 décembre 2026", "9 December 2026")

MY = {
    "name": ("Malaisie", "Malaysia"),
    "date": D9,
    "region": SEA,
    "desc": ("La vie politique malaisienne en clair : le roi élu tous les cinq ans, le Premier ministre Anwar Ibrahim et son gouvernement d'unité, l'opposition Perikatan Nasional, les élections régionales de 2026 et la prochaine élection générale (GE16). Archè, une création Nova Civic.",
             "Malaysian politics explained: the king elected every five years, Prime Minister Anwar Ibrahim and his unity government, the Perikatan Nasional opposition, the 2026 state elections and the next general election (GE16). Archè, a Nova Civic creation."),
    "flag": ["#cc0001", "#ffffff", "#cc0001", "#ffffff", "#010066"],
    "lead": ("La Malaisie est une monarchie parlementaire fédérale unique au monde : neuf sultans élisent parmi eux un roi pour cinq ans. Longtemps dominée par la coalition Barisan Nasional, elle a connu sa première alternance en 2018, puis une période d'instabilité. Depuis les élections de 2022, Anwar Ibrahim, longtemps figure de l'opposition, dirige un « gouvernement d'unité » associant sa coalition réformatrice, l'ancien parti dominant UMNO et des partis de Bornéo. L'opposition islamo-conservatrice Perikatan Nasional reste puissante dans l'électorat malais, et l'UMNO s'est rapprochée d'elle lors des élections de Malacca en novembre 2026.",
             "Malaysia is a federal parliamentary monarchy unique in the world: nine sultans elect one of their number as king for five years. Long dominated by the Barisan Nasional coalition, it saw its first change of power in 2018, followed by a period of instability. Since the 2022 election, Anwar Ibrahim, long an opposition figure, has led a \"unity government\" joining his reformist coalition, the former ruling party UMNO and parties from Borneo. The Islamic-conservative Perikatan Nasional opposition remains strong among Malay voters, and UMNO drew closer to it in the Malacca election of November 2026."),
    "facts": [
        (("Régime", "System"), ("Monarchie parlementaire fédérale", "Federal parliamentary monarchy"), ("Constitution de 1957", "1957 constitution")),
        (("Roi", "King"), ("Sultan Ibrahim", "Sultan Ibrahim"), ("Sultan de Johor, roi depuis le 31 janvier 2024", "Sultan of Johor, king since 31 January 2024")),
        (("Premier ministre", "Prime Minister"), ("Anwar Ibrahim (PKR)", "Anwar Ibrahim (PKR)"), ("Depuis le 24 novembre 2022", "Since 24 November 2022")),
        (("Parlement", "Parliament"), ("Dewan Rakyat (222) et Dewan Negara (70)", "Dewan Rakyat (222) and Dewan Negara (70)"), ("Gouvernement d'unité majoritaire aux deux tiers", "Unity government with a two-thirds majority")),
        (("Prochaine élection générale", "Next general election"), ("Au plus tard début 2028", "By early 2028"), ("Dissolution automatique le 19 décembre 2027", "Automatic dissolution on 19 December 2027")),
        (("Fédération", "Federation"), ("13 États et 3 territoires", "13 states and 3 territories"), ("Sabah et Sarawak, à Bornéo, ont des droits spéciaux", "Sabah and Sarawak, on Borneo, have special rights")),
        (("Capitale", "Capital"), ("Kuala Lumpur", "Kuala Lumpur"), ("Siège du gouvernement : Putrajaya ; environ 34 millions d'habitants", "Seat of government: Putrajaya; about 34 million people")),
        (("Dans le monde", "In the world"), ("ASEAN (présidence en 2025)", "ASEAN (chair in 2025)"), ("Partenaire des BRICS depuis 2025", "BRICS partner since 2025")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("Au plus tard février 2028", "By February 2028"), "h": ("16e élection générale (GE16)", "16th general election (GE16)"), "p": ("Le Parlement est automatiquement dissous le 19 décembre 2027 s'il ne l'est pas avant ; le scrutin doit suivre dans les 60 jours. Le président de l'UMNO, Ahmad Zahid Hamidi, plaide pour une date plus proche.", "Parliament is automatically dissolved on 19 December 2027 if not earlier; the vote must follow within 60 days. UMNO president Ahmad Zahid Hamidi is pushing for an earlier date."), "hot": True},
            {"d": ("2026-2027", "2026-2027"), "h": ("Élections dans l'État de Johor", "Johor state election"), "p": ("L'assemblée de Johor, élue en 2022, doit être renouvelée.", "The Johor assembly, elected in 2022, is due for renewal.")},
        ],
        "next_src": [("Wikipédia, prochaine élection générale", "https://en.wikipedia.org/wiki/Next_Malaysian_general_election"), ("The Diplomat, décembre 2026", "https://thediplomat.com/2026/12/it-will-not-be-easy-anwar-ibrahims-fight-for-a-second-term/")],
        "news": [
            {"d": ("14 novembre 2026", "14 November 2026"), "h": ("Malacca : victoire de l'alliance UMNO-PAS", "Malacca: victory for the UMNO-PAS alliance"), "p": ("Le Barisan Nasional et le Perikatan Nasional, adversaires au niveau fédéral, remportent ensemble 24 des 28 sièges ; la coalition d'Anwar, sortie du gouvernement local en juillet, n'en garde que 4.", "Barisan Nasional and Perikatan Nasional, rivals at federal level, win 24 of the 28 seats together; Anwar's coalition, which left the state government in July, keeps only 4."), "hot": True},
            {"d": ("Septembre 2026", "September 2026"), "h": ("Congrès de l'UMNO", "UMNO general assembly"), "p": ("L'unité malaise et les liens avec le PAS dominent les débats ; des alliés d'Anwar demandent à l'UMNO de choisir son camp.", "Malay unity and ties with PAS dominate the debates; Anwar's allies demand that UMNO choose its side.")},
            {"d": ("Décembre 2025", "December 2025"), "h": ("Najib Razak de nouveau condamné", "Najib Razak convicted again"), "p": ("L'ancien Premier ministre est reconnu coupable dans le principal volet du scandale 1MDB.", "The former prime minister is found guilty in the main strand of the 1MDB scandal.")},
        ],
        "src": [("Wikipédia, élection de Malacca 2026", "https://en.wikipedia.org/wiki/2026_Malacca_state_election"), ("Malay Mail, septembre 2026", "https://www.malaymail.com/news/malaysia/2026/09/09/as-umno-general-assembly-begins-today-malay-unity-pas-pn-ties-and-the-battle-for-melaka-set-to-dominate-discussions/234257"),
                ("SCMP", "https://www.scmp.com/week-asia/politics/article/3373103/melaka-election-tests-malaysias-fragile-unity-government-partners-clash")],
    },
    "regime": {
        "intro": ("Un système de Westminster combiné à une monarchie tournante et à un fédéralisme.", "A Westminster system combined with a rotating monarchy and federalism."),
        "cards": [
            {"k": ("Le roi (Yang di-Pertuan Agong)", "The King (Yang di-Pertuan Agong)"), "h": ("Élu pour cinq ans", "Elected for five years"), "p": ("La Conférence des souverains, qui réunit les neuf sultans, choisit l'un d'eux à tour de rôle. Il nomme le Premier ministre, ce qui lui donne un rôle décisif quand aucune majorité n'est claire.", "The Conference of Rulers, bringing together the nine sultans, chooses one of them in rotation. He appoints the prime minister, which gives him a decisive role when no clear majority exists.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Issu du Dewan Rakyat", "From the Dewan Rakyat"), "p": ("Il doit avoir la confiance de la majorité des 222 députés.", "He must have the confidence of a majority of the 222 MPs.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("Le Dewan Rakyat est élu au scrutin majoritaire à un tour ; le Dewan Negara (Sénat) est en partie nommé, en partie désigné par les États.", "The Dewan Rakyat is elected by first-past-the-post; the Dewan Negara (Senate) is partly appointed and partly chosen by the states.")},
            {"k": ("Les États", "The states"), "h": ("13 assemblées", "13 assemblies"), "p": ("Chaque État a son gouvernement ; neuf ont un sultan héréditaire.", "Each state has its own government; nine have a hereditary sultan.")},
        ],
        "callout": ("Une loi anti-transfuges, adoptée en 2022, fait perdre son siège à un député qui quitte son parti, après les changements de majorité de 2020-2022.", "An anti-hopping law, passed in 2022, makes an MP who leaves their party lose their seat, after the changes of majority in 2020-2022."),
        "src": [("Parlement de Malaisie", "https://www.parlimen.gov.my/"), ("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/Malaysia_2007")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Anwar Ibrahim", "photo": "Anwar Ibrahim",
             "text": ("Vice-Premier ministre limogé en 1998, emprisonné à deux reprises, chef de l'opposition réformatrice, il accède au pouvoir en 2022. Il est aussi ministre des Finances.", "Sacked as deputy prime minister in 1998 and jailed twice, the leader of the reformist opposition took power in 2022. He is also finance minister."),
             "facts": [(("En fonction depuis", "In office since"), ("24 novembre 2022", "24 November 2022"))]},
            {"role": ("Roi", "King"), "name": "Sultan Ibrahim", "photo": "Sultan Ibrahim", "wp": "Ibrahim Iskandar of Johor",
             "text": ("Sultan de Johor, 17e roi de Malaisie.", "Sultan of Johor, the 17th King of Malaysia."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("31 janvier 2024", "31 January 2024"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Ahmad Zahid Hamidi", ("Vice-Premier ministre", "Deputy Prime Minister"), "UMNO"),
            ("Fadillah Yusof", ("Vice-Premier ministre", "Deputy Prime Minister"), "GPS"),
            ("Hamzah Zainudin", ("Chef de l'opposition", "Leader of the Opposition"), "Bersatu"),
        ],
        "table": {"h": ("Les derniers Premiers ministres", "Recent prime ministers"), "head": [("Nom", "Name"), ("Période", "Period"), ("Coalition", "Coalition")],
                  "rows": [["Mahathir Mohamad", "1981 - 2003", "BN"], ["Abdullah Ahmad Badawi", "2003 - 2009", "BN"], ["Najib Razak", "2009 - 2018", "BN"], ["Mahathir Mohamad", "2018 - 2020", "PH"],
                           ["Muhyiddin Yassin", "2020 - 2021", "PN"], ["Ismail Sabri Yaakob", "2021 - 2022", "BN"], ["Anwar Ibrahim", ("depuis 2022", "since 2022"), "PH"]]},
        "src": [("Cabinet d'Anwar Ibrahim", "https://en.wikipedia.org/wiki/Anwar_Ibrahim_cabinet")],
    },
    "parties": {
        "intro": ("Des coalitions plus que des partis, structurées par l'appartenance ethnique et religieuse.", "Coalitions more than parties, shaped by ethnicity and religion."),
        "list": [
            (("Pakatan Harapan", "Pakatan Harapan"), "PH", ("Réformiste multiethnique, au pouvoir", "Multi-ethnic reformist, in power"), ("Coalition d'Anwar : PKR, DAP (sino-malaisien) et Amanah.", "Anwar's coalition: PKR, DAP (Chinese-Malaysian) and Amanah.")),
            (("Barisan Nasional", "Barisan Nasional"), "BN", ("Nationaliste malais, au pouvoir", "Malay nationalist, in power"), ("Coalition dominée par l'UMNO, au pouvoir de l'indépendance à 2018.", "UMNO-led coalition, in power from independence to 2018.")),
            (("Perikatan Nasional", "Perikatan Nasional"), "PN", ("Islamo-conservateur, opposition", "Islamic-conservative, opposition"), ("PAS et Bersatu ; premier bloc chez les électeurs malais et dans plusieurs États du nord.", "PAS and Bersatu; the leading bloc among Malay voters and in several northern states.")),
            (("Gabungan Parti Sarawak", "Gabungan Parti Sarawak"), "GPS", ("Régionaliste, au pouvoir", "Regionalist, in power"), ("Domine le Sarawak, allié clé d'Anwar.", "Dominates Sarawak, a key Anwar ally.")),
            (("Gabungan Rakyat Sabah", "Gabungan Rakyat Sabah"), "GRS", ("Régionaliste", "Regionalist"), ("Gouverne le Sabah.", "Governs Sabah.")),
        ],
        "src": [("Wikipédia, prochaine élection générale", "https://en.wikipedia.org/wiki/Next_Malaysian_general_election")],
    },
    "elections": {
        "intro": ("La dernière élection générale.", "The latest general election."),
        "list": [
            {"k": ("GE15, 19 novembre 2022", "GE15, 19 November 2022"), "h": ("Premier Parlement sans majorité", "First hung parliament"),
             "p": ("Pakatan Harapan arrive en tête avec 82 sièges, devant Perikatan Nasional (74) et Barisan Nasional (30). Le roi charge Anwar Ibrahim de former un gouvernement d'unité avec le BN et les partis de Bornéo.", "Pakatan Harapan comes first with 82 seats, ahead of Perikatan Nasional (74) and Barisan Nasional (30). The King asks Anwar Ibrahim to form a unity government with BN and the Borneo parties."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2022_Malaysian_general_election")]},
            {"k": ("Malacca, 14 novembre 2026", "Malacca, 14 November 2026"), "h": ("L'UMNO garde l'État avec le PAS", "UMNO keeps the state with PAS"),
             "p": ("Alliance BN-PN : 24 sièges sur 28 (63 % des voix) ; Pakatan Harapan : 4.", "BN-PN alliance: 24 of 28 seats (63% of the vote); Pakatan Harapan: 4."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2026_Malacca_state_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La politique raciale et religieuse", "Race and religion"), ("Les droits spéciaux des Malais (bumiputera) et la place de l'islam structurent le débat.", "The special rights of Malays (bumiputera) and the place of Islam shape the debate.")),
            (("La corruption", "Corruption"), ("Le scandale du fonds 1MDB et la réduction de peine accordée à Najib Razak divisent la coalition.", "The 1MDB fund scandal and the sentence reduction granted to Najib Razak divide the coalition.")),
            (("Le coût de la vie", "Cost of living"), ("Réforme des subventions aux carburants et nouvelle taxe sur les ventes.", "Fuel subsidy reform and a new sales tax.")),
            (("Sabah et Sarawak", "Sabah and Sarawak"), ("Ces États de Bornéo réclament plus d'autonomie et une part accrue des revenus pétroliers.", "These Borneo states demand more autonomy and a bigger share of oil revenue.")),
            (("La mer de Chine méridionale", "The South China Sea"), ("Revendications concurrentes avec la Chine, gérées avec prudence.", "Competing claims with China, handled cautiously.")),
        ],
        "src": [("The Diplomat, décembre 2026", "https://thediplomat.com/2026/12/it-will-not-be-easy-anwar-ibrahims-fight-for-a-second-term/"), ("Malaysiakini", "https://www.malaysiakini.com/")],
    },
    "history": [
        ("1957", ("Indépendance de la Fédération de Malaisie.", "Independence of the Federation of Malaya.")),
        ("1963", ("Création de la Malaisie avec Sabah, Sarawak et Singapour.", "Malaysia formed with Sabah, Sarawak and Singapore.")),
        ("1965", ("Singapour quitte la fédération.", "Singapore leaves the federation.")),
        ("1969", ("Émeutes interethniques du 13 mai.", "13 May ethnic riots.")),
        ("1981", ("Mahathir Mohamad Premier ministre (jusqu'en 2003).", "Mahathir Mohamad prime minister (until 2003).")),
        ("1998", ("Limogeage et arrestation d'Anwar Ibrahim ; mouvement Reformasi.", "Anwar Ibrahim sacked and arrested; Reformasi movement.")),
        ("2018", ("Première alternance, après le scandale 1MDB.", "First change of power, after the 1MDB scandal.")),
        ("2020", ("Le « coup de Sheraton » fait tomber le gouvernement.", "The \"Sheraton Move\" brings down the government.")),
        ("2022", ("Anwar Ibrahim Premier ministre.", "Anwar Ibrahim becomes prime minister.")),
    ],
    "lexicon": [
        (("Yang di-Pertuan Agong", "Yang di-Pertuan Agong"), ("Titre du roi de Malaisie, élu par les sultans.", "The title of Malaysia's king, elected by the sultans.")),
        (("Bumiputera", "Bumiputera"), ("« Fils du sol » : Malais et peuples autochtones, bénéficiaires de politiques préférentielles.", "\"Sons of the soil\": Malays and indigenous peoples, who benefit from preferential policies.")),
        (("Gouvernement d'unité", "Unity government"), ("Coalition formée en 2022 entre anciens rivaux pour obtenir une majorité.", "The coalition formed in 2022 between former rivals to secure a majority.")),
        (("1MDB", "1MDB"), ("Fonds d'investissement public au cœur d'un détournement de plusieurs milliards de dollars.", "A state investment fund at the centre of a multibillion-dollar embezzlement.")),
    ],
    "sources": [
        (("Parlement de Malaisie", "Parliament of Malaysia"), "https://www.parlimen.gov.my/"),
        (("Commission électorale (SPR)", "Election Commission"), "https://www.spr.gov.my/"),
        (("Malay Mail", "Malay Mail"), "https://www.malaymail.com/"),
    ],
}
