"""Archè · Bahreïn. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_iq import ME

D12 = ("12 décembre 2026", "12 December 2026")

BH = {
    "name": ("Bahreïn", "Bahrain"),
    "date": D12,
    "region": ME,
    "desc": ("La vie politique bahreïnie en clair : le roi Hamad ben Issa, le prince héritier et Premier ministre Salman ben Hamad, un Parlement prolongé jusqu'en 2027, les frappes iraniennes de 2026 et les enjeux. Archè, une création Stoicism.",
             "Bahraini politics explained: King Hamad bin Isa, Crown Prince and Prime Minister Salman bin Hamad, a parliament extended until 2027, the 2026 Iranian strikes and the issues. Archè, a Stoicism creation."),
    "flag": ["#ffffff", "#ce1126", "#ce1126"],
    "lead": ("Bahreïn est une monarchie constitutionnelle où le roi garde l'essentiel du pouvoir. La famille Al Khalifa, sunnite, règne sur une population majoritairement chiite. Le Parlement compte une chambre élue et une chambre nommée de même taille. Les élections prévues fin 2026 n'ont pas eu lieu : un ordre royal d'avril 2026 a prolongé d'un an la législature, jusqu'en décembre 2027. Le pays, qui abrite la Ve flotte américaine, a été visé par des frappes iraniennes en 2026.",
             "Bahrain is a constitutional monarchy where the king keeps most power. The Sunni Al Khalifa family rules a mostly Shia population. Parliament has an elected chamber and an appointed chamber of the same size. The election due in late 2026 did not take place: a royal order in April 2026 extended the legislature by a year, to December 2027. The country, which hosts the US Fifth Fleet, was targeted by Iranian strikes in 2026."),
    "facts": [
        (("Régime", "System"), ("Monarchie constitutionnelle", "Constitutional monarchy"), ("Constitution de 2002", "2002 constitution")),
        (("Roi", "King"), ("Hamad ben Issa Al Khalifa", "Hamad bin Isa Al Khalifa"), ("Émir depuis 1999, roi depuis 2002", "Emir since 1999, king since 2002")),
        (("Prince héritier et Premier ministre", "Crown Prince and Prime Minister"), ("Salman ben Hamad Al Khalifa", "Salman bin Hamad Al Khalifa"), ("Premier ministre depuis novembre 2020", "Prime minister since November 2020")),
        (("Conseil des représentants", "Council of Representatives"), ("40 élus", "40 elected"), ("Élu en novembre 2022, prolongé jusqu'en décembre 2027", "Elected in November 2022, extended to December 2027")),
        (("Conseil de la Choura", "Shura Council"), ("40 membres nommés par le roi", "40 members appointed by the king"), ("Chambre haute", "Upper chamber")),
        (("Partis politiques", "Political parties"), ("Interdits", "Not allowed"), ("Des « sociétés politiques » encadrées ; Al-Wefaq dissous en 2016", "Regulated \"political societies\"; Al-Wefaq dissolved in 2016")),
        (("Capitale", "Capital"), ("Manama", "Manama"), ("Environ 1,6 million d'habitants, plus de la moitié d'étrangers", "About 1.6 million people, more than half of them foreigners")),
    ],
    "sections": secs("partis"),
    "agenda": {
        "next": [
            {"d": ("Fin 2027", "Late 2027"), "h": ("Élections législatives", "Parliamentary election"), "p": ("Repoussées d'un an par l'ordre royal n° 13 de 2026 ; les conseils municipaux sont prolongés d'autant.", "Postponed by a year by Royal Order No. 13 of 2026; municipal councils are extended by the same period.")},
        ],
        "next_src": [("IDEA, avril 2026", "https://www.idea.int/democracytracker/report/bahrain/april-2026"), ("Daily Tribune", "https://www.newsofbahrain.com/bahrain/131901.html")],
        "news": [
            {"d": ("2 janvier 2027", "2 January 2027"), "h": ("Alerte après la reprise de la guerre", "Alert as the war resumes"), "p": ("Les autorités demandent aux habitants de se mettre à l'abri. Les Gardiens de la révolution iraniens affirment avoir touché les installations de la Ve flotte américaine, ce qui n'est pas confirmé.", "The authorities tell residents to take shelter. Iran's Revolutionary Guards claim to have hit US Fifth Fleet facilities, which is unconfirmed."), "hot": True},
            {"d": ("Décembre 2026", "December 2026"), "h": ("Une cinquième session", "A fifth session"), "p": ("Le Parlement entame une session supplémentaire d'un an, au lieu des élections attendues ; le roi fait de 2027 l'« Année d'Issa ben Salman ».", "Parliament opens an extra one-year session instead of the expected election; the king names 2027 the \"Year of Isa bin Salman\"."), "hot": True},
            {"d": ("Avril à juillet 2026", "April to July 2026"), "h": ("Frappes iraniennes", "Iranian strikes"), "p": ("Drones et missiles visent le pays pendant la guerre entre l'Iran et les États-Unis, notamment un centre de données et des quartiers résidentiels.", "Drones and missiles target the country during the war between Iran and the United States, including a data centre and residential areas.")},
            {"d": ("Avril 2026", "April 2026"), "h": ("Législature prolongée", "Legislature extended"), "p": ("Le roi prolonge d'un an le mandat des deux chambres en invoquant « les circonstances actuelles ».", "The king extends both chambers' term by a year, citing \"current circumstances\".")},
        ],
        "src": [("Al Jazeera, 2 janvier 2027, pays du Golfe", "https://www.aljazeera.com/news/2027/1/2/alerts-issued-as-iran-attacks-gulf-nations-in-response-to-us-israel-strikes"), ("Gulf Daily News", "https://www.gdnonline.com/Details/1393190/Legislative-term-is-extended-by-a-year"), ("Al Jazeera, 8 avril 2026", "https://www.aljazeera.com/news/2026/4/8/uae-kuwait-bahrain-report-attacks-despite-iran-us-ceasefire")],
    },
    "regime": {
        "intro": ("Une monarchie où le roi nomme le gouvernement et la moitié du Parlement.", "A monarchy where the king appoints the government and half of parliament."),
        "cards": [
            {"k": ("Le roi", "The king"), "h": ("Chef de l'État", "Head of state"), "p": ("Il nomme le Premier ministre, les ministres et la Choura, et peut dissoudre la chambre élue.", "He appoints the prime minister, the ministers and the Shura, and can dissolve the elected chamber.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Dirigé par le prince héritier", "Led by the crown prince"), "p": ("Les postes clés reviennent à la famille Al Khalifa.", "Key posts go to the Al Khalifa family.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Deux chambres de 40 membres", "Two chambers of 40 members"), "p": ("La chambre élue vote les lois avec la Choura nommée ; en cas de désaccord, les deux siègent ensemble, ce qui donne du poids aux membres nommés.", "The elected chamber passes laws with the appointed Shura; if they disagree they sit together, which gives weight to the appointed members.")},
        ],
        "callout": ("Les principales forces d'opposition, chiite (Al-Wefaq) et laïque (Waad), ont été dissoutes en 2016 et 2017 ; leurs anciens membres ne peuvent pas se présenter.", "The main opposition groups, Shia (Al-Wefaq) and secular (Waad), were dissolved in 2016 and 2017; their former members cannot run."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Bahrain_2017"), ("Human Rights Watch, Bahreïn", "https://www.hrw.org/middle-east/n-africa/bahrain")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Roi", "King"), "name": "Hamad ben Issa Al Khalifa", "photo": "Hamad ben Issa Al Khalifa",
             "text": ("Émir à la mort de son père en 1999, il s'est proclamé roi avec la Constitution de 2002.", "Emir on his father's death in 1999, he proclaimed himself king with the 2002 constitution."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("6 mars 1999", "6 March 1999"))]},
            {"role": ("Prince héritier et Premier ministre", "Crown Prince and Prime Minister"), "name": "Salman ben Hamad Al Khalifa", "photo": "Salman ben Hamad Al Khalifa",
             "text": ("Fils aîné du roi, il a succédé à son grand-oncle Khalifa ben Salmane, Premier ministre pendant près de cinquante ans.", "The king's eldest son, he succeeded his great-uncle Khalifa bin Salman, prime minister for nearly fifty years."),
             "facts": [(("Premier ministre depuis", "Prime Minister since"), ("11 novembre 2020", "11 November 2020"))]},
        ],
        "src": [("Agence de presse de Bahreïn", "https://www.bna.bh/en/")],
    },
    "elections": {
        "intro": ("La dernière élection.", "The last election."),
        "list": [
            {"k": ("Législatives, 12 et 19 novembre 2022", "Parliamentary, 12 and 19 November 2022"), "h": ("Candidats indépendants majoritaires", "Mostly independent candidates"),
             "p": ("Participation officielle de 73 % ; l'opposition dissoute appelait au boycott.", "Official turnout of 73%; the dissolved opposition called for a boycott."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2022_Bahraini_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Conseil des représentants', 'Council of Representatives'), 'meta': ('Élu les 12 et 19 novembre 2022', 'Elected on 12 and 19 November 2022'), 'rows': 4, 'groups': [['Ind.', ('Membres élus, sans parti', 'Elected members, non-partisan'), 40, '#ce1126']], 'note': ("Les grandes sociétés politiques d'opposition sont dissoutes depuis 2016-2017. Le Conseil consultatif, nommé par le roi, n'est pas représenté ici.", 'The main opposition political societies have been dissolved since 2016-2017. The Shura Council, appointed by the king, is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2022_Bahraini_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les libertés", "Freedoms"), ("Les ONG dénoncent l'emprisonnement d'opposants depuis 2011 ; le gouvernement met en avant des peines alternatives et des grâces.", "NGOs criticise the jailing of opponents since 2011; the government highlights alternative sentences and pardons.")),
            (("La sécurité", "Security"), ("Frappes iraniennes en 2026 ; le pays abrite la Ve flotte américaine.", "Iranian strikes in 2026; the country hosts the US Fifth Fleet.")),
            (("La dette", "Debt"), ("L'endettement public est le plus élevé du Golfe ; les voisins apportent un soutien financier.", "Public debt is the highest in the Gulf; neighbours provide financial support.")),
            (("Les relations avec Israël", "Ties with Israel"), ("Relations normalisées par les accords d'Abraham de 2020.", "Ties normalised by the 2020 Abraham Accords.")),
        ],
        "src": [("Amnesty International, Bahreïn", "https://www.amnesty.org/en/location/middle-east-and-north-africa/middle-east/bahrain/"), ("IDEA", "https://www.idea.int/democracytracker/report/bahrain/april-2026")],
    },
    "history": [
        ("1783", ("Les Al Khalifa prennent l'île.", "The Al Khalifa take the island.")),
        ("1971", ("Indépendance.", "Independence.")),
        ("1975", ("Dissolution du premier Parlement.", "First parliament dissolved.")),
        ("2002", ("Nouvelle Constitution ; le pays devient un royaume.", "New constitution; the country becomes a kingdom.")),
        ("2011", ("Soulèvement de la place de la Perle, réprimé avec l'aide saoudienne.", "Pearl Roundabout uprising, put down with Saudi help.")),
        ("2020", ("Accords d'Abraham avec Israël.", "Abraham Accords with Israel.")),
        ("2026", ("Frappes iraniennes ; législature prolongée d'un an.", "Iranian strikes; legislature extended by a year.")),
    ],
    "lexicon": [
        (("Sociétés politiques", "Political societies"), ("Associations autorisées à faire de la politique, à défaut de partis.", "Associations allowed to engage in politics, in place of parties.")),
        (("Conseil de la Choura", "Shura Council"), ("Chambre haute nommée par le roi.", "Upper chamber appointed by the king.")),
    ],
    "sources": [
        (("Conseil des représentants", "Council of Representatives"), "https://www.nuwab.bh/"),
        (("Agence de presse de Bahreïn", "Bahrain News Agency"), "https://www.bna.bh/en/"),
        (("IDEA, suivi de la démocratie", "IDEA Democracy Tracker"), "https://www.idea.int/democracytracker/country/bahrain"),
    ],
}
