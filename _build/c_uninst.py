"""Archè · les organes principaux de l'ONU. Vérifié le 23 décembre 2026.

Assemblée générale, Conseil de sécurité, Secrétariat, Conseil économique et social : une fiche chacun,
au même format que les institutions de l'UE (c_euinst.py). La Cour internationale de justice a sa propre fiche (c_icj.py).
Leurs échéances figurent déjà dans la fiche ONU : elles ne sont pas reprises dans le calendrier (no_cal).
Les faits de 2026 reprennent ceux de c_un.py (vérifiée le 6 décembre), mis à jour au 23 décembre.
"""
from common import ISSUES_I
from c_un import AF, AP, EE, LA, WE

D12 = ("23 décembre 2026", "23 December 2026")
UNI = ("Organes de l'ONU", "UN organs")
FLAG = ["#009edb", "#ffffff", "#009edb"]
CHARTER = ("Charte des Nations unies", "https://www.un.org/fr/about-us/un-charter/full-text")
WPSG = ("Wikipédia, sélection du Secrétaire général 2026", "https://en.wikipedia.org/wiki/2026_United_Nations_Secretary-General_selection")
GROUPS193 = [["AF", ("Groupe africain", "African Group"), 54, AF], ["AP", ("Asie-Pacifique", "Asia-Pacific"), 54, AP], ["EE", ("Europe orientale", "Eastern Europe"), 23, EE],
             ["GRULAC", ("Amérique latine et Caraïbes", "Latin America and Caribbean"), 33, LA], ["WEOG", ("Europe occidentale et autres", "Western Europe and others"), 29, WE]]

# ------------------------------------------------------------------------------------------------
UNGA = {
    "name": ("Assemblée générale des Nations unies", "UN General Assembly"),
    "date": D12,
    "region": UNI,
    "own_titles": True,
    "no_cal": True,
    "desc": ("L'Assemblée générale de l'ONU en clair : 193 États, une voix chacun, le président Khalilur Rahman, le budget, les élections au Conseil de sécurité, la nomination du Secrétaire général et la portée réelle de ses résolutions. Archè, une création Stoicism.",
             "The UN General Assembly explained: 193 states, one vote each, President Khalilur Rahman, the budget, Security Council elections, the appointment of the Secretary-General and what its resolutions really carry. Archè, a Stoicism creation."),
    "flag": FLAG,
    "lead": ("Le seul lieu où tous les États membres de l'ONU siègent à égalité : une voix pour les Tuvalu comme pour la Chine. L'Assemblée générale débat de tout, vote le budget et élit les autres organes, mais ses résolutions ne sont que des recommandations. Fin 2026, elle doit nommer le prochain Secrétaire général sur recommandation du Conseil de sécurité.",
             "The only place where all UN member states sit as equals: one vote for Tuvalu as for China. The General Assembly debates everything, adopts the budget and elects the other organs, but its resolutions are only recommendations. In late 2026, it must appoint the next Secretary-General on the Security Council's recommendation."),
    "facts": [
        (("Nature", "Nature"), ("Organe principal de l'ONU", "Principal UN organ"), ("Le seul où siègent tous les membres", "The only one where every member sits")),
        (("Membres", "Members"), ("193 États", "193 states"), ("Plus deux observateurs : le Saint-Siège et la Palestine", "Plus two observers: the Holy See and Palestine")),
        (("Président", "President"), ("Khalilur Rahman (Bangladesh)", "Khalilur Rahman (Bangladesh)"), ("81e session, depuis le 8 septembre 2026", "81st session, since 8 September 2026")),
        (("Vote", "Voting"), ("Un État, une voix", "One state, one vote"), ("Deux tiers pour les « questions importantes »", "Two thirds for \"important questions\"")),
        (("Portée", "Effect"), ("Recommandations", "Recommendations"), ("Obligatoire seulement pour le budget et l'organisation interne", "Binding only on the budget and internal matters")),
        (("Base juridique", "Legal basis"), ("Chapitre IV de la Charte", "Chapter IV of the Charter"), ("Articles 9 à 22", "Articles 9 to 22")),
        (("Siège", "Seat"), ("New York", "New York"), ("La salle de l'Assemblée générale", "The General Assembly Hall")),
        (("Prochaine échéance", "Next milestone"), ("Décembre 2026", "December 2026"), ("Nomination du Secrétaire général", "Appointment of the Secretary-General")),
    ],
    "sections": [("agenda", ("Dates et actualités", "Dates and news")), ("regime", ("Ce qu'elle fait", "What it does")), ("gouvernent", ("Qui la préside", "Who chairs it")),
                 ("parlement", ("Les 193 États", "The 193 states")), ("elections", ("Votes et élections", "Votes and elections")),
                 ("enjeux", ("Enjeux", "Issues")), ("histoire", ("Histoire", "History")), ("lexique", ("Lexique", "Glossary")), ("sources", ("Sources", "Sources"))],
    "agenda": {
        "next": [
            {"d": ("Avant le 28 février 2027", "Before 28 February 2027"), "h": ("Nomination du Secrétaire général", "Appointment of the Secretary-General"), "p": ("L'Assemblée nomme le candidat que lui recommande le Conseil de sécurité, si celui-ci parvient à un accord avant la fin de l'intérim.", "The Assembly appoints the candidate recommended by the Security Council, if the Council reaches agreement before the caretaker period ends.")},
            {"d": ("Décembre 2026", "December 2026"), "h": ("Vote du budget 2027", "Vote on the 2027 budget"), "p": ("Dans un contexte de crise financière et de réduction des effectifs (réforme ONU80).", "Amid a financial crisis and staff cuts (UN80 reform).")},
            {"d": ("Juin 2027", "June 2027"), "h": ("Élections au Conseil de sécurité", "Security Council elections"), "p": ("Cinq membres non permanents pour 2028-2029, et le président de la 82e session.", "Five non-permanent members for 2028-2029, and the President of the 82nd session.")},
        ],
        "next_src": [("PassBlue, 21 décembre 2026", "https://passblue.com/2026/12/21/catherine-pollard-un-official-is-recommended-as-caretaker-secretary-general/"), WPSG, ("Président de l'Assemblée générale", "https://www.un.org/pga/81/")],
        "news": [
            {"d": ("23 décembre 2026", "23 December 2026"), "h": ("Catherine Pollard nommée Secrétaire générale intérimaire", "Catherine Pollard appointed caretaker Secretary-General"), "p": ("L'Assemblée générale la nomme par acclamation, du 1er janvier au 28 février 2027. Elle sera la première femme à diriger l'ONU.", "The General Assembly appoints her by acclamation, from 1 January to 28 February 2027. She will be the first woman to lead the UN."), "hot": True},
            {"d": ("21 décembre 2026", "21 December 2026"), "h": ("Le Conseil recommande une Secrétaire générale intérimaire", "The Council recommends a caretaker Secretary-General"), "p": ("Par acclamation, le Conseil de sécurité recommande Catherine Pollard (Guyana), secrétaire générale adjointe, du 1er janvier au 28 février 2027. Elle ne pourra pas être promue Secrétaire générale. L'Assemblée générale la nomme le 23 décembre.", "By acclamation, the Security Council recommends Catherine Pollard (Guyana), an under-secretary-general, from 1 January to 28 February 2027. She cannot be promoted to Secretary-General. The General Assembly appoints her on 23 December."), "hot": True},
            {"d": ("3 novembre 2026", "3 November 2026"), "h": ("Cinq juges élus à la Cour internationale de justice", "Five judges elected to the International Court of Justice"), "p": ("Avec le Conseil de sécurité, l'Assemblée élit Dapo Akande, François Alabrune, Mahmoud Hmoud, Rena Lee et Phoebe Okowa, après trois tours.", "Together with the Security Council, the Assembly elects Dapo Akande, François Alabrune, Mahmoud Hmoud, Rena Lee and Phoebe Okowa, after three rounds.")},
            {"d": ("Septembre 2026", "September 2026"), "h": ("Ouverture de la 81e session", "81st session opens"), "p": ("Khalilur Rahman, ministre bangladais des Affaires étrangères, prend la présidence le 8 septembre ; le débat général suit.", "Khalilur Rahman, Bangladesh's foreign minister, takes the chair on 8 September; the general debate follows.")},
            {"d": ("3 juin 2026", "3 June 2026"), "h": ("Cinq nouveaux membres au Conseil", "Five new Council members"), "p": ("L'Autriche, le Kirghizistan, le Portugal, Trinité-et-Tobago et le Zimbabwe sont élus pour 2027-2028 ; l'Allemagne est battue.", "Austria, Kyrgyzstan, Portugal, Trinidad and Tobago and Zimbabwe are elected for 2027-2028; Germany is defeated.")},
            {"d": ("2026", "2026"), "h": ("Auditions publiques des candidats", "Public hearings of candidates"), "p": ("Comme en 2016, les candidats au poste de Secrétaire général répondent aux questions des États devant l'Assemblée.", "As in 2016, candidates for Secretary-General answer states' questions before the Assembly.")},
        ],
        "src": [("PBS / AP, 23 décembre 2026", "https://pbs.org/newshour/world/united-nations-approves-caretaker-secretary-general-after-failing-to-pick-a-leader-for-the-first-time-since-1961"), ("Wikipédia, élection au Conseil de sécurité 2026", "https://en.wikipedia.org/wiki/2026_United_Nations_Security_Council_election"), WPSG],
    },
    "regime": {
        "intro": ("Un parlement des États, sans pouvoir législatif, mais qui tient les cordons de la bourse.", "A parliament of states, with no legislative power, but holding the purse strings."),
        "cards": [
            {"k": ("Débattre", "Debating"), "h": ("Tous les sujets", "Every subject"), "p": ("Elle peut discuter de toute question relevant de la Charte et adresser des recommandations aux États.", "It can discuss any matter within the Charter and make recommendations to states.")},
            {"k": ("Le budget", "The budget"), "h": ("Son vrai pouvoir", "Its real power"), "p": ("Elle adopte le budget et fixe la contribution de chaque État, selon sa richesse.", "It adopts the budget and sets each state's contribution, according to its wealth.")},
            {"k": ("Élire", "Electing"), "h": ("Les autres organes", "The other organs"), "p": ("Membres non permanents du Conseil de sécurité, membres de l'ECOSOC, juges de la CIJ avec le Conseil.", "Non-permanent Security Council members, ECOSOC members, ICJ judges together with the Council.")},
            {"k": ("Nommer", "Appointing"), "h": ("Le Secrétaire général", "The Secretary-General"), "p": ("Sur recommandation du Conseil de sécurité, dont elle n'a jamais rejeté le choix.", "On the Security Council's recommendation, whose choice it has never rejected.")},
            {"k": ("Admettre", "Admitting"), "h": ("Les nouveaux membres", "New members"), "p": ("Aux deux tiers, après recommandation du Conseil : c'est ce qui bloque l'adhésion de la Palestine.", "By two thirds, after a Council recommendation: this is what blocks Palestine's membership.")},
            {"k": ("Commissions", "Committees"), "h": ("Six grandes commissions", "Six main committees"), "p": ("Désarmement, économie, droits humains, décolonisation, budget, droit : le travail de fond s'y fait.", "Disarmament, economy, human rights, decolonisation, budget, law: the detailed work happens there.")},
        ],
        "callout": ("Depuis 2022, chaque veto au Conseil de sécurité déclenche automatiquement un débat à l'Assemblée générale, où l'État qui l'a utilisé doit s'expliquer.", "Since 2022, every Security Council veto automatically triggers a General Assembly debate, where the state that used it must explain itself."),
        "src": [CHARTER, ("Assemblée générale", "https://www.un.org/fr/ga/")],
    },
    "gov": {
        "intro": ("La présidence change chaque année, par rotation entre les cinq groupes régionaux.", "The presidency changes every year, rotating among the five regional groups."),
        "people": [
            {"role": ("Président de la 81e session", "President of the 81st session"), "name": "Khalilur Rahman", "photo": "Khalilur Rahman",
             "text": ("Diplomate et économiste, ministre des Affaires étrangères du Bangladesh. Il dirige les débats et représente l'Assemblée, sans pouvoir sur les États.", "Diplomat and economist, Bangladesh's foreign minister. He chairs debates and represents the Assembly, with no power over states."),
             "facts": [(("En fonction depuis", "In office since"), ("8 septembre 2026", "8 September 2026")), (("Groupe", "Group"), ("Asie-Pacifique", "Asia-Pacific"))]},
        ],
        "table": {"h": ("Les dernières présidences", "Recent presidencies"), "head": [("Session", "Session"), ("Président(e)", "President"), ("Pays", "Country")],
                  "rows": [["78e (2023-2024)", "Dennis Francis", ("Trinité-et-Tobago", "Trinidad and Tobago")], ["79e (2024-2025)", "Philemon Yang", ("Cameroun", "Cameroon")],
                           ["80e (2025-2026)", "Annalena Baerbock", ("Allemagne", "Germany")], ["81e (2026-2027)", "Khalilur Rahman", "Bangladesh"]]},
        "src": [("Président de l'Assemblée générale", "https://www.un.org/pga/81/")],
    },
    "parl": {
        "intro": ("Chaque point est un État membre. Survolez-le (ou touchez-le sur téléphone) pour voir son groupe régional.", "Each dot is a member state. Hover over it (or tap it on a phone) to see its regional group."),
        "chambers": [{
            "name": ("Assemblée générale", "General Assembly"), "meta": ("193 États par groupe régional", "193 states by regional group"), "rows": 8, "maj": 97,
            "groups": GROUPS193,
            "note": ("Les « questions importantes » (budget, admission d'un État, élections) demandent les deux tiers des votants. Les États-Unis siègent avec le groupe occidental comme observateurs.", "\"Important questions\" (budget, admitting a state, elections) need two thirds of those voting. The United States sits with the Western group as an observer."),
            "src": [("Wikipédia, groupes régionaux", "https://en.wikipedia.org/wiki/United_Nations_Regional_Groups")],
        }],
        "cards": [
            {"k": ("Une voix chacun", "One vote each"), "h": ("Égalité souveraine", "Sovereign equality"), "p": ("Les petits États sont majoritaires : une quarantaine comptent moins d'un million d'habitants.", "Small states are the majority: some forty have fewer than a million people.")},
            {"k": ("Groupes et blocs", "Groups and blocs"), "h": ("Le G77 et la Chine", "The G77 and China"), "p": ("Plus de 130 pays du Sud votent souvent ensemble sur l'économie et le développement.", "More than 130 Southern countries often vote together on economics and development.")},
            {"k": ("Consensus", "Consensus"), "h": ("La plupart des textes", "Most texts"), "p": ("Une grande partie des résolutions est adoptée sans vote.", "A large share of resolutions is adopted without a vote.")},
        ],
    },
    "elections": {
        "intro": ("Quelques votes qui ont compté.", "A few votes that mattered."),
        "list": [
            {"k": ("Résolution ES-11/1, 2 mars 2022", "Resolution ES-11/1, 2 March 2022"), "h": ("Condamnation de l'invasion de l'Ukraine", "Condemning the invasion of Ukraine"),
             "p": ("Votée après le veto russe au Conseil de sécurité. Sur 193 États : 141 pour, 5 contre, 35 abstentions, 12 absents.", "Passed after Russia's veto in the Security Council. Of 193 states: 141 in favour, 5 against, 35 abstentions, 12 absent."),
             "stack": [(("Pour", "In favour"), 141, "#2f9e44"), (("Contre", "Against"), 5, "#b42318"), (("Abstention", "Abstention"), 35, "#a7adb8"), (("Absents", "Absent"), 12, "#e2ddd2")],
             "aria": ("Vote de la résolution ES-11/1", "Vote on resolution ES-11/1"),
             "src": [("Bibliothèque numérique de l'ONU", "https://digitallibrary.un.org/record/3959039")]},
            {"k": ("Élection au Conseil de sécurité, 3 juin 2026", "Security Council election, 3 June 2026"), "h": ("L'Allemagne battue", "Germany defeated"),
             "p": ("Pour les deux sièges du groupe occidental, l'Autriche et le Portugal l'emportent sur l'Allemagne. Il faut les deux tiers des votants pour être élu.", "For the Western group's two seats, Austria and Portugal beat Germany. Election needs two thirds of those voting."),
             "src": [("Wikipédia, élection au Conseil de sécurité 2026", "https://en.wikipedia.org/wiki/2026_United_Nations_Security_Council_election")]},
        ],
        "systems": [
            {"k": ("Majorité simple", "Simple majority"), "h": ("La règle générale", "The general rule"), "p": ("La majorité des États présents et votants.", "A majority of states present and voting.")},
            {"k": ("Deux tiers", "Two thirds"), "h": ("Questions importantes", "Important questions"), "p": ("Budget, paix et sécurité, admission, suspension ou exclusion d'un membre, élections.", "Budget, peace and security, admitting, suspending or expelling a member, elections.")},
            {"k": ("Droit de vote suspendu", "Vote suspended"), "h": ("Article 19", "Article 19"), "p": ("Un État qui doit plus de deux ans de contributions perd sa voix, sauf dérogation.", "A state owing more than two years of contributions loses its vote, unless exempted.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La crise financière", "The financial crisis"), ("Retards de paiement des grands contributeurs, à commencer par les États-Unis ; la réforme ONU80 réduit postes et budget.", "Late payments by major contributors, starting with the United States; the UN80 reform cuts posts and budget.")),
            (("Le choix du Secrétaire général", "Choosing the Secretary-General"), ("L'Assemblée veut peser davantage face au Conseil, qui décide en pratique.", "The Assembly wants more say against the Council, which decides in practice.")),
            (("La portée de ses votes", "The weight of its votes"), ("Des résolutions massivement votées restent sans effet concret si les grandes puissances s'y opposent.", "Resolutions passed by large majorities have no concrete effect if the great powers oppose them.")),
            (("La Palestine", "Palestine"), ("En 2024, l'Assemblée a élargi les droits de la Palestine, observateur, sans pouvoir l'admettre comme membre.", "In 2024 the Assembly expanded the rights of Palestine, an observer, without being able to admit it as a member.")),
        ],
        "src": [("Nations unies, ONU80", "https://www.un.org/un80-initiative/fr")],
    },
    "history": [
        ("1946", ("Première session à Londres, 51 États.", "First session in London, 51 states.")),
        ("1948", ("Adoption de la Déclaration universelle des droits de l'homme, à Paris.", "Universal Declaration of Human Rights adopted in Paris.")),
        ("1950", ("Résolution « Union pour le maintien de la paix ».", "\"Uniting for Peace\" resolution.")),
        ("1960", ("Déclaration sur l'octroi de l'indépendance aux pays coloniaux.", "Declaration on granting independence to colonial countries.")),
        ("1971", ("La Chine populaire remplace Taïwan.", "The People's Republic of China replaces Taiwan.")),
        ("2015", ("Adoption des 17 objectifs de développement durable.", "The 17 Sustainable Development Goals are adopted.")),
        ("2022", ("Condamnation de l'invasion de l'Ukraine ; débat obligatoire après chaque veto.", "Invasion of Ukraine condemned; mandatory debate after every veto.")),
    ],
    "lexicon": [
        (("Session", "Session"), ("Année de travail de l'Assemblée, ouverte chaque septembre.", "The Assembly's working year, opening every September.")),
        (("Débat général", "General debate"), ("Semaine où les dirigeants du monde se succèdent à la tribune.", "The week when world leaders take turns at the podium.")),
        (("Session extraordinaire d'urgence", "Emergency special session"), ("Réunion convoquée quand le Conseil de sécurité est bloqué par un veto.", "A meeting called when the Security Council is blocked by a veto.")),
    ],
    "sources": [
        (("Charte des Nations unies", "Charter of the United Nations"), CHARTER[1]),
        (("Assemblée générale", "General Assembly"), "https://www.un.org/fr/ga/"),
        (("Président de l'Assemblée générale", "President of the General Assembly"), "https://www.un.org/pga/81/"),
        (("Wikipédia, élection au Conseil de sécurité 2026", "Wikipedia, 2026 Security Council election"), "https://en.wikipedia.org/wiki/2026_United_Nations_Security_Council_election"),
    ],
}

# ------------------------------------------------------------------------------------------------
UNSC = {
    "name": ("Conseil de sécurité des Nations unies", "UN Security Council"),
    "date": D12,
    "region": UNI,
    "own_titles": True,
    "no_cal": True,
    "desc": ("Le Conseil de sécurité en clair : 15 membres, 5 droits de veto, des décisions obligatoires pour tous, la composition en 2026 et 2027, le choix du Secrétaire général et les blocages sur l'Ukraine et le Proche-Orient. Archè, une création Stoicism.",
             "The Security Council explained: 15 members, 5 vetoes, decisions binding on all, its membership in 2026 and 2027, choosing the Secretary-General and the deadlocks over Ukraine and the Middle East. Archè, a Stoicism creation."),
    "flag": FLAG,
    "lead": ("Le seul organe de l'ONU dont les décisions s'imposent à tous les États : sanctions, missions de paix, autorisation de la force. Il compte quinze membres, dont cinq permanents, la Chine, les États-Unis, la France, le Royaume-Uni et la Russie, qui peuvent chacun bloquer une décision par leur veto. Faute d'accord sur le prochain Secrétaire général, il a recommandé le 21 décembre 2026 une Secrétaire générale intérimaire.",
             "The only UN organ whose decisions bind every state: sanctions, peace missions, authorising force. It has fifteen members, five of them permanent, China, France, Russia, the United Kingdom and the United States, each of which can block a decision with its veto. With no agreement on the next Secretary-General, it recommended a caretaker Secretary-General on 21 December 2026."),
    "facts": [
        (("Nature", "Nature"), ("Organe principal de l'ONU", "Principal UN organ"), ("Responsable de la paix et de la sécurité", "Responsible for peace and security")),
        (("Membres", "Members"), ("15", "15"), ("5 permanents, 10 élus pour deux ans", "5 permanent, 10 elected for two years")),
        (("Droit de veto", "Veto"), ("Chine, États-Unis, France, Royaume-Uni, Russie", "China, France, Russia, UK, United States"), ("Les vainqueurs de 1945", "The victors of 1945")),
        (("Adopter une résolution", "Passing a resolution"), ("9 voix sur 15", "9 votes out of 15"), ("Sans vote contre d'un membre permanent", "With no negative vote from a permanent member")),
        (("Présidence", "Presidency"), ("Un mois, par rotation", "One month, rotating"), ("Dans l'ordre alphabétique anglais", "In English alphabetical order")),
        (("Base juridique", "Legal basis"), ("Chapitres V à VII de la Charte", "Chapters V to VII of the Charter"), ("Article 25 : ses décisions sont obligatoires", "Article 25: its decisions are binding")),
        (("Siège", "Seat"), ("New York", "New York"), ("Toujours joignable, même la nuit", "Always reachable, even at night")),
        (("Prochaine échéance", "Next milestone"), ("28 février 2027", "28 February 2027"), ("Recommander un Secrétaire général avant la fin de l'intérim", "Recommending a Secretary-General before the caretaker period ends")),
    ],
    "sections": [("agenda", ("Dates et actualités", "Dates and news")), ("regime", ("Comment il décide", "How it decides")), ("gouvernent", ("Ses membres", "Its members")),
                 ("parlement", ("La composition", "Membership")), ("elections", ("Votes et vetos", "Votes and vetoes")),
                 ("enjeux", ("Enjeux", "Issues")), ("histoire", ("Histoire", "History")), ("lexique", ("Lexique", "Glossary")), ("sources", ("Sources", "Sources"))],
    "agenda": {
        "next": [
            {"d": ("1er janvier 2027", "1 January 2027"), "h": ("Cinq nouveaux membres", "Five new members"), "p": ("L'Autriche, le Kirghizistan, le Portugal, Trinité-et-Tobago et le Zimbabwe remplacent le Danemark, la Grèce, le Pakistan, le Panama et la Somalie.", "Austria, Kyrgyzstan, Portugal, Trinidad and Tobago and Zimbabwe replace Denmark, Greece, Pakistan, Panama and Somalia.")},
            {"d": ("28 février 2027", "28 February 2027"), "h": ("Fin de l'intérim prévu", "Planned end of the caretaker period"), "p": ("D'ici là, le Conseil de sécurité doit s'accorder sur un Secrétaire général. Les sept candidatures restent valables en 2027.", "By then, the Security Council must agree on a Secretary-General. The seven nominations remain valid in 2027.")},
        ],
        "next_src": [("ONU Info, 21 décembre 2026", "https://news.un.org/en/story/2026/12/1169042"), ("PassBlue, 21 décembre 2026", "https://passblue.com/2026/12/21/catherine-pollard-un-official-is-recommended-as-caretaker-secretary-general/"), WPSG, ("Conseil de sécurité, membres", "https://main.un.org/securitycouncil/fr/content/current-members")],
        "news": [
            {"d": ("23 décembre 2026", "23 December 2026"), "h": ("Catherine Pollard nommée Secrétaire générale intérimaire", "Catherine Pollard appointed caretaker Secretary-General"), "p": ("L'Assemblée générale la nomme par acclamation, du 1er janvier au 28 février 2027. Elle sera la première femme à diriger l'ONU.", "The General Assembly appoints her by acclamation, from 1 January to 28 February 2027. She will be the first woman to lead the UN."), "hot": True},
            {"d": ("21 décembre 2026", "21 December 2026"), "h": ("Le Conseil recommande une Secrétaire générale intérimaire", "The Council recommends a caretaker Secretary-General"), "p": ("Par acclamation, le Conseil de sécurité recommande Catherine Pollard (Guyana), secrétaire générale adjointe, du 1er janvier au 28 février 2027. Elle ne pourra pas être promue Secrétaire générale. L'Assemblée générale la nomme le 23 décembre.", "By acclamation, the Security Council recommends Catherine Pollard (Guyana), an under-secretary-general, from 1 January to 28 February 2027. She cannot be promoted to Secretary-General. The General Assembly appoints her on 23 December."), "hot": True},
            {"d": ("16 décembre 2026", "16 December 2026"), "h": ("Onzième vote indicatif : toujours l'impasse", "Eleventh straw poll: still deadlocked"), "p": ("Rebeca Grynspan reste en tête, mais chaque candidat garde au moins un découragement d'un membre permanent. Le Conseil ne prévoit plus d'autre vote avant la fin de l'année.", "Rebeca Grynspan still leads, but every candidate keeps at least one discouragement from a permanent member. The Council plans no further poll before the end of the year.")},
            {"d": ("3 novembre 2026", "3 November 2026"), "h": ("Élection de cinq juges à la Cour internationale de justice", "Five judges elected to the International Court of Justice"), "p": ("Il faut 8 voix au Conseil et la majorité absolue à l'Assemblée. Le Royaume-Uni retrouve un juge à la Cour.", "It takes 8 votes in the Council and an absolute majority in the Assembly. The United Kingdom regains a judge on the Court.")},
            {"d": ("30 novembre 2026", "30 November 2026"), "h": ("Dixième vote indicatif", "Tenth straw poll"), "p": ("Rebeca Grynspan obtient 11 encouragements sur 15, Lana Nusseibeh (Émirats) et Carolyn Rodrigues (Guyana) 8, Rafael Grossi (Argentine) 7 ; aucun candidat n'échappe à un découragement d'un membre permanent.", "Rebeca Grynspan gets 11 encouragements out of 15, Lana Nusseibeh (UAE) and Carolyn Rodrigues (Guyana) 8, Rafael Grossi (Argentina) 7; no candidate escapes a discouragement from a permanent member.")},
            {"d": ("3 juin 2026", "3 June 2026"), "h": ("Élection des membres pour 2027-2028", "Members elected for 2027-2028"), "p": ("L'Assemblée générale élit cinq pays ; l'Allemagne, candidate, est battue.", "The General Assembly elects five countries; Germany, a candidate, is defeated.")},
        ],
        "src": [("PBS / AP, 23 décembre 2026", "https://pbs.org/newshour/world/united-nations-approves-caretaker-secretary-general-after-failing-to-pick-a-leader-for-the-first-time-since-1961"), ("Al-Monitor, vote indicatif", "https://www.al-monitor.com/originals/2026/11/grynspan-leads-latest-straw-poll-un-chief-uaes-nusseibeh-makes-gains"), WPSG],
    },
    "regime": {
        "intro": ("Un organe restreint, permanent et doté de pouvoirs contraignants, mais soumis au veto de cinq puissances.", "A small, permanent body with binding powers, but subject to the veto of five powers."),
        "cards": [
            {"k": ("Chapitre VI", "Chapter VI"), "h": ("Régler pacifiquement", "Peaceful settlement"), "p": ("Enquêter, recommander des solutions, envoyer des médiateurs.", "Investigating, recommending solutions, sending mediators.")},
            {"k": ("Chapitre VII", "Chapter VII"), "h": ("Contraindre", "Coercion"), "p": ("Face à une menace contre la paix : sanctions, embargo, puis autorisation de la force.", "Facing a threat to peace: sanctions, embargoes, then authorising force.")},
            {"k": ("Les Casques bleus", "Blue Helmets"), "h": ("Créer les missions", "Creating missions"), "p": ("Il crée, renouvelle et ferme les opérations de maintien de la paix.", "It creates, renews and closes peacekeeping operations.")},
            {"k": ("Le veto", "The veto"), "h": ("Article 27", "Article 27"), "p": ("Un vote contre d'un membre permanent suffit à bloquer une décision de fond ; l'abstention ne bloque pas.", "A negative vote from a permanent member is enough to block a substantive decision; abstaining does not block.")},
            {"k": ("Les nominations", "Appointments"), "h": ("Secrétaire général et juges", "Secretary-General and judges"), "p": ("Il recommande le Secrétaire général et élit les juges de la CIJ avec l'Assemblée.", "It recommends the Secretary-General and elects ICJ judges with the Assembly.")},
            {"k": ("La CPI", "The ICC"), "h": ("Renvoyer ou suspendre", "Referring or deferring"), "p": ("Il peut saisir la Cour pénale internationale, comme pour le Darfour en 2005 et la Libye en 2011.", "It can refer situations to the International Criminal Court, as with Darfur in 2005 and Libya in 2011.")},
        ],
        "callout": ("Les membres permanents ont utilisé le veto des centaines de fois depuis 1946, d'abord l'URSS puis la Russie, ensuite les États-Unis.", "The permanent members have used the veto hundreds of times since 1946, first the USSR and then Russia, followed by the United States."),
        "src": [CHARTER, ("Conseil de sécurité", "https://main.un.org/securitycouncil/fr")],
    },
    "gov": {
        "intro": ("Les quinze membres en 2026. La présidence tourne chaque mois.", "The fifteen members in 2026. The presidency rotates every month."),
        "list_h": ("Les membres en 2026", "Members in 2026"),
        "list": [
            (("Chine", "China"), ("Membre permanent", "Permanent member"), ("Droit de veto", "Veto")),
            (("États-Unis", "United States"), ("Membre permanent", "Permanent member"), ("Droit de veto", "Veto")),
            ("France", ("Membre permanent", "Permanent member"), ("Droit de veto", "Veto")),
            (("Royaume-Uni", "United Kingdom"), ("Membre permanent", "Permanent member"), ("Droit de veto", "Veto")),
            (("Russie", "Russia"), ("Membre permanent", "Permanent member"), ("Droit de veto", "Veto")),
            (("Danemark", "Denmark"), ("Élu pour 2025-2026", "Elected for 2025-2026"), ("Europe occidentale", "Western Europe")),
            (("Grèce", "Greece"), ("Élu pour 2025-2026", "Elected for 2025-2026"), ("Europe occidentale", "Western Europe")),
            ("Pakistan", ("Élu pour 2025-2026", "Elected for 2025-2026"), ("Asie-Pacifique", "Asia-Pacific")),
            ("Panama", ("Élu pour 2025-2026", "Elected for 2025-2026"), ("Amérique latine", "Latin America")),
            (("Somalie", "Somalia"), ("Élu pour 2025-2026", "Elected for 2025-2026"), ("Afrique", "Africa")),
            (("Bahreïn", "Bahrain"), ("Élu pour 2026-2027", "Elected for 2026-2027"), ("Asie-Pacifique", "Asia-Pacific")),
            (("Colombie", "Colombia"), ("Élu pour 2026-2027", "Elected for 2026-2027"), ("Amérique latine", "Latin America")),
            (("Lettonie", "Latvia"), ("Élu pour 2026-2027", "Elected for 2026-2027"), ("Europe orientale", "Eastern Europe")),
            (("Liberia", "Liberia"), ("Élu pour 2026-2027", "Elected for 2026-2027"), ("Afrique", "Africa")),
            (("RD Congo", "DR Congo"), ("Élu pour 2026-2027", "Elected for 2026-2027"), ("Afrique", "Africa")),
        ],
        "table": {"h": ("Les élus pour 2027-2028", "Members elected for 2027-2028"), "head": [("Pays", "Country"), ("Groupe", "Group")],
                  "rows": [[("Autriche", "Austria"), ("Europe occidentale", "Western Europe")], ["Portugal", ("Europe occidentale", "Western Europe")], [("Kirghizistan", "Kyrgyzstan"), ("Asie-Pacifique", "Asia-Pacific")],
                           [("Trinité-et-Tobago", "Trinidad and Tobago"), ("Amérique latine", "Latin America")], ["Zimbabwe", ("Afrique", "Africa")]]},
        "src": [("Conseil de sécurité, membres", "https://main.un.org/securitycouncil/fr/content/current-members"), ("Wikipédia, élection 2026", "https://en.wikipedia.org/wiki/2026_United_Nations_Security_Council_election")],
    },
    "parl": {
        "intro": ("Chaque point est un membre. Survolez-le (ou touchez-le sur téléphone) pour voir sa catégorie.", "Each dot is a member. Hover over it (or tap it on a phone) to see its category."),
        "chambers": [{
            "name": ("Conseil de sécurité", "Security Council"), "meta": ("composition en 2026", "membership in 2026"), "rows": 3,
            "maj_t": ("Une résolution demande 9 voix sur 15, sans veto d'un membre permanent.", "A resolution needs 9 votes out of 15, with no veto from a permanent member."),
            "groups": [["P5", ("Membres permanents", "Permanent members"), 5, "#b42318"], ["AF", ("Élus, Afrique", "Elected, Africa"), 3, AF], ["AP", ("Élus, Asie-Pacifique", "Elected, Asia-Pacific"), 2, AP],
                       ["EE", ("Élu, Europe orientale", "Elected, Eastern Europe"), 1, EE], ["GRULAC", ("Élus, Amérique latine", "Elected, Latin America"), 2, LA], ["WEOG", ("Élus, Europe occidentale", "Elected, Western Europe"), 2, WE]],
            "src": [("Conseil de sécurité, membres", "https://main.un.org/securitycouncil/fr/content/current-members")],
        }],
        "cards": [
            {"k": ("Les élus", "Elected members"), "h": ("Deux ans, non renouvelables d'affilée", "Two years, not immediately renewable"), "p": ("Cinq sièges sont renouvelés chaque année par l'Assemblée générale.", "Five seats are renewed each year by the General Assembly.")},
            {"k": ("La répartition", "The distribution"), "h": ("Par région", "By region"), "p": ("3 sièges pour l'Afrique, 2 pour l'Asie-Pacifique, 2 pour l'Amérique latine, 2 pour l'Europe occidentale, 1 pour l'Europe orientale.", "3 seats for Africa, 2 for Asia-Pacific, 2 for Latin America, 2 for Western Europe, 1 for Eastern Europe.")},
            {"k": ("Le siège arabe", "The Arab seat"), "h": ("Une coutume", "A custom"), "p": ("Un pays arabe siège toujours, alternativement pour l'Afrique et l'Asie.", "An Arab country always sits, alternately for Africa and Asia.")},
        ],
    },
    "elections": {
        "intro": ("Les vetos et les votes qui ont marqué les dernières années.", "The vetoes and votes that marked recent years."),
        "list": [
            {"k": ("25 février 2022", "25 February 2022"), "h": ("Veto russe sur l'Ukraine", "Russian veto on Ukraine"), "p": ("La Russie bloque une résolution exigeant le retrait de ses troupes : 11 pour, 1 contre, 3 abstentions (Chine, Inde, Émirats).", "Russia blocks a resolution demanding the withdrawal of its troops: 11 in favour, 1 against, 3 abstentions (China, India, UAE)."),
             "src": [("Couverture des réunions de l'ONU", "https://press.un.org/fr")]},
            {"k": ("2023-2025", "2023-2025"), "h": ("Vetos sur Gaza", "Vetoes on Gaza"), "p": ("Les États-Unis, d'un côté, la Russie et la Chine, de l'autre, bloquent tour à tour des projets de résolution sur la guerre à Gaza.", "The United States on one side, Russia and China on the other, take turns blocking draft resolutions on the war in Gaza."),
             "src": [("Security Council Report, vetos", "https://www.securitycouncilreport.org/un-security-council-working-methods/the-veto.php")]},
        ],
        "systems": [
            {"k": ("Questions de procédure", "Procedural matters"), "h": ("9 voix, sans veto", "9 votes, no veto"), "p": ("Comme l'inscription d'un point à l'ordre du jour.", "Such as putting an item on the agenda.")},
            {"k": ("Questions de fond", "Substantive matters"), "h": ("9 voix et aucun veto", "9 votes and no veto"), "p": ("Sanctions, missions, recommandations de nomination.", "Sanctions, missions, appointment recommendations.")},
            {"k": ("Votes indicatifs", "Straw polls"), "h": ("Pour le Secrétaire général", "For the Secretary-General"), "p": ("Encourager, décourager ou sans opinion ; des bulletins de couleur révèlent ensuite les membres permanents.", "Encourage, discourage or no opinion; coloured ballots then reveal the permanent members.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La réforme du Conseil", "Council reform"), ("L'Allemagne, le Brésil, l'Inde et le Japon (G4) veulent un siège permanent, l'Afrique deux ; toute réforme exige les deux tiers de l'Assemblée et l'accord des cinq permanents.", "Germany, Brazil, India and Japan (G4) want a permanent seat, Africa two; any reform needs two thirds of the Assembly and the five permanent members' agreement.")),
            (("La paralysie", "Paralysis"), ("Ukraine, Gaza, Soudan : le Conseil reste bloqué dès qu'un membre permanent ou un allié est en cause.", "Ukraine, Gaza, Sudan: the Council stays blocked whenever a permanent member or an ally is involved.")),
            (("Le Secrétaire général", "The Secretary-General"), ("Faute d'accord, l'ONU commence 2027 avec une Secrétaire générale intérimaire, une première depuis 1961 ; le Conseil a jusqu'à fin février pour trouver un nom.", "With no agreement, the UN starts 2027 with a caretaker Secretary-General, a first since 1961; the Council has until the end of February to find a name.")),
            (("Les missions de paix", "Peace missions"), ("Plusieurs opérations ferment ou réduisent leurs effectifs faute de financement.", "Several operations are closing or shrinking for lack of funding.")),
        ],
        "src": [("Security Council Report", "https://www.securitycouncilreport.org/")],
    },
    "history": [
        ("1946", ("Première réunion à Londres.", "First meeting in London.")),
        ("1950", ("Guerre de Corée : l'URSS boycotte, le Conseil autorise une force.", "Korean War: the USSR boycotts, the Council authorises a force.")),
        ("1965", ("Passage de 11 à 15 membres.", "Enlarged from 11 to 15 members.")),
        ("1971", ("La Chine populaire prend le siège de la Chine.", "The People's Republic takes China's seat.")),
        ("1990", ("Autorisation de la force contre l'Irak après l'invasion du Koweït.", "Force authorised against Iraq after the invasion of Kuwait.")),
        ("1991", ("La Russie succède à l'URSS.", "Russia succeeds the USSR.")),
        ("2022", ("Veto russe sur l'Ukraine.", "Russian veto on Ukraine.")),
    ],
    "lexicon": [
        (("P5", "P5"), ("Les cinq membres permanents.", "The five permanent members.")),
        (("E10", "E10"), ("Les dix membres élus.", "The ten elected members.")),
        (("Porte-plume", "Penholder"), ("Membre chargé de rédiger les textes sur un dossier ; souvent les États-Unis, la France ou le Royaume-Uni.", "The member in charge of drafting texts on a file; often the US, France or the UK.")),
        (("Chapitre VII", "Chapter VII"), ("Partie de la Charte qui permet sanctions et usage de la force.", "The part of the Charter that allows sanctions and the use of force.")),
    ],
    "sources": [
        (("Charte des Nations unies", "Charter of the United Nations"), CHARTER[1]),
        (("Conseil de sécurité", "Security Council"), "https://main.un.org/securitycouncil/fr"),
        (("Security Council Report", "Security Council Report"), "https://www.securitycouncilreport.org/"),
        (("Wikipédia, sélection du Secrétaire général 2026", "Wikipedia, 2026 Secretary-General selection"), WPSG[1]),
    ],
}

# ------------------------------------------------------------------------------------------------
UNSG = {
    "name": ("Secrétariat des Nations unies", "UN Secretariat"),
    "date": D12,
    "region": UNI,
    "own_titles": True,
    "no_cal": True,
    "desc": ("Le Secrétariat de l'ONU en clair : le Secrétaire général António Guterres, l'impasse sur sa succession, la Secrétaire générale intérimaire Catherine Pollard, l'administration et la réforme ONU80. Archè, une création Stoicism.",
             "The UN Secretariat explained: Secretary-General António Guterres, the deadlock over his succession, caretaker Secretary-General Catherine Pollard, the administration and the UN80 reform. Archè, a Stoicism creation."),
    "flag": FLAG,
    "lead": ("L'administration de l'ONU, dirigée par le Secrétaire général, « plus haut fonctionnaire » de l'organisation et sa voix dans le monde. António Guterres achève son second mandat le 31 décembre 2026. Après onze votes indicatifs sans accord, l'Assemblée générale a nommé le 23 décembre une Secrétaire générale intérimaire, Catherine Pollard, pour janvier et février 2027.",
             "The UN's administration, led by the Secretary-General, the organisation's \"chief administrative officer\" and its voice in the world. António Guterres's second term ends on 31 December 2026. After eleven straw polls without agreement, the General Assembly appointed on 23 December a caretaker Secretary-General, Catherine Pollard, for January and February 2027."),
    "facts": [
        (("Nature", "Nature"), ("Organe principal de l'ONU", "Principal UN organ"), ("L'administration de l'organisation", "The organisation's administration")),
        (("Secrétaire général", "Secretary-General"), ("António Guterres", "António Guterres"), ("Depuis 2017, mandat jusqu'au 31 décembre 2026", "Since 2017, term ends 31 December 2026")),
        (("Vice-Secrétaire générale", "Deputy Secretary-General"), ("Amina J. Mohammed", "Amina J. Mohammed"), ("Depuis 2017", "Since 2017")),
        (("Personnel", "Staff"), ("Environ 35 000 personnes", "About 35,000 people"), ("Effectifs en baisse avec la réforme ONU80", "Numbers falling under the UN80 reform")),
        (("Nomination", "Appointment"), ("Par l'Assemblée générale", "By the General Assembly"), ("Sur recommandation du Conseil de sécurité", "On the Security Council's recommendation")),
        (("Mandat", "Term"), ("Cinq ans", "Five years"), ("Deux mandats par usage", "Two terms by custom")),
        (("Siège", "Seat"), ("New York", "New York"), ("Grands bureaux à Genève, Vienne et Nairobi", "Major offices in Geneva, Vienna and Nairobi")),
        (("Prochaine échéance", "Next milestone"), ("1er janvier 2027", "1 January 2027"), ("Catherine Pollard, Secrétaire générale intérimaire jusqu'au 28 février", "Catherine Pollard, caretaker Secretary-General until 28 February")),
    ],
    "sections": [("agenda", ("Dates et actualités", "Dates and news")), ("regime", ("Ce qu'il fait", "What it does")), ("gouvernent", ("Qui le dirige", "Who leads it")),
                 ("elections", ("La course à la succession", "The race to succeed")),
                 ("enjeux", ("Enjeux", "Issues")), ("histoire", ("Histoire", "History")), ("lexique", ("Lexique", "Glossary")), ("sources", ("Sources", "Sources"))],
    "agenda": {
        "next": [
            {"d": ("31 décembre 2026", "31 December 2026"), "h": ("Fin du mandat d'António Guterres", "End of António Guterres's term"), "p": ("Dix ans à la tête de l'organisation.", "Ten years at the head of the organisation.")},
            {"d": ("1er janvier 2027", "1 January 2027"), "h": ("Une Secrétaire générale intérimaire", "A caretaker Secretary-General"), "p": ("Catherine Pollard (Guyana) assure l'intérim pendant deux mois, sans pouvoir être ensuite nommée Secrétaire générale. L'étendue de ses pouvoirs reste discutée, selon Security Council Report.", "Catherine Pollard (Guyana) serves as caretaker for two months and cannot then be appointed Secretary-General. The scope of her powers is still debated, according to Security Council Report.")},
            {"d": ("28 février 2027", "28 February 2027"), "h": ("Fin de l'intérim prévu", "Planned end of the caretaker period"), "p": ("D'ici là, le Conseil de sécurité doit s'accorder sur un Secrétaire général. Les sept candidatures restent valables en 2027.", "By then, the Security Council must agree on a Secretary-General. The seven nominations remain valid in 2027.")},
        ],
        "next_src": [("PassBlue, 21 décembre 2026", "https://passblue.com/2026/12/21/catherine-pollard-un-official-is-recommended-as-caretaker-secretary-general/"), ("Security Council Report, 21 décembre 2026", "https://www.securitycouncilreport.org/whatsinblue/2026/12/secretary-general-selection-process-consultations-and-vote-on-a-draft-resolution-recommending-a-caretaker-secretary-general.php"), WPSG],
        "news": [
            {"d": ("23 décembre 2026", "23 December 2026"), "h": ("Catherine Pollard nommée Secrétaire générale intérimaire", "Catherine Pollard appointed caretaker Secretary-General"), "p": ("L'Assemblée générale la nomme par acclamation, du 1er janvier au 28 février 2027. Elle sera la première femme à diriger l'ONU.", "The General Assembly appoints her by acclamation, from 1 January to 28 February 2027. She will be the first woman to lead the UN."), "hot": True},
            {"d": ("21 décembre 2026", "21 December 2026"), "h": ("Le Conseil recommande une Secrétaire générale intérimaire", "The Council recommends a caretaker Secretary-General"), "p": ("Par acclamation, le Conseil de sécurité recommande Catherine Pollard (Guyana), secrétaire générale adjointe, du 1er janvier au 28 février 2027. Elle ne pourra pas être promue Secrétaire générale. L'Assemblée générale la nomme le 23 décembre.", "By acclamation, the Security Council recommends Catherine Pollard (Guyana), an under-secretary-general, from 1 January to 28 February 2027. She cannot be promoted to Secretary-General. The General Assembly appoints her on 23 December."), "hot": True},
            {"d": ("19 décembre 2026", "19 December 2026"), "h": ("Vers un intérim", "Towards a caretaker"), "p": ("Le Conseil de sécurité publie un projet de résolution désignant Catherine Pollard, secrétaire générale adjointe, comme Secrétaire générale intérimaire.", "The Security Council publishes a draft resolution naming Catherine Pollard, an under-secretary-general, as caretaker Secretary-General.")},
            {"d": ("16 décembre 2026", "16 December 2026"), "h": ("Onzième vote indicatif : toujours l'impasse", "Eleventh straw poll: still deadlocked"), "p": ("Rebeca Grynspan reste en tête, mais chaque candidat garde au moins un découragement d'un membre permanent. Le Conseil ne prévoit plus d'autre vote avant la fin de l'année.", "Rebeca Grynspan still leads, but every candidate keeps at least one discouragement from a permanent member. The Council plans no further poll before the end of the year.")},
            {"d": ("Décembre 2026", "December 2026"), "h": ("L'inquiétude monte", "Concern grows"), "p": ("Rebeca Grynspan évoque une inquiétude croissante de voir le Conseil échouer à s'accorder avant la fin de l'année.", "Rebeca Grynspan speaks of growing concern that the Council will fail to agree before the end of the year.")},
            {"d": ("30 novembre 2026", "30 November 2026"), "h": ("Dixième vote indicatif", "Tenth straw poll"), "p": ("Rebeca Grynspan obtient 11 encouragements, mais deux membres permanents la découragent.", "Rebeca Grynspan gets 11 encouragements, but two permanent members discourage her.")},
            {"d": ("2025-2026", "2025-2026"), "h": ("Réforme ONU80", "UN80 reform"), "p": ("Face à la crise financière, António Guterres propose fusions d'agences, déménagements et suppressions de postes.", "Facing the financial crisis, António Guterres proposes agency mergers, relocations and job cuts.")},
        ],
        "src": [("PBS / AP, 23 décembre 2026", "https://pbs.org/newshour/world/united-nations-approves-caretaker-secretary-general-after-failing-to-pick-a-leader-for-the-first-time-since-1961"), ("ONU Info, 21 décembre 2026", "https://news.un.org/en/story/2026/12/1169042"), ("NBC News, 19 décembre 2026", "https://www.nbcnews.com/world/latin-america/un-security-council-set-pick-caretaker-leader-agree-new-secretary-gene-rcna615455"), ("PassBlue, 16 décembre 2026", "https://passblue.com/2026/12/16/g20-summit-fails-to-break-deadlock-over-un-chief-selection/"), ("Jewish Insider, entretien avec Rebeca Grynspan", "https://jewishinsider.com/2026/12/rebeca-grynspan-un-security-council-elect-secretary-general/"), ("Nations unies, ONU80", "https://www.un.org/un80-initiative/fr")],
    },
    "regime": {
        "intro": ("Une administration internationale indépendante des États, avec à sa tête une figure à la fois diplomatique et gestionnaire.", "An international civil service independent of states, headed by a figure who is both diplomat and manager."),
        "cards": [
            {"k": ("Article 97", "Article 97"), "h": ("Le plus haut fonctionnaire", "The chief administrative officer"), "p": ("Le Secrétaire général dirige l'administration et présente chaque année un rapport sur l'activité de l'organisation.", "The Secretary-General runs the administration and reports each year on the organisation's work.")},
            {"k": ("Article 99", "Article 99"), "h": ("Alerter le Conseil", "Alerting the Council"), "p": ("Il peut attirer l'attention du Conseil de sécurité sur toute menace contre la paix ; Guterres l'a fait pour Gaza en 2023.", "He can bring any threat to peace to the Security Council's attention; Guterres did so over Gaza in 2023.")},
            {"k": ("Article 100", "Article 100"), "h": ("L'indépendance", "Independence"), "p": ("Le personnel ne reçoit d'instructions d'aucun gouvernement.", "Staff take instructions from no government.")},
            {"k": ("Les bons offices", "Good offices"), "h": ("La médiation", "Mediation"), "p": ("Envoyés spéciaux et négociations discrètes, de Chypre au Yémen.", "Special envoys and quiet negotiations, from Cyprus to Yemen.")},
        ],
        "callout": ("Le premier Secrétaire général, Trygve Lie, aurait accueilli son successeur en lui parlant du « travail le plus impossible du monde ».", "The first Secretary-General, Trygve Lie, reportedly welcomed his successor by calling it \"the most impossible job in the world\"."),
        "src": [CHARTER, ("Secrétaire général de l'ONU", "https://www.un.org/sg/fr")],
    },
    "gov": {
        "intro": ("Les responsables au 27 décembre 2026, et la Secrétaire générale intérimaire nommée à partir du 1er janvier.", "The leaders on 27 December 2026, and the caretaker Secretary-General appointed from 1 January."),
        "people": [
            {"role": ("Secrétaire général", "Secretary-General"), "name": "António Guterres", "photo": "António Guterres",
             "text": ("Ancien Premier ministre du Portugal et ancien Haut-Commissaire pour les réfugiés. Son second mandat a été marqué par l'Ukraine, Gaza et la crise financière.", "Former Prime Minister of Portugal and former High Commissioner for Refugees. His second term was marked by Ukraine, Gaza and the financial crisis."),
             "facts": [(("En fonction depuis", "In office since"), ("1er janvier 2017", "1 January 2017")), (("Fin du mandat", "Term ends"), ("31 décembre 2026", "31 December 2026"))]},
            {"role": ("Secrétaire générale intérimaire à partir du 1er janvier", "Caretaker Secretary-General from 1 January"), "name": "Catherine Pollard", "photo": "Catherine Pollard",
             "text": ("Diplomate guyanienne, fonctionnaire de l'ONU depuis 2008, secrétaire générale adjointe chargée de la gestion depuis 2019. Elle n'était pas candidate au poste.", "Guyanese diplomat, a UN official since 2008, Under-Secretary-General for Management since 2019. She was not a candidate for the post."),
             "facts": [(("Nommée le", "Appointed on"), ("23 décembre 2026", "23 December 2026")), (("Intérim prévu", "Planned term"), ("1er janvier - 28 février 2027", "1 January - 28 February 2027"))]},
            {"role": ("Vice-Secrétaire générale", "Deputy Secretary-General"), "name": "Amina J. Mohammed", "photo": "Amina J. Mohammed",
             "text": ("Ancienne ministre nigériane de l'Environnement, chargée notamment des objectifs de développement durable.", "Former Nigerian Environment Minister, in charge notably of the Sustainable Development Goals.")},
        ],
        "table": {"h": ("Les Secrétaires généraux", "Secretaries-General"), "head": [("Nom", "Name"), ("Pays", "Country"), ("Période", "Period")],
                  "rows": [["Trygve Lie", ("Norvège", "Norway"), "1946 - 1952"], ["Dag Hammarskjöld", ("Suède", "Sweden"), "1953 - 1961"], ["U Thant", ("Birmanie", "Burma"), "1961 - 1971"],
                           ["Kurt Waldheim", ("Autriche", "Austria"), "1972 - 1981"], ["Javier Pérez de Cuéllar", ("Pérou", "Peru"), "1982 - 1991"], ["Boutros Boutros-Ghali", ("Égypte", "Egypt"), "1992 - 1996"],
                           ["Kofi Annan", "Ghana", "1997 - 2006"], ["Ban Ki-moon", ("Corée du Sud", "South Korea"), "2007 - 2016"], ["António Guterres", "Portugal", "2017 - 2026"]]},
        "src": [("Secrétaire général de l'ONU", "https://www.un.org/sg/fr")],
    },
    "elections": {
        "intro": ("Le Conseil de sécurité vote d'abord à huis clos par « votes indicatifs », puis recommande un nom à l'Assemblée générale.", "The Security Council first holds closed-door \"straw polls\", then recommends a name to the General Assembly."),
        "list": [
            {"k": ("Dixième vote indicatif, 30 novembre 2026", "Tenth straw poll, 30 November 2026"), "h": ("Grynspan en tête, sans l'accord des cinq", "Grynspan leads, without the five's agreement"),
             "p": ("Nombre d'encouragements sur 15 membres. Il en faut au moins 9, et aucun découragement d'un membre permanent.", "Number of encouragements out of 15 members. At least 9 are needed, and no discouragement from a permanent member."),
             "stack": [("Rebeca Grynspan", 11, "#009edb"), ("Lana Nusseibeh", 8, "#5b6270"), ("Carolyn Rodrigues", 8, "#7fa7d6"), ("Rafael Grossi", 7, "#a7adb8")],
             "aria": ("Encouragements au dixième vote indicatif", "Encouragements in the tenth straw poll"),
             "src": [WPSG]},
            {"k": ("Onzième vote indicatif, 16 décembre 2026", "Eleventh straw poll, 16 December 2026"), "h": ("Toujours l'impasse", "Still deadlocked"), "p": ("Aucun membre permanent ne change de position. Le Conseil se tourne alors vers une Secrétaire générale intérimaire, recommandée le 21 décembre. Les sept candidatures restent valables en 2027.", "No permanent member changes position. The Council then turns to a caretaker Secretary-General, recommended on 21 December. The seven nominations remain valid in 2027."),
             "src": [("ONU Info, 21 décembre 2026", "https://news.un.org/en/story/2026/12/1169042"), WPSG]},
        ],
        "systems": [
            {"k": ("Rotation régionale", "Regional rotation"), "h": ("Un usage, pas une règle", "A custom, not a rule"), "p": ("L'Amérique latine et les Caraïbes sont favorites en 2026, n'ayant eu qu'un Secrétaire général.", "Latin America and the Caribbean are favoured in 2026, having had only one Secretary-General.")},
            {"k": ("Une femme ?", "A woman?"), "h": ("Jamais depuis 1946", "Never since 1946"), "p": ("De nombreux États et l'Assemblée générale appellent à nommer la première Secrétaire générale.", "Many states and the General Assembly call for the first woman Secretary-General.")},
            {"k": ("Transparence", "Transparency"), "h": ("Auditions publiques", "Public hearings"), "p": ("Depuis 2016, les candidats présentent leur programme devant tous les États.", "Since 2016, candidates present their programme before all states.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession", "The succession"), ("Pour éviter un poste vacant, une intérimaire est prévue jusqu'au 28 février 2027 ; ses pouvoirs exacts, comme les grandes nominations ou l'article 99, restent discutés, selon Security Council Report.", "To avoid a vacancy, a caretaker is planned until 28 February 2027; her exact powers, such as major appointments or Article 99, are still debated, according to Security Council Report.")),
            (("La crise financière", "The financial crisis"), ("Arriérés de paiement et coupes budgétaires imposent des suppressions de postes.", "Payment arrears and budget cuts are forcing job cuts.")),
            (("L'influence", "Influence"), ("Un Secrétaire général dépend des grandes puissances qui l'ont choisi, et peut difficilement les critiquer.", "A Secretary-General depends on the great powers that chose them, and can hardly criticise them.")),
        ],
        "src": [("Nations unies, ONU80", "https://www.un.org/un80-initiative/fr"), WPSG],
    },
    "history": [
        ("1946", ("Trygve Lie, premier Secrétaire général.", "Trygve Lie, the first Secretary-General.")),
        ("1961", ("Mort de Dag Hammarskjöld dans un accident d'avion au Congo.", "Dag Hammarskjöld dies in a plane crash in Congo.")),
        ("1996", ("Les États-Unis bloquent un second mandat de Boutros Boutros-Ghali.", "The United States blocks a second term for Boutros Boutros-Ghali.")),
        ("2001", ("Kofi Annan et l'ONU reçoivent le prix Nobel de la paix.", "Kofi Annan and the UN receive the Nobel Peace Prize.")),
        ("2016", ("Premières auditions publiques des candidats.", "First public hearings of candidates.")),
        ("2026", ("Impasse sur la succession d'António Guterres : le Conseil recommande une Secrétaire générale intérimaire.", "Deadlock over António Guterres's succession: the Council recommends a caretaker Secretary-General.")),
    ],
    "lexicon": [
        (("Vote indicatif", "Straw poll"), ("Vote informel et secret du Conseil pour départager les candidats.", "An informal, secret Council vote to sort candidates.")),
        (("Bons offices", "Good offices"), ("Médiation discrète du Secrétaire général entre parties à un conflit.", "The Secretary-General's quiet mediation between parties to a conflict.")),
        (("ONU80", "UN80"), ("Plan de réforme lancé en 2025 pour les 80 ans de l'organisation.", "Reform plan launched in 2025 for the organisation's 80th anniversary.")),
    ],
    "sources": [
        (("Secrétaire général de l'ONU", "UN Secretary-General"), "https://www.un.org/sg/fr"),
        (("Charte des Nations unies", "Charter of the United Nations"), CHARTER[1]),
        (("Wikipédia, sélection du Secrétaire général 2026", "Wikipedia, 2026 Secretary-General selection"), WPSG[1]),
        (("Nations unies, ONU80", "United Nations, UN80"), "https://www.un.org/un80-initiative/fr"),
    ],
}

# ------------------------------------------------------------------------------------------------
ECOSOC = {
    "name": ("Conseil économique et social", "Economic and Social Council"),
    "date": D12,
    "region": UNI,
    "own_titles": True,
    "no_cal": True,
    "desc": ("L'ECOSOC en clair : 54 États membres, le président Amar Bendjama, la coordination des agences de l'ONU, le développement durable et les ONG. Archè, une création Stoicism.",
             "ECOSOC explained: 54 member states, President Amar Bendjama, coordinating the UN agencies, sustainable development and NGOs. Archè, a Stoicism creation."),
    "flag": FLAG,
    "lead": ("Le Conseil économique et social coordonne le travail économique, social et environnemental de l'ONU : agences, commissions, fonds et programmes. Ses 54 membres sont élus par l'Assemblée générale. Moins connu que le Conseil de sécurité, il est la porte d'entrée des ONG à l'ONU et le lieu du suivi des objectifs de développement durable.",
             "The Economic and Social Council coordinates the UN's economic, social and environmental work: agencies, commissions, funds and programmes. Its 54 members are elected by the General Assembly. Less known than the Security Council, it is NGOs' gateway to the UN and where the Sustainable Development Goals are followed up."),
    "facts": [
        (("Nature", "Nature"), ("Organe principal de l'ONU", "Principal UN organ"), ("Économie, social, environnement", "Economy, social affairs, environment")),
        (("Membres", "Members"), ("54 États", "54 states"), ("Élus pour trois ans par l'Assemblée générale", "Elected for three years by the General Assembly")),
        (("Président", "President"), ("Amar Bendjama (Algérie)", "Amar Bendjama (Algeria)"), ("Session de juillet 2026 à juillet 2027", "Session from July 2026 to July 2027")),
        (("Vote", "Voting"), ("Majorité simple", "Simple majority"), ("Un État, une voix", "One state, one vote")),
        (("Portée", "Effect"), ("Recommandations", "Recommendations"), ("Aux États et aux agences", "To states and agencies")),
        (("ONG associées", "Accredited NGOs"), ("Plus de 6 000", "More than 6,000"), ("Avec un statut consultatif", "With consultative status")),
        (("Base juridique", "Legal basis"), ("Chapitres IX et X de la Charte", "Chapters IX and X of the Charter"), ("Articles 61 à 72", "Articles 61 to 72")),
        (("Siège", "Seat"), ("New York", "New York"), ("Sessions aussi à Genève", "Sessions also in Geneva")),
    ],
    "sections": [("agenda", ("Dates et actualités", "Dates and news")), ("regime", ("Ce qu'il fait", "What it does")), ("gouvernent", ("Qui le préside", "Who chairs it")),
                 ("parlement", ("Les 54 membres", "The 54 members")),
                 ("enjeux", ("Enjeux", "Issues")), ("histoire", ("Histoire", "History")), ("lexique", ("Lexique", "Glossary")), ("sources", ("Sources", "Sources"))],
    "agenda": {
        "next": [
            {"d": ("Juillet 2027", "July 2027"), "h": ("Forum politique de haut niveau", "High-level political forum"), "p": ("Le rendez-vous annuel de suivi des objectifs de développement durable, à trois ans de l'échéance de 2030.", "The annual follow-up meeting on the Sustainable Development Goals, three years before the 2030 deadline.")},
        ],
        "next_src": [("ECOSOC", "https://ecosoc.un.org/fr")],
        "news": [
            {"d": ("23 juillet 2026", "23 July 2026"), "h": ("Amar Bendjama élu président", "Amar Bendjama elected President"), "p": ("Le représentant permanent de l'Algérie succède au Népalais Lok Bahadur Thapa. Les vice-présidents viennent d'Azerbaïdjan, du Bangladesh et du Pérou.", "Algeria's Permanent Representative succeeds Nepal's Lok Bahadur Thapa. The Vice-Presidents come from Azerbaijan, Bangladesh and Peru.")},
        ],
        "src": [("IISD, présidence de l'ECOSOC", "https://sdg.iisd.org/news/ecosoc-commences-2027-cycle-under-algerias-presidency/")],
    },
    "regime": {
        "intro": ("Un organe de coordination plutôt que de décision.", "A coordinating rather than decision-making body."),
        "cards": [
            {"k": ("Coordonner", "Coordinating"), "h": ("Le système de l'ONU", "The UN system"), "p": ("Il fait le lien entre l'ONU et les agences spécialisées comme l'OMS, l'OIT ou la FAO.", "It links the UN with specialised agencies such as the WHO, ILO and FAO.")},
            {"k": ("Commissions", "Commissions"), "h": ("Un réseau d'organes", "A network of bodies"), "p": ("Condition de la femme, statistiques, stupéfiants, commissions régionales en Afrique, Asie, Europe, Amérique latine.", "Status of Women, statistics, narcotic drugs, regional commissions in Africa, Asia, Europe and Latin America.")},
            {"k": ("Les ONG", "NGOs"), "h": ("Le statut consultatif", "Consultative status"), "p": ("Il accrédite les ONG, qui peuvent ainsi assister aux réunions et s'exprimer.", "It accredits NGOs, which can then attend meetings and speak.")},
            {"k": ("Le développement durable", "Sustainable development"), "h": ("Le suivi des ODD", "Following the SDGs"), "p": ("Chaque été, des pays présentent volontairement leurs progrès.", "Every summer, countries voluntarily present their progress.")},
        ],
        "callout": ("Le Conseil des droits de l'homme, créé en 2006, a remplacé une commission qui dépendait de l'ECOSOC ; il relève désormais de l'Assemblée générale.", "The Human Rights Council, created in 2006, replaced a commission that came under ECOSOC; it now reports to the General Assembly."),
        "src": [CHARTER, ("ECOSOC", "https://ecosoc.un.org/fr")],
    },
    "gov": {
        "intro": ("La présidence change chaque année.", "The presidency changes every year."),
        "list_h": ("Le bureau 2026-2027", "The 2026-2027 Bureau"),
        "list": [
            ("Amar Bendjama", ("Président", "President"), ("Algérie", "Algeria")),
            ("Tofig Musayev", ("Vice-président", "Vice-President"), ("Azerbaïdjan", "Azerbaijan")),
            ("Salahuddin Norman Chowdhury", ("Vice-président", "Vice-President"), "Bangladesh"),
            ("Juan Pablo Vegas Torres", ("Vice-président", "Vice-President"), ("Pérou", "Peru")),
        ],
        "src": [("IISD, présidence de l'ECOSOC", "https://sdg.iisd.org/news/ecosoc-commences-2027-cycle-under-algerias-presidency/"), ("ECOSOC, bureau", "https://ecosoc.un.org/en/about-us/bureau")],
    },
    "parl": {
        "intro": ("Chaque point est un siège. Les 54 sièges sont répartis entre les groupes régionaux ; un tiers est renouvelé chaque année.", "Each dot is a seat. The 54 seats are shared among the regional groups; a third is renewed each year."),
        "chambers": [{
            "name": ("Conseil économique et social", "Economic and Social Council"), "meta": ("54 sièges par groupe régional", "54 seats by regional group"), "rows": 4, "maj": 28,
            "groups": [["AF", ("Afrique", "Africa"), 14, AF], ["AP", ("Asie-Pacifique", "Asia-Pacific"), 11, AP], ["EE", ("Europe orientale", "Eastern Europe"), 6, EE],
                       ["GRULAC", ("Amérique latine et Caraïbes", "Latin America and Caribbean"), 10, LA], ["WEOG", ("Europe occidentale et autres", "Western Europe and others"), 13, WE]],
            "note": ("Répartition fixée par la résolution 2847 de l'Assemblée générale (1971).", "Distribution set by General Assembly resolution 2847 (1971)."),
            "src": [("ECOSOC, membres", "https://ecosoc.un.org/fr/about-us/members")],
        }],
        "cards": [
            {"k": ("Trois ans", "Three years"), "h": ("Mandats renouvelables", "Renewable terms"), "p": ("Les grandes puissances y sont presque toujours réélues.", "The great powers are almost always re-elected.")},
            {"k": ("Elargissements", "Enlargements"), "h": ("De 18 à 54", "From 18 to 54"), "p": ("Passé à 27 membres en 1965, puis 54 en 1973, avec la décolonisation.", "Raised to 27 members in 1965, then 54 in 1973, with decolonisation.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les objectifs de 2030", "The 2030 goals"), ("La plupart des objectifs de développement durable sont en retard.", "Most Sustainable Development Goals are off track.")),
            (("Un rôle flou", "A blurry role"), ("Ses critiques le jugent redondant avec l'Assemblée générale et les agences.", "Critics see it as duplicating the General Assembly and the agencies.")),
            (("L'accréditation des ONG", "NGO accreditation"), ("Certains États bloquent des ONG de défense des droits humains au comité chargé de les accréditer.", "Some states block human rights NGOs at the committee that accredits them.")),
        ],
        "src": [("ECOSOC", "https://ecosoc.un.org/fr")],
    },
    "history": [
        ("1946", ("Première session, à Londres, avec 18 membres.", "First session, in London, with 18 members.")),
        ("1946", ("Création de la Commission de la condition de la femme.", "Commission on the Status of Women created.")),
        ("1965", ("Passage à 27 membres.", "Enlarged to 27 members.")),
        ("1973", ("Passage à 54 membres.", "Enlarged to 54 members.")),
        ("2006", ("La Commission des droits de l'homme cède la place au Conseil des droits de l'homme.", "The Human Rights Commission gives way to the Human Rights Council.")),
        ("2015", ("Chargé du suivi des objectifs de développement durable.", "Put in charge of following up the Sustainable Development Goals.")),
    ],
    "lexicon": [
        (("ODD", "SDGs"), ("Les 17 objectifs de développement durable adoptés en 2015 pour 2030.", "The 17 Sustainable Development Goals adopted in 2015 for 2030.")),
        (("Statut consultatif", "Consultative status"), ("Accréditation qui permet à une ONG de participer aux travaux de l'ONU.", "Accreditation that lets an NGO take part in UN work.")),
        (("Institution spécialisée", "Specialised agency"), ("Organisation autonome liée à l'ONU par un accord, comme l'OMS ou l'Unesco.", "An autonomous organisation linked to the UN by agreement, such as the WHO or Unesco.")),
    ],
    "sources": [
        (("ECOSOC", "ECOSOC"), "https://ecosoc.un.org/fr"),
        (("Charte des Nations unies", "Charter of the United Nations"), CHARTER[1]),
        (("IISD, présidence de l'ECOSOC", "IISD, ECOSOC presidency"), "https://sdg.iisd.org/news/ecosoc-commences-2027-cycle-under-algerias-presidency/"),
    ],
}
