"""Archè · Cameroun. Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs
from c_cg import CAF

D16 = ("16 décembre 2026", "16 December 2026")

CM = {
    "name": ("Cameroun", "Cameroon"),
    "date": D16,
    "region": CAF,
    "desc": ("La vie politique camerounaise en clair : le président Paul Biya, au pouvoir depuis 1982, la présidentielle contestée de 2025, le Premier ministre Joseph Dion Ngute, les législatives et municipales du 7 février 2027, la crise anglophone et les enjeux. Archè, une création Stoicism.",
             "Cameroonian politics explained: President Paul Biya, in power since 1982, the disputed 2025 presidential election, Prime Minister Joseph Dion Ngute, the 7 February 2027 parliamentary and local elections, the Anglophone crisis and the issues. Archè, a Stoicism creation."),
    "flag": ["#007a5e", "#ce1126", "#fcd116"],
    "lead": ("Le Cameroun est une république présidentielle dirigée depuis 1982 par Paul Biya, chef d'État en exercice le plus âgé du monde. Réélu en octobre 2025 pour un huitième mandat avec 53,66 % des voix selon les résultats officiels, il fait face à la contestation de son principal adversaire, Issa Tchiroma Bakary, qui revendique la victoire ; les manifestations qui ont suivi ont fait des dizaines de morts. Une révision constitutionnelle d'avril 2026 a rétabli un poste de vice-président, toujours vacant. Les législatives et les municipales, plusieurs fois reportées, sont fixées au 7 février 2027.",
             "Cameroon is a presidential republic led since 1982 by Paul Biya, the world's oldest serving head of state. Re-elected in October 2025 for an eighth term with 53.66 % of the vote according to official results, he faces a challenge from his main opponent, Issa Tchiroma Bakary, who claims victory; the protests that followed left dozens dead. A constitutional revision in April 2026 restored the post of vice-president, still vacant. Parliamentary and local elections, postponed several times, are set for 7 February 2027."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1972, révisée en 1996, 2008 et 2026", "1972 constitution, revised in 1996, 2008 and 2026")),
        (("Président", "President"), ("Paul Biya (RDPC)", "Paul Biya (CPDM)"), ("Depuis le 6 novembre 1982 ; réélu en octobre 2025", "Since 6 November 1982; re-elected in October 2025")),
        (("Premier ministre", "Prime Minister"), ("Joseph Dion Ngute", "Joseph Dion Ngute"), ("Depuis le 4 janvier 2019", "Since 4 January 2019")),
        (("Vice-président", "Vice-President"), ("Vacant", "Vacant"), ("Poste rétabli par la révision du 4 avril 2026", "Post restored by the revision of 4 April 2026")),
        (("Parlement", "Parliament"), ("Assemblée nationale (180) et Sénat (100)", "National Assembly (180) and Senate (100)"), ("RDPC majoritaire ; 152 députés élus en 2020", "CPDM majority; 152 deputies elected in 2020")),
        (("Prochaines élections", "Next elections"), ("7 février 2027", "7 February 2027"), ("Législatives et municipales", "Parliamentary and local")),
        (("Capitale", "Capital"), ("Yaoundé", "Yaoundé"), ("Plus grande ville : Douala ; environ 29 millions d'habitants", "Largest city: Douala; about 29 million people")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("7 février 2027", "7 February 2027"), "h": ("Législatives et municipales", "Parliamentary and local elections"), "p": ("Convoquées par décret du 9 novembre 2026 ; Elections Cameroon a publié les listes de candidats le 8 décembre.", "Called by decree on 9 November 2026; Elections Cameroon published the candidate lists on 8 December.")},
        ],
        "next_src": [("Camer.be", "https://camer.be/actualites/legislatives-et-municipales/8-decembre-2026-le-jour-ou-les-candidats-camerounais-sauront"), ("Elections Cameroon", "https://www.elecam.cm/")],
        "news": [
            {"d": ("18 décembre 2026", "18 December 2026"), "h": ("Contentieux des candidatures", "Disputes over candidacies"), "p": ("Le Conseil constitutionnel commence à examiner les recours sur les listes des législatives du 7 février 2027.", "The Constitutional Council starts hearing appeals over the lists for the 7 February 2027 parliamentary election.")},
            {"d": ("8 décembre 2026", "8 December 2026"), "h": ("Listes de candidats publiées", "Candidate lists published"), "p": ("Elections Cameroon arrête les listes retenues pour les législatives et les municipales ; lors des primaires du RDPC, plusieurs députés et maires sortants ont été battus.", "Elections Cameroon finalises the lists approved for the parliamentary and local elections; several outgoing CPDM deputies and mayors had lost the party's primaries."), "hot": True},
            {"d": ("20 août 2026", "20 August 2026"), "h": ("Retour de Paul Biya", "Paul Biya returns"), "p": ("Le président rentre après plus de dix semaines à l'étranger. Le nouveau gouvernement promis après sa réélection n'a toujours pas été nommé.", "The president returns after more than ten weeks abroad. The new government promised after his re-election has still not been appointed.")},
            {"d": ("4 avril 2026", "4 April 2026"), "h": ("Révision de la Constitution", "Constitutional revision"), "p": ("Le Parlement rétablit le poste de vice-président, nommé par le président ; aucun titulaire n'a été désigné.", "Parliament restores the post of vice-president, appointed by the president; no one has been named.")},
            {"d": ("27 octobre 2025", "27 October 2025"), "h": ("Biya proclamé réélu", "Biya declared re-elected"), "p": ("Le Conseil constitutionnel le crédite de 53,66 % contre 35,19 % à Issa Tchiroma Bakary, qui rejette les résultats. Au moins 48 personnes sont tuées lors des manifestations selon IDEA.", "The Constitutional Council credits him with 53.66 % against 35.19 % for Issa Tchiroma Bakary, who rejects the results. At least 48 people are killed in the protests according to IDEA.")},
        ],
        "src": [("Cameroun Actuel / Shango", "https://www.shango.media/cameroun-actuel-legislatives-2027-le-conseil-constitutionnel-ouvre-le-contentieux-des-candidatures-le-18-decembre-12149031"), ("Al Jazeera, 27 octobre 2025", "https://www.aljazeera.com/news/2025/10/27/cameroons-president-paul-biya-declared-election-winner"), ("IDEA", "https://www.idea.int/democracytracker/report/cameroon/october-2025"),
                ("Benin Web TV", "https://beninwebtv.com/cameroun-neuf-mois-apres-sa-promesse-paul-biya-na-toujours-pas-annonce-de-nouveau-gouvernement/"), ("Cameroun Actuel", "https://camerounactuel.com/investitures-rdpc-2027-plusieurs-deputes-et-maires-sortants-battus-lors-des-primaires/")],
    },
    "regime": {
        "intro": ("Un pouvoir très concentré entre les mains du président.", "Power highly concentrated in the president's hands."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu au suffrage universel à un seul tour pour sept ans, sans limite de mandats depuis 2008 ; il nomme le Premier ministre et le gouvernement.", "Elected by universal suffrage in a single round for seven years, with no term limit since 2008; he appoints the prime minister and the government.")},
            {"k": ("Le Premier ministre", "The prime minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Il coordonne l'action du gouvernement, qui reste soumis au président.", "He coordinates the government's work, which remains subordinate to the president.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("Une Assemblée nationale de 180 députés élus pour cinq ans et un Sénat de 100 membres, dont 30 nommés par le président.", "A National Assembly of 180 deputies elected for five years and a 100-member Senate, 30 of them appointed by the president.")},
        ],
        "callout": ("La révision du 4 avril 2026 a rétabli un vice-président nommé par le chef de l'État, poste qui n'existait plus depuis 1972 ; il n'a pas encore été pourvu.", "The revision of 4 April 2026 restored a vice-president appointed by the head of state, a post abolished in 1972; it has not yet been filled."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Cameroon_2008"), ("Rio Times", "https://www.riotimesonline.com/cameroon-politics-key-players-2026/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 16 décembre 2026.", "The main offices on 16 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Paul Biya", "photo": "Paul Biya",
             "text": ("Né en 1933, Premier ministre de 1975 à 1982 puis successeur d'Ahmadou Ahidjo ; il préside le RDPC.", "Born in 1933, prime minister from 1975 to 1982 and then successor to Ahmadou Ahidjo; he leads the CPDM."),
             "facts": [(("En fonction depuis", "In office since"), ("6 novembre 1982", "6 November 1982"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Joseph Dion Ngute", "photo": "Joseph Dion Ngute",
             "text": ("Anglophone originaire du Sud-Ouest, ancien ministre délégué aux Relations extérieures.", "An Anglophone from the South-West region and former deputy foreign minister."),
             "facts": [(("En fonction depuis", "In office since"), ("4 janvier 2019", "4 January 2019"))]},
            {"role": ("Opposant, candidat arrivé deuxième en 2025", "Opposition leader, runner-up in 2025"), "name": "Issa Tchiroma Bakary", "photo": "Issa Tchiroma Bakary",
             "text": ("Ancien ministre de la Communication, passé à l'opposition en 2025 ; il se proclame vainqueur de la présidentielle.", "A former communication minister who joined the opposition in 2025; he claims to have won the presidential election."),
             "facts": [(("Score officiel en 2025", "Official 2025 result"), ("35,19 %", "35.19 %"))]},
        ],
        "src": [("Wikipédia, Paul Biya", "https://en.wikipedia.org/wiki/Paul_Biya"), ("Rio Times", "https://www.riotimesonline.com/cameroon-politics-key-players-2026/")],
    },
    "parties": {
        "intro": ("Un parti dominant et une opposition éclatée.", "One dominant party and a fragmented opposition."),
        "list": [
            (("Rassemblement démocratique du peuple camerounais", "Cameroon People's Democratic Movement"), "RDPC", ("Au pouvoir", "In power"), ("Parti du président Biya, au pouvoir depuis sa création en 1985.", "President Biya's party, in power since its creation in 1985.")),
            (("Front pour le salut national du Cameroun", "Cameroon National Salvation Front"), "FSNC", ("Opposition", "Opposition"), ("Parti d'Issa Tchiroma Bakary, ancien allié du pouvoir.", "Issa Tchiroma Bakary's party, a former ally of the government.")),
            (("Social Democratic Front", "Social Democratic Front"), "SDF", ("Centre gauche", "Centre-left"), ("Ancien principal parti d'opposition, implanté en zone anglophone.", "Formerly the main opposition party, rooted in the Anglophone regions.")),
            (("Union nationale pour la démocratie et le progrès", "National Union for Democracy and Progress"), "UNDP", ("Allié du pouvoir", "Government ally"), ("Implanté dans le Nord, membre de la majorité.", "Rooted in the north, part of the majority.")),
            (("Mouvement pour la renaissance du Cameroun", "Cameroon Renaissance Movement"), "MRC", ("Opposition", "Opposition"), ("Parti de Maurice Kamto, arrivé deuxième en 2018 et écarté de la présidentielle de 2025.", "Maurice Kamto's party, runner-up in 2018 and kept out of the 2025 presidential race.")),
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/cameroon-politics-key-players-2026/"), ("Le Bled Parle", "https://www.lebledparle.com/cameroun-election-legislative-le-rdpc-recule-de-5-deputes/")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Présidentielle, 12 octobre 2025", "Presidential, 12 October 2025"), "h": ("Paul Biya réélu, résultats contestés", "Paul Biya re-elected, results disputed"),
             "p": ("Résultats officiels du Conseil constitutionnel ; l'opposition dénonce des fraudes.", "Official results from the Constitutional Council; the opposition alleges fraud."),
             "bars": [("Paul Biya", 53.66), ("Issa Tchiroma Bakary", 35.19)],
             "aria": ("Résultats de la présidentielle de 2025, en %", "2025 presidential results, in %"),
             "src": [("Al Jazeera", "https://www.aljazeera.com/news/2025/10/27/cameroons-president-paul-biya-declared-election-winner")]},
            {"k": ("Législatives, 9 février 2020", "Parliamentary, 9 February 2020"), "h": ("Large majorité pour le RDPC", "Large majority for the CPDM"),
             "p": ("Scrutin boycotté par le MRC ; vote perturbé dans les régions anglophones.", "Vote boycotted by the MRC; disrupted in the Anglophone regions."),
             "bars": [("RDPC", 152), ("Autres partis", 28)],
             "aria": ("Sièges à l'Assemblée nationale en 2020", "National Assembly seats in 2020"),
             "src": [("Le Bled Parle", "https://www.lebledparle.com/cameroun-election-legislative-le-rdpc-recule-de-5-deputes/")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée nationale', 'National Assembly'), 'meta': ('Élue le 9 février 2020', 'Elected on 9 February 2020'), 'rows': 7, 'groups': [['SDF', ('Front social démocrate', 'Social Democratic Front'), 5, '#2e7d32'], ['PCRN', ('Parti camerounais pour la réconciliation nationale', 'Cameroon Party for National Reconciliation'), 5, '#7b4ea3'], ['UDC', ('Union démocratique du Cameroun', 'Cameroon Democratic Union'), 4, '#f2c14e'], ['Autres', ('Autres partis (FSNC, MDR, UMS)', 'Other parties (FSNC, MDR, UMS)'), 7, '#8d6e63'], ['UNDP', ('Union nationale pour la démocratie et le progrès', 'National Union for Democracy and Progress'), 7, '#1e88e5'], ['RDPC', ('Rassemblement démocratique du peuple camerounais', "Cameroon People's Democratic Movement"), 152, '#0b7a3e']], 'note': ("Mandat prolongé jusqu'aux élections du 7 février 2027. Le Sénat n'est pas représenté ici.", 'Term extended until the election of 7 February 2027. The Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/National_Assembly_(Cameroon)')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession", "Succession"), ("À 93 ans, Paul Biya n'a pas désigné de successeur ; le poste de vice-président reste vacant.", "At 93, Paul Biya has not named a successor; the vice-president post remains vacant.")),
            (("La crise anglophone", "The Anglophone crisis"), ("Depuis 2016, des séparatistes affrontent l'armée dans le Nord-Ouest et le Sud-Ouest ; des milliers de morts.", "Since 2016, separatists have been fighting the army in the North-West and South-West; thousands killed.")),
            (("L'Extrême-Nord", "The Far North"), ("Attaques de Boko Haram et de l'État islamique autour du lac Tchad.", "Attacks by Boko Haram and Islamic State around Lake Chad.")),
            (("La contestation post-électorale", "Post-election protests"), ("L'opposition ne reconnaît pas les résultats de 2025 ; des arrestations ont suivi.", "The opposition does not accept the 2025 results; arrests followed.")),
            (("L'économie", "The economy"), ("Pétrole, cacao, bois ; programme avec le FMI et forte dette publique.", "Oil, cocoa, timber; an IMF programme and high public debt.")),
        ],
        "src": [("Crisis Group, Cameroun", "https://www.crisisgroup.org/africa/central-africa/cameroon"), ("IDEA", "https://www.idea.int/democracytracker/report/cameroon/october-2025")],
    },
    "history": [
        ("1960", ("Indépendance du Cameroun sous tutelle française.", "Independence of French-administered Cameroon.")),
        ("1961", ("Réunification avec le Cameroun méridional sous tutelle britannique.", "Reunification with British-administered Southern Cameroons.")),
        ("1972", ("État unitaire, fin de la fédération.", "Unitary state, end of the federation.")),
        ("1982", ("Paul Biya succède à Ahmadou Ahidjo.", "Paul Biya succeeds Ahmadou Ahidjo.")),
        ("1992", ("Première présidentielle pluraliste.", "First multi-party presidential election.")),
        ("2008", ("Suppression de la limite des mandats présidentiels.", "Presidential term limits abolished.")),
        ("2016", ("Début de la crise anglophone.", "Start of the Anglophone crisis.")),
        ("2025", ("Biya réélu pour un huitième mandat, résultats contestés.", "Biya re-elected for an eighth term, results disputed.")),
    ],
    "lexicon": [
        (("ELECAM", "ELECAM"), ("Elections Cameroon, l'organe chargé des élections.", "Elections Cameroon, the body that runs elections.")),
        (("Ambazonie", "Ambazonia"), ("Nom donné par les séparatistes aux régions anglophones.", "The name separatists give to the Anglophone regions.")),
        (("Renouveau", "New Deal"), ("Nom du régime de Paul Biya depuis 1982.", "The name of Paul Biya's regime since 1982.")),
    ],
    "sources": [
        (("Présidence de la République", "Presidency of the Republic"), "https://www.prc.cm/"),
        (("Elections Cameroon", "Elections Cameroon"), "https://www.elecam.cm/"),
        (("Crisis Group, Cameroun", "Crisis Group, Cameroon"), "https://www.crisisgroup.org/africa/central-africa/cameroon"),
    ],
}
