"""Archè · Chili / Chile. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D8 = ("8 décembre 2026", "8 December 2026")

CL = {
    "name": ("Chili", "Chile"),
    "date": D8,
    "region": LATAM,
    "desc": ("La vie politique chilienne en clair : le président José Antonio Kast depuis mars 2026, un Congrès sans majorité, la sécurité et l'immigration, la réforme fiscale et les enjeux. Archè, une création Stoicism.",
             "Chilean politics explained: President José Antonio Kast since March 2026, a Congress without a majority, security and immigration, tax reform and the issues. Archè, a Stoicism creation."),
    "flag": ["#ffffff", "#0039a6", "#d52b1e"],
    "lead": ("Le Chili est une république présidentielle de 20 millions d'habitants. José Antonio Kast, chef du Parti républicain, a été élu en décembre 2025 avec plus de 58 % des voix face à la communiste Jeannette Jara. Investi le 11 mars 2026, il est le président le plus à droite depuis le retour de la démocratie en 1990. Il promet un « gouvernement d'urgence » sur la sécurité et l'immigration, mais n'a pas de majorité au Congrès, où la gauche reste le premier bloc.",
             "Chile is a presidential republic of 20 million people. José Antonio Kast, leader of the Republican Party, was elected in December 2025 with more than 58% of the vote against communist Jeannette Jara. Sworn in on 11 March 2026, he is the most right-wing president since democracy returned in 1990. He promises an “emergency government” on security and immigration, but has no majority in Congress, where the left remains the largest bloc."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1980, révisée", "1980 constitution, amended")),
        (("Président", "President"), ("José Antonio Kast", "José Antonio Kast"), ("Parti républicain, depuis le 11 mars 2026", "Republican Party, since 11 March 2026")),
        (("Mandat", "Term"), ("Quatre ans", "Four years"), ("Pas de réélection immédiate", "No immediate re-election")),
        (("Chambre des députés", "Chamber of Deputies"), ("155 sièges", "155 seats"), ("Gauche en tête, sans majorité", "Left ahead, without a majority")),
        (("Sénat", "Senate"), ("50 sièges", "50 seats"), ("Partagé", "Split")),
        (("Second tour 2025", "2025 runoff"), ("Plus de 58 %", "More than 58%"), ("14 décembre 2025", "14 December 2025")),
        (("Capitale", "Capital"), ("Santiago", "Santiago"), ("Environ 20 millions d'habitants", "About 20 million people")),
        (("Économie", "Economy"), ("Premier producteur mondial de cuivre", "World's largest copper producer"), ("Environ un quart de la production mondiale", "About a quarter of world output")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Octobre 2028", "October 2028"), "h": ("Élections municipales et régionales", "Municipal and regional elections"), "p": ("Maires, conseillers et gouverneurs régionaux.", "Mayors, councillors and regional governors.")},
            {"d": ("Novembre 2029", "November 2029"), "h": ("Présidentielle et législatives", "Presidential and parliamentary elections"), "p": ("Kast ne pourra pas se représenter immédiatement.", "Kast will not be able to run again immediately.")},
        ],
        "next_src": [("Servel", "https://www.servel.cl/")],
        "news": [
            {"d": ("18 décembre 2026", "18 December 2026"), "h": ("Quatrième remaniement", "Fourth reshuffle"), "p": ("José Antonio Kast change notamment les ministres de l'Économie, du Travail et de l'Énergie.", "José Antonio Kast replaces, among others, the ministers of the Economy, Labour and Energy."), "hot": True},
            {"d": ("Juillet 2026", "July 2026"), "h": ("La « méga-réforme » votée", "The “mega-reform” passes"), "p": ("Le Congrès approuve l'essentiel de la grande réforme fiscale et économique du gouvernement ; un point est renvoyé en commission mixte.", "Congress approves most of the government's sweeping tax and economic reform; one point goes to a joint committee.")},
            {"d": ("19 mai 2026", "19 May 2026"), "h": ("Premier remaniement", "First reshuffle"), "p": ("Deux mois après son arrivée, Kast remplace sa ministre de la Sécurité et sa porte-parole. Martín Arrau prend la Sécurité, Claudio Alvarado cumule l'Intérieur et le porte-parolat.", "Two months in, Kast replaces his security minister and spokesperson. Martín Arrau takes Security; Claudio Alvarado combines Interior and spokesperson duties.")},
            {"d": ("11 mars 2026", "11 March 2026"), "h": ("Investiture de Kast", "Kast sworn in"), "p": ("Il succède à Gabriel Boric.", "He succeeds Gabriel Boric.")},
        ],
        "src": [("T13, 18 décembre 2026", "https://www.t13.cl/noticia/politica/asi-quedo-conformado-equipo-ministerial-presidente-kast-cambio-gabinete-18-12-2026"), ("AJC / AP, juillet 2026", "https://www.ajc.com/news/2026/07/chiles-congress-puts-president-kasts-economic-overhaul-on-track-to-becoming-law/"), ("MercoPress, mai 2026", "https://en.mercopress.com/2026/05/20/chile-security-and-spokesperson-ministers-fall-in-first-cabinet-reshuffle-of-kast-s-government"),
                ("NPR, mars 2026", "https://www.npr.org/2026/03/11/nx-s1-5743653/chile-turns-right-kast-inaugurated-as-nations-most-conservative-leader-since-pinochet")],
    },
    "regime": {
        "intro": ("Un régime présidentiel fort, encadré par la Constitution héritée de la dictature et plusieurs fois réformée.", "A strong presidential system, framed by the constitution inherited from the dictatorship and amended many times."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour quatre ans, il nomme les ministres et a l'initiative de nombreuses lois.", "Elected for four years, he appoints ministers and initiates much legislation.")},
            {"k": ("Le Congrès", "Congress"), "h": ("À Valparaíso", "In Valparaíso"), "p": ("155 députés élus pour quatre ans et 50 sénateurs pour huit ans.", "155 deputies elected for four years and 50 senators for eight.")},
            {"k": ("Le Tribunal constitutionnel", "The Constitutional Court"), "h": ("Contrôle des lois", "Reviews laws"), "p": ("Il peut censurer une loi avant sa promulgation.", "It can strike down a law before it is promulgated.")},
        ],
        "callout": ("Deux projets de nouvelle Constitution, l'un écrit par la gauche en 2022, l'autre par la droite en 2023, ont été rejetés par référendum.", "Two draft new constitutions, one written by the left in 2022 and one by the right in 2023, were rejected by referendum."),
        "src": [("Biblioteca del Congreso Nacional", "https://www.bcn.cl/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "José Antonio Kast", "photo": "José Antonio Kast",
             "text": ("Avocat, fondateur du Parti républicain en 2019, battu en 2021 par Gabriel Boric.", "A lawyer who founded the Republican Party in 2019, beaten by Gabriel Boric in 2021."),
             "facts": [(("En fonction depuis", "In office since"), ("11 mars 2026", "11 March 2026"))]},
            {"role": ("Ministre de l'Intérieur et porte-parole", "Interior minister and spokesperson"), "name": "Claudio Alvarado", "photo": "Claudio Alvarado",
             "text": ("Ancien député de l'UDI, pivot politique du gouvernement.", "A former UDI deputy, the government's political linchpin."),
             "facts": []},
            {"role": ("Ministre de la Sécurité", "Security minister"), "name": "Martín Arrau", "photo": "Martín Arrau",
             "text": ("Nommé lors du remaniement de mai 2026.", "Appointed in the May 2026 reshuffle."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Michelle Bachelet", "2014 - 2018"], ["Sebastián Piñera", "2018 - 2022"], ["Gabriel Boric", "2022 - 2026"], ["José Antonio Kast", ("depuis 2026", "since 2026")]]},
        "src": [("CNN Chile, mai 2026", "https://www.cnnchile.com/pais/primer-cambio-de-gabinete-del-presidente-kast-salen-steinert-y-sedini-arrau-a-seguridad-alvarado-a-voceria-y-se-crean-biministros/")],
    },
    "parl": {
        "chambers": [
            {"name": ("Chambre des députés", "Chamber of Deputies"), "meta": ("Élue le 16 novembre 2025", "Elected on 16 November 2025"), "rows": 7, "maj": 78,
             "groups": [["UxCh", ("Unidad por Chile (gauche et centre gauche)", "Unidad por Chile (left and centre-left)"), 61, "#d6203a"],
                        ["VRH", ("Verts, régionalistes et humanistes", "Greens, regionalists and humanists"), 3, "#3aa655"],
                        ["Ind", ("Indépendant", "Independent"), 1, "#a7adb8"],
                        ["PDG", ("Parti de la gente", "Party of the People"), 14, "#f2b705"],
                        ["CGU", ("Chile Grande y Unido (droite traditionnelle)", "Chile Grande y Unido (traditional right)"), 34, "#2b6cb0"],
                        ["CxCh", ("Cambio por Chile (Républicains et alliés)", "Cambio por Chile (Republicans and allies)"), 42, "#0b2a5b"]],
             "note": ("Les deux coalitions de droite totalisent 76 sièges, deux de moins que la majorité : le PDG fait souvent la décision.", "The two right-wing coalitions total 76 seats, two short of a majority: the PDG often tips the balance."),
             "src": [("Chambre des députés", "https://www.camara.cl/cms/2026/03/12/camara-renueva-mas-del-50-de-su-integracion/"), ("Emol", "https://www.emol.com/noticias/Nacional/2025/11/16/1183365/composicion-del-congreso-tras-elecciones.html")]},
        ],
    },
    "parties": {
        "intro": ("Une droite divisée en deux blocs face à une gauche unie.", "A right split into two blocs facing a united left."),
        "list": [
            (("Parti républicain", "Republican Party"), "PRep", ("Droite conservatrice, au pouvoir", "Conservative right, in power"), ("Le parti de Kast, au cœur de Cambio por Chile.", "Kast's party, at the heart of Cambio por Chile.")),
            (("Chile Vamos (UDI, RN, Evópoli)", "Chile Vamos (UDI, RN, Evópoli)"), "", ("Centre droit, allié", "Centre-right, ally"), ("La droite traditionnelle, dans la coalition Chile Grande y Unido.", "The traditional right, in the Chile Grande y Unido coalition.")),
            (("Parti communiste", "Communist Party"), "PC", ("Gauche, opposition", "Left, opposition"), ("Le parti de Jeannette Jara, candidate battue en 2025.", "The party of Jeannette Jara, the defeated 2025 candidate.")),
            (("Frente Amplio", "Broad Front"), "FA", ("Gauche, opposition", "Left, opposition"), ("Le parti de l'ancien président Gabriel Boric.", "Former President Gabriel Boric's party.")),
            (("Parti de la gente", "Party of the People"), "PDG", ("Populiste", "Populist"), ("Le parti de Franco Parisi, arbitre à la Chambre.", "Franco Parisi's party, the arbiter in the Chamber.")),
        ],
        "src": [("The Clinic, novembre 2025", "https://www.theclinic.cl/2025/11/17/partido-republicano-se-impone-como-la-principal-fuerza-en-el-congreso-y-obliga-al-oficialismo-a-buscar-apoyo-en-la-sorpresiva-bancada-del-pdg/amp/")],
    },
    "elections": {
        "intro": ("Les élections générales de 2025.", "The 2025 general election."),
        "list": [
            {"k": ("Présidentielle, 16 novembre et 14 décembre 2025", "Presidential, 16 November and 14 December 2025"), "h": ("Kast élu", "Kast elected"),
             "p": ("Arrivé deuxième au premier tour derrière Jeannette Jara, il l'emporte largement au second tour avec plus de 58 % des voix.", "Second in the first round behind Jeannette Jara, he wins the runoff comfortably with more than 58% of the vote."),
             "src": [("PBS", "https://www.pbs.org/newshour/world/jose-antonio-kast-sworn-in-as-chiles-president-in-sharpest-shift-to-the-right-since-pinochet")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Majoritaire à deux tours", "Two-round majority"), "p": ("Vote obligatoire depuis 2022.", "Compulsory voting since 2022.")},
            {"k": ("Congrès", "Congress"), "h": ("Proportionnelle", "Proportional"), "p": ("Par districts pour la Chambre, par régions pour le Sénat.", "By district for the Chamber, by region for the Senate.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Hausse de la criminalité organisée, priorité du gouvernement.", "Rising organised crime, the government's priority.")),
            (("L'immigration", "Immigration"), ("Kast veut expulser les migrants en situation irrégulière et fermer la frontière nord.", "Kast wants to deport undocumented migrants and close the northern border.")),
            (("Les finances publiques", "Public finances"), ("Coupes budgétaires et baisses d'impôts : la gauche dénonce leurs effets sociaux.", "Spending cuts and tax cuts: the left criticises their social effects.")),
            (("La Constitution", "The constitution"), ("Le débat sur un texte post-Pinochet reste ouvert après deux échecs.", "The debate on a post-Pinochet text remains open after two failures.")),
        ],
        "src": [("KAS, 100 jours du gouvernement Kast", "https://www.kas.de/pl/web/polen/informacje-z-kraju/detail/-/content/100-days-of-the-kast-government-in-chile")],
    },
    "history": [
        ("1818", ("Indépendance.", "Independence.")),
        ("1970", ("Salvador Allende élu président.", "Salvador Allende elected president.")),
        ("1973", ("Coup d'État d'Augusto Pinochet.", "Augusto Pinochet's coup.")),
        ("1990", ("Retour de la démocratie.", "Return to democracy.")),
        ("2019", ("Grand mouvement social, l'« estallido ».", "Major social uprising, the “estallido”.")),
        ("2022", ("Rejet d'un premier projet de Constitution.", "First draft constitution rejected.")),
        ("2023", ("Rejet d'un second projet.", "Second draft rejected.")),
        ("2026", ("José Antonio Kast président.", "José Antonio Kast president.")),
    ],
    "lexicon": [
        (("Estallido social", "Estallido social"), ("Révolte sociale d'octobre 2019.", "The social uprising of October 2019.")),
        (("Servel", "Servel"), ("Service électoral du Chili.", "Chile's electoral service.")),
    ],
    "sources": [
        (("Chambre des députés du Chili", "Chilean Chamber of Deputies"), "https://www.camara.cl/"),
        (("Servel", "Servel"), "https://www.servel.cl/"),
        (("MercoPress", "MercoPress"), "https://en.mercopress.com/"),
    ],
}
