"""Archè · Bangladesh. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_in import SAS

D12 = ("12 décembre 2026", "12 December 2026")

BD = {
    "name": ("Bangladesh", "Bangladesh"),
    "date": D12,
    "region": SAS,
    "desc": ("La vie politique bangladaise en clair : le gouvernement de Tarique Rahman (BNP), l'après-Hasina, la Charte de juillet, Jamaat-e-Islami dans l'opposition et les enjeux. Archè, une création Stoicism.",
             "Bangladeshi politics explained: Tarique Rahman's BNP government, life after Hasina, the July Charter, Jamaat-e-Islami in opposition and the issues. Archè, a Stoicism creation."),
    "flag": ["#006a4e", "#f42a41", "#006a4e"],
    "lead": ("Le Bangladesh est une république parlementaire. En août 2024, un soulèvement mené par les étudiants a chassé la Première ministre Sheikh Hasina, réfugiée en Inde. Après dix-huit mois de gouvernement intérimaire dirigé par Muhammad Yunus, les élections du 12 février 2026 ont donné une majorité des deux tiers au Parti nationaliste du Bangladesh (BNP) : Tarique Rahman est Premier ministre depuis le 17 février 2026. La Ligue Awami de Sheikh Hasina, interdite d'activité, n'a pas pu se présenter.",
             "Bangladesh is a parliamentary republic. In August 2024, a student-led uprising drove out Prime Minister Sheikh Hasina, who fled to India. After eighteen months of an interim government led by Muhammad Yunus, the election of 12 February 2026 gave the Bangladesh Nationalist Party (BNP) a two-thirds majority: Tarique Rahman has been prime minister since 17 February 2026. Sheikh Hasina's Awami League, banned from political activity, could not take part."),
    "facts": [
        (("Régime", "System"), ("République parlementaire", "Parliamentary republic"), ("Constitution de 1972", "1972 constitution")),
        (("Premier ministre", "Prime Minister"), ("Tarique Rahman (BNP)", "Tarique Rahman (BNP)"), ("Depuis le 17 février 2026", "Since 17 February 2026")),
        (("Parlement", "Parliament"), ("Jatiya Sangsad, 350 sièges", "Jatiya Sangsad, 350 seats"), ("300 élus et 50 sièges réservés aux femmes", "300 elected and 50 seats reserved for women")),
        (("Majorité", "Majority"), ("BNP et alliés, plus des deux tiers", "BNP and allies, over two thirds"), ("Élections du 12 février 2026", "Election of 12 February 2026")),
        (("Opposition", "Opposition"), ("Jamaat-e-Islami", "Jamaat-e-Islami"), ("Premier parti d'opposition", "Largest opposition party")),
        (("Ancienne dirigeante", "Former leader"), ("Sheikh Hasina", "Sheikh Hasina"), ("En exil en Inde, condamnée à mort par contumace", "In exile in India, sentenced to death in absentia")),
        (("Capitale", "Capital"), ("Dacca", "Dhaka"), ("Environ 175 millions d'habitants", "About 175 million people")),
        (("Économie", "Economy"), ("Textile et confection", "Textiles and garments"), ("Deuxième exportateur mondial de vêtements", "World's second-largest garment exporter")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Février 2031", "February 2031"), "h": ("Prochaines élections législatives", "Next general election"), "p": ("Le mandat du Parlement est de cinq ans.", "Parliament's term is five years.")},
        ],
        "next_src": [("The Daily Star", "https://www.thedailystar.net/news/bangladesh/diplomacy/news/hasina-unlikely-return-her-comeback-bid-fuels-unrest-4358581"), ("bdnews24", "https://bdnews24.com/politics/m4hz8mpdqh")],
        "news": [
            {"d": ("28 décembre 2026", "28 December 2026"), "h": ("Sheikh Hasina refoulée à la frontière", "Sheikh Hasina turned back at the border"), "p": ("L'ancienne Première ministre se présente au poste de Petrapole, côté indien. Les garde-frontières bangladais lui refusent l'entrée, sans l'arrêter, et elle fait demi-tour.", "The former prime minister arrives at the Petrapole post on the Indian side. Bangladeshi border guards refuse her entry, without arresting her, and she turns back."), "hot": True},
            {"d": ("26 décembre 2026", "26 December 2026"), "h": ("Des milliers de manifestants avant le retour de Hasina", "Thousands protest ahead of Hasina's return"), "p": ("Des manifestations ont lieu deux jours avant la date annoncée par l'ancienne Première ministre, condamnée à mort par contumace.", "Protests are held two days before the date announced by the former prime minister, who was sentenced to death in absentia."), "hot": True},
            {"d": ("20 décembre 2026", "20 December 2026"), "h": ("Manifestations meurtrières pour le retour de Hasina", "Deadly protests over Hasina's return"), "p": ("Des manifestations de partisans de l'ancienne Première ministre Sheikh Hasina, qui prévoit de rentrer d'Inde, font des morts. Les garde-frontières déploient 132 pelotons dans neuf districts.", "Protests by supporters of former prime minister Sheikh Hasina, who plans to return from India, turn deadly. Border Guard Bangladesh deploys 132 platoons across nine districts."), "hot": True},
            {"d": ("Décembre 2026", "December 2026"), "h": ("Tensions autour du retour de Hasina", "Tensions over Hasina's return"), "p": ("Selon l'International Crisis Group, sa campagne attise les violences politiques et tend les relations avec l'Inde.", "According to the International Crisis Group, her campaign is fuelling political violence and straining relations with India."), "hot": True},
            {"d": ("12 mars 2026", "12 March 2026"), "h": ("Le Parlement se réunit", "Parliament sits again"), "p": ("Première session depuis le soulèvement ; le Premier ministre promet un « nouveau départ démocratique ».", "The first session since the uprising; the prime minister promises a \"democratic reset\".")},
            {"d": ("17 février 2026", "17 February 2026"), "h": ("Tarique Rahman Premier ministre", "Tarique Rahman becomes prime minister"), "p": ("Le fils de l'ancienne Première ministre Khaleda Zia prête serment après la large victoire du BNP.", "The son of former prime minister Khaleda Zia is sworn in after the BNP's landslide win.")},
            {"d": ("12 février 2026", "12 February 2026"), "h": ("Élections et référendum", "Election and referendum"), "p": ("Le BNP remporte les deux tiers des sièges ; le même jour, les électeurs approuvent la Charte de juillet, qui prévoit notamment une seconde chambre.", "The BNP wins two thirds of the seats; the same day, voters approve the July Charter, which provides among other things for a second chamber.")},
        ],
        "src": [("Eurasia Review, 1er janvier 2027", "https://www.eurasiareview.com/01012027-after-seeking-her-extradition-why-wasnt-hasina-arrested-when-she-was-ready-to-step-into-bangladesh-oped/"), ("Al Jazeera, 26 décembre 2026", "https://www.aljazeera.com/news/2026/12/26/thousands-protest-in-bangladesh-as-ousted-pm-hasina-plans-monday-return"), ("Al Jazeera, 27 décembre 2026", "https://www.aljazeera.com/news/2026/12/27/why-sheikh-hasina-wants-to-return-to-bangladesh-despite-a-death-sentence"), ("AFP via France 24, 20 décembre 2026", "https://www.france24.com/en/live-news/20261220-bangladesh-deploys-security-personnel-after-protest-deaths"), ("Al Jazeera, résultats 2026", "https://www.aljazeera.com/news/2026/2/13/bangladesh-election-results-2026-who-won-who-lost-whats-next"), ("Malay Mail", "https://www.malaymail.com/news/world/2026/03/12/bangladesh-parliament-reconvenes-after-uprising-as-new-pm-pledges-democratic-reset/212379")],
    },
    "regime": {
        "intro": ("Un régime parlementaire où le Premier ministre concentre l'essentiel du pouvoir.", "A parliamentary system in which the prime minister holds most of the power."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu par le Parlement pour cinq ans, son rôle est surtout protocolaire.", "Elected by parliament for five years, his role is mainly ceremonial.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Chef de la majorité au Jatiya Sangsad, il dirige le gouvernement et nomme les ministres.", "The leader of the majority in the Jatiya Sangsad, he runs the government and appoints ministers.")},
            {"k": ("Le Jatiya Sangsad", "The Jatiya Sangsad"), "h": ("Parlement à une chambre", "Single-chamber parliament"), "p": ("300 députés élus au scrutin majoritaire à un tour, plus 50 sièges de femmes répartis entre les partis.", "300 MPs elected by first-past-the-post, plus 50 women's seats shared out between the parties.")},
            {"k": ("La Charte de juillet", "The July Charter"), "h": ("Réformes du soulèvement", "Reforms of the uprising"), "p": ("Approuvée par référendum en 2026 : seconde chambre de 100 membres, limitation des mandats du Premier ministre et indépendance de la justice.", "Approved by referendum in 2026: a 100-member upper chamber, term limits for the prime minister and judicial independence.")},
        ],
        "callout": ("La Charte de juillet doit encore être traduite dans la Constitution ; le BNP, longtemps réservé sur ces réformes, s'est engagé à l'appliquer.", "The July Charter still has to be written into the constitution; the BNP, long wary of these reforms, has pledged to implement it."),
        "src": [("Al Jazeera, analyse", "https://www.aljazeera.com/features/2026/2/13/what-does-bnps-landslide-mean-for-bangladeshs-post-uprising-order"), ("Wikipédia, gouvernement", "https://en.wikipedia.org/wiki/Government_of_Bangladesh")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Tarique Rahman", "photo": "Tarique Rahman",
             "text": ("Fils de l'ancien président Ziaur Rahman et de Khaleda Zia, il a dirigé le BNP depuis Londres pendant dix-sept ans d'exil avant de rentrer fin 2025.", "The son of former president Ziaur Rahman and of Khaleda Zia, he led the BNP from London during seventeen years of exile before returning in late 2025."),
             "facts": [(("En fonction depuis", "In office since"), ("17 février 2026", "17 February 2026"))]},
            {"role": ("Ancienne Première ministre", "Former Prime Minister"), "name": "Sheikh Hasina", "photo": "Sheikh Hasina",
             "text": ("Au pouvoir de 2009 à 2024, elle a fui en Inde ; un tribunal de Dacca l'a condamnée à mort par contumace en novembre 2025 pour la répression du soulèvement.", "In power from 2009 to 2024, she fled to India; a Dhaka tribunal sentenced her to death in absentia in November 2025 over the crackdown on the uprising."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers chefs de gouvernement", "Recent heads of government"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Khaleda Zia", "2001 - 2006"], ["Sheikh Hasina", "2009 - 2024"], [("Muhammad Yunus (conseiller principal)", "Muhammad Yunus (chief adviser)"), "2024 - 2026"], ["Tarique Rahman", ("depuis 2026", "since 2026")]]},
        "src": [("Wikipédia, gouvernement", "https://en.wikipedia.org/wiki/Government_of_Bangladesh"), ("All India Radio", "https://www.newsonair.gov.in/bangladesh-bnp-leader-tarique-rahman-to-take-oath-as-prime-minister-in-dhaka-today")],
    },
    "parties": {
        "intro": ("Un paysage longtemps dominé par le duel entre la Ligue Awami et le BNP, bouleversé par le soulèvement de 2024.", "A landscape long dominated by the duel between the Awami League and the BNP, upended by the 2024 uprising."),
        "list": [
            (("Parti nationaliste du Bangladesh", "Bangladesh Nationalist Party"), "BNP", ("Au pouvoir, centre droit", "In power, centre-right"), ("Fondé par Ziaur Rahman en 1978, dirigé par Tarique Rahman.", "Founded by Ziaur Rahman in 1978, led by Tarique Rahman.")),
            (("Jamaat-e-Islami", "Jamaat-e-Islami"), "", ("Opposition, islamiste", "Opposition, Islamist"), ("Premier parti d'opposition depuis 2026 ; il conteste les résultats dans une trentaine de circonscriptions.", "The largest opposition party since 2026; it disputes the results in some thirty constituencies.")),
            (("Parti national des citoyens", "National Citizen Party"), "NCP", ("Opposition", "Opposition"), ("Créé en 2025 par des meneurs étudiants du soulèvement.", "Set up in 2025 by student leaders of the uprising.")),
            (("Ligue Awami", "Awami League"), "AL", ("Interdite d'activité", "Banned from activity"), ("Parti de Sheikh Hasina, suspendu depuis mai 2025.", "Sheikh Hasina's party, suspended since May 2025.")),
        ],
        "src": [("Dhaka Tribune", "https://www.dhakatribune.com/bangladesh/election/403276/bnp-sweeps-with-209-seats-jamaat-gets-68-ncp-6")],
    },
    "elections": {
        "intro": ("Les élections du 12 février 2026, les premières depuis la chute de Sheikh Hasina.", "The election of 12 February 2026, the first since Sheikh Hasina's fall."),
        "list": [
            {"k": ("Législatives, 12 février 2026", "General election, 12 February 2026"), "h": ("Large victoire du BNP", "Landslide for the BNP"),
             "p": ("Sièges remportés selon le premier décompte (297 sièges proclamés).", "Seats won according to the first count (297 seats declared)."),
             "stack": [("BNP", 209, "#1f6f43"), ("Jamaat-e-Islami", 68, "#7a9a3a"), (("NCP et autres", "NCP and others"), 20, "#a7adb8")],
             "aria": ("Sièges remportés en 2026", "Seats won in 2026"),
             "src": [("Dhaka Tribune", "https://www.dhakatribune.com/bangladesh/election/403276/bnp-sweeps-with-209-seats-jamaat-gets-68-ncp-6")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Jatiya Sangsad', 'Jatiya Sangsad'), 'meta': ('Élu le 12 février 2026', 'Elected on 12 February 2026'), 'rows': 9, 'groups': [['Jamaat', ('Jamaat-e-Islami', 'Jamaat-e-Islami'), 76, '#2e7d32'], ['NCP', ('Parti national citoyen', 'National Citizen Party'), 8, '#e07b00'], ['Opp.', ("Autres partis d'opposition", 'Other opposition parties'), 4, '#8d6e63'], ['Autres', ('Non alignés', 'Crossbench'), 4, '#a7a9ac'], ['Ind.', ('Indépendants soutenant le gouvernement', 'Independents backing the government'), 7, '#90a4c8'], ['Alliés', ('Alliés du BNP', 'BNP allies'), 3, '#5c7fc0'], ['BNP', ('Parti nationaliste du Bangladesh', 'Bangladesh Nationalist Party'), 246, '#1f4e9c'], ['Vac.', ('Sièges vacants', 'Vacant seats'), 2, '#d5d0c6']], 'note': ("Composition actuelle, sièges réservés aux femmes compris. La Ligue Awami, interdite d'activité, n'a pas pu se présenter.", 'Current composition, including seats reserved for women. The Awami League, barred from political activity, could not stand.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Jatiya_Sangsad')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le retour de Hasina", "Hasina's return"), ("Refoulée à la frontière le 28 décembre 2026, elle promet de revenir ; des affrontements restent à craindre.", "Turned back at the border on 28 December 2026, she vows to return; clashes remain a concern.")),
            (("Les réformes", "The reforms"), ("Appliquer la Charte de juillet : seconde chambre, justice indépendante, limites de mandat.", "Implementing the July Charter: an upper chamber, independent courts, term limits.")),
            (("La justice transitionnelle", "Transitional justice"), ("Près de 1 400 morts lors de la répression de 2024 selon l'ONU.", "Some 1,400 people killed in the 2024 crackdown according to the UN.")),
            (("Les relations avec l'Inde", "Relations with India"), ("New Delhi abrite Sheikh Hasina et ne l'a pas extradée.", "New Delhi hosts Sheikh Hasina and has not extradited her.")),
            (("L'économie", "The economy"), ("Dépendance au textile, inflation et sortie prévue de la catégorie des pays les moins avancés.", "Reliance on garments, inflation and a planned exit from least-developed-country status.")),
        ],
        "src": [("ICG, Bangladesh", "https://www.crisisgroup.org/asia/south-asia/bangladesh"), ("HCDH, rapport 2025", "https://www.ohchr.org/en/countries/bangladesh")],
    },
    "history": [
        ("1947", ("Partition de l'Inde : le Bengale oriental devient le Pakistan oriental.", "Partition of India: East Bengal becomes East Pakistan.")),
        ("1971", ("Guerre de libération et indépendance, sous Sheikh Mujibur Rahman.", "Liberation war and independence, under Sheikh Mujibur Rahman.")),
        ("1975", ("Assassinat de Mujibur Rahman ; régimes militaires.", "Mujibur Rahman assassinated; military regimes.")),
        ("1991", ("Retour au régime parlementaire ; Khaleda Zia Première ministre.", "Return to parliamentary rule; Khaleda Zia prime minister.")),
        ("2009", ("Sheikh Hasina revient au pouvoir pour quinze ans.", "Sheikh Hasina returns to power for fifteen years.")),
        ("2024", ("Soulèvement étudiant, fuite de Hasina, gouvernement Yunus.", "Student uprising, Hasina flees, Yunus government.")),
        ("2026", ("Victoire du BNP ; Tarique Rahman Premier ministre.", "BNP victory; Tarique Rahman prime minister.")),
    ],
    "lexicon": [
        (("Jatiya Sangsad", "Jatiya Sangsad"), ("« Parlement national », la chambre unique.", "\"National Parliament\", the single chamber.")),
        (("Charte de juillet", "July Charter"), ("Programme de réformes issu du soulèvement de juillet 2024.", "Reform programme born of the July 2024 uprising.")),
        (("Conseiller principal", "Chief adviser"), ("Titre de Muhammad Yunus, chef du gouvernement intérimaire.", "Muhammad Yunus's title as head of the interim government.")),
    ],
    "sources": [
        (("Al Jazeera, élections 2026", "Al Jazeera, 2026 election"), "https://www.aljazeera.com/news/2026/2/13/bangladesh-election-results-2026-who-won-who-lost-whats-next"),
        (("The Daily Star", "The Daily Star"), "https://www.thedailystar.net/"),
        (("International IDEA, février 2026", "International IDEA, February 2026"), "https://www.idea.int/democracytracker/report/bangladesh/february-2026"),
        (("International Crisis Group, Bangladesh", "International Crisis Group, Bangladesh"), "https://www.crisisgroup.org/asia/south-asia/bangladesh"),
    ],
}
