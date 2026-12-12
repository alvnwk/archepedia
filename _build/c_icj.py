"""Archè · Cour internationale de justice / International Court of Justice. Vérifié le 12 décembre 2026."""
from common import ISSUES_I
from c_un import ORG, AF, AP, EE, LA, WE

D12 = ("12 décembre 2026", "12 December 2026")

ICJ = {
    "name": ("Cour internationale de justice", "International Court of Justice"),
    "date": D12,
    "region": ORG,
    "own_titles": True,
    "desc": ("La CIJ en clair : la cour de l'ONU qui juge les différends entre États, ses 15 juges, le président Iwasawa Yuji, l'arrêt Gambie c. Myanmar sur le génocide des Rohingyas, l'affaire Afrique du Sud c. Israël et les avis consultatifs. Archè, une création Nova Civic.",
             "The ICJ explained: the UN court that settles disputes between states, its 15 judges, President Iwasawa Yuji, the Gambia v. Myanmar judgment on the Rohingya genocide, South Africa v. Israel and the advisory opinions. Archè, a Nova Civic creation."),
    "flag": ["#5b92e5", "#ffffff", "#5b92e5"],
    "lead": ("L'organe judiciaire principal des Nations unies. Elle tranche les différends entre États, jamais entre personnes, et donne des avis juridiques aux organes de l'ONU. Ses arrêts sont obligatoires mais elle n'a aucun moyen de les faire appliquer. Le 19 novembre 2026, elle a jugé pour la première fois un État responsable d'un génocide commis sur son sol : le Myanmar, contre les Rohingyas.",
             "The principal judicial organ of the United Nations. It settles disputes between states, never between individuals, and gives legal opinions to UN bodies. Its judgments are binding but it has no means of enforcing them. On 19 November 2026, it found for the first time a state responsible for a genocide committed on its own soil: Myanmar, against the Rohingya."),
    "facts": [
        (("Nature", "Nature"), ("Organe judiciaire de l'ONU", "UN judicial organ"), ("L'un des six organes principaux", "One of the six principal organs")),
        (("Texte fondateur", "Founding text"), ("Statut de la Cour", "Statute of the Court"), ("Annexé à la Charte des Nations unies, 1945", "Annexed to the UN Charter, 1945")),
        (("Président", "President"), ("Iwasawa Yuji", "Iwasawa Yuji"), ("Juge japonais, président depuis mars 2025", "Japanese judge, President since March 2025")),
        (("Vice-présidente", "Vice-President"), ("Julia Sebutinde", "Julia Sebutinde"), ("Juge ougandaise, depuis février 2024", "Ugandan judge, since February 2024")),
        (("Juges", "Judges"), ("15", "15"), ("Élus pour neuf ans par l'Assemblée générale et le Conseil de sécurité", "Elected for nine years by the General Assembly and the Security Council")),
        (("Qui peut la saisir", "Who can bring a case"), ("Les États", "States"), ("Et, pour un avis, les organes de l'ONU", "And, for an opinion, UN bodies")),
        (("Siège", "Seat"), ("Palais de la Paix, La Haye", "Peace Palace, The Hague"), ("Pays-Bas", "Netherlands")),
        (("Langues", "Languages"), ("Français et anglais", "French and English"), ("Les deux langues officielles de la Cour", "The Court's two official languages")),
    ],
    "sections": [("agenda", ("Dates et actualités", "Dates and news")), ("regime", ("Le fonctionnement", "How it works")), ("gouvernent", ("Qui dirige", "Who leads")),
                 ("parlement", ("Les 15 juges", "The 15 judges")), ("partis", ("Les grandes affaires", "Major cases")), ("elections", ("Élections des juges", "Election of judges")),
                 ("enjeux", ("Enjeux", "Issues")), ("histoire", ("Histoire", "History")), ("lexique", ("Lexique", "Glossary")), ("sources", ("Sources", "Sources"))],
    "agenda": {
        "next": [
            {"d": ("6 février 2027", "6 February 2027"), "h": ("Renouvellement d'un tiers de la Cour", "A third of the Court renewed"), "p": ("Les mandats de cinq juges expirent le 5 février 2027 ; leurs successeurs, élus par l'Assemblée générale et le Conseil de sécurité, entrent en fonction le lendemain. Les juges élisent ensuite leur président.", "Five judges' terms expire on 5 February 2027; their successors, elected by the General Assembly and the Security Council, take office the next day. The judges then elect their President.")},
        ],
        "next_src": [("CIJ, membres de la Cour", "https://www.icj-cij.org/current-members")],
        "news": [
            {"d": ("19 novembre 2026", "19 November 2026"), "h": ("Le Myanmar responsable d'un génocide", "Myanmar responsible for genocide"), "p": ("Par 9 voix contre 6, la Cour juge que les opérations de l'armée birmane de 2017 contre les Rohingyas constituaient un génocide. Elle ordonne au Myanmar de punir les responsables, d'organiser restitution et réparations.", "By 9 votes to 6, the Court finds that the Myanmar army's 2017 operations against the Rohingya amounted to genocide. It orders Myanmar to punish those responsible and to provide restitution and reparations."), "hot": True},
            {"d": ("21 mai 2026", "21 May 2026"), "h": ("Avis sur le droit de grève", "Opinion on the right to strike"), "p": ("À la demande de l'Organisation internationale du travail, la Cour estime que le droit de grève est protégé par la convention n° 87.", "At the request of the International Labour Organization, the Court finds that the right to strike is protected by Convention No. 87.")},
            {"d": ("22 octobre 2025", "22 October 2025"), "h": ("Avis sur les obligations d'Israël envers l'ONU", "Opinion on Israel's obligations towards the UN"), "p": ("La Cour rappelle qu'Israël, puissance occupante, doit faciliter l'aide humanitaire des Nations unies, dont l'UNRWA, dans les territoires palestiniens.", "The Court recalls that Israel, as occupying power, must facilitate UN humanitarian aid, including UNRWA, in the Palestinian territories.")},
            {"d": ("23 juillet 2025", "23 July 2025"), "h": ("Avis historique sur le climat", "Landmark climate opinion"), "p": ("À l'unanimité, la Cour juge que les États ont l'obligation juridique de protéger le système climatique ; y manquer peut engager leur responsabilité.", "Unanimously, the Court finds that states have a legal obligation to protect the climate system; failing to do so can engage their responsibility.")},
        ],
        "src": [("ONU Info, arrêt Myanmar", "https://media.un.org/unifeed/en/asset/d369/d3691296"), ("Wikipédia, affaire du génocide des Rohingyas", "https://en.wikipedia.org/wiki/Rohingya_genocide_case"), ("CIJ, communiqué du 21 mai 2026", "https://www.icj-cij.org/sites/default/files/case-related/191/191-20260521-pre-01-00-en.pdf")],
    },
    "regime": {
        "intro": ("Une cour d'États, au cœur de la Charte des Nations unies, mais qui ne peut juger que les pays qui ont accepté sa compétence.", "A court of states, at the heart of the UN Charter, but one that can only try countries that have accepted its jurisdiction."),
        "cards": [
            {"k": ("Les affaires contentieuses", "Contentious cases"), "h": ("Entre États", "Between states"), "p": ("Frontières, traités, usage de la force, génocide : un État en attaque un autre. L'arrêt est définitif et obligatoire pour les parties.", "Borders, treaties, use of force, genocide: one state sues another. The judgment is final and binding on the parties.")},
            {"k": ("Les avis consultatifs", "Advisory opinions"), "h": ("Pour l'ONU", "For the UN"), "p": ("L'Assemblée générale, le Conseil de sécurité ou une agence peuvent demander un avis juridique. Il n'est pas obligatoire, mais pèse lourd.", "The General Assembly, the Security Council or an agency can request a legal opinion. It is not binding but carries great weight.")},
            {"k": ("Le consentement", "Consent"), "h": ("La clé de sa compétence", "The key to its jurisdiction"), "p": ("Un État doit l'accepter : par un accord, une clause d'un traité (comme la convention sur le génocide) ou une déclaration générale, faite par 74 pays.", "A state must accept it: by agreement, a treaty clause (such as the Genocide Convention) or a general declaration, made by 74 countries.")},
            {"k": ("Les mesures conservatoires", "Provisional measures"), "h": ("L'urgence", "Urgency"), "p": ("En attendant l'arrêt, la Cour peut ordonner des mesures pour protéger les droits en jeu, comme dans Afrique du Sud c. Israël en 2024.", "Pending judgment, the Court can order measures to protect the rights at stake, as in South Africa v. Israel in 2024.")},
            {"k": ("L'exécution", "Enforcement"), "h": ("Le Conseil de sécurité", "The Security Council"), "p": ("Si un État n'applique pas un arrêt, l'autre partie peut saisir le Conseil, où joue le veto (article 94 de la Charte).", "If a state ignores a judgment, the other party can turn to the Council, where the veto applies (Article 94 of the Charter).")},
            {"k": ("Le Greffe", "The Registry"), "h": ("L'administration", "Administration"), "p": ("Il assure le fonctionnement de la Cour. Greffier : Philippe Gautier.", "It runs the Court. Registrar: Philippe Gautier.")},
        ],
        "callout": ("À ne pas confondre avec la Cour pénale internationale, également installée à La Haye, qui juge des personnes pour génocide, crimes de guerre et crimes contre l'humanité.", "Not to be confused with the International Criminal Court, also in The Hague, which tries individuals for genocide, war crimes and crimes against humanity."),
        "src": [("Statut de la CIJ", "https://www.icj-cij.org/fr/statut"), ("CIJ, la Cour", "https://www.icj-cij.org/fr/la-cour")],
    },
    "gov": {
        "intro": ("Les responsables de la Cour au 12 décembre 2026.", "The Court's leaders on 12 December 2026."),
        "people": [
            {"role": ("Président de la Cour", "President of the Court"), "name": "Iwasawa Yuji", "photo": "Yuji Iwasawa",
             "text": ("Professeur de droit international à Tokyo, ancien président du Comité des droits de l'homme de l'ONU, juge depuis 2018. Élu président après le départ de Nawaf Salam, devenu Premier ministre du Liban.", "Professor of international law in Tokyo, former chair of the UN Human Rights Committee, a judge since 2018. Elected President after Nawaf Salam left to become Prime Minister of Lebanon."),
             "facts": [(("Président depuis", "President since"), ("3 mars 2025", "3 March 2025"))]},
            {"role": ("Vice-présidente", "Vice-President"), "name": "Julia Sebutinde", "photo": "Julia Sebutinde",
             "text": ("Juge ougandaise, ancienne juge du Tribunal spécial pour la Sierra Leone, juge à la CIJ depuis 2012.", "Ugandan judge, formerly of the Special Court for Sierra Leone, an ICJ judge since 2012."),
             "facts": [(("Vice-présidente depuis", "Vice-President since"), ("6 février 2024", "6 February 2024"))]},
        ],
        "list_h": ("Les autres juges", "The other judges"),
        "list": [
            ("Peter Tomka", ("Slovaquie", "Slovakia"), ""), ("Ronny Abraham", ("France", "France"), ""), ("Xue Hanqin", ("Chine", "China"), ""),
            ("Dalveer Bhandari", ("Inde", "India"), ""), ("Georg Nolte", ("Allemagne", "Germany"), ""), ("Hilary Charlesworth", ("Australie", "Australia"), ""),
            ("Leonardo Nemer Caldeira Brant", ("Brésil", "Brazil"), ""), ("Juan Manuel Gómez Robledo", ("Mexique", "Mexico"), ""), ("Sarah Cleveland", ("États-Unis", "United States"), ""),
            ("Bogdan Aurescu", ("Roumanie", "Romania"), ""), ("Dire Tladi", ("Afrique du Sud", "South Africa"), ""), ("Mahmoud Hmoud", ("Jordanie", "Jordan"), ""),
            ("Phoebe Okowa", ("Kenya", "Kenya"), ""),
        ],
        "src": [("CIJ, membres actuels", "https://www.icj-cij.org/current-members")],
    },
    "parl": {
        "intro": ("Chaque point est un juge. Survolez-le (ou touchez-le sur téléphone) pour voir son groupe régional. Par tradition, les cinq membres permanents du Conseil de sécurité ont souvent un juge, mais ce n'est pas une règle : le Royaume-Uni n'en a plus depuis 2018, ni la Russie depuis 2024.", "Each dot is a judge. Hover over it (or tap it on a phone) to see their regional group. By tradition, the five permanent Security Council members often have a judge, but it is not a rule: the UK has had none since 2018, nor Russia since 2024."),
        "chambers": [{
            "name": ("La Cour", "The Court"), "meta": ("15 juges par groupe régional", "15 judges by regional group"), "rows": 2, "maj": 8,
            "groups": [["AF", ("Afrique", "Africa"), 3, AF], ["AP", ("Asie-Pacifique", "Asia-Pacific"), 4, AP], ["EE", ("Europe orientale", "Eastern Europe"), 2, EE],
                       ["GRULAC", ("Amérique latine et Caraïbes", "Latin America and Caribbean"), 2, LA], ["WEOG", ("Europe occidentale et autres", "Western Europe and others"), 4, WE]],
            "note": ("Les décisions se prennent à la majorité des juges présents ; en cas d'égalité, la voix du président l'emporte.", "Decisions are taken by a majority of the judges present; in a tie, the President has the casting vote."),
            "src": [("CIJ, membres actuels", "https://www.icj-cij.org/current-members")],
        }],
        "cards": [
            {"k": ("Indépendance", "Independence"), "h": ("Ils ne représentent pas leur pays", "They do not represent their country"), "p": ("Les juges siègent à titre personnel et ne peuvent exercer aucune autre fonction.", "Judges sit in a personal capacity and may hold no other office.")},
            {"k": ("Juges ad hoc", "Judges ad hoc"), "h": ("Un siège pour chaque partie", "A seat for each party"), "p": ("Un État sans juge de sa nationalité peut en désigner un pour son affaire.", "A state with no judge of its nationality can appoint one for its case.")},
            {"k": ("Opinions", "Opinions"), "h": ("Le désaccord est public", "Disagreement is public"), "p": ("Les juges peuvent joindre une opinion individuelle ou dissidente à l'arrêt.", "Judges may attach a separate or dissenting opinion to a judgment.")},
        ],
    },
    "parties": {
        "intro": ("Quelques affaires parmi celles inscrites au rôle de la Cour.", "A few of the cases on the Court's list."),
        "list": [
            (("Gambie c. Myanmar", "The Gambia v. Myanmar"), "2019", ("Génocide reconnu", "Genocide found"), ("Arrêt du 19 novembre 2026 : le Myanmar est responsable du génocide des Rohingyas en 2017. Une première pour un génocide commis par un État sur son sol.", "Judgment of 19 November 2026: Myanmar is responsible for the 2017 genocide of the Rohingya. A first for a genocide committed by a state on its own soil.")),
            (("Afrique du Sud c. Israël", "South Africa v. Israel"), "2023", ("En cours", "Pending"), ("Accusation de génocide à Gaza. La Cour a ordonné en 2024 des mesures conservatoires, dont l'accès de l'aide humanitaire ; l'arrêt au fond n'est pas attendu avant plusieurs années.", "Genocide accusation over Gaza. In 2024 the Court ordered provisional measures, including humanitarian access; a merits judgment is not expected for several years.")),
            (("Ukraine c. Russie", "Ukraine v. Russia"), "2022", ("En cours", "Pending"), ("Kiev conteste l'accusation de « génocide » invoquée par Moscou pour justifier l'invasion. En 2022, la Cour a ordonné à la Russie de suspendre ses opérations militaires, sans effet.", "Kyiv disputes the \"genocide\" claim Moscow used to justify the invasion. In 2022 the Court ordered Russia to suspend its military operations, to no effect.")),
            (("Avis sur le climat", "Climate opinion"), "2025", ("Avis rendu", "Opinion delivered"), ("Demandé par l'Assemblée générale à l'initiative du Vanuatu ; la Cour reconnaît des obligations juridiques des États face au changement climatique.", "Requested by the General Assembly at Vanuatu's initiative; the Court recognises states' legal obligations on climate change.")),
            (("Avis sur l'occupation israélienne", "Opinion on the Israeli occupation"), "2024", ("Avis rendu", "Opinion delivered"), ("La Cour juge illicite l'occupation des territoires palestiniens et demande qu'elle cesse au plus vite.", "The Court finds the occupation of the Palestinian territories unlawful and calls for it to end as rapidly as possible.")),
        ],
        "src": [("CIJ, affaires", "https://www.icj-cij.org/fr/affaires"), ("Just Security, Gambie c. Myanmar", "https://justsecurity.org/166036/collection-gambia-myanmar-icj")],
    },
    "elections": {
        "intro": ("Les juges sont élus par deux organes de l'ONU qui votent séparément.", "Judges are elected by two UN organs voting separately."),
        "list": [
            {"k": ("Tous les trois ans", "Every three years"), "h": ("Cinq sièges renouvelés", "Five seats renewed"), "p": ("Un candidat doit obtenir la majorité absolue à la fois à l'Assemblée générale et au Conseil de sécurité, sans veto. Les tours se répètent jusqu'à ce que les deux organes s'accordent.", "A candidate needs an absolute majority in both the General Assembly and the Security Council, with no veto. Rounds are repeated until both organs agree."),
             "src": [("Statut de la CIJ, articles 4 à 12", "https://www.icj-cij.org/fr/statut")]},
            {"k": ("Sièges vacants", "Vacancies"), "h": ("Élections partielles", "By-elections"), "p": ("Un juge qui part est remplacé pour la fin de son mandat : ce fut le cas en 2025 après le départ de Nawaf Salam, remplacé par Mahmoud Hmoud.", "A departing judge is replaced for the rest of the term: this happened in 2025 after Nawaf Salam left, replaced by Mahmoud Hmoud."),
             "src": [("CIJ, membres actuels", "https://www.icj-cij.org/current-members")]},
        ],
        "systems": [
            {"k": ("Juges", "Judges"), "h": ("Neuf ans, renouvelables", "Nine years, renewable"), "p": ("Pas plus d'un juge par nationalité.", "No more than one judge per nationality.")},
            {"k": ("Président", "President"), "h": ("Trois ans", "Three years"), "p": ("Élu par les juges parmi eux, au scrutin secret.", "Elected by the judges from among themselves, by secret ballot.")},
            {"k": ("Greffier", "Registrar"), "h": ("Sept ans", "Seven years"), "p": ("Élu par la Cour.", "Elected by the Court.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'application des arrêts", "Compliance"), ("Sans police ni sanctions propres, la Cour compte sur la bonne volonté des États et sur un Conseil de sécurité paralysé par le veto.", "With no police or sanctions of its own, the Court relies on states' goodwill and on a Security Council paralysed by the veto.")),
            (("Une Cour très sollicitée", "A Court in high demand"), ("Jamais elle n'a eu autant d'affaires : génocide, climat, guerre en Ukraine, Proche-Orient.", "It has never had so many cases: genocide, climate, the war in Ukraine, the Middle East.")),
            (("Le génocide redéfini ?", "Genocide redefined?"), ("L'arrêt Myanmar relance le débat sur la manière de prouver l'intention génocidaire, au cœur de l'affaire Afrique du Sud c. Israël.", "The Myanmar judgment revives debate on how to prove genocidal intent, central to South Africa v. Israel.")),
            (("La compétence limitée", "Limited jurisdiction"), ("Seuls 74 États acceptent sa compétence générale ; aucun membre permanent du Conseil de sécurité sauf le Royaume-Uni.", "Only 74 states accept its general jurisdiction; no permanent Security Council member except the UK.")),
        ],
        "src": [("CIJ", "https://www.icj-cij.org/fr"), ("Opinio Juris, symposium Myanmar", "https://opiniojuris.org/2026/12/10/symposium-reflecting-on-the-icj-judgment-in-the-gambia-v-myanmar-the-rohingya-genocide-a-failure-of-multilateral-cooperation-and-prevention/")],
    },
    "history": [
        ("1899", ("Création de la Cour permanente d'arbitrage à La Haye.", "The Permanent Court of Arbitration is created in The Hague.")),
        ("1922", ("La Cour permanente de justice internationale, liée à la Société des Nations, s'installe au Palais de la Paix.", "The Permanent Court of International Justice, linked to the League of Nations, sits in the Peace Palace.")),
        ("1945", ("La Charte des Nations unies crée la CIJ.", "The UN Charter creates the ICJ.")),
        ("1946", ("Première séance de la Cour.", "The Court's first sitting.")),
        ("1949", ("Premier arrêt : Détroit de Corfou (Royaume-Uni c. Albanie).", "First judgment: Corfu Channel (United Kingdom v. Albania).")),
        ("1986", ("Nicaragua c. États-Unis : Washington condamné, refuse l'arrêt.", "Nicaragua v. United States: Washington loses and rejects the judgment.")),
        ("2007", ("Bosnie c. Serbie : Srebrenica qualifié de génocide, la Serbie jugée coupable de ne pas l'avoir empêché.", "Bosnia v. Serbia: Srebrenica ruled a genocide, Serbia found to have failed to prevent it.")),
        ("2024", ("Avis sur l'occupation israélienne ; mesures dans Afrique du Sud c. Israël.", "Opinion on the Israeli occupation; measures in South Africa v. Israel.")),
        ("2025", ("Avis historique sur le climat.", "Landmark climate opinion.")),
        ("2026", ("Le Myanmar reconnu responsable d'un génocide.", "Myanmar found responsible for genocide.")),
    ],
    "lexicon": [
        (("Arrêt", "Judgment"), ("Décision définitive et obligatoire dans une affaire entre États.", "A final, binding decision in a case between states.")),
        (("Avis consultatif", "Advisory opinion"), ("Réponse juridique à une question posée par un organe de l'ONU ; non obligatoire.", "A legal answer to a question from a UN body; not binding.")),
        (("Clause facultative", "Optional clause"), ("Déclaration par laquelle un État accepte d'avance la compétence de la Cour (article 36 du Statut).", "A declaration by which a state accepts the Court's jurisdiction in advance (Article 36 of the Statute).")),
        (("Mesures conservatoires", "Provisional measures"), ("Ordres d'urgence pour protéger des droits en attendant l'arrêt.", "Emergency orders to protect rights pending judgment.")),
        (("Erga omnes", "Erga omnes"), ("Obligation due à tous : c'est pourquoi la Gambie a pu poursuivre le Myanmar sans être elle-même victime.", "An obligation owed to all: why the Gambia could sue Myanmar without being a victim itself.")),
    ],
    "sources": [
        (("Cour internationale de justice, site officiel", "International Court of Justice, official site"), "https://www.icj-cij.org/fr"),
        (("Statut de la Cour", "Statute of the Court"), "https://www.icj-cij.org/fr/statut"),
        (("CIJ, membres actuels", "ICJ, current members"), "https://www.icj-cij.org/current-members"),
        (("Wikipédia : affaire du génocide des Rohingyas", "Wikipedia: Rohingya genocide case"), "https://en.wikipedia.org/wiki/Rohingya_genocide_case"),
        (("Just Security, Gambie c. Myanmar", "Just Security, The Gambia v. Myanmar"), "https://justsecurity.org/166036/collection-gambia-myanmar-icj"),
    ],
}
