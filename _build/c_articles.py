"""Archè : rubrique « Articles » (/fr/articles/, /articles/).

Chaque article est une « case » de la page d'index : titre, photo, pays (balise principale),
mots-clés (balises de recherche), date et résumé. La case mène à la page de l'article.
Les faits viennent des fiches, elles-mêmes sourcées ; chaque article cite ses sources.

Champs d'un article :
  id       identifiant interne ; slug : (adresse FR, adresse EN)
  date     date de vérification (FR, EN)
  country  clé de fiche (« france », « germany »…), affichée avec son drapeau
  tags     identifiants de mots-clés pris dans TAGS
  photo    {"src", "w", "h", "alt", "credit", "lic", "page"} (licence libre uniquement)
  body     liste de blocs : ("p", texte), ("h", titre), ("steps", [(date, titre, texte)]), ("list", [texte]), ("box", titre, texte)
"""

DATE = ("13 décembre 2026", "13 December 2026")

# Mots-clés communs à tous les pays (identifiant, (FR, EN)). Un article en cite plusieurs par leur identifiant.
TAGS = [
    ("elections", ("Élections", "Elections")),
    ("presidentielles", ("Présidentielles", "Presidential elections")),
    ("legislatives", ("Législatives", "Legislative elections")),
    ("europeennes", ("Européennes", "European elections")),
    ("municipales", ("Municipales", "Local elections")),
    ("referendum", ("Référendum", "Referendum")),
    ("vote", ("Comment voter", "How to vote")),
    ("parlement", ("Parlement", "Parliament")),
    ("constitution", ("Constitution", "Constitution")),
    ("motion-de-censure", ("Motion de censure", "No-confidence motion")),
    ("destitution", ("Destitution", "Impeachment")),
    ("partis", ("Partis politiques", "Political parties")),
    ("budget", ("Budget", "Budget")),
    ("mandat-d-arret", ("Mandat d'arrêt", "Arrest warrant")),
    ("guerre", ("Guerre et conflits", "War and conflict")),
    ("coup-d-etat", ("Coup d'État", "Coup")),
    ("diplomatie", ("Diplomatie", "Diplomacy")),
    ("union-europeenne", ("Union européenne", "European Union")),
    ("onu", ("ONU", "United Nations")),
    ("droits-humains", ("Droits humains", "Human rights")),
]

ARTICLES = [
    {
        "id": "presidentielle-2027",
        "slug": ("presidentielle-2027", "french-presidential-election-2027"),
        "date": ("13 décembre 2026", "13 December 2026"),
        "country": "france",
        "tags": ["elections", "presidentielles", "vote", "constitution", "parlement"],
        "title": ("Présidentielle 2027 : le calendrier et les règles, étape par étape",
                  "France's 2027 presidential election: the timetable and the rules, step by step"),
        "summary": ("Premier tour prévu le 18 avril, second le 2 mai : parrainages, inscription sur les listes, mode de scrutin et ce qui se passe après l'élection.",
                    "First round planned for 18 April, run-off on 2 May: sponsorships, voter registration, the voting system and what happens after the election."),
        "photo": {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/db/Palais_de_l%27%C3%89lys%C3%A9e_2019.jpg/960px-Palais_de_l%27%C3%89lys%C3%A9e_2019.jpg",
                  "w": 960, "h": 640, "alt": ("Le palais de l'Élysée, résidence du président de la République, à Paris", "The Élysée Palace, the French president's residence, in Paris"),
                  "credit": "Leynadmar, 2019", "lic": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:Palais_de_l%27%C3%89lys%C3%A9e_2019.jpg"},
        "body": [
            ("box", ("En bref", "In brief"),
             ("Les Français éliront leur président au printemps 2027, pour cinq ans. Le premier tour est prévu le 18 avril et le second le 2 mai. Emmanuel Macron, élu en 2017 et réélu en 2022, ne peut pas se représenter : la Constitution limite à deux le nombre de mandats consécutifs.",
              "The French will elect their president in spring 2027, for five years. The first round is planned for 18 April and the run-off for 2 May. Emmanuel Macron, elected in 2017 and re-elected in 2022, cannot run again: the constitution limits presidents to two consecutive terms.")),
            ("h", ("Le calendrier", "The timetable")),
            ("steps", [
                (("Début 2027", "Early 2027"), ("Les parrainages", "Sponsorships"),
                 ("Chaque candidat doit recueillir 500 signatures d'élus (maires, parlementaires, conseillers départementaux et régionaux…) venant d'au moins 30 départements ou collectivités d'outre-mer. Le Conseil constitutionnel les publie au fur et à mesure.",
                  "Each candidate must gather 500 signatures from elected officials (mayors, members of parliament, departmental and regional councillors…) from at least 30 departments or overseas territories. The Constitutional Council publishes them as they come in.")),
                (("Mars 2027", "March 2027"), ("La liste officielle des candidats", "The official list of candidates"),
                 ("Le Conseil constitutionnel arrête la liste quelques semaines avant le premier tour. Avant cette date, il n'y a que des candidats déclarés, pas de candidats officiels.",
                  "The Constitutional Council sets the list a few weeks before the first round. Until then there are only declared candidates, not official ones.")),
                (("Mars 2027", "March 2027"), ("Dernier délai pour s'inscrire", "Registration deadline"),
                 ("On peut s'inscrire sur les listes électorales jusqu'au sixième vendredi avant le scrutin, en ligne sur service-public.fr, en mairie ou par courrier.",
                  "Voters can register until the sixth Friday before the vote, online at service-public.fr, at the town hall or by post.")),
                (("18 avril 2027", "18 April 2027"), ("Premier tour", "First round"),
                 ("Si un candidat obtient plus de la moitié des suffrages exprimés, il est élu dès ce soir-là. Cela n'est jamais arrivé sous la Ve République.",
                  "If a candidate wins more than half of the votes cast, they are elected that evening. This has never happened under the Fifth Republic.")),
                (("2 mai 2027", "2 May 2027"), ("Second tour", "Run-off"),
                 ("Seuls les deux candidats arrivés en tête au premier tour peuvent s'y présenter. Celui qui obtient le plus de voix est élu.",
                  "Only the two candidates who came first and second in the first round can take part. Whoever wins the most votes is elected.")),
                (("13 mai 2027", "13 May 2027"), ("Passation de pouvoir", "Handover"),
                 ("Fin du mandat d'Emmanuel Macron et prise de fonctions du nouveau président.",
                  "Emmanuel Macron's term ends and the new president takes office.")),
            ]),
            ("p", ("Les 18 avril et 2 mai sont les dates prévues à ce jour ; elles deviennent définitives avec le décret de convocation des électeurs.",
                   "18 April and 2 May are the dates planned so far; they become final with the decree convening voters.")),
            ("h", ("Comment fonctionne le vote", "How the vote works")),
            ("list", [
                ("Le président est élu au suffrage universel direct, au scrutin majoritaire à deux tours (article 7 de la Constitution).",
                 "The president is elected by direct universal suffrage, in a two-round majority vote (Article 7 of the constitution)."),
                ("Peuvent voter les Françaises et les Français de 18 ans et plus inscrits sur les listes électorales, y compris ceux qui vivent à l'étranger.",
                 "French citizens aged 18 and over who are on the electoral roll can vote, including those living abroad."),
                ("Le vote par procuration est possible : on confie son vote à un autre électeur, même inscrit dans une autre commune.",
                 "Proxy voting is possible: a voter can ask another voter to cast their ballot, even one registered in another town."),
                ("Les bulletins blancs sont comptés à part, mais ne sont pas des suffrages exprimés.",
                 "Blank ballots are counted separately but are not counted as votes cast."),
            ]),
            ("h", ("Qui peut se présenter", "Who can run")),
            ("p", ("Il faut être de nationalité française, avoir au moins 18 ans, être électeur, réunir les 500 parrainages et déposer une déclaration de patrimoine. Les dépenses de campagne sont plafonnées et contrôlées ; l'État rembourse une partie des frais, beaucoup plus largement pour les candidats qui dépassent 5 % des voix.",
                   "Candidates must be French nationals, at least 18, registered voters, gather the 500 sponsorships and file a declaration of assets. Campaign spending is capped and audited; the state refunds part of the costs, far more generously for candidates who win more than 5% of the vote.")),
            ("p", ("Archè ne présente pas les candidats avant la publication de la liste officielle et ne publie pas de sondages.",
                   "Archè does not present the candidates before the official list is published, and does not publish polls.")),
            ("h", ("Et après ?", "What comes next?")),
            ("p", ("Le nouveau président nomme le Premier ministre. Depuis 2024, aucune majorité ne domine l'Assemblée nationale : il pourra garder cette Assemblée ou la dissoudre pour provoquer des élections législatives, comme Emmanuel Macron l'avait fait en juin 2024. Sans dissolution, les prochaines législatives auront lieu en 2029.",
                   "The new president appoints the prime minister. Since 2024, no majority has controlled the National Assembly: the president can keep this Assembly or dissolve it to call a legislative election, as Emmanuel Macron did in June 2024. Without a dissolution, the next legislative election is due in 2029.")),
        ],
        "links": [("france", ("La fiche France", "The France profile")), ("elections", ("Toutes les prochaines élections", "All upcoming elections")),
                  ("understand", ("Les notions expliquées", "Key notions explained"))],
        "sources": [
            (("Constitution, articles 6 et 7 (Légifrance)", "Constitution, Articles 6 and 7 (Légifrance)"), "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356"),
            (("Conseil constitutionnel, élection présidentielle", "Constitutional Council, presidential election"), "https://www.conseil-constitutionnel.fr/"),
            (("Service-public.fr, inscription sur les listes", "Service-public.fr, voter registration"), "https://www.service-public.fr/particuliers/vosdroits/F1367"),
            (("Vie-publique.fr, l'élection présidentielle", "Vie-publique.fr, the presidential election"), "https://www.vie-publique.fr/"),
        ],
    },
]
