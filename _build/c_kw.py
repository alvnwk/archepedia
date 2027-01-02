"""Archè · Koweït. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_iq import ME

D12 = ("12 décembre 2026", "12 December 2026")

KW = {
    "name": ("Koweït", "Kuwait"),
    "date": D12,
    "region": ME,
    "desc": ("La vie politique koweïtienne en clair : l'émir Michaal al-Ahmad, l'Assemblée nationale suspendue depuis 2024, le gouvernement d'Ahmad Abdallah al-Sabah, les frappes iraniennes de 2026 et les enjeux. Archè, une création Stoicism.",
             "Kuwaiti politics explained: Emir Mishal al-Ahmad, the National Assembly suspended since 2024, Ahmad Abdullah al-Sabah's government, the 2026 Iranian strikes and the issues. Archè, a Stoicism creation."),
    "flag": ["#007a3d", "#ffffff", "#ce1126"],
    "lead": ("Le Koweït est un émirat héréditaire de la famille Al-Sabah. Il avait le Parlement élu le plus puissant du Golfe, mais l'émir Michaal al-Ahmad l'a dissous le 10 mai 2024 et a suspendu pour quatre ans au plus plusieurs articles de la Constitution : depuis, l'émir et le gouvernement légifèrent par décrets. Grand producteur de pétrole, le pays a été touché en 2026 par des frappes iraniennes, notamment sur la raffinerie d'Al-Ahmadi.",
             "Kuwait is a hereditary emirate of the Al-Sabah family. It had the most powerful elected parliament in the Gulf, but Emir Mishal al-Ahmad dissolved it on 10 May 2024 and suspended several articles of the constitution for up to four years: since then, the emir and government have legislated by decree. A major oil producer, the country was hit in 2026 by Iranian strikes, notably on the Al-Ahmadi refinery."),
    "facts": [
        (("Régime", "System"), ("Monarchie (émirat)", "Monarchy (emirate)"), ("Constitution de 1962, en partie suspendue", "1962 constitution, partly suspended")),
        (("Émir", "Emir"), ("Michaal al-Ahmad al-Jaber al-Sabah", "Mishal al-Ahmad al-Jaber al-Sabah"), ("Depuis décembre 2023", "Since December 2023")),
        (("Prince héritier", "Crown Prince"), ("Sabah Khaled al-Hamad al-Sabah", "Sabah Khalid al-Hamad al-Sabah"), ("Depuis juin 2024", "Since June 2024")),
        (("Premier ministre", "Prime Minister"), ("Ahmad Abdallah al-Ahmad al-Sabah", "Ahmad Abdullah al-Ahmad al-Sabah"), ("Depuis mai 2024", "Since May 2024")),
        (("Parlement", "Parliament"), ("Assemblée nationale (50 élus)", "National Assembly (50 elected)"), ("Suspendue depuis le 10 mai 2024", "Suspended since 10 May 2024")),
        (("Partis politiques", "Political parties"), ("Non reconnus", "Not recognised"), ("Des « blocs » politiques tolérés", "Political \"blocs\" tolerated")),
        (("Capitale", "Capital"), ("Koweït (ville)", "Kuwait City"), ("Population du pays : environ 5 millions, dont un tiers de citoyens", "Country population: about 5 million, a third of them citizens")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("Au plus tard mai 2028", "By May 2028"), "h": ("Fin de la suspension", "End of the suspension"), "p": ("Le décret de 2024 fixe à quatre ans au plus la suspension de l'Assemblée et l'examen d'une révision constitutionnelle.", "The 2024 decree sets a maximum of four years for the suspension of the Assembly and the review of constitutional changes.")},
        ],
        "next_src": [("CRS, Kuwait", "https://www.congress.gov/crs-product/RS21513")],
        "news": [
            {"d": ("2 janvier 2027", "2 January 2027"), "h": ("Alerte aux missiles iraniens", "Iranian missile alert"), "p": ("L'armée dit répondre à des menaces de missiles venus d'Iran, après la reprise des frappes américaines et israéliennes.", "The army says it is responding to missile threats from Iran, after US and Israeli strikes resumed."), "hot": True},
            {"d": ("Avril à juillet 2026", "April to July 2026"), "h": ("Frappes iraniennes", "Iranian strikes"), "p": ("Pendant la guerre entre l'Iran et les États-Unis, des frappes visent une usine de dessalement, la raffinerie d'Al-Ahmadi et des bases utilisées par l'armée américaine.", "During the war between Iran and the United States, strikes hit a desalination plant, the Al-Ahmadi refinery and bases used by the US military."), "hot": True},
            {"d": ("1er février 2026", "1 February 2026"), "h": ("Remaniement", "Cabinet reshuffle"), "p": ("Sept nouveaux ministres entrent au gouvernement ; Jarrah Jaber al-Ahmad al-Sabah devient ministre des Affaires étrangères.", "Seven new ministers join the government; Jarrah Jaber al-Ahmad al-Sabah becomes foreign minister.")},
            {"d": ("10 mai 2024", "10 May 2024"), "h": ("Parlement dissous", "Parliament dissolved"), "p": ("L'émir dissout l'Assemblée élue un mois plus tôt et suspend sept articles de la Constitution.", "The emir dissolves the Assembly elected a month earlier and suspends seven articles of the constitution.")},
        ],
        "src": [("Al Jazeera, 2 janvier 2027, pays du Golfe", "https://www.aljazeera.com/news/2027/1/2/alerts-issued-as-iran-attacks-gulf-nations-in-response-to-us-israel-strikes"), ("KUNA, remaniement", "https://www.kuna.net.kw/ArticleDetails.aspx?id=3272898&language=en"), ("Al Jazeera, 8 avril 2026", "https://www.aljazeera.com/news/2026/4/8/uae-kuwait-bahrain-report-attacks-despite-iran-us-ceasefire")],
    },
    "regime": {
        "intro": ("Une monarchie qui avait le Parlement le plus fort du Golfe, aujourd'hui suspendu.", "A monarchy that had the strongest parliament in the Gulf, now suspended."),
        "cards": [
            {"k": ("L'émir", "The emir"), "h": ("Chef de l'État", "Head of state"), "p": ("Choisi parmi les descendants de Moubarak al-Sabah, il nomme le Premier ministre et peut dissoudre l'Assemblée.", "Chosen among the descendants of Mubarak al-Sabah, he appoints the prime minister and can dissolve the Assembly.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Dirigé par un membre de la famille régnante", "Led by a member of the ruling family"), "p": ("Les ministères régaliens restent en général aux Al-Sabah.", "The key ministries usually stay with the Al-Sabah.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("50 députés élus", "50 elected members"), "p": ("Elle pouvait interpeller les ministres et refuser des lois, d'où des blocages fréquents ; sept élections ont eu lieu entre 2012 et 2024.", "It could question ministers and reject laws, leading to frequent deadlock; seven elections were held between 2012 and 2024.")},
        ],
        "callout": ("En suspendant l'Assemblée, l'émir a invoqué la paralysie des institutions ; la Constitution doit être réexaminée pendant la suspension.", "In suspending the Assembly, the emir cited institutional paralysis; the constitution is to be reviewed during the suspension."),
        "src": [("BTI 2026, Koweït", "https://bti-project.org/en/reports/country-report/KWT"), ("Constitute Project", "https://www.constituteproject.org/constitution/Kuwait_1992")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Émir", "Emir"), "name": "Michaal al-Ahmad al-Jaber al-Sabah", "photo": "Michaal al-Ahmad al-Jaber al-Sabah",
             "text": ("Longtemps chef de la Garde nationale, il a succédé à son demi-frère Nawaf le 16 décembre 2023.", "Long head of the National Guard, he succeeded his half-brother Nawaf on 16 December 2023."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("16 décembre 2023", "16 December 2023"))]},
            {"role": ("Prince héritier", "Crown Prince"), "name": "Sabah Khaled al-Hamad al-Sabah", "photo": "Sabah Khaled al-Hamad al-Sabah",
             "text": ("Ancien Premier ministre (2019-2022), désigné héritier par l'émir.", "A former prime minister (2019-2022), named heir by the emir."),
             "facts": [(("Désigné le", "Named on"), ("1er juin 2024", "1 June 2024"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Ahmad Abdallah al-Ahmad al-Sabah", "photo": "Ahmad Abdallah al-Ahmad al-Sabah",
             "text": ("Ancien ministre des Finances et du Pétrole ; son gouvernement a été remanié pour la quatrième fois en février 2026.", "A former finance and oil minister; his government was reshuffled for the fourth time in February 2026."),
             "facts": [(("En fonction depuis", "In office since"), ("Mai 2024", "May 2024"))]},
        ],
        "src": [("Diwan de l'émir", "https://www.da.gov.kw/en/"), ("Times Kuwait", "https://timeskuwait.com/seven-new-faces-join-cabinet-as-amiri-decree-reshapes-government-structure/")],
    },
    "elections": {
        "intro": ("La dernière élection avant la suspension.", "The last election before the suspension."),
        "list": [
            {"k": ("Législatives, 4 avril 2024", "Parliamentary, 4 April 2024"), "h": ("Opposition majoritaire", "Opposition majority"),
             "p": ("Quatrième élection en quatre ans ; l'Assemblée est dissoute un mois plus tard.", "The fourth election in four years; the Assembly was dissolved a month later."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Kuwaiti_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La suspension du Parlement", "The suspended parliament"), ("Partisans et critiques débattent de l'avenir de la vie parlementaire après 2028.", "Supporters and critics debate the future of parliamentary life after 2028.")),
            (("La nationalité", "Citizenship"), ("Des dizaines de milliers de personnes ont perdu la nationalité koweïtienne depuis 2024, selon les ONG.", "Tens of thousands of people have lost Kuwaiti citizenship since 2024, according to NGOs.")),
            (("La sécurité", "Security"), ("Frappes iraniennes en 2026 sur les infrastructures et les bases américaines.", "Iranian strikes in 2026 on infrastructure and US bases.")),
            (("L'après-pétrole", "Life after oil"), ("Le pétrole fournit l'essentiel des recettes ; la diversification avance lentement.", "Oil provides most revenue; diversification is slow.")),
            (("Les bidoun", "The bidoon"), ("Des dizaines de milliers d'apatrides réclament la nationalité.", "Tens of thousands of stateless people seek citizenship.")),
        ],
        "src": [("Human Rights Watch, Koweït", "https://www.hrw.org/middle-east/n-africa/kuwait"), ("BTI 2026", "https://bti-project.org/en/reports/country-report/KWT")],
    },
    "history": [
        ("1756", ("Les Al-Sabah prennent la tête de Koweït.", "The Al-Sabah take the lead in Kuwait.")),
        ("1961", ("Fin du protectorat britannique, indépendance.", "End of the British protectorate, independence.")),
        ("1962", ("Constitution et Assemblée nationale élue.", "Constitution and an elected National Assembly.")),
        ("1990", ("Invasion par l'Irak de Saddam Hussein.", "Invasion by Saddam Hussein's Iraq.")),
        ("1991", ("Libération par une coalition internationale.", "Liberation by an international coalition.")),
        ("2005", ("Droit de vote des femmes.", "Women win the right to vote.")),
        ("2024", ("Dissolution de l'Assemblée et suspension d'une partie de la Constitution.", "Assembly dissolved and part of the constitution suspended.")),
    ],
    "lexicon": [
        (("Diwaniya", "Diwaniya"), ("Réunion régulière chez un particulier, lieu traditionnel de débat politique.", "A regular gathering at a private home, a traditional venue for political debate.")),
        (("Bidoun", "Bidoon"), ("« Sans » nationalité : résidents apatrides.", "\"Without\" citizenship: stateless residents.")),
        (("Interpellation", "Grilling"), ("Mise en cause d'un ministre par un député, pouvant mener à une motion de défiance.", "Questioning of a minister by an MP, which can lead to a no-confidence motion.")),
    ],
    "sources": [
        (("Diwan de l'émir", "Amiri Diwan"), "https://www.da.gov.kw/en/"),
        (("KUNA, agence de presse", "KUNA news agency"), "https://www.kuna.net.kw/"),
        (("BTI 2026", "BTI 2026"), "https://bti-project.org/en/reports/country-report/KWT"),
    ],
}
