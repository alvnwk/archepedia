"""Archè · Ligue arabe / Arab League. Vérifié le 8 décembre 2026."""
from common import ISSUES_I
from c_g7 import S
from c_regorgs_common import D8, REG

ARAB = {
    "name": ("Ligue arabe", "Arab League"),
    "date": D8,
    "region": REG,
    "own_titles": True,
    "desc": ("La Ligue arabe en clair : 22 membres, le nouveau secrétaire général Nabil Fahmy depuis juillet 2026, les sommets annuels, le retour de la Syrie, Gaza et les divisions entre États arabes. Archè, une création Nova Civic.",
             "The Arab League explained: 22 members, new Secretary-General Nabil Fahmy since July 2026, annual summits, Syria's return, Gaza and divisions between Arab states. Archè, a Nova Civic creation."),
    "flag": ["#006c35", "#ffffff", "#006c35"],
    "lead": ("La plus ancienne organisation régionale du monde, fondée au Caire en mars 1945, avant même l'ONU. Elle réunit 22 membres, du Maroc à Oman, dont la Palestine. Ses décisions ne lient que les États qui les votent, et ses membres sont souvent divisés : elle pèse surtout comme lieu de coordination et de légitimité arabe. Depuis juillet 2026, elle est dirigée par l'Égyptien Nabil Fahmy.",
             "The world's oldest regional organisation, founded in Cairo in March 1945, before the UN itself. It brings together 22 members, from Morocco to Oman, including Palestine. Its decisions bind only the states that vote for them, and its members are often divided: it matters mostly as a place of Arab coordination and legitimacy. Since July 2026 it has been led by Egypt's Nabil Fahmy."),
    "facts": [
        (("Nature", "Nature"), ("Organisation régionale", "Regional organisation"), ("Pacte de la Ligue, 1945", "Pact of the League, 1945")),
        (("Membres", "Members"), ("22", "22"), ("21 États et la Palestine", "21 states and Palestine")),
        (("Secrétaire général", "Secretary-General"), ("Nabil Fahmy", "Nabil Fahmy"), ("Égyptien, depuis le 1er juillet 2026", "Egyptian, since 1 July 2026")),
        (("Mandat", "Term"), ("Cinq ans", "Five years"), ("Jusqu'en 2031", "Until 2031")),
        (("Siège", "Headquarters"), ("Le Caire", "Cairo"), ("À Tunis de 1979 à 1990", "In Tunis from 1979 to 1990")),
        (("Création", "Founded"), ("22 mars 1945", "22 March 1945"), ("Par sept États", "By seven states")),
        (("Décisions", "Decisions"), ("Unanimité ou majorité", "Unanimity or majority"), ("Une décision à la majorité n'engage que ceux qui l'ont votée", "A majority decision binds only those who voted for it")),
        (("Sommets", "Summits"), ("Chaque année", "Every year"), ("Le 34e s'est tenu à Bagdad en mai 2025", "The 34th was held in Baghdad in May 2025")),
    ],
    "sections": S(None, ("Les organes", "The bodies"), ("Sommets et nominations", "Summits and appointments")),
    "agenda": {
        "next": [
            {"d": ("2027", "2027"), "h": ("Prochain sommet annuel", "Next annual summit"), "p": ("Les chefs d'État se réunissent en principe chaque printemps ; le lieu est fixé d'un sommet à l'autre.", "Heads of state usually meet every spring; the venue is set from one summit to the next.")},
        ],
        "next_src": [("Asharq Al-Awsat, histoire des sommets", "https://english.aawsat.com/arab-world/4334086-arab-summits-history-decisions-and-transformations")],
        "news": [
            {"d": ("1er juillet 2026", "1 July 2026"), "h": ("Nabil Fahmy prend ses fonctions", "Nabil Fahmy takes office"), "p": ("L'ancien ministre égyptien des Affaires étrangères, 75 ans, succède à Ahmed Aboul Gheit, resté dix ans. Sa désignation, décidée en mars et confirmée à Amman en juin, s'est faite malgré les réticences du Qatar et du Soudan.", "The former Egyptian foreign minister, 75, succeeds Ahmed Aboul Gheit, who served ten years. His appointment, decided in March and confirmed in Amman in June, went ahead despite reluctance from Qatar and Sudan."), "hot": True},
            {"d": ("17 mai 2025", "17 May 2025"), "h": ("Sommet de Bagdad", "Baghdad summit"), "p": ("Les dirigeants rejettent tout déplacement des Palestiniens de Gaza et appellent à financer la reconstruction.", "Leaders reject any displacement of Palestinians from Gaza and call for funding reconstruction.")},
        ],
        "src": [("Al Arabiya, mars 2026", "https://english.alarabiya.net/News/middle-east/2026/03/29/nabil-fahmy-named-arab-league-chief-by-consensus-succeeding-aboul-gheit"), ("QNA, juillet 2026", "https://qna.org.qa/en/News-Area/News/2026-7/1/nabil-fahmy-assumes-duties-as-arab-league-secretary-general-1"),
                ("Ahram Online", "https://english.ahram.org.eg/News/190698.aspx"), ("QNA, mai 2025", "https://qna.org.qa/en/News-Area/News/2025-5/17/34th-arab-summit-final-communique-reaffirms-categorical-rejection-of-palestinian-displacement")],
    },
    "regime": {
        "intro": ("Une organisation de coopération entre États souverains, sans pouvoir supranational.", "A cooperation organisation between sovereign states, without supranational power."),
        "cards": [
            {"k": ("Le Conseil de la Ligue", "The League Council"), "h": ("Un État, une voix", "One state, one vote"), "p": ("Il se réunit au niveau des chefs d'État (le sommet), des ministres des Affaires étrangères ou des ambassadeurs.", "It meets at the level of heads of state (the summit), foreign ministers or ambassadors.")},
            {"k": ("Le secrétariat général", "The General Secretariat"), "h": ("Au Caire", "In Cairo"), "p": ("Le secrétaire général, élu pour cinq ans, a toujours été égyptien, sauf pendant l'exil à Tunis.", "The Secretary-General, elected for five years, has always been Egyptian, except during the Tunis exile.")},
            {"k": ("Le Parlement arabe", "The Arab Parliament"), "h": ("Consultatif", "Advisory"), "p": ("Des élus désignés par les parlements nationaux, sans pouvoir législatif.", "Members appointed by national parliaments, without legislative power.")},
            {"k": ("Le traité de défense commune", "The Joint Defence Treaty"), "h": ("1950", "1950"), "p": ("Il prévoit une assistance mutuelle en cas d'agression, rarement appliquée.", "It provides for mutual assistance against aggression, rarely applied.")},
        ],
        "callout": ("Une décision prise à la majorité ne s'impose qu'aux États qui l'ont votée : c'est pourquoi les divisions entre membres paralysent souvent la Ligue.", "A majority decision binds only the states that voted for it: that is why divisions between members often paralyse the League."),
        "src": [("Pacte de la Ligue des États arabes", "https://avalon.law.yale.edu/20th_century/arableag.asp"), ("Wikipédia, Ligue arabe", "https://en.wikipedia.org/wiki/Arab_League")],
    },
    "gov": {
        "intro": ("La direction de la Ligue au 8 décembre 2026.", "The League's leadership on 8 December 2026."),
        "people": [
            {"role": ("Secrétaire général de la Ligue arabe", "Secretary-General of the Arab League"), "name": "Nabil Fahmy", "photo": "Nabil Fahmy",
             "text": ("Ministre égyptien des Affaires étrangères de 2013 à 2014 et ancien ambassadeur aux États-Unis.", "Egypt's foreign minister from 2013 to 2014 and a former ambassador to the United States."),
             "facts": [(("En fonction depuis", "In office since"), ("1er juillet 2026", "1 July 2026"))]},
            {"role": ("Ancien secrétaire général", "Former Secretary-General"), "name": "Ahmed Aboul Gheit", "photo": "Ahmed Aboul Gheit",
             "text": ("Deux mandats, de 2016 à 2026.", "Two terms, from 2016 to 2026."),
             "facts": []},
        ],
        "src": [("Africanews, juin 2026", "https://www.africanews.com/2026/06/22/arab-league-confirms-egyptian-diplomat-nabil-fahmy-as-secretary-general/")],
    },
    "parties": {
        "intro": ("Les membres, par date d'entrée.", "Members, by date of accession."),
        "list": [
            (("Fondateurs, 1945", "Founders, 1945"), "", ("7 États", "7 states"), ("Égypte, Irak, Jordanie, Liban, Arabie saoudite, Syrie, Yémen.", "Egypt, Iraq, Jordan, Lebanon, Saudi Arabia, Syria, Yemen.")),
            (("Maghreb", "Maghreb"), "", ("1953-1974", "1953-1974"), ("Libye, Soudan, Tunisie, Maroc, Algérie, Mauritanie.", "Libya, Sudan, Tunisia, Morocco, Algeria, Mauritania.")),
            (("Golfe", "Gulf"), "", ("1961-1971", "1961-1971"), ("Koweït, Bahreïn, Qatar, Oman, Émirats arabes unis.", "Kuwait, Bahrain, Qatar, Oman, United Arab Emirates.")),
            (("Palestine", "Palestine"), ("OLP", "PLO"), ("1976", "1976"), ("Membre à part entière, représentée par l'OLP.", "Full member, represented by the PLO.")),
            (("Derniers entrants", "Latest members"), "", ("1974-1993", "1974-1993"), ("Somalie (1974), Djibouti (1977), Comores (1993).", "Somalia (1974), Djibouti (1977), Comoros (1993).")),
        ],
        "src": [("Wikipédia, États membres", "https://en.wikipedia.org/wiki/Member_states_of_the_Arab_League")],
    },
    "elections": {
        "intro": ("Le secrétaire général est désigné par le Conseil.", "The Secretary-General is appointed by the Council."),
        "list": [
            {"k": ("Désignation de Nabil Fahmy, 2026", "Nabil Fahmy's appointment, 2026"), "h": ("Le candidat de l'Égypte", "Egypt's candidate"),
             "p": ("Choisi par consensus des ministres en mars, confirmé à Amman le 22 juin, il a pris ses fonctions le 1er juillet pour cinq ans.", "Chosen by ministerial consensus in March, confirmed in Amman on 22 June, he took office on 1 July for five years."),
             "src": [("L'Orient-Le Jour, juin 2026", "https://today.lorientlejour.com/article/1539015/arab-league-confirms-egyptian-diplomat-nabil-fahmy-as-secretary-general"), ("Al Arabiya", "https://english.alarabiya.net/News/middle-east/2026/03/29/nabil-fahmy-named-arab-league-chief-by-consensus-succeeding-aboul-gheit")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Gaza et la Palestine", "Gaza and Palestine"), ("La Ligue soutient un État palestinien et rejette le déplacement des Gazaouis, mais ses membres divergent sur Israël.", "The League backs a Palestinian state and rejects displacing Gazans, but its members differ on Israel.")),
            (("La Syrie", "Syria"), ("Suspendue de 2011 à 2023, réintégrée avant la chute d'Assad ; la Ligue accompagne désormais la transition.", "Suspended from 2011 to 2023, readmitted before Assad's fall; the League now supports the transition.")),
            (("Le Soudan, le Yémen, la Libye", "Sudan, Yemen, Libya"), ("Des guerres où des membres soutiennent des camps opposés.", "Wars in which members back opposing sides.")),
            (("L'efficacité", "Effectiveness"), ("Les grandes décisions se prennent souvent ailleurs, entre l'Arabie saoudite, l'Égypte, le Qatar et les Émirats.", "Big decisions are often taken elsewhere, between Saudi Arabia, Egypt, Qatar and the UAE.")),
        ],
        "src": [("The National, juin 2026", "https://www.thenationalnews.com/news/mena/2026/06/23/nabil-fahmy-appointed-arab-league-chief-amid-regional-distrust/")],
    },
    "history": [
        ("1945", ("Pacte du Caire : naissance de la Ligue.", "Cairo Pact: the League is born.")),
        ("1948", ("Première guerre israélo-arabe.", "First Arab-Israeli war.")),
        ("1967", ("Sommet de Khartoum et ses « trois non » à Israël.", "Khartoum summit and its “three noes” to Israel.")),
        ("1979", ("L'Égypte est suspendue après la paix avec Israël ; le siège part à Tunis.", "Egypt suspended after peace with Israel; the headquarters moves to Tunis.")),
        ("1990", ("Retour au Caire ; invasion du Koweït par l'Irak.", "Return to Cairo; Iraq invades Kuwait.")),
        ("2002", ("Initiative de paix arabe de Beyrouth.", "Arab Peace Initiative in Beirut.")),
        ("2011", ("Suspension de la Syrie ; soutien à la zone d'exclusion aérienne en Libye.", "Syria suspended; support for a no-fly zone over Libya.")),
        ("2023", ("Retour de la Syrie.", "Syria returns.")),
    ],
    "lexicon": [
        (("Initiative de paix arabe", "Arab Peace Initiative"), ("Proposition de 2002 : normalisation avec Israël contre un retrait aux frontières de 1967 et un État palestinien.", "A 2002 proposal: normalisation with Israel in exchange for withdrawal to the 1967 lines and a Palestinian state.")),
        (("Sommet", "Summit"), ("Réunion annuelle du Conseil au niveau des chefs d'État.", "The Council's annual meeting at head-of-state level.")),
    ],
    "sources": [
        (("Ligue des États arabes, site officiel", "League of Arab States, official site"), "http://www.leagueofarabstates.net/"),
        (("Pacte de la Ligue (Avalon Project)", "Pact of the League (Avalon Project)"), "https://avalon.law.yale.edu/20th_century/arableag.asp"),
        (("Wikipédia : Ligue arabe", "Wikipedia: Arab League"), "https://en.wikipedia.org/wiki/Arab_League"),
    ],
}
