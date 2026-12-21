"""Archè · dix organisations internationales et régionales. Vérifié le 21 décembre 2026 (Wikipédia et sites officiels)."""
from common import ISSUES_I
from c_g7 import S
from c_un import ORG
from c_regorgs_common import REG

D21 = ("21 décembre 2026", "21 December 2026")
W = lambda t, slug: (t, "https://en.wikipedia.org/wiki/" + slug)
SEC = S(None, ("Les membres", "Members"), ("Sommets", "Summits"))
SEC2 = S(None, ("Les membres", "Members"))


def P(role, name, photo, text, since=None):
    return {"role": role, "name": name, "photo": photo, "text": text, "facts": [(("Depuis", "Since"), since)] if since else []}


def M(name, orient, desc):
    return (name, "", orient, desc)


BRICS = {
    "name": ("BRICS", "BRICS"), "date": D21, "region": ORG, "own_titles": True,
    "desc": ("Les BRICS en clair : le groupe du Brésil, de la Russie, de l'Inde, de la Chine et de l'Afrique du Sud, élargi depuis 2024, la présidence indienne de 2026 et le sommet de New Delhi. Archè, une création Nova Civic.",
             "BRICS explained: the group of Brazil, Russia, India, China and South Africa, enlarged since 2024, India's 2026 chairship and the New Delhi summit. Archè, a Nova Civic creation."),
    "flag": ["#1f4e8c", "#d4a017", "#2e7d32"],
    "lead": ("Né d'un acronyme d'économiste en 2001, le groupe réunit depuis 2009 de grandes économies émergentes. Il s'est élargi en 2024 et 2025 à l'Égypte, l'Éthiopie, l'Iran, les Émirats arabes unis et l'Indonésie. Ce n'est pas une organisation avec un traité ou un secrétariat : les dirigeants se réunissent chaque année et décident par consensus. L'Inde l'a présidé en 2026 ; la Chine prendra le relais en 2027.",
             "Born of an economist's acronym in 2001, the group has brought together large emerging economies since 2009. It expanded in 2024 and 2025 to Egypt, Ethiopia, Iran, the United Arab Emirates and Indonesia. It is not an organisation with a treaty or a secretariat: leaders meet every year and decide by consensus. India chaired it in 2026; China takes over in 2027."),
    "facts": [
        (("Nature", "Nature"), ("Forum intergouvernemental", "Intergovernmental forum"), ("Sans traité ni secrétariat", "No treaty or secretariat")),
        (("Membres", "Members"), ("10 pays", "10 countries"), ("Statut de l'Arabie saoudite ambigu", "Saudi Arabia's status ambiguous")),
        (("Pays partenaires", "Partner countries"), ("10", "10"), ("Dont la Biélorussie, Cuba et le Vietnam", "Including Belarus, Cuba and Vietnam")),
        (("Présidence 2026", "2026 chairship"), ("Inde", "India"), ("Chine en 2027", "China in 2027")),
        (("Dernier sommet", "Latest summit"), ("New Delhi", "New Delhi"), ("12 et 13 septembre 2026", "12–13 September 2026")),
        (("Banque", "Bank"), ("Nouvelle banque de développement", "New Development Bank"), ("Créée en 2014, siège à Shanghai", "Created in 2014, based in Shanghai")),
        (("Décisions", "Decisions"), ("Par consensus", "By consensus"), ("Déclaration commune à chaque sommet", "Joint declaration at each summit")),
    ],
    "sections": SEC,
    "agenda": {
        "next": [{"d": ("2027", "2027"), "h": ("19e sommet, en Chine", "19th summit, in China"), "p": ("La déclaration de New Delhi soutient la présidence chinoise de 2027.", "The New Delhi Declaration supports China's 2027 chairship.")}],
        "next_src": [W("Wikipédia, 18e sommet", "18th_BRICS_summit")],
        "news": [
            {"d": ("12-13 septembre 2026", "12–13 September 2026"), "h": ("Sommet de New Delhi", "New Delhi summit"), "p": ("La déclaration condamne l'attentat de Pahalgam de 2025 et s'oppose aux sanctions non autorisées par le Conseil de sécurité ; contrairement à 2024 et 2025, elle ne mentionne pas la guerre en Ukraine. Xi Jinping fait sa première visite en Inde depuis sept ans.", "The declaration condemns the 2025 Pahalgam attack and opposes sanctions not authorised by the Security Council; unlike in 2024 and 2025, it does not mention the war in Ukraine. Xi Jinping makes his first visit to India in seven years."), "hot": True},
            {"d": ("Mai 2026", "May 2026"), "h": ("Pas de position commune sur l'Iran", "No common position on Iran"), "p": ("La réunion des ministres des Affaires étrangères s'achève sans texte commun sur la guerre déclenchée par les frappes américaines et israéliennes contre l'Iran.", "The foreign ministers' meeting ends without a common text on the war triggered by US and Israeli strikes on Iran.")},
        ],
        "src": [W("Wikipédia, 18e sommet des BRICS", "18th_BRICS_summit"), W("Wikipédia, BRICS", "BRICS")],
    },
    "regime": {
        "intro": ("Un club de chefs d'État, sans institution permanente.", "A club of heads of state, without permanent institutions."),
        "cards": [
            {"k": ("Le sommet", "The summit"), "h": ("Une fois par an", "Once a year"), "p": ("Les dirigeants adoptent une déclaration commune, par consensus.", "Leaders adopt a joint declaration, by consensus.")},
            {"k": ("La présidence", "The chairship"), "h": ("Un an", "One year"), "p": ("Le pays qui préside accueille le sommet et fixe le thème de l'année.", "The chairing country hosts the summit and sets the year's theme.")},
            {"k": ("La Nouvelle banque de développement", "The New Development Bank"), "h": ("Shanghai", "Shanghai"), "p": ("Elle finance des infrastructures dans les pays membres et au-delà.", "It funds infrastructure in member countries and beyond.")},
            {"k": ("Les partenaires", "Partners"), "h": ("Un statut créé en 2024", "A status created in 2024"), "p": ("Ils participent à certaines réunions sans être membres.", "They take part in some meetings without being members.")},
        ],
        "callout": ("Les BRICS n'ont ni traité fondateur, ni budget commun, ni secrétariat : leurs décisions engagent politiquement, pas juridiquement.", "BRICS has no founding treaty, common budget or secretariat: its decisions are politically, not legally, binding."),
        "src": [W("Wikipédia, BRICS", "BRICS")],
    },
    "gov": {
        "intro": ("La présidence au 21 décembre 2026.", "The chairship on 21 December 2026."),
        "people": [P(("Président des BRICS en 2026", "BRICS chair in 2026"), "Narendra Modi", "Narendra Modi", ("Premier ministre de l'Inde. Thème de l'année : « Bâtir pour la résilience, l'innovation, la coopération et la durabilité ».", "Prime Minister of India. Theme of the year: \"Building for Resilience, Innovation, Cooperation and Sustainability\"."), ("1er janvier 2026", "1 January 2026"))],
        "src": [W("Wikipédia, 18e sommet", "18th_BRICS_summit")],
    },
    "parties": {
        "intro": ("Membres et partenaires selon les sources officielles de 2026.", "Members and partners according to official 2026 sources."),
        "list": [
            M(("Fondateurs", "Founders"), ("2009-2010", "2009–2010"), ("Brésil, Russie, Inde, Chine, puis Afrique du Sud en 2010.", "Brazil, Russia, India, China, then South Africa in 2010.")),
            M(("Élargissement de 2024", "2024 enlargement"), ("4 pays", "4 countries"), ("Égypte, Éthiopie, Iran, Émirats arabes unis.", "Egypt, Ethiopia, Iran, United Arab Emirates.")),
            M(("Indonésie", "Indonesia"), ("Membre depuis le 6 janvier 2025", "Member since 6 January 2025"), ("Premier pays d'Asie du Sud-Est membre.", "The first Southeast Asian member.")),
            M(("Arabie saoudite", "Saudi Arabia"), ("Statut ambigu", "Ambiguous status"), ("Listée comme membre par l'Inde et le site officiel, mais Riyad n'a pas confirmé son adhésion ; elle n'a pas siégé comme membre à New Delhi.", "Listed as a member by India and the official site, but Riyadh has not confirmed accession; it did not sit as a full member in New Delhi.")),
            M(("Pays partenaires", "Partner countries"), ("10", "10"), ("Biélorussie, Bolivie, Cuba, Kazakhstan, Malaisie, Nigeria, Thaïlande, Ouganda, Ouzbékistan, Vietnam.", "Belarus, Bolivia, Cuba, Kazakhstan, Malaysia, Nigeria, Thailand, Uganda, Uzbekistan, Vietnam.")),
        ],
        "src": [W("Wikipédia, 18e sommet", "18th_BRICS_summit")],
    },
    "elections": {"intro": ("Les derniers sommets.", "Recent summits."), "list": [
        {"k": ("16e sommet, Kazan (Russie), octobre 2024", "16th summit, Kazan (Russia), October 2024"), "h": ("Premier sommet à dix", "First summit with ten"), "p": ("Création du statut de pays partenaire.", "Partner-country status created."), "src": [W("Wikipédia", "16th_BRICS_summit")]},
        {"k": ("17e sommet, Rio de Janeiro, juillet 2025", "17th summit, Rio de Janeiro, July 2025"), "h": ("Présidence brésilienne", "Brazilian chairship"), "p": ("Premier sommet avec l'Indonésie.", "First summit with Indonesia."), "src": [W("Wikipédia", "17th_BRICS_summit")]},
        {"k": ("18e sommet, New Delhi, septembre 2026", "18th summit, New Delhi, September 2026"), "h": ("Présidence indienne", "Indian chairship"), "p": ("Déclaration de New Delhi ; la Chine présidera en 2027.", "New Delhi Declaration; China will chair in 2027."), "src": [W("Wikipédia", "18th_BRICS_summit")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Un groupe divisé", "A divided group"), ("La guerre en Iran et les rivalités entre l'Inde et la Chine compliquent les positions communes.", "The war in Iran and India–China rivalry complicate common positions.")),
        (("Commercer sans le dollar", "Trading without the dollar"), ("Les membres développent les paiements en monnaies nationales ; aucune monnaie commune n'est prévue.", "Members are developing payments in national currencies; no common currency is planned.")),
        (("S'élargir encore ?", "Expand further?"), ("En mai 2026, la Russie a dit que le groupe ne se presserait pas d'accueillir de nouveaux membres.", "In May 2026, Russia said the group would not rush to admit new members.")),
    ], "src": [W("Wikipédia, BRICS", "BRICS")]},
    "history": [("2001", ("L'économiste Jim O'Neill invente l'acronyme « BRIC ».", "Economist Jim O'Neill coins the acronym \"BRIC\".")), ("2009", ("Premier sommet, à Iekaterinbourg.", "First summit, in Yekaterinburg.")),
                ("2010", ("L'Afrique du Sud rejoint le groupe.", "South Africa joins.")), ("2014", ("Création de la Nouvelle banque de développement.", "New Development Bank created.")),
                ("2024", ("Entrée de l'Égypte, de l'Éthiopie, de l'Iran et des Émirats.", "Egypt, Ethiopia, Iran and the UAE join.")), ("2025", ("Entrée de l'Indonésie.", "Indonesia joins."))],
    "lexicon": [(("Pays partenaire", "Partner country"), ("Pays associé à certaines réunions, sans être membre.", "A country associated with some meetings, without being a member.")),
                (("NBD", "NDB"), ("Nouvelle banque de développement.", "New Development Bank."))],
    "sources": [(("Wikipédia, BRICS", "Wikipedia, BRICS"), "https://en.wikipedia.org/wiki/BRICS"), (("Wikipédia, 18e sommet", "Wikipedia, 18th summit"), "https://en.wikipedia.org/wiki/18th_BRICS_summit"),
                (("Nouvelle banque de développement", "New Development Bank"), "https://www.ndb.int/")],
}

OIF = {
    "name": ("Francophonie (OIF)", "Francophonie (OIF)"), "date": D21, "region": ORG, "own_titles": True,
    "desc": ("L'Organisation internationale de la Francophonie en clair : 93 États et gouvernements, la secrétaire générale Louise Mushikiwabo, le sommet de Phnom Penh de 2026 et le départ du Mali, du Niger et du Burkina Faso. Archè, une création Nova Civic.",
             "The International Organisation of La Francophonie explained: 93 states and governments, Secretary-General Louise Mushikiwabo, the 2026 Phnom Penh summit and the departure of Mali, Niger and Burkina Faso. Archè, a Nova Civic creation."),
    "flag": ["#0055a4", "#f6c900", "#e30613"],
    "lead": ("Née à Niamey en 1970 sous le nom d'Agence de coopération culturelle et technique, l'OIF rassemble des États et des gouvernements qui ont le français en partage, à des degrés très divers. Elle agit pour la langue française, l'éducation, la démocratie et la coopération. En novembre 2026, au sommet de Phnom Penh, l'élection de la secrétaire générale a été reportée d'un an ; Louise Mushikiwabo reste en fonctions d'ici là.",
             "Founded in Niamey in 1970 as the Agency for Cultural and Technical Cooperation, the OIF brings together states and governments that share French, to very different degrees. It works for the French language, education, democracy and cooperation. In November 2026, at the Phnom Penh summit, the election of the Secretary-General was postponed by a year; Louise Mushikiwabo stays in office until then."),
    "facts": [
        (("Membres", "Members"), ("93 États et gouvernements", "93 states and governments"), ("56 membres, 5 associés, 32 observateurs", "56 members, 5 associates, 32 observers")),
        (("Siège", "Headquarters"), ("Paris", "Paris"), ("France", "France")),
        (("Secrétaire générale", "Secretary-General"), ("Louise Mushikiwabo", "Louise Mushikiwabo"), ("Depuis janvier 2019", "Since January 2019")),
        (("Dernier sommet", "Latest summit"), ("Phnom Penh", "Phnom Penh"), ("Novembre 2026", "November 2026")),
        (("Prochain sommet", "Next summit"), ("Ottawa", "Ottawa"), ("2028", "2028")),
        (("Départs", "Departures"), ("Mali, Niger, Burkina Faso", "Mali, Niger, Burkina Faso"), ("Annoncés en mars 2025", "Announced in March 2025")),
    ],
    "sections": SEC,
    "agenda": {
        "next": [{"d": ("Fin 2027", "Late 2027"), "h": ("Élection du secrétaire général", "Election of the Secretary-General"), "p": ("Reportée d'un an au sommet de Phnom Penh, après l'opposition de la RD Congo à un troisième mandat de Louise Mushikiwabo.", "Postponed by a year at the Phnom Penh summit, after the DR Congo opposed a third term for Louise Mushikiwabo."), "hot": True},
                 {"d": ("2028", "2028"), "h": ("21e sommet, à Ottawa", "21st summit, in Ottawa"), "p": ("Confirmé à Phnom Penh.", "Confirmed in Phnom Penh.")}],
        "next_src": [W("Wikipédia, OIF", "Organisation_internationale_de_la_Francophonie")],
        "news": [{"d": ("16 novembre 2026", "16 November 2026"), "h": ("Sommet de Phnom Penh", "Phnom Penh summit"), "p": ("L'élection du secrétaire général est reportée d'un an. Saint-Christophe-et-Niévès et la province canadienne du Manitoba deviennent observateurs.", "The election of the Secretary-General is postponed by a year. Saint Kitts and Nevis and the Canadian province of Manitoba become observers."), "hot": True}],
        "src": [W("Wikipédia, OIF", "Organisation_internationale_de_la_Francophonie"), W("Wikipédia, Louise Mushikiwabo", "Louise_Mushikiwabo")],
    },
    "regime": {
        "intro": ("Une organisation intergouvernementale dirigée par ses sommets.", "An intergovernmental organisation led by its summits."),
        "cards": [
            {"k": ("Le Sommet", "The Summit"), "h": ("Tous les deux ans", "Every two years"), "p": ("Les chefs d'État et de gouvernement fixent les priorités et élisent le secrétaire général.", "Heads of state and government set priorities and elect the Secretary-General.")},
            {"k": ("Le secrétaire général", "The Secretary-General"), "h": ("Quatre ans", "Four years"), "p": ("Il dirige l'organisation et la représente.", "They lead the organisation and represent it.")},
            {"k": ("La Conférence ministérielle", "The Ministerial Conference"), "h": ("Les ministres", "Ministers"), "p": ("Elle prépare les sommets et adopte le budget.", "It prepares the summits and adopts the budget.")},
            {"k": ("L'Assemblée parlementaire", "The Parliamentary Assembly"), "h": ("APF", "APF"), "p": ("Elle réunit des parlementaires des pays membres ; son rôle est consultatif.", "It brings together MPs from member countries; its role is advisory.")},
        ],
        "callout": ("Un pays peut être suspendu en cas de coup d'État : c'est ce qui a conduit au départ du Mali, du Niger et du Burkina Faso.", "A country can be suspended after a coup: this led to the departure of Mali, Niger and Burkina Faso."),
        "src": [("Francophonie, site officiel", "https://www.francophonie.org/"), W("Wikipédia, OIF", "Organisation_internationale_de_la_Francophonie")],
    },
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."),
            "people": [P(("Secrétaire générale de la Francophonie", "Secretary-General of La Francophonie"), "Louise Mushikiwabo", "Louise Mushikiwabo", ("Ancienne ministre rwandaise des Affaires étrangères, élue en 2018 et réélue en 2022. Elle reste en fonctions jusqu'à l'élection reportée.", "Former Rwandan foreign minister, elected in 2018 and re-elected in 2022. She stays in office until the postponed election."), ("janvier 2019", "January 2019"))],
            "src": [W("Wikipédia, Louise Mushikiwabo", "Louise_Mushikiwabo")]},
    "parties": {"intro": ("Trois statuts.", "Three statuses."), "list": [
        M(("Membres de plein droit", "Full members"), ("56", "56"), ("Ils votent et participent à toutes les instances.", "They vote and take part in all bodies.")),
        M(("Membres associés", "Associate members"), ("5", "5"), ("Ils participent aux sommets sans droit de vote.", "They attend summits without voting rights.")),
        M(("Observateurs", "Observers"), ("32", "32"), ("Dont, depuis 2026, Saint-Christophe-et-Niévès et le Manitoba.", "Including, since 2026, Saint Kitts and Nevis and Manitoba.")),
    ], "src": [W("Wikipédia, OIF", "Organisation_internationale_de_la_Francophonie")]},
    "elections": {"intro": ("Les derniers sommets.", "Recent summits."), "list": [
        {"k": ("19e sommet, Villers-Cotterêts et Paris, octobre 2024", "19th summit, Villers-Cotterêts and Paris, October 2024"), "h": ("Sommet en France", "Summit in France"), "p": ("Organisé à la Cité internationale de la langue française.", "Held at the International City of the French Language."), "src": [W("Wikipédia", "Organisation_internationale_de_la_Francophonie")]},
        {"k": ("20e sommet, Phnom Penh, novembre 2026", "20th summit, Phnom Penh, November 2026"), "h": ("Élection reportée", "Election postponed"), "p": ("Louise Mushikiwabo reste en fonctions pour un an.", "Louise Mushikiwabo stays in office for a year."), "src": [W("Wikipédia", "Louise_Mushikiwabo")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("La succession", "Succession"), ("La RD Congo s'oppose à un troisième mandat d'une Rwandaise, sur fond de conflit dans l'est du Congo.", "The DR Congo opposes a third term for a Rwandan, against the background of the conflict in eastern Congo.")),
        (("Le Sahel", "The Sahel"), ("Le départ du Mali, du Niger et du Burkina Faso a réduit la présence de l'organisation en Afrique de l'Ouest.", "The departure of Mali, Niger and Burkina Faso has reduced the organisation's presence in West Africa.")),
    ], "src": [W("Wikipédia, Louise Mushikiwabo", "Louise_Mushikiwabo")]},
    "history": [("1970", ("Création de l'Agence de coopération culturelle et technique à Niamey.", "Agency for Cultural and Technical Cooperation founded in Niamey.")), ("1986", ("Premier sommet, à Versailles.", "First summit, in Versailles.")),
                ("1997", ("Sommet de Hanoï : création du poste de secrétaire général.", "Hanoi summit: post of Secretary-General created.")), ("2005", ("Adoption du nom d'Organisation internationale de la Francophonie.", "Name International Organisation of La Francophonie adopted.")),
                ("2025", ("Départ annoncé du Mali, du Niger et du Burkina Faso.", "Mali, Niger and Burkina Faso announce their departure."))],
    "lexicon": [(("OIF", "OIF"), ("Organisation internationale de la Francophonie.", "International Organisation of La Francophonie.")), (("APF", "APF"), ("Assemblée parlementaire de la Francophonie.", "Parliamentary Assembly of La Francophonie."))],
    "sources": [(("Francophonie, site officiel", "La Francophonie, official site"), "https://www.francophonie.org/"), (("Wikipédia, OIF", "Wikipedia, OIF"), "https://en.wikipedia.org/wiki/Organisation_internationale_de_la_Francophonie")],
}

COMMONWEALTH = {
    "name": ("Commonwealth", "Commonwealth"), "date": D21, "region": ORG, "own_titles": True,
    "desc": ("Le Commonwealth en clair : 56 pays, le roi Charles III à sa tête, la secrétaire générale Shirley Botchwey et le sommet d'Antigua-et-Barbuda de novembre 2026. Archè, une création Nova Civic.",
             "The Commonwealth explained: 56 countries, King Charles III as its head, Secretary-General Shirley Botchwey and the Antigua and Barbuda summit of November 2026. Archè, a Nova Civic creation."),
    "flag": ["#1f3c88", "#d4a017", "#ffffff"],
    "lead": ("Héritier de l'Empire britannique, le Commonwealth est une association volontaire de 56 pays, en majorité d'anciennes colonies britanniques, mais pas seulement : le Mozambique, le Rwanda, le Gabon et le Togo l'ont rejoint. Le roi Charles III en est le chef symbolique ; la plupart des membres sont des républiques. Son sommet s'est tenu en novembre 2026 à Antigua-et-Barbuda, dont le Premier ministre préside désormais l'organisation.",
             "Heir to the British Empire, the Commonwealth is a voluntary association of 56 countries, mostly former British colonies but not only: Mozambique, Rwanda, Gabon and Togo have joined. King Charles III is its symbolic head; most members are republics. Its summit was held in November 2026 in Antigua and Barbuda, whose Prime Minister now chairs the organisation."),
    "facts": [
        (("Membres", "Members"), ("56 pays", "56 countries"), ("Environ 2,5 milliards d'habitants", "About 2.5 billion people")),
        (("Chef", "Head"), ("Charles III", "Charles III"), ("Fonction symbolique", "A symbolic role")),
        (("Secrétaire générale", "Secretary-General"), ("Shirley Ayorkor Botchwey", "Shirley Ayorkor Botchwey"), ("Depuis le 1er avril 2025", "Since 1 April 2025")),
        (("Président en exercice", "Chair-in-Office"), ("Gaston Browne", "Gaston Browne"), ("Premier ministre d'Antigua-et-Barbuda", "Prime Minister of Antigua and Barbuda")),
        (("Siège", "Headquarters"), ("Marlborough House, Londres", "Marlborough House, London"), ("Royaume-Uni", "United Kingdom")),
        (("Fondation", "Founded"), ("Déclaration de Londres", "London Declaration"), ("28 avril 1949", "28 April 1949")),
    ],
    "sections": SEC,
    "agenda": {
        "next": [{"d": ("2028", "2028"), "h": ("Prochain sommet (CHOGM)", "Next summit (CHOGM)"), "p": ("Le pays hôte n'a pas été désigné : Maurice s'oppose à la candidature des Maldives, en raison du différend sur les Chagos.", "The host has not been chosen: Mauritius opposes the Maldives' bid, because of the Chagos dispute.")}],
        "next_src": [W("Wikipédia, CHOGM 2026", "2026_Commonwealth_Heads_of_Government_Meeting")],
        "news": [{"d": ("3-4 novembre 2026", "3–4 November 2026"), "h": ("Sommet de Saint John's", "St John's summit"), "p": ("Thème : accélérer les partenariats et l'investissement. La secrétaire générale appelle à développer le commerce entre membres pour moins dépendre des États-Unis, face aux droits de douane américains.", "Theme: accelerating partnerships and investment. The Secretary-General calls for more trade between members to depend less on the United States, amid US tariffs."), "hot": True}],
        "src": [W("Wikipédia, CHOGM 2026", "2026_Commonwealth_Heads_of_Government_Meeting")],
    },
    "regime": {
        "intro": ("Une association volontaire, sans pouvoir contraignant.", "A voluntary association, without binding powers."),
        "cards": [
            {"k": ("Le chef du Commonwealth", "The Head of the Commonwealth"), "h": ("Charles III", "Charles III"), "p": ("Un rôle symbolique, non héréditaire en droit : les dirigeants l'ont choisi en 2018.", "A symbolic role, not hereditary in law: leaders chose him in 2018.")},
            {"k": ("Le sommet (CHOGM)", "The summit (CHOGM)"), "h": ("Tous les deux ans", "Every two years"), "p": ("Les chefs de gouvernement s'y réunissent ; le pays hôte en prend la présidence.", "Heads of government meet there; the host country takes the chair.")},
            {"k": ("Le Secrétariat", "The Secretariat"), "h": ("Londres", "London"), "p": ("Dirigé par le secrétaire général, élu par les dirigeants.", "Led by the Secretary-General, elected by the leaders.")},
            {"k": ("Le groupe d'action ministériel", "The Ministerial Action Group"), "h": ("CMAG", "CMAG"), "p": ("Il peut suspendre un membre qui viole les valeurs de la Charte de 2013.", "It can suspend a member that breaches the values of the 2013 Charter.")},
        ],
        "callout": ("Être membre du Commonwealth ne signifie pas avoir le roi pour chef d'État : seuls 15 pays, les royaumes du Commonwealth, sont dans ce cas.", "Being a Commonwealth member does not mean having the King as head of state: only 15 countries, the Commonwealth realms, do."),
        "src": [("Commonwealth, site officiel", "https://thecommonwealth.org/"), W("Wikipédia, Commonwealth", "Commonwealth_of_Nations")],
    },
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire générale du Commonwealth", "Commonwealth Secretary-General"), "Shirley Ayorkor Botchwey", "Shirley Ayorkor Botchwey", ("Ancienne ministre ghanéenne des Affaires étrangères, choisie au sommet de 2024.", "Former Ghanaian foreign minister, chosen at the 2024 summit."), ("1er avril 2025", "1 April 2025")),
        P(("Président en exercice", "Chair-in-Office"), "Gaston Browne", "Gaston Browne", ("Premier ministre d'Antigua-et-Barbuda, pays hôte du sommet de 2026.", "Prime Minister of Antigua and Barbuda, host of the 2026 summit."), ("1er novembre 2026", "1 November 2026")),
        P(("Chef du Commonwealth", "Head of the Commonwealth"), "Charles III", "Charles III", ("Roi du Royaume-Uni et de 14 autres royaumes.", "King of the United Kingdom and 14 other realms."), ("8 septembre 2022", "8 September 2022")),
    ], "src": [W("Wikipédia, Commonwealth", "Commonwealth_of_Nations"), W("Wikipédia, président en exercice", "Commonwealth_Chair-in-Office")]},
    "parties": {"intro": ("56 membres sur tous les continents.", "56 members on every continent."), "list": [
        M(("Afrique", "Africa"), ("21", "21"), ("Dont l'Afrique du Sud, le Nigeria, le Kenya, le Rwanda, le Gabon et le Togo.", "Including South Africa, Nigeria, Kenya, Rwanda, Gabon and Togo.")),
        M(("Asie", "Asia"), ("8", "8"), ("Dont l'Inde, le Pakistan, le Bangladesh, la Malaisie et le Sri Lanka.", "Including India, Pakistan, Bangladesh, Malaysia and Sri Lanka.")),
        M(("Amériques et Caraïbes", "Americas and Caribbean"), ("13", "13"), ("Dont le Canada, la Jamaïque et la Guyana.", "Including Canada, Jamaica and Guyana.")),
        M(("Europe", "Europe"), ("3", "3"), ("Royaume-Uni, Chypre et Malte.", "United Kingdom, Cyprus and Malta.")),
        M(("Pacifique", "Pacific"), ("11", "11"), ("Dont l'Australie, la Nouvelle-Zélande et la Papouasie-Nouvelle-Guinée.", "Including Australia, New Zealand and Papua New Guinea.")),
    ], "src": [("Commonwealth, pays membres", "https://thecommonwealth.org/our-member-countries")]},
    "elections": {"intro": ("Les derniers sommets.", "Recent summits."), "list": [
        {"k": ("Apia (Samoa), octobre 2024", "Apia (Samoa), October 2024"), "h": ("Premier sommet dans le Pacifique", "First summit in the Pacific"), "p": ("Choix de Shirley Botchwey comme secrétaire générale.", "Shirley Botchwey chosen as Secretary-General."), "src": [W("Wikipédia", "2024_Commonwealth_Heads_of_Government_Meeting")]},
        {"k": ("Saint John's (Antigua-et-Barbuda), novembre 2026", "St John's (Antigua and Barbuda), November 2026"), "h": ("Commerce et climat", "Trade and climate"), "p": ("Commerce, résilience climatique et justice réparatrice au programme.", "Trade, climate resilience and reparatory justice on the agenda."), "src": [W("Wikipédia", "2026_Commonwealth_Heads_of_Government_Meeting")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Les réparations", "Reparations"), ("Des pays des Caraïbes et d'Afrique demandent que l'esclavage et la colonisation fassent l'objet de réparations.", "Caribbean and African countries are calling for reparations for slavery and colonialism.")),
        (("Les Chagos", "The Chagos"), ("Le différend entre Maurice et les Maldives bloque le choix du prochain pays hôte.", "The dispute between Mauritius and the Maldives is blocking the choice of the next host.")),
    ], "src": [W("Wikipédia, CHOGM 2026", "2026_Commonwealth_Heads_of_Government_Meeting")]},
    "history": [("1926", ("Déclaration Balfour : les dominions sont égaux au Royaume-Uni.", "Balfour Declaration: the dominions are equal to the UK.")), ("1949", ("Déclaration de Londres : les républiques peuvent rester membres.", "London Declaration: republics can remain members.")),
                ("1995", ("Entrée du Mozambique, premier membre sans lien colonial britannique.", "Mozambique joins, the first member with no British colonial link.")), ("2013", ("Adoption de la Charte du Commonwealth.", "Commonwealth Charter adopted.")),
                ("2022", ("Entrée du Gabon et du Togo.", "Gabon and Togo join."))],
    "lexicon": [(("CHOGM", "CHOGM"), ("Réunion des chefs de gouvernement du Commonwealth.", "Commonwealth Heads of Government Meeting.")), (("Royaume du Commonwealth", "Commonwealth realm"), ("Pays dont le roi Charles III est le chef d'État.", "A country whose head of state is King Charles III."))],
    "sources": [(("Commonwealth, site officiel", "Commonwealth, official site"), "https://thecommonwealth.org/"), (("Wikipédia, Commonwealth", "Wikipedia, Commonwealth"), "https://en.wikipedia.org/wiki/Commonwealth_of_Nations")],
}

SCO = {
    "name": ("Organisation de coopération de Shanghai", "Shanghai Cooperation Organisation"), "date": D21, "region": ORG, "own_titles": True,
    "desc": ("L'Organisation de coopération de Shanghai en clair : dix membres dont la Chine, la Russie et l'Inde, le sommet de Bichkek de 2026 et la présidence pakistanaise. Archè, une création Nova Civic.",
             "The Shanghai Cooperation Organisation explained: ten members including China, Russia and India, the 2026 Bishkek summit and Pakistan's chairship. Archè, a Nova Civic creation."),
    "flag": ["#1f5fa8", "#ffffff", "#7fb3e0"],
    "lead": ("Fondée en 2001 par la Chine, la Russie et quatre pays d'Asie centrale, l'OCS traite de sécurité, de lutte contre le terrorisme et d'économie. Elle s'est élargie à l'Inde et au Pakistan en 2017, à l'Iran en 2023 et à la Biélorussie en 2024. Au sommet de Bichkek, qui marquait ses 25 ans, le Kirghizistan a passé la présidence au Pakistan, qui accueillera le sommet de 2027.",
             "Founded in 2001 by China, Russia and four Central Asian countries, the SCO deals with security, counter-terrorism and the economy. It expanded to India and Pakistan in 2017, Iran in 2023 and Belarus in 2024. At the Bishkek summit, which marked its 25th anniversary, Kyrgyzstan passed the chair to Pakistan, which will host the 2027 summit."),
    "facts": [
        (("Membres", "Members"), ("10 pays", "10 countries"), ("Dont la Chine, la Russie et l'Inde", "Including China, Russia and India")),
        (("Secrétaire général", "Secretary-General"), ("Nurlan Yermekbayev", "Nurlan Yermekbayev"), ("Depuis janvier 2025", "Since January 2025")),
        (("Présidence", "Chairship"), ("Pakistan", "Pakistan"), ("Depuis septembre 2026", "Since September 2026")),
        (("Siège", "Headquarters"), ("Pékin", "Beijing"), ("Structure antiterroriste à Tachkent", "Counter-terrorism structure in Tashkent")),
        (("Fondation", "Founded"), ("15 juin 2001", "15 June 2001"), ("À Shanghai", "In Shanghai")),
    ],
    "sections": SEC,
    "agenda": {
        "next": [{"d": ("2027", "2027"), "h": ("Sommet d'Islamabad", "Islamabad summit"), "p": ("Sous présidence pakistanaise.", "Under Pakistan's chairship.")}],
        "next_src": [W("Wikipédia, sommet de Bichkek", "2026_Bishkek_SCO_summit")],
        "news": [{"d": ("31 août - 1er septembre 2026", "31 August – 1 September 2026"), "h": ("Sommet de Bichkek", "Bishkek summit"), "p": ("Les dix membres adoptent la déclaration de Bichkek, qui s'oppose aux sanctions unilatérales contraires aux règles de l'ONU et de l'OMC. Xi Jinping signe avec le Kirghizistan un traité de bon voisinage.", "The ten members adopt the Bishkek Declaration, which opposes unilateral sanctions contrary to UN and WTO rules. Xi Jinping signs a good-neighbourliness treaty with Kyrgyzstan."), "hot": True}],
        "src": [W("Wikipédia, sommet de Bichkek", "2026_Bishkek_SCO_summit")],
    },
    "regime": {
        "intro": ("Une organisation intergouvernementale qui décide par consensus.", "An intergovernmental organisation that decides by consensus."),
        "cards": [
            {"k": ("Le Conseil des chefs d'État", "The Council of Heads of State"), "h": ("Une fois par an", "Once a year"), "p": ("L'instance suprême ; le pays hôte préside pendant un an.", "The supreme body; the host country chairs for a year.")},
            {"k": ("Le Secrétariat", "The Secretariat"), "h": ("Pékin", "Beijing"), "p": ("Dirigé par un secrétaire général nommé pour trois ans.", "Led by a Secretary-General appointed for three years.")},
            {"k": ("La structure antiterroriste (RATS)", "The counter-terrorism structure (RATS)"), "h": ("Tachkent", "Tashkent"), "p": ("Elle coordonne la lutte contre le « terrorisme, le séparatisme et l'extrémisme ».", "It coordinates the fight against \"terrorism, separatism and extremism\".")},
        ],
        "callout": ("L'OCS n'est pas une alliance militaire : elle ne prévoit pas de défense mutuelle.", "The SCO is not a military alliance: it provides for no mutual defence."),
        "src": [("OCS, site officiel", "https://eng.sectsco.org/"), W("Wikipédia, OCS", "Shanghai_Cooperation_Organisation")],
    },
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire général de l'OCS", "SCO Secretary-General"), "Nurlan Yermekbayev", "Nurlan Yermekbayev", ("Ancien ministre kazakh de la Défense.", "Former Kazakh defence minister."), ("janvier 2025", "January 2025")),
        P(("Président en exercice (Pakistan)", "Chair (Pakistan)"), "Shehbaz Sharif", "Shehbaz Sharif", ("Premier ministre du Pakistan, qui préside l'organisation jusqu'au sommet de 2027.", "Prime Minister of Pakistan, which chairs the organisation until the 2027 summit."), ("septembre 2026", "September 2026")),
    ], "src": [W("Wikipédia, OCS", "Shanghai_Cooperation_Organisation"), W("Wikipédia, sommet de Bichkek", "2026_Bishkek_SCO_summit")]},
    "parties": {"intro": ("Les dix membres.", "The ten members."), "list": [
        M(("Fondateurs, 2001", "Founders, 2001"), ("6", "6"), ("Chine, Russie, Kazakhstan, Kirghizistan, Tadjikistan, Ouzbékistan.", "China, Russia, Kazakhstan, Kyrgyzstan, Tajikistan, Uzbekistan.")),
        M(("Inde et Pakistan", "India and Pakistan"), ("2017", "2017"), ("Deux rivaux entrés ensemble.", "Two rivals who joined together.")),
        M(("Iran", "Iran"), ("2023", "2023"), ("", "")),
        M(("Biélorussie", "Belarus"), ("2024", "2024"), ("", "")),
        M(("Observateurs et partenaires", "Observers and partners"), ("Plus d'une dizaine", "More than a dozen"), ("Dont la Turquie, l'Égypte et l'Arabie saoudite comme partenaires de dialogue.", "Including Turkey, Egypt and Saudi Arabia as dialogue partners.")),
    ], "src": [W("Wikipédia, OCS", "Shanghai_Cooperation_Organisation")]},
    "elections": {"intro": ("Les derniers sommets.", "Recent summits."), "list": [
        {"k": ("Tianjin (Chine), 2025", "Tianjin (China), 2025"), "h": ("Présidence chinoise", "Chinese chairship"), "p": ("Le Kirghizistan prend la présidence.", "Kyrgyzstan takes the chair."), "src": [W("Wikipédia", "2025_Tianjin_SCO_summit")]},
        {"k": ("Bichkek (Kirghizistan), 2026", "Bishkek (Kyrgyzstan), 2026"), "h": ("25 ans de l'OCS", "The SCO turns 25"), "p": ("Le Pakistan prend la présidence.", "Pakistan takes the chair."), "src": [W("Wikipédia", "2026_Bishkek_SCO_summit")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Inde et Pakistan", "India and Pakistan"), ("La présidence pakistanaise pose la question de la participation indienne au sommet d'Islamabad.", "Pakistan's chairship raises the question of India's attendance at the Islamabad summit.")),
        (("Le poids de la Chine", "China's weight"), ("Pékin finance et accueille l'essentiel des institutions.", "Beijing funds and hosts most of the institutions.")),
    ], "src": [W("Wikipédia, OCS", "Shanghai_Cooperation_Organisation")]},
    "history": [("1996", ("Création du « groupe de Shanghai » sur les frontières.", "\"Shanghai Five\" created on border issues.")), ("2001", ("Fondation de l'OCS avec l'Ouzbékistan.", "SCO founded with Uzbekistan.")),
                ("2017", ("Entrée de l'Inde et du Pakistan.", "India and Pakistan join.")), ("2023", ("Entrée de l'Iran.", "Iran joins.")), ("2024", ("Entrée de la Biélorussie.", "Belarus joins."))],
    "lexicon": [(("RATS", "RATS"), ("Structure régionale antiterroriste de l'OCS, à Tachkent.", "The SCO's Regional Anti-Terrorist Structure, in Tashkent."))],
    "sources": [(("OCS, site officiel", "SCO, official site"), "https://eng.sectsco.org/"), (("Wikipédia, OCS", "Wikipedia, SCO"), "https://en.wikipedia.org/wiki/Shanghai_Cooperation_Organisation")],
}

OPEC = {
    "name": ("OPEP", "OPEC"), "date": D21, "region": ORG, "own_titles": True,
    "desc": ("L'OPEP en clair : onze pays producteurs de pétrole, l'OPEP+, le départ des Émirats arabes unis en 2026 et les effets de la guerre en Iran. Archè, une création Nova Civic.",
             "OPEC explained: eleven oil-producing countries, OPEC+, the United Arab Emirates' departure in 2026 and the effects of the war in Iran. Archè, a Nova Civic creation."),
    "flag": ["#1d5d9b", "#ffffff", "#0b3d6e"],
    "lead": ("Créée à Bagdad en 1960, l'Organisation des pays exportateurs de pétrole coordonne la production de ses membres pour peser sur les prix. Depuis 2016, elle s'allie à d'autres producteurs, dont la Russie, au sein de l'OPEP+. En 2026, la guerre en Iran et la crise du détroit d'Ormuz l'ont bouleversée : les Émirats arabes unis l'ont quittée le 1er mai.",
             "Founded in Baghdad in 1960, the Organization of the Petroleum Exporting Countries coordinates its members' output to influence prices. Since 2016, it has partnered with other producers, including Russia, in OPEC+. In 2026, the war in Iran and the Strait of Hormuz crisis shook it: the United Arab Emirates left on 1 May."),
    "facts": [
        (("Membres", "Members"), ("11 pays", "11 countries"), ("4 au Moyen-Orient, 6 en Afrique, 1 en Amérique du Sud", "4 in the Middle East, 6 in Africa, 1 in South America")),
        (("Secrétaire général", "Secretary General"), ("Haitham al-Ghais", "Haitham al-Ghais"), ("Mandat prolongé jusqu'en 2028", "Term extended to 2028")),
        (("Siège", "Headquarters"), ("Vienne", "Vienna"), ("Autriche", "Austria")),
        (("Fondation", "Founded"), ("14 septembre 1960", "14 September 1960"), ("À Bagdad", "In Baghdad")),
        (("Dernier départ", "Latest departure"), ("Émirats arabes unis", "United Arab Emirates"), ("1er mai 2026", "1 May 2026")),
    ],
    "sections": SEC,
    "agenda": {"next": [], "next_src": [],
        "news": [
            {"d": ("Novembre 2026", "November 2026"), "h": ("Pressions américaines", "US pressure"), "p": ("Selon Reuters, les États-Unis ont poussé l'Irak et le Venezuela à envisager de quitter l'OPEP pour produire davantage.", "According to Reuters, the United States pushed Iraq and Venezuela to consider leaving OPEC to produce more.")},
            {"d": ("1er mai 2026", "1 May 2026"), "h": ("Les Émirats quittent l'OPEP et l'OPEP+", "The UAE leaves OPEC and OPEC+"), "p": ("Troisième producteur du groupe, le pays part après avoir été la cible d'attaques iraniennes pendant la guerre.", "The group's third-largest producer leaves after being targeted by Iranian attacks during the war."), "hot": True},
            {"d": ("Mars 2026", "March 2026"), "h": ("Hausse de production", "Output increase"), "p": ("Après les frappes contre l'Iran, l'OPEP relève sa production d'environ 200 000 barils par jour.", "After the strikes on Iran, OPEC raises output by about 200,000 barrels a day.")},
        ],
        "src": [W("Wikipédia, OPEP", "OPEC")]},
    "regime": {
        "intro": ("Une organisation de producteurs qui fixe des quotas.", "A producers' organisation that sets quotas."),
        "cards": [
            {"k": ("La Conférence", "The Conference"), "h": ("Les ministres du pétrole", "Oil ministers"), "p": ("L'instance suprême ; elle décide à l'unanimité, en général deux fois par an.", "The supreme body; it decides unanimously, usually twice a year.")},
            {"k": ("Le Secrétariat", "The Secretariat"), "h": ("Vienne", "Vienna"), "p": ("Dirigé par le secrétaire général.", "Led by the Secretary General.")},
            {"k": ("L'OPEP+", "OPEC+"), "h": ("Depuis 2016", "Since 2016"), "p": ("L'OPEP et d'autres producteurs, dont la Russie, coordonnent leurs quotas.", "OPEC and other producers, including Russia, coordinate their quotas.")},
        ],
        "callout": ("Les quotas reposent sur la bonne volonté des membres : l'OPEP n'a aucun moyen de sanction.", "Quotas rely on members' goodwill: OPEC has no way to impose sanctions."),
        "src": [("OPEP, site officiel", "https://www.opec.org/"), W("Wikipédia, OPEP", "OPEC")],
    },
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire général de l'OPEP", "OPEC Secretary General"), "Haitham al-Ghais", "Haitham al-Ghais", ("Koweïtien, ancien cadre de la Kuwait Petroleum Corporation ; son mandat a été prolongé en 2025 jusqu'en 2028.", "Kuwaiti, a former Kuwait Petroleum Corporation executive; his term was extended in 2025 until 2028."), ("août 2022", "August 2022")),
    ], "src": [W("Wikipédia, Haitham al-Ghais", "Haitham_al-Ghais")]},
    "parties": {"intro": ("Les onze membres en mai 2026.", "The eleven members as of May 2026."), "list": [
        M(("Moyen-Orient", "Middle East"), ("4", "4"), ("Arabie saoudite, Irak, Iran, Koweït.", "Saudi Arabia, Iraq, Iran, Kuwait.")),
        M(("Afrique", "Africa"), ("6", "6"), ("Algérie, Congo, Gabon, Guinée équatoriale, Libye, Nigeria.", "Algeria, Congo, Gabon, Equatorial Guinea, Libya, Nigeria.")),
        M(("Amérique du Sud", "South America"), ("1", "1"), ("Venezuela.", "Venezuela.")),
        M(("Anciens membres", "Former members"), ("5", "5"), ("Angola, Équateur, Indonésie, Qatar, Émirats arabes unis.", "Angola, Ecuador, Indonesia, Qatar, United Arab Emirates.")),
    ], "src": [W("Wikipédia, OPEP", "OPEC")]},
    "elections": {"intro": ("Les décisions marquantes.", "Key decisions."), "list": [
        {"k": ("Décembre 2016", "December 2016"), "h": ("Naissance de l'OPEP+", "OPEC+ is born"), "p": ("Déclaration de coopération avec la Russie et d'autres producteurs.", "Declaration of Cooperation with Russia and other producers."), "src": [W("Wikipédia", "OPEC")]},
        {"k": ("Mars 2026", "March 2026"), "h": ("Réponse à la guerre en Iran", "Response to the war in Iran"), "p": ("Hausse de la production pour amortir les perturbations.", "Output raised to cushion disruptions."), "src": [W("Wikipédia", "OPEC")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Le détroit d'Ormuz", "The Strait of Hormuz"), ("Le blocage partiel du détroit par l'Iran a contraint des membres comme le Koweït à réduire leur production.", "Iran's partial blocking of the strait forced members such as Kuwait to cut output.")),
        (("Des départs en série ?", "More departures?"), ("En juin 2026, l'Irak envisageait de partir si ses quotas n'étaient pas relevés.", "In June 2026, Iraq was considering leaving unless its quotas were raised.")),
    ], "src": [W("Wikipédia, OPEP", "OPEC")]},
    "history": [("1960", ("Fondation à Bagdad par cinq pays.", "Founded in Baghdad by five countries.")), ("1973", ("Premier choc pétrolier : les prix quadruplent.", "First oil shock: prices quadruple.")),
                ("2016", ("Création de l'OPEP+.", "OPEC+ created.")), ("2019", ("Départ du Qatar.", "Qatar leaves.")), ("2024", ("Départ de l'Angola.", "Angola leaves.")), ("2026", ("Départ des Émirats arabes unis.", "The UAE leaves."))],
    "lexicon": [(("OPEP+", "OPEC+"), ("L'OPEP et ses partenaires, dont la Russie.", "OPEC and its partners, including Russia.")), (("Quota", "Quota"), ("Plafond de production fixé à chaque pays.", "The production ceiling set for each country."))],
    "sources": [(("OPEP, site officiel", "OPEC, official site"), "https://www.opec.org/"), (("Wikipédia, OPEP", "Wikipedia, OPEC"), "https://en.wikipedia.org/wiki/OPEC")],
}

GCC = {
    "name": ("Conseil de coopération du Golfe", "Gulf Cooperation Council"), "date": D21, "region": REG, "own_titles": True,
    "desc": ("Le Conseil de coopération du Golfe en clair : six monarchies de la péninsule Arabique, leur secrétariat à Riyad et les effets de la guerre en Iran de 2026. Archè, une création Nova Civic.",
             "The Gulf Cooperation Council explained: six monarchies of the Arabian Peninsula, their secretariat in Riyadh and the effects of the 2026 war in Iran. Archè, a Nova Civic creation."),
    "flag": ["#00732f", "#ffffff", "#c8102e"],
    "lead": ("Fondé en 1981 à Abou Dhabi, au début de la guerre entre l'Irak et l'Iran, le CCG réunit six monarchies du Golfe : l'Arabie saoudite, Bahreïn, les Émirats arabes unis, le Koweït, Oman et le Qatar. Il coordonne leur économie et leur sécurité. Divisé par le blocus du Qatar de 2017 à 2021, il est mis à l'épreuve en 2026 par la guerre en Iran, qui a visé plusieurs de ses membres.",
             "Founded in Abu Dhabi in 1981, at the start of the Iran–Iraq war, the GCC brings together six Gulf monarchies: Saudi Arabia, Bahrain, the United Arab Emirates, Kuwait, Oman and Qatar. It coordinates their economies and security. Divided by the blockade of Qatar from 2017 to 2021, it is being tested in 2026 by the war in Iran, which targeted several of its members."),
    "facts": [
        (("Membres", "Members"), ("6 monarchies", "6 monarchies"), ("Environ 60 millions d'habitants", "About 60 million people")),
        (("Secrétaire général", "Secretary General"), ("Jasem Mohamed Al-Budaiwi", "Jasem Mohamed Al-Budaiwi"), ("Koweïtien", "Kuwaiti")),
        (("Siège", "Headquarters"), ("Riyad", "Riyadh"), ("Arabie saoudite", "Saudi Arabia")),
        (("Fondation", "Founded"), ("25 mai 1981", "25 May 1981"), ("À Abou Dhabi", "In Abu Dhabi")),
        (("Présidence", "Presidency"), ("Tournante, un an", "Rotating, one year"), ("Selon l'ordre alphabétique arabe", "In Arabic alphabetical order")),
    ],
    "sections": SEC,
    "agenda": {"next": [{"d": ("Décembre de chaque année", "Every December"), "h": ("Sommet annuel", "Annual summit"), "p": ("Le Conseil suprême se réunit en fin d'année.", "The Supreme Council meets at the end of the year.")}], "next_src": [W("Wikipédia, CCG", "Gulf_Cooperation_Council")],
        "news": [{"d": ("2026", "2026"), "h": ("La guerre en Iran", "The war in Iran"), "p": ("Les membres du CCG sont exposés aux représailles iraniennes et à la crise du détroit d'Ormuz ; les Émirats, les plus visés, ont quitté l'OPEP.", "GCC members are exposed to Iranian retaliation and the Strait of Hormuz crisis; the UAE, the most targeted, left OPEC.")}],
        "src": [W("Wikipédia, OPEP", "OPEC")]},
    "regime": {"intro": ("Une organisation entre monarchies, fondée sur le consensus.", "An organisation of monarchies, based on consensus."), "cards": [
        {"k": ("Le Conseil suprême", "The Supreme Council"), "h": ("Les six souverains", "The six rulers"), "p": ("Il se réunit chaque année ; les décisions de fond exigent l'unanimité.", "It meets every year; substantive decisions require unanimity.")},
        {"k": ("Le Conseil ministériel", "The Ministerial Council"), "h": ("Les ministres des Affaires étrangères", "Foreign ministers"), "p": ("Il prépare les sommets.", "It prepares the summits.")},
        {"k": ("Le Secrétariat général", "The General Secretariat"), "h": ("Riyad", "Riyadh"), "p": ("Dirigé par un secrétaire général nommé pour trois ans.", "Led by a Secretary General appointed for three years.")},
        {"k": ("Le Bouclier de la péninsule", "The Peninsula Shield Force"), "h": ("Force militaire commune", "Joint military force"), "p": ("Créée en 1984 ; déployée à Bahreïn en 2011.", "Created in 1984; deployed in Bahrain in 2011.")},
    ], "callout": ("Le projet de passer de la coopération à une union est discuté depuis 2011, sans aboutir.", "The plan to move from cooperation to a union has been discussed since 2011, without result."), "src": [("CCG, site officiel", "https://www.gcc-sg.org/"), W("Wikipédia, CCG", "Gulf_Cooperation_Council")]},
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire général du CCG", "GCC Secretary General"), "Jasem Mohamed Al-Budaiwi", "Jasem Mohamed Al-Budaiwi", ("Diplomate koweïtien.", "Kuwaiti diplomat."), ("février 2023", "February 2023"))],
        "src": [W("Wikipédia, CCG", "Gulf_Cooperation_Council")]},
    "parties": {"intro": ("Les six membres fondateurs.", "The six founding members."), "list": [
        M(("Arabie saoudite", "Saudi Arabia"), ("Royaume", "Kingdom"), ("Le poids lourd et le pays hôte du secrétariat.", "The heavyweight and host of the secretariat.")),
        M(("Émirats arabes unis", "United Arab Emirates"), ("Fédération de sept émirats", "Federation of seven emirates"), ("", "")),
        M(("Qatar", "Qatar"), ("Émirat", "Emirate"), ("Sous blocus de quatre pays de 2017 à 2021.", "Under a four-country blockade from 2017 to 2021.")),
        M(("Koweït, Bahreïn, Oman", "Kuwait, Bahrain, Oman"), ("Émirat, royaume, sultanat", "Emirate, kingdom, sultanate"), ("Oman et le Koweït jouent souvent les médiateurs.", "Oman and Kuwait often act as mediators.")),
    ], "src": [W("Wikipédia, CCG", "Gulf_Cooperation_Council")]},
    "elections": {"intro": ("Les sommets récents.", "Recent summits."), "list": [
        {"k": ("Al-Ula (Arabie saoudite), janvier 2021", "Al-Ula (Saudi Arabia), January 2021"), "h": ("Fin du blocus du Qatar", "End of the Qatar blockade"), "p": ("Réconciliation après trois ans et demi de crise.", "Reconciliation after three and a half years of crisis."), "src": [W("Wikipédia", "Al-Ula_summit")]},
        {"k": ("46e session, fin 2025", "46th session, late 2025"), "h": ("Le projet d'union", "The union project"), "p": ("Le Conseil demande de poursuivre les travaux vers une union.", "The Council calls for work towards a union to continue."), "src": [W("Wikipédia", "Gulf_Cooperation_Council")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("La sécurité face à l'Iran", "Security and Iran"), ("La guerre de 2026 a exposé les membres aux frappes et au blocage du détroit d'Ormuz.", "The 2026 war exposed members to strikes and to the blocking of the Strait of Hormuz.")),
        (("L'union économique", "Economic union"), ("Union douanière et marché commun existent sur le papier ; le projet de monnaie unique est au point mort.", "A customs union and common market exist on paper; the single currency project has stalled.")),
    ], "src": [W("Wikipédia, CCG", "Gulf_Cooperation_Council")]},
    "history": [("1981", ("Fondation à Abou Dhabi.", "Founded in Abu Dhabi.")), ("1991", ("Guerre du Golfe après l'invasion du Koweït par l'Irak.", "Gulf War after Iraq's invasion of Kuwait.")),
                ("2011", ("Déploiement du Bouclier de la péninsule à Bahreïn.", "Peninsula Shield deployed in Bahrain.")), ("2017", ("Blocus du Qatar.", "Qatar blockade.")), ("2021", ("Déclaration d'Al-Ula.", "Al-Ula Declaration."))],
    "lexicon": [(("CCG", "GCC"), ("Conseil de coopération des États arabes du Golfe.", "Cooperation Council for the Arab States of the Gulf."))],
    "sources": [(("CCG, site officiel", "GCC, official site"), "https://www.gcc-sg.org/"), (("Wikipédia, CCG", "Wikipedia, GCC"), "https://en.wikipedia.org/wiki/Gulf_Cooperation_Council")],
}

OAS = {
    "name": ("Organisation des États américains", "Organization of American States"), "date": D21, "region": REG, "own_titles": True,
    "desc": ("L'Organisation des États américains en clair : les pays des Amériques, le secrétaire général Albert Ramdin, la Charte démocratique et le financement américain en question. Archè, une création Nova Civic.",
             "The Organization of American States explained: the countries of the Americas, Secretary General Albert Ramdin, the Democratic Charter and questions over US funding. Archè, a Nova Civic creation."),
    "flag": ["#1f3c88", "#ffffff", "#d4a017"],
    "lead": ("Fondée en 1948 à Bogotá, l'OEA est la plus ancienne organisation régionale du monde. Elle réunit les pays des Amériques autour de la démocratie, des droits humains, de la sécurité et du développement, et observe de nombreuses élections. Son secrétaire général, le Surinamais Albert Ramdin, est en fonctions depuis mai 2025. Le Nicaragua l'a quittée en 2023, et le financement américain, le premier de l'organisation, est incertain.",
             "Founded in Bogotá in 1948, the OAS is the world's oldest regional organisation. It brings together the countries of the Americas around democracy, human rights, security and development, and observes many elections. Its Secretary General, Surinamese Albert Ramdin, has been in office since May 2025. Nicaragua left in 2023, and US funding, the organisation's largest, is uncertain."),
    "facts": [
        (("Membres", "Members"), ("États des Amériques", "States of the Americas"), ("35 ont signé la Charte ; le Nicaragua est parti en 2023", "35 signed the Charter; Nicaragua left in 2023")),
        (("Secrétaire général", "Secretary General"), ("Albert Ramdin", "Albert Ramdin"), ("Depuis mai 2025", "Since May 2025")),
        (("Siège", "Headquarters"), ("Washington", "Washington"), ("États-Unis", "United States")),
        (("Fondation", "Founded"), ("30 avril 1948", "30 April 1948"), ("Charte de Bogotá", "Charter of Bogotá")),
        (("Langues", "Languages"), ("4", "4"), ("Anglais, espagnol, français, portugais", "English, Spanish, French, Portuguese")),
    ],
    "sections": SEC,
    "agenda": {"next": [], "next_src": [],
        "news": [{"d": ("Juin 2026", "June 2026"), "h": ("Financement incertain", "Uncertain funding"), "p": ("Rien n'indique clairement que les États-Unis financeront l'organisation pour l'exercice 2027.", "There is no clear sign that the United States will fund the organisation for fiscal year 2027.")}],
        "src": [W("Wikipédia, OEA", "Organization_of_American_States")]},
    "regime": {"intro": ("Une organisation intergouvernementale : un État, une voix.", "An intergovernmental organisation: one state, one vote."), "cards": [
        {"k": ("L'Assemblée générale", "The General Assembly"), "h": ("Une fois par an", "Once a year"), "p": ("Les ministres des Affaires étrangères fixent les orientations et votent le budget.", "Foreign ministers set policy and approve the budget.")},
        {"k": ("Le Conseil permanent", "The Permanent Council"), "h": ("Les ambassadeurs", "Ambassadors"), "p": ("Il siège à Washington et gère les affaires courantes et les crises.", "It sits in Washington and handles day-to-day business and crises.")},
        {"k": ("Le secrétaire général", "The Secretary General"), "h": ("Cinq ans", "Five years"), "p": ("Élu par l'Assemblée générale, il dirige le secrétariat.", "Elected by the General Assembly, they lead the secretariat.")},
        {"k": ("La Commission interaméricaine des droits de l'homme", "The Inter-American Commission on Human Rights"), "h": ("CIDH", "IACHR"), "p": ("Elle examine les plaintes et peut saisir la Cour interaméricaine.", "It examines complaints and can refer cases to the Inter-American Court.")},
    ], "callout": ("La Charte démocratique interaméricaine de 2001 permet de suspendre un État en cas de rupture de l'ordre démocratique.", "The 2001 Inter-American Democratic Charter allows a state to be suspended if democratic order is broken."), "src": [("OEA, site officiel", "https://www.oas.org/"), W("Wikipédia, OEA", "Organization_of_American_States")]},
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire général de l'OEA", "OAS Secretary General"), "Albert Ramdin", "Albert Ramdin", ("Diplomate surinamais, premier secrétaire général venu des Caraïbes ; il a succédé à l'Uruguayen Luis Almagro.", "Surinamese diplomat, the first Secretary General from the Caribbean; he succeeded Uruguay's Luis Almagro."), ("mai 2025", "May 2025"))],
        "src": [W("Wikipédia, OEA", "Organization_of_American_States")]},
    "parties": {"intro": ("Les pays des Amériques.", "The countries of the Americas."), "list": [
        M(("Amérique du Nord", "North America"), ("3", "3"), ("Canada, États-Unis, Mexique.", "Canada, United States, Mexico.")),
        M(("Amérique centrale et du Sud", "Central and South America"), ("Plus de quinze", "More than fifteen"), ("Dont le Brésil, l'Argentine et la Colombie.", "Including Brazil, Argentina and Colombia.")),
        M(("Caraïbes", "Caribbean"), ("Îles et Guyanes", "Islands and the Guianas"), ("Dont la Jamaïque, Haïti, la République dominicaine et le Suriname.", "Including Jamaica, Haiti, the Dominican Republic and Suriname.")),
        M(("Cas particuliers", "Special cases"), ("Cuba, Venezuela, Nicaragua", "Cuba, Venezuela, Nicaragua"), ("Cuba ne participe pas depuis 1962 ; le Venezuela a annoncé son retrait en 2017 ; le Nicaragua est parti en 2023.", "Cuba has not taken part since 1962; Venezuela announced its withdrawal in 2017; Nicaragua left in 2023.")),
    ], "src": [W("Wikipédia, OEA", "Organization_of_American_States")]},
    "elections": {"intro": ("Les élections du secrétaire général.", "Elections of the Secretary General."), "list": [
        {"k": ("Mars 2025", "March 2025"), "h": ("Albert Ramdin élu", "Albert Ramdin elected"), "p": ("Seul candidat après le retrait du Paraguayen Rubén Ramírez.", "The sole candidate after Paraguay's Rubén Ramírez withdrew."), "src": [W("Wikipédia", "2025_Organization_of_American_States_elections")]},
    ]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Le budget", "The budget"), ("Les États-Unis apportent la plus grosse contribution ; son maintien est incertain.", "The United States is the largest contributor; its continuation is uncertain.")),
        (("Le Venezuela et Haïti", "Venezuela and Haiti"), ("Deux crises où l'organisation cherche un rôle.", "Two crises in which the organisation is seeking a role.")),
    ], "src": [W("Wikipédia, OEA", "Organization_of_American_States")]},
    "history": [("1890", ("Union internationale des républiques américaines.", "International Union of American Republics.")), ("1948", ("Charte de Bogotá.", "Charter of Bogotá.")),
                ("1962", ("Exclusion du gouvernement cubain.", "Cuban government excluded.")), ("2001", ("Charte démocratique interaméricaine.", "Inter-American Democratic Charter.")), ("2023", ("Départ du Nicaragua.", "Nicaragua leaves."))],
    "lexicon": [(("CIDH", "IACHR"), ("Commission interaméricaine des droits de l'homme.", "Inter-American Commission on Human Rights."))],
    "sources": [(("OEA, site officiel", "OAS, official site"), "https://www.oas.org/"), (("Wikipédia, OEA", "Wikipedia, OAS"), "https://en.wikipedia.org/wiki/Organization_of_American_States")],
}

CARICOM = {
    "name": ("CARICOM", "CARICOM"), "date": D21, "region": REG, "own_titles": True,
    "desc": ("La Communauté caribéenne en clair : quinze membres, le marché unique, la présidence tournante et la crise en Haïti. Archè, une création Nova Civic.",
             "The Caribbean Community explained: fifteen members, the single market, the rotating chair and the crisis in Haiti. Archè, a Nova Civic creation."),
    "flag": ["#00aeef", "#ffd100", "#007a3d"],
    "lead": ("Créée en 1973 par le traité de Chaguaramas, la Communauté caribéenne réunit quinze membres, dont quatorze États et un territoire britannique, Montserrat. Elle construit un marché et une économie uniques, coordonne la politique étrangère de ses membres et parle d'une seule voix sur le climat et les réparations. La présidence tourne tous les six mois entre les chefs de gouvernement.",
             "Created in 1973 by the Treaty of Chaguaramas, the Caribbean Community brings together fifteen members, fourteen states and one British territory, Montserrat. It is building a single market and economy, coordinates its members' foreign policy and speaks with one voice on climate and reparations. The chair rotates every six months between heads of government."),
    "facts": [
        (("Membres", "Members"), ("15", "15"), ("14 États et Montserrat", "14 states and Montserrat")),
        (("Secrétaire générale", "Secretary-General"), ("Carla Barnett", "Carla Barnett"), ("Bélizienne, depuis 2021", "Belizean, since 2021")),
        (("Siège", "Headquarters"), ("Georgetown", "Georgetown"), ("Guyana", "Guyana")),
        (("Fondation", "Founded"), ("4 juillet 1973", "4 July 1973"), ("Traité de Chaguaramas, révisé en 2001", "Treaty of Chaguaramas, revised in 2001")),
        (("Présidence", "Chair"), ("Tournante", "Rotating"), ("Six mois", "Six months")),
    ],
    "sections": SEC2,
    "agenda": {"next": [{"d": ("Février et juillet", "February and July"), "h": ("Deux réunions des chefs de gouvernement", "Two heads of government meetings"), "p": ("Chacune ouvre un nouveau semestre de présidence.", "Each opens a new six-month chair.")}], "next_src": [W("Wikipédia, CARICOM", "Caribbean_Community")],
        "news": [{"d": ("Août 2026", "August 2026"), "h": ("Vers la zone de libre-échange africaine", "Towards the African free trade area"), "p": ("Le président ghanéen John Mahama dit vouloir intégrer la CARICOM à la zone de libre-échange continentale africaine quand il présidera l'Union africaine.", "Ghana's President John Mahama says he wants to bring CARICOM into the African Continental Free Trade Area when he chairs the African Union.")}],
        "src": [W("Wikipédia, CARICOM", "Caribbean_Community")]},
    "regime": {"intro": ("Une communauté d'États, dirigée par ses chefs de gouvernement.", "A community of states, led by its heads of government."), "cards": [
        {"k": ("La Conférence des chefs de gouvernement", "The Conference of Heads of Government"), "h": ("L'instance suprême", "The supreme body"), "p": ("Elle décide en général à l'unanimité.", "It generally decides unanimously.")},
        {"k": ("Le président", "The Chair"), "h": ("Six mois", "Six months"), "p": ("Un chef de gouvernement, à tour de rôle.", "A head of government, in turn.")},
        {"k": ("Le Secrétariat", "The Secretariat"), "h": ("Georgetown", "Georgetown"), "p": ("Dirigé par la secrétaire générale.", "Led by the Secretary-General.")},
        {"k": ("La Cour caribéenne de justice", "The Caribbean Court of Justice"), "h": ("Port of Spain", "Port of Spain"), "p": ("Elle interprète le traité ; certains pays en ont fait leur cour suprême.", "It interprets the treaty; some countries use it as their final court of appeal.")},
    ], "callout": ("Le marché et l'économie uniques (CSME) prévoient la libre circulation des biens, des services et de certains travailleurs.", "The single market and economy (CSME) provides for the free movement of goods, services and some workers."), "src": [("CARICOM, site officiel", "https://caricom.org/"), W("Wikipédia, CARICOM", "Caribbean_Community")]},
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire générale de la CARICOM", "CARICOM Secretary-General"), "Carla Barnett", "Carla Barnett", ("Économiste bélizienne, première femme à ce poste.", "Belizean economist, the first woman in the post."), ("août 2021", "August 2021"))],
        "src": [W("Wikipédia, Carla Barnett", "Carla_Barnett")]},
    "parties": {"intro": ("Les quinze membres.", "The fifteen members."), "list": [
        M(("États insulaires", "Island states"), ("11", "11"), ("Antigua-et-Barbuda, Bahamas, Barbade, Dominique, Grenade, Haïti, Jamaïque, Saint-Christophe-et-Niévès, Sainte-Lucie, Saint-Vincent-et-les-Grenadines, Trinité-et-Tobago.", "Antigua and Barbuda, Bahamas, Barbados, Dominica, Grenada, Haiti, Jamaica, Saint Kitts and Nevis, Saint Lucia, Saint Vincent and the Grenadines, Trinidad and Tobago.")),
        M(("États continentaux", "Mainland states"), ("3", "3"), ("Belize, Guyana, Suriname.", "Belize, Guyana, Suriname.")),
        M(("Montserrat", "Montserrat"), ("Territoire britannique", "British territory"), ("", "")),
        M(("Membres associés", "Associate members"), ("5", "5"), ("Territoires britanniques comme les îles Vierges britanniques et les îles Caïmans.", "British territories such as the British Virgin Islands and the Cayman Islands.")),
    ], "src": [W("Wikipédia, CARICOM", "Caribbean_Community")]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Haïti", "Haiti"), ("La crise sécuritaire et politique en Haïti est un dossier central.", "The security and political crisis in Haiti is a central issue.")),
        (("Le climat", "Climate"), ("Les membres réclament des financements face aux ouragans et à la montée des eaux.", "Members call for funding against hurricanes and rising seas.")),
        (("Les réparations", "Reparations"), ("La CARICOM porte un plan de réparations pour l'esclavage.", "CARICOM champions a reparations plan for slavery.")),
    ], "src": [W("Wikipédia, CARICOM", "Caribbean_Community")]},
    "history": [("1973", ("Traité de Chaguaramas.", "Treaty of Chaguaramas.")), ("2001", ("Traité révisé : vers le marché unique.", "Revised treaty: towards the single market.")), ("2002", ("Entrée d'Haïti.", "Haiti joins.")), ("2006", ("Lancement du marché unique.", "Single market launched."))],
    "lexicon": [(("CSME", "CSME"), ("Marché et économie uniques de la CARICOM.", "CARICOM Single Market and Economy.")), (("CCJ", "CCJ"), ("Cour caribéenne de justice.", "Caribbean Court of Justice."))],
    "sources": [(("CARICOM, site officiel", "CARICOM, official site"), "https://caricom.org/"), (("Wikipédia, CARICOM", "Wikipedia, CARICOM"), "https://en.wikipedia.org/wiki/Caribbean_Community")],
}

SADC = {
    "name": ("SADC (Afrique australe)", "SADC (Southern Africa)"), "date": D21, "region": REG, "own_titles": True,
    "desc": ("La Communauté de développement de l'Afrique australe en clair : seize pays, le secrétariat de Gaborone, la zone de libre-échange et les crises à Madagascar et en RD Congo. Archè, une création Nova Civic.",
             "The Southern African Development Community explained: sixteen countries, the Gaborone secretariat, the free trade area and the crises in Madagascar and the DR Congo. Archè, a Nova Civic creation."),
    "flag": ["#1f4e8c", "#ffffff", "#2e7d32"],
    "lead": ("Héritière d'une conférence créée en 1980 par les pays voisins de l'Afrique du Sud de l'apartheid, la SADC est devenue en 1992 une communauté de développement. Elle réunit seize pays, de la RD Congo à l'Afrique du Sud, autour d'une zone de libre-échange et d'une coopération en matière de paix et de sécurité. Selon Wikipédia, l'Afrique du Sud assure la présidence du sommet.",
             "Heir to a conference created in 1980 by apartheid South Africa's neighbours, SADC became a development community in 1992. It brings together sixteen countries, from the DR Congo to South Africa, around a free trade area and cooperation on peace and security. According to Wikipedia, South Africa holds the summit chair."),
    "facts": [
        (("Membres", "Members"), ("16 pays", "16 countries"), ("Environ 430 millions d'habitants", "About 430 million people")),
        (("Secrétaire exécutif", "Executive Secretary"), ("Elias Magosi", "Elias Magosi"), ("Botswanais, depuis septembre 2021", "From Botswana, since September 2021")),
        (("Siège", "Headquarters"), ("Gaborone", "Gaborone"), ("Botswana", "Botswana")),
        (("Fondation", "Founded"), ("17 août 1992", "17 August 1992"), ("Traité de Windhoek ; SADCC depuis 1980", "Treaty of Windhoek; SADCC since 1980")),
        (("Langues", "Languages"), ("4", "4"), ("Anglais, français, portugais, swahili", "English, French, Portuguese, Swahili")),
    ],
    "sections": SEC2,
    "agenda": {"next": [{"d": ("Août 2027", "August 2027"), "h": ("Sommet annuel", "Annual summit"), "p": ("Les chefs d'État se réunissent chaque mois d'août et passent la présidence.", "Heads of state meet every August and pass on the chair.")}], "next_src": [W("Wikipédia, SADC", "Southern_African_Development_Community")],
        "news": [], "src": []},
    "regime": {"intro": ("Une organisation intergouvernementale fondée sur le consensus.", "An intergovernmental organisation based on consensus."), "cards": [
        {"k": ("Le Sommet", "The Summit"), "h": ("Chaque août", "Every August"), "p": ("Les chefs d'État et de gouvernement décident par consensus ; la présidence dure un an.", "Heads of state and government decide by consensus; the chair lasts a year.")},
        {"k": ("L'Organe pour la politique, la défense et la sécurité", "The Organ on Politics, Defence and Security"), "h": ("La troïka", "The troika"), "p": ("Il gère les crises et peut déployer des missions.", "It handles crises and can deploy missions.")},
        {"k": ("Le Secrétariat", "The Secretariat"), "h": ("Gaborone", "Gaborone"), "p": ("Dirigé par le secrétaire exécutif.", "Led by the Executive Secretary.")},
        {"k": ("Le Forum parlementaire", "The Parliamentary Forum"), "h": ("Consultatif", "Advisory"), "p": ("Il réunit des parlementaires des pays membres.", "It brings together MPs from member countries.")},
    ], "callout": ("Deux membres, l'Angola et la RD Congo, ne participent pas encore à la zone de libre-échange.", "Two members, Angola and the DR Congo, do not yet take part in the free trade area."), "src": [("SADC, site officiel", "https://www.sadc.int/"), W("Wikipédia, SADC", "Southern_African_Development_Community")]},
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire exécutif de la SADC", "SADC Executive Secretary"), "Elias Magosi", "Elias Magosi", ("Ancien chef de l'administration présidentielle du Botswana.", "Former head of Botswana's public service."), ("1er septembre 2021", "1 September 2021")),
        P(("Président du sommet, selon Wikipédia", "Summit Chair, according to Wikipedia"), "Cyril Ramaphosa", "Cyril Ramaphosa", ("Président de l'Afrique du Sud.", "President of South Africa.")),
    ], "src": [W("Wikipédia, SADC", "Southern_African_Development_Community"), W("Wikipédia, Elias Magosi", "Elias_Magosi")]},
    "parties": {"intro": ("Les seize membres.", "The sixteen members."), "list": [
        M(("Fondateurs de la SADCC, 1980", "SADCC founders, 1980"), ("9", "9"), ("Angola, Botswana, Eswatini, Lesotho, Malawi, Mozambique, Tanzanie, Zambie, Zimbabwe.", "Angola, Botswana, Eswatini, Lesotho, Malawi, Mozambique, Tanzania, Zambia, Zimbabwe.")),
        M(("Arrivés ensuite", "Joined later"), ("7", "7"), ("Namibie, Afrique du Sud, Maurice, RD Congo, Seychelles, Madagascar, Comores.", "Namibia, South Africa, Mauritius, DR Congo, Seychelles, Madagascar, Comoros.")),
    ], "src": [("SADC, États membres", "https://www.sadc.int/member-states")]},
    "issues": {"intro": ISSUES_I, "list": [
        (("L'est de la RD Congo", "Eastern DR Congo"), ("La mission militaire de la SADC s'est retirée en 2025 face à l'offensive du M23.", "SADC's military mission withdrew in 2025 in the face of the M23 offensive.")),
        (("Madagascar", "Madagascar"), ("Le pays devait présider la SADC lorsque l'armée a pris le pouvoir en octobre 2025.", "The country was due to chair SADC when the army took power in October 2025.")),
    ], "src": [W("Wikipédia, SADC", "Southern_African_Development_Community")]},
    "history": [("1980", ("Conférence de coordination du développement de l'Afrique australe (SADCC).", "Southern African Development Coordination Conference (SADCC).")), ("1992", ("Traité de Windhoek : naissance de la SADC.", "Treaty of Windhoek: SADC is born.")),
                ("1994", ("Entrée de l'Afrique du Sud démocratique.", "Democratic South Africa joins.")), ("2008", ("Lancement de la zone de libre-échange.", "Free trade area launched."))],
    "lexicon": [(("SADC", "SADC"), ("Communauté de développement de l'Afrique australe.", "Southern African Development Community."))],
    "sources": [(("SADC, site officiel", "SADC, official site"), "https://www.sadc.int/"), (("Wikipédia, SADC", "Wikipedia, SADC"), "https://en.wikipedia.org/wiki/Southern_African_Development_Community")],
}

EAC = {
    "name": ("Communauté d'Afrique de l'Est", "East African Community"), "date": D21, "region": REG, "own_titles": True,
    "desc": ("La Communauté d'Afrique de l'Est en clair : huit pays de la Somalie à la RD Congo, le siège d'Arusha, l'union douanière et les difficultés budgétaires. Archè, une création Nova Civic.",
             "The East African Community explained: eight countries from Somalia to the DR Congo, its Arusha headquarters, the customs union and budget difficulties. Archè, a Nova Civic creation."),
    "flag": ["#2b78c5", "#ffffff", "#2e7d32"],
    "lead": ("Créée une première fois en 1967 puis dissoute en 1977, la Communauté d'Afrique de l'Est a été refondée en 2000 par le Kenya, l'Ouganda et la Tanzanie. Elle compte aujourd'hui huit membres, dont la RD Congo depuis 2022 et la Somalie depuis 2024. Elle a une union douanière et un marché commun, et vise à terme une monnaie unique. Ses moyens sont limités : son assemblée législative ne siège plus depuis juillet 2025, faute de budget.",
             "First created in 1967 and dissolved in 1977, the East African Community was re-founded in 2000 by Kenya, Uganda and Tanzania. It now has eight members, including the DR Congo since 2022 and Somalia since 2024. It has a customs union and a common market, and eventually aims for a single currency. Its means are limited: its legislative assembly has not sat since July 2025, for lack of budget."),
    "facts": [
        (("Membres", "Members"), ("8 pays", "8 countries"), ("Environ 360 millions d'habitants", "About 360 million people")),
        (("Président du sommet", "Summit Chair"), ("Yoweri Museveni", "Yoweri Museveni"), ("Président de l'Ouganda", "President of Uganda")),
        (("Secrétaire général", "Secretary General"), ("Stephen Mbundi", "Stephen Mbundi"), ("Tanzanien", "Tanzanian")),
        (("Siège", "Headquarters"), ("Arusha", "Arusha"), ("Tanzanie", "Tanzania")),
        (("Refondation", "Re-founded"), ("7 juillet 2000", "7 July 2000"), ("Première communauté de 1967 à 1977", "First community from 1967 to 1977")),
    ],
    "sections": SEC2,
    "agenda": {"next": [], "next_src": [],
        "news": [{"d": ("Depuis juillet 2025", "Since July 2025"), "h": ("Assemblée à l'arrêt", "Assembly at a standstill"), "p": ("L'Assemblée législative est-africaine ne siège plus, faute de budget : plusieurs États ne versent pas leurs contributions.", "The East African Legislative Assembly no longer sits, for lack of budget: several states do not pay their contributions.")}],
        "src": [W("Wikipédia, CAE", "East_African_Community")]},
    "regime": {"intro": ("Une communauté qui a ses propres institutions.", "A community with its own institutions."), "cards": [
        {"k": ("Le Sommet", "The Summit"), "h": ("Les chefs d'État", "Heads of state"), "p": ("Il donne les orientations ; la présidence tourne chaque année.", "It sets the direction; the chair rotates every year.")},
        {"k": ("Le Conseil des ministres", "The Council of Ministers"), "h": ("L'organe de décision", "The decision-making body"), "p": ("Il adopte règlements et directives.", "It adopts regulations and directives.")},
        {"k": ("L'Assemblée législative (EALA)", "The Legislative Assembly (EALA)"), "h": ("Arusha", "Arusha"), "p": ("Elle vote les lois communautaires ; elle est à l'arrêt depuis juillet 2025.", "It passes community laws; it has been at a standstill since July 2025.")},
        {"k": ("La Cour de justice (EACJ)", "The Court of Justice (EACJ)"), "h": ("Arusha", "Arusha"), "p": ("Elle interprète le traité.", "It interprets the treaty.")},
    ], "callout": ("C'est l'une des rares organisations africaines dotée d'une assemblée législative et d'une cour.", "It is one of the few African organisations with a legislative assembly and a court."), "src": [("CAE, site officiel", "https://www.eac.int/"), W("Wikipédia, CAE", "East_African_Community")]},
    "gov": {"intro": ("La direction au 21 décembre 2026.", "Leadership on 21 December 2026."), "people": [
        P(("Secrétaire général de la CAE", "EAC Secretary General"), "Stephen Mbundi", "Stephen Mbundi", ("Diplomate tanzanien ; il a succédé à la Kényane Veronica Nduva.", "Tanzanian diplomat; he succeeded Kenya's Veronica Nduva.")),
        P(("Président du sommet", "Summit Chair"), "Yoweri Museveni", "Yoweri Museveni", ("Président de l'Ouganda.", "President of Uganda.")),
    ], "src": [W("Wikipédia, CAE", "East_African_Community"), W("Wikipédia, Stephen Mbundi", "Stephen_Mbundi")]},
    "parties": {"intro": ("Les huit membres.", "The eight members."), "list": [
        M(("Fondateurs, 2000", "Founders, 2000"), ("3", "3"), ("Kenya, Ouganda, Tanzanie.", "Kenya, Uganda, Tanzania.")),
        M(("Burundi et Rwanda", "Burundi and Rwanda"), ("2007", "2007"), ("", "")),
        M(("Soudan du Sud", "South Sudan"), ("2016", "2016"), ("", "")),
        M(("RD Congo", "DR Congo"), ("2022", "2022"), ("", "")),
        M(("Somalie", "Somalia"), ("2024", "2024"), ("", "")),
    ], "src": [W("Wikipédia, CAE", "East_African_Community")]},
    "issues": {"intro": ISSUES_I, "list": [
        (("Le financement", "Funding"), ("Les arriérés de contributions paralysent une partie des institutions.", "Unpaid contributions are paralysing some institutions.")),
        (("RD Congo et Rwanda", "DR Congo and Rwanda"), ("Le conflit dans l'est du Congo oppose deux membres.", "The conflict in eastern Congo pits two members against each other.")),
    ], "src": [W("Wikipédia, CAE", "East_African_Community")]},
    "history": [("1967", ("Première Communauté d'Afrique de l'Est.", "First East African Community.")), ("1977", ("Dissolution.", "Dissolution.")), ("2000", ("Refondation.", "Re-founded.")),
                ("2005", ("Union douanière.", "Customs union.")), ("2010", ("Marché commun.", "Common market.")), ("2022", ("Entrée de la RD Congo.", "The DR Congo joins.")), ("2024", ("Entrée de la Somalie.", "Somalia joins."))],
    "lexicon": [(("EALA", "EALA"), ("Assemblée législative est-africaine.", "East African Legislative Assembly."))],
    "sources": [(("CAE, site officiel", "EAC, official site"), "https://www.eac.int/"), (("Wikipédia, CAE", "Wikipedia, EAC"), "https://en.wikipedia.org/wiki/East_African_Community")],
}
