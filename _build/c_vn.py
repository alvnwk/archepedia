"""Archè · Vietnam. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, SECTIONS
from c_bn import SEA

D9 = ("9 décembre 2026", "9 December 2026")

VN = {
    "name": ("Vietnam", "Vietnam"),
    "date": D9,
    "region": SEA,
    "desc": ("La vie politique vietnamienne en clair : le Parti communiste, Tô Lâm secrétaire général et président, le Premier ministre Lê Minh Hưng, l'Assemblée nationale élue en mars 2026, les réformes administratives et les enjeux. Archè, une création Nova Civic.",
             "Vietnamese politics explained: the Communist Party, Tô Lâm as general secretary and president, Prime Minister Lê Minh Hưng, the National Assembly elected in March 2026, administrative reforms and the issues. Archè, a Nova Civic creation."),
    "flag": ["#da251d", "#da251d", "#ffcd00", "#da251d", "#da251d"],
    "lead": ("Le Vietnam est un État à parti unique : la Constitution confie au Parti communiste la direction de l'État et de la société. Le pouvoir y est traditionnellement partagé entre quatre « piliers » (secrétaire général, président, Premier ministre, président de l'Assemblée), mais il s'est concentré depuis 2024. Ancien ministre de la Sécurité publique, Tô Lâm a été reconduit à la tête du parti en janvier 2026 puis élu président de l'État en avril, cumulant les deux fonctions. Le pays, l'une des économies les plus dynamiques d'Asie, a fusionné ses provinces et réduit sa fonction publique en 2025.",
             "Vietnam is a single-party state: the constitution gives the Communist Party leadership of the state and society. Power has traditionally been shared among four \"pillars\" (general secretary, president, prime minister, National Assembly chair), but it has become more concentrated since 2024. A former public security minister, Tô Lâm was re-elected party leader in January 2026 and then elected state president in April, holding both posts. The country, one of Asia's fastest-growing economies, merged its provinces and cut its civil service in 2025."),
    "facts": [
        (("Régime", "System"), ("République socialiste à parti unique", "Single-party socialist republic"), ("Constitution de 2013, révisée en 2025", "2013 constitution, amended in 2025")),
        (("Secrétaire général du Parti", "Party General Secretary"), ("Tô Lâm", "Tô Lâm"), ("Depuis août 2024, reconduit en janvier 2026", "Since August 2024, re-elected in January 2026")),
        (("Président de l'État", "State President"), ("Tô Lâm", "Tô Lâm"), ("Depuis le 7 avril 2026", "Since 7 April 2026")),
        (("Premier ministre", "Prime Minister"), ("Lê Minh Hưng", "Lê Minh Hưng"), ("Depuis le 7 avril 2026", "Since 7 April 2026")),
        (("Assemblée nationale", "National Assembly"), ("500 députés", "500 members"), ("Présidée par Trần Thanh Mẫn", "Chaired by Trần Thanh Mẫn")),
        (("Participation en 2026", "2026 turnout"), ("99,7 % (officiel)", "99.7% (official)"), ("Élections du 15 mars", "Election of 15 March")),
        (("Capitale", "Capital"), ("Hanoï", "Hanoi"), ("Environ 101 millions d'habitants", "About 101 million people")),
        (("Dans le monde", "In the world"), ("Membre de l'ASEAN", "ASEAN member"), ("Partenaire BRICS depuis 2025", "BRICS partner since 2025")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("2031", "2031"), "h": ("15e congrès du Parti communiste", "15th Communist Party Congress"), "p": ("Le congrès, tous les cinq ans, désigne le Comité central, le Bureau politique et le secrétaire général.", "The congress, held every five years, chooses the Central Committee, the Politburo and the general secretary.")},
            {"d": ("2031", "2031"), "h": ("Élections à l'Assemblée nationale", "National Assembly election"), "p": ("Les candidats sont présélectionnés par le Front de la patrie, lié au parti.", "Candidates are vetted by the party-linked Fatherland Front.")},
        ],
        "next_src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Vietnamese_legislative_election")],
        "news": [
            {"d": ("7 avril 2026", "7 April 2026"), "h": ("Tô Lâm président, Lê Minh Hưng Premier ministre", "Tô Lâm president, Lê Minh Hưng prime minister"), "p": ("La nouvelle Assemblée élit Tô Lâm à la présidence de l'État et l'ancien gouverneur de la Banque centrale Lê Minh Hưng à la tête du gouvernement, à la place de Phạm Minh Chính.", "The new Assembly elects Tô Lâm as state president and former central bank governor Lê Minh Hưng as head of government, replacing Phạm Minh Chính."), "hot": True},
            {"d": ("15 mars 2026", "15 March 2026"), "h": ("Élections législatives", "General election"), "p": ("482 des 500 élus sont membres du Parti communiste ; 18 sont indépendants, tous agréés par le Front de la patrie.", "482 of the 500 members elected belong to the Communist Party; 18 are independents, all approved by the Fatherland Front.")},
            {"d": ("Janvier 2026", "January 2026"), "h": ("14e congrès du Parti", "14th Party Congress"), "p": ("Tô Lâm est reconduit secrétaire général ; Lê Minh Hưng entre au Bureau politique.", "Tô Lâm is re-elected general secretary; Lê Minh Hưng joins the Politburo.")},
            {"d": ("1er juillet 2025", "1 July 2025"), "h": ("Réforme territoriale", "Territorial reform"), "p": ("Les 63 provinces sont fusionnées en 34 et l'échelon des districts est supprimé, dans le cadre d'une réduction de l'appareil d'État.", "The 63 provinces are merged into 34 and the district level is abolished, as part of a downsizing of the state apparatus.")},
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Vietnamese_legislative_election"), ("Wikipédia, Lê Minh Hưng", "https://en.wikipedia.org/wiki/L%C3%AA_Minh_H%C6%B0ng"),
                ("Wikipédia, Tô Lâm", "https://en.wikipedia.org/wiki/T%C3%B4_L%C3%A2m")],
    },
    "regime": {
        "intro": ("Le parti dirige ; l'État exécute.", "The party leads; the state carries out."),
        "cards": [
            {"k": ("Le Parti communiste", "The Communist Party"), "h": ("Force dirigeante", "The leading force"), "p": ("Son congrès désigne un Comité central d'environ 180 membres, qui élit le Bureau politique et le secrétaire général, le vrai dirigeant du pays.", "Its congress chooses a Central Committee of about 180 members, which elects the Politburo and the general secretary, the country's real leader.")},
            {"k": ("Le président de l'État", "The State President"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu par l'Assemblée, il commande les forces armées. Le cumul avec la direction du parti reste rare : avant Tô Lâm, seul Nguyễn Phú Trọng l'avait pratiqué (2018-2021).", "Elected by the Assembly, he commands the armed forces. Holding it together with the party leadership is rare: before Tô Lâm, only Nguyễn Phú Trọng did so (2018-2021).")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Élu par l'Assemblée, il dirige l'économie et l'administration.", "Elected by the Assembly, he runs the economy and the administration.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("500 députés, 5 ans", "500 members, 5 years"), "p": ("Elle vote les lois et le budget ; ses débats sont devenus plus ouverts, mais elle ne s'oppose pas à la ligne du parti.", "It passes laws and the budget; its debates have become more open, but it does not oppose the party line.")},
            {"k": ("Le Front de la patrie", "The Fatherland Front"), "h": ("Filtre des candidatures", "Vetting candidacies"), "p": ("Organisation de masse liée au parti, elle sélectionne tous les candidats aux élections.", "A party-linked mass organisation that selects all election candidates.")},
        ],
        "callout": ("La campagne anticorruption du « four brûlant », lancée en 2016, a conduit à la démission de deux présidents (2023 et 2024) et de nombreux dirigeants.", "The \"blazing furnace\" anti-corruption campaign, launched in 2016, led to the resignation of two presidents (2023 and 2024) and many senior officials."),
        "src": [("Constitute Project, Constitution de 2013", "https://www.constituteproject.org/constitution/Socialist_Republic_of_Vietnam_2013"), ("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Vietnamese_legislative_election")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Secrétaire général et président", "General Secretary and President"), "name": "Tô Lâm", "photo": "Tô Lâm",
             "text": ("Né en 1957, policier de carrière, ministre de la Sécurité publique de 2016 à 2024, puis brièvement président en 2024 avant de prendre la tête du parti à la mort de Nguyễn Phú Trọng.", "Born in 1957, a career police officer, public security minister from 2016 to 2024, then briefly president in 2024 before taking over the party on the death of Nguyễn Phú Trọng."),
             "facts": [(("Secrétaire général depuis", "General secretary since"), ("3 août 2024", "3 August 2024")), (("Président depuis", "President since"), ("7 avril 2026", "7 April 2026"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Lê Minh Hưng", "photo": "Lê Minh Hưng",
             "text": ("Économiste formé au Japon, ancien gouverneur de la Banque d'État (2016-2020) et chef de la commission de l'organisation du parti.", "A Japan-trained economist, former State Bank governor (2016-2020) and head of the party's organisation commission."),
             "facts": [(("En fonction depuis", "In office since"), ("7 avril 2026", "7 April 2026"))]},
            {"role": ("Président de l'Assemblée nationale", "Chairman of the National Assembly"), "name": "Trần Thanh Mẫn", "photo": "Trần Thanh Mẫn",
             "text": ("Ancien président du Front de la patrie.", "A former chairman of the Fatherland Front."),
             "facts": [(("En fonction depuis", "In office since"), ("20 mai 2024", "20 May 2024"))]},
        ],
        "table": {"h": ("Les secrétaires généraux depuis 1986", "General secretaries since 1986"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Nguyễn Văn Linh", "1986 - 1991"], ["Đỗ Mười", "1991 - 1997"], ["Lê Khả Phiêu", "1997 - 2001"], ["Nông Đức Mạnh", "2001 - 2011"],
                           ["Nguyễn Phú Trọng", "2011 - 2024"], ["Tô Lâm", ("depuis 2024", "since 2024")]]},
        "src": [("Wikipédia, Tô Lâm", "https://en.wikipedia.org/wiki/T%C3%B4_L%C3%A2m"), ("Wikipédia, président de l'Assemblée", "https://en.wikipedia.org/wiki/Chairman_of_the_National_Assembly_of_Vietnam")],
    },
    "parl": {
        "chambers": [
            {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 15 mars 2026", "Elected on 15 March 2026"), "rows": 12, "maj": 251,
             "groups": [["Ind", ("Indépendants agréés", "Approved independents"), 18, "#a7adb8"], ["PCV", ("Parti communiste", "Communist Party"), 482, "#c8102e"]],
             "note": ("Tous les candidats, membres du parti ou non, sont présentés par le Front de la patrie.", "All candidates, party members or not, are put forward by the Fatherland Front."),
             "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Vietnamese_legislative_election")]},
        ],
    },
    "parties": {
        "intro": ("Un seul parti autorisé, encadrant des organisations de masse.", "A single authorised party, overseeing mass organisations."),
        "list": [
            (("Parti communiste du Vietnam", "Communist Party of Vietnam"), "PCV", ("Marxiste-léniniste, parti unique", "Marxist-Leninist, single party"), ("Fondé en 1930 par Hô Chi Minh ; environ 5,6 millions de membres.", "Founded in 1930 by Ho Chi Minh; about 5.6 million members.")),
            (("Front de la patrie du Vietnam", "Vietnam Fatherland Front"), "", ("Organisation de masse", "Mass organisation"), ("Regroupe syndicats, associations de femmes, de jeunes et de vétérans ; sélectionne les candidats.", "Brings together unions and women's, youth and veterans' groups; vets candidates.")),
        ],
        "src": [("Wikipédia, Parti communiste du Vietnam", "https://en.wikipedia.org/wiki/Communist_Party_of_Vietnam")],
    },
    "elections": {
        "intro": ("Des élections sans concurrence partisane, mais avec plus de candidats que de sièges.", "Elections without party competition, but with more candidates than seats."),
        "list": [
            {"k": ("Assemblée nationale, 15 mars 2026", "National Assembly, 15 March 2026"), "h": ("482 élus communistes", "482 Communist members"),
             "p": ("Participation officielle de 99,7 %. Le vote se fait dans des circonscriptions de plusieurs sièges ; les électeurs barrent les noms qu'ils rejettent.", "Official turnout of 99.7%. Voting takes place in multi-seat constituencies; voters cross out the names they reject."),
             "stack": [(("Parti communiste", "Communist Party"), 482, "#c8102e"), (("Indépendants", "Independents"), 18, "#a7adb8")],
             "aria": ("Sièges à l'Assemblée nationale", "Seats in the National Assembly"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2026_Vietnamese_legislative_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La croissance", "Growth"), ("Objectif de plus de 8 % par an ; le pays est un grand atelier d'électronique, de textile et de chaussures, exposé aux droits de douane américains.", "A target of more than 8% a year; the country is a major hub for electronics, textiles and footwear, exposed to US tariffs.")),
            (("La réforme de l'État", "State reform"), ("Fusion de ministères et de provinces, suppression de dizaines de milliers de postes depuis 2025.", "Mergers of ministries and provinces, tens of thousands of posts cut since 2025.")),
            (("La mer de Chine méridionale", "The South China Sea"), ("Le Vietnam revendique les Paracels et les Spratleys, disputées avec la Chine.", "Vietnam claims the Paracels and Spratlys, disputed with China.")),
            (("Les libertés", "Freedoms"), ("Militants et blogueurs condamnés pour « propagande contre l'État », selon les ONG.", "Activists and bloggers convicted of \"propaganda against the state\", according to NGOs.")),
            (("Le climat", "Climate"), ("Le delta du Mékong est menacé par la montée des eaux et la salinisation.", "The Mekong delta is threatened by rising seas and salinisation.")),
        ],
        "src": [("Human Rights Watch, Vietnam", "https://www.hrw.org/asia/vietnam"), ("Banque mondiale, Vietnam", "https://www.worldbank.org/en/country/vietnam/overview")],
    },
    "history": [
        ("1945", ("Hô Chi Minh proclame l'indépendance.", "Ho Chi Minh declares independence.")),
        ("1954", ("Défaite française à Diên Biên Phu ; partition du pays.", "French defeat at Dien Bien Phu; the country is partitioned.")),
        ("1975", ("Chute de Saïgon ; fin de la guerre du Vietnam.", "Fall of Saigon; end of the Vietnam War.")),
        ("1976", ("Réunification : République socialiste du Vietnam.", "Reunification: Socialist Republic of Vietnam.")),
        ("1979", ("Guerre frontalière avec la Chine.", "Border war with China.")),
        ("1986", ("Đổi Mới : ouverture économique.", "Đổi Mới: economic opening.")),
        ("1995", ("Relations avec les États-Unis ; entrée dans l'ASEAN.", "Relations with the United States; joins ASEAN.")),
        ("2007", ("Entrée dans l'OMC.", "Joins the WTO.")),
        ("2024", ("Mort de Nguyễn Phú Trọng ; Tô Lâm à la tête du parti.", "Nguyễn Phú Trọng dies; Tô Lâm leads the party.")),
        ("2026", ("Tô Lâm cumule parti et présidence.", "Tô Lâm holds both party and presidency.")),
    ],
    "lexicon": [
        (("Bureau politique", "Politburo"), ("Instance suprême du parti, une quinzaine de membres.", "The party's highest body, about fifteen members.")),
        (("Quatre piliers", "Four pillars"), ("Les quatre plus hautes fonctions, traditionnellement confiées à quatre personnes différentes.", "The four highest offices, traditionally held by four different people.")),
        (("Đổi Mới", "Đổi Mới"), ("« Renouveau » : réformes de marché lancées en 1986.", "\"Renovation\": market reforms launched in 1986.")),
        (("Four brûlant", "Blazing furnace"), ("Nom de la campagne anticorruption menée depuis 2016.", "The name of the anti-corruption campaign since 2016.")),
    ],
    "sources": [
        (("Portail du gouvernement", "Government portal"), "https://en.chinhphu.vn/"),
        (("Assemblée nationale", "National Assembly"), "https://quochoi.vn/"),
        (("Wikipédia, élections de 2026", "Wikipedia, 2026 election"), "https://en.wikipedia.org/wiki/2026_Vietnamese_legislative_election"),
    ],
}
