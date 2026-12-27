"""Archè · Corée du Nord. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_cn import ASIA

D12 = ("12 décembre 2026", "12 December 2026")

KP = {
    "name": ("Corée du Nord", "North Korea"),
    "date": D12,
    "region": ASIA,
    "desc": ("La vie politique nord-coréenne en clair : Kim Jong-un, le Parti du travail de Corée et son 9e congrès, l'Assemblée populaire suprême, le nucléaire, les liens avec la Chine et la Russie, et les enjeux. Archè, une création Stoicism.",
             "North Korean politics explained: Kim Jong Un, the Workers' Party of Korea and its 9th Congress, the Supreme People's Assembly, nuclear weapons, ties with China and Russia, and the issues. Archè, a Stoicism creation."),
    "flag": ["#024fa2", "#ffffff", "#ed1c27", "#ffffff", "#024fa2"],
    "lead": ("La République populaire démocratique de Corée est un État à parti unique dirigé par la famille Kim depuis sa fondation en 1948. Kim Jong-un, au pouvoir depuis 2011, a été reconduit à la tête du Parti du travail de Corée lors du 9e congrès, en février 2026, puis à la présidence des Affaires de l'État en mars. Le régime considère son arsenal nucléaire comme « irréversible », traite la Corée du Sud comme un État hostile et s'est rapproché de la Russie. Début décembre 2026, Kim a effectué une visite d'État en Chine.",
             "The Democratic People's Republic of Korea is a one-party state ruled by the Kim family since its founding in 1948. Kim Jong Un, in power since 2011, was confirmed as head of the Workers' Party of Korea at its 9th Congress in February 2026, then as President of State Affairs in March. The regime calls its nuclear arsenal \"irreversible\", treats South Korea as a hostile state and has moved closer to Russia. In early December 2026, Kim made a state visit to China."),
    "facts": [
        (("Régime", "System"), ("État à parti unique", "One-party state"), ("Constitution « socialiste » de 1972, plusieurs fois révisée", "\"Socialist\" constitution of 1972, revised several times")),
        (("Dirigeant", "Leader"), ("Kim Jong-un", "Kim Jong Un"), ("Secrétaire général du parti et président des Affaires de l'État", "Party general secretary and President of State Affairs")),
        (("Premier ministre", "Premier"), ("Pak Thae-song", "Pak Thae-song"), ("Depuis décembre 2024, reconduit en mars 2026", "Since December 2024, reappointed in March 2026")),
        (("Parlement", "Parliament"), ("Assemblée populaire suprême", "Supreme People's Assembly"), ("15e législature élue le 15 mars 2026", "15th assembly elected on 15 March 2026")),
        (("Parti dirigeant", "Ruling party"), ("Parti du travail de Corée", "Workers' Party of Korea"), ("9e congrès en février 2026", "9th Congress in February 2026")),
        (("Capitale", "Capital"), ("Pyongyang", "Pyongyang"), ("Environ 26 millions d'habitants dans le pays", "About 26 million people in the country")),
        (("Dans le monde", "In the world"), ("Sanctions de l'ONU", "UN sanctions"), ("Traité de défense avec la Russie depuis 2024", "Defence treaty with Russia since 2024")),
    ],
    "sections": secs("partis"),
    "agenda": {
        "next": [
            {"d": ("Date non fixée", "No date set"), "h": ("Session de l'Assemblée populaire suprême", "Supreme People's Assembly session"), "p": ("Elle doit approuver la nomination de Ju Chang-il à la présidence de son Comité permanent, proposée par le plénum de décembre.", "It is due to approve Ju Chang Il as chairman of its Standing Committee, as proposed by the December plenum.")},
        ],
        "next_src": [("NK News", "https://www.nknews.org/")],
        "news": [
            {"d": ("18 au 21 décembre 2026", "18 to 21 December 2026"), "h": ("Le plénum renforce la ligne nucléaire", "Plenum hardens the nuclear line"), "p": ("Kim Jong-un promet d'étendre encore l'arsenal en 2027. Le parti adopte des « mesures décisives » que les médias d'État ne précisent pas.", "Kim Jong Un vows to expand the arsenal further in 2027. The party adopts \"decisive measures\" that state media do not specify."), "hot": True},
            {"d": ("1er au 4 décembre 2026", "1 to 4 December 2026"), "h": ("Visite d'État en Chine", "State visit to China"), "p": ("Kim Jong-un rencontre Xi Jinping à Pékin et promet des liens « des plus spéciaux » avec la Chine.", "Kim Jong Un meets Xi Jinping in Beijing and pledges the \"most special\" ties with China."), "hot": True},
            {"d": ("22 mars 2026", "22 March 2026"), "h": ("Nouvelle Assemblée", "New Assembly"), "p": ("Kim est reconduit à la présidence des Affaires de l'État ; Jo Yong-won succède à Choe Ryong-hae à la tête du Présidium ; Kim Tok-hun devient premier vice-Premier ministre.", "Kim is reappointed President of State Affairs; Jo Yong-won succeeds Choe Ryong-hae as head of the Standing Committee; Kim Tok-hun becomes first vice premier.")},
            {"d": ("19 au 25 février 2026", "19 to 25 February 2026"), "h": ("9e congrès du parti", "9th Party Congress"), "p": ("Nouveau plan quinquennal, programme d'armement tourné vers les drones et la guerre électronique, et refus de toute négociation sur le nucléaire.", "A new five-year plan, an arms programme focused on drones and electronic warfare, and a refusal to negotiate over nuclear weapons.")},
        ],
        "src": [("NPR, 22 décembre 2026", "https://www.npr.org/2026/12/22/g-s1-160808/north-korean-leader-kim-calls-for-further-expansion-of-nuclear-forces-in-2027"), ("UPI, 22 décembre 2026", "https://www.upi.com/Top_News/World-News/2026/12/22/Kim-Jong-Un-North-Korea-nuclear-buildup-party-meeting/7321797929614/"), ("Al Jazeera, visite en Chine", "https://www.aljazeera.com/news/2026/12/2/n-koreas-kim-pledges-most-special-ties-with-china-in-talks-with-xi"), ("Korea Times", "https://www.koreatimes.co.kr/foreignaffairs/northkorea/20260323/n-koreas-kim-reappointed-as-president-of-state-affairs-at-supreme-peoples-assembly"), ("NK News, 9e congrès", "https://www.nknews.org/2026/02/expert-roundup-what-the-ninth-party-congress-revealed-about-north-koreas-plans/")],
    },
    "regime": {
        "intro": ("Le parti dirige l'État, et la famille Kim dirige le parti.", "The party runs the state, and the Kim family runs the party."),
        "cards": [
            {"k": ("Le dirigeant", "The leader"), "h": ("Kim Jong-un", "Kim Jong Un"), "p": ("Il cumule la direction du parti, de l'État et de l'armée. Son grand-père Kim Il-sung reste « président éternel ».", "He leads the party, the state and the army. His grandfather Kim Il Sung remains \"eternal president\".")},
            {"k": ("Le Parti du travail de Corée", "The Workers' Party of Korea"), "h": ("Parti unique de fait", "De facto single party"), "p": ("Son congrès et son Comité central fixent la ligne ; deux petits partis alliés existent sans autonomie.", "Its congress and Central Committee set the line; two small allied parties exist without autonomy.")},
            {"k": ("L'Assemblée populaire suprême", "The Supreme People's Assembly"), "h": ("Parlement", "Parliament"), "p": ("Élue avec un candidat par circonscription, elle se réunit quelques jours par an pour approuver les décisions.", "Elected with one candidate per district, it meets a few days a year to approve decisions.")},
            {"k": ("La Commission des affaires de l'État", "The State Affairs Commission"), "h": ("Organe suprême", "Supreme body"), "p": ("Présidée par Kim Jong-un, elle dirige la défense et les grandes politiques.", "Chaired by Kim Jong Un, it directs defence and major policies.")},
        ],
        "callout": ("En 2026, les médias d'État ont fait état pour la première fois depuis 1957 de votes contre lors d'une élection à l'Assemblée, un chiffre que les observateurs ne peuvent pas vérifier.", "In 2026, state media reported votes against candidates in an Assembly election for the first time since 1957, a figure observers cannot verify."),
        "src": [("38 North", "https://www.38north.org/2026/04/from-party-congress-to-supreme-peoples-assembly-kims-power-consolidation-self-reliance-strategy-and-new-five-year-plan/"), ("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_North_Korean_parliamentary_election")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Secrétaire général du Parti et président des Affaires de l'État", "Party General Secretary and President of State Affairs"), "name": "Kim Jong-un", "photo": "Kim Jong-un",
             "text": ("Fils de Kim Jong-il et petit-fils de Kim Il-sung, il a hérité du pouvoir à la mort de son père.", "Son of Kim Jong Il and grandson of Kim Il Sung, he inherited power when his father died."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("Décembre 2011", "December 2011"))]},
            {"role": ("Premier ministre", "Premier"), "name": "Pak Thae-song", "photo": "Pak Thae-song",
             "text": ("Chargé de l'économie, il est aussi vice-président de la Commission des affaires de l'État.", "In charge of the economy, he is also vice-chairman of the State Affairs Commission."),
             "facts": [(("En fonction depuis", "In office since"), ("Décembre 2024", "December 2024"))]},
            {"role": ("Président du Présidium de l'Assemblée", "Chairman of the Assembly's Standing Committee"), "name": "Jo Yong-won", "photo": "Jo Yong-won",
             "text": ("Proche collaborateur de Kim Jong-un, il dirige l'Assemblée entre ses sessions.", "A close aide to Kim Jong Un, he runs the Assembly between its sessions."),
             "facts": [(("En fonction depuis", "In office since"), ("Mars 2026", "March 2026"))]},
        ],
        "src": [("Korea Herald", "https://www.koreaherald.com/article/10700012"), ("CGTN", "https://news.cgtn.com/news/2026-03-23/Kim-Jong-Un-reelected-as-president-of-State-Affairs-of-DPRK-1LJUGL07u5G/share_amp.html")],
    },
    "elections": {
        "intro": ("Des scrutins sans choix entre candidats.", "Votes with no choice between candidates."),
        "list": [
            {"k": ("Assemblée populaire suprême, 15 mars 2026", "Supreme People's Assembly, 15 March 2026"), "h": ("15e législature", "15th assembly"),
             "p": ("Un candidat par circonscription, présenté par le Front démocratique pour la réunification de la patrie.", "One candidate per district, put forward by the Democratic Front for the Reunification of the Fatherland."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2026_North_Korean_parliamentary_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée populaire suprême', "Supreme People's Assembly"), 'meta': ('Élue le 15 mars 2026', 'Elected on 15 March 2026'), 'rows': 11, 'groups': [['PTC', ('Parti du travail de Corée', "Workers' Party of Korea"), 671, '#c8102e'], ['Org.', ('Organisations sociales', 'Social organisations'), 10, '#e57373'], ['Alliés', ('Partis « amis » et organisations religieuses', '"Friendly" parties and religious organisations'), 6, '#f4a6a6']], 'note': ('Tous les candidats sont présentés par le Front démocratique pour la réunification de la patrie, dirigé par le Parti du travail ; une seule candidature par circonscription.', "All candidates are put forward by the Democratic Front for the Reunification of the Fatherland, led by the Workers' Party; one candidate per constituency."), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Supreme_People%27s_Assembly')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le nucléaire", "Nuclear weapons"), ("Essais de missiles réguliers ; le régime refuse de négocier son arsenal.", "Regular missile tests; the regime refuses to negotiate over its arsenal.")),
            (("La Russie", "Russia"), ("Traité de défense de 2024 et envoi de soldats nord-coréens combattre l'Ukraine dans la région de Koursk.", "The 2024 defence treaty and North Korean troops sent to fight Ukraine in the Kursk region.")),
            (("La Corée du Sud", "South Korea"), ("Depuis 2024, Pyongyang a renoncé à l'objectif de réunification et qualifie le Sud d'« État hostile ».", "Since 2024, Pyongyang has dropped the goal of reunification and calls the South a \"hostile state\".")),
            (("Les droits humains", "Human rights"), ("L'ONU décrit des crimes contre l'humanité, notamment dans les camps de prisonniers politiques.", "The UN describes crimes against humanity, notably in political prison camps.")),
            (("L'économie", "The economy"), ("Sanctions, pénuries alimentaires et dépendance au commerce avec la Chine.", "Sanctions, food shortages and dependence on trade with China.")),
        ],
        "src": [("ONU, commission d'enquête de 2014", "https://www.ohchr.org/en/hr-bodies/hrc/co-idprk/commission-inquiry-on-h-r-in-dprk"), ("38 North", "https://www.38north.org/")],
    },
    "history": [
        ("1945", ("Fin de la colonisation japonaise ; partage de la Corée.", "End of Japanese rule; Korea divided.")),
        ("1948", ("Proclamation de la République populaire démocratique de Corée.", "Proclamation of the Democratic People's Republic of Korea.")),
        ("1950", ("Guerre de Corée, jusqu'à l'armistice de 1953.", "Korean War, until the 1953 armistice.")),
        ("1994", ("Mort de Kim Il-sung ; Kim Jong-il lui succède. Famine dans les années qui suivent.", "Death of Kim Il Sung; Kim Jong Il succeeds him. Famine follows.")),
        ("2006", ("Premier essai nucléaire.", "First nuclear test.")),
        ("2011", ("Mort de Kim Jong-il ; Kim Jong-un au pouvoir.", "Death of Kim Jong Il; Kim Jong Un takes power.")),
        ("2018", ("Sommets avec la Corée du Sud et les États-Unis.", "Summits with South Korea and the United States.")),
        ("2024", ("Traité de défense avec la Russie.", "Defence treaty with Russia.")),
        ("2026", ("9e congrès du parti.", "9th Party Congress.")),
    ],
    "lexicon": [
        (("Juche", "Juche"), ("Idéologie officielle d'autosuffisance.", "The official ideology of self-reliance.")),
        (("Songun", "Songun"), ("« L'armée d'abord », politique de Kim Jong-il.", "\"Military first\", Kim Jong Il's policy.")),
        (("KCNA", "KCNA"), ("Agence centrale de presse coréenne, la voix du régime.", "Korean Central News Agency, the regime's mouthpiece.")),
    ],
    "sources": [
        (("NK News", "NK News"), "https://www.nknews.org/"),
        (("38 North", "38 North"), "https://www.38north.org/"),
        (("Daily NK", "Daily NK"), "https://www.dailynk.com/english/"),
    ],
}
