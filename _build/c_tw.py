"""Archè · Taïwan. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_cn import ASIA

D12 = ("12 décembre 2026", "12 December 2026")

TW = {
    "name": ("Taïwan", "Taiwan"),
    "date": D12,
    "region": ASIA,
    "desc": ("La vie politique taïwanaise en clair : le président Lai Ching-te (DPP), un Parlement dominé par l'opposition KMT-TPP, les élections locales de 2026, la relation avec Pékin et les enjeux. Archè, une création Stoicism.",
             "Taiwanese politics explained: President Lai Ching-te (DPP), a parliament dominated by the KMT-TPP opposition, the 2026 local elections, relations with Beijing and the issues. Archè, a Stoicism creation."),
    "flag": ["#fe0000", "#000095", "#ffffff"],
    "lead": ("Taïwan, officiellement la République de Chine, est une démocratie semi-présidentielle qui se gouverne elle-même depuis 1949, mais que la Chine populaire revendique. Le président Lai Ching-te, du Parti démocrate progressiste (DPP), est en fonction depuis mai 2024, face à un Parlement (Yuan législatif) contrôlé par l'opposition du Kuomintang (KMT) et du Parti populaire taïwanais (TPP). Une procédure de destitution a échoué en mai 2026, et les élections locales du 28 novembre 2026 ont été très serrées.",
             "Taiwan, officially the Republic of China, is a semi-presidential democracy that has governed itself since 1949 but is claimed by the People's Republic of China. President Lai Ching-te, of the Democratic Progressive Party (DPP), has been in office since May 2024, facing a parliament (the Legislative Yuan) controlled by the Kuomintang (KMT) and Taiwan People's Party (TPP) opposition. An impeachment attempt failed in May 2026, and the local elections of 28 November 2026 were very close."),
    "facts": [
        (("Régime", "System"), ("République semi-présidentielle", "Semi-presidential republic"), ("Constitution de 1947, révisée depuis 1991", "1947 constitution, revised since 1991")),
        (("Président", "President"), ("Lai Ching-te (DPP)", "Lai Ching-te (DPP)"), ("Depuis le 20 mai 2024", "Since 20 May 2024")),
        (("Vice-présidente", "Vice President"), ("Hsiao Bi-khim (DPP)", "Hsiao Bi-khim (DPP)"), ("Depuis le 20 mai 2024", "Since 20 May 2024")),
        (("Parlement", "Parliament"), ("Yuan législatif, 113 sièges", "Legislative Yuan, 113 seats"), ("Majorité d'opposition KMT et TPP", "KMT and TPP opposition majority")),
        (("Statut", "Status"), ("Reconnu par une douzaine d'États", "Recognised by about a dozen states"), ("Revendiqué par la Chine populaire", "Claimed by the People's Republic of China")),
        (("Prochaines élections", "Next elections"), ("Présidentielle et législatives", "Presidential and parliamentary"), ("Janvier 2028", "January 2028")),
        (("Capitale", "Capital"), ("Taipei", "Taipei"), ("Environ 23 millions d'habitants", "About 23 million people")),
        (("Économie", "Economy"), ("Semi-conducteurs", "Semiconductors"), ("TSMC fabrique l'essentiel des puces les plus avancées", "TSMC makes most of the most advanced chips")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Janvier 2028", "January 2028"), "h": ("Présidentielle et législatives", "Presidential and parliamentary elections"), "p": ("Lai Ching-te peut briguer un second et dernier mandat ; le KMT et le TPP doivent dire s'ils s'allient.", "Lai Ching-te can seek a second and final term; the KMT and the TPP have to decide whether to join forces.")},
        ],
        "next_src": [("Commission électorale centrale", "https://www.cec.gov.tw/english")],
        "news": [
            {"d": ("Début décembre 2026", "Early December 2026"), "h": ("Le budget 2027 toujours en attente", "2027 budget still pending"), "p": ("Le texte est en commission ; Lai Ching-te demande son adoption rapide.", "The bill is in committee; Lai Ching-te calls for its swift passage.")},
            {"d": ("28 novembre 2026", "28 November 2026"), "h": ("Élections locales serrées", "Close local elections"), "p": ("Le KMT garde 11 des 22 villes et comtés, dont Taipei, contre 10 au DPP, qui prend Taichung et remporte de peu le vote populaire (48 % contre 47 %).", "The KMT keeps 11 of the 22 cities and counties, including Taipei, against 10 for the DPP, which takes Taichung and narrowly wins the popular vote (48% to 47%)."), "hot": True},
            {"d": ("19 mai 2026", "19 May 2026"), "h": ("Destitution rejetée", "Impeachment fails"), "p": ("Le Yuan législatif vote la destitution de Lai par 56 voix contre 50, loin des deux tiers requis.", "The Legislative Yuan votes 56 to 50 to impeach Lai, far short of the two thirds required.")},
            {"d": ("Juillet-août 2025", "July-August 2025"), "h": ("Échec des révocations", "Recall votes fail"), "p": ("Les votes de révocation visant des députés du KMT, soutenus par des militants proches du DPP, échouent tous.", "Recall votes against KMT legislators, backed by DPP-leaning activists, all fail.")},
        ],
        "src": [("Taipei Times, 3 décembre 2026", "https://www.taipeitimes.com/News/taiwan/archives/2026/12/03/2003868799"), ("Focus Taiwan", "https://focustaiwan.tw/politics/202611290003"), ("CNA, destitution", "https://www.globalsecurity.org/wmd/library/news/taiwan/2026/taiwan-260517-cna04.htm")],
    },
    "regime": {
        "intro": ("Un président élu au suffrage direct, un Premier ministre qu'il nomme, et cinq « Yuan » (pouvoirs) hérités de la Constitution de 1947.", "A directly elected president, a premier he appoints, and five \"Yuan\" (branches) inherited from the 1947 constitution."),
        "cards": [
            {"k": ("Le président", "The President"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu à la majorité relative pour quatre ans, une seule réélection. Il dirige la défense et les relations avec la Chine.", "Elected by plurality for four years, re-electable once. He is in charge of defence and relations with China.")},
            {"k": ("Le Yuan exécutif", "The Executive Yuan"), "h": ("Le gouvernement", "The cabinet"), "p": ("Dirigé par un Premier ministre nommé par le président, sans vote de confiance du Parlement.", "Led by a premier appointed by the president, without a confidence vote in parliament.")},
            {"k": ("Le Yuan législatif", "The Legislative Yuan"), "h": ("Parlement", "Parliament"), "p": ("113 députés pour quatre ans : 73 de circonscription, 34 à la proportionnelle et 6 aborigènes.", "113 members for four years: 73 from constituencies, 34 by proportional list and 6 Indigenous.")},
            {"k": ("La Cour constitutionnelle", "The Constitutional Court"), "h": ("Au cœur des conflits", "At the heart of disputes"), "p": ("Elle a censuré en 2024 une partie de la loi de l'opposition renforçant les pouvoirs du Parlement.", "In 2024 it struck down part of the opposition's law expanding parliament's powers.")},
        ],
        "callout": ("Depuis 2024, le pouvoir est divisé : le président et le gouvernement sont DPP, le Parlement est dominé par le KMT et le TPP. Les deux camps s'opposent sur le budget, la défense et la Cour constitutionnelle.", "Since 2024, power has been divided: the president and cabinet are DPP, parliament is dominated by the KMT and the TPP. The two camps clash over the budget, defence and the Constitutional Court."),
        "src": [("Président de la République de Chine", "https://english.president.gov.tw/"), ("Wikipédia, Lai Ching-te", "https://en.wikipedia.org/wiki/Lai_Ching-te")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président", "President"), "name": "Lai Ching-te", "photo": "Lai Ching-te",
             "text": ("Médecin de formation, ancien maire de Tainan et ancien Premier ministre, il a été le vice-président de Tsai Ing-wen.", "A doctor by training, former mayor of Tainan and former premier, he was Tsai Ing-wen's vice president."),
             "facts": [(("En fonction depuis", "In office since"), ("20 mai 2024", "20 May 2024"))]},
            {"role": ("Vice-présidente", "Vice President"), "name": "Hsiao Bi-khim", "photo": "Hsiao Bi-khim",
             "text": ("Ancienne représentante de Taïwan aux États-Unis, sanctionnée par Pékin.", "Taiwan's former representative to the United States, sanctioned by Beijing."),
             "facts": [(("En fonction depuis", "In office since"), ("20 mai 2024", "20 May 2024"))]},
        ],
        "table": {"h": ("Les présidents élus au suffrage direct", "Directly elected presidents"), "head": [("Nom", "Name"), ("Parti", "Party"), ("Période", "Period")],
                  "rows": [["Lee Teng-hui", "KMT", "1996 - 2000"], ["Chen Shui-bian", "DPP", "2000 - 2008"], ["Ma Ying-jeou", "KMT", "2008 - 2016"], ["Tsai Ing-wen", "DPP", "2016 - 2024"], ["Lai Ching-te", "DPP", ("depuis 2024", "since 2024")]]},
        "src": [("Président de la République de Chine", "https://english.president.gov.tw/")],
    },
    "parties": {
        "intro": ("Deux grands camps, « vert » (DPP) et « bleu » (KMT), et un troisième parti, le TPP.", "Two big camps, \"green\" (DPP) and \"blue\" (KMT), and a third party, the TPP."),
        "list": [
            (("Parti démocrate progressiste", "Democratic Progressive Party"), "DPP", ("Au pouvoir, centre gauche", "In power, centre-left"), ("Défend l'identité taïwanaise et la distance avec Pékin.", "Defends Taiwanese identity and distance from Beijing.")),
            (("Kuomintang", "Kuomintang"), "KMT", ("Opposition, centre droit", "Opposition, centre-right"), ("Premier groupe au Parlement, favorable au dialogue avec la Chine ; présidé par Cheng Li-wun depuis 2025.", "The largest group in parliament, in favour of dialogue with China; chaired by Cheng Li-wun since 2025.")),
            (("Parti populaire taïwanais", "Taiwan People's Party"), "TPP", ("Opposition, centriste", "Opposition, centrist"), ("Fondé par Ko Wen-je, poursuivi pour corruption ; allié du KMT au Parlement.", "Founded by Ko Wen-je, who faces corruption charges; allied with the KMT in parliament.")),
        ],
        "src": [("Wikipédia, élections locales 2026", "https://en.wikipedia.org/wiki/2026_Taiwanese_local_elections")],
    },
    "elections": {
        "intro": ("Les dernières élections nationales.", "The last national elections."),
        "list": [
            {"k": ("Présidentielle, 13 janvier 2024", "Presidential, 13 January 2024"), "h": ("Lai Ching-te élu", "Lai Ching-te elected"),
             "p": ("Un troisième mandat présidentiel d'affilée pour le DPP, une première.", "A third presidential term in a row for the DPP, a first."),
             "bars": [("Lai Ching-te (DPP)", 40.05), ("Hou Yu-ih (KMT)", 33.49), ("Ko Wen-je (TPP)", 26.46)],
             "aria": ("Résultats de la présidentielle de 2024", "2024 presidential results"),
             "src": [("Commission électorale centrale", "https://www.cec.gov.tw/english")]},
            {"k": ("Législatives, 13 janvier 2024", "Legislative, 13 January 2024"), "h": ("Aucune majorité", "No majority"),
             "p": ("Sièges au Yuan législatif.", "Seats in the Legislative Yuan."),
             "stack": [("KMT", 52, "#1f4e9c"), ("DPP", 51, "#1b9e4b"), ("TPP", 8, "#28c8c8"), (("Indépendants", "Independents"), 2, "#a7adb8")],
             "aria": ("Sièges en 2024", "Seats in 2024"),
             "src": [("Commission électorale centrale", "https://www.cec.gov.tw/english")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Yuan législatif', 'Legislative Yuan'), 'meta': ('Élu le 13 janvier 2024', 'Elected on 13 January 2024'), 'rows': 6, 'groups': [['DPP', ('Parti démocrate progressiste', 'Democratic Progressive Party'), 51, '#1b9431'], ['TPP', ('Parti du peuple taïwanais', "Taiwan People's Party"), 8, '#28c8c8'], ['Ind.', ('Indépendant (groupe KMT)', 'Independent (KMT caucus)'), 1, '#8fa8d8'], ['KMT', ('Kuomintang', 'Kuomintang'), 53, '#000095']], 'note': ('Le KMT et le TPP, alliés, disposent ensemble de la majorité.', 'The allied KMT and TPP hold a majority together.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Legislative_Yuan')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La relation avec Pékin", "Relations with Beijing"), ("La Chine multiplie les manœuvres militaires autour de l'île et n'exclut pas la force.", "China keeps staging military drills around the island and does not rule out force.")),
            (("La défense", "Defence"), ("Le gouvernement veut augmenter fortement le budget militaire ; l'opposition en conteste une partie.", "The government wants a big rise in military spending; the opposition disputes part of it.")),
            (("Le pouvoir divisé", "Divided power"), ("Blocages entre le gouvernement et le Parlement sur les lois, le budget et la Cour constitutionnelle.", "Deadlock between the cabinet and parliament over laws, the budget and the Constitutional Court.")),
            (("Les États-Unis", "The United States"), ("Droits de douane et pressions sur les semi-conducteurs.", "Tariffs and pressure over semiconductors.")),
            (("L'énergie", "Energy"), ("Sortie du nucléaire achevée en 2025, débattue par référendum.", "Nuclear phase-out completed in 2025, debated in a referendum.")),
        ],
        "src": [("Focus Taiwan", "https://focustaiwan.tw/"), ("Bloomberg, élections locales", "https://www.bloomberg.com/graphics/2026-taiwan-local-election-results/")],
    },
    "history": [
        ("1895", ("Taïwan devient une colonie japonaise.", "Taiwan becomes a Japanese colony.")),
        ("1949", ("Le gouvernement du KMT de Tchang Kaï-chek se replie sur l'île.", "Chiang Kai-shek's KMT government retreats to the island.")),
        ("1971", ("Pékin remplace Taipei à l'ONU.", "Beijing replaces Taipei at the UN.")),
        ("1987", ("Fin de la loi martiale.", "Martial law lifted.")),
        ("1996", ("Première présidentielle au suffrage direct.", "First direct presidential election.")),
        ("2000", ("Première alternance : Chen Shui-bian (DPP).", "First change of power: Chen Shui-bian (DPP).")),
        ("2024", ("Élection de Lai Ching-te ; Parlement à l'opposition.", "Lai Ching-te elected; opposition-run parliament.")),
    ],
    "lexicon": [
        (("Yuan", "Yuan"), ("Nom des cinq branches du pouvoir : exécutif, législatif, judiciaire, examen et contrôle.", "Name of the five branches of power: executive, legislative, judicial, examination and control.")),
        (("Camp vert, camp bleu", "Green camp, blue camp"), ("Le DPP et ses alliés ; le KMT et ses alliés.", "The DPP and its allies; the KMT and its allies.")),
        (("Consensus de 1992", "1992 Consensus"), ("Formule acceptée par le KMT et Pékin, rejetée par le DPP, sur l'idée d'« une seule Chine ».", "A formula accepted by the KMT and Beijing, rejected by the DPP, on the idea of \"one China\".")),
    ],
    "sources": [
        (("Focus Taiwan (CNA)", "Focus Taiwan (CNA)"), "https://focustaiwan.tw/"),
        (("Commission électorale centrale", "Central Election Commission"), "https://www.cec.gov.tw/english"),
        (("Wikipédia, élections locales 2026", "Wikipedia, 2026 local elections"), "https://en.wikipedia.org/wiki/2026_Taiwanese_local_elections"),
    ],
}
