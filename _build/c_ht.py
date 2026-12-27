"""Archè · Haïti. Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs
from c_cu import CAR

D16 = ("16 décembre 2026", "16 December 2026")

HT = {
    "name": ("Haïti", "Haiti"),
    "date": D16,
    "region": CAR,
    "desc": ("La vie politique haïtienne en clair : la transition après l'assassinat de Jovenel Moïse, le Premier ministre Alix Didier Fils-Aimé, la fin du Conseil présidentiel de transition, la crise des gangs, les élections prévues en 2027 et les enjeux. Archè, une création Stoicism.",
             "Haitian politics explained: the transition after Jovenel Moïse's assassination, Prime Minister Alix Didier Fils-Aimé, the end of the Transitional Presidential Council, the gang crisis, the elections planned for 2027 and the issues. Archè, a Stoicism creation."),
    "flag": ["#00209f", "#d21034", "#ffffff"],
    "lead": ("Haïti n'a plus aucun élu au niveau national depuis janvier 2023. Après l'assassinat du président Jovenel Moïse en juillet 2021, le pays a été dirigé par des Premiers ministres non élus, puis, d'avril 2024 au 7 février 2026, par un Conseil présidentiel de transition. Depuis la fin de son mandat, le Premier ministre Alix Didier Fils-Aimé exerce seul le pouvoir exécutif. Des gangs armés contrôlent la plus grande partie de Port-au-Prince. Le Conseil électoral provisoire a fixé le premier tour des élections générales au 18 juillet 2027, après plusieurs reports.",
             "Haiti has had no elected official at national level since January 2023. After President Jovenel Moïse was assassinated in July 2021, the country was run by unelected prime ministers and then, from April 2024 to 7 February 2026, by a Transitional Presidential Council. Since its mandate ended, Prime Minister Alix Didier Fils-Aimé has held executive power alone. Armed gangs control most of Port-au-Prince. The Provisional Electoral Council has set the first round of the general election for 18 July 2027, after several postponements."),
    "facts": [
        (("Régime", "System"), ("Transition sans élus", "Transition without elected officials"), ("Constitution de 1987, institutions en grande partie vacantes", "1987 constitution, institutions largely vacant")),
        (("Premier ministre", "Prime Minister"), ("Alix Didier Fils-Aimé", "Alix Didier Fils-Aimé"), ("Depuis le 11 novembre 2024 ; seul à la tête de l'exécutif depuis le 7 février 2026", "Since 11 November 2024; sole head of the executive since 7 February 2026")),
        (("Président", "President"), ("Vacant", "Vacant"), ("Depuis l'assassinat de Jovenel Moïse, le 7 juillet 2021", "Since Jovenel Moïse's assassination on 7 July 2021")),
        (("Parlement", "Parliament"), ("Aucun élu", "No members in office"), ("Les derniers mandats de sénateurs ont expiré en janvier 2023", "The last senators' terms expired in January 2023")),
        (("Prochaines élections", "Next elections"), ("18 juillet 2027", "18 July 2027"), ("Premier tour ; second tour le 4 octobre 2027", "First round; runoff on 4 October 2027")),
        (("Capitale", "Capital"), ("Port-au-Prince", "Port-au-Prince"), ("Environ 11,8 millions d'habitants", "About 11.8 million people")),
        (("Sécurité", "Security"), ("Force de répression des gangs", "Gang Suppression Force"), ("Autorisée par le Conseil de sécurité de l'ONU en septembre 2025", "Authorised by the UN Security Council in September 2025")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("18 janvier 2027", "18 January 2027"), "h": ("Liste définitive des candidats", "Final list of candidates"), "p": ("Après l'examen des contestations, déposées du 26 au 28 décembre.", "After challenges filed from 26 to 28 December have been examined.")},
            {"d": ("18 juillet 2027", "18 July 2027"), "h": ("Premier tour des élections générales", "First round of the general election"), "p": ("Présidentielle, législatives et sénatoriales, les premières depuis 2016.", "Presidential, parliamentary and Senate elections, the first since 2016.")},
            {"d": ("4 octobre 2027", "4 October 2027"), "h": ("Second tour et élections locales", "Runoff and local elections"), "p": ("Le nouveau président doit entrer en fonction le 7 février 2028.", "The new president is due to take office on 7 February 2028.")},
        ],
        "next_src": [("Haitian Times, 29 octobre 2026", "https://haitiantimes.com/2026/10/29/haiti-postpones-elections-july-2027-decade-without-vote/"), ("NY Carib News", "https://nycaribnews.com/haiti-first-round-of-elections-set-for-july-18th-and-second-round-october-4th-2027/")],
        "news": [
            {"d": ("27 décembre 2026", "27 December 2026"), "h": ("Dix-neuf candidats agréés pour la présidentielle", "Nineteen candidates cleared for the presidency"), "p": ("Le Conseil électoral provisoire publie la liste préliminaire : 19 candidatures sur 33. Celles de l'ancien président Michel Martelly, de Martine Moïse et de Claude Joseph n'y figurent pas.", "The Provisional Electoral Council publishes the preliminary list: 19 of 33 applications. Those of former president Michel Martelly, Martine Moïse and Claude Joseph are not on it."), "hot": True},
            {"d": ("Décembre 2026", "December 2026"), "h": ("Consultations sur une nouvelle Constitution", "Consultations on a new constitution"), "p": ("Le gouvernement mène des consultations en vue d'un référendum constitutionnel, dont la date n'est pas fixée.", "The government holds consultations ahead of a constitutional referendum, for which no date has been set.")},
            {"d": ("28 octobre 2026", "28 October 2026"), "h": ("Élections reportées à 2027", "Elections postponed to 2027"), "p": ("Le Conseil électoral provisoire publie un nouveau calendrier qui repousse le premier tour, envisagé fin 2026, au 18 juillet 2027.", "The Provisional Electoral Council publishes a new calendar that pushes the first round, once planned for late 2026, back to 18 July 2027.")},
            {"d": ("7 février 2026", "7 February 2026"), "h": ("Fin du Conseil présidentiel de transition", "End of the Transitional Presidential Council"), "p": ("Le Conseil quitte le pouvoir à l'échéance de son mandat ; le Premier ministre Fils-Aimé, soutenu par les États-Unis, devient le seul chef de l'exécutif. Un pacte national est signé le 23 février.", "The Council leaves office at the end of its mandate; Prime Minister Fils-Aimé, backed by the United States, becomes sole head of the executive. A national pact is signed on 23 February."), "hot": True},
        ],
        "src": [("Conseil électoral provisoire", "https://cephaiti.ht/publication-de-la-liste-preliminaire-des-candidats-agrees-a-la-presidence-au-senat-et-a-la-deputation"), ("Rezo Nòdwès", "https://rezonodwes.com/2026/12/presidentielle-de-2027-en-haiti-19-candidatures-agreees-quatorze-personnalites-absentes-de-la-liste-preliminaire-du-cep/"), ("Haitian Times, 7 février 2026", "https://haitiantimes.com/2026/02/07/fils-aime-haiti-sole-head-of-state-cpt-exit/"), ("CSIS", "https://www.csis.org/analysis/haiti-embarks-another-rocky-political-transition"), ("Haitian Times, 29 octobre 2026", "https://haitiantimes.com/2026/10/29/haiti-postpones-elections-july-2027-decade-without-vote/")],
    },
    "regime": {
        "intro": ("Une Constitution semi-présidentielle de 1987, que la transition applique très partiellement.", "A semi-presidential constitution from 1987, which the transition applies only in part."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu au suffrage universel pour cinq ans ; poste vacant depuis 2021.", "Elected by universal suffrage for five years; vacant since 2021.")},
            {"k": ("Le Premier ministre", "The prime minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Normalement responsable devant le Parlement, il gouverne aujourd'hui sans contrôle parlementaire.", "Normally accountable to parliament, he now governs without parliamentary oversight.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres, sans élus", "Two chambers, no members"), "p": ("Une Chambre des députés (119) et un Sénat (30), vides depuis janvier 2023.", "A Chamber of Deputies (119) and a Senate (30), empty since January 2023.")},
        ],
        "callout": ("Le Conseil électoral provisoire organise les scrutins ; un référendum doit permettre de remplacer la Constitution de 1987.", "The Provisional Electoral Council runs the elections; a referendum is meant to replace the 1987 constitution."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Haiti_2012"), ("Wikipédia, élections générales", "https://en.wikipedia.org/wiki/2026_Haitian_general_election")],
    },
    "gov": {
        "intro": ("La principale fonction au 16 décembre 2026.", "The main office on 16 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Alix Didier Fils-Aimé", "photo": "Alix Didier Fils-Aimé",
             "text": ("Homme d'affaires, ancien président de la Chambre de commerce, nommé par le Conseil de transition en 2024. Le Conseil a voté son renvoi en janvier 2026, mais la décision n'a jamais été publiée.", "A businessman and former head of the Chamber of Commerce, appointed by the transitional council in 2024. The council voted to dismiss him in January 2026, but the decision was never published."),
             "facts": [(("En fonction depuis", "In office since"), ("11 novembre 2024", "11 November 2024"))]},
        ],
        "src": [("Haitian Times", "https://haitiantimes.com/2026/02/07/fils-aime-haiti-sole-head-of-state-cpt-exit/"), ("Wikipédia, Alix Didier Fils-Aimé", "https://en.wikipedia.org/wiki/Alix_Didier_Fils-Aim%C3%A9")],
    },
    "parties": {
        "intro": ("Un paysage très fragmenté : plus de 300 partis sont enregistrés. Quelques forces principales.", "A very fragmented landscape: more than 300 parties are registered. A few main forces."),
        "list": [
            (("Parti haïtien Tèt Kale", "Haitian Tèt Kale Party"), "PHTK", ("Centre droit", "Centre-right"), ("Parti de Michel Martelly et de Jovenel Moïse, au pouvoir de 2011 à 2021.", "The party of Michel Martelly and Jovenel Moïse, in power from 2011 to 2021.")),
            (("Fanmi Lavalas", "Fanmi Lavalas"), "FL", ("Gauche", "Left"), ("Fondé par l'ancien président Jean-Bertrand Aristide.", "Founded by former president Jean-Bertrand Aristide.")),
            (("Pitit Desalin", "Pitit Desalin"), "PD", ("Gauche nationaliste", "Nationalist left"), ("Mené par l'ancien sénateur Jean-Charles Moïse.", "Led by former senator Jean-Charles Moïse.")),
            (("EDE", "EDE"), "EDE", ("Centre", "Centre"), ("Parti de l'ancien Premier ministre Claude Joseph.", "Former prime minister Claude Joseph's party.")),
            (("Inite", "Inite"), "Inite", ("Centre", "Centre"), ("Héritier de la plateforme de l'ancien président René Préval.", "Heir to former president René Préval's platform.")),
        ],
        "src": [("Wikipédia, partis politiques en Haïti", "https://en.wikipedia.org/wiki/List_of_political_parties_in_Haiti")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Présidentielle, 20 novembre 2016", "Presidential, 20 November 2016"), "h": ("Jovenel Moïse élu au premier tour", "Jovenel Moïse elected in the first round"),
             "p": ("Scrutin organisé après l'annulation de celui de 2015 ; participation d'environ 21 %.", "A vote held after the 2015 election was annulled; about 21 % turnout."),
             "bars": [("Jovenel Moïse", 55.6), ("Jude Célestin", 19.5), ("Jean-Charles Moïse", 11.0), ("Maryse Narcisse", 9.0)],
             "aria": ("Résultats du premier tour de 2016, en %", "First-round results in 2016, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2016_Haitian_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les gangs", "Gangs"), ("Des coalitions armées contrôlent la majeure partie de la capitale et des routes ; des milliers de morts chaque année selon l'ONU.", "Armed coalitions control most of the capital and its roads; thousands killed each year according to the UN.")),
            (("Les élections", "Elections"), ("Organiser un vote crédible alors qu'une partie du territoire est inaccessible.", "Holding a credible vote while parts of the country are out of reach.")),
            (("La faim et les déplacés", "Hunger and displacement"), ("Plus d'un million de déplacés internes et près de la moitié de la population en insécurité alimentaire.", "More than a million internally displaced people and nearly half the population facing food insecurity.")),
            (("La sécurité internationale", "International security"), ("La Force de répression des gangs remplace la mission kényane lancée en 2024.", "The Gang Suppression Force replaces the Kenyan-led mission launched in 2024.")),
            (("La Constitution", "The constitution"), ("Le projet de nouvelle Constitution divise les acteurs politiques.", "The draft new constitution divides political actors.")),
        ],
        "src": [("CSIS", "https://www.csis.org/analysis/haiti-embarks-another-rocky-political-transition"), ("Haitian Times", "https://haitiantimes.com/2026/10/29/haiti-postpones-elections-july-2027-decade-without-vote/")],
    },
    "history": [
        ("1804", ("Indépendance, première république noire, après la révolte des esclaves.", "Independence, the first Black republic, after the slave revolt.")),
        ("1957", ("Début de la dictature des Duvalier.", "Start of the Duvalier dictatorship.")),
        ("1986", ("Chute de Jean-Claude Duvalier.", "Fall of Jean-Claude Duvalier.")),
        ("1987", ("Adoption de la Constitution actuelle par référendum.", "Current constitution adopted by referendum.")),
        ("2010", ("Séisme de Port-au-Prince, plus de 200 000 morts.", "Port-au-Prince earthquake, more than 200,000 dead.")),
        ("2021", ("Assassinat du président Jovenel Moïse.", "Assassination of President Jovenel Moïse.")),
        ("2024", ("Démission d'Ariel Henry ; Conseil présidentiel de transition.", "Ariel Henry resigns; Transitional Presidential Council.")),
        ("2026", ("Fin du Conseil ; Fils-Aimé seul à la tête de l'exécutif.", "End of the Council; Fils-Aimé sole head of the executive.")),
    ],
    "lexicon": [
        (("CEP", "CEP"), ("Conseil électoral provisoire, chargé d'organiser les élections.", "Provisional Electoral Council, which runs elections.")),
        (("CPT", "TPC"), ("Conseil présidentiel de transition, organe collégial de 2024 à 2026.", "Transitional Presidential Council, a collective body from 2024 to 2026.")),
        (("Viv Ansanm", "Viv Ansanm"), ("« Vivre ensemble », coalition des principaux gangs, formée en 2024.", "\"Living together\", the coalition of the main gangs, formed in 2024.")),
    ],
    "sources": [
        (("Haitian Times", "Haitian Times"), "https://haitiantimes.com/"),
        (("Élections Haïti", "Elections Haiti"), "https://electionshaiti.org/en/"),
        (("CSIS, Haïti", "CSIS, Haiti"), "https://www.csis.org/analysis/haiti-embarks-another-rocky-political-transition"),
    ],
}
