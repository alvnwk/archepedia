"""Archè · Ghana. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_bf import WAF

D12 = ("12 décembre 2026", "12 December 2026")

GH = {
    "name": ("Ghana", "Ghana"),
    "date": D12,
    "region": WAF,
    "desc": ("La vie politique ghanéenne en clair : le président John Mahama (NDC), revenu au pouvoir en 2025, l'alternance avec le NPP, le Parlement, la lutte anticorruption et les enjeux. Archè, une création Nova Civic.",
             "Ghanaian politics explained: President John Mahama (NDC), back in power since 2025, the alternation with the NPP, parliament, the fight against corruption and the issues. Archè, a Nova Civic creation."),
    "flag": ["#ce1126", "#fcd116", "#006b3f"],
    "lead": ("Le Ghana est une république présidentielle et l'une des démocraties les plus stables d'Afrique de l'Ouest : depuis 1992, le pouvoir alterne pacifiquement entre deux grands partis. John Dramani Mahama, du Congrès national démocratique (NDC), déjà président de 2012 à 2017, a remporté l'élection du 7 décembre 2024 face au vice-président sortant Mahamudu Bawumia (NPP). En fonction depuis le 7 janvier 2025, il dispose d'une large majorité au Parlement.",
             "Ghana is a presidential republic and one of West Africa's most stable democracies: since 1992, power has passed peacefully between two big parties. John Dramani Mahama, of the National Democratic Congress (NDC), already president from 2012 to 2017, won the election of 7 December 2024 against outgoing vice president Mahamudu Bawumia (NPP). In office since 7 January 2025, he has a large majority in parliament."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1992 (IVe République)", "1992 constitution (Fourth Republic)")),
        (("Président", "President"), ("John Dramani Mahama (NDC)", "John Dramani Mahama (NDC)"), ("Depuis le 7 janvier 2025", "Since 7 January 2025")),
        (("Vice-présidente", "Vice President"), ("Jane Naana Opoku-Agyemang", "Jane Naana Opoku-Agyemang"), ("Première femme à ce poste", "The first woman in the post")),
        (("Parlement", "Parliament"), ("Une chambre, 276 sièges", "One chamber, 276 seats"), ("Majorité NDC de plus des deux tiers", "NDC majority of over two thirds")),
        (("Opposition", "Opposition"), ("Nouveau parti patriotique (NPP)", "New Patriotic Party (NPP)"), ("Au pouvoir de 2017 à 2025", "In power from 2017 to 2025")),
        (("Prochaines élections", "Next election"), ("Décembre 2028", "December 2028"), ("Présidentielle et législatives", "Presidential and parliamentary")),
        (("Capitale", "Capital"), ("Accra", "Accra"), ("Environ 35 millions d'habitants", "About 35 million people")),
        (("Économie", "Economy"), ("Or, cacao, pétrole", "Gold, cocoa, oil"), ("Sortie d'une grave crise de la dette (2022)", "Recovering from a severe debt crisis (2022)")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("7 décembre 2028", "7 December 2028"), "h": ("Élections générales", "General election"), "p": ("Président et députés. John Mahama, qui a déjà fait deux mandats (dont un incomplet), ne peut pas se représenter.", "President and MPs. John Mahama, who has already served two terms (one of them partial), cannot run again.")},
        ],
        "next_src": [("Commission électorale du Ghana", "https://ec.gov.gh/")],
        "news": [
            {"d": ("10 décembre 2026", "10 December 2026"), "h": ("Visite d'État au Burkina Faso", "State visit to Burkina Faso"), "p": ("Devant l'Assemblée législative de transition à Ouagadougou, Mahama appelle les anciennes puissances coloniales à revoir leurs relations avec l'Afrique ; accords sur le rail et la sécurité.", "Addressing the transitional legislative assembly in Ouagadougou, Mahama calls on former colonial powers to rethink their relations with Africa; agreements on rail and security."), "hot": True},
            {"d": ("9 décembre 2026", "9 December 2026"), "h": ("Plan anticorruption 2026-2030", "2026-2030 anti-corruption plan"), "p": ("Lancement prévu du nouveau plan national d'éthique et de lutte contre la corruption.", "Planned launch of the new national ethics and anti-corruption plan.")},
            {"d": ("6 août 2025", "6 August 2025"), "h": ("Accident d'hélicoptère", "Helicopter crash"), "p": ("Le ministre de la Défense Edward Omane Boamah et sept autres personnes, dont le ministre de l'Environnement, meurent dans un accident.", "Defence minister Edward Omane Boamah and seven others, including the environment minister, die in a crash.")},
        ],
        "src": [("GBC Ghana", "https://www.gbcghanaonline.com/news/politics/mahama-anti-corruption/2026/"), ("Modern Ghana", "https://www.modernghana.com/news/1552873/mahamas-message-from-ouagadougou-to-the-former.html")],
    },
    "regime": {
        "intro": ("Un régime présidentiel inspiré des États-Unis, avec des ministres en partie issus du Parlement.", "A US-inspired presidential system, with ministers partly drawn from parliament."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu au suffrage direct pour quatre ans à la majorité absolue, deux mandats au plus.", "Directly elected for four years by absolute majority, two terms at most.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Une chambre", "One chamber"), "p": ("276 députés élus au scrutin majoritaire à un tour pour quatre ans. La moitié au moins des ministres doivent être députés.", "276 MPs elected by first-past-the-post for four years. At least half the ministers must be MPs.")},
            {"k": ("Le Conseil d'État", "The Council of State"), "h": ("Conseil consultatif", "Advisory council"), "p": ("Il conseille le président sur les nominations et les lois.", "It advises the president on appointments and laws.")},
            {"k": ("Les chefs traditionnels", "Traditional rulers"), "h": ("Hors de la politique partisane", "Outside party politics"), "p": ("La Chambre nationale des chefs règle les questions coutumières ; les chefs ne peuvent pas faire de politique partisane.", "The National House of Chiefs handles customary matters; chiefs may not engage in party politics.")},
        ],
        "callout": ("Depuis 1992, le Ghana a connu quatre alternances pacifiques au sommet de l'État (2001, 2009, 2017 et 2025).", "Since 1992, Ghana has seen four peaceful changes of power at the top (2001, 2009, 2017 and 2025)."),
        "src": [("Parlement du Ghana", "https://www.parliament.gh/"), ("Présidence du Ghana", "https://presidency.gov.gh/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "John Dramani Mahama", "photo": "John Mahama",
             "text": ("Vice-président devenu président à la mort de John Atta Mills en 2012, battu en 2016 et 2020, il revient au pouvoir en 2025.", "Vice president who became president on John Atta Mills's death in 2012, defeated in 2016 and 2020, he returned to power in 2025."),
             "facts": [(("En fonction depuis", "In office since"), ("7 janvier 2025", "7 January 2025"))]},
            {"role": ("Vice-présidente", "Vice President"), "name": "Jane Naana Opoku-Agyemang", "photo": "Jane Naana Opoku-Agyemang",
             "text": ("Universitaire, ancienne ministre de l'Éducation et première femme vice-présidente du pays.", "An academic, former education minister and the country's first woman vice president."),
             "facts": [(("En fonction depuis", "In office since"), ("7 janvier 2025", "7 January 2025"))]},
        ],
        "table": {"h": ("Les présidents de la IVe République", "Presidents of the Fourth Republic"), "head": [("Nom", "Name"), ("Parti", "Party"), ("Période", "Period")],
                  "rows": [["Jerry Rawlings", "NDC", "1993 - 2001"], ["John Kufuor", "NPP", "2001 - 2009"], ["John Atta Mills", "NDC", "2009 - 2012"], ["John Mahama", "NDC", "2012 - 2017"], ["Nana Akufo-Addo", "NPP", "2017 - 2025"], ["John Mahama", "NDC", ("depuis 2025", "since 2025")]]},
        "src": [("Wikipédia, gouvernement Mahama", "https://en.wikipedia.org/wiki/Cabinet_of_John_Mahama")],
    },
    "parties": {
        "intro": ("Un bipartisme solide.", "A firm two-party system."),
        "list": [
            (("Congrès national démocratique", "National Democratic Congress"), "NDC", ("Au pouvoir, centre gauche", "In power, centre-left"), ("Fondé par Jerry Rawlings en 1992.", "Founded by Jerry Rawlings in 1992.")),
            (("Nouveau parti patriotique", "New Patriotic Party"), "NPP", ("Opposition, centre droit", "Opposition, centre-right"), ("Parti de John Kufuor et Nana Akufo-Addo, libéral.", "The party of John Kufuor and Nana Akufo-Addo, liberal.")),
        ],
        "src": [("Commission électorale du Ghana", "https://ec.gov.gh/")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The last presidential election."),
        "list": [
            {"k": ("Présidentielle, 7 décembre 2024", "Presidential, 7 December 2024"), "h": ("John Mahama élu", "John Mahama elected"),
             "p": ("Mahamudu Bawumia reconnaît sa défaite dès le lendemain.", "Mahamudu Bawumia conceded the next day."),
             "bars": [("John Mahama (NDC)", 56.55), ("Mahamudu Bawumia (NPP)", 41.61)],
             "aria": ("Résultats de la présidentielle de 2024", "2024 presidential results"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Ghanaian_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Parlement', 'Parliament'), 'meta': ('Élu le 7 décembre 2024', 'Elected on 7 December 2024'), 'rows': 9, 'groups': [['NDC', ('Congrès national démocratique', 'National Democratic Congress'), 185, '#1a7f3c'], ['Ind.', ('Indépendants', 'Independents'), 4, '#a7a9ac'], ['NPP', ('Nouveau parti patriotique', 'New Patriotic Party'), 87, '#1e5bc6']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Parliament_of_Ghana')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La dette et le FMI", "Debt and the IMF"), ("Le pays sort d'un défaut de paiement de 2022 avec un programme du FMI.", "The country is emerging from a 2022 default with an IMF programme.")),
            (("La corruption", "Corruption"), ("Mahama a promis de poursuivre les abus du gouvernement précédent (opération « ORAL »).", "Mahama promised to pursue abuses by the previous government (\"Operation ORAL\").")),
            (("L'orpaillage illégal", "Illegal gold mining"), ("Le « galamsey » pollue rivières et forêts.", "\"Galamsey\" pollutes rivers and forests.")),
            (("L'emploi des jeunes", "Youth jobs"), ("Chômage élevé chez les diplômés.", "High unemployment among graduates.")),
            (("Le Sahel", "The Sahel"), ("Le Ghana garde le dialogue avec les juntes du Burkina, du Mali et du Niger.", "Ghana keeps talking to the juntas of Burkina, Mali and Niger.")),
        ],
        "src": [("FMI, Ghana", "https://www.imf.org/en/Countries/GHA")],
    },
    "history": [
        ("1957", ("Indépendance, première d'Afrique subsaharienne ; Kwame Nkrumah.", "Independence, the first in sub-Saharan Africa; Kwame Nkrumah.")),
        ("1966", ("Coup d'État contre Nkrumah ; série de régimes militaires.", "Coup against Nkrumah; a series of military regimes.")),
        ("1981", ("Jerry Rawlings prend le pouvoir.", "Jerry Rawlings takes power.")),
        ("1992", ("Constitution de la IVe République.", "Fourth Republic constitution.")),
        ("2001", ("Première alternance : John Kufuor (NPP).", "First change of power: John Kufuor (NPP).")),
        ("2025", ("Retour de John Mahama.", "John Mahama returns.")),
    ],
    "lexicon": [
        (("Galamsey", "Galamsey"), ("Orpaillage illégal.", "Illegal small-scale gold mining.")),
        (("Flagbearer", "Flagbearer"), ("Le candidat d'un parti à la présidentielle.", "A party's presidential candidate.")),
        (("Swing regions", "Swing regions"), ("Régions qui font l'élection, comme le Grand Accra et le Centre.", "Regions that decide the election, such as Greater Accra and Central.")),
    ],
    "sources": [
        (("Commission électorale du Ghana", "Electoral Commission of Ghana"), "https://ec.gov.gh/"),
        (("Parlement du Ghana", "Parliament of Ghana"), "https://www.parliament.gh/"),
        (("GBC Ghana", "GBC Ghana"), "https://www.gbcghanaonline.com/"),
    ],
}
