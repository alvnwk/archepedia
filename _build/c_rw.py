"""Archè · Rwanda. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_et import EAF

D12 = ("12 décembre 2026", "12 December 2026")

RW = {
    "name": ("Rwanda", "Rwanda"),
    "date": D12,
    "region": EAF,
    "desc": ("La vie politique rwandaise en clair : le président Paul Kagame, le Premier ministre Justin Nsengiyumva, le Front patriotique rwandais, un Parlement à majorité féminine, la tension avec la RDC et les enjeux. Archè, une création Stoicism.",
             "Rwandan politics explained: President Paul Kagame, Prime Minister Justin Nsengiyumva, the Rwandan Patriotic Front, a parliament with a female majority, tension with the DRC and the issues. Archè, a Stoicism creation."),
    "flag": ["#20603d", "#fad201", "#00a1de"],
    "lead": ("Le Rwanda est une république présidentielle dominée depuis la fin du génocide des Tutsi, en 1994, par le Front patriotique rwandais (FPR). Paul Kagame, au pouvoir depuis 2000, a été réélu en juillet 2024 avec plus de 99 % des voix, un score que des ONG relient à l'absence d'opposition réelle. Le pays est cité pour sa croissance et pour la part des femmes au Parlement, la plus élevée du monde. Il est accusé par l'ONU et Kinshasa de soutenir le M23 dans l'est de la RDC, ce qu'il conteste.",
             "Rwanda is a presidential republic dominated since the end of the 1994 genocide against the Tutsi by the Rwandan Patriotic Front (RPF). Paul Kagame, in power since 2000, was re-elected in July 2024 with more than 99% of the vote, a score NGOs link to the absence of real opposition. The country is noted for its growth and for having the world's highest share of women in parliament. The UN and Kinshasa accuse it of backing the M23 in eastern DRC, which it denies."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2003, révisée en 2015", "2003 constitution, revised in 2015")),
        (("Président", "President"), ("Paul Kagame (FPR)", "Paul Kagame (RPF)"), ("Depuis 2000 ; réélu en 2024", "Since 2000; re-elected in 2024")),
        (("Premier ministre", "Prime Minister"), ("Justin Nsengiyumva", "Justin Nsengiyumva"), ("Depuis juillet 2025", "Since July 2025")),
        (("Chambre des députés", "Chamber of Deputies"), ("80 sièges", "80 seats"), ("Coalition du FPR 37 des 53 sièges élus au suffrage direct", "RPF coalition 37 of the 53 directly elected seats")),
        (("Sénat", "Senate"), ("26 sièges", "26 seats"), ("Élus indirectement ou nommés", "Indirectly elected or appointed")),
        (("Femmes au Parlement", "Women in parliament"), ("Plus de 60 % des députés", "More than 60% of deputies"), ("Record mondial", "World record")),
        (("Prochaines élections", "Next election"), ("2029", "2029"), ("Présidentielle et législatives", "Presidential and parliamentary")),
        (("Capitale", "Capital"), ("Kigali", "Kigali"), ("Environ 14 millions d'habitants", "About 14 million people")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("Juillet 2029", "July 2029"), "h": ("Élections générales", "General election"), "p": ("Présidentielle et législatives le même jour, comme en 2024.", "Presidential and parliamentary votes on the same day, as in 2024.")},
        ],
        "next_src": [("Commission électorale nationale", "https://www.nec.gov.rw/")],
        "news": [
            {"d": ("15 décembre 2026", "15 December 2026"), "h": ("Kagame défend sa ministre sanctionnée par l'UE", "Kagame defends minister sanctioned by the EU"), "p": ("L'UE avait sanctionné Alice Uwase, chargée des Mines, le 11 décembre ; le président affirme qu'elle n'a rien fait de mal.", "The EU had sanctioned Alice Uwase, in charge of mining, on 11 December; the president says she did nothing wrong."), "hot": True},
            {"d": ("3 décembre 2026", "3 December 2026"), "h": ("Nouveaux élus locaux", "Newly elected local leaders"), "p": ("Paul Kagame réunit les responsables de district issus des élections locales et leur demande de « servir les citoyens ».", "Paul Kagame meets district leaders chosen in the local elections and asks them to \"serve citizens\"."), "hot": True},
            {"d": ("2 septembre 2026", "2 September 2026"), "h": ("Élection partielle", "By-election"), "p": ("Ben Niyonshuti devient député représentant la jeunesse, après la démission de Venuste Icyitegetse.", "Ben Niyonshuti becomes youth MP after Venuste Icyitegetse resigned.")},
            {"d": ("2026", "2026"), "h": ("Tensions avec la RDC", "Tension with the DRC"), "p": ("Malgré l'accord de paix signé à Washington, Kinshasa et des experts de l'ONU accusent Kigali de soutenir le M23 ; le Rwanda dénonce la menace des FDLR.", "Despite the peace deal signed in Washington, Kinshasa and UN experts accuse Kigali of backing the M23; Rwanda points to the threat from the FDLR.")},
        ],
        "src": [("TimesLIVE, 16 décembre 2026", "https://www.timeslive.co.za/news/africa/2026-12-16-rwandas-president-says-mining-minister-sanctioned-by-eu-did-nothing-wrong/"), ("allAfrica", "https://allafrica.com/stories/202612040079.html"), ("The New Times", "https://www.newtimes.co.rw/article/38860/news/elections/ben-niyonshuti-confirmed-as-youth-mp")],
    },
    "regime": {
        "intro": ("Un régime présidentiel avec un parti dominant et un partage du pouvoir imposé par la Constitution.", "A presidential system with a dominant party and power-sharing required by the constitution."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu pour cinq ans. La révision de 2015, approuvée par référendum, permet à Paul Kagame de rester en fonction jusqu'en 2034.", "Elected for five years. The 2015 revision, approved by referendum, allows Paul Kagame to stay in office until 2034.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Nommé par le président, il dirige le gouvernement. Le président de la République et celui de la Chambre doivent venir de partis différents.", "Appointed by the president, he leads the government. The President and the Speaker of the Chamber must come from different parties.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("Chambre des députés de 80 membres, dont 24 sièges réservés aux femmes, et Sénat de 26 membres.", "An 80-member Chamber of Deputies, including 24 seats reserved for women, and a 26-member Senate.")},
            {"k": ("Le partage du pouvoir", "Power-sharing"), "h": ("Plafond de 50 %", "A 50% cap"), "p": ("Aucun parti ne peut détenir plus de la moitié des postes au gouvernement.", "No party may hold more than half of the posts in government.")},
        ],
        "callout": ("Toute référence publique à l'appartenance ethnique est encadrée par la loi au nom de l'unité nationale ; les opposants dénoncent un usage de ces lois contre eux.", "Public references to ethnicity are restricted by law in the name of national unity; opponents say these laws are used against them."),
        "src": [("Parlement du Rwanda", "https://www.parliament.gov.rw/"), ("Constitute Project", "https://www.constituteproject.org/constitution/Rwanda_2015")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Paul Kagame", "photo": "Paul Kagame",
             "text": ("Ancien chef de la rébellion du FPR qui a mis fin au génocide en 1994, vice-président puis président depuis 2000.", "Former leader of the RPF rebellion that ended the genocide in 1994, vice-president and then president since 2000."),
             "facts": [(("En fonction depuis", "In office since"), ("2000", "2000"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Justin Nsengiyumva", "photo": "Justin Nsengiyumva",
             "text": ("Économiste, ancien gouverneur adjoint de la Banque nationale du Rwanda ; il a remplacé Édouard Ngirente.", "An economist and former deputy governor of the National Bank of Rwanda; he replaced Édouard Ngirente."),
             "facts": [(("En fonction depuis", "In office since"), ("Juillet 2025", "July 2025"))]},
        ],
        "src": [("Primature du Rwanda", "https://www.primature.gov.rw/"), ("Présidence du Rwanda", "https://www.paulkagame.com/")],
    },
    "parties": {
        "intro": ("Les partis représentés à la Chambre depuis 2024.", "The parties in the Chamber since 2024."),
        "list": [
            (("Front patriotique rwandais et alliés", "Rwandan Patriotic Front and allies"), "FPR", ("Au pouvoir", "In power"), ("Coalition dominante depuis 1994.", "The dominant coalition since 1994.")),
            (("Parti libéral", "Liberal Party"), "PL", ("Soutien au gouvernement", "Supports the government"), ("Représenté au gouvernement.", "Represented in government.")),
            (("Parti social-démocrate", "Social Democratic Party"), "PSD", ("Soutien au gouvernement", "Supports the government"), ("Représenté au gouvernement.", "Represented in government.")),
            (("Parti démocratique vert", "Democratic Green Party"), "DGPR", ("Opposition", "Opposition"), ("Seul parti d'opposition déclaré au Parlement.", "The only declared opposition party in parliament.")),
            (("PS-Imberakuri", "PS-Imberakuri"), "", ("Proche du pouvoir", "Close to the government"), ("Entré au Parlement en 2018.", "Entered parliament in 2018.")),
        ],
        "src": [("Commission électorale nationale", "https://www.nec.gov.rw/")],
    },
    "elections": {
        "intro": ("Les élections de juillet 2024.", "The July 2024 elections."),
        "list": [
            {"k": ("Présidentielle, 15 juillet 2024", "Presidential, 15 July 2024"), "h": ("Paul Kagame réélu", "Paul Kagame re-elected"),
             "p": ("Pourcentages des voix valables ; plusieurs opposants, dont Victoire Ingabire, n'ont pas pu se présenter.", "Share of valid votes; several opponents, including Victoire Ingabire, could not run."),
             "bars": [("Paul Kagame (FPR)", 99.2), ("Frank Habineza (DGPR)", 0.5), ("Philippe Mpayimana", 0.3)],
             "aria": ("Résultats de la présidentielle de 2024", "2024 presidential election results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Rwandan_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'est de la RDC", "Eastern DRC"), ("Le soutien présumé au M23 a valu au Rwanda des sanctions et des suspensions d'aide de plusieurs partenaires.", "Alleged support for the M23 has led several partners to impose sanctions and suspend aid.")),
            (("Les libertés politiques", "Political freedoms"), ("Opposants emprisonnés ou empêchés de se présenter, selon les ONG ; le gouvernement invoque la stabilité.", "Opponents jailed or barred from running, according to NGOs; the government cites stability.")),
            (("Le développement", "Development"), ("Croissance soutenue, services numériques, tourisme et conférences internationales.", "Sustained growth, digital services, tourism and international conferences.")),
            (("La mémoire du génocide", "Genocide remembrance"), ("Environ 800 000 morts en 1994 ; la commémoration a lieu chaque année à partir du 7 avril.", "About 800,000 killed in 1994; remembrance begins each year on 7 April.")),
        ],
        "src": [("Human Rights Watch, Rwanda", "https://www.hrw.org/africa/rwanda"), ("ONU, groupe d'experts sur la RDC", "https://www.un.org/securitycouncil/sanctions/1533/work-and-mandate/expert-reports")],
    },
    "history": [
        ("1962", ("Indépendance vis-à-vis de la Belgique.", "Independence from Belgium.")),
        ("1990", ("Offensive du FPR depuis l'Ouganda.", "RPF offensive from Uganda.")),
        ("1994", ("Génocide des Tutsi, d'avril à juillet ; le FPR prend Kigali.", "Genocide against the Tutsi, April to July; the RPF takes Kigali.")),
        ("2000", ("Paul Kagame devient président.", "Paul Kagame becomes president.")),
        ("2003", ("Nouvelle Constitution et premières élections pluralistes.", "New constitution and first multi-party elections.")),
        ("2015", ("Révision constitutionnelle par référendum.", "Constitutional revision by referendum.")),
        ("2024", ("Réélection de Paul Kagame pour un quatrième mandat.", "Paul Kagame re-elected for a fourth term.")),
    ],
    "lexicon": [
        (("FPR", "RPF"), ("Front patriotique rwandais, au pouvoir depuis 1994.", "Rwandan Patriotic Front, in power since 1994.")),
        (("Umuganda", "Umuganda"), ("Travaux communautaires obligatoires, le dernier samedi du mois.", "Compulsory community work, on the last Saturday of the month.")),
        (("FDLR", "FDLR"), ("Groupe armé hutu basé en RDC, fondé par des responsables du génocide.", "A Hutu armed group based in the DRC, founded by perpetrators of the genocide.")),
        (("M23", "M23"), ("Rébellion active dans l'est de la RDC.", "Rebel group active in eastern DRC.")),
    ],
    "sources": [
        (("Parlement du Rwanda", "Parliament of Rwanda"), "https://www.parliament.gov.rw/"),
        (("Commission électorale nationale", "National Electoral Commission"), "https://www.nec.gov.rw/"),
        (("The New Times", "The New Times"), "https://www.newtimes.co.rw/"),
    ],
}
