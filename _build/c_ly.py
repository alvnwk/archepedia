"""Archè · Libye. Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs
from c_dz import NAF

D16 = ("16 décembre 2026", "16 December 2026")

LY = {
    "name": ("Libye", "Libya"),
    "date": D16,
    "region": NAF,
    "desc": ("La vie politique libyenne en clair : un pays divisé entre Tripoli et l'Est, le gouvernement d'Abdel Hamid Dbeibah, le Conseil présidentiel, le clan Haftar, les élections prévues en 2027 et les enjeux. Archè, une création Stoicism.",
             "Libyan politics explained: a country split between Tripoli and the east, Abdul Hamid Dbeibah's government, the Presidential Council, the Haftar family, the elections planned for 2027 and the issues. Archè, a Stoicism creation."),
    "flag": ["#e70013", "#000000", "#239e46"],
    "lead": ("La Libye est divisée depuis 2014 entre deux pouvoirs rivaux. À l'ouest, Tripoli abrite le gouvernement d'unité nationale d'Abdel Hamid Dbeibah, reconnu par l'ONU, et le Conseil présidentiel de Mohamed el-Menfi. À l'est et au sud, le gouvernement d'Oussama Hammad est soutenu par la Chambre des représentants, élue en 2014, et par l'Armée nationale libyenne, dont le maréchal Khalifa Haftar a cédé le commandement à son fils Saddam le 24 décembre 2026. Aucune élection nationale n'a eu lieu depuis 2014 : celles de décembre 2021 ont été annulées. Une feuille de route signée en juin 2026 prévoit une présidentielle et des législatives le 17 février 2027.",
             "Libya has been split between two rival authorities since 2014. In the west, Tripoli hosts Abdul Hamid Dbeibah's UN-recognised Government of National Unity and Mohamed al-Menfi's Presidential Council. In the east and south, Osama Hammad's government is backed by the House of Representatives, elected in 2014, and by the Libyan National Army, whose command Field Marshal Khalifa Haftar handed to his son Saddam on 24 December 2026. No national election has been held since 2014: the vote planned for December 2021 was cancelled. A roadmap signed in June 2026 sets presidential and parliamentary elections for 17 February 2027."),
    "facts": [
        (("Régime", "System"), ("Transition, pouvoirs rivaux", "Transition, rival authorities"), ("Déclaration constitutionnelle de 2011 ; pas de Constitution définitive", "2011 Constitutional Declaration; no permanent constitution")),
        (("Conseil présidentiel", "Presidential Council"), ("Mohamed el-Menfi", "Mohamed al-Menfi"), ("Chef de l'État collégial depuis mars 2021", "Collective head of state since March 2021")),
        (("Gouvernement de Tripoli", "Tripoli government"), ("Abdel Hamid Dbeibah", "Abdul Hamid Dbeibah"), ("Gouvernement d'unité nationale, depuis mars 2021, reconnu par l'ONU", "Government of National Unity, since March 2021, UN-recognised")),
        (("Gouvernement de l'Est", "Eastern government"), ("Oussama Hammad", "Osama Hammad"), ("Gouvernement de stabilité nationale, depuis mai 2023", "Government of National Stability, since May 2023")),
        (("Armée de l'Est", "Eastern army"), ("Saddam Haftar", "Saddam Haftar"), ("Commandant de l'Armée nationale libyenne depuis décembre 2026", "Commander of the Libyan National Army since December 2026")),
        (("Prochaines élections", "Next elections"), ("17 février 2027", "17 February 2027"), ("Présidentielle et législatives, selon la feuille de route de juin 2026", "Presidential and parliamentary, under the June 2026 roadmap")),
        (("Capitale", "Capital"), ("Tripoli", "Tripoli"), ("Environ 7 millions d'habitants ; premières réserves de pétrole d'Afrique", "About 7 million people; Africa's largest oil reserves")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("17 février 2027", "17 February 2027"), "h": ("Présidentielle et législatives", "Presidential and parliamentary elections"), "p": ("Date retenue par la feuille de route signée en juin 2026 par les chefs de la Chambre des représentants, du Conseil présidentiel et du Haut Conseil d'État. Sa tenue dépend d'un accord sur les lois électorales et sur un gouvernement unifié.", "The date set by the roadmap signed in June 2026 by the heads of the House of Representatives, the Presidential Council and the High Council of State. Whether it happens depends on agreement over the electoral laws and a unified government.")},
        ],
        "next_src": [("The Arab Weekly", "https://thearabweekly.com/libyas-rival-leaders-agree-roadmap-presidential-parliamentary-elections-2027"), ("Mission d'appui des Nations unies en Libye", "https://unsmil.unmissions.org/")],
        "news": [
            {"d": ("24 décembre 2026", "24 December 2026"), "h": ("Khalifa Haftar cède le commandement à son fils", "Khalifa Haftar hands command to his son"), "p": ("Le maréchal, 83 ans, confie l'Armée nationale libyenne à Saddam Haftar, nommé par la Chambre des représentants. Les autorités de Tripoli rejettent cette nomination.", "The field marshal, 83, hands the Libyan National Army to Saddam Haftar, appointed by the House of Representatives. The Tripoli authorities reject the appointment."), "hot": True},
            {"d": ("Fin novembre 2026", "Late November 2026"), "h": ("Haftar reçu à Ankara", "Haftar received in Ankara"), "p": ("Le président turc Recep Tayyip Erdoğan, longtemps allié de Tripoli, reçoit le maréchal Haftar, signe du rapprochement entre la Turquie et l'Est libyen.", "Turkish President Recep Tayyip Erdoğan, long an ally of Tripoli, receives Field Marshal Haftar, a sign of rapprochement between Turkey and eastern Libya.")},
            {"d": ("2026", "2026"), "h": ("Projet américain de partage du pouvoir", "US power-sharing proposal"), "p": ("Washington soutient un plan qui confierait la présidence d'un Conseil présidentiel unifié à Saddam Haftar, fils du maréchal ; Tripoli n'a pas donné son accord.", "Washington backs a plan that would give the chair of a unified Presidential Council to Saddam Haftar, the field marshal's son; Tripoli has not agreed.")},
            {"d": ("Juin 2026", "June 2026"), "h": ("Feuille de route électorale", "Electoral roadmap"), "p": ("Aguila Saleh, Mohamed el-Menfi et Mohamed Takala fixent les élections au 17 février 2027, sous l'égide de l'envoyée de l'ONU Hanna Tetteh.", "Aguila Saleh, Mohamed al-Menfi and Mohamed Takala set the elections for 17 February 2027, under the auspices of UN envoy Hanna Tetteh."), "hot": True},
        ],
        "src": [("Reuters / The Star, 25 décembre 2026", "https://www.thestar.com.my/news/world/2026/12/25/libya039s-khalifa-haftar-hands-command-over-divided-country039s-east-to-his-son"), ("Libya Observer", "https://libyaobserver.ly/news/haftar-hands-over-military-command-his-son-saddam"), ("Al Jazeera, 26 novembre 2026", "https://www.aljazeera.com/news/2026/11/26/turkiyes-erdogan-meets-libyas-haftar-in-ankara"), ("The Arab Weekly, Saddam Haftar", "https://thearabweekly.com/saddam-haftar-takes-centre-stage-international-push-unify-libya"), ("The New Arab", "https://www.newarab.com/news/divisions-deepen-within-libyas-authorities-threaten-us-plan"), ("Crisis Group, Libye", "https://www.crisisgroup.org/middle-east-north-africa/north-africa/libya")],
    },
    "regime": {
        "intro": ("Des institutions provisoires, partagées entre deux camps.", "Provisional institutions, split between two camps."),
        "cards": [
            {"k": ("Le Conseil présidentiel", "The Presidential Council"), "h": ("Chef de l'État collégial", "Collective head of state"), "p": ("Trois membres issus du forum de dialogue organisé par l'ONU en 2021, présidés par Mohamed el-Menfi.", "Three members chosen by the UN-led dialogue forum in 2021, chaired by Mohamed al-Menfi.")},
            {"k": ("La Chambre des représentants", "The House of Representatives"), "h": ("Parlement élu en 2014", "Parliament elected in 2014"), "p": ("Installée à Tobrouk puis Benghazi, elle soutient le gouvernement de l'Est et a retiré sa confiance à Dbeibah en 2021.", "Based in Tobruk and then Benghazi, it backs the eastern government and withdrew its confidence from Dbeibah in 2021.")},
            {"k": ("Le Haut Conseil d'État", "The High Council of State"), "h": ("Chambre consultative", "Advisory chamber"), "p": ("Issue de l'accord de Skhirat de 2015, siégeant à Tripoli ; son accord est nécessaire pour les lois électorales.", "Created by the 2015 Skhirat agreement and based in Tripoli; its agreement is needed for the electoral laws.")},
        ],
        "callout": ("Le pays reste sans Constitution définitive : un projet rédigé en 2017 n'a jamais été soumis à référendum.", "The country still has no permanent constitution: a draft written in 2017 was never put to a referendum."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Libya_2016"), ("Wikipédia, crise libyenne", "https://en.wikipedia.org/wiki/Libyan_crisis_(2011%E2%80%93present)")],
    },
    "gov": {
        "intro": ("Les principaux dirigeants des deux camps au 16 décembre 2026.", "The main leaders of both camps on 16 December 2026."),
        "people": [
            {"role": ("Premier ministre, Tripoli", "Prime Minister, Tripoli"), "name": "Abdul Hamid Dbeibah", "photo": "Abdul Hamid Dbeibah",
             "text": ("Homme d'affaires de Misrata, désigné par le forum de dialogue de l'ONU en 2021 ; il refuse de céder la place avant des élections.", "A businessman from Misrata, chosen by the UN dialogue forum in 2021; he refuses to step aside before elections are held."),
             "facts": [(("En fonction depuis", "In office since"), ("15 mars 2021", "15 March 2021"))]},
            {"role": ("Président du Conseil présidentiel", "Chair of the Presidential Council"), "name": "Mohamed al-Menfi", "photo": "Mohamed al-Menfi",
             "text": ("Ancien diplomate originaire de l'Est, il préside l'organe qui fait office de chef de l'État.", "A former diplomat from the east, he chairs the body that serves as head of state."),
             "facts": [(("En fonction depuis", "In office since"), ("15 mars 2021", "15 March 2021"))]},
            {"role": ("Commandant de l'Armée nationale libyenne", "Commander of the Libyan National Army"), "name": "Saddam Haftar",
             "text": ("Fils du maréchal Khalifa Haftar, qui contrôlait l'Est et le Sud et dont l'offensive contre Tripoli a échoué en 2020. Commandant adjoint depuis août 2025, il lui succède ; Tripoli conteste sa nomination.", "Son of Field Marshal Khalifa Haftar, who controlled the east and south and whose offensive on Tripoli failed in 2020. Deputy commander since August 2025, he succeeds him; Tripoli disputes his appointment."),
             "facts": [(("En fonction depuis", "In office since"), ("24 décembre 2026", "24 December 2026"))]},
            {"role": ("Premier ministre, Est", "Prime Minister, east"), "name": "Osama Hammad", "photo": "Osama Hammad",
             "text": ("Dirige le gouvernement désigné par la Chambre des représentants, non reconnu par l'ONU.", "Heads the government appointed by the House of Representatives, not recognised by the UN."),
             "facts": [(("En fonction depuis", "In office since"), ("Mai 2023", "May 2023"))]},
        ],
        "src": [("Wikipédia, gouvernement d'unité nationale", "https://en.wikipedia.org/wiki/Government_of_National_Unity_(Libya)"), ("Wikipédia, Khalifa Haftar", "https://en.wikipedia.org/wiki/Khalifa_Haftar")],
    },
    "parties": {
        "intro": ("La vie politique repose davantage sur des villes, des tribus et des groupes armés que sur des partis.", "Political life rests more on cities, tribes and armed groups than on parties."),
        "list": [
            (("Camp de Tripoli", "Tripoli camp"), "GUN", ("Ouest", "West"), ("Gouvernement d'unité nationale et milices alliées de Tripoli et Misrata.", "The Government of National Unity and allied militias from Tripoli and Misrata.")),
            (("Camp de l'Est", "Eastern camp"), "ANL", ("Est et Sud", "East and south"), ("Armée nationale libyenne, Chambre des représentants et gouvernement de stabilité nationale.", "The Libyan National Army, the House of Representatives and the Government of National Stability.")),
            (("Alliance des forces nationales", "National Forces Alliance"), "AFN", ("Libéral", "Liberal"), ("Arrivée en tête des élections de 2012.", "Came first in the 2012 election.")),
            (("Parti de la justice et de la construction", "Justice and Construction Party"), "PJC", ("Islamiste", "Islamist"), ("Proche des Frères musulmans.", "Close to the Muslim Brotherhood.")),
        ],
        "src": [("Wikipédia, partis politiques en Libye", "https://en.wikipedia.org/wiki/List_of_political_parties_in_Libya")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Présidentielle prévue le 24 décembre 2021", "Presidential election due 24 December 2021"), "h": ("Annulée", "Cancelled"),
             "p": ("Le scrutin est reporté sans date à deux jours de l'échéance, faute d'accord sur les candidatures, dont celles de Dbeibah, Haftar et Saïf al-Islam Kadhafi.", "The vote was postponed indefinitely two days before polling, for lack of agreement on candidates, including Dbeibah, Haftar and Saif al-Islam Gaddafi."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2021_Libyan_presidential_election")]},
            {"k": ("Législatives, 25 juin 2014", "Parliamentary, 25 June 2014"), "h": ("Élection de la Chambre des représentants", "House of Representatives elected"),
             "p": ("Participation de 18 % ; la contestation des résultats ouvre la division du pays en deux pouvoirs.", "18 % turnout; the dispute over the results opened the country's split into two authorities."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2014_Libyan_parliamentary_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'unification", "Reunification"), ("Former un seul gouvernement et une seule armée reste la condition des élections.", "Forming a single government and a single army remains the precondition for elections.")),
            (("Le pétrole", "Oil"), ("Il fournit l'essentiel des revenus ; les blocages de sites servent d'arme politique. L'objectif de 1,6 million de barils par jour n'a pas été atteint en 2026.", "It provides most revenue; blockades of oil sites are used as a political weapon. The target of 1.6 million barrels a day was not met in 2026.")),
            (("Les milices", "Militias"), ("Des groupes armés contrôlent des quartiers de Tripoli ; des affrontements ont eu lieu en 2025.", "Armed groups control districts of Tripoli; clashes broke out in 2025.")),
            (("Les migrations", "Migration"), ("Pays de transit vers l'Europe ; l'ONU dénonce les abus contre les migrants.", "A transit country towards Europe; the UN denounces abuses against migrants.")),
            (("Les puissances étrangères", "Foreign powers"), ("Turquie, Russie, Égypte, Émirats et États-Unis pèsent sur les deux camps.", "Turkey, Russia, Egypt, the UAE and the United States weigh on both camps.")),
        ],
        "src": [("Crisis Group", "https://www.crisisgroup.org/middle-east-north-africa/north-africa/libya"), ("Libya Herald", "https://libyaherald.com/")],
    },
    "history": [
        ("1951", ("Indépendance, sous le roi Idris.", "Independence, under King Idris.")),
        ("1969", ("Coup d'État de Mouammar Kadhafi.", "Muammar Gaddafi's coup.")),
        ("2011", ("Révolte, intervention de l'OTAN et mort de Kadhafi.", "Uprising, NATO intervention and Gaddafi's death.")),
        ("2012", ("Premières élections libres, pour le Congrès général national.", "First free elections, for the General National Congress.")),
        ("2014", ("Élection contestée et division entre l'Ouest et l'Est.", "Disputed election and split between west and east.")),
        ("2019", ("Offensive de Haftar sur Tripoli, repoussée en 2020.", "Haftar's offensive on Tripoli, pushed back in 2020.")),
        ("2021", ("Gouvernement d'unité nationale ; élections annulées en décembre.", "Government of National Unity; elections cancelled in December.")),
        ("2023", ("Inondations de Derna, plus de 4 000 morts.", "Derna floods, more than 4,000 dead.")),
    ],
    "lexicon": [
        (("ANL", "LNA"), ("Armée nationale libyenne, les forces de la famille Haftar, dans l'Est.", "Libyan National Army, the Haftar family's forces, in the east.")),
        (("Accord de Skhirat", "Skhirat Agreement"), ("Accord politique signé au Maroc en 2015 sous l'égide de l'ONU.", "A political agreement signed in Morocco in 2015 under UN auspices.")),
        (("MANUL", "UNSMIL"), ("Mission d'appui des Nations unies en Libye.", "United Nations Support Mission in Libya.")),
    ],
    "sources": [
        (("Mission d'appui des Nations unies en Libye", "United Nations Support Mission in Libya"), "https://unsmil.unmissions.org/"),
        (("Crisis Group, Libye", "Crisis Group, Libya"), "https://www.crisisgroup.org/middle-east-north-africa/north-africa/libya"),
        (("Libya Herald", "Libya Herald"), "https://libyaherald.com/"),
    ],
}
