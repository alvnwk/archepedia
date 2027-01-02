"""Archè · Jordanie / Jordan. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, SECTIONS
from c_iq import ME

D9 = ("9 décembre 2026", "9 December 2026")

JO = {
    "name": ("Jordanie", "Jordan"),
    "date": D9,
    "region": ME,
    "desc": ("La vie politique jordanienne en clair : le roi Abdallah II, le gouvernement de Jafar Hassan, une Chambre élue en 2024 où le Front d'action islamique est le premier parti, et la réforme qui doit renforcer les partis. Archè, une création Stoicism.",
             "Jordanian politics explained: King Abdullah II, Jafar Hassan's government, a House elected in 2024 where the Islamic Action Front is the largest party, and the reform meant to strengthen parties. Archè, a Stoicism creation."),
    "flag": ["#000000", "#ffffff", "#007a3d", "#ce1126"],
    "lead": ("La Jordanie est une monarchie constitutionnelle où le roi garde l'essentiel du pouvoir : il nomme le Premier ministre et le Sénat, peut dissoudre la Chambre et commande l'armée. Le Parlement élu a peu de poids, mais une réforme lancée en 2022 doit progressivement réserver davantage de sièges aux partis nationaux. Aux élections de septembre 2024, le Front d'action islamique, branche politique des Frères musulmans, est arrivé en tête. En 2025, les autorités ont interdit la confrérie après l'arrestation d'un groupe accusé de préparer des attaques ; le parti, lui, siège toujours. Voisin d'Israël, de la Cisjordanie, de la Syrie et de l'Irak, le royaume accueille l'une des plus fortes proportions de réfugiés au monde.",
             "Jordan is a constitutional monarchy in which the king keeps most power: he appoints the prime minister and the Senate, can dissolve the House and commands the army. The elected parliament has little weight, but a reform launched in 2022 is meant to gradually reserve more seats for national parties. In the September 2024 election, the Islamic Action Front, the political arm of the Muslim Brotherhood, came first. In 2025 the authorities banned the Brotherhood after arresting a group accused of plotting attacks; the party itself still sits in parliament. Bordering Israel, the West Bank, Syria and Iraq, the kingdom hosts one of the world's highest proportions of refugees."),
    "facts": [
        (("Régime", "System"), ("Monarchie constitutionnelle", "Constitutional monarchy"), ("Constitution de 1952, révisée en 2022", "1952 constitution, amended in 2022")),
        (("Roi", "King"), ("Abdallah II", "Abdullah II"), ("Depuis le 7 février 1999 ; prince héritier : Hussein", "Since 7 February 1999; crown prince: Hussein")),
        (("Premier ministre", "Prime Minister"), ("Jafar Hassan", "Jafar Hassan"), ("Nommé par le roi le 15 septembre 2024", "Appointed by the king on 15 September 2024")),
        (("Parlement", "Parliament"), ("Chambre des députés (138) et Sénat (69)", "House of Representatives (138) and Senate (69)"), ("Le Sénat est entièrement nommé par le roi", "The Senate is entirely appointed by the king")),
        (("Dernières élections", "Last election"), ("10 septembre 2024", "10 September 2024"), ("Participation : 32,25 %", "Turnout: 32.25%")),
        (("Prochaines élections", "Next election"), ("2028", "2028"), ("Mandat de quatre ans", "Four-year term")),
        (("Capitale", "Capital"), ("Amman", "Amman"), ("Environ 11,5 millions d'habitants", "About 11.5 million people")),
        (("Dans le monde", "In the world"), ("Ligue arabe, allié des États-Unis", "Arab League, US ally"), ("Traité de paix avec Israël depuis 1994", "Peace treaty with Israel since 1994")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("2028", "2028"), "h": ("Élections législatives", "Parliamentary election"), "p": ("La part des sièges réservés aux listes de partis nationaux doit passer de 30 % à 50 %, selon la réforme de 2022.", "The share of seats reserved for national party lists is due to rise from 30% to 50%, under the 2022 reform.")},
        ],
        "next_src": [("Commission électorale indépendante", "https://iec.jo/en"), ("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Jordanian_general_election")],
        "news": [
            {"d": ("2 janvier 2027", "2 January 2027"), "h": ("Sept missiles iraniens abattus", "Seven Iranian missiles shot down"), "p": ("L'armée annonce avoir détruit sept missiles balistiques tirés d'Iran, après la reprise des frappes américaines et israéliennes.", "The army says it destroyed seven ballistic missiles fired from Iran, after US and Israeli strikes resumed."), "hot": True},
            {"d": ("Décembre 2026", "December 2026"), "h": ("La Chambre approuve le budget 2027", "The lower house approves the 2027 budget"), "p": ("Un budget record, avec la première hausse directe des salaires publics depuis 2011.", "A record budget, with the first direct public pay raise since 2011.")},
            {"d": ("2 novembre 2026", "2 November 2026"), "h": ("Ouverture de la session parlementaire", "Parliament session opens"), "p": ("Le roi avait reporté l'ouverture de la session ordinaire au 2 novembre ; la Chambre élit son bureau.", "The king had postponed the opening of the ordinary session to 2 November; the House elects its leadership.")},
            {"d": ("Avril 2025", "April 2025"), "h": ("Les Frères musulmans interdits", "Muslim Brotherhood banned"), "p": ("Après l'arrestation de 16 personnes accusées de préparer des attaques à la roquette et au drone, le gouvernement interdit la confrérie et saisit ses biens. Le Front d'action islamique n'est pas dissous.", "After 16 people were arrested on charges of plotting rocket and drone attacks, the government bans the Brotherhood and seizes its assets. The Islamic Action Front is not dissolved."), "hot": True},
            {"d": ("Septembre 2024", "September 2024"), "h": ("Le Front d'action islamique en tête", "Islamic Action Front comes first"), "p": ("Le parti islamiste obtient 31 des 138 sièges, son meilleur résultat depuis des décennies.", "The Islamist party wins 31 of the 138 seats, its best result in decades.")},
        ],
        "src": [("Al Jazeera, 2 janvier 2027, pays du Golfe", "https://www.aljazeera.com/news/2027/1/2/alerts-issued-as-iran-attacks-gulf-nations-in-response-to-us-israel-strikes"), ("Forbes Middle East", "https://forbesmiddleeast.com/industry/economy/jordans-lower-house-backs-record-2027-budget-with-first-direct-pay-raise-since-2011"), ("Jordan Times, 2 novembre 2026", "https://jordantimes.com/jordantimes/uploads/pdf/2026/11/02/-20261102-1.pdf"), ("Al Jazeera, avril 2025", "https://www.aljazeera.com/news/2025/4/23/jordan-outlaws-muslim-brotherhood-group-confiscates-assets"),
                ("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Jordanian_general_election")],
    },
    "regime": {
        "intro": ("Un pouvoir royal fort, un Parlement en cours de réforme.", "Strong royal power, a parliament under reform."),
        "cards": [
            {"k": ("Le roi", "The King"), "h": ("Chef de l'État et de l'exécutif", "Head of state and of the executive"), "p": ("Il nomme et révoque le Premier ministre, nomme les sénateurs et les juges, convoque, ajourne ou dissout le Parlement, et ratifie les lois.", "He appoints and dismisses the prime minister, appoints senators and judges, convenes, adjourns or dissolves parliament, and ratifies laws.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Responsable devant la Chambre", "Accountable to the House"), "p": ("Il doit obtenir la confiance des députés, qui peuvent le censurer ; en pratique, les gouvernements sont choisis par le palais.", "It must win the confidence of MPs, who can censure it; in practice, governments are chosen by the palace.")},
            {"k": ("La Chambre des députés", "House of Representatives"), "h": ("138 élus pour quatre ans", "138 members for four years"), "p": ("97 sièges sont élus dans 18 circonscriptions locales, 41 sur des listes nationales de partis ; 18 sièges sont réservés aux femmes.", "97 seats are elected in 18 local districts and 41 on national party lists; 18 seats are reserved for women.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("69 membres nommés", "69 appointed members"), "p": ("Nommé par le roi, il doit approuver les lois votées par la Chambre.", "Appointed by the king, it must approve the laws passed by the House.")},
        ],
        "callout": ("La réforme de 2022, issue d'une commission royale, prévoit que les partis nationaux occupent 65 % des sièges d'ici 2032, pour aboutir à des gouvernements issus de majorités parlementaires.", "The 2022 reform, drawn up by a royal commission, plans for national parties to hold 65% of seats by 2032, leading to governments drawn from parliamentary majorities."),
        "src": [("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/Jordan_2016"), ("Commission électorale indépendante", "https://iec.jo/en")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Roi", "King"), "name": "Abdallah II", "photo": "Abdallah II", "wp": "Abdullah II of Jordan",
             "text": ("Fils du roi Hussein, il règne depuis 1999. Il fixe les grandes orientations, notamment en politique étrangère et de défense.", "Son of King Hussein, he has reigned since 1999. He sets the main policy lines, especially on foreign affairs and defence."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("7 février 1999", "7 February 1999"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Jafar Hassan", "photo": "Jafar Hassan",
             "text": ("Ancien directeur du cabinet du roi et ancien ministre du Plan, sans étiquette. Il est aussi ministre de la Défense.", "Former head of the king's office and former planning minister, with no party label. He is also defence minister."),
             "facts": [(("En fonction depuis", "In office since"), ("15 septembre 2024", "15 September 2024"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Hussein bin Abdullah", ("Prince héritier", "Crown Prince"), ""),
            ("Ayman Safadi", ("Vice-Premier ministre, Affaires étrangères", "Deputy Prime Minister, Foreign Affairs"), ""),
            ("Faisal al-Fayez", ("Président du Sénat", "Speaker of the Senate"), ""),
        ],
        "src": [("Cour royale hachémite", "https://rhc.jo/en"), ("Wikipédia, Jafar Hassan", "https://en.wikipedia.org/wiki/Jafar_Hassan")],
    },
    "parl": {
        "chambers": [
            {"name": ("Chambre des députés", "House of Representatives"), "meta": ("Élue le 10 septembre 2024", "Elected on 10 September 2024"), "rows": 7, "maj": 70,
             "groups": [["IAF", ("Front d'action islamique", "Islamic Action Front"), 31, "#2e7d32"], ["Mithaq", ("Parti de la Charte nationale", "National Charter Party"), 21, "#1565c0"],
                        ["Eradah", ("Eradah", "Eradah"), 19, "#00897b"], ["Taqaddum", ("Parti du progrès", "Progress Party"), 8, "#f9a825"],
                        ["NIP", ("Parti national islamique", "National Islamic Party"), 7, "#689f38"], ["Autres", ("Autres partis", "Other parties"), 18, "#8d6e63"],
                        ["Loc", ("Élus de listes locales sans parti national", "Local-list members without a national party"), 34, "#9e9e9e"]],
             "note": ("Les blocs se recomposent au fil des sessions. La plupart des partis autres que le Front d'action islamique soutiennent le gouvernement.", "Blocs reshape from one session to the next. Most parties other than the Islamic Action Front support the government."),
             "src": [("Commission électorale indépendante", "https://iec.jo/en"), ("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Jordanian_general_election")]},
        ],
    },
    "parties": {
        "intro": ("Des partis jeunes, souvent proches du pouvoir, face à une opposition islamiste organisée.", "Young parties, often close to the authorities, facing an organised Islamist opposition."),
        "list": [
            (("Parti Umma (ex-Front d'action islamique)", "Umma Party (formerly Islamic Action Front)"), "IAF", ("Islamiste, opposition", "Islamist, opposition"), ("Issu des Frères musulmans ; premier parti en 2024 sous le nom de Front d'action islamique, rebaptisé en 2026 ; principale voix critique, notamment sur Gaza.", "Born of the Muslim Brotherhood; the largest party in 2024 as the Islamic Action Front, renamed in 2026; the main critical voice, especially on Gaza.")),
            (("Parti de la Charte nationale (Mithaq)", "National Charter Party (Mithaq)"), "Mithaq", ("Centriste, loyaliste", "Centrist, loyalist"), ("Deuxième force, proche des institutions.", "The second force, close to the establishment.")),
            (("Eradah", "Eradah"), "Eradah", ("Centriste, loyaliste", "Centrist, loyalist"), ("Fondé en 2022, présent dans tout le pays.", "Founded in 2022, present across the country.")),
            (("Parti du progrès (Taqaddum)", "Progress Party (Taqaddum)"), "Taqaddum", ("Centre droit", "Centre-right"), ("Libéral sur l'économie.", "Economically liberal.")),
            (("Parti démocratique civil", "Civil Democratic Party"), "CDP", ("Gauche libérale", "Liberal left"), ("Petite formation laïque.", "A small secular party.")),
        ],
        "src": [("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Jordanian_general_election")],
    },
    "elections": {
        "intro": ("Les élections de 2024, premières après la réforme.", "The 2024 election, the first after the reform."),
        "list": [
            {"k": ("Législatives, 10 septembre 2024", "Parliamentary election, 10 September 2024"), "h": ("Poussée islamiste", "Islamist surge"),
             "p": ("Sièges obtenus par les principaux partis, sur 138 :", "Seats won by the main parties, out of 138:"),
             "stack": [(("Front d'action islamique", "Islamic Action Front"), 31, "#2e7d32"), ("Mithaq", 21, "#1565c0"), ("Eradah", 19, "#00897b"), ("Taqaddum", 8, "#f9a825"),
                       (("Parti national islamique", "National Islamic Party"), 7, "#689f38"), (("Autres partis", "Other parties"), 18, "#8d6e63"), (("Listes locales", "Local lists"), 34, "#9e9e9e")],
             "aria": ("Sièges à la Chambre", "Seats in the House"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Jordanian_general_election")]},
        ],
        "systems": [
            {"k": ("Deux bulletins", "Two ballots"), "h": ("Local et national", "Local and national"), "p": ("Chaque électeur vote pour une liste dans sa circonscription (97 sièges) et pour une liste de parti nationale (41 sièges, seuil de 2,5 %).", "Each voter picks a list in their district (97 seats) and a national party list (41 seats, 2.5% threshold).")},
            {"k": ("Sièges réservés", "Reserved seats"), "h": ("Femmes, chrétiens, Tcherkesses", "Women, Christians, Circassians"), "p": ("Des sièges sont garantis aux femmes ainsi qu'aux minorités chrétienne, tcherkesse et tchétchène.", "Seats are guaranteed for women and for the Christian, Circassian and Chechen minorities.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Gaza et la Cisjordanie", "Gaza and the West Bank"), ("Environ la moitié des Jordaniens sont d'origine palestinienne ; la guerre à Gaza a provoqué de fortes mobilisations.", "About half of Jordanians are of Palestinian origin; the war in Gaza sparked large protests.")),
            (("L'économie", "The economy"), ("Chômage élevé, surtout chez les jeunes, dette publique lourde et programme avec le FMI.", "High unemployment, especially among the young, heavy public debt and an IMF programme.")),
            (("Les réfugiés", "Refugees"), ("Des centaines de milliers de Syriens, dont une partie commence à rentrer depuis la chute d'Assad.", "Hundreds of thousands of Syrians, some of whom have begun to return since Assad's fall.")),
            (("L'eau", "Water"), ("L'un des pays les plus pauvres en eau du monde.", "One of the world's most water-scarce countries.")),
            (("Les libertés", "Freedoms"), ("Une loi sur la cybercriminalité de 2023 est critiquée pour restreindre la liberté d'expression.", "A 2023 cybercrime law is criticised for restricting free speech.")),
        ],
        "src": [("Human Rights Watch, Jordanie", "https://www.hrw.org/middle-east/n-africa/jordan"), ("Banque mondiale, Jordanie", "https://www.worldbank.org/en/country/jordan")],
    },
    "history": [
        ("1921", ("Émirat de Transjordanie, sous mandat britannique.", "Emirate of Transjordan, under British mandate.")),
        ("1946", ("Indépendance du royaume.", "Independence of the kingdom.")),
        ("1952", ("Adoption de la Constitution ; Hussein devient roi l'année suivante.", "Constitution adopted; Hussein becomes king the following year.")),
        ("1967", ("Perte de la Cisjordanie et de Jérusalem-Est lors de la guerre des Six Jours.", "West Bank and East Jerusalem lost in the Six-Day War.")),
        ("1970", ("« Septembre noir » : affrontements avec les groupes palestiniens.", "\"Black September\": clashes with Palestinian groups.")),
        ("1989", ("Retour des élections législatives.", "Parliamentary elections resume.")),
        ("1994", ("Traité de paix avec Israël.", "Peace treaty with Israel.")),
        ("1999", ("Abdallah II succède à son père.", "Abdullah II succeeds his father.")),
        ("2022", ("Réforme électorale et constitutionnelle.", "Electoral and constitutional reform.")),
    ],
    "lexicon": [
        (("Hachémites", "Hashemites"), ("Dynastie régnante, qui revendique une descendance du prophète Mahomet.", "The ruling dynasty, which claims descent from the Prophet Muhammad.")),
        (("Front d'action islamique", "Islamic Action Front"), ("Parti fondé en 1992 par les Frères musulmans.", "Party founded in 1992 by the Muslim Brotherhood.")),
        (("Liste nationale", "National list"), ("Liste de parti présentée dans tout le pays, créée par la réforme de 2022.", "A party list standing nationwide, created by the 2022 reform.")),
    ],
    "sources": [
        (("Cour royale hachémite", "Royal Hashemite Court"), "https://rhc.jo/en"),
        (("Commission électorale indépendante", "Independent Election Commission"), "https://iec.jo/en"),
        (("Jordan Times", "Jordan Times"), "https://jordantimes.com/"),
    ],
}
