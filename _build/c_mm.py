"""Archè · Birmanie / Myanmar. Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs
from c_bn import SEA

D16 = ("16 décembre 2026", "16 December 2026")

MM = {
    "name": ("Birmanie", "Myanmar"),
    "date": D16,
    "region": SEA,
    "desc": ("La vie politique birmane en clair : le président Min Aung Hlaing, l'armée au pouvoir depuis le coup d'État de 2021, les élections contestées de 2025-2026, Aung San Suu Kyi détenue, la guerre civile et les enjeux. Archè, une création Stoicism.",
             "Myanmar politics explained: President Min Aung Hlaing, the army in power since the 2021 coup, the disputed 2025-2026 elections, Aung San Suu Kyi in detention, the civil war and the issues. Archè, a Stoicism creation."),
    "flag": ["#fecb00", "#34b233", "#ea2839"],
    "lead": ("La Birmanie (Myanmar) est dirigée par l'armée depuis le coup d'État du 1er février 2021, qui a renversé le gouvernement élu d'Aung San Suu Kyi et déclenché une guerre civile. La junte a organisé des élections en trois phases entre le 28 décembre 2025 et le 25 janvier 2026, après avoir dissous les principaux partis d'opposition ; le parti proche de l'armée, l'USDP, les a largement remportées. Le chef de la junte, Min Aung Hlaing, a quitté le commandement de l'armée et a été élu président par le Parlement en avril 2026. L'opposition, réunie autour du gouvernement d'unité nationale, rejette ce scrutin, que l'ASEAN ne reconnaît pas.",
             "Myanmar has been ruled by the army since the coup of 1 February 2021, which overthrew Aung San Suu Kyi's elected government and triggered a civil war. The junta held elections in three phases between 28 December 2025 and 25 January 2026, after dissolving the main opposition parties; the army-backed USDP won them by a wide margin. Junta leader Min Aung Hlaing stepped down as army chief and was elected president by parliament in April 2026. The opposition, gathered around the National Unity Government, rejects the vote, which ASEAN does not recognise."),
    "facts": [
        (("Régime", "System"), ("Pouvoir dominé par l'armée", "Army-dominated rule"), ("Constitution de 2008, qui réserve un quart des sièges aux militaires", "2008 constitution, which reserves a quarter of seats for the military")),
        (("Président", "President"), ("Min Aung Hlaing", "Min Aung Hlaing"), ("Depuis le 10 avril 2026 ; auteur du coup d'État de 2021", "Since 10 April 2026; led the 2021 coup")),
        (("Vice-présidents", "Vice-presidents"), ("Nyo Saw et Nan Ni Ni Aye", "Nyo Saw and Nan Ni Ni Aye"), ("Depuis avril 2026", "Since April 2026")),
        (("Parlement", "Parliament"), ("Assemblée de l'Union, deux chambres", "Assembly of the Union, two chambers"), ("USDP majoritaire depuis 2026", "USDP majority since 2026")),
        (("Opposition", "Opposition"), ("Gouvernement d'unité nationale", "National Unity Government"), ("Formé en 2021 par des élus déchus, en exil ou dans la clandestinité", "Formed in 2021 by ousted lawmakers, in exile or underground")),
        (("Capitale", "Capital"), ("Naypyidaw", "Naypyidaw"), ("Plus grande ville : Rangoun ; environ 55 millions d'habitants", "Largest city: Yangon; about 55 million people")),
        (("Dans le monde", "In the world"), ("ASEAN depuis 1997", "ASEAN since 1997"), ("Ses dirigeants sont tenus à l'écart des sommets depuis 2021", "Its leaders have been kept out of summits since 2021")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Février 2027", "February 2027"), "h": ("Conférence de paix annoncée", "Announced peace conference"), "p": ("Le pouvoir prévoit une conférence avec des groupes armés ; les combats se poursuivent dans une grande partie du pays.", "The authorities plan a conference with armed groups; fighting continues across much of the country.")},
            {"d": ("Vers 2030-2031", "Around 2030-2031"), "h": ("Prochaines élections générales", "Next general election"), "p": ("La Constitution de 2008 prévoit une législature de cinq ans.", "The 2008 constitution provides for a five-year parliamentary term.")},
        ],
        "next_src": [("Constitute Project, Constitution de 2008", "https://www.constituteproject.org/constitution/Myanmar_2008")],
        "news": [
            {"d": ("23-27 décembre 2026", "23-27 December 2026"), "h": ("Trêve de Noël et visite en Chine", "Christmas truce and visit to China"), "p": ("L'armée annonce une pause de 36 heures, mais des frappes aériennes sont signalées. Min Aung Hlaing se rend en Chine du 27 au 29 décembre.", "The army announces a 36-hour pause, but air strikes are reported. Min Aung Hlaing visits China from 27 to 29 December."), "hot": True},
            {"d": ("Septembre 2026", "September 2026"), "h": ("Contacts avec Washington", "Contacts with Washington"), "p": ("Un haut responsable du département d'État américain rencontre Min Aung Hlaing, toujours visé par des sanctions des États-Unis.", "A senior US State Department official meets Min Aung Hlaing, who is still under US sanctions.")},
            {"d": ("30 avril 2026", "30 April 2026"), "h": ("Aung San Suu Kyi assignée à résidence", "Aung San Suu Kyi under house arrest"), "p": ("Selon les médias d'État, l'ancienne dirigeante, condamnée à 27 ans de prison, est transférée en résidence surveillée. Aucune visite indépendante n'a été autorisée.", "According to state media, the former leader, sentenced to 27 years in prison, is moved to house arrest. No independent visit has been allowed.")},
            {"d": ("10 avril 2026", "10 April 2026"), "h": ("Min Aung Hlaing président", "Min Aung Hlaing becomes president"), "p": ("Élu le 3 avril par le Parlement avec 429 voix sur 584, il prend ses fonctions ; il avait cédé le commandement de l'armée à Ye Win Oo le 30 mars.", "Elected by parliament on 3 April with 429 of 584 votes, he takes office; he had handed command of the army to Ye Win Oo on 30 March."), "hot": True},
            {"d": ("16 mars 2026", "16 March 2026"), "h": ("Le Parlement se réunit", "Parliament convenes"), "p": ("Première session depuis le coup d'État ; Khin Yi, président de l'USDP, est élu à la tête de la chambre basse.", "The first session since the coup; Khin Yi, chairman of the USDP, is elected speaker of the lower house.")},
            {"d": ("28 décembre 2025 au 25 janvier 2026", "28 December 2025 to 25 January 2026"), "h": ("Des élections sans l'opposition", "Elections without the opposition"), "p": ("Vote en trois phases, impossible dans une partie du pays en guerre ; la Ligue nationale pour la démocratie d'Aung San Suu Kyi avait été dissoute en 2023.", "Voting in three phases, impossible in parts of the war-torn country; Aung San Suu Kyi's National League for Democracy had been dissolved in 2023.")},
        ],
        "src": [("Al Jazeera, 23 décembre 2026", "https://www.aljazeera.com/news/2026/12/23/myanmar-to-pause-offensives-over-christmas-as-air-strikes-continue"), ("Reuters / US News, 25 décembre 2026", "https://www.usnews.com/news/world/articles/2026-12-25/myanmars-military-backed-leader-to-visit-china-ahead-of-peace-conference"), ("Courthouse News (AP)", "https://www.courthousenews.com/myanmars-parliament-elects-ruling-general-as-president-keeping-the-army-in-charge/"), ("Al Jazeera, 16 mars 2026", "https://www.aljazeera.com/news/2026/3/16/myanmar-parliament-dominated-by-pro-military-party-convenes-after-5-years"),
                ("East Asia Forum, novembre 2026", "https://eastasiaforum.org/2026/11/12/myanmars-regime-and-resistance-compete-for-legitimacy/"), ("Crisis Group", "https://www.crisisgroup.org/brf/asia-pacific/myanmar-china/b188-myanmars-new-administration-military-consolidation-not-transition")],
    },
    "regime": {
        "intro": ("Une Constitution rédigée par l'armée en 2008, remise en vigueur après les élections de 2025-2026.", "A constitution drafted by the army in 2008, brought back into force after the 2025-2026 elections."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu par le Parlement parmi trois candidats à la vice-présidence, dont un désigné par les députés militaires.", "Elected by parliament from three vice-presidential nominees, one of them chosen by the military members.")},
            {"k": ("L'armée", "The army"), "h": ("Un pouvoir autonome", "An autonomous power"), "p": ("Le commandant en chef nomme un quart des parlementaires et les ministres de la Défense, de l'Intérieur et des Frontières.", "The commander-in-chief appoints a quarter of the members of parliament and the ministers of defence, home affairs and border affairs.")},
            {"k": ("L'Assemblée de l'Union", "The Assembly of the Union"), "h": ("Deux chambres", "Two chambers"), "p": ("Une chambre des représentants et une chambre des nationalités ; aucune révision de la Constitution n'est possible sans l'accord des militaires.", "A House of Representatives and a House of Nationalities; no constitutional amendment is possible without the military's consent.")},
        ],
        "callout": ("Le gouvernement d'unité nationale, formé par des élus renversés en 2021, se présente comme le gouvernement légitime et soutient des milices de résistance, les Forces de défense du peuple.", "The National Unity Government, formed by lawmakers ousted in 2021, presents itself as the legitimate government and backs resistance militias, the People's Defence Forces."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Myanmar_2008"), ("The Star, ASEAN", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/01/30/asean-does-not-recognise-myanmar039s-elections-which-the-military-backed-party-claims-to-have-won-says-the-philippines"), ("Wikipédia, président de la Birmanie", "https://en.wikipedia.org/wiki/President_of_Myanmar")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 16 décembre 2026.", "The main offices on 16 December 2026."),
        "people": [
            {"role": ("Président", "President"), "name": "Min Aung Hlaing", "photo": "Min Aung Hlaing",
             "text": ("Commandant en chef de l'armée de 2011 à 2026, il a mené le coup d'État de 2021 et dirigé la junte avant d'être élu président par le nouveau Parlement.", "Army commander-in-chief from 2011 to 2026, he led the 2021 coup and headed the junta before being elected president by the new parliament."),
             "facts": [(("En fonction depuis", "In office since"), ("10 avril 2026", "10 April 2026"))]},
            {"role": ("Premier vice-président", "First Vice-President"), "name": "Nyo Saw", "photo": "Nyo Saw",
             "text": ("Ancien général, Premier ministre du gouvernement nommé par la junte en 2025, désigné par les députés militaires.", "A former general and prime minister of the junta-appointed government in 2025, nominated by the military members of parliament."),
             "facts": [(("En fonction depuis", "In office since"), ("10 avril 2026", "10 April 2026"))]},
            {"role": ("Ancienne dirigeante, détenue", "Former leader, detained"), "name": "Aung San Suu Kyi", "photo": "Aung San Suu Kyi",
             "text": ("Prix Nobel de la paix 1991, conseillère d'État de 2016 à 2021, arrêtée lors du coup d'État et condamnée à 27 ans de prison, peine qu'elle conteste.", "1991 Nobel Peace Prize laureate, State Counsellor from 2016 to 2021, arrested in the coup and sentenced to 27 years in prison, a sentence she contests."),
             "facts": [(("Détenue depuis", "Detained since"), ("1er février 2021", "1 February 2021"))]},
        ],
        "src": [("Wikipédia, Min Aung Hlaing", "https://en.wikipedia.org/wiki/Min_Aung_Hlaing"), ("Wikipédia, Nyo Saw", "https://en.wikipedia.org/wiki/Nyo_Saw")],
    },
    "parties": {
        "intro": ("Les partis autorisés à siéger, et la principale force d'opposition, dissoute.", "The parties allowed to sit, and the main opposition force, dissolved."),
        "list": [
            (("Parti de l'union, de la solidarité et du développement", "Union Solidarity and Development Party"), "USDP", ("Proche de l'armée", "Army-backed"), ("Créé par la junte précédente, majoritaire depuis 2026.", "Created by the previous junta, in the majority since 2026.")),
            (("Parti démocratique des nationalités shan", "Shan Nationalities Democratic Party"), "SNDP", ("Ethnique", "Ethnic"), ("Parti de l'État shan.", "A party from Shan State.")),
            (("Parti de l'unité nationale", "National Unity Party"), "NUP", ("Proche de l'armée", "Army-aligned"), ("Héritier de l'ancien parti unique socialiste.", "Heir to the former socialist single party.")),
            (("Ligue nationale pour la démocratie", "National League for Democracy"), "LND", ("Opposition, dissoute", "Opposition, dissolved"), ("Parti d'Aung San Suu Kyi, vainqueur des élections de 2015 et 2020, dissous en 2023.", "Aung San Suu Kyi's party, winner of the 2015 and 2020 elections, dissolved in 2023.")),
        ],
        "src": [("BNI", "https://www.bnionline.net/en/news/military-aligned-usdp-declared-winner-2025-2026-elections-myanmars-military-junta")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Législatives, décembre 2025 à janvier 2026", "Parliamentary, December 2025 to January 2026"), "h": ("L'USDP l'emporte", "The USDP wins"),
             "p": ("Chambre basse : 263 sièges élus, dont 231 pour l'USDP ; 110 autres sièges sont réservés à l'armée. Scrutin non reconnu par l'ASEAN et rejeté par l'opposition.", "Lower house: 263 elected seats, 231 of them for the USDP; another 110 seats are reserved for the army. A vote not recognised by ASEAN and rejected by the opposition."),
             "bars": [("USDP", 231), ("SNDP", 7), ("PNO", 5), ("MUP", 5), ("Autres", 15)],
             "aria": ("Sièges élus à la chambre basse en 2026", "Elected seats in the lower house in 2026"),
             "src": [("DVB", "https://english.dvb.no/military-proxy-usdp-to-form-next-government-in-myanmar/")]},
            {"k": ("Législatives, 8 novembre 2020", "Parliamentary, 8 November 2020"), "h": ("Victoire de la LND, annulée par l'armée", "NLD victory, annulled by the army"),
             "p": ("La LND remporte une large majorité ; l'armée dénonce des fraudes et prend le pouvoir le jour de l'ouverture du nouveau Parlement.", "The NLD wins a large majority; the army alleges fraud and seizes power on the day the new parliament was due to open."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2020_Myanmar_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des représentants (Pyithu Hluttaw)', 'House of Representatives (Pyithu Hluttaw)'), 'meta': ('Élue entre décembre 2025 et janvier 2026', 'Elected between December 2025 and January 2026'), 'rows': 11, 'groups': [['USDP', ("Parti de la solidarité et du développement de l'Union", 'Union Solidarity and Development Party'), 231, '#2e7d32'], ['Autres', ('Autres partis et indépendant', 'Other parties and an independent'), 32, '#f2c14e'], ['Armée', ("Militaires nommés par l'armée", 'Military appointees'), 110, '#5d6b3a'], ['Vac.', ('Sièges non pourvus', 'Unfilled seats'), 67, '#d5d0c6']], 'note': ("Le quart des sièges revient à des militaires nommés. Le vote n'a pas pu avoir lieu dans les circonscriptions touchées par la guerre. La chambre haute (Amyotha Hluttaw) n'est pas représentée ici.", 'A quarter of the seats go to military appointees. Voting could not take place in constituencies affected by the war. The upper house (Amyotha Hluttaw) is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Pyithu_Hluttaw')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La guerre civile", "The civil war"), ("L'armée affronte les groupes armés ethniques et les milices de la résistance ; elle a regagné du terrain depuis 2025 après l'offensive rebelle de 2023.", "The army is fighting ethnic armed groups and resistance militias; it has regained ground since 2025 after the 2023 rebel offensive.")),
            (("La légitimité", "Legitimacy"), ("Le pouvoir issu des élections de 2025-2026 n'est reconnu ni par l'opposition ni par l'ASEAN.", "The government that emerged from the 2025-2026 elections is recognised neither by the opposition nor by ASEAN.")),
            (("La crise humanitaire", "The humanitarian crisis"), ("Plus de trois millions de déplacés selon l'ONU ; le séisme de mars 2025 a aggravé la situation.", "More than three million people displaced according to the UN; the March 2025 earthquake made things worse.")),
            (("Les Rohingyas", "The Rohingya"), ("Minorité musulmane persécutée ; près d'un million de réfugiés vivent au Bangladesh.", "A persecuted Muslim minority; nearly a million refugees live in Bangladesh.")),
            (("La Chine", "China"), ("Premier partenaire du pouvoir, elle pèse sur les groupes armés de la frontière.", "The government's main partner, it exerts pressure on armed groups along the border.")),
        ],
        "src": [("East Asia Forum", "https://eastasiaforum.org/2026/11/12/myanmars-regime-and-resistance-compete-for-legitimacy/"), ("The Star (Reuters)", "https://www.thestar.com.my/aseanplus/aseanplus-news/2025/12/16/humanwave-attacks-and-drones-how-myanmar039s-junta-is-fighting-back")],
    },
    "history": [
        ("1948", ("Indépendance vis-à-vis du Royaume-Uni.", "Independence from the United Kingdom.")),
        ("1962", ("Coup d'État du général Ne Win ; près de 50 ans de régime militaire.", "General Ne Win's coup; nearly 50 years of military rule.")),
        ("1990", ("La LND gagne les élections ; l'armée refuse de céder le pouvoir.", "The NLD wins the election; the army refuses to hand over power.")),
        ("2008", ("Constitution rédigée par l'armée.", "Constitution drafted by the army.")),
        ("2015", ("Victoire de la LND ; Aung San Suu Kyi dirige le gouvernement.", "NLD victory; Aung San Suu Kyi leads the government.")),
        ("2017", ("Répression contre les Rohingyas, exode vers le Bangladesh.", "Crackdown on the Rohingya, exodus to Bangladesh.")),
        ("2021", ("Coup d'État du 1er février et début de la guerre civile.", "Coup of 1 February and start of the civil war.")),
        ("2026", ("Min Aung Hlaing élu président par le nouveau Parlement.", "Min Aung Hlaing elected president by the new parliament.")),
    ],
    "lexicon": [
        (("Tatmadaw", "Tatmadaw"), ("Nom birman des forces armées.", "The Burmese name for the armed forces.")),
        (("Hluttaw", "Hluttaw"), ("Assemblée ; le Parlement est l'Assemblée de l'Union (Pyidaungsu Hluttaw).", "Assembly; parliament is the Assembly of the Union (Pyidaungsu Hluttaw).")),
        (("Gouvernement d'unité nationale", "National Unity Government"), ("Gouvernement parallèle de l'opposition, formé en 2021.", "The opposition's parallel government, formed in 2021.")),
        (("Birmanie ou Myanmar", "Burma or Myanmar"), ("La junte a adopté le nom de Myanmar en 1989 ; les deux noms sont en usage.", "The junta adopted the name Myanmar in 1989; both names are in use.")),
    ],
    "sources": [
        (("Constitution de 2008 (Constitute Project)", "2008 Constitution (Constitute Project)"), "https://www.constituteproject.org/constitution/Myanmar_2008"),
        (("Crisis Group, Birmanie", "Crisis Group, Myanmar"), "https://www.crisisgroup.org/asia/south-east-asia/myanmar"),
        (("The Irrawaddy", "The Irrawaddy"), "https://www.irrawaddy.com/"),
    ],
}
