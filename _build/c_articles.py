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
  sections liste de sections : {"id", "t": (FR, EN), "blocks": [...], "src": [(libellé, adresse)]}
           blocs : ("p", texte), ("steps", [(date, titre, texte)]), ("list", [texte]), ("box", titre, texte),
           ("hero",) pour la photo, ("cands", [candidat]), ("mini", [(nom, (FR, EN), lien facultatif ((FR, EN), adresse))])
  candidat {"name", "party", "photo" (fichier Commons ou None), "was", "status", "prog": [texte], "links": [(libellé, adresse)], "src": [(libellé, adresse)]}
"""

DATE = ("14 décembre 2026", "14 December 2026")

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


# Photos des candidats (Wikimedia Commons, licence libre) : nom du fichier -> vignette, licence et auteur.
CAND_PHOTOS = {
 "Marine Le Pen 2025 (cropped).jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/81/Marine_Le_Pen_2025_%28cropped%29.jpg/500px-Marine_Le_Pen_2025_%28cropped%29.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 666,
  "lic": "CC0",
  "artist": "Vox España, 2025",
  "page": "https://commons.wikimedia.org/wiki/File:Marine_Le_Pen_2025_(cropped).jpg"
 },
 "Edouard Philippe 3x4 crop.jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a3/Edouard_Philippe_3x4_crop.jpg/500px-Edouard_Philippe_3x4_crop.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 667,
  "lic": "CC0",
  "artist": "Wasasaq8, 2024",
  "page": "https://commons.wikimedia.org/wiki/File:Edouard_Philippe_3x4_crop.jpg"
 },
 "Gabriel Attal in 2026 (2).jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4c/Gabriel_Attal_in_2026_%282%29.jpg/500px-Gabriel_Attal_in_2026_%282%29.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 666,
  "lic": "CC BY 4.0",
  "artist": "Stenbocki maja, 2026",
  "page": "https://commons.wikimedia.org/wiki/File:Gabriel_Attal_in_2026_(2).jpg"
 },
 "David Lisnard en 2026 (cropped).jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/80/David_Lisnard_en_2026_%28cropped%29.jpg/500px-David_Lisnard_en_2026_%28cropped%29.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 667,
  "lic": "CC BY-SA 4.0",
  "artist": "Grégor Sauvagère, 2026",
  "page": "https://commons.wikimedia.org/wiki/File:David_Lisnard_en_2026_(cropped).jpg"
 },
 "Bruno Retailleau in December 2025.jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/72/Bruno_Retailleau_in_December_2025.jpg/500px-Bruno_Retailleau_in_December_2025.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 665,
  "lic": "CC BY 4.0",
  "artist": "Thomas Bresson, 2025",
  "page": "https://commons.wikimedia.org/wiki/File:Bruno_Retailleau_in_December_2025.jpg"
 },
 "1720448398743 20240708 GLUCKSMANN Raphael FR 006.jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1f/1720448398743_20240708_GLUCKSMANN_Raphael_FR_006.jpg/500px-1720448398743_20240708_GLUCKSMANN_Raphael_FR_006.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 643,
  "lic": "© Union européenne, Parlement européen",
  "artist": "Parlement européen, 2024",
  "page": "https://commons.wikimedia.org/wiki/File:1720448398743_20240708_GLUCKSMANN_Raphael_FR_006.jpg"
 },
 "Jean Luc Mélenchon en mai 2026- 55261894422 (cropped).jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3e/Jean_Luc_M%C3%A9lenchon_en_mai_2026-_55261894422_%28cropped%29.jpg/500px-Jean_Luc_M%C3%A9lenchon_en_mai_2026-_55261894422_%28cropped%29.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 667,
  "lic": "CC BY 4.0",
  "artist": "jlm2017.fr, 2026",
  "page": "https://commons.wikimedia.org/wiki/File:Jean_Luc_M%C3%A9lenchon_en_mai_2026-_55261894422_(cropped).jpg"
 },
 "Éric Zemmour, BFM TV, mai 2022 (52121678246).jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f5/%C3%89ric_Zemmour%2C_BFM_TV%2C_mai_2022_%2852121678246%29.jpg/500px-%C3%89ric_Zemmour%2C_BFM_TV%2C_mai_2022_%2852121678246%29.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 661,
  "lic": "CC BY-SA 2.0",
  "artist": "Anh De France, 2022",
  "page": "https://commons.wikimedia.org/wiki/File:%C3%89ric_Zemmour,_BFM_TV,_mai_2022_(52121678246).jpg"
 },
 "Fabien Roussel 2022 (cropped).jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/00/Fabien_Roussel_2022_%28cropped%29.jpg/500px-Fabien_Roussel_2022_%28cropped%29.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 667,
  "lic": "CC BY-SA 4.0",
  "artist": "Zouhaïr Nakara, 2021",
  "page": "https://commons.wikimedia.org/wiki/File:Fabien_Roussel_2022_(cropped).jpg"
 },
 "Launch Republique Solidaire 2010-06-19 n04.jpg": {
  "thumb": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/71/Launch_Republique_Solidaire_2010-06-19_n04.jpg/500px-Launch_Republique_Solidaire_2010-06-19_n04.jpg?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail",
  "w": 500,
  "h": 750,
  "lic": "CC BY 2.5",
  "artist": "Marie-Lan Nguyen, 2010",
  "page": "https://commons.wikimedia.org/wiki/File:Launch_Republique_Solidaire_2010-06-19_n04.jpg"
 }
}

_LCP_PHIL = "https://lcp.fr/actualites/presidentielle-2027-edouard-philippe-promet-des-reformes-radicales-pour-relancer-sa"
_PS_PHIL = "https://www.publicsenat.fr/actualites/politique/capitalisation-suppression-de-250-000-postes-de-fonctionnaires-autonomie-des-ecoles-fin-des-35-heures-aides-pour-les-familles-edouard-philippe-presente-son-projet-massif-et"

CANDIDATES = [
    {"name": "Gabriel Attal", "party": ("Renaissance", "Renaissance"),
     "photo": "Gabriel Attal in 2026 (2).jpg",
     "was": ("Premier ministre en 2024, le plus jeune de la Ve République. Auparavant ministre de l'Éducation nationale (2023), porte-parole du gouvernement et ministre des Comptes publics. Député des Hauts-de-Seine, secrétaire général de Renaissance depuis 2024.",
             "Prime minister in 2024, the youngest of the Fifth Republic. Before that minister of education (2023), government spokesman and minister for public accounts. Member of parliament for Hauts-de-Seine, secretary general of Renaissance since 2024."),
     "status": ("Candidat déclaré, pour le parti fondé par Emmanuel Macron.", "Declared candidate, for the party founded by Emmanuel Macron."),
     "prog": [
         ("Quatre « chantiers » annoncés : l'école, les salaires, les frontières et l'intelligence artificielle.",
          "Four announced priorities: schools, wages, borders and artificial intelligence."),
         ("Finances publiques : un plan budgétaire présenté le 2 juillet 2026, avec 100 000 départs volontaires de fonctionnaires.",
          "Public finances: a budget plan presented on 2 July 2026, including 100,000 voluntary departures of civil servants."),
         ("Europe : une France et une Europe « souveraines » et plus fortes, au cœur de son projet.",
          "Europe: a \"sovereign\", stronger France and Europe at the heart of his plan."),
     ],
     "links": [(("Le site de Renaissance", "Renaissance's website"), "https://parti-renaissance.fr/")],
     "src": [(("Sud Radio", "Sud Radio"), "https://www.sudradio.fr/societe/ecole-salaires-frontieres-et-ia-les-quatre-chantiers-capitaux-presidentiels-de-gabriel-attal"),
             (("MoneyVox", "MoneyVox"), "https://www.moneyvox.fr/impot/actualites/109548/attal-veut-100-000-departs-volontaires-de-fonctionnaires-et-impunite-budgetaire-zero"),
             (("Toute l'Europe", "Toute l'Europe"), "https://www.touteleurope.eu/vie-politique-des-etats-membres/programmes-de-la-presidentielle-2027-l-europe-souveraine-dans-le-programme-de-gabriel-attal/")]},

    {"name": "Raphaël Glucksmann", "party": ("Place publique, soutenu par le Parti socialiste", "Place Publique, backed by the Socialist Party"),
     "photo": "1720448398743 20240708 GLUCKSMANN Raphael FR 006.jpg",
     "was": ("Essayiste, cofondateur de Place publique en 2018. Député européen depuis 2019 ; il a conduit la liste PS-Place publique aux européennes de 2019 et de 2024.",
             "Essayist, co-founder of Place Publique in 2018. Member of the European Parliament since 2019; he led the Socialist-Place Publique list in the 2019 and 2024 European elections."),
     "status": ("Désigné le 11 octobre 2026 par la primaire du PS, de Place publique et de la GRS, dès le premier tour (66 % des voix).",
                "Chosen on 11 October 2026 by the primary of the Socialist Party, Place Publique and the GRS, in the first round (66% of the vote)."),
     "prog": [
         ("Écologie : une « République écologique », avec environ 200 milliards d'euros d'investissements annoncés ; renouvelables et nucléaire.",
          "Ecology: an \"ecological Republic\", with about 200 billion euros of announced investment; renewables and nuclear power."),
         ("Europe : une « Europe puissance », avec une défense européenne renforcée.",
          "Europe: a \"powerful Europe\", with a stronger European defence."),
         ("Travail et industrie : « défendre le travail plutôt que la rente », relocaliser des usines.",
          "Work and industry: \"defend work rather than unearned income\", bring factories back."),
         ("Le programme complet n'était pas encore publié à la date de vérification.",
          "The full programme had not yet been published at the date checked."),
     ],
     "links": [(("Le site de Place publique", "Place Publique's website"), "https://place-publique.eu/")],
     "src": [(("Public Sénat", "Public Sénat"), "https://www.publicsenat.fr/actualites/politique/primaire-de-la-gauche-raphael-glucksmann-plie-le-match-et-remporte-le-scrutin-des-le-premier-tour-avec-66"),
             (("Public Sénat, programme", "Public Sénat, programme"), "https://www.publicsenat.fr/actualites/politique/presidentielle-2027-raphael-glucksmann-met-200-milliards-sur-la-table-et-invite-le-senat-a-voter-en-faveur-dune-future-republique-ecologique"),
             (("Toute l'Europe", "Toute l'Europe"), "https://www.touteleurope.eu/vie-politique-des-etats-membres/programmes-de-la-presidentielle-2027-l-europe-puissante-de-raphael-glucksmann/")]},

    {"name": "Marine Le Pen", "party": ("Rassemblement national", "National Rally"),
     "photo": "Marine Le Pen 2025 (cropped).jpg",
     "was": ("Députée du Pas-de-Calais depuis 2017, présidente du groupe RN à l'Assemblée. Présidente du Front national, devenu Rassemblement national, de 2011 à 2021. Candidate en 2012, 2017 et 2022 ; qualifiée au second tour en 2017 et 2022.",
             "Member of parliament for Pas-de-Calais since 2017, leader of the RN group in the Assembly. Leader of the National Front, renamed National Rally, from 2011 to 2021. Candidate in 2012, 2017 and 2022; reached the run-off in 2017 and 2022."),
     "status": ("Candidature annoncée le 7 juillet 2026, le jour où la cour d'appel de Paris l'a condamnée dans l'affaire des assistants parlementaires européens mais a réduit sa peine d'inéligibilité (15 mois fermes, déjà effectués). Elle a formé un pourvoi en cassation.",
                "Candidacy announced on 7 July 2026, the day the Paris appeal court convicted her in the European parliamentary assistants case but reduced her ineligibility sentence (15 months, already served). She has appealed to the Court of Cassation."),
     "prog": [
         ("Pouvoir d'achat : hausse des salaires de 10 % encouragée, revalorisation des pensions et du minimum vieillesse.",
          "Purchasing power: a 10% pay rise encouraged, higher pensions and old-age minimum income."),
         ("Immigration et sécurité, thèmes centraux du RN : réduire l'immigration, renforcer les contrôles aux frontières et la présence des forces de l'ordre.",
          "Immigration and security, the RN's core themes: reduce immigration, tighten border controls and put more police on the ground."),
         ("Finances publiques : économies sur les dépenses, contribution française au budget de l'Union européenne réduite.",
          "Public finances: spending cuts and a smaller French contribution to the EU budget."),
     ],
     "links": [(("Le site du Rassemblement national", "The National Rally's website"), "https://rassemblementnational.fr/")],
     "src": [(("Cour d'appel de Paris, communiqué", "Paris appeal court, press release"), "https://www.cours-appel.justice.fr/sites/default/files/2026-07/20260707%20-%20CA%20Paris%20-%20CP.pdf"),
             (("franceinfo", "franceinfo"), "https://www.franceinfo.fr/replay-radio/le-decryptage-eco/entre-defense-du-pouvoir-d-achat-et-seduction-des-entreprises-marine-le-pen-entretient-une-ligne-parfois-difficile-a-concilier_8065598.html"),
             (("France 24", "France 24"), "https://www.france24.com/fr/info-en-continu/20260707-in%C3%A9ligibilit%C3%A9-d%C3%A9tournements-ce-que-dit-la-d%C3%A9cision-condamnant-marine-le-pen-en-appel")]},

    {"name": "David Lisnard", "party": ("Nouvelle Énergie", "New Energy"),
     "photo": "David Lisnard en 2026 (cropped).jpg",
     "was": ("Maire de Cannes depuis 2014 et conseiller départemental des Alpes-Maritimes. Il a quitté Les Républicains et préside son propre mouvement, Nouvelle Énergie.",
             "Mayor of Cannes since 2014 and departmental councillor in Alpes-Maritimes. He left The Republicans and leads his own movement, New Energy."),
     "status": ("Candidat déclaré ; il a défendu l'idée d'une primaire de la droite et du centre.", "Declared candidate; he has argued for a primary of the right and centre."),
     "prog": [
         ("Réduire fortement la dépense publique, déréglementer et décentraliser, pour augmenter les salaires nets.",
          "Cut public spending sharply, deregulate and decentralise, in order to raise take-home pay."),
         ("Baisser les impôts de production ; développer la retraite par capitalisation.",
          "Cut production taxes; develop funded pensions."),
         ("École : libre choix de l'établissement, fin de la carte scolaire.",
          "Schools: free choice of school, end of catchment areas."),
         ("Europe : réformer les institutions européennes sans remettre en cause l'appartenance de la France.",
          "Europe: reform the EU institutions without questioning France's membership."),
     ],
     "links": [(("Son programme vu par Toute l'Europe", "His programme, by Toute l'Europe"), "https://www.touteleurope.eu/vie-politique-des-etats-membres/programmes-de-la-presidentielle-2027-l-europe-des-projets-de-david-lisnard/")],
     "src": [(("La Gazette France", "La Gazette France"), "https://www.lagazettefrance.fr/article/secu-ouverte-au-prive-contrat-de-travail-unique-plus-de-carte-scolaire-lisnard-precise-son-programme"),
             (("Acteurs publics", "Acteurs publics"), "https://acteurspublics.fr/articles/reforme-de-letat-david-lisnard-defend-un-etat-moins-bureaucratique-et-plus-decentralise/")]},

    {"name": "Jean-Luc Mélenchon", "party": ("La France insoumise", "France Unbowed"),
     "photo": "Jean Luc Mélenchon en mai 2026- 55261894422 (cropped).jpg",
     "was": ("Sénateur de l'Essonne (1986-2000, 2004-2010), ministre délégué à l'Enseignement professionnel (2000-2002), député européen (2009-2017) puis député des Bouches-du-Rhône (2017-2022). Fondateur de La France insoumise en 2016. Candidat en 2012, 2017 et 2022 (troisième, avec 21,95 %).",
             "Senator for Essonne (1986-2000, 2004-2010), junior minister for vocational education (2000-2002), member of the European Parliament (2009-2017), then member of parliament for Bouches-du-Rhône (2017-2022). Founded France Unbowed in 2016. Candidate in 2012, 2017 and 2022 (third, with 21.95%)."),
     "status": ("Candidat pour la quatrième fois, annoncé le 3 mai 2026. Le 13 décembre 2026, les adhérents des Écologistes ont approuvé un accord de coalition : Marine Tondelier retire sa candidature et le soutient.",
                "Running for the fourth time, announced on 3 May 2026. On 13 December 2026, members of Les Écologistes approved a coalition agreement: Marine Tondelier withdraws and backs him."),
     "prog": [
         ("Programme : « L'Avenir en commun », 5e édition publiée le 6 novembre 2026, 1 069 mesures dont 238 nouvelles ; l'écologie y passe en premier.",
          "Programme: \"L'Avenir en commun\" (A Shared Future), 5th edition published on 6 November 2026, 1,069 measures including 238 new ones; ecology comes first."),
         ("SMIC à 1 700 euros ; retour d'un impôt sur la fortune avec un volet climatique ; impôt sur le revenu à 14 tranches.",
          "Minimum wage at 1,700 euros; a wealth tax restored, with a climate component; income tax with 14 brackets."),
         ("Sortie du commandement intégré de l'OTAN.", "Leave NATO's integrated command."),
         ("Le chiffrage complet est annoncé pour début 2027.", "Full costing is promised for early 2027."),
     ],
     "links": [(("Le site de campagne", "Campaign website"), "https://melenchon2027.fr/")],
     "src": [(("LCP", "LCP"), "https://lcp.fr/actualites/presidentielle-2027-ce-qui-change-dans-le-nouveau-programme-de-jean-luc-melenchon-444841"),
             (("France 24, accord avec les Écologistes", "France 24, agreement with Les Écologistes"), "https://www.france24.com/fr/france/20261210-france-presidentielle-2027-les-ecologistes-se-prononcent-accord-coalition-la-france-insoumise-tondelier-melenchon"),
             (("Libération, 13 décembre 2026", "Libération, 13 December 2026"), "https://www.liberation.fr/politique/en-direct-presidentielle-2027-un-premier-grand-meeting-a-lyon-pour-david-lisnard-un-nouveau-crash-test-20261213_F5KYSNOMLBHBNJDEMEIP6IEWNM/")]},

    {"name": "Édouard Philippe", "party": ("Horizons", "Horizons"),
     "photo": "Edouard Philippe 3x4 crop.jpg",
     "was": ("Premier ministre de 2017 à 2020, sous Emmanuel Macron. Maire du Havre (2010-2017, puis depuis 2020), ancien député de Seine-Maritime. Il a fondé le parti Horizons en 2021.",
             "Prime minister from 2017 to 2020, under Emmanuel Macron. Mayor of Le Havre (2010-2017, and again since 2020), former member of parliament for Seine-Maritime. He founded the Horizons party in 2021."),
     "status": ("Candidat déclaré. Il a présenté le 18 novembre 2026 un premier volume de programme (142 propositions) ; un second est annoncé pour début 2027.",
                "Declared candidate. On 18 November 2026 he presented a first volume of his programme (142 proposals); a second is due in early 2027."),
     "prog": [
         ("Finances publiques : forte baisse des dépenses, 250 000 postes de fonctionnaires en moins.",
          "Public finances: deep spending cuts, 250,000 fewer civil service posts."),
         ("Travail : fin des 35 heures ; une part de retraite par capitalisation.",
          "Work: end of the 35-hour week; partly funded pensions."),
         ("École : plus d'autonomie pour les établissements, une refonte qu'il présente comme la plus importante depuis Jules Ferry.",
          "Schools: more autonomy for schools, an overhaul he presents as the biggest since Jules Ferry."),
         ("Méthode : une vingtaine d'ordonnances dès juillet 2027 s'il est élu.", "Method: about twenty ordinances from July 2027 if elected."),
     ],
     "links": [(("Le site d'Horizons", "Horizons' website"), "https://horizonsleparti.fr/")],
     "src": [(("LCP", "LCP"), _LCP_PHIL), (("Public Sénat", "Public Sénat"), _PS_PHIL),
             (("Euronews", "Euronews"), "https://fr.euronews.com/2026/10/09/presidentielle-2027-edouard-philippe-mise-sur-le-travail-et-la-reduction-des-depenses-publ")]},

    {"name": "Bruno Retailleau", "party": ("Les Républicains", "The Republicans"),
     "photo": "Bruno Retailleau in December 2025.jpg",
     "was": ("Sénateur de la Vendée de 2004 à 2024, puis à nouveau depuis 2025 ; il a présidé le groupe LR au Sénat. Ministre de l'Intérieur de septembre 2024 à octobre 2025. Président des Républicains depuis 2025.",
             "Senator for Vendée from 2004 to 2024, and again since 2025; he led the LR group in the Senate. Minister of the interior from September 2024 to October 2025. Leader of The Republicans since 2025."),
     "status": ("Désigné le 19 avril 2026 par un vote des adhérents de LR (73,8 %), sans primaire.", "Chosen on 19 April 2026 by a vote of LR members (73.8%), without a primary."),
     "prog": [
         ("Institutions : une réforme de la Constitution comme première grande réforme.",
          "Institutions: a constitutional reform as his first major reform."),
         ("Finances publiques : un plan d'économies de 197 milliards d'euros d'ici 2032 pour ramener le déficit sous 3 % du PIB ; moins de fonctionnaires dans les fonctions support.",
          "Public finances: a 197-billion-euro savings plan by 2032 to bring the deficit below 3% of GDP; fewer civil servants in support roles."),
         ("Logement : relancer la construction et l'accession à la propriété.", "Housing: boost construction and home ownership."),
         ("Europe : une « Europe des États », certaines mesures exigeant l'accord des partenaires ou une révision des traités.",
          "Europe: a \"Europe of nations\", some measures requiring partners' agreement or treaty changes."),
     ],
     "links": [(("Le site des Républicains", "The Republicans' website"), "https://republicains.fr/")],
     "src": [(("Public Sénat, désignation", "Public Sénat, nomination"), "https://www.publicsenat.fr/actualites/politique/presidentielle-bruno-retailleau-designe-candidat-par-les-adherents-lr"),
             (("LCP, plan d'économies", "LCP, savings plan"), "https://lcp.fr/actualites/face-a-une-france-quasiment-en-faillite-bruno-retailleau-presente-un-plan-d-economies-de"),
             (("Toute l'Europe", "Toute l'Europe"), "https://www.touteleurope.eu/vie-politique-des-etats-membres/presidentielle-2027-l-europe-des-etats-dans-le-programme-de-bruno-retailleau/")]},

    {"name": "Fabien Roussel", "party": ("Parti communiste français", "French Communist Party"),
     "photo": "Fabien Roussel 2022 (cropped).jpg",
     "was": ("Secrétaire national du PCF depuis 2018. Député du Nord de 2017 à 2024, maire de Saint-Amand-les-Eaux depuis 2025. Candidat en 2022 (2,28 %).",
             "National secretary of the PCF since 2018. Member of parliament for Nord from 2017 to 2024, mayor of Saint-Amand-les-Eaux since 2025. Candidate in 2022 (2.28%)."),
     "status": ("Candidature officialisée le 6 septembre 2026, pour « un projet de rupture » ; le PCF présente son propre candidat, distinct de LFI.",
                "Candidacy made official on 6 September 2026, for \"a project of radical change\"; the PCF runs its own candidate, separate from LFI."),
     "prog": [
         ("Salaires : une hausse importante du salaire minimum.", "Wages: a significant rise in the minimum wage."),
         ("Impôts : taxer davantage les grandes fortunes et les multinationales.", "Taxes: higher taxes on large fortunes and multinationals."),
         ("Services publics, travail et planification écologique, avec le nucléaire et les renouvelables.",
          "Public services, work and ecological planning, with nuclear and renewables."),
     ],
     "links": [(("Le site du PCF", "The PCF's website"), "https://www.pcf.fr/")],
     "src": [(("franceinfo", "franceinfo"), "https://www.franceinfo.fr/elections/presidentielle/le-communiste-fabien-roussel-officialise-sa-candidature-a-l-election-presidentielle-de-2027-pour-defendre-un-projet-de-rupture_8179856.html"),
             (("Le Temps", "Le Temps"), "https://www.letemps.ch/en/world/france/communist-fabien-roussel-officially-announces-candidacy-for-french-presidential-election")]},

    {"name": "Dominique de Villepin", "party": ("La France humaniste", "Humanist France"),
     "photo": "Launch Republique Solidaire 2010-06-19 n04.jpg",
     "was": ("Premier ministre de 2005 à 2007, sous Jacques Chirac. Auparavant secrétaire général de l'Élysée (1995-2002), ministre des Affaires étrangères (2002-2004), connu pour son discours à l'ONU contre la guerre en Irak en 2003, puis ministre de l'Intérieur. Il dirige La France humaniste depuis 2025.",
             "Prime minister from 2005 to 2007, under Jacques Chirac. Before that secretary general of the Élysée (1995-2002), foreign minister (2002-2004), known for his 2003 UN speech against the Iraq war, then interior minister. He has led Humanist France since 2025."),
     "status": ("Candidature annoncée le 20 novembre 2026, avec un programme de 258 propositions, « Réussir à nouveau ».",
                "Candidacy announced on 20 November 2026, with a 258-proposal programme, \"Succeed again\"."),
     "prog": [
         ("Première mesure : remettre en ordre les comptes publics ; un « big bang » fiscal et une « nouvelle abolition des privilèges ».",
          "First measure: put the public accounts in order; a tax \"big bang\" and a \"new abolition of privileges\"."),
         ("Successions : exonération en ligne directe jusqu'à un million d'euros.", "Inheritance: no tax for direct heirs up to one million euros."),
         ("Retraites : un an de concertation, puis un référendum prévu en avril 2028.", "Pensions: a year of consultation, then a referendum planned for April 2028."),
         ("Institutions : vote dès 16 ans, vote obligatoire, retour de l'ENA.", "Institutions: voting from 16, compulsory voting, return of the ENA civil service school."),
     ],
     "links": [(("Son programme vu par LCP", "His programme, by LCP"), "https://lcp.fr/actualites/presidentielle-2027-que-retenir-des-258-propositions-du-programme-de-dominique-de")],
     "src": [(("LCP", "LCP"), "https://lcp.fr/actualites/presidentielle-2027-dominique-villepin-veut-une-nouvelle-abolition-des-privileges-et-un"),
             (("Public Sénat", "Public Sénat"), "https://www.publicsenat.fr/actualites/politique/dominique-de-villepin-annonce-sa-candidature-a-lelection-presidentielle-une-decision-lourde-et-difficile-declare-t-il"),
             (("Acteurs publics", "Acteurs publics"), "https://acteurspublics.fr/articles/lance-dans-la-presidentielle-dominique-de-villepin-veut-retablir-lena-et-creer-une-inspection-interministerielle-independante/")]},

    {"name": "Éric Zemmour", "party": ("Reconquête", "Reconquête"),
     "photo": "Éric Zemmour, BFM TV, mai 2022 (52121678246).jpg",
     "was": ("Journaliste et essayiste, longtemps chroniqueur au Figaro et à la télévision. Fondateur et président de Reconquête depuis 2021. Candidat en 2022 (7,07 %).",
             "Journalist and essayist, long a columnist for Le Figaro and on television. Founder and leader of Reconquête since 2021. Candidate in 2022 (7.07%)."),
     "status": ("Candidature officialisée en septembre 2026 ; c'est sa deuxième campagne présidentielle.", "Candidacy made official in September 2026; his second presidential campaign."),
     "prog": [
         ("Thèmes mis en avant : immigration, identité nationale et sécurité, avec une politique pénale plus sévère.",
          "Main themes: immigration, national identity and security, with tougher criminal justice."),
         ("Économie : protection des entreprises françaises et soutien aux PME.", "Economy: protecting French firms and supporting small businesses."),
         ("Au 19 septembre 2026, Reconquête n'avait pas publié de programme écrit pour 2027.",
          "As of 19 September 2026, Reconquête had not published a written programme for 2027."),
     ],
     "links": [(("Annonce de sa candidature (Public Sénat)", "Candidacy announcement (Public Sénat)"), "https://www.publicsenat.fr/actualites/politique/eric-zemmour-officialise-sa-candidature-a-la-presidentielle-2027")],
     "src": [(("LCP", "LCP"), "https://lcp.fr/actualites/presidentielle-2027-eric-zemmour-officialise-sa-candidature-441871"),
             (("L'Essentiel de l'éco", "L'Essentiel de l'éco"), "https://lessentieldeleco.fr/8508-zemmour-et-la-remigration-qui-est-vise/")]},
]

# Autres candidatures déclarées (ordre alphabétique) : (nom, (précision FR, EN))
OTHERS = [
    ("Nathalie Arthaud", ("Lutte ouvrière, porte-parole du parti, candidate en 2012, 2017 et 2022", "Lutte Ouvrière, party spokeswoman, candidate in 2012, 2017 and 2022"),
     (("Le site de Lutte ouvrière", "Lutte Ouvrière's website"), "https://www.lutte-ouvriere.org/")),
    ("François Asselineau", ("Union populaire républicaine, qu'il préside depuis 2007", "Popular Republican Union, which he has led since 2007"),
     (("Le site de l'UPR", "The UPR's website"), "https://www.upr.fr/")),
    ("Delphine Batho", ("Génération écologie, députée des Deux-Sèvres, ancienne ministre de l'Écologie", "Ecology Generation, member of parliament for Deux-Sèvres, former ecology minister"),
     (("Le site de Génération écologie", "Ecology Generation's website"), "https://www.generationecologie.fr/")),
    ("Olivier Becht", ("député, ancien ministre du Commerce extérieur ; candidature recensée par les encyclopédies, peu couverte par la presse", "member of parliament, former foreign trade minister; candidacy listed by encyclopedias, little press coverage"),
     (("Sa fiche Wikipédia", "His Wikipedia page"), "https://en.wikipedia.org/wiki/Olivier_Becht")),
    ("Xavier Bertrand", ("président de la région Hauts-de-France depuis 2016, ancien ministre, candidat indépendant", "president of the Hauts-de-France region since 2016, former minister, running as an independent"),
     (("Sa candidature (LCP)", "His candidacy (LCP)"), "https://lcp.fr/actualites/2027-figure-de-la-droite-xavier-bertrand-confirme-qu-il-sera-candidat-a-l-election")),
    ("Nicolas Dupont-Aignan", ("Debout la France, ancien député de l'Essonne", "Debout la France, former member of parliament for Essonne"),
     (("Le site de Debout la France", "Debout la France's website"), "https://www.debout-la-france.fr/")),
    ("Jean-Michel Fauvergue", ("ancien député, ancien chef du RAID ; candidature recensée par les encyclopédies, peu couverte par la presse", "former member of parliament, former head of the RAID police unit; candidacy listed by encyclopedias, little press coverage"),
     (("Sa fiche Wikipédia", "His Wikipedia page"), "https://en.wikipedia.org/wiki/Jean-Michel_Fauvergue")),
    ("Anasse Kazib", ("Révolution permanente, syndicaliste cheminot", "Révolution Permanente, railway trade unionist"),
     (("Le site de Révolution permanente", "Révolution Permanente's website"), "https://www.revolutionpermanente.fr/")),
    ("Selma Labib", ("porte-parole du NPA-Révolutionnaires, conductrice de bus", "spokeswoman for NPA-Révolutionnaires, bus driver"),
     (("Le site du NPA-Révolutionnaires", "NPA-Révolutionnaires' website"), "https://npa-revolutionnaires.org/")),
    ("Francis Lalanne", ("chanteur, sans parti", "singer, no party"),
     (("Sa candidature (La Libre)", "His candidacy (La Libre)"), "https://www.lalibre.be/international/europe/2026/08/19/francis-lalanne-officiellement-candidat-a-la-presidentielle-2027-IYHINYS4IJG43AHUFIS2XZVX54/")),
    ("Florian Philippot", ("Les Patriotes, ancien député européen", "The Patriots, former member of the European Parliament"),
     (("Le parti, sur Wikipédia", "The party, on Wikipedia"), "https://en.wikipedia.org/wiki/The_Patriots_(France)")),
    ("Natacha Polony", ("journaliste et essayiste, sans parti", "journalist and essayist, no party"),
     (("Sa candidature (LCP)", "Her candidacy (LCP)"), "https://lcp.fr/actualites/natacha-polony-annonce-sa-candidature-a-l-election-presidentielle-443808")),
    ("Teddy Riner", ("judoka, champion olympique, sans parti", "judoka, Olympic champion, no party"),
     (("Sa candidature (LCP)", "His candidacy (LCP)"), "https://lcp.fr/actualites/le-judoka-teddy-riner-annonce-sa-candidature-a-l-election-presidentielle-de-2027-444920")),
]

# Retraits et ralliements
RALLY = [
    ("Marine Tondelier", ("Les Écologistes : retire sa candidature et soutient Jean-Luc Mélenchon, après le vote des adhérents du 10 au 13 décembre 2026", "Les Écologistes: withdraws and backs Jean-Luc Mélenchon, after the members' vote of 10-13 December 2026")),
    ("François Ruffin", ("Debout ! : renonce en novembre 2026", "Debout!: drops out in November 2026")),
    ("Clémentine Autain", ("L'Après : renonce en juillet 2026 et soutient Jean-Luc Mélenchon", "L'Après: drops out in July 2026 and backs Jean-Luc Mélenchon")),
    ("Karim Bouamrane", ("Parti socialiste : se retire le 3 décembre 2026 et soutient Raphaël Glucksmann", "Socialist Party: withdraws on 3 December 2026 and backs Raphaël Glucksmann")),
    ("Gérald Darmanin", ("Renaissance : soutient Édouard Philippe", "Renaissance: backs Édouard Philippe")),
    ("Michel Barnier, Valérie Pécresse, Laurent Wauquiez", ("Les Républicains : soutiennent Bruno Retailleau", "The Republicans: back Bruno Retailleau")),
    ("Éric Ciotti, Marion Maréchal", ("soutiennent Marine Le Pen", "back Marine Le Pen")),
    ("François Hollande", ("ancien président : doit faire connaître sa décision en février 2027", "former president: due to announce his decision in February 2027")),
]

_ELY = {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/db/Palais_de_l%27%C3%89lys%C3%A9e_2019.jpg/960px-Palais_de_l%27%C3%89lys%C3%A9e_2019.jpg",
        "w": 960, "h": 640, "alt": ("Le palais de l'Élysée, résidence du président de la République, à Paris", "The Élysée Palace, the French president's residence, in Paris"),
        "credit": "Leynadmar, 2019", "lic": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:Palais_de_l%27%C3%89lys%C3%A9e_2019.jpg"}

_WIKI = (("Wikipédia (anglais) : élection présidentielle française de 2027", "Wikipedia: 2027 French presidential election"), "https://en.wikipedia.org/wiki/2027_French_presidential_election")
_TLE = (("Toute l'Europe : les candidats déjà déclarés", "Toute l'Europe: candidates already declared"), "https://www.touteleurope.eu/vie-politique-des-etats-membres/presidentielle-2027-qui-sont-les-candidats-deja-declares/")

_EUROPA = {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a2/Bruxelles_-_Europa_building_%2823559441005%29.jpg/960px-Bruxelles_-_Europa_building_%2823559441005%29.jpg",
           "w": 960, "h": 640, "alt": ("Le bâtiment Europa à Bruxelles, où se réunissent les chefs d'État et de gouvernement de l'Union", "The Europa building in Brussels, where the EU heads of state and government meet"),
           "credit": "Fred Romero", "lic": "CC BY 2.0", "page": "https://commons.wikimedia.org/wiki/File:Bruxelles_-_Europa_building_(23559441005).jpg"}

_COM_MFF = (("Commission européenne : budget 2028-2034", "European Commission: 2028-2034 budget"), "https://commission.europa.eu/strategy-and-policy/eu-budget/long-term-eu-budget/eu-budget-2028-2034_en")
_EP_MFF = (("Parlement européen, service de recherche : le budget à long terme", "European Parliament Research Service: the long-term budget"), "https://research.europarl.europa.eu/home/topics/budgetary-affairs/BUDGET/mff-2028-2034.html")
_TFUE = (("Traité sur le fonctionnement de l'UE, articles 311 et 312 (EUR-Lex)", "Treaty on the Functioning of the EU, Articles 311 and 312 (EUR-Lex)"), "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016E312")

ARTICLE_MFF = {
    "id": "budget-ue-2028-2034",
    "slug": ("budget-ue-2028-2034", "eu-budget-2028-2034"),
    "date": ("14 décembre 2026", "14 December 2026"),
    "country": "eu",
    "tags": ["budget", "union-europeenne", "parlement"],
    "title": ("Budget européen 2028-2034 : ce qui se négocie et pourquoi c'est bloqué",
              "The EU's 2028-2034 budget: what is being negotiated and why it is stuck"),
    "summary": ("Près de 2 000 milliards d'euros proposés par la Commission, un compromis plus bas sur la table, l'unanimité des 27 et l'accord du Parlement : le sommet décisif est reporté à janvier 2027.",
                "Nearly €2 trillion proposed by the Commission, a lower compromise on the table, unanimity among the 27 and Parliament's consent: the decisive summit is postponed to January 2027."),
    "photo": _EUROPA,
    "sections": [
        {"id": "en-bref", "t": ("En bref", "In brief"), "blocks": [
            ("hero",),
            ("box", ("L'essentiel", "Key points"),
             ("Tous les sept ans, les 27 pays de l'Union fixent ensemble combien l'UE pourra dépenser et pour quoi : agriculture, aide aux régions, recherche, défense, action extérieure. Le prochain cadre couvre 2028 à 2034. La Commission a proposé en juillet 2025 un budget d'environ 2 000 milliards d'euros ; le compromis présenté en novembre 2026 par António Costa, président du Conseil européen, est plus bas. Le sommet qui devait trancher en décembre est reporté à la seconde moitié de janvier 2027.",
              "Every seven years, the EU's 27 countries decide together how much the Union may spend and on what: farming, help for regions, research, defence, external action. The next framework covers 2028 to 2034. In July 2025 the Commission proposed a budget of about €2 trillion; the compromise put forward in November 2026 by António Costa, President of the European Council, is lower. The summit that was due to decide in December has been postponed to the second half of January 2027.")),
            ("p", ("Archè présente les propositions et les positions telles que les rapportent les institutions et la presse, sans prendre parti. Les montants sont en euros courants sauf mention contraire.",
                   "Archè sets out the proposals and positions as reported by the institutions and the press, without taking sides. Amounts are in current euros unless stated otherwise.")),
        ]},
        {"id": "comprendre", "t": ("Ce qu'est le « cadre financier pluriannuel »", "What the multiannual financial framework is"), "blocks": [
            ("p", ("Le cadre financier pluriannuel (CFP) fixe, pour sept ans, des plafonds de dépenses par grande politique. Chaque budget annuel de l'Union doit ensuite tenir sous ces plafonds. Le budget européen représente environ 1 % du revenu national brut de l'Union : il est bien plus petit que les budgets nationaux, mais il finance l'essentiel de la politique agricole commune, les fonds pour les régions les moins riches et de grands programmes comme Erasmus+ ou la recherche.",
                   "The multiannual financial framework (MFF) sets spending ceilings for each major policy area over seven years. Each annual EU budget must then stay under those ceilings. The EU budget amounts to about 1% of the Union's gross national income: far smaller than national budgets, but it pays for most of the common agricultural policy, the funds for less wealthy regions and large programmes such as Erasmus+ and research.")),
            ("p", ("Le cadre actuel couvre 2021 à 2027. Il s'y ajoute le plan de relance NextGenerationEU, financé par un emprunt commun pendant la pandémie. Ce prêt doit être remboursé à partir de 2028 et jusqu'en 2058 : c'est l'une des raisons pour lesquelles le prochain budget coûte plus cher à périmètre égal.",
                   "The current framework covers 2021 to 2027. On top of it came the NextGenerationEU recovery plan, financed by joint borrowing during the pandemic. That debt must be repaid from 2028 until 2058: one reason why the next budget costs more for the same policies.")),
            ("h3", ("D'où vient l'argent", "Where the money comes from")),
            ("p", ("Les recettes de l'Union, appelées « ressources propres », viennent surtout des contributions des États, calculées sur leur richesse, d'une part de la TVA, des droits de douane et d'une contribution sur les emballages plastiques non recyclés. Certains pays contributeurs nets bénéficient de « rabais » sur ce qu'ils versent.",
                   "The Union's revenue, called “own resources”, comes mainly from national contributions based on each country's wealth, a share of VAT, customs duties and a levy on non-recycled plastic packaging. Some net contributor countries receive “rebates” on what they pay.")),
        ], "src": [_EP_MFF, (("Wikipédia (anglais) : cadre financier pluriannuel", "Wikipedia: Multiannual Financial Framework"), "https://en.wikipedia.org/wiki/Multiannual_Financial_Framework")]},
        {"id": "proposition", "t": ("La proposition de la Commission (juillet 2025)", "The Commission's proposal (July 2025)"), "blocks": [
            ("list", [
                ("Un total d'environ 1 984 milliards d'euros, soit 1,26 % du revenu national brut de l'Union, dont 168 milliards pour rembourser l'emprunt de NextGenerationEU.",
                 "A total of about €1,984 billion, or 1.26% of the Union's gross national income, including €168 billion to repay NextGenerationEU borrowing."),
                ("Des « plans de partenariat nationaux et régionaux » : un plan par pays, plus un plan de coopération entre régions frontalières, qui regroupent l'agriculture et la cohésion et remplacent près de 540 programmes. Avec la coopération territoriale et un instrument de l'UE, l'ensemble pèse environ 865 milliards.",
                 "“National and regional partnership plans”: one plan per country, plus one for cross-border cooperation, bringing farming and cohesion together and replacing nearly 540 programmes. With territorial cooperation and an EU facility, the whole package is worth about €865 billion."),
                ("Un Fonds européen pour la compétitivité de 409 milliards, dont 131 milliards pour la défense et l'espace, à côté du programme de recherche Horizon Europe (175 milliards).",
                 "A €409 billion European Competitiveness Fund, including €131 billion for defence and space, alongside the Horizon Europe research programme (€175 billion)."),
                ("Cinq nouvelles ressources propres : une part des recettes du marché du carbone (30 %) et du mécanisme d'ajustement carbone aux frontières (75 %), 2 euros par kilo de déchets électroniques non collectés, une ressource tirée des droits d'accise sur le tabac et une contribution des entreprises dont le chiffre d'affaires dépasse 100 millions d'euros. La Commission en attend en moyenne 44 milliards par an.",
                 "Five new own resources: a share of revenue from the carbon market (30%) and from the carbon border adjustment mechanism (75%), €2 per kilo of uncollected electronic waste, a resource drawn from tobacco excise duties and a contribution from companies with turnover above €100 million. The Commission expects them to bring in €44 billion a year on average."),
            ]),
            ("p", ("Le regroupement des fonds agricoles et régionaux dans des plans nationaux a été critiqué, notamment par le Comité européen des régions, qui craint un affaiblissement du rôle des régions et du contrôle parlementaire.",
                   "Merging farm and regional funds into national plans has drawn criticism, notably from the European Committee of the Regions, which fears a weaker role for regions and for parliamentary scrutiny.")),
        ], "src": [_COM_MFF, (("Bruegel : cinq propositions de nouvelles ressources", "Bruegel: five proposals for new resources"), "https://www.bruegel.org/analysis/financing-eu-budget-assessment-five-proposals-new-resources"),
                   (("EY : le paquet « ressources propres »", "EY: the own resources package"), "https://www.ey.com/en_gl/technical/tax-alerts/eu-commission-releases-new-own-resources-package-as-part-of-its-multiannual-financial-framework-including-lump-sum-contributions-by-large-companies")]},
        {"id": "negociation", "t": ("Où en est la négociation", "Where the negotiation stands"), "blocks": [
            ("steps", [
                (("16 juillet 2025", "16 July 2025"), ("La Commission fait sa proposition", "The Commission makes its proposal"),
                 ("Environ 2 000 milliards d'euros sur sept ans et cinq nouvelles ressources propres.", "About €2 trillion over seven years and five new own resources.")),
                (("1er semestre 2026", "First half of 2026"), ("Première « boîte de négociation »", "First “negotiating box”"),
                 ("La présidence chypriote du Conseil met des chiffres sur la table ; les pays dits « frugaux » les jugent trop favorables aux dépenses de cohésion.",
                  "The Cypriot Council presidency puts figures on the table; the so-called “frugal” countries find them too favourable to cohesion spending.")),
                (("28 avril 2026", "28 April 2026"), ("Le Parlement européen fixe sa position", "The European Parliament sets its position"),
                 ("Dans un rapport intermédiaire, il demande un budget de 1,27 % du revenu national brut, hors remboursement de la dette de relance.",
                  "In an interim report it calls for a budget of 1.27% of gross national income, excluding repayment of the recovery debt.")),
                (("2nd semestre 2026", "Second half of 2026"), ("La présidence irlandaise propose des coupes", "The Irish presidency proposes cuts"),
                 ("Environ 159 milliards de moins que la Commission : trop pour certains, trop peu pour d'autres.", "About €159 billion less than the Commission: too much for some, too little for others.")),
                (("21 novembre 2026", "21 November 2026"), ("Le compromis d'António Costa", "António Costa's compromise"),
                 ("Le président du Conseil européen propose 1 582 milliards d'euros (prix de 2025), en préservant pour l'essentiel l'agriculture et la cohésion, avec une taxe sur les services numériques parmi les nouvelles ressources.",
                  "The President of the European Council proposes €1,582 billion (2025 prices), largely sparing farming and cohesion, with a digital services levy among the new resources.")),
                (("10 décembre 2026", "10 December 2026"), ("Le sommet est reporté", "The summit is postponed"),
                 ("Le gouvernement espagnol sortant fait savoir qu'il ne peut pas s'engager ; António Costa repousse à janvier la discussion prévue les 17 et 18 décembre, ainsi que la décision sur un prêt de 45 milliards d'euros à l'Ukraine.",
                  "Spain's outgoing government says it cannot commit; António Costa moves the discussion planned for 17 and 18 December to January, along with the decision on a €45 billion loan to Ukraine.")),
            ]),
        ], "src": [(("Agence Europe : la boîte de négociation chypriote", "Agence Europe: the Cypriot negotiating box"), "https://agenceurope.eu/en/bulletin/article/13886/1/mff-2028-2034-cyprus-presidency-unveils-negotiating-box-with-figures-clearly-leaning-in-favour-of-friends-of-cohesion"),
                   (("Agence Europe : la boîte de négociation irlandaise", "Agence Europe: the Irish negotiating box"), "https://agenceurope.eu/en/bulletin/article/13959/1/2028-2034-mff-irish-negotiating-box-draws-criticism-from-all-sides-ahead-of-european-council"),
                   (("Agence Europe : les critiques du compromis Costa", "Agence Europe: criticism of the Costa compromise"), "https://agenceurope.eu/en/bulletin/article/13987/2/mff-2028-2034-germany-france-european-parliament-antonio-costas-compromise-proposal-draws-a-range-of-criticism"),
                   (("Al Jazeera, 10 décembre 2026", "Al Jazeera, 10 December 2026"), "https://www.aljazeera.com/news/2026/12/10/eu-delays-budget-talks-to-january-as-spain-unable-to-negotiate"),
                   (("EUobserver, 10 décembre 2026", "EUobserver, 10 December 2026"), "https://euobserver.com/255168/crunch-eu-budget-talks-delayed-to-january-after-spains-outgoing-pm-sanchez-says-he-cant-legally-negotiate/")]},
        {"id": "positions", "t": ("Qui veut quoi", "Who wants what"), "blocks": [
            ("p", ("Les positions ci-dessous sont celles rapportées publiquement par les intéressés ou par la presse spécialisée. Elles évoluent au fil des négociations.",
                   "The positions below are those publicly stated by the parties or reported by the specialist press. They shift as negotiations go on.")),
            ("mini", [
                (("Les pays dits « frugaux »", "The so-called “frugal” countries"), ("Contributeurs nets, dont l'Allemagne et les Pays-Bas : ils veulent un budget plus petit. Le chancelier Friedrich Merz a jugé le montant proposé inacceptable comme base de négociation ; ils tiennent aussi à leurs rabais.",
                                                                                        "Net contributors, including Germany and the Netherlands: they want a smaller budget. Chancellor Friedrich Merz called the proposed amount an unacceptable basis for negotiation; they also want to keep their rebates.")),
                (("Les « amis de la cohésion »", "The “friends of cohesion”"), ("Surtout des pays d'Europe centrale et du Sud, bénéficiaires des fonds régionaux : ils veulent préserver la politique de cohésion et l'agriculture.",
                                                 "Mostly central and southern European countries that benefit from regional funds: they want to protect cohesion policy and farming.")),
                ("France", ("Elle demande la suppression des rabais, ce qui irrite les pays qui en bénéficient, et défend la politique agricole.",
                            "It wants rebates abolished, which irritates the countries that benefit from them, and defends farm policy.")),
                (("Irlande", "Ireland"), ("Elle s'oppose en particulier à la taxe sur les services numériques, qui toucherait de grandes entreprises installées sur son sol.",
                             "It particularly opposes the digital services levy, which would hit large companies based there.")),
                (("Parlement européen", "European Parliament"), ("Il a jugé le compromis Costa « inacceptable » : selon le corapporteur Siegfried Mureșan, il ne représente que 0,97 % du revenu national brut hors remboursement de la dette. Il soutient en revanche les nouvelles ressources propres.",
                                        "It called the Costa compromise “unacceptable”: according to co-rapporteur Siegfried Mureșan, it amounts to only 0.97% of gross national income excluding debt repayment. It does support the new own resources.")),
                (("États-Unis", "United States"), ("Des élus du Congrès ont demandé le 9 décembre 2026 le retrait de la taxe numérique, estimée à environ 6 milliards d'euros par an.",
                                "Members of Congress asked on 9 December 2026 for the digital levy, estimated at about €6 billion a year, to be dropped.")),
            ]),
        ], "src": [(("Agence Europe : réserves des frugaux", "Agence Europe: the frugal countries' objections"), "https://agenceurope.eu/en/bulletin/article/13957/2/mff-2028-2034-frugal-countries-outcry-against-irish-negotiating-box-raises-doubts-about-agreement-by-end-2026"),
                   (("Agence Europe : le Parlement et les ressources propres", "Agence Europe: Parliament and own resources"), "https://agenceurope.eu/en/bulletin/article/13990/28/mff-2028-2034-meps-welcome-package-of-new-own-resources-proposed-by-antonio-costa"),
                   (("EU Insider : le compromis Costa critiqué", "EU Insider: the Costa compromise criticised"), "https://www.euinsider.eu/news/costa-budget-box-backlash-frugals-parliament-veto-2026"),
                   (("Wisevoter, 11 décembre 2026", "Wisevoter, 11 December 2026"), "https://wisevoter.com/world/2026/12/11/us-lawmakers-urge-eu-drop-digital-services-tax")]},
        {"id": "regles", "t": ("Les règles du jeu", "The rules of the game"), "blocks": [
            ("list", [
                ("Le cadre est adopté par le Conseil de l'UE à l'unanimité, après l'approbation du Parlement européen à la majorité de ses membres (article 312 du traité). Un seul pays peut donc bloquer l'accord, et le Parlement peut le rejeter.",
                 "The framework is adopted by the Council of the EU unanimously, after approval by a majority of the members of the European Parliament (Article 312 of the Treaty). A single country can therefore block the deal, and Parliament can reject it."),
                ("Les nouvelles ressources propres passent par une autre décision, elle aussi unanime, qui doit ensuite être approuvée par chaque État selon ses règles constitutionnelles, souvent par un vote de son parlement (article 311).",
                 "New own resources require a separate decision, also unanimous, which each country must then approve under its own constitutional rules, often by a vote of its parliament (Article 311)."),
                ("En pratique, le marchandage se fait entre chefs d'État et de gouvernement au Conseil européen, souvent lors de sommets prolongés.",
                 "In practice, the bargaining takes place between heads of state and government in the European Council, often at drawn-out summits."),
                ("Si rien n'est adopté à temps, les plafonds de la dernière année du cadre actuel (2027) sont prolongés jusqu'à ce qu'un accord soit trouvé.",
                 "If nothing is adopted in time, the ceilings for the last year of the current framework (2027) are extended until a deal is reached."),
            ]),
        ], "src": [_TFUE]},
        {"id": "apres", "t": ("Et après ?", "What comes next?"), "blocks": [
            ("p", ("Les dirigeants doivent se retrouver dans la seconde moitié de janvier 2027 ; la date exacte n'est pas encore annoncée. Un accord politique entre les 27 ne suffira pas : il faudra ensuite l'approbation du Parlement européen, l'adoption des règlements de chaque programme et la ratification des nouvelles ressources par les États, pour que tout soit en place au 1er janvier 2028.",
                   "Leaders are due to meet in the second half of January 2027; the exact date has not yet been announced. A political deal among the 27 will not be enough: it will then need the European Parliament's approval, the adoption of each programme's regulation and the ratification of the new resources by member states, so that everything is in place on 1 January 2028.")),
            ("links",),
        ], "src": [_COM_MFF]},
    ],
    "links": [("eu", ("La fiche Union européenne", "The European Union profile")), ("euco", ("La fiche Conseil européen", "The European Council profile")),
              ("ep", ("La fiche Parlement européen", "The European Parliament profile")), ("calendar", ("Le calendrier politique", "The political calendar"))],
}

_NG = (("Wikipédia : élections générales nigérianes de 2027", "Wikipedia: 2027 Nigerian general election"), "https://en.wikipedia.org/wiki/2027_Nigerian_general_election")
_KE = (("Commission électorale du Kenya (IEBC)", "Independent Electoral and Boundaries Commission (Kenya)"), "https://www.iebc.or.ke/")
_GT = (("AGN : le Tribunal suprême électoral fixe les élections au 27 juin 2027", "AGN: the Supreme Electoral Tribunal sets the election for 27 June 2027"), "https://agn.gt/tse-anuncia-que-elecciones-generales-de-guatemala-seran-el-27-de-junio-del-2027/")
_HT = (("Haitian Times, 29 octobre 2026", "Haitian Times, 29 October 2026"), "https://haitiantimes.com/2026/10/29/haiti-postpones-elections-july-2027-decade-without-vote/")
_LY = (("The Arab Weekly : la feuille de route électorale libyenne", "The Arab Weekly: Libya's election roadmap"), "https://thearabweekly.com/libyas-rival-leaders-agree-roadmap-presidential-parliamentary-elections-2027")
_DE = (("Wikipédia : élection présidentielle allemande de 2027", "Wikipedia: 2027 German presidential election"), "https://en.wikipedia.org/wiki/2027_German_presidential_election")
_IT = (("Wikipédia : prochaines élections générales italiennes", "Wikipedia: next Italian general election"), "https://en.wikipedia.org/wiki/Next_Italian_general_election")
_PL = (("Commission électorale nationale de Pologne", "National Electoral Commission of Poland"), "https://pkw.gov.pl/")
_CH = (("Chancellerie fédérale suisse", "Swiss Federal Chancellery"), "https://www.bk.admin.ch/bk/fr/home.html")
_MN = (("Commission électorale générale de Mongolie", "General Election Commission of Mongolia"), "https://www.gec.gov.mn/")
_KG = (("Wikipédia : présidentielle kirghize de 2027", "Wikipedia: 2027 Kyrgyz presidential election"), "https://en.wikipedia.org/wiki/2027_Kyrgyz_presidential_election")
_MG = (("Africanews, 11 mai 2026", "Africanews, 11 May 2026"), "https://www.africanews.com/2026/05/11/madagascar-presidential-election-scheduled-for-october-2027/")
_EE = (("Commission électorale d'Estonie", "Estonian Electoral Commission"), "https://www.valimised.ee/en")
_FI = (("Ministère finlandais de la Justice, élections", "Finnish Ministry of Justice, elections"), "https://vaalit.fi/en/frontpage")

_VOTE = {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/Election_room_at_Z%C5%A0_Ohradn%C3%AD_in_Michle%2C_Prague.jpg/960px-Election_room_at_Z%C5%A0_Ohradn%C3%AD_in_Michle%2C_Prague.jpg",
         "w": 960, "h": 720, "alt": ("Un bureau de vote installé dans une école de Prague, avec ses isoloirs et ses urnes, en mai 2019", "A polling station set up in a Prague school, with its voting booths and ballot boxes, in May 2019"),
         "credit": "Jiří Sedláček, 2019", "lic": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:Election_room_at_Z%C5%A0_Ohradn%C3%AD_in_Michle,_Prague.jpg"}

ARTICLE_2027 = {
    "id": "elections-2027",
    "slug": ("elections-2027", "elections-2027"),
    "date": ("17 décembre 2026", "17 December 2026"),
    "country": "world",
    "tags": ["elections", "presidentielles", "legislatives", "vote", "referendum"],
    "title": ("Élections 2027 : les scrutins à suivre dans le monde",
              "Elections in 2027: the votes to watch around the world"),
    "summary": ("Le Nigeria ouvre l'année le 16 janvier, la France choisit son président en avril et mai, le Kenya vote en août, l'Italie et la Pologne renouvellent leur parlement à l'automne. Le point sur les grands rendez-vous de 2027, et sur ceux qui pourraient ne pas avoir lieu.",
                "Nigeria opens the year on 16 January, France chooses its president in April and May, Kenya votes in August, and Italy and Poland elect new parliaments in the autumn. A guide to the big contests of 2027, and to those that may not take place."),
    "photo": _VOTE,
    "sections": [
        {"id": "en-bref", "t": ("En bref", "In brief"), "blocks": [
            ("hero",),
            ("box", ("L'essentiel", "Key points"),
             ("2027 sera une grande année électorale. Plus de trente pays suivis par Archè doivent élire un président, un parlement, ou les deux. Trois scrutins se détachent : le Nigeria, pays le plus peuplé d'Afrique, en janvier ; la France, dont le président sortant ne peut pas se représenter, en avril et mai ; le Kenya en août. En Europe, neuf pays renouvellent leur parlement. Ailleurs, en Libye, en Haïti ou dans les territoires palestiniens, des élections sont promises depuis des années sans avoir jamais eu lieu.",
              "2027 will be a big election year. More than thirty countries covered by Archè are due to elect a president, a parliament, or both. Three votes stand out: Nigeria, Africa's most populous country, in January; France, whose outgoing president cannot run again, in April and May; and Kenya in August. In Europe, nine countries elect a new parliament. Elsewhere, in Libya, Haiti and the Palestinian territories, elections have been promised for years without ever taking place.")),
            ("p", ("Toutes les dates citées ici viennent des fiches pays d'Archè, où chacune est sourcée. Elles sont à jour au 17 décembre 2026, mais elles peuvent encore bouger : une dissolution, un report ou une crise suffit à avancer ou à repousser un vote.",
                   "Every date given here comes from Archè's country profiles, where each one is sourced. They are correct as of 17 December 2026 but may still change: a dissolution, a postponement or a crisis is enough to bring a vote forward or push it back.")),
        ]},
        {"id": "calendrier", "t": ("Le calendrier de l'année", "The year's timetable"), "blocks": [
            ("p", ("Les principaux scrutins nationaux, dans l'ordre. Les dates encore approximatives sont indiquées comme telles.",
                   "The main national votes, in order. Dates that are still approximate are marked as such.")),
            ("steps", [
                (("16 janvier", "16 January"), ("Nigeria : présidentielle et législatives", "Nigeria: presidential and parliamentary elections"),
                 ("Dix-huit candidats briguent la présidence, dont le sortant, Bola Tinubu. Le vainqueur prendra ses fonctions le 29 mai.",
                  "Eighteen candidates are running for president, including the incumbent, Bola Tinubu. The winner takes office on 29 May.")),
                (("27 janvier", "27 January"), ("Kirghizistan : présidentielle", "Kyrgyzstan: presidential election"),
                 ("Sadyr Japarov sollicite un second mandat de six ans.", "Sadyr Japarov is seeking a second six-year term.")),
                (("30 janvier", "30 January"), ("Allemagne : élection du président fédéral", "Germany: election of the federal president"),
                 ("Les citoyens ne votent pas : le président est élu par l'Assemblée fédérale, qui réunit les 630 députés et autant de délégués des Länder. Frank-Walter Steinmeier, au terme de son second mandat, ne peut pas se représenter.",
                  "Citizens do not vote: the president is elected by the Federal Convention, made up of the 630 members of the Bundestag and as many delegates from the states. Frank-Walter Steinmeier, at the end of his second term, cannot run again.")),
                (("7 février", "7 February"), ("Cameroun : législatives et municipales", "Cameroon: parliamentary and local elections"),
                 ("Le scrutin a été convoqué par un décret du 9 novembre 2026.", "The vote was called by a decree of 9 November 2026.")),
                (("25 février, date annoncée", "25 February, announced"), ("Mongolie : présidentielle anticipée", "Mongolia: early presidential election"),
                 ("Elle fait suite à la démission du président Khürelsükh en novembre 2026. Le président mongol n'exerce qu'un seul mandat, de six ans.",
                  "It follows President Khürelsükh's resignation in November 2026. Mongolia's president serves a single six-year term.")),
                (("28 février", "28 February"), ("Salvador : élections générales", "El Salvador: general elections"),
                 ("Une réforme de 2025 a supprimé le second tour et écourté le mandat en cours, qui s'achève le 1er juin 2027 au lieu de 2029. Le prochain président gouvernera jusqu'en 2033.",
                  "A 2025 reform scrapped the run-off and cut short the current term, which now ends on 1 June 2027 instead of 2029. The next president will govern until 2033.")),
                (("7 mars", "7 March"), ("Estonie : législatives", "Estonia: parliamentary election"),
                 ("Comme à chaque scrutin, les Estoniens pourront voter en ligne pendant plusieurs jours.", "As at every election, Estonians will be able to vote online for several days.")),
                (("Printemps", "Spring"), ("Grèce : législatives", "Greece: parliamentary election"),
                 ("Elles doivent avoir lieu au plus tard le 25 juillet ; le Premier ministre Kyriakos Mitsotakis a dit vouloir voter au printemps.",
                  "They must be held by 25 July; Prime Minister Kyriakos Mitsotakis has said he intends to hold them in the spring.")),
                (("18 avril", "18 April"), ("Finlande : législatives", "Finland: parliamentary election"),
                 ("Les 200 députés de l'Eduskunta sont élus à la proportionnelle.", "The 200 members of the Eduskunta are elected by proportional representation.")),
                (("18 avril et 2 mai", "18 April and 2 May"), ("France : présidentielle", "France: presidential election"),
                 ("Après deux mandats consécutifs, Emmanuel Macron ne peut pas se représenter.", "After two consecutive terms, Emmanuel Macron cannot run again.")),
                (("Juin", "June"), ("Mexique : élections de mi-mandat", "Mexico: midterm elections"),
                 ("Les 500 sièges de la Chambre des députés et 17 postes de gouverneur sont en jeu.", "All 500 seats in the Chamber of Deputies and 17 governorships are at stake.")),
                (("Au plus tard le 5 juin", "By 5 June"), ("Andorre : élections au Conseil général", "Andorra: General Council election"),
                 ("Xavier Espot, chef du gouvernement depuis 2019, a atteint la limite de deux mandats.", "Xavier Espot, head of government since 2019, has reached the two-term limit.")),
                (("27 juin et 22 août", "27 June and 22 August"), ("Guatemala : élections générales", "Guatemala: general elections"),
                 ("Les électeurs choisissent leur président, leurs députés et leurs maires. Le nouveau président prendra ses fonctions le 14 janvier 2028.",
                  "Voters choose their president, members of Congress and mayors. The new president takes office on 14 January 2028.")),
                (("Au plus tard le 30 juin", "By 30 June"), ("Monténégro : législatives", "Montenegro: parliamentary election"),
                 ("Les 81 sièges du Parlement sont renouvelés.", "All 81 seats in parliament are up for election.")),
                (("10 août", "10 August"), ("Kenya : élections générales", "Kenya: general election"),
                 ("Le même jour, les Kényans élisent leur président, leurs députés, leurs sénateurs, leurs gouverneurs et leurs élus locaux. William Ruto brigue un second mandat.",
                  "On the same day, Kenyans elect their president, MPs, senators, governors and local representatives. William Ruto is seeking a second term.")),
                (("Au plus tard en septembre", "By September"), ("Slovaquie : législatives", "Slovakia: parliamentary election"),
                 ("Les 150 sièges du Conseil national sont renouvelés.", "All 150 seats in the National Council are up for election.")),
                (("Octobre", "October"), ("Argentine : élections générales", "Argentina: general elections"),
                 ("Les Argentins élisent leur président et renouvellent une partie du Congrès.", "Argentines elect their president and renew part of Congress.")),
                (("24 octobre", "24 October"), ("Suisse : élections fédérales", "Switzerland: federal elections"),
                 ("Les deux chambres du Parlement fédéral sont renouvelées.", "Both chambers of the federal parliament are renewed.")),
                (("Au plus tard le 11 novembre", "By 11 November"), ("Pologne : législatives", "Poland: parliamentary election"),
                 ("La Diète et le Sénat sont renouvelés.", "The Sejm and the Senate are renewed.")),
                (("Automne", "Autumn"), ("Slovénie : présidentielle", "Slovenia: presidential election"),
                 ("Nataša Pirc Musar peut solliciter un second mandat.", "Nataša Pirc Musar may seek a second term.")),
                (("D'ici la fin de l'année", "By the end of the year"), ("Italie : élections générales", "Italy: general election"),
                 ("La législature élue en septembre 2022 arrive à son terme. Ce sera le premier scrutin organisé avec la loi électorale adoptée en 2026.",
                  "The parliament elected in September 2022 reaches the end of its term. It will be the first vote held under the electoral law passed in 2026.")),
            ]),
        ], "src": [_NG, _KG, _DE, _MN, _EE, _FI, _GT, _KE, _CH, _PL, _IT]},
        {"id": "a-suivre", "t": ("Trois élections à suivre de près", "Three elections to watch closely"), "blocks": [
            ("p", ("<b>Le Nigeria, en janvier.</b> Avec plus de 200 millions d'habitants, le pays organise l'une des plus grandes élections au monde. Pour l'emporter dès le premier tour, arriver en tête ne suffit pas : il faut aussi obtenir au moins un quart des voix dans les deux tiers des 36 États et dans le territoire de la capitale fédérale. La règle oblige les candidats à faire campagne dans tout le pays, et pas seulement dans leur région d'origine.",
                   "<b>Nigeria, in January.</b> With more than 200 million people, the country holds one of the world's largest elections. To win in the first round, coming first is not enough: a candidate must also take at least a quarter of the vote in two-thirds of the 36 states and in the Federal Capital Territory. The rule forces candidates to campaign across the whole country, not just in their home region.")),
            ("p", ("<b>La France, en avril et mai.</b> Pour la première fois depuis 2017, le président sortant ne se représente pas. Si aucun candidat n'obtient la majorité absolue le 18 avril, les deux premiers s'affrontent au second tour le 2 mai. Le nouveau président prendra ses fonctions face à une Assemblée nationale sans majorité. L'article d'Archè sur la présidentielle présente les candidats déclarés.",
                   "<b>France, in April and May.</b> For the first time since 2017, the outgoing president is not running. If no candidate wins an absolute majority on 18 April, the top two meet in a run-off on 2 May. The new president will take office facing a National Assembly with no majority. Archè's article on the presidential election presents the declared candidates.")),
            ("p", ("<b>Le Kenya, en août.</b> Le Kenya élit six niveaux de responsables le même jour. Pour gagner la présidence au premier tour, un candidat doit obtenir plus de la moitié des voix et au moins 25 % des suffrages dans 24 des 47 comtés. William Ruto, élu en 2022, sollicite un second et dernier mandat.",
                   "<b>Kenya, in August.</b> Kenya elects six levels of office on the same day. To win the presidency in the first round, a candidate needs more than half the votes and at least 25% in 24 of the 47 counties. William Ruto, elected in 2022, is seeking a second and final term.")),
        ], "src": [_NG, _KE]},
        {"id": "europe", "t": ("L'Europe aux urnes", "Europe goes to the polls"), "blocks": [
            ("p", ("Neuf pays européens renouvellent leur parlement en 2027 : l'Estonie en mars, la Grèce au printemps, la Finlande en avril, Andorre et le Monténégro avant l'été, la Slovaquie avant septembre, la Suisse en octobre, la Pologne avant la mi-novembre et l'Italie d'ici la fin de l'année. Avec la présidentielle française, ces scrutins peuvent changer une partie des dirigeants qui siègent au Conseil européen, où se prennent les grandes décisions de l'Union.",
                   "Nine European countries elect a new parliament in 2027: Estonia in March, Greece in the spring, Finland in April, Andorra and Montenegro before the summer, Slovakia before September, Switzerland in October, Poland before mid-November and Italy by the end of the year. Together with France's presidential election, these votes may change some of the leaders who sit on the European Council, where the EU's major decisions are made.")),
        ], "src": [_EE, _FI, _CH, _PL, _IT]},
        {"id": "incertains", "t": ("Des élections encore incertaines", "Elections that remain uncertain"), "blocks": [
            ("p", ("Dans plusieurs pays, une date a été annoncée, mais rien ne garantit que le vote aura lieu.",
                   "In several countries a date has been announced, but nothing guarantees that the vote will take place.")),
            ("list", [
                ("<b>Libye</b> : les dirigeants rivaux se sont accordés en juin 2026 sur une présidentielle et des législatives le 17 février. Le pays n'a pas voté depuis 2014.",
                 "<b>Libya</b>: the rival leaders agreed in June 2026 on presidential and parliamentary elections on 17 February. The country has not voted since 2014."),
                ("<b>Haïti</b> : le premier tour est fixé au 18 juillet et le second au 4 octobre. Ce seraient les premières élections depuis 2016, après plusieurs reports.",
                 "<b>Haiti</b>: the first round is set for 18 July and the run-off for 4 October. They would be the first elections since 2016, after several postponements."),
                ("<b>Territoires palestiniens</b> : Mahmoud Abbas a annoncé une présidentielle et des législatives pour le 11 septembre. Les Palestiniens n'ont pas voté depuis 2006.",
                 "<b>Palestinian territories</b>: Mahmoud Abbas has announced presidential and parliamentary elections for 11 September. Palestinians have not voted since 2006."),
                ("<b>Madagascar</b> : les autorités de transition promettent un référendum constitutionnel puis une présidentielle, sans date officielle.",
                 "<b>Madagascar</b>: the transitional authorities promise a constitutional referendum followed by a presidential election, with no official date."),
                ("<b>Nicaragua</b> : des élections générales sont prévues en novembre, mais des déclarations du pouvoir, en juillet 2026, ont mis leur tenue en doute.",
                 "<b>Nicaragua</b>: general elections are due in November, but statements by the government in July 2026 cast doubt on whether they will be held."),
            ]),
        ], "src": [_LY, _HT, _MG]},
        {"id": "apres", "t": ("Pour suivre ces élections", "How to follow these elections"), "blocks": [
            ("p", ("Chaque pays a sa fiche sur Archè : mode de scrutin, composition du parlement, résultats des dernières élections. La page « Prochaines élections » affiche un compte à rebours pour chaque scrutin national. Le calendrier politique peut aussi être ajouté à votre agenda : les nouvelles dates y apparaîtront automatiquement.",
                   "Every country has its own profile on Archè: voting system, make-up of parliament, results of the latest elections. The Upcoming elections page shows a countdown for each national vote. The political calendar can also be added to your own calendar, so new dates appear there automatically.")),
            ("links",),
        ]},
    ],
    "links": [("elections", ("Toutes les prochaines élections", "All upcoming elections")), ("calendar", ("Le calendrier politique", "The political calendar")),
              ("compare", ("Comparer les pays", "Compare countries")), ("understand", ("Les notions expliquées", "Key notions explained"))],
}

ARTICLES = [
    ARTICLE_2027,
    ARTICLE_MFF,
    {
        "id": "presidentielle-2027",
        "slug": ("presidentielle-2027", "french-presidential-election-2027"),
        "date": ("13 décembre 2026", "13 December 2026"),
        "country": "france",
        "tags": ["elections", "presidentielles", "vote", "partis", "constitution", "parlement"],
        "title": ("Présidentielle 2027 : les candidats, le calendrier et les règles",
                  "France's 2027 presidential election: the candidates, the timetable and the rules"),
        "summary": ("Qui se présente, pour quel parti, avec quel parcours et quel programme ; premier tour prévu le 18 avril, second le 2 mai ; parrainages, inscription et mode de scrutin.",
                    "Who is running, for which party, with what background and programme; first round planned for 18 April, run-off on 2 May; sponsorships, registration and the voting system."),
        "photo": _ELY,
        "sections": [
            {"id": "en-bref", "t": ("En bref", "In brief"), "blocks": [
                ("hero",),
                ("box", ("L'essentiel", "Key points"),
                 ("Les Français éliront leur président au printemps 2027, pour cinq ans. Le premier tour est prévu le 18 avril et le second le 2 mai. Emmanuel Macron, élu en 2017 et réélu en 2022, ne peut pas se représenter : la Constitution limite à deux le nombre de mandats consécutifs. Une quarantaine de personnes ont déjà annoncé leur candidature ; seules celles qui réuniront 500 parrainages d'élus figureront sur la liste officielle, publiée en mars 2027.",
                  "The French will elect their president in spring 2027, for five years. The first round is planned for 18 April and the run-off for 2 May. Emmanuel Macron, elected in 2017 and re-elected in 2022, cannot run again: the constitution limits presidents to two consecutive terms. About forty people have already announced they are running; only those who gather 500 sponsorships from elected officials will be on the official list, published in March 2027.")),
            ]},
            {"id": "candidats", "t": ("Les principaux candidats", "The main candidates"), "blocks": [
                ("p", ("Les dix candidatures ci-dessous sont celles que la presse nationale et les encyclopédies présentent comme les principales : candidats désignés par un parti représenté au Parlement, ou anciens Premiers ministres. Elles sont classées par ordre alphabétique, sans ordre de préférence. Pour chacun, Archè donne les mêmes informations : parti, parcours, situation de la candidature et premières propositions, telles que rapportées par la presse ou publiées par le candidat. Les programmes évoluent jusqu'au scrutin : suivez le lien de chaque candidat pour la version complète.",
                       "The ten candidacies below are those the national press and encyclopedias present as the main ones: candidates chosen by a party represented in Parliament, or former prime ministers. They are listed in alphabetical order, with no ranking. For each one, Archè gives the same information: party, background, status of the candidacy and first proposals, as reported in the press or published by the candidate. Programmes change until the vote: follow each candidate's link for the full version.")),
                ("cands", CANDIDATES),
                ("p", ("Cette liste est provisoire : seule la liste du Conseil constitutionnel, en mars 2027, dira qui est officiellement candidat. Archè ne publie pas d'intentions de vote.",
                       "This list is provisional: only the Constitutional Council's list, in March 2027, will say who is officially a candidate. Archè does not publish voting intentions.")),
            ], "src": [_WIKI, _TLE]},
            {"id": "autres", "t": ("Les autres candidatures", "Other candidacies"), "blocks": [
                ("p", ("D'autres personnalités ont annoncé leur candidature (ordre alphabétique). Selon les décomptes, une quarantaine de candidatures étaient déclarées à la mi-décembre 2026 ; beaucoup ne réuniront pas les 500 parrainages.",
                       "Other people have announced they are running (alphabetical order). By various counts, about forty candidacies had been declared by mid-December 2026; many will not gather the 500 sponsorships.")),
                ("mini", OTHERS),
                ("h3", ("Retraits et ralliements", "Withdrawals and endorsements")),
                ("mini", RALLY),
            ], "src": [_WIKI, (("Candidator : liste des candidatures déclarées", "Candidator: list of declared candidacies"), "https://www.candidator.fr/presidentielle2027/candidats.html")]},
            {"id": "calendrier", "t": ("Le calendrier", "The timetable"), "blocks": [
                ("steps", [
                    (("Début 2027", "Early 2027"), ("Les parrainages", "Sponsorships"),
                     ("Chaque candidat doit recueillir 500 signatures d'élus (maires, parlementaires, conseillers départementaux et régionaux…) venant d'au moins 30 départements ou collectivités d'outre-mer. Le Conseil constitutionnel les publie au fur et à mesure.",
                      "Each candidate must gather 500 signatures from elected officials (mayors, members of parliament, departmental and regional councillors…) from at least 30 departments or overseas territories. The Constitutional Council publishes them as they arrive.")),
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
            ], "src": [(("Conseil constitutionnel", "Constitutional Council"), "https://www.conseil-constitutionnel.fr/")]},
            {"id": "vote", "t": ("Comment fonctionne le vote", "How the vote works"), "blocks": [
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
            ], "src": [(("Service-public.fr", "Service-public.fr"), "https://www.service-public.fr/particuliers/vosdroits/F1367")]},
            {"id": "regles", "t": ("Qui peut se présenter", "Who can run"), "blocks": [
                ("p", ("Il faut être de nationalité française, avoir au moins 18 ans, être électeur, réunir les 500 parrainages et déposer une déclaration de patrimoine. Les dépenses de campagne sont plafonnées et contrôlées ; l'État rembourse une partie des frais, beaucoup plus largement pour les candidats qui dépassent 5 % des voix.",
                       "Candidates must be French nationals, at least 18, registered voters, gather the 500 sponsorships and file a declaration of assets. Campaign spending is capped and audited; the state refunds part of the costs, far more generously for candidates who win more than 5% of the vote.")),
                ("p", ("Une condamnation à une peine d'inéligibilité empêche de se présenter tant qu'elle s'applique. C'est l'enjeu du pourvoi en cassation de Marine Le Pen.",
                       "A sentence of ineligibility bars a person from running while it applies. This is what is at stake in Marine Le Pen's appeal to the Court of Cassation.")),
            ], "src": [(("Constitution, articles 6 et 7 (Légifrance)", "Constitution, Articles 6 and 7 (Légifrance)"), "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356")]},
            {"id": "apres", "t": ("Et après ?", "What comes next?"), "blocks": [
                ("p", ("Le nouveau président nomme le Premier ministre. Depuis 2024, aucune majorité ne domine l'Assemblée nationale : il pourra garder cette Assemblée ou la dissoudre pour provoquer des élections législatives, comme Emmanuel Macron l'avait fait en juin 2024. Sans dissolution, les prochaines législatives auront lieu en 2029.",
                       "The new president appoints the prime minister. Since 2024, no majority has controlled the National Assembly: the president can keep this Assembly or dissolve it to call a legislative election, as Emmanuel Macron did in June 2024. Without a dissolution, the next legislative election is due in 2029.")),
                ("links",),
            ], "src": [(("Vie-publique.fr", "Vie-publique.fr"), "https://www.vie-publique.fr/")]},
        ],
        "links": [("france", ("La fiche France", "The France profile")), ("elections", ("Toutes les prochaines élections", "All upcoming elections")),
                  ("understand", ("Les notions expliquées", "Key notions explained"))],
    },
]
