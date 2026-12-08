"""Archè · Tunisie / Tunisia. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_dz import NAF

D8 = ("8 décembre 2026", "8 December 2026")

TN = {
    "name": ("Tunisie", "Tunisia"),
    "date": D8,
    "region": NAF,
    "desc": ("La vie politique tunisienne en clair : le président Kaïs Saïed et la Constitution de 2022, la Première ministre Sarra Zaafrani Zenzri, le Parlement, les procès d'opposants et les enjeux économiques. Archè, une création Nova Civic.",
             "Tunisian politics explained: President Kais Saied and the 2022 constitution, Prime Minister Sarra Zaafrani Zenzri, parliament, trials of opponents and economic issues. Archè, a Nova Civic creation."),
    "flag": ["#e70013", "#ffffff", "#e70013"],
    "lead": ("Berceau des printemps arabes en 2011, la Tunisie a été la seule démocratie issue de ces révoltes jusqu'en juillet 2021, quand le président Kaïs Saïed a suspendu le Parlement et pris les pleins pouvoirs. Une nouvelle Constitution, adoptée par référendum en 2022, a installé un régime présidentiel. Réélu en 2024 avec 90 % des voix et une faible participation, il gouverne par Premiers ministres successifs. De nombreux opposants ont été condamnés à de lourdes peines.",
             "The cradle of the Arab Spring in 2011, Tunisia was the only democracy to emerge from those uprisings until July 2021, when President Kais Saied suspended parliament and took full powers. A new constitution, adopted by referendum in 2022, set up a presidential system. Re-elected in 2024 with 90% of the vote on a low turnout, he governs through successive prime ministers. Many opponents have received heavy sentences."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2022", "2022 constitution")),
        (("Président", "President"), ("Kaïs Saïed", "Kais Saied"), ("Depuis 2019, réélu en octobre 2024", "Since 2019, re-elected in October 2024")),
        (("Première ministre", "Prime minister"), ("Sarra Zaafrani Zenzri", "Sarra Zaafrani Zenzri"), ("Depuis mars 2025", "Since March 2025")),
        (("Parlement", "Parliament"), ("Bicaméral", "Bicameral"), ("Assemblée des représentants du peuple et Conseil des régions", "Assembly of People's Representatives and Council of Regions")),
        (("Prochaine présidentielle", "Next presidential election"), ("2029", "2029"), ("Mandat de cinq ans", "Five-year term")),
        (("Participation en 2024", "2024 turnout"), ("Environ 29 %", "About 29%"), ("Présidentielle du 6 octobre", "Presidential vote of 6 October")),
        (("Capitale", "Capital"), ("Tunis", "Tunis"), ("Environ 12 millions d'habitants", "About 12 million people")),
        (("Révolution", "Revolution"), ("14 janvier 2011", "14 January 2011"), ("Fuite de Ben Ali", "Ben Ali flees")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("2029", "2029"), "h": ("Élection présidentielle", "Presidential election"), "p": ("Fin du second mandat de Kaïs Saïed, réélu en octobre 2024.", "End of Kais Saied's second term, after his re-election in October 2024.")},
        ],
        "next_src": [("Constitution de 2022", "https://www.constituteproject.org/constitution/Tunisia_2022")],
        "news": [
            {"d": ("16 novembre 2026", "16 November 2026"), "h": ("Le président reçoit la Première ministre", "The president meets the prime minister"), "p": ("Kaïs Saïed demande des mesures contre la hausse des prix et les pénuries.", "Kais Saied calls for measures against rising prices and shortages.")},
            {"d": ("Septembre 2026", "September 2026"), "h": ("Peines confirmées en cassation", "Sentences upheld on final appeal"), "p": ("La Cour de cassation confirme les condamnations, jusqu'à 45 ans de prison, de dizaines d'opposants accusés de « complot contre la sûreté de l'État ».", "The Court of Cassation upholds the convictions, up to 45 years in prison, of dozens of opponents accused of “conspiracy against state security”."), "hot": True},
            {"d": ("Février 2026", "February 2026"), "h": ("Deuxième affaire de « complot »", "Second “conspiracy” case"), "p": ("En appel, des peines alourdies pour des responsables d'Ennahdha et d'anciens cadres de la sécurité.", "On appeal, heavier sentences for Ennahda officials and former security officers.")},
        ],
        "src": [("APA News, novembre 2026", "https://fr.apanews.net/?p=335774"), ("Al Jazeera, septembre 2026", "https://www.aljazeera.com/news/2026/9/3/tunisias-top-court-upholds-conviction-of-opposition-figures-activists"),
                ("Al-Monitor, février 2026", "https://www.al-monitor.com/originals/2026/02/tunisia-upholds-and-increases-jail-terms-opponents-and-security-officials")],
    },
    "regime": {
        "intro": ("Depuis 2022, le président concentre l'essentiel des pouvoirs.", "Since 2022, the president holds most powers."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Au centre du pouvoir", "At the centre of power"), "p": ("Élu au suffrage direct pour cinq ans, il nomme et révoque le gouvernement, qui n'est responsable que devant lui.", "Directly elected for five years, he appoints and dismisses the government, which answers only to him.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Exécutant", "Executing"), "p": ("La Première ministre applique la politique fixée par le président ; elle est la quatrième depuis 2021.", "The prime minister carries out the policy set by the president; she is the fourth since 2021.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres aux pouvoirs réduits", "Two chambers with limited powers"), "p": ("L'Assemblée des représentants du peuple, 161 élus en 2022-2023 avec environ 11 % de participation, et le Conseil national des régions et des districts.", "The Assembly of People's Representatives, 161 members elected in 2022-2023 on about 11% turnout, and the National Council of Regions and Districts.")},
            {"k": ("La justice", "The judiciary"), "h": ("Sous contrôle", "Under control"), "p": ("Le président a dissous le Conseil supérieur de la magistrature en 2022 et révoqué des dizaines de juges.", "The president dissolved the Supreme Judicial Council in 2022 and dismissed dozens of judges.")},
        ],
        "callout": ("Kaïs Saïed présente ses mesures comme une correction de la « décennie noire » ; ses opposants parlent de coup de force contre la démocratie née en 2011.", "Kais Saied presents his measures as correcting the “black decade”; his opponents call it a power grab against the democracy born in 2011."),
        "src": [("Constitution de 2022", "https://www.constituteproject.org/constitution/Tunisia_2022"), ("Al Jazeera, mars 2025", "https://www.aljazeera.com/news/2025/3/21/tunisias-saeid-sacks-premier-as-economic-and-political-crisis-deepens")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Kaïs Saïed", "photo": "Kaïs Saïed",
             "text": ("Ancien professeur de droit constitutionnel, élu en 2019 sans parti.", "A former constitutional law professor, elected in 2019 without a party."),
             "facts": [(("En fonction depuis", "In office since"), ("23 octobre 2019", "23 October 2019"))]},
            {"role": ("Cheffe du gouvernement", "Head of government"), "name": "Sarra Zaafrani Zenzri", "photo": "Sarra Zaafrani Zenzri",
             "text": ("Ingénieure, ancienne ministre de l'Équipement ; deuxième femme à ce poste.", "An engineer and former infrastructure minister; the second woman in the post."),
             "facts": [(("En fonction depuis", "In office since"), ("21 mars 2025", "21 March 2025"))]},
        ],
        "src": [("Agenzia Nova", "https://www.agenzianova.com/en/news/tunisia-chi-e-sarra-zaafrani-zanzri-seconda-donna-premier-della-storia-del-paese/")],
    },
    "parties": {
        "intro": ("Les partis comptent peu dans le système de 2022 : les députés sont élus à titre individuel.", "Parties count for little under the 2022 system: deputies are elected as individuals."),
        "list": [
            (("Ennahdha", "Ennahda"), "", ("Islamo-conservateur, opposition", "Islamist-conservative, opposition"), ("Premier parti après 2011 ; son chef Rached Ghannouchi est en prison depuis 2023.", "The leading party after 2011; its leader Rached Ghannouchi has been in prison since 2023.")),
            (("Parti destourien libre", "Free Destourian Party"), "PDL", ("Nationaliste, opposition", "Nationalist, opposition"), ("Héritier du régime Ben Ali ; sa cheffe Abir Moussi est détenue.", "Heir to the Ben Ali regime; its leader Abir Moussi is in detention.")),
            (("Front de salut national", "National Salvation Front"), "", ("Coalition d'opposition", "Opposition coalition"), ("Dirigé par Ahmed Néjib Chebbi, condamné en 2025.", "Led by Ahmed Néjib Chebbi, convicted in 2025.")),
        ],
        "src": [("Amnesty International", "https://www.amnestyusa.org/press-releases/tunisia-authorities-intensify-crackdown-on-ennahda-party-leadership-in-conspiracy-2-appeal/")],
    },
    "elections": {
        "intro": ("Les derniers scrutins.", "The latest votes."),
        "list": [
            {"k": ("Présidentielle, 6 octobre 2024", "Presidential, 6 October 2024"), "h": ("Kaïs Saïed réélu", "Kais Saied re-elected"),
             "p": ("Environ 90,7 % des voix, avec 28,8 % de participation. Ses principaux rivaux avaient été écartés ou emprisonnés.", "About 90.7% of the vote, on 28.8% turnout. His main rivals had been excluded or jailed."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Tunisian_presidential_election")]},
            {"k": ("Référendum constitutionnel, 25 juillet 2022", "Constitutional referendum, 25 July 2022"), "h": ("Oui à 94,6 %", "94.6% yes"),
             "p": ("Participation d'environ 30 %.", "Turnout of about 30%."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2022_Tunisian_constitutional_referendum")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les libertés", "Freedoms"), ("Opposants, avocats et journalistes poursuivis ; le pouvoir rejette les accusations de persécution.", "Opponents, lawyers and journalists prosecuted; the government rejects accusations of persecution.")),
            (("L'économie", "The economy"), ("Croissance faible, chômage des jeunes et pénuries ; le président refuse les conditions du FMI.", "Weak growth, youth unemployment and shortages; the president rejects IMF conditions.")),
            (("Les migrations", "Migration"), ("Point de départ vers l'Italie ; accord avec l'Union européenne en 2023.", "A departure point for Italy; an agreement with the European Union in 2023.")),
        ],
        "src": [("Human Rights Watch, rapport 2026", "https://www.ecoi.net/en/document/2136271.html")],
    },
    "history": [
        ("1956", ("Indépendance ; Habib Bourguiba au pouvoir.", "Independence; Habib Bourguiba in power.")),
        ("1987", ("Zine el-Abidine Ben Ali écarte Bourguiba.", "Zine el-Abidine Ben Ali removes Bourguiba.")),
        ("2011", ("Révolution ; fuite de Ben Ali.", "Revolution; Ben Ali flees.")),
        ("2014", ("Nouvelle Constitution démocratique.", "New democratic constitution.")),
        ("2015", ("Prix Nobel de la paix pour le Quartet du dialogue national.", "Nobel Peace Prize for the National Dialogue Quartet.")),
        ("2021", ("Kaïs Saïed suspend le Parlement.", "Kais Saied suspends parliament.")),
        ("2022", ("Nouvelle Constitution par référendum.", "New constitution by referendum.")),
    ],
    "lexicon": [
        (("25 juillet", "25 July"), ("Date du coup de force de 2021, devenue le nom du processus engagé par le président.", "The date of the 2021 power grab, now the name of the president's process.")),
        (("ARP", "ARP"), ("Assemblée des représentants du peuple.", "Assembly of People's Representatives.")),
    ],
    "sources": [
        (("Présidence de la République tunisienne", "Tunisian Presidency"), "https://www.carthage.tn/"),
        (("Al Jazeera, Tunisie", "Al Jazeera, Tunisia"), "https://www.aljazeera.com/where/tunisia/"),
        (("Constitute Project, Constitution de 2022", "Constitute Project, 2022 constitution"), "https://www.constituteproject.org/constitution/Tunisia_2022"),
    ],
}
