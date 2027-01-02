"""Archè · Émirats arabes unis / United Arab Emirates. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, secs
from c_iq import ME

D9 = ("9 décembre 2026", "9 December 2026")

AE = {
    "name": ("Émirats arabes unis", "United Arab Emirates"),
    "date": D9,
    "region": ME,
    "desc": ("La vie politique des Émirats arabes unis en clair : une fédération de sept monarchies, le président Mohammed ben Zayed, l'émir de Dubaï Mohammed ben Rachid, le Conseil national fédéral, les frappes iraniennes de 2026 et les enjeux. Archè, une création Stoicism.",
             "United Arab Emirates politics explained: a federation of seven monarchies, President Mohamed bin Zayed, Dubai's ruler Mohammed bin Rashid, the Federal National Council, the 2026 Iranian strikes and the issues. Archè, a Stoicism creation."),
    "flag": ["#00732f", "#ffffff", "#000000", "#ff0000"],
    "lead": ("Les Émirats arabes unis sont une fédération de sept émirats, chacun gouverné par une famille régnante. Le président, Mohammed ben Zayed, est aussi l'émir d'Abou Dhabi, l'émirat le plus riche en pétrole ; celui de Dubaï, Mohammed ben Rachid, est vice-président et Premier ministre. Il n'y a pas de partis politiques et le Parlement n'est que consultatif. Puissance financière et militaire régionale, membre des BRICS depuis 2024, le pays a été le plus visé par les missiles et drones iraniens au début de la guerre de 2026, avant un cessez-le-feu en avril.",
             "The United Arab Emirates is a federation of seven emirates, each ruled by a royal family. The president, Mohamed bin Zayed, is also ruler of Abu Dhabi, the most oil-rich emirate; Dubai's ruler, Mohammed bin Rashid, is vice-president and prime minister. There are no political parties and parliament is only consultative. A regional financial and military power and a BRICS member since 2024, the country was the main target of Iranian missiles and drones at the start of the 2026 war, before an April ceasefire."),
    "facts": [
        (("Régime", "System"), ("Fédération de monarchies", "Federation of monarchies"), ("Constitution de 1971", "1971 constitution")),
        (("Président", "President"), ("Mohammed ben Zayed Al Nahyane", "Mohamed bin Zayed Al Nahyan"), ("Depuis mai 2022 ; émir d'Abou Dhabi", "Since May 2022; ruler of Abu Dhabi")),
        (("Vice-président et Premier ministre", "Vice-President and Prime Minister"), ("Mohammed ben Rachid Al Maktoum", "Mohammed bin Rashid Al Maktoum"), ("Émir de Dubaï depuis 2006", "Ruler of Dubai since 2006")),
        (("Parlement", "Parliament"), ("Conseil national fédéral (40)", "Federal National Council (40)"), ("Consultatif ; moitié élue par un collège restreint", "Consultative; half chosen by a limited electorate")),
        (("Partis politiques", "Political parties"), ("Aucun", "None"), ("Interdits de fait", "Banned in practice")),
        (("Population", "Population"), ("Environ 11 millions", "About 11 million"), ("Près de 9 habitants sur 10 sont étrangers", "Nearly 9 in 10 residents are foreigners")),
        (("Capitale", "Capital"), ("Abou Dhabi", "Abu Dhabi"), ("Dubaï, centre financier et touristique", "Dubai, financial and tourist hub")),
        (("Dans le monde", "In the world"), ("BRICS, Conseil de coopération du Golfe", "BRICS, Gulf Cooperation Council"), ("Accords d'Abraham avec Israël (2020)", "Abraham Accords with Israel (2020)")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("2027", "2027"), "h": ("Élections au Conseil national fédéral", "Federal National Council election"), "p": ("La moitié des 40 membres est choisie tous les quatre ans par un collège électoral désigné par les émirs ; le dernier scrutin date d'octobre 2023.", "Half of the 40 members are chosen every four years by an electoral college named by the rulers; the last vote was in October 2023.")},
        ],
        "next_src": [("Commission électorale nationale", "https://www.uaenec.ae/en/")],
        "news": [
            {"d": ("2 janvier 2027", "2 January 2027"), "h": ("Un mort à Dubaï", "One killed in Dubai"), "p": ("En riposte aux frappes américaines et israéliennes, l'Iran vise la région. Un ressortissant indien est tué et deux personnes sont blessées à Dubaï par les débris d'une interception ; une autre est blessée à Sweihan, dans l'émirat d'Abou Dhabi.", "In retaliation for US and Israeli strikes, Iran targets the region. An Indian national is killed and two people are injured in Dubai by debris from an interception; another is injured in Sweihan, in the emirate of Abu Dhabi."), "hot": True},
            {"d": ("Depuis avril 2026", "Since April 2026"), "h": ("Cessez-le-feu fragile", "A fragile ceasefire"), "p": ("Les frappes iraniennes sur les Émirats cessent le 8 avril, mais la guerre régionale se poursuit, avec la crise du détroit d'Ormuz et l'offensive des Houthis en mer Rouge.", "Iranian strikes on the Emirates stop on 8 April, but the regional war continues, with the Strait of Hormuz crisis and the Houthi offensive in the Red Sea.")},
            {"d": ("28 février 2026", "28 February 2026"), "h": ("Le pays visé par l'Iran", "The country targeted by Iran"), "p": ("En riposte aux frappes américano-israéliennes, l'Iran vise les bases américaines et les villes du Golfe. Les Émirats ont intercepté plus de 550 missiles balistiques et 2 200 drones ; 12 civils ont été tués. Ils ont ensuite riposté contre l'Iran.", "In retaliation for US-Israeli strikes, Iran targets US bases and Gulf cities. The Emirates intercepted more than 550 ballistic missiles and 2,200 drones; 12 civilians were killed. They then struck back at Iran."), "hot": True},
        ],
        "src": [("Al Jazeera, 2 janvier 2027, pays du Golfe", "https://www.aljazeera.com/news/2027/1/2/alerts-issued-as-iran-attacks-gulf-nations-in-response-to-us-israel-strikes"), ("Wikipédia, les Émirats dans la guerre de 2026", "https://en.wikipedia.org/wiki/Iranian_strikes_on_the_United_Arab_Emirates"), ("Wikipédia, guerre de 2026", "https://en.wikipedia.org/wiki/2026_Iran_war")],
    },
    "regime": {
        "intro": ("Une fédération où le pouvoir reste aux familles régnantes, Abou Dhabi en tête.", "A federation where power remains with the ruling families, led by Abu Dhabi."),
        "cards": [
            {"k": ("Le Conseil suprême", "The Supreme Council"), "h": ("Les sept émirs", "The seven rulers"), "p": ("Plus haute autorité ; il élit le président et le vice-président pour cinq ans. Abou Dhabi et Dubaï y disposent d'un droit de veto.", "The highest authority; it elects the president and vice-president for five years. Abu Dhabi and Dubai have a veto.")},
            {"k": ("Le président", "The president"), "h": ("Toujours l'émir d'Abou Dhabi", "Always the ruler of Abu Dhabi"), "p": ("Par tradition, depuis la fondation en 1971.", "By tradition, since the founding in 1971.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Dirigé par l'émir de Dubaï", "Led by Dubai's ruler"), "p": ("Le Conseil des ministres gère la défense, la diplomatie, l'immigration et la monnaie ; le reste relève des émirats.", "The Council of Ministers handles defence, foreign policy, immigration and currency; the rest belongs to the emirates.")},
            {"k": ("Le Conseil national fédéral", "The Federal National Council"), "h": ("Consultatif", "Consultative"), "p": ("40 membres, dont 20 élus par environ 400 000 électeurs désignés ; la moitié des sièges est réservée aux femmes depuis 2019.", "40 members, 20 of them elected by about 400,000 appointed voters; half the seats have been reserved for women since 2019.")},
        ],
        "callout": ("Les sept émirats sont Abou Dhabi, Dubaï, Charjah, Ajman, Oumm al-Qaïwaïn, Ras el-Khaïmah et Fujaïrah.", "The seven emirates are Abu Dhabi, Dubai, Sharjah, Ajman, Umm al-Quwain, Ras al-Khaimah and Fujairah."),
        "src": [("Constitute Project, Constitution", "https://www.constituteproject.org/constitution/United_Arab_Emirates_2009"), ("Portail officiel des Émirats", "https://u.ae/en/about-the-uae/the-uae-government")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Président de la Fédération", "President"), "name": "Mohammed ben Zayed Al Nahyane", "photo": "Mohammed ben Zayed Al Nahyane", "wp": "Mohamed bin Zayed Al Nahyan", "photo": "Mohammed ben Zayed Al Nahyane",
             "text": ("Ancien chef des armées, homme fort du pays dès les années 2010, il a succédé à son demi-frère Khalifa.", "A former armed forces chief and the country's strongman since the 2010s, he succeeded his half-brother Khalifa."),
             "facts": [(("En fonction depuis", "In office since"), ("14 mai 2022", "14 May 2022"))]},
            {"role": ("Vice-président et Premier ministre", "Vice-President and Prime Minister"), "name": "Mohammed ben Rachid Al Maktoum", "photo": "Mohammed ben Rachid Al Maktoum", "wp": "Mohammed bin Rashid Al Maktoum", "photo": "Mohammed ben Rachid Al Maktoum",
             "text": ("Émir de Dubaï, artisan de l'essor de la ville comme place financière.", "Ruler of Dubai, architect of the city's rise as a financial hub."),
             "facts": [(("En fonction depuis", "In office since"), ("5 janvier 2006", "5 January 2006"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Mansour ben Zayed Al Nahyane", ("Vice-président, vice-Premier ministre", "Vice-President, Deputy Prime Minister"), ""),
            ("Khaled ben Mohammed Al Nahyane", ("Prince héritier d'Abou Dhabi", "Crown Prince of Abu Dhabi"), ""),
            ("Abdallah ben Zayed Al Nahyane", ("Affaires étrangères", "Foreign Affairs"), ""),
            ("Saqr Ghobash", ("Président du Conseil national fédéral", "Speaker of the Federal National Council"), ""),
        ],
        "src": [("Portail officiel, le Cabinet", "https://uaecabinet.ae/en/cabinet-members")],
    },
    "parties": {
        "intro": ("Aucun parti n'est autorisé.", "No party is allowed."),
        "list": [
            (("Al-Islah", "Al-Islah"), "", ("Islamiste, interdit", "Islamist, banned"), ("Proche des Frères musulmans ; des dizaines de membres condamnés lors des procès « UAE 94 » (2013) et « UAE 84 » (2024).", "Close to the Muslim Brotherhood; dozens of members convicted in the \"UAE 94\" (2013) and \"UAE 84\" (2024) trials.")),
        ],
        "src": [("Human Rights Watch, Émirats", "https://www.hrw.org/middle-east/n-africa/united-arab-emirates")],
    },
    "elections": {
        "intro": ("Un vote limité, pour un organe consultatif.", "A limited vote, for a consultative body."),
        "list": [
            {"k": ("Conseil national fédéral, 7 octobre 2023", "Federal National Council, 7 October 2023"), "h": ("20 sièges élus", "20 seats elected"),
             "p": ("Environ 398 000 électeurs désignés, participation d'environ 45 %.", "About 398,000 appointed voters, turnout of about 45%."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_United_Arab_Emirates_parliamentary_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La guerre avec l'Iran", "The war with Iran"), ("Les frappes de 2026 ont touché Abou Dhabi et Dubaï ; la sécurité du Golfe et d'Ormuz conditionne l'économie.", "The 2026 strikes hit Abu Dhabi and Dubai; security in the Gulf and Hormuz underpins the economy.")),
            (("Le Soudan et le Yémen", "Sudan and Yemen"), ("Les Émirats sont accusés par l'ONU et des ONG de soutenir les Forces de soutien rapide au Soudan, ce qu'ils démentent.", "The Emirates are accused by UN experts and NGOs of backing the Rapid Support Forces in Sudan, which they deny.")),
            (("L'après-pétrole", "Life after oil"), ("Diversification vers la finance, le tourisme, la logistique et l'intelligence artificielle.", "Diversification into finance, tourism, logistics and artificial intelligence.")),
            (("Les libertés", "Freedoms"), ("Critique du pouvoir punie de prison ; conditions des travailleurs étrangers.", "Criticism of the rulers punished with prison; conditions of foreign workers.")),
        ],
        "src": [("Human Rights Watch, Émirats", "https://www.hrw.org/middle-east/n-africa/united-arab-emirates"), ("Wikipédia, guerre de 2026", "https://en.wikipedia.org/wiki/2026_Iran_war")],
    },
    "history": [
        ("1820", ("Traités avec la Grande-Bretagne : la « Côte de la Trêve ».", "Treaties with Britain: the \"Trucial Coast\".")),
        ("1958", ("Découverte du pétrole à Abou Dhabi.", "Oil discovered in Abu Dhabi.")),
        ("1971", ("Fondation de la fédération par Zayed ben Sultan Al Nahyane.", "Federation founded by Zayed bin Sultan Al Nahyan.")),
        ("1972", ("Ras el-Khaïmah rejoint la fédération.", "Ras al-Khaimah joins the federation.")),
        ("2006", ("Premières élections au Conseil national fédéral.", "First Federal National Council elections.")),
        ("2020", ("Accords d'Abraham avec Israël.", "Abraham Accords with Israel.")),
        ("2022", ("Mohammed ben Zayed président.", "Mohamed bin Zayed becomes president.")),
        ("2024", ("Entrée dans les BRICS.", "Joins BRICS.")),
        ("2026", ("Frappes iraniennes sur le pays.", "Iranian strikes on the country.")),
    ],
    "lexicon": [
        (("Conseil suprême de la Fédération", "Federal Supreme Council"), ("Assemblée des sept émirs, sommet de l'État.", "The assembly of the seven rulers, the top of the state.")),
        (("Majlis", "Majlis"), ("Assemblée ou audience où les dirigeants reçoivent les citoyens.", "An assembly or audience where rulers receive citizens.")),
        (("Kafala", "Kafala"), ("Système de parrainage qui lie le travailleur étranger à son employeur, assoupli depuis 2021.", "A sponsorship system tying foreign workers to their employer, relaxed since 2021.")),
    ],
    "sources": [
        (("Portail officiel des Émirats", "Official UAE portal"), "https://u.ae/en/"),
        (("Agence de presse WAM", "WAM news agency"), "https://www.wam.ae/en"),
        (("Human Rights Watch, Émirats", "Human Rights Watch, UAE"), "https://www.hrw.org/middle-east/n-africa/united-arab-emirates"),
    ],
}
