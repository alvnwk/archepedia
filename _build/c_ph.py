"""Archè · Philippines. Vérifié le 20 décembre 2026."""
from common import ISSUES_I, secs
from c_bn import SEA

D9 = ("20 décembre 2026", "20 December 2026")

PH = {
    "name": ("Philippines", "Philippines"),
    "date": D9,
    "region": SEA,
    "desc": ("La vie politique philippine en clair : le président Ferdinand « Bongbong » Marcos Jr., la destitution de la vice-présidente Sara Duterte en décembre 2026, l'ancien président Rodrigo Duterte devant la CPI, le Congrès, les dynasties politiques et les enjeux. Archè, une création Nova Civic.",
             "Philippine politics explained: President Ferdinand \"Bongbong\" Marcos Jr., the removal of Vice-President Sara Duterte in December 2026, former president Rodrigo Duterte before the ICC, Congress, political dynasties and the issues. Archè, a Nova Civic creation."),
    "flag": ["#0038a8", "#0038a8", "#ffffff", "#ce1126", "#ce1126"],
    "lead": ("Les Philippines sont une république présidentielle inspirée des États-Unis, où le président et le vice-président sont élus séparément. Alliés en 2022, les clans Marcos et Duterte se sont violemment séparés : l'ancien président Rodrigo Duterte a été arrêté en mars 2025 et remis à la Cour pénale internationale pour sa « guerre contre la drogue », et sa fille, la vice-présidente Sara Duterte, a été destituée par le Sénat le 17 décembre 2026, après sa deuxième mise en accusation : condamnée par 15 voix contre 4 pour enrichissement inexpliqué, elle ne pourra plus exercer aucune fonction publique, ni se présenter à la présidentielle de 2028. Le président Marcos doit désigner un nouveau vice-président parmi les membres du Congrès, qui devra le confirmer.",
             "The Philippines is a presidential republic modelled on the United States, where the president and vice-president are elected separately. Allies in 2022, the Marcos and Duterte clans have split bitterly: former president Rodrigo Duterte was arrested in March 2025 and handed to the International Criminal Court over his \"war on drugs\", and his daughter, Vice-President Sara Duterte, was removed by the Senate on 17 December 2026 after her second impeachment: convicted by 15 votes to 4 over unexplained wealth, she is barred from any public office, including the 2028 presidential race. President Marcos must nominate a new vice-president from among the members of Congress, which must confirm the choice."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1987", "1987 constitution")),
        (("Président", "President"), ("Ferdinand Marcos Jr.", "Ferdinand Marcos Jr."), ("Depuis le 30 juin 2022, mandat unique de six ans", "Since 30 June 2022, single six-year term")),
        (("Vice-président", "Vice-President"), ("Poste vacant", "Vacant"), ("Depuis la destitution de Sara Duterte, le 17 décembre 2026", "Since Sara Duterte's removal on 17 December 2026")),
        (("Parlement", "Parliament"), ("Congrès", "Congress"), ("Sénat (24) et Chambre des représentants (317)", "Senate (24) and House of Representatives (317)")),
        (("Prochaine présidentielle", "Next presidential election"), ("Mai 2028", "May 2028"), ("Marcos ne peut pas se représenter", "Marcos cannot run again")),
        (("Capitale", "Capital"), ("Manille", "Manila"), ("Environ 115 millions d'habitants", "About 115 million people")),
        (("Archipel", "Archipelago"), ("Plus de 7 600 îles", "More than 7,600 islands"), ("Région autonome musulmane de Bangsamoro", "Muslim autonomous region of Bangsamoro")),
        (("Dans le monde", "In the world"), ("ASEAN, allié des États-Unis", "ASEAN, US ally"), ("Traité de défense mutuelle de 1951", "1951 Mutual Defense Treaty")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("Date à fixer", "Date to be set"), "h": ("Nomination d'un nouveau vice-président", "A new vice-president is nominated"), "p": ("Le président choisit un sénateur ou un député ; le Sénat et la Chambre doivent chacun le confirmer à la majorité de leurs membres. Marcos a annoncé un choix « dans les prochains jours ».", "The president picks a senator or House member; the Senate and the House must each confirm the choice by a majority of their members. Marcos said he would decide \"in the coming days\"."), "hot": True},
            {"d": ("Mai 2028", "May 2028"), "h": ("Élections générales", "General election"), "p": ("Président, vice-président, la moitié du Sénat et la Chambre.", "President, vice-president, half the Senate and the House.")},
        ],
        "next_src": [("Philstar, 17 décembre 2026", "https://www.philstar.com/headlines/2026/12/17/2577512/marcos-name-new-vp-in-coming-days-after-dutertes-removal"), ("Wikipédia, confirmation du vice-président (2026)", "https://en.wikipedia.org/wiki/2026_Philippine_vice_presidential_confirmation")],
        "news": [
            {"d": ("17 décembre 2026", "17 December 2026"), "h": ("Sara Duterte destituée", "Sara Duterte removed from office"), "p": ("Le Sénat, constitué en tribunal, la condamne par 15 voix contre 4 pour enrichissement inexpliqué (violation de la Constitution et trahison de la confiance publique). Elle perd son poste et ne pourra plus jamais exercer de fonction publique : c'est la première vice-présidente destituée de l'histoire du pays.", "The Senate, sitting as a court, convicts her by 15 votes to 4 over unexplained wealth (culpable violation of the constitution and betrayal of public trust). She loses her office and is permanently barred from public office: the first vice-president in the country's history to be removed."), "hot": True},
            {"d": ("4 décembre 2026", "4 December 2026"), "h": ("Sara Duterte témoigne", "Sara Duterte testifies"), "p": ("Devant les sénateurs, elle dénonce un procès « politisé » et promet de réfuter les accusations d'enrichissement inexpliqué.", "Before the senators, she denounces a \"politicised\" trial and promises to refute accusations of unexplained wealth.")},
            {"d": ("Octobre 2026", "October 2026"), "h": ("L'accusation resserre le dossier", "Prosecution narrows the case"), "p": ("Les procureurs retirent trois des quatre chefs d'accusation pour accélérer le procès.", "Prosecutors withdraw three of the four charges to speed up the trial.")},
            {"d": ("6 juillet 2026", "6 July 2026"), "h": ("Ouverture du procès", "Trial opens"), "p": ("Première vice-présidente jugée par le Sénat.", "The first vice-president tried by the Senate.")},
            {"d": ("11 mai 2026", "11 May 2026"), "h": ("Deuxième mise en accusation", "Second impeachment"), "p": ("La Chambre adopte les articles de mise en accusation par 257 voix contre 25 : trahison de la confiance publique, corruption, violation de la Constitution.", "The House adopts the articles of impeachment by 257 votes to 25: betrayal of public trust, graft, violation of the constitution.")},
            {"d": ("11 mars 2025", "11 March 2025"), "h": ("Rodrigo Duterte arrêté", "Rodrigo Duterte arrested"), "p": ("L'ancien président est remis à la CPI, à La Haye, pour crimes contre l'humanité liés à la « guerre contre la drogue ».", "The former president is handed to the ICC in The Hague for crimes against humanity linked to the \"war on drugs\".")},
        ],
        "src": [("Rappler, 17 décembre 2026", "https://www.rappler.com/philippines/vice-president-sara-duterte-convicted-impeachment-trial/"), ("ABS-CBN, 17 décembre 2026", "https://www.abs-cbn.com/news/nation/2026/12/17/sara-duterte-convicted-ousted-impeachment-trial-1659"), ("Al Jazeera, 4 décembre 2026", "https://www.aljazeera.com/news/2026/12/4/philippine-vp-duterte-blasts-persecution-at-impeachment-trial"),
                ("Wikipédia, deuxième mise en accusation", "https://en.wikipedia.org/wiki/Second_impeachment_of_Sara_Duterte")],
    },
    "regime": {
        "intro": ("Un régime présidentiel à l'américaine.", "A US-style presidential system."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Mandat unique de six ans", "A single six-year term"), "p": ("Chef de l'État et du gouvernement, il ne peut pas être réélu : une règle adoptée en 1987 après la dictature de Ferdinand Marcos père.", "Head of state and government, he cannot be re-elected: a rule adopted in 1987 after the dictatorship of Ferdinand Marcos Sr.")},
            {"k": ("Le vice-président", "The vice-president"), "h": ("Élu séparément", "Elected separately"), "p": ("Il peut venir d'un camp opposé au président et lui succède en cas de vacance.", "He or she can come from a camp opposed to the president and succeeds in case of vacancy.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("24 sénateurs nationaux", "24 national senators"), "p": ("Élus dans tout le pays pour six ans, renouvelés par moitié ; il juge les mises en accusation.", "Elected nationwide for six years, half renewed at a time; it tries impeachments.")},
            {"k": ("La Chambre des représentants", "The House of Representatives"), "h": ("Environ 317 députés", "About 317 members"), "p": ("Élus pour trois ans, dont un cinquième sur des listes de « partis représentatifs » de groupes sociaux.", "Elected for three years, a fifth of them from \"party-list\" groups representing social sectors.")},
        ],
        "callout": ("La destitution suppose l'accusation par un tiers des députés puis une condamnation par deux tiers des sénateurs.", "Removal requires impeachment by one third of House members, then conviction by two thirds of senators."),
        "src": [("Constitution de 1987 (Official Gazette)", "https://www.officialgazette.gov.ph/constitutions/1987-constitution/"), ("Wikipédia, procès de Sara Duterte", "https://en.wikipedia.org/wiki/Second_impeachment_of_Sara_Duterte")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 20 décembre 2026. La vice-présidence est vacante depuis la destitution de Sara Duterte.", "The main offices on 20 December 2026. The vice-presidency has been vacant since Sara Duterte's removal."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Ferdinand Marcos Jr.", "photo": "Ferdinand Marcos Jr.",
             "text": ("Fils de l'ancien dictateur Ferdinand Marcos, renversé en 1986, ancien sénateur.", "Son of former dictator Ferdinand Marcos, ousted in 1986, and a former senator."),
             "facts": [(("En fonction depuis", "In office since"), ("30 juin 2022", "30 June 2022"))]},
            {"role": ("Vice-présidente jusqu'au 17 décembre 2026", "Vice-President until 17 December 2026"), "name": "Sara Duterte", "photo": "Sara Duterte",
             "text": ("Ancienne maire de Davao, fille de Rodrigo Duterte ; ministre de l'Éducation jusqu'en 2024, avant sa rupture avec Marcos. Destituée par le Sénat et déclarée inéligible à vie.", "Former mayor of Davao and daughter of Rodrigo Duterte; education secretary until 2024, before her break with Marcos. Removed by the Senate and barred from office for life."),
             "facts": [(("Mandat", "Term"), ("30 juin 2022 - 17 décembre 2026", "30 June 2022 - 17 December 2026"))]},
        ],
        "table": {"h": ("Les présidents depuis 1986", "Presidents since 1986"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Corazon Aquino", "1986 - 1992"], ["Fidel Ramos", "1992 - 1998"], ["Joseph Estrada", "1998 - 2001"], ["Gloria Macapagal Arroyo", "2001 - 2010"],
                           ["Benigno Aquino III", "2010 - 2016"], ["Rodrigo Duterte", "2016 - 2022"], ["Ferdinand Marcos Jr.", ("depuis 2022", "since 2022")]]},
        "src": [("Présidence des Philippines", "https://pco.gov.ph/"), ("Wikipédia, deuxième mise en accusation", "https://en.wikipedia.org/wiki/Second_impeachment_of_Sara_Duterte")],
    },
    "parties": {
        "intro": ("Des partis faibles, dominés par des familles et des alliances changeantes.", "Weak parties, dominated by families and shifting alliances."),
        "list": [
            (("Partido Federal ng Pilipinas", "Partido Federal ng Pilipinas"), "PFP", ("Centre droit", "Centre-right"), ("Parti du président Marcos.", "President Marcos's party.")),
            (("Lakas–CMD", "Lakas–CMD"), "", ("Centre droit", "Centre-right"), ("Premier parti à la Chambre, allié du président.", "The largest party in the House, allied with the president.")),
            (("PDP", "PDP"), "", ("Populiste", "Populist"), ("Parti du clan Duterte.", "The Duterte clan's party.")),
            (("Parti libéral", "Liberal Party"), "LP", ("Centre gauche", "Centre-left"), ("Revenu au Sénat en 2025 avec Bam Aquino et Kiko Pangilinan.", "Back in the Senate in 2025 with Bam Aquino and Kiko Pangilinan.")),
            (("Akbayan", "Akbayan"), "", ("Gauche", "Left"), ("Liste sectorielle arrivée en tête du vote des « party-lists » en 2025.", "The sectoral list that topped the party-list vote in 2025.")),
        ],
        "src": [("Wikipédia, élections de mi-mandat de 2025", "https://en.wikipedia.org/wiki/2025_Philippine_general_election")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Présidentielle, 9 mai 2022", "Presidential, 9 May 2022"), "h": ("Victoire du ticket Marcos-Duterte", "Victory for the Marcos-Duterte ticket"),
             "p": ("En % des voix pour la présidence. Sara Duterte est élue vice-présidente avec 61,5 %.", "In % of votes for president. Sara Duterte is elected vice-president with 61.5%."),
             "bars": [("Ferdinand Marcos Jr.", 58.77), ("Leni Robredo", 27.94), ("Manny Pacquiao", 6.81), ("Isko Moreno", 3.59)],
             "src": [("Wikipédia, d'après la Comelec", "https://en.wikipedia.org/wiki/2022_Philippine_presidential_election")]},
            {"k": ("Mi-mandat, 12 mai 2025", "Midterms, 12 May 2025"), "h": ("Résultat partagé", "A mixed result"),
             "p": ("Les candidats proches des Duterte font mieux que prévu au Sénat, tandis que l'opposition libérale revient.", "Duterte-aligned candidates do better than expected in the Senate, while the liberal opposition returns."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Philippine_Senate_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La rivalité Marcos-Duterte", "The Marcos-Duterte rivalry"), ("Elle domine la vie politique jusqu'à 2028 ; destituée et inéligible à vie, Sara Duterte ne peut plus se présenter.", "It dominates politics until 2028; removed and barred for life, Sara Duterte can no longer run.")),
            (("La « guerre contre la drogue »", "The \"war on drugs\""), ("Plus de 6 000 morts selon la police, bien davantage selon les ONG ; procès de Rodrigo Duterte à la CPI.", "More than 6,000 dead according to the police, far more according to NGOs; Rodrigo Duterte's trial at the ICC.")),
            (("La mer de Chine méridionale", "The South China Sea"), ("Incidents répétés avec les garde-côtes chinois ; Manille s'appuie sur la sentence arbitrale de 2016.", "Repeated incidents with the Chinese coast guard; Manila relies on the 2016 arbitral award.")),
            (("La corruption", "Corruption"), ("Le scandale des fonds de lutte contre les inondations a provoqué des manifestations en 2025.", "The flood-control funds scandal sparked protests in 2025.")),
            (("Les dynasties", "Dynasties"), ("Une grande partie des élus appartient à des familles politiques ; la loi anti-dynasties prévue par la Constitution n'a jamais été votée.", "Many elected officials belong to political families; the anti-dynasty law called for by the constitution has never been passed.")),
        ],
        "src": [("Rappler", "https://www.rappler.com/"), ("Human Rights Watch, Philippines", "https://www.hrw.org/asia/philippines")],
    },
    "history": [
        ("1898", ("Fin de la domination espagnole ; colonie américaine.", "End of Spanish rule; American colony.")),
        ("1946", ("Indépendance.", "Independence.")),
        ("1972", ("Ferdinand Marcos impose la loi martiale.", "Ferdinand Marcos imposes martial law.")),
        ("1986", ("Révolution du « People Power » ; Corazon Aquino présidente.", "\"People Power\" revolution; Corazon Aquino president.")),
        ("1987", ("Constitution actuelle.", "Current constitution.")),
        ("2001", ("Deuxième « People Power » contre Joseph Estrada.", "Second \"People Power\" against Joseph Estrada.")),
        ("2016", ("Élection de Rodrigo Duterte ; sentence arbitrale sur la mer de Chine.", "Rodrigo Duterte elected; South China Sea arbitral award.")),
        ("2022", ("Retour des Marcos au pouvoir.", "The Marcos family returns to power.")),
        ("2025", ("Arrestation de Rodrigo Duterte.", "Rodrigo Duterte arrested.")),
        ("2026", ("Destitution de la vice-présidente Sara Duterte.", "Vice-President Sara Duterte removed from office.")),
    ],
    "lexicon": [
        (("People Power", "People Power"), ("Soulèvements pacifiques de 1986 et 2001 qui ont renversé deux présidents.", "The peaceful uprisings of 1986 and 2001 that toppled two presidents.")),
        (("Party-list", "Party-list"), ("Sièges de députés réservés à des groupes représentant des secteurs sociaux.", "House seats reserved for groups representing social sectors.")),
        (("UniTeam", "UniTeam"), ("Alliance Marcos-Duterte de 2022, rompue en 2024.", "The 2022 Marcos-Duterte alliance, broken in 2024.")),
        (("Comelec", "Comelec"), ("Commission électorale.", "Commission on Elections.")),
    ],
    "sources": [
        (("Official Gazette", "Official Gazette"), "https://www.officialgazette.gov.ph/"),
        (("Sénat des Philippines", "Senate of the Philippines"), "https://legacy.senate.gov.ph/"),
        (("Rappler", "Rappler"), "https://www.rappler.com/"),
    ],
}
