"""Archè · Qatar. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, secs
from c_iq import ME

D9 = ("9 décembre 2026", "9 December 2026")

QA = {
    "name": ("Qatar", "Qatar"),
    "date": D9,
    "region": ME,
    "desc": ("La vie politique qatarie en clair : l'émir Tamim ben Hamad Al Thani, le Premier ministre Mohammed ben Abderrahmane Al Thani, le Conseil de la Choura redevenu nommé, la médiation diplomatique, les frappes iraniennes de 2026 et les enjeux. Archè, une création Stoicism.",
             "Qatari politics explained: Emir Tamim bin Hamad Al Thani, Prime Minister Mohammed bin Abdulrahman Al Thani, the Shura Council once again appointed, diplomatic mediation, the 2026 Iranian strikes and the issues. Archè, a Stoicism creation."),
    "flag": ["#ffffff", "#8a1538", "#8a1538", "#8a1538", "#8a1538"],
    "lead": ("Le Qatar est une monarchie héréditaire où la famille Al Thani règne depuis le XIXe siècle. L'émir Tamim ben Hamad détient l'essentiel des pouvoirs ; il n'y a pas de partis. En 2024, un référendum a supprimé l'élection d'une partie du Conseil de la Choura, introduite en 2021. Troisième exportateur mondial de gaz naturel liquéfié, le pays s'est imposé comme médiateur dans les conflits de Gaza, d'Afghanistan ou d'Ukraine. En 2026, des frappes iraniennes ont touché le complexe gazier de Ras Laffan.",
             "Qatar is a hereditary monarchy where the Al Thani family has ruled since the 19th century. Emir Tamim bin Hamad holds most powers; there are no parties. In 2024, a referendum abolished the election of part of the Shura Council, introduced in 2021. The world's third-largest exporter of liquefied natural gas, the country has become a mediator in the Gaza, Afghanistan and Ukraine conflicts. In 2026, Iranian strikes hit the Ras Laffan gas complex."),
    "facts": [
        (("Régime", "System"), ("Monarchie (émirat)", "Monarchy (emirate)"), ("Constitution de 2004, révisée en 2024", "2004 constitution, amended in 2024")),
        (("Émir", "Emir"), ("Tamim ben Hamad Al Thani", "Tamim bin Hamad Al Thani"), ("Depuis juin 2013", "Since June 2013")),
        (("Premier ministre", "Prime Minister"), ("Mohammed ben Abderrahmane Al Thani", "Mohammed bin Abdulrahman Al Thani"), ("Depuis mars 2023 ; aussi ministre des Affaires étrangères", "Since March 2023; also foreign minister")),
        (("Parlement", "Parliament"), ("Conseil de la Choura (45)", "Shura Council (45)"), ("Entièrement nommé depuis 2024", "Fully appointed since 2024")),
        (("Partis politiques", "Political parties"), ("Aucun", "None"), ("Interdits", "Not allowed")),
        (("Population", "Population"), ("Environ 3 millions", "About 3 million"), ("Moins de 15 % de citoyens qataris", "Fewer than 15% are Qatari citizens")),
        (("Capitale", "Capital"), ("Doha", "Doha"), ("Siège d'Al Jazeera", "Home of Al Jazeera")),
        (("Dans le monde", "In the world"), ("Conseil de coopération du Golfe", "Gulf Cooperation Council"), ("Base américaine d'Al-Udeid", "US Al Udeid air base")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("En cours", "Ongoing"), "h": ("Médiations régionales", "Regional mediation"), "p": ("Doha reste l'un des principaux intermédiaires entre Israël et le Hamas, et dans les crises liées à la guerre avec l'Iran.", "Doha remains one of the main go-betweens between Israel and Hamas, and in crises linked to the war with Iran.")},
        ],
        "next_src": [("Ministère des Affaires étrangères", "https://mofa.gov.qa/en")],
        "news": [
            {"d": ("2 janvier 2027", "2 January 2027"), "h": ("Une attaque de drone", "A drone attack"), "p": ("Après la reprise des frappes contre l'Iran, un drone cause des dégâts matériels dans la zone logistique de Wadi Aba Saleel, sans faire de blessé ; la défense aérienne procède à des interceptions.", "After strikes on Iran resume, a drone causes material damage in the Wadi Aba Saleel logistics area, with no injuries; air defences carry out interceptions."), "hot": True},
            {"d": ("18 décembre 2026", "18 December 2026"), "h": ("La médiation continue", "Mediation continues"), "p": ("Le Premier ministre affirme que Doha poursuit ses efforts entre les États-Unis et l'Iran.", "The Prime Minister says Doha is continuing its efforts between the United States and Iran.")},
            {"d": ("2026", "2026"), "h": ("Ras Laffan touché", "Ras Laffan hit"), "p": ("Une frappe iranienne sur le complexe gazier de Ras Laffan réduit d'environ 17 % les capacités d'exportation de GNL pour trois à cinq ans ; l'aviation qatarie abat deux bombardiers iraniens, une première.", "An Iranian strike on the Ras Laffan gas complex cuts LNG export capacity by about 17% for three to five years; the Qatari air force shoots down two Iranian bombers, a first."), "hot": True},
            {"d": ("9 septembre 2025", "9 September 2025"), "h": ("Frappe israélienne à Doha", "Israeli strike in Doha"), "p": ("Israël vise des dirigeants du Hamas réunis à Doha ; le Qatar dénonce une violation de sa souveraineté.", "Israel targets Hamas leaders meeting in Doha; Qatar denounces a violation of its sovereignty.")},
            {"d": ("5 novembre 2024", "5 November 2024"), "h": ("Fin des élections à la Choura", "Shura elections abolished"), "p": ("90,6 % des votants approuvent le retour à un Conseil entièrement nommé par l'émir.", "90.6% of voters approve a return to a council fully appointed by the emir.")},
        ],
        "src": [("Al Jazeera, 2 janvier 2027, pays du Golfe", "https://www.aljazeera.com/news/2027/1/2/alerts-issued-as-iran-attacks-gulf-nations-in-response-to-us-israel-strikes"), ("Al Jazeera, 18 décembre 2026", "https://www.aljazeera.com/news/2026/12/18/qatar-continuing-mediation-efforts-between-us-and-iran-prime-minister-says"), ("Wikipédia, le Qatar dans la guerre de 2026", "https://en.wikipedia.org/wiki/Qatar_in_the_2026_Iran_war"), ("Wikipédia, référendum de 2024", "https://en.wikipedia.org/wiki/2024_Qatari_constitutional_referendum")],
    },
    "regime": {
        "intro": ("Une monarchie où l'émir concentre les pouvoirs.", "A monarchy where the emir concentrates powers."),
        "cards": [
            {"k": ("L'émir", "The emir"), "h": ("Chef de l'État", "Head of state"), "p": ("Il nomme le Premier ministre et les ministres, ratifie les lois et commande les forces armées. La succession reste dans la famille Al Thani.", "He appoints the prime minister and ministers, ratifies laws and commands the armed forces. Succession stays within the Al Thani family.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Membre de la famille régnante, il cumule souvent un ministère clé.", "A member of the ruling family, he often also holds a key ministry.")},
            {"k": ("Le Conseil de la Choura", "The Shura Council"), "h": ("45 membres nommés", "45 appointed members"), "p": ("Il examine les lois et le budget. 30 membres avaient été élus en 2021, une expérience abandonnée en 2024 au nom de l'unité nationale.", "It reviews laws and the budget. 30 members were elected in 2021, an experiment abandoned in 2024 in the name of national unity.")},
        ],
        "callout": ("L'élection de 2021 avait divisé les tribus, car certaines familles naturalisées n'avaient pas le droit de vote : c'est la raison avancée pour revenir aux nominations.", "The 2021 election divided tribes, as some naturalised families could not vote: that was the reason given for returning to appointments."),
        "src": [("Wikipédia, référendum de 2024", "https://en.wikipedia.org/wiki/2024_Qatari_constitutional_referendum"), ("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/Qatar_2003")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Émir", "Emir"), "name": "Tamim ben Hamad Al Thani", "photo": "Tamim ben Hamad Al Thani", "wp": "Tamim bin Hamad Al Thani", "photo": "Tamim ben Hamad Al Thani",
             "text": ("Formé à Sandhurst, il a succédé à son père Hamad, qui a abdiqué en 2013.", "Trained at Sandhurst, he succeeded his father Hamad, who abdicated in 2013."),
             "facts": [(("Sur le trône depuis", "On the throne since"), ("25 juin 2013", "25 June 2013"))]},
            {"role": ("Premier ministre et ministre des Affaires étrangères", "Prime Minister and Foreign Minister"), "name": "Mohammed ben Abderrahmane Al Thani", "photo": "Mohammed ben Abderrahmane Al Thani", "wp": "Mohammed bin Abdulrahman bin Jassim Al Thani", "photo": "Mohammed ben Abderrahmane Al Thani",
             "text": ("Principal négociateur qatari dans les médiations sur Gaza.", "Qatar's chief negotiator in the Gaza mediation."),
             "facts": [(("En fonction depuis", "In office since"), ("7 mars 2023", "7 March 2023"))]},
        ],
        "src": [("Gouvernement du Qatar", "https://www.gco.gov.qa/en/")],
    },
    "elections": {
        "intro": ("Les derniers votes.", "The latest votes."),
        "list": [
            {"k": ("Référendum constitutionnel, 5 novembre 2024", "Constitutional referendum, 5 November 2024"), "h": ("Oui à 90,6 %", "90.6% yes"),
             "p": ("Suppression des élections à la Choura.", "Shura elections abolished."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Qatari_constitutional_referendum")]},
            {"k": ("Choura, 2 octobre 2021", "Shura, 2 October 2021"), "h": ("Premières élections législatives", "First legislative election"),
             "p": ("30 sièges élus sur 45 ; aucune femme élue.", "30 of 45 seats elected; no women elected."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2021_Qatari_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Frappes iraniennes en 2025 et 2026, frappe israélienne en 2025 : le pays cherche des garanties auprès des États-Unis.", "Iranian strikes in 2025 and 2026 and an Israeli strike in 2025: the country seeks guarantees from the United States.")),
            (("Le gaz", "Gas"), ("Le champ du North Field, partagé avec l'Iran, assure l'essentiel des revenus.", "The North Field, shared with Iran, provides most of its revenue.")),
            (("La médiation", "Mediation"), ("Talibans, Hamas, échanges de prisonniers entre la Russie et l'Ukraine : Doha mise sur son rôle d'intermédiaire.", "The Taliban, Hamas, prisoner swaps between Russia and Ukraine: Doha relies on its role as go-between.")),
            (("Les travailleurs migrants", "Migrant workers"), ("Réformes du travail depuis la Coupe du monde 2022 ; les ONG jugent leur application incomplète.", "Labour reforms since the 2022 World Cup; NGOs say they are not fully applied.")),
        ],
        "src": [("Amnesty International, Qatar", "https://www.amnesty.org/en/location/middle-east-and-north-africa/middle-east/qatar/"), ("Wikipédia, le Qatar dans la guerre de 2026", "https://en.wikipedia.org/wiki/Qatar_in_the_2026_Iran_war")],
    },
    "history": [
        ("1868", ("Accord avec la Grande-Bretagne reconnaissant les Al Thani.", "Agreement with Britain recognising the Al Thani.")),
        ("1971", ("Indépendance.", "Independence.")),
        ("1995", ("Hamad ben Khalifa renverse son père.", "Hamad bin Khalifa deposes his father.")),
        ("1996", ("Création d'Al Jazeera.", "Al Jazeera founded.")),
        ("2013", ("Abdication de Hamad ; Tamim émir.", "Hamad abdicates; Tamim becomes emir.")),
        ("2017", ("Blocus par l'Arabie saoudite, les Émirats, Bahreïn et l'Égypte (jusqu'en 2021).", "Blockade by Saudi Arabia, the UAE, Bahrain and Egypt (until 2021).")),
        ("2022", ("Coupe du monde de football.", "FIFA World Cup.")),
        ("2024", ("Fin des élections à la Choura.", "Shura elections abolished.")),
        ("2026", ("Frappes iraniennes sur Ras Laffan.", "Iranian strikes on Ras Laffan.")),
    ],
    "lexicon": [
        (("Choura", "Shura"), ("« Consultation » : conseil qui conseille l'émir.", "\"Consultation\": the council that advises the emir.")),
        (("Vision nationale 2030", "National Vision 2030"), ("Programme de développement pour préparer l'après-hydrocarbures.", "The development plan to prepare for life after hydrocarbons.")),
    ],
    "sources": [
        (("Bureau des communications du gouvernement", "Government Communications Office"), "https://www.gco.gov.qa/en/"),
        (("Ministère des Affaires étrangères", "Ministry of Foreign Affairs"), "https://mofa.gov.qa/en"),
        (("Al Jazeera, Qatar", "Al Jazeera, Qatar"), "https://www.aljazeera.com/where/qatar/"),
    ],
}
