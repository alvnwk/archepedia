"""Archè · Cédéao / ECOWAS. Vérifié le 12 décembre 2026."""
from common import ISSUES_I
from c_g7 import S
from c_regorgs_common import D8, REG

ECOWAS = {
    "name": ("Cédéao", "ECOWAS"),
    "date": ('12 décembre 2026', '12 December 2026'),
    "region": REG,
    "own_titles": True,
    "desc": ("La Cédéao en clair : 12 États d'Afrique de l'Ouest après le départ du Mali, du Burkina Faso et du Niger, la présidence du Sénégalais Bassirou Diomaye Faye, la Commission du général Birame Diop, la monnaie Eco et la force antiterroriste. Archè, une création Stoicism.",
             "ECOWAS explained: 12 West African states after the departure of Mali, Burkina Faso and Niger, the chairmanship of Senegal's Bassirou Diomaye Faye, General Birame Diop's Commission, the Eco currency and the counter-terrorism force. Archè, a Stoicism creation."),
    "flag": ["#1f6f3a", "#f6c700", "#1f6f3a"],
    "lead": ("La Communauté économique des États de l'Afrique de l'Ouest est née à Lagos en 1975 pour bâtir un marché commun. Elle a obtenu la libre circulation des personnes, s'est dotée de règles contre les coups d'État et est intervenue militairement au Liberia, en Sierra Leone ou en Gambie. Elle sort affaiblie du départ des trois régimes militaires du Sahel, effectif en janvier 2025, et compte désormais 12 membres.",
             "The Economic Community of West African States was born in Lagos in 1975 to build a common market. It achieved free movement of people, adopted rules against coups and intervened militarily in Liberia, Sierra Leone and the Gambia. It has been weakened by the departure of the three Sahel military regimes, effective in January 2025, and now has 12 members."),
    "facts": [
        (("Nature", "Nature"), ("Communauté économique régionale", "Regional economic community"), ("Traité de Lagos, 1975, révisé en 1993", "Treaty of Lagos, 1975, revised in 1993")),
        (("Membres", "Members"), ("12 États", "12 states"), ("Après le départ du Mali, du Burkina Faso et du Niger", "After Mali, Burkina Faso and Niger left")),
        (("Président de la Conférence", "Chair of the Authority"), ("Bassirou Diomaye Faye", "Bassirou Diomaye Faye"), ("Président du Sénégal, depuis juillet 2026", "President of Senegal, since July 2026")),
        (("Président de la Commission", "Commission President"), ("Birame Diop", "Birame Diop"), ("Général sénégalais, depuis le 1er septembre 2026", "Senegalese general, since 1 September 2026")),
        (("Siège", "Headquarters"), ("Abuja", "Abuja"), ("Nigeria", "Nigeria")),
        (("Création", "Founded"), ("28 mai 1975", "28 May 1975"), ("À Lagos", "In Lagos")),
        (("Monnaie commune", "Single currency"), ("Eco", "Eco"), ("Objectif réaffirmé pour 2027", "Target reaffirmed for 2027")),
        (("Habitants", "Population"), ("Environ 350 millions", "About 350 million"), ("Dont plus de la moitié au Nigeria", "More than half in Nigeria")),
    ],
    "sections": S(None, ("Les organes", "The bodies"), ("Sommets et nominations", "Summits and appointments")),
    "agenda": {
        "next": [
            {"d": ("30 juin 2027", "30 June 2027"), "h": ("Fin du mandat du négociateur avec l'AES", "Mandate of the chief negotiator with the AES ends"), "p": ("Le sommet d'Abuja a prolongé jusqu'à cette date les discussions avec les trois pays sahéliens sortis de l'organisation.", "The Abuja summit extended the talks with the three Sahel countries that left the organisation until this date.")},
            {"d": ("Juillet 2027", "July 2027"), "h": ("Force antiterroriste", "Counter-terrorism force"), "p": ("Échéance fixée pour une première brigade, revue à 1 650 soldats.", "Deadline set for a first brigade, revised to 1,650 troops.")},
        ],
        "next_src": [("Cédéao, communiqué final, juillet 2026", "https://www.ecowas.int/wp-content/uploads/2026/07/Final-Communique_-ENG.pdf")],
        "news": [
            {"d": ("13 décembre 2026", "13 December 2026"), "h": ("70e sommet à Abuja", "70th summit in Abuja"), "p": ("Les chefs d'État veulent une brigade antiterroriste opérationnelle d'ici à mi-2027, poursuivent les discussions avec l'AES et maintiennent la suspension de la Guinée-Bissau.", "Heads of state want an operational counter-terrorism brigade by mid-2027, continue talks with the AES and keep Guinea-Bissau suspended."), "hot": True},
            {"d": ("Novembre 2026", "November 2026"), "h": ("Guinée-Bissau : élections reportées", "Guinea-Bissau: elections postponed"), "p": ("Le scrutin prévu le 6 décembre 2026 n'a pas eu lieu. Selon un décret rapporté par la presse, la junte l'a repoussé au 26 novembre 2028, invoquant le manque de moyens. La Cédéao réclamait une transition courte.", "The vote planned for 6 December 2026 did not take place. According to a decree reported in the press, the junta pushed it back to 26 November 2028, citing a lack of resources. ECOWAS had called for a short transition.")},
            {"d": ("1er septembre 2026", "1 September 2026"), "h": ("Birame Diop prend la tête de la Commission", "Birame Diop heads the Commission"), "p": ("L'ancien ministre sénégalais des Forces armées succède au Gambien Omar Alieu Touray.", "Senegal's former armed forces minister succeeds Gambia's Omar Alieu Touray.")},
            {"d": ("19 juillet 2026", "19 July 2026"), "h": ("Bassirou Diomaye Faye président en exercice", "Bassirou Diomaye Faye becomes chair"), "p": ("Le 69e sommet, en Sierra Leone, élit le président sénégalais, qui succède à Julius Maada Bio.", "The 69th summit, in Sierra Leone, elects the Senegalese president, succeeding Julius Maada Bio."), "hot": True},
            {"d": ("14 décembre 2025", "14 December 2025"), "h": ("Sommet d'Abuja", "Abuja summit"), "p": ("Les chefs d'État condamnent le coup d'État en Guinée-Bissau et suspendent le pays des organes de décision.", "Heads of state condemn the coup in Guinea-Bissau and suspend the country from decision-making bodies.")},
        ],
        "src": [("Cédéao, communiqué final", "https://www.ecowas.int/wp-content/uploads/2026/12/FR_-Corr-Final-Communique_-ABUJA_VS.01.14.12.26@00H50.pdf"), ('IOL, 27 novembre 2026', 'https://iol.co.za/news/brics/2026-11-27-guinea-bissaus-junta-pushes-elections-to-2028-tripling-its-own-transition/'), ("AllAfrica, juillet 2026", "https://allafrica.com/stories/202607220080.html"), ("ISS, rapport CPS", "https://issafrica.org/pscreport/psc-insights/can-the-incoming-ecowas-commission-reclaim-regional-relevance"),
                ("AllAfrica, décembre 2025", "https://allafrica.com/stories/202512160085.html")],
    },
    "regime": {
        "intro": ("Une communauté d'États qui a délégué quelques pouvoirs à des institutions communes.", "A community of states that has delegated some powers to common institutions."),
        "cards": [
            {"k": ("La Conférence des chefs d'État", "The Authority of Heads of State"), "h": ("L'organe suprême", "The supreme body"), "p": ("Elle se réunit deux fois par an et élit pour un an son président en exercice.", "It meets twice a year and elects its chair for one year.")},
            {"k": ("La Commission", "The Commission"), "h": ("À Abuja", "In Abuja"), "p": ("Un président et des commissaires, répartis entre les États, pour quatre ans.", "A president and commissioners, shared out among states, for four years.")},
            {"k": ("La Cour de justice", "The Court of Justice"), "h": ("Droits de l'homme", "Human rights"), "p": ("Les citoyens peuvent la saisir directement pour violation de leurs droits.", "Citizens can bring cases directly for violations of their rights.")},
            {"k": ("Le Parlement", "The Parliament"), "h": ("Consultatif", "Advisory"), "p": ("Des élus désignés par les parlements nationaux.", "Members appointed by national parliaments.")},
            {"k": ("Le protocole de 2001", "The 2001 Protocol"), "h": ("Démocratie", "Democracy"), "p": ("Il interdit les prises de pouvoir anticonstitutionnelles et prévoit des sanctions.", "It bans unconstitutional seizures of power and provides for sanctions.")},
        ],
        "callout": ("Huit membres partagent déjà une monnaie, le franc CFA d'Afrique de l'Ouest ; l'Eco doit un jour réunir toute la Communauté, mais l'échéance a été repoussée plusieurs fois.", "Eight members already share a currency, the West African CFA franc; the Eco is meant one day to cover the whole Community, but the deadline has been postponed several times."),
        "src": [("Cédéao, institutions", "https://www.ecowas.int/institutions/"), ("Wikipédia, Cédéao", "https://en.wikipedia.org/wiki/Economic_Community_of_West_African_States")],
    },
    "gov": {
        "intro": ("La direction de la Communauté au 8 décembre 2026.", "The Community's leadership on 8 December 2026."),
        "people": [
            {"role": ("Président en exercice de la Cédéao", "Chair of ECOWAS"), "name": "Bassirou Diomaye Faye", "photo": "Bassirou Diomaye Faye",
             "text": ("Président du Sénégal depuis avril 2024.", "President of Senegal since April 2024."),
             "facts": [(("Élu", "Elected"), ("19 juillet 2026", "19 July 2026"))]},
            {"role": ("Président de la Commission de la Cédéao", "President of the ECOWAS Commission"), "name": "Birame Diop", "photo": "Birame Diop",
             "text": ("Général, ancien chef d'état-major de l'armée de l'air et ministre des Forces armées du Sénégal.", "General, former air force chief of staff and Senegal's armed forces minister."),
             "facts": [(("En fonction depuis", "In office since"), ("1er septembre 2026", "1 September 2026"))]},
        ],
        "src": [("Guardian Nigeria", "https://guardian.ng/?p=2883643")],
    },
    "parties": {
        "intro": ("Les 12 membres, par langue officielle.", "The 12 members, by official language."),
        "list": [
            (("Francophones", "French-speaking"), "", ("5 États", "5 states"), ("Bénin, Côte d'Ivoire, Guinée, Sénégal, Togo.", "Benin, Côte d'Ivoire, Guinea, Senegal, Togo.")),
            (("Anglophones", "English-speaking"), "", ("5 États", "5 states"), ("Gambie, Ghana, Liberia, Nigeria, Sierra Leone.", "Gambia, Ghana, Liberia, Nigeria, Sierra Leone.")),
            (("Lusophones", "Portuguese-speaking"), "", ("2 États", "2 states"), ("Cap-Vert, Guinée-Bissau.", "Cape Verde, Guinea-Bissau.")),
            (("Partis", "Former members"), ("AES", "AES"), ("Depuis janvier 2025", "Since January 2025"), ("Mali, Burkina Faso, Niger ; la Mauritanie était partie en 2000.", "Mali, Burkina Faso, Niger; Mauritania left in 2000.")),
        ],
        "src": [("Cédéao, États membres", "https://www.ecowas.int/member-states/")],
    },
    "elections": {
        "intro": ("Les deux nominations de 2026.", "The two appointments of 2026."),
        "list": [
            {"k": ("Présidence de la Conférence, juillet 2026", "Chair of the Authority, July 2026"), "h": ("Le Sénégal", "Senegal"),
             "p": ("Élu au 69e sommet ordinaire, Bassirou Diomaye Faye succède au Sierra-Léonais Julius Maada Bio.", "Elected at the 69th ordinary summit, Bassirou Diomaye Faye succeeds Sierra Leone's Julius Maada Bio."),
             "src": [("Cédéao, communiqué final", "https://www.ecowas.int/wp-content/uploads/2026/07/Final-Communique_-ENG.pdf")]},
            {"k": ("Commission, septembre 2026", "Commission, September 2026"), "h": ("Le Sénégal aussi", "Senegal again"),
             "p": ("La présidence de la Commission revenait au Sénégal dans la répartition des postes ; le général Birame Diop prend ses fonctions le 1er septembre.", "The Commission presidency fell to Senegal in the share-out of posts; General Birame Diop took office on 1 September."),
             "src": [("ISS", "https://issafrica.org/pscreport/psc-insights/can-the-incoming-ecowas-commission-reclaim-regional-relevance")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le divorce avec l'AES", "The split with the AES"), ("Il faut redéfinir commerce, circulation des personnes et sécurité avec le Mali, le Burkina Faso et le Niger.", "Trade, movement of people and security must be redefined with Mali, Burkina Faso and Niger.")),
            (("Les coups d'État", "Coups"), ("Guinée-Bissau en 2025 : les sanctions ont montré leurs limites au Sahel.", "Guinea-Bissau in 2025: sanctions showed their limits in the Sahel.")),
            (("Le terrorisme", "Terrorism"), ("Les groupes djihadistes progressent vers les pays côtiers ; la force régionale peine à se financer.", "Jihadist groups are advancing towards coastal countries; the regional force struggles for funding.")),
            (("L'Eco", "The Eco"), ("Une monnaie unique sans cesse repoussée.", "A single currency repeatedly postponed.")),
        ],
        "src": [("ISS", "https://issafrica.org/pscreport/psc-insights/can-the-incoming-ecowas-commission-reclaim-regional-relevance")],
    },
    "history": [
        ("1975", ("Traité de Lagos.", "Treaty of Lagos.")),
        ("1979", ("Protocole sur la libre circulation des personnes.", "Protocol on free movement of persons.")),
        ("1990", ("Intervention de l'Ecomog au Liberia.", "Ecomog intervenes in Liberia.")),
        ("1993", ("Traité révisé de Cotonou.", "Revised Treaty of Cotonou.")),
        ("2001", ("Protocole sur la démocratie et la bonne gouvernance.", "Protocol on democracy and good governance.")),
        ("2017", ("Intervention en Gambie après le refus de Yahya Jammeh de quitter le pouvoir.", "Intervention in the Gambia after Yahya Jammeh refused to leave power.")),
        ("2023", ("Coup d'État au Niger ; sanctions et menace d'intervention.", "Coup in Niger; sanctions and threat of intervention.")),
        ("2025", ("Départ effectif du Mali, du Burkina Faso et du Niger.", "Mali, Burkina Faso and Niger formally leave.")),
    ],
    "lexicon": [
        (("Ecomog", "Ecomog"), ("Ancienne force d'interposition de la Cédéao.", "ECOWAS's former peacekeeping force.")),
        (("Eco", "Eco"), ("Projet de monnaie unique ouest-africaine.", "Planned West African single currency.")),
        (("UEMOA", "WAEMU"), ("Union des huit pays du franc CFA ouest-africain, distincte de la Cédéao.", "Union of the eight West African CFA franc countries, distinct from ECOWAS.")),
    ],
    "sources": [
        (("Cédéao, site officiel", "ECOWAS, official site"), "https://www.ecowas.int/"),
        (("ISS, rapports du CPS", "ISS, PSC reports"), "https://issafrica.org/pscreport"),
        (("Wikipédia : Cédéao", "Wikipedia: ECOWAS"), "https://en.wikipedia.org/wiki/Economic_Community_of_West_African_States"),
    ],
}
