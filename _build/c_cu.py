"""Archè · Cuba. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs

D8 = ("8 décembre 2026", "8 December 2026")
CAR = ("Caraïbes", "Caribbean")

CU = {
    "name": ("Cuba", "Cuba"),
    "date": D8,
    "region": CAR,
    "desc": ("La vie politique cubaine en clair : le parti unique, le président Miguel Díaz-Canel, l'Assemblée nationale, les pannes d'électricité, le blocus pétrolier américain de 2026 et les réformes économiques. Archè, une création Stoicism.",
             "Cuban politics explained: the single party, President Miguel Díaz-Canel, the National Assembly, power cuts, the 2026 US oil blockade and economic reforms. Archè, a Stoicism creation."),
    "flag": ["#002a8f", "#ffffff", "#cf142b"],
    "lead": ("Cuba est un État socialiste à parti unique : la Constitution de 2019 fait du Parti communiste la « force dirigeante supérieure » de la société. Miguel Díaz-Canel, premier dirigeant né après la révolution de 1959, préside le pays depuis 2018 et le parti depuis 2021. L'île traverse sa pire crise depuis les années 1990 : pénuries, coupures d'électricité générales et émigration massive. Depuis janvier 2026, Washington menace de sanctions tout pays qui lui fournit du pétrole et réclame un changement de dirigeants. Le 28 décembre 2026, les États-Unis ont frappé un site militaire et un chantier naval dans le port de La Havane ; Cuba a aussitôt rompu ses relations diplomatiques avec Washington.",
             "Cuba is a single-party socialist state: the 2019 constitution makes the Communist Party the “superior leading force” of society. Miguel Díaz-Canel, the first leader born after the 1959 revolution, has led the country since 2018 and the party since 2021. The island is going through its worst crisis since the 1990s: shortages, nationwide blackouts and mass emigration. Since January 2026, Washington has threatened sanctions on any country that supplies it with oil and is demanding a change of leaders. On 28 December 2026, the United States struck a military site and a shipyard in the port of Havana; Cuba immediately cut diplomatic ties with Washington."),
    "facts": [
        (("Régime", "System"), ("État socialiste à parti unique", "Single-party socialist state"), ("Constitution de 2019", "2019 constitution")),
        (("Président", "President"), ("Miguel Díaz-Canel", "Miguel Díaz-Canel"), ("Depuis 2018, réélu en 2023", "Since 2018, re-elected in 2023")),
        (("Premier secrétaire du Parti", "Party First Secretary"), ("Miguel Díaz-Canel", "Miguel Díaz-Canel"), ("Depuis avril 2021", "Since April 2021")),
        (("Premier ministre", "Prime minister"), ("Manuel Marrero Cruz", "Manuel Marrero Cruz"), ("Depuis décembre 2019", "Since December 2019")),
        (("Parlement", "Parliament"), ("Assemblée nationale du pouvoir populaire", "National Assembly of People's Power"), ("470 députés, élus en 2023", "470 deputies, elected in 2023")),
        (("Partis autorisés", "Legal parties"), ("Un seul", "One"), ("Parti communiste de Cuba", "Communist Party of Cuba")),
        (("Capitale", "Capital"), ("La Havane", "Havana"), ("Moins de 10 millions d'habitants", "Fewer than 10 million people")),
        (("Relations avec les États-Unis", "Relations with the US"), ("Embargo depuis 1962", "Embargo since 1962"), ("Relations diplomatiques rompues le 28 décembre 2026", "Diplomatic ties cut on 28 December 2026")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("2028", "2028"), "h": ("Élections à l'Assemblée nationale", "National Assembly elections"), "p": ("Fin du mandat de cinq ans de l'Assemblée élue en mars 2023 ; une liste unique de candidats est soumise aux électeurs.", "End of the five-year term of the Assembly elected in March 2023; voters are offered a single list of candidates.")},
        ],
        "next_src": [("Constitution de Cuba", "https://www.constituteproject.org/constitution/Cuba_2019")],
        "news": [
            {"d": ("31 décembre 2026", "31 December 2026"), "h": ("La Havane évoque un dialogue possible", "Havana says dialogue is possible"), "p": ("Le vice-ministre des Affaires étrangères Carlos Fernández de Cossío juge un dialogue possible si Washington respecte Cuba et le droit international. La présence militaire est renforcée dans la capitale.", "Deputy Foreign Minister Carlos Fernández de Cossío says dialogue is possible if Washington respects Cuba and international law. The military presence is stepped up in the capital."), "hot": True},
            {"d": ("28 décembre 2026", "28 December 2026"), "h": ("Cuba rompt avec les États-Unis", "Cuba cuts ties with the United States"), "p": ("Le ministre des Affaires étrangères Bruno Rodríguez annonce la rupture des relations diplomatiques, ordonne le départ des diplomates américains et demande une réunion d'urgence du Conseil de sécurité.", "Foreign Minister Bruno Rodríguez announces the end of diplomatic relations, orders US diplomats to leave and calls for an emergency Security Council meeting."), "hot": True},
            {"d": ("28 décembre 2026", "28 December 2026"), "h": ("Frappe américaine sur le port de La Havane", "US strike on the port of Havana"), "p": ("Les États-Unis bombardent un site militaire et un chantier naval. Donald Trump parle d'une « frappe de précision » contre des programmes de drones et de missiles. La Havane dénonce une agression injustifiée et une violation du droit international. Cuba fait état d'un blessé. Donald Trump évoque une « première phase » et menace d'aller plus loin.", "The United States bombs a military site and a shipyard. Donald Trump calls it a “precision strike” against drone and missile programmes. Havana denounces an unjustified act of aggression and a violation of international law. Cuba reports one person injured. Donald Trump speaks of a “first phase” and threatens to go further."), "hot": True},
            {"d": ("26 décembre 2026", "26 December 2026"), "h": ("Díaz-Canel : « pas de reddition »", "Díaz-Canel: “no surrender”"), "p": ("Le président répond au renforcement militaire américain autour de l'île.", "The president responds to the US military build-up around the island."), "hot": True},
            {"d": ("17 décembre 2026", "17 December 2026"), "h": ("Des dirigeants veulent partir, selon Washington", "Leaders want to leave, says Washington"), "p": ("Selon un responsable américain, certains dirigeants cubains ont demandé l'aide des États-Unis pour quitter le pays, sur fond de blocus pétrolier, de coupures d'électricité et de menace d'intervention militaire américaine. La Havane n'a pas confirmé.", "According to a US official, some Cuban leaders have asked the United States for help to leave the country, amid the fuel blockade, blackouts and the threat of US military action. Havana has not confirmed."), "hot": True},
            {"d": ("15 décembre 2026", "15 December 2026"), "h": ("709 prisonniers graciés", "709 prisoners pardoned"), "p": ("Le gouvernement annonce des grâces présidentielles pour 709 détenus, dans le cadre d'un accord avec le Vatican. L'ONG Cubalex confirme la libération de 14 personnes emprisonnées pour des raisons politiques ou pour avoir manifesté. Le même jour, la Colombie rompt ses relations diplomatiques avec Cuba.", "The government announces presidential pardons for 709 prisoners under an agreement with the Vatican. The NGO Cubalex confirms the release of 14 people jailed for political reasons or for protesting. The same day, Colombia cuts diplomatic ties with Cuba."), "hot": True},
            {"d": ("4 décembre 2026", "4 December 2026"), "h": ("Tracts sur La Havane", "Leaflets over Havana"), "p": ("Un petit avion lâche des tracts appelant à des élections libres. Miguel Díaz-Canel dénonce une violation de l'espace aérien ; Washington dément toute implication.", "A small plane drops leaflets calling for free elections. Miguel Díaz-Canel denounces a violation of Cuban airspace; Washington denies any involvement."), "hot": True},
            {"d": ("2 octobre 2026", "2 October 2026"), "h": ("Nouvelles restrictions américaines", "New US restrictions"), "p": ("Le président cubain accuse Washington d'hypocrisie après des sanctions visant les entreprises privées cubaines.", "The Cuban president accuses Washington of hypocrisy after sanctions targeting Cuban private businesses.")},
            {"d": ("Juin 2026", "June 2026"), "h": ("Réformes économiques", "Economic reforms"), "p": ("Ouverture aux investissements, participation des Cubains de l'étranger, moins de ministères et fin progressive des subventions universelles.", "Opening to investment, involvement of Cubans abroad, fewer ministries and a gradual end to universal subsidies.")},
            {"d": ("Janvier 2026", "January 2026"), "h": ("Blocus pétrolier américain", "US oil blockade"), "p": ("Donald Trump menace de droits de douane tout pays qui vend du pétrole à Cuba ; le réseau électrique s'effondre à plusieurs reprises.", "Donald Trump threatens tariffs on any country that sells oil to Cuba; the power grid collapses several times.")},
        ],
        "src": [("AP / WSLS, 31 décembre 2026", "https://www.wsls.com/news/world/2026/12/31/cuban-military-increases-havana-presence-days-after-trump-ordered-strikes/"), ("Times of Israel / AFP, 28 décembre 2026", "https://www.timesofisrael.com/cuba-breaks-off-diplomatic-ties-with-us-following-american-airstrikes/amp/"), ("NBC Washington, « première phase »", "https://www.nbcwashington.com/news/national-international/live-updates-us-launches-strike-against-cuba/4200388/"), ("NBC News, 28 décembre 2026", "https://www.nbcnews.com/world/cuba/live-blog/live-updates-us-launches-precision-strike-cuba-trump-rcna616709"), ("OnCubaNews, 28 décembre 2026", "https://oncubanews.com/cuba/minrex-el-ataque-de-eeuu-es-un-acto-de-agresion-injustificado/"), ("RTÉ, 28 décembre 2026", "https://www.rte.ie/news/us/2026/1228/1604153-us-cuba/"), ("Al Jazeera, 26 décembre 2026", "https://www.aljazeera.com/news/2026/12/26/as-the-us-threatens-cuba-what-are-the-possible-scenarios"), ("Hürriyet Daily News", "https://www.hurriyetdailynews.com/cuban-president-says-will-not-surrender-in-face-of-us-aggression-231050"), ("France 24, 17 décembre 2026", "https://www.france24.com/en/live-news/20261217-some-cuba-leaders-have-asked-us-for-help-to-leave-country-us-official"), ("AFP, 15 décembre 2026", "https://www.afp.com/en/cuba-pardons-over-700-prisoners-including-political-detainees"), ("Al Jazeera, décembre 2026", "https://www.aljazeera.com/news/2026/12/4/jet-drops-leaflets-over-havana-that-call-for-free-elections-in-cuba"), ("WLRN / AP, octobre 2026", "https://www.wlrn.org/light/americas/2026-10-02/diaz-canel-questions-us-measures-over-new-restrictions-on-cuban-private-firms"),
                ("Euronews, juin 2026", "https://www.euronews.com/2026/06/12/cuban-president-announces-economic-reforms-to-liberalise-the-embargo-hit-and-blockaded-isl"), ("PBS, mars 2026", "https://www.pbs.org/newshour/nation/rubio-calls-for-new-cuban-leaders-as-blackout-underscores-economic-crisis")],
    },
    "regime": {
        "intro": ("Un pouvoir organisé autour du Parti communiste.", "Power organised around the Communist Party."),
        "cards": [
            {"k": ("Le Parti communiste", "The Communist Party"), "h": ("Parti unique", "Single party"), "p": ("Son Bureau politique fixe les grandes orientations ; aucun autre parti n'est autorisé.", "Its Politburo sets the main policies; no other party is allowed.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Pouvoir suprême en théorie", "Supreme power in theory"), "p": ("Elle élit le président et le Conseil d'État, et siège quelques jours par an.", "It elects the president and the Council of State, and sits a few days a year.")},
            {"k": ("Le président", "The president"), "h": ("Deux mandats de cinq ans", "Two five-year terms"), "p": ("Élu par l'Assemblée ; la Constitution de 2019 limite à deux mandats et fixe un âge maximal de 60 ans pour une première élection.", "Elected by the Assembly; the 2019 constitution sets a two-term limit and a maximum age of 60 for a first election.")},
            {"k": ("Les forces armées", "The armed forces"), "h": ("Puissance économique", "Economic power"), "p": ("Leur conglomérat, GAESA, contrôle tourisme, commerce et devises.", "Their conglomerate, GAESA, controls tourism, trade and hard currency.")},
        ],
        "callout": ("Lors des élections, les électeurs approuvent ou non une liste de candidats choisie par des commissions liées au pouvoir : il y a autant de candidats que de sièges.", "At elections, voters approve or reject a list of candidates chosen by committees close to the government: there are as many candidates as seats."),
        "src": [("Constitution de Cuba", "https://www.constituteproject.org/constitution/Cuba_2019")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République et Premier secrétaire du Parti", "President and Party First Secretary"), "name": "Miguel Díaz-Canel", "photo": "Miguel Díaz-Canel",
             "text": ("Ingénieur, ancien dirigeant du parti dans la province de Villa Clara ; successeur désigné de Raúl Castro.", "An engineer and former party chief in Villa Clara province; Raúl Castro's chosen successor."),
             "facts": [(("Président depuis", "President since"), ("19 avril 2018", "19 April 2018"))]},
            {"role": ("Premier ministre", "Prime minister"), "name": "Manuel Marrero Cruz", "photo": "Manuel Marrero Cruz",
             "text": ("Ancien ministre du Tourisme, premier à occuper le poste rétabli en 2019.", "A former tourism minister, the first to hold the post restored in 2019."),
             "facts": []},
            {"role": ("Président de l'Assemblée nationale", "President of the National Assembly"), "name": "Esteban Lazo", "photo": "Esteban Lazo",
             "text": ("Membre historique du Bureau politique.", "A long-standing Politburo member."),
             "facts": []},
        ],
        "table": {"h": ("Les dirigeants depuis la révolution", "Leaders since the revolution"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Fidel Castro", "1959 - 2008"], ["Raúl Castro", "2008 - 2018"], ["Miguel Díaz-Canel", ("depuis 2018", "since 2018")]]},
        "src": [("CIA, dirigeants de Cuba", "https://www.cia.gov/resources/world-leaders/foreign-governments/cuba")],
    },
    "elections": {
        "intro": ("Les derniers scrutins.", "The latest votes."),
        "list": [
            {"k": ("Élections à l'Assemblée, 26 mars 2023", "Assembly elections, 26 March 2023"), "h": ("470 candidats pour 470 sièges", "470 candidates for 470 seats"),
             "p": ("Participation officielle d'environ 76 %, la plus faible depuis la révolution selon les opposants. L'Assemblée réélit ensuite Díaz-Canel.", "Official turnout of about 76%, the lowest since the revolution according to opponents. The Assembly then re-elects Díaz-Canel."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Cuban_parliamentary_election")]},
            {"k": ("Référendum constitutionnel, février 2019", "Constitutional referendum, February 2019"), "h": ("Nouvelle Constitution", "New constitution"),
             "p": ("Elle reconnaît la propriété privée mais maintient le rôle dirigeant du Parti.", "It recognises private property but keeps the Party's leading role."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2019_Cuban_constitutional_referendum")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'énergie", "Energy"), ("Centrales vieillissantes et manque de carburant : coupures quotidiennes et pannes générales.", "Ageing power plants and fuel shortages: daily outages and nationwide blackouts.")),
            (("Les États-Unis", "The United States"), ("Washington exige libération des prisonniers politiques et ouverture politique contre un allègement des sanctions ; des discussions ont eu lieu.", "Washington demands the release of political prisoners and political opening in exchange for easing sanctions; talks have taken place.")),
            (("L'exode", "Emigration"), ("Plus d'un million de Cubains ont quitté l'île depuis 2021.", "More than a million Cubans have left the island since 2021.")),
            (("Le secteur privé", "The private sector"), ("Les petites entreprises privées, autorisées depuis 2021, se multiplient et creusent les inégalités.", "Small private businesses, allowed since 2021, are multiplying and widening inequality.")),
            (("Les libertés", "Freedoms"), ("Des centaines de manifestants du 11 juillet 2021 restent emprisonnés selon les ONG.", "Hundreds of protesters from 11 July 2021 remain imprisoned according to NGOs.")),
        ],
        "src": [("Bloomberg, mars 2026", "https://www.bloomberg.com/news/articles/2026-03-17/cuba-emerges-from-another-blackout-and-tries-to-woo-exile-investors")],
    },
    "history": [
        ("1902", ("Indépendance, sous forte influence américaine.", "Independence, under strong US influence.")),
        ("1959", ("Révolution menée par Fidel Castro.", "Revolution led by Fidel Castro.")),
        ("1961", ("Débarquement manqué de la baie des Cochons.", "The failed Bay of Pigs invasion.")),
        ("1962", ("Crise des missiles ; embargo américain.", "Missile crisis; US embargo.")),
        ("1991", ("Fin de l'URSS ; « période spéciale ».", "End of the USSR; the “Special Period”.")),
        ("2015", ("Rétablissement des relations avec les États-Unis.", "Relations with the United States restored.")),
        ("2021", ("Grandes manifestations du 11 juillet.", "Large protests on 11 July.")),
        ("2026", ("Blocus pétrolier américain, puis frappe des États-Unis sur le port de La Havane le 28 décembre.", "US oil blockade, then a US strike on the port of Havana on 28 December.")),
    ],
    "lexicon": [
        (("Période spéciale", "Special Period"), ("Crise économique des années 1990 après la chute de l'URSS.", "The 1990s economic crisis after the fall of the USSR.")),
        (("MIPYME", "MIPYME"), ("Petites et moyennes entreprises privées.", "Small and medium private businesses.")),
        (("GAESA", "GAESA"), ("Conglomérat des forces armées.", "The armed forces' conglomerate.")),
    ],
    "sources": [
        (("Cubadebate (média officiel)", "Cubadebate (state media)"), "http://www.cubadebate.cu/"),
        (("Havana Times", "Havana Times"), "https://havanatimes.org/"),
        (("Al Jazeera, Cuba", "Al Jazeera, Cuba"), "https://www.aljazeera.com/where/cuba/"),
    ],
}
