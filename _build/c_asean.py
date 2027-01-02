"""Archè · ASEAN. Vérifié le 8 décembre 2026."""
from common import ISSUES_I
from c_g7 import S
from c_regorgs_common import D8, REG

ASEAN = {
    "name": ("ASEAN", "ASEAN"),
    "date": D8,
    "region": REG,
    "own_titles": True,
    "desc": ("L'ASEAN en clair : onze pays d'Asie du Sud-Est, l'entrée du Timor oriental, la présidence philippine de 2026 et singapourienne de 2027, le consensus, la crise birmane et la mer de Chine méridionale. Archè, une création Stoicism.",
             "ASEAN explained: eleven Southeast Asian countries, Timor-Leste's accession, the Philippine chairmanship in 2026 and Singapore's in 2027, consensus, the Myanmar crisis and the South China Sea. Archè, a Stoicism creation."),
    "flag": ["#0039a6", "#fcd116", "#0039a6"],
    "lead": ("L'Association des nations de l'Asie du Sud-Est réunit onze pays et près de 690 millions d'habitants. Elle fonctionne par consensus et refuse de s'ingérer dans les affaires intérieures de ses membres : la « méthode ASEAN ». Le Timor oriental en est devenu le onzième membre, et la présidence passe des Philippines à Singapour en 2027.",
             "The Association of Southeast Asian Nations brings together eleven countries and almost 690 million people. It works by consensus and refuses to interfere in its members' internal affairs: the “ASEAN way”. Timor-Leste has become its eleventh member, and the chair passes from the Philippines to Singapore in 2027."),
    "facts": [
        (("Nature", "Nature"), ("Organisation régionale", "Regional organisation"), ("Charte de l'ASEAN de 2007", "2007 ASEAN Charter")),
        (("Membres", "Members"), ("11 pays", "11 countries"), ("Le Timor oriental depuis octobre 2025", "Timor-Leste since October 2025")),
        (("Présidence 2026", "2026 chair"), ("Philippines", "Philippines"), ("Sommet de Manille, 15-17 novembre 2026", "Manila summit, 15-17 November 2026")),
        (("Présidence 2027", "2027 chair"), ("Singapour", "Singapore"), ("Depuis le 1er janvier 2027", "Since 1 January 2027")),
        (("Secrétaire général", "Secretary-General"), ("Kao Kim Hourn", "Kao Kim Hourn"), ("Cambodgien, depuis janvier 2023", "Cambodian, since January 2023")),
        (("Décisions", "Decisions"), ("Par consensus", "By consensus"), ("Principe de non-ingérence", "Non-interference principle")),
        (("Siège", "Headquarters"), ("Jakarta", "Jakarta"), ("Indonésie", "Indonesia")),
        (("Création", "Founded"), ("8 août 1967", "8 August 1967"), ("Déclaration de Bangkok, par cinq pays", "Bangkok Declaration, by five countries")),
    ],
    "sections": S(None, ("Les organes", "The bodies"), ("Sommets", "Summits")),
    "agenda": {
        "next": [
            {"d": ("2027", "2027"), "h": ("Sommets de Singapour", "Singapore summits"), "p": ("Deux sommets des dirigeants par an, en principe au printemps et à l'automne.", "Two leaders' summits a year, usually in spring and autumn.")},
        ],
        "next_src": [("The Star, novembre 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/24/asean-sec-gen-warns-of-renewed-thai-cambodian-clashes-backs-singapore-to-conclude-south-china-sea-pact")],
        "news": [
            {"d": ("1er janvier 2027", "1 January 2027"), "h": ("Singapour prend la présidence", "Singapore takes the chair"), "p": ("La cité-État succède aux Philippines. Elle veut notamment conclure le code de conduite en mer de Chine méridionale, négocié avec Pékin depuis plus de vingt ans.", "The city-state succeeds the Philippines. It wants notably to conclude the South China Sea code of conduct, negotiated with Beijing for over twenty years.")},
            {"d": ("15-17 novembre 2026", "15-17 November 2026"), "h": ("49e sommet à Manille", "49th summit in Manila"), "p": ("Premier sommet avec un emblème mis à jour pour onze membres ; Lula et Mark Carney y sont invités, un sommet spécial avec Donald Trump est prévu le 17.", "First summit with an updated emblem for eleven members; Lula and Mark Carney attend as guests, and a special summit with Donald Trump is planned for the 17th.")},
            {"d": ("11 novembre 2026", "11 November 2026"), "h": ("La Charte modifiée entre en vigueur", "The amended Charter enters into force"), "p": ("Le protocole de Cebu inscrit officiellement le Timor oriental comme onzième membre.", "The Cebu Protocol formally records Timor-Leste as the eleventh member.")},
            {"d": ("Janvier 2026", "January 2026"), "h": ("Pas de reconnaissance des élections birmanes", "No recognition of Myanmar's elections"), "p": ("La présidence philippine indique que l'ASEAN ne reconnaît pas les élections organisées par la junte, qui excluaient les principaux partis d'opposition.", "The Philippine chair says ASEAN does not recognise the elections held by the junta, which excluded the main opposition parties.")},
        ],
        "src": [("ASEAN, déclaration de la présidence, novembre 2026", "https://asean.org/wp-content/uploads/2026/11/Final-Chairs-Statement-of-the-49th-ASEAN-Summit-15-November-2026.pdf"), ("Al Jazeera, novembre 2026", "https://aljazeera.com/news/2026/11/15/asean-summit-whos-attending-and-whats-at-stake"),
                ("The Star, janvier 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/01/30/asean-does-not-recognise-myanmar039s-elections-which-the-military-backed-party-claims-to-have-won-says-the-philippines")],
    },
    "regime": {
        "intro": ("Une organisation légère : pas de commission supranationale, pas de parlement, des décisions prises par les gouvernements.", "A light organisation: no supranational commission, no parliament, decisions taken by governments."),
        "cards": [
            {"k": ("Le sommet", "The summit"), "h": ("Les dirigeants", "The leaders"), "p": ("L'organe suprême, réuni deux fois par an par le pays qui préside.", "The supreme body, convened twice a year by the chair country.")},
            {"k": ("La présidence", "The chair"), "h": ("Un an, par ordre alphabétique", "One year, in alphabetical order"), "p": ("Chaque pays préside à tour de rôle selon son nom en anglais ; il fixe les priorités de l'année.", "Each country chairs in turn by its English name; it sets the year's priorities.")},
            {"k": ("Les trois communautés", "The three communities"), "h": ("Politique, économie, société", "Politics, economy, society"), "p": ("Chacune a ses conseils de ministres et ses plans d'action.", "Each has its own ministerial councils and action plans.")},
            {"k": ("Le secrétariat", "The Secretariat"), "h": ("À Jakarta", "In Jakarta"), "p": ("Dirigé par un secrétaire général nommé pour cinq ans, sans pouvoir de décision.", "Led by a Secretary-General appointed for five years, without decision-making power.")},
        ],
        "callout": ("Le consensus et la non-ingérence protègent la souveraineté de chacun, mais empêchent l'ASEAN de sanctionner un membre, comme la Birmanie après le coup d'État de 2021.", "Consensus and non-interference protect each member's sovereignty, but prevent ASEAN from sanctioning a member, such as Myanmar after the 2021 coup."),
        "src": [("Charte de l'ASEAN", "https://asean.org/asean-charter/"), ("ASEAN", "https://asean.org/")],
    },
    "gov": {
        "intro": ("La direction de l'ASEAN au 8 décembre 2026.", "ASEAN's leadership on 8 December 2026."),
        "people": [
            {"role": ("Secrétaire général de l'ASEAN", "ASEAN Secretary-General"), "name": "Kao Kim Hourn", "photo": "Kao Kim Hourn",
             "text": ("Diplomate cambodgien. En novembre 2026, il juge les efforts sur la Birmanie en deçà des attentes et défend un « engagement calibré » avec la junte.", "Cambodian diplomat. In November 2026, he judged efforts on Myanmar to have fallen short and defended “calibrated engagement” with the junta."),
             "facts": [(("En fonction depuis", "In office since"), ("1er janvier 2023", "1 January 2023"))]},
            {"role": ("Présidence 2027", "2027 chair"), "name": "Lawrence Wong", "photo": "Lawrence Wong",
             "text": ("Premier ministre de Singapour. Il succède à Ferdinand Marcos Jr., qui avait accueilli le sommet de Manille en novembre 2026.", "Prime Minister of Singapore. He succeeds Ferdinand Marcos Jr., who hosted the Manila summit in November 2026."),
             "facts": []},
        ],
        "src": [("ASEAN, secrétaire général", "https://asean.org/2026/01/09/"), ("The Star, novembre 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/24/asean-sec-gen-warns-of-renewed-thai-cambodian-clashes-backs-singapore-to-conclude-south-china-sea-pact")],
    },
    "parties": {
        "intro": ("Les membres et les grands accords.", "The members and the main agreements."),
        "list": [
            (("Fondateurs, 1967", "Founders, 1967"), "", ("5 pays", "5 countries"), ("Indonésie, Malaisie, Philippines, Singapour, Thaïlande.", "Indonesia, Malaysia, Philippines, Singapore, Thailand.")),
            (("Élargissements", "Enlargements"), "", ("1984-1999", "1984-1999"), ("Brunei (1984), Vietnam (1995), Laos et Birmanie (1997), Cambodge (1999).", "Brunei (1984), Vietnam (1995), Laos and Myanmar (1997), Cambodia (1999).")),
            (("Timor oriental", "Timor-Leste"), "", ("2025", "2025"), ("Onzième membre, admis au sommet de Kuala Lumpur en octobre 2025.", "Eleventh member, admitted at the Kuala Lumpur summit in October 2025.")),
            (("Zone de libre-échange de l'ASEAN", "ASEAN Free Trade Area"), ("AFTA", "AFTA"), ("Commerce", "Trade"), ("Droits de douane quasi supprimés entre membres.", "Tariffs between members almost eliminated.")),
            (("Partenariat économique régional global", "Regional Comprehensive Economic Partnership"), ("RCEP", "RCEP"), ("Commerce", "Trade"), ("Avec la Chine, le Japon, la Corée du Sud, l'Australie et la Nouvelle-Zélande : la plus grande zone de libre-échange du monde.", "With China, Japan, South Korea, Australia and New Zealand: the world's largest free trade area.")),
        ],
        "src": [("ASEAN, États membres", "https://asean.org/member-states/")],
    },
    "elections": {
        "intro": ("Les grands rendez-vous de 2026.", "The main meetings of 2026."),
        "list": [
            {"k": ("48e sommet, mai 2026", "48th summit, May 2026"), "h": ("Première étape de la présidence philippine", "First stage of the Philippine chair"),
             "p": ("Premier sommet des dirigeants organisé par les Philippines, qui ont pris la présidence à la place de la Birmanie.", "The first leaders' summit hosted by the Philippines, which took the chair in place of Myanmar."),
             "src": [("ASEAN", "https://asean.org/wp-content/uploads/2026/05/FINAL-Chairs-Statement-of-the-48th-ASEAN-Summit-as-of-09-May-2026-1200H.pdf")]},
            {"k": ("49e sommet, Manille, novembre 2026", "49th summit, Manila, November 2026"), "h": ("Passation à Singapour", "Handover to Singapore"),
             "p": ("La présidence philippine annonce 14 des 19 priorités économiques réalisées.", "The Philippine chair reports 14 of its 19 economic priorities delivered."),
             "src": [("ASEAN", "https://asean.org/wp-content/uploads/2026/11/Final-Chairs-Statement-of-the-49th-ASEAN-Summit-15-November-2026.pdf")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La Birmanie", "Myanmar"), ("Le « consensus en cinq points » de 2021 n'est pas appliqué ; les dirigeants de la junte restent exclus des sommets.", "The 2021 “five-point consensus” is not being implemented; junta leaders remain barred from summits.")),
            (("La mer de Chine méridionale", "The South China Sea"), ("Les Philippines, le Vietnam ou la Malaisie contestent les revendications de Pékin.", "The Philippines, Vietnam and Malaysia dispute Beijing's claims.")),
            (("Thaïlande et Cambodge", "Thailand and Cambodia"), ("Après les affrontements frontaliers de 2025, le secrétaire général met en garde contre une reprise des combats.", "After the 2025 border clashes, the Secretary-General warns of renewed fighting.")),
            (("Entre Chine et États-Unis", "Between China and the United States"), ("Les membres refusent de choisir un camp, sous la pression des droits de douane américains.", "Members refuse to pick a side, under pressure from US tariffs.")),
        ],
        "src": [("The Star, novembre 2026", "https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/24/asean-sec-gen-warns-of-renewed-thai-cambodian-clashes-backs-singapore-to-conclude-south-china-sea-pact")],
    },
    "history": [
        ("1967", ("Déclaration de Bangkok : naissance de l'ASEAN.", "Bangkok Declaration: ASEAN is born.")),
        ("1976", ("Traité d'amitié et de coopération, premier sommet à Bali.", "Treaty of Amity and Cooperation, first summit in Bali.")),
        ("1992", ("Lancement de la zone de libre-échange.", "Free trade area launched.")),
        ("1999", ("Entrée du Cambodge : l'ASEAN compte dix membres.", "Cambodia joins: ASEAN has ten members.")),
        ("2007", ("Adoption de la Charte de l'ASEAN.", "ASEAN Charter adopted.")),
        ("2015", ("Création de la Communauté de l'ASEAN.", "ASEAN Community established.")),
        ("2021", ("Coup d'État en Birmanie ; consensus en cinq points.", "Coup in Myanmar; five-point consensus.")),
        ("2025", ("Le Timor oriental devient le onzième membre.", "Timor-Leste becomes the eleventh member.")),
    ],
    "lexicon": [
        (("Méthode ASEAN", "ASEAN way"), ("Consensus, discrétion et non-ingérence.", "Consensus, discretion and non-interference.")),
        (("Centralité de l'ASEAN", "ASEAN centrality"), ("L'idée que l'ASEAN doit rester au cœur de l'architecture régionale.", "The idea that ASEAN should stay at the heart of the regional architecture.")),
        (("Consensus en cinq points", "Five-point consensus"), ("Plan de sortie de crise pour la Birmanie, adopté en avril 2021.", "A plan to end Myanmar's crisis, adopted in April 2021.")),
    ],
    "sources": [
        (("ASEAN, site officiel", "ASEAN, official site"), "https://asean.org/"),
        (("Al Jazeera, sommet de Manille", "Al Jazeera, Manila summit"), "https://aljazeera.com/news/2026/11/15/asean-summit-whos-attending-and-whats-at-stake"),
        (("Wikipédia : ASEAN", "Wikipedia: ASEAN"), "https://en.wikipedia.org/wiki/ASEAN"),
    ],
}
