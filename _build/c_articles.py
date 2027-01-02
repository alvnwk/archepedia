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


_EH_PHOTO = {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/Atlantic_Ocean_in_Western_Sahara.jpg/960px-Atlantic_Ocean_in_Western_Sahara.jpg",
             "w": 960, "h": 720, "alt": ("La côte atlantique près de Boujdour, au Sahara occidental", "The Atlantic coast near Boujdour, in Western Sahara"),
             "credit": "Darymaister, 2017", "lic": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:Atlantic_Ocean_in_Western_Sahara.jpg"}
_WK = "https://en.wikipedia.org/wiki/"
_EH_W = (("Wikipédia (anglais) : Sahara occidental", "Wikipedia: Western Sahara"), _WK + "Western_Sahara")
_EH_WC = (("Wikipédia (anglais) : conflit du Sahara occidental", "Wikipedia: Western Sahara conflict"), _WK + "Western_Sahara_conflict")
_EH_GM = (("Wikipédia (anglais) : Marche verte", "Wikipedia: Green March"), _WK + "Green_March")
_EH_MA = (("Wikipédia (anglais) : accords de Madrid", "Wikipedia: Madrid Accords"), _WK + "Madrid_Accords")
_EH_RASD = (("Wikipédia (anglais) : République arabe sahraouie démocratique", "Wikipedia: Sahrawi Arab Democratic Republic"), _WK + "Sahrawi_Arab_Democratic_Republic")
_EH_MIN = (("Wikipédia (anglais) : MINURSO", "Wikipedia: MINURSO"), _WK + "United_Nations_Mission_for_the_Referendum_in_Western_Sahara")
_EH_UN = (("ONU Info : fin de la MINURSO", "UN News: end of MINURSO"), "https://news.un.org/en/story/2026/11/1168717")
_EH_UNSC = (("Nations unies, Conseil de sécurité (communiqué)", "United Nations Security Council (press release)"), "https://press.un.org/en/2026/sc16498.doc.htm")
_EH_AJ = (("Al Jazeera, 1er novembre 2026", "Al Jazeera, 1 November 2026"), "https://aljazeera.com/news/2026/11/1/un-warns-of-security-risks-in-western-sahara-as-peacekeeping-mission-ends")
_EH_CG = (("International Crisis Group, octobre 2025", "International Crisis Group, October 2025"), "https://www.crisisgroup.org/sites/default/files/2025-10/b096-western-sahara-window-for-diplomacy.pdf")
_EH_NSGT = (("Nations unies : territoires non autonomes", "United Nations: non-self-governing territories"), "https://www.un.org/dppa/decolonization/en/nsgt")

ARTICLE_EH = {
    "id": "sahara-occidental",
    "slug": ("sahara-occidental-conflit", "western-sahara-conflict"),
    "date": ("18 décembre 2026", "18 December 2026"),
    "country": "western-sahara",
    "tags": ["guerre", "onu", "diplomatie", "referendum"],
    "title": ("Sahara occidental : cinquante ans d'un conflit non réglé", "Western Sahara: fifty years of an unresolved conflict"),
    "summary": ("Ancienne colonie espagnole, le territoire est en grande partie contrôlé par le Maroc et revendiqué par le Front Polisario. Depuis la fin de la mission de l'ONU, le 31 octobre 2026, la médiation se poursuit sans calendrier.",
                "A former Spanish colony, the territory is largely controlled by Morocco and claimed by the Polisario Front. Since the UN mission ended on 31 October 2026, mediation has continued with no timetable."),
    "photo": _EH_PHOTO,
    "sections": [
        {"id": "en-bref", "t": ("En bref", "In brief"), "blocks": [
            ("hero",),
            ("box", ("L'essentiel", "Key points"),
             ("Le Sahara occidental est un territoire d'environ 600 000 habitants, sur la côte atlantique de l'Afrique du Nord. L'ONU le classe parmi les « territoires non autonomes » : son statut final n'est pas réglé. Le Maroc en contrôle et en administre environ 80 % et le considère comme ses provinces du Sud. Le Front Polisario, soutenu par l'Algérie, réclame un référendum d'autodétermination avec l'option de l'indépendance.",
              "Western Sahara is a territory of about 600,000 people on the Atlantic coast of North Africa. The UN lists it as a \"non-self-governing territory\": its final status is unresolved. Morocco controls and administers about 80 % of it and considers it its Southern Provinces. The Polisario Front, backed by Algeria, calls for a self-determination referendum that includes the option of independence.")),
            ("p", ("Archè présente les faits et les positions de chaque partie telles que les rapportent les Nations unies, les centres de recherche et la presse, sans prendre parti. Les noms de lieux sont donnés sous leur forme française usuelle.",
                   "Archè sets out the facts and each party's position as reported by the United Nations, research centres and the press, without taking sides. Place names are given in their usual English form.")),
        ], "src": [_EH_NSGT, _EH_W]},
        {"id": "histoire", "t": ("D'une colonie espagnole à un conflit gelé", "From a Spanish colony to a frozen conflict"), "blocks": [
            ("steps", [
                (("1884", "1884"), ("Début de la présence espagnole", "Spanish presence begins"), ("L'Espagne s'installe sur la côte ; le territoire devient le « Sahara espagnol ».", "Spain settles on the coast; the territory becomes \"Spanish Sahara\".")),
                (("16 octobre 1975", "16 October 1975"), ("L'avis de la Cour internationale de justice", "The International Court of Justice opinion"), ("La Cour reconnaît des liens historiques entre le territoire et le Maroc d'une part, la Mauritanie d'autre part, mais conclut qu'aucun ne constitue un lien de souveraineté territoriale.", "The Court recognises historical ties between the territory and Morocco on the one hand and Mauritania on the other, but concludes that none amounts to a tie of territorial sovereignty.")),
                (("6 novembre 1975", "6 November 1975"), ("La Marche verte", "The Green March"), ("Environ 350 000 Marocains franchissent la frontière à l'appel du roi Hassan II.", "About 350,000 Moroccans cross the border at King Hassan II's call.")),
                (("14 novembre 1975", "14 November 1975"), ("Les accords de Madrid", "The Madrid Accords"), ("L'Espagne transfère l'administration du territoire à une administration temporaire partagée avec le Maroc et la Mauritanie, puis se retire.", "Spain hands the administration of the territory to a temporary administration shared with Morocco and Mauritania, then withdraws.")),
                (("27 février 1976", "27 February 1976"), ("La proclamation de la RASD", "The SADR is proclaimed"), ("Le Front Polisario proclame la République arabe sahraouie démocratique. La guerre oppose le Polisario au Maroc et à la Mauritanie.", "The Polisario Front proclaims the Sahrawi Arab Democratic Republic. War pits the Polisario against Morocco and Mauritania.")),
                (("1979", "1979"), ("La Mauritanie se retire", "Mauritania withdraws"), ("Elle renonce à sa revendication ; le Maroc étend son contrôle.", "It drops its claim; Morocco extends its control.")),
                (("1982", "1982"), ("La RASD entre à l'Organisation de l'unité africaine", "The SADR joins the Organisation of African Unity"), ("Le Maroc quitte l'organisation en 1984 et rejoint l'Union africaine, qui lui a succédé, en 2017.", "Morocco leaves the organisation in 1984 and joins its successor, the African Union, in 2017.")),
                (("1991", "1991"), ("Le cessez-le-feu", "The ceasefire"), ("L'ONU obtient un cessez-le-feu et crée la MINURSO pour organiser un référendum. Faute d'accord sur la liste des votants, il n'a jamais eu lieu.", "The UN secures a ceasefire and creates MINURSO to hold a referendum. With no agreement on who may vote, it has never taken place.")),
                (("Avril 2007", "April 2007"), ("Le plan d'autonomie marocain", "Morocco's autonomy plan"), ("Le Maroc présente à l'ONU un projet d'autonomie du territoire sous sa souveraineté.", "Morocco presents the UN with a plan for the territory's autonomy under its sovereignty.")),
                (("Novembre et décembre 2020", "November and December 2020"), ("La fin du cessez-le-feu", "The ceasefire ends"), ("Le 13 novembre, après une opération de l'armée marocaine à Guerguerat, le Polisario déclare le cessez-le-feu rompu. Le 10 décembre, les États-Unis reconnaissent la souveraineté marocaine.", "On 13 November, after a Moroccan army operation at Guerguerat, the Polisario declares the ceasefire over. On 10 December, the United States recognises Moroccan sovereignty.")),
            ]),
        ], "src": [_EH_W, _EH_WC, _EH_GM, _EH_MA, _EH_RASD]},
        {"id": "positions", "t": ("Les positions en présence", "The positions at stake"), "blocks": [
            ("list", [("<b>Le Maroc</b> considère le territoire comme partie intégrante de son pays. Il propose une large autonomie, avec un parlement et un gouvernement régionaux, en gardant la défense, la diplomatie et les affaires religieuses. Les habitants du territoire qu'il administre votent aux élections marocaines.",
                       "<b>Morocco</b> considers the territory an integral part of the country. It offers broad autonomy, with a regional parliament and government, while keeping defence, foreign affairs and religious affairs. Residents of the area it administers vote in Moroccan elections."),
                      ("<b>Le Front Polisario</b> demande un référendum d'autodétermination qui inclue l'option de l'indépendance, comme le prévoyait le plan de règlement de 1991. Il contrôle la partie du territoire située à l'est du mur de défense construit par le Maroc dans les années 1980.",
                       "<b>The Polisario Front</b> calls for a self-determination referendum that includes the option of independence, as the 1991 settlement plan provided. It controls the part of the territory east of the defensive wall Morocco built in the 1980s."),
                      ("<b>L'Algérie</b> soutient le Front Polisario et accueille près de Tindouf les camps où vivent depuis près de cinquante ans des dizaines de milliers de réfugiés sahraouis. Ses relations diplomatiques avec le Maroc sont rompues depuis 2021.",
                       "<b>Algeria</b> supports the Polisario Front and hosts, near Tindouf, the camps where tens of thousands of Sahrawi refugees have lived for nearly fifty years. Its diplomatic relations with Morocco have been broken off since 2021."),
                      ("<b>Les Nations unies</b> conduisent la médiation par l'envoyé personnel du secrétaire général, Staffan de Mistura, en fonction depuis 2021.",
                       "<b>The United Nations</b> leads mediation through the Secretary-General's Personal Envoy, Staffan de Mistura, in post since 2021.")]),
            ("p", ("Plusieurs pays ont pris position en faveur du plan d'autonomie marocain : les États-Unis en 2020, l'Espagne en 2022, la France en 2024 et le Royaume-Uni en 2025. La RASD, elle, reste membre de l'Union africaine. En 2024, la Cour de justice de l'Union européenne a annulé des accords commerciaux entre l'UE et le Maroc appliqués au territoire sans le consentement de sa population.",
                   "Several countries have come out in favour of Morocco's autonomy plan: the United States in 2020, Spain in 2022, France in 2024 and the United Kingdom in 2025. The SADR, for its part, remains a member of the African Union. In 2024 the Court of Justice of the European Union annulled EU-Morocco trade agreements applied to the territory without its people's consent.")),
        ], "src": [_EH_CG, _EH_W, _EH_RASD]},
        {"id": "onu", "t": ("2025-2026 : l'ONU change de cadre, puis se retire du terrain", "2025-2026: the UN shifts its framework, then leaves the ground"), "blocks": [
            ("steps", [
                (("31 octobre 2025", "31 October 2025"), ("La résolution 2797", "Resolution 2797"), ("Le Conseil de sécurité estime qu'une véritable autonomie sous souveraineté marocaine pourrait être la solution la plus réaliste, et en fait la base des négociations. Le texte est adopté par 11 voix, avec 3 abstentions.", "The Security Council says genuine autonomy under Moroccan sovereignty could be the most feasible outcome, and makes it the basis for negotiations. The text passes with 11 votes in favour and 3 abstentions.")),
                (("Janvier et février 2026", "January and February 2026"), ("Des pourparlers sous l'égide de l'ONU", "UN-led talks"), ("Le Maroc et le Front Polisario se rencontrent, en présence de l'Algérie et de la Mauritanie. Les deux parties lisent différemment le cadre des discussions.", "Morocco and the Polisario Front meet, with Algeria and Mauritania attending. The two sides read the framework of the talks differently.")),
                (("31 octobre 2026", "31 October 2026"), ("La fin de la MINURSO", "MINURSO ends"), ("Le Conseil de sécurité rejette deux projets de résolution concurrents, l'un américain, l'autre russe. Le mandat de la mission expire et son retrait commence. Le Maroc salue une évolution « significative » ; le Front Polisario se dit « préoccupé » ; le secrétaire général met en garde contre un risque d'escalade.", "The Security Council rejects two rival draft resolutions, one American, one Russian. The mission's mandate expires and its withdrawal begins. Morocco welcomes a \"significant development\"; the Polisario Front says it is \"concerned\"; the Secretary-General warns of a risk of escalation.")),
            ]),
            ("p", ("Pour la première fois depuis 1991, l'ONU n'a plus d'observateurs militaires sur place. Des affrontements de faible intensité se poursuivent le long du mur depuis 2020.",
                   "For the first time since 1991, the UN has no military observers on the ground. Low-intensity clashes have continued along the wall since 2020.")),
        ], "src": [_EH_UN, _EH_UNSC, _EH_AJ, _EH_MIN, _EH_W]},
        {"id": "enjeux", "t": ("Ce qui est en jeu", "What is at stake"), "blocks": [
            ("list", [("<b>Le statut</b> : autonomie sous souveraineté marocaine, ou référendum avec option d'indépendance. Les deux positions restent inconciliables.", "<b>Status</b>: autonomy under Moroccan sovereignty, or a referendum that includes independence. The two positions remain irreconcilable."),
                      ("<b>La sécurité</b> : sans mission de l'ONU, personne ne surveille plus le respect d'un éventuel accord sur le terrain.", "<b>Security</b>: with no UN mission, no one monitors any arrangement on the ground any more."),
                      ("<b>Les réfugiés</b> : les camps de Tindouf dépendent de l'aide humanitaire depuis près de cinquante ans.", "<b>Refugees</b>: the Tindouf camps have depended on humanitarian aid for nearly fifty years."),
                      ("<b>Les ressources</b> : phosphates, pêche, énergies renouvelables.", "<b>Resources</b>: phosphates, fisheries, renewable energy."),
                      ("<b>La région</b> : le conflit pèse sur les relations entre le Maroc et l'Algérie.", "<b>The region</b>: the conflict weighs on relations between Morocco and Algeria.")]),
        ], "src": [_EH_CG, _EH_AJ]},
        {"id": "apres", "t": ("Et après ?", "What comes next?"), "blocks": [
            ("p", ("L'ONU dit poursuivre la médiation par son envoyé personnel, mais aucun calendrier de négociation n'est annoncé au 18 décembre 2026. Pour comprendre pourquoi la question de la reconnaissance d'un État fait débat chez les juristes, voir le cours d'Archè « Qu'est-ce que l'État ? ».",
                   "The UN says it is pursuing mediation through its personal envoy, but no negotiating timetable had been announced as of 18 December 2026. To understand why the recognition of a state is debated among lawyers, see Archè's course \"What is a state?\".")),
            ("links",),
        ], "src": [_EH_UN]},
    ],
    "links": [("western-sahara", ("La fiche Sahara occidental", "The Western Sahara profile")), ("morocco", ("La fiche Maroc", "The Morocco profile")),
              ("algeria", ("La fiche Algérie", "The Algeria profile")), ("un", ("La fiche ONU", "The UN profile")), ("courses", ("Les cours de droit constitutionnel", "Constitutional law courses"))],
}

_UN_PHOTO = {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2f/UN_Security_Council_Nov_16_2023.jpg/960px-UN_Security_Council_Nov_16_2023.jpg",
             "w": 960, "h": 613, "alt": ("La salle du Conseil de sécurité, au siège des Nations unies à New York", "The Security Council Chamber at United Nations Headquarters in New York"),
             "credit": "Wikiweeki, 2023", "lic": "CC BY 4.0", "page": "https://commons.wikimedia.org/wiki/File:UN_Security_Council_Nov_16_2023.jpg"}
_SG_W = (("Wikipédia (anglais) : sélection du secrétaire général 2026", "Wikipedia: 2026 United Nations Secretary-General selection"), _WK + "2026_United_Nations_Secretary-General_selection")
_SG_WS = (("Wikipédia (anglais) : secrétaire général des Nations unies", "Wikipedia: Secretary-General of the United Nations"), _WK + "Secretary-General_of_the_United_Nations")
_SG_CH = (("Charte des Nations unies, chapitre XV", "Charter of the United Nations, Chapter XV"), "https://www.un.org/en/about-us/un-charter/chapter-15")
_SG_RES = (("Résolution 79/327 de l'Assemblée générale", "General Assembly resolution 79/327"), "https://docs.un.org/en/A/RES/79/327")
_SG_PB = (("PassBlue, 16 décembre 2026", "PassBlue, 16 December 2026"), "https://passblue.com/2026/12/16/g20-summit-fails-to-break-deadlock-over-un-chief-selection/")
_SG_NBC = (("NBC News, 19 décembre 2026", "NBC News, 19 December 2026"), "https://www.nbcnews.com/world/latin-america/un-security-council-set-pick-caretaker-leader-agree-new-secretary-gene-rcna615455")
_SG_PB3 = (("PassBlue, 18 décembre 2026", "PassBlue, 18 December 2026"), "https://passblue.com/2026/12/18/un-dec-18-tributes-to-guterres-4-nepali-peacekeepers-killed-acting-secgen-lots-more/")
_SG_PB2 = (("PassBlue, 11 décembre 2026", "PassBlue, 11 December 2026"), "https://passblue.com/2026/12/11/big-powers-take-the-un-secretary-general-race-to-the-g20-summit/")

ARTICLE_SG = {
    "id": "secretaire-general-onu",
    "slug": ("succession-guterres-secretaire-general-onu", "un-secretary-general-selection-2026"),
    "date": ("20 décembre 2026", "20 December 2026"),
    "country": "un",
    "tags": ["onu", "diplomatie"],
    "title": ("Qui succédera à António Guterres ? Comment l'ONU choisit son secrétaire général", "Who will succeed António Guterres? How the UN chooses its Secretary-General"),
    "summary": ("Le mandat d'António Guterres prend fin le 31 décembre 2026. Après onze votes indicatifs, le Conseil de sécurité n'a recommandé personne : pour la première fois depuis 1961, un intérim est envisagé.",
                "António Guterres's term ends on 31 December 2026. After eleven straw polls, the Security Council has recommended no one: for the first time since 1961, an interim appointment is being considered."),
    "photo": _UN_PHOTO,
    "sections": [
        {"id": "en-bref", "t": ("En bref", "In brief"), "blocks": [
            ("hero",),
            ("box", ("L'essentiel", "Key points"),
             ("Le secrétaire général dirige l'administration des Nations unies et peut alerter le Conseil de sécurité sur toute menace contre la paix. António Guterres, ancien Premier ministre du Portugal, achève le 31 décembre 2026 son second mandat de cinq ans. Sept candidats restent en lice, mais au 18 décembre aucun n'a réuni à la fois assez de soutiens et l'absence de veto des cinq membres permanents du Conseil de sécurité.",
              "The Secretary-General runs the United Nations administration and can alert the Security Council to any threat to peace. António Guterres, a former prime minister of Portugal, completes his second five-year term on 31 December 2026. Seven candidates remain in the race, but as of 18 December none has gathered both enough support and the absence of a veto from the Security Council's five permanent members.")),
        ], "src": [_SG_WS, _SG_W]},
        {"id": "regles", "t": ("Les règles du choix", "The rules of selection"), "blocks": [
            ("p", ("L'article 97 de la Charte des Nations unies est très bref : le secrétaire général est « nommé par l'Assemblée générale sur recommandation du Conseil de sécurité ». Tout le reste vient de la pratique et de résolutions de l'Assemblée générale.",
                   "Article 97 of the UN Charter is very short: the Secretary-General \"shall be appointed by the General Assembly upon the recommendation of the Security Council\". Everything else comes from practice and General Assembly resolutions.")),
            ("steps", [
                (("1", "1"), ("Les candidatures", "Nominations"), ("Seuls les États peuvent présenter un candidat, qui n'est pas forcément l'un de leurs ressortissants. Depuis la sélection de 2016, les candidatures sont publiques et les candidats sont auditionnés par les États membres. Cette année, le processus a été ouvert le 25 novembre 2025 par une lettre commune des présidents de l'Assemblée générale et du Conseil de sécurité.", "Only states can nominate a candidate, who need not be one of their nationals. Since the 2016 selection, nominations are public and candidates are questioned by member states. This year, the process was opened on 25 November 2025 by a joint letter from the presidents of the General Assembly and the Security Council.")),
                (("2", "2"), ("Les votes indicatifs", "Straw polls"), ("Les quinze membres du Conseil de sécurité votent à huis clos pour chaque candidat : « encourager », « décourager » ou « sans opinion ». Ensuite, les bulletins des cinq membres permanents (Chine, États-Unis, France, Royaume-Uni, Russie) sont de couleur différente, ce qui révèle les menaces de veto.", "The fifteen members of the Security Council vote behind closed doors on each candidate: \"encourage\", \"discourage\" or \"no opinion\". Later, the ballots of the five permanent members (China, France, Russia, the United Kingdom and the United States) are colour-coded, revealing likely vetoes.")),
                (("3", "3"), ("La recommandation", "The recommendation"), ("Pour être recommandé, un candidat doit obtenir au moins 9 voix sur 15, sans vote contraire d'un membre permanent.", "To be recommended, a candidate needs at least 9 votes out of 15, with no negative vote from a permanent member.")),
                (("4", "4"), ("La nomination", "The appointment"), ("L'Assemblée générale, où siègent les 193 États membres, nomme ensuite le candidat recommandé, en général par acclamation, pour un mandat de cinq ans renouvelable.", "The General Assembly, where all 193 member states sit, then appoints the recommended candidate, usually by acclamation, for a renewable five-year term.")),
            ]),
            ("p", ("Une règle non écrite veut que le poste tourne entre les régions du monde. Après un Européen, l'usage favorise cette fois un candidat d'Amérique latine et des Caraïbes. Beaucoup d'États souhaitent aussi qu'une femme soit choisie : les neuf secrétaires généraux ont tous été des hommes.",
                   "An unwritten rule has the post rotate between the world's regions. After a European, custom this time favours a candidate from Latin America and the Caribbean. Many states also want a woman to be chosen: all nine Secretaries-General have been men.")),
        ], "src": [_SG_CH, _SG_RES, _SG_W]},
        {"id": "candidats", "t": ("Les candidats", "The candidates"), "blocks": [
            ("p", ("Onze candidats ont été officiellement présentés ; quatre se sont retirés, dont l'ancienne présidente chilienne Michelle Bachelet, après que le nouveau gouvernement du Chili lui a retiré son soutien. Sept restent en lice au 18 décembre 2026 :",
                   "Eleven candidates were formally nominated; four withdrew, including former Chilean president Michelle Bachelet, after Chile's new government withdrew its support. Seven remain in the race as of 18 December 2026:")),
            ("mini", [
                ("Rebeca Grynspan", ("Costa Rica · secrétaire générale de la CNUCED, l'agence de l'ONU pour le commerce et le développement", "Costa Rica · Secretary-General of UNCTAD, the UN trade and development agency")),
                ("Rafael Grossi", ("Argentine · directeur général de l'Agence internationale de l'énergie atomique", "Argentina · Director General of the International Atomic Energy Agency")),
                ("Carolyn Rodrigues", ("Guyana · ambassadrice de son pays à l'ONU, ancienne ministre des Affaires étrangères", "Guyana · her country's ambassador to the UN, former foreign minister")),
                ("Ivonne Baki", ("Équateur, présentée par les Tonga · ancienne ministre et ambassadrice", "Ecuador, nominated by Tonga · former minister and ambassador")),
                ("Lana Nusseibeh", ("Émirats arabes unis · ancienne ambassadrice de son pays à l'ONU", "United Arab Emirates · former ambassador of her country to the UN")),
                ("Feridun Sinirlioğlu", ("Turquie · secrétaire général de l'OSCE, ancien ministre des Affaires étrangères", "Türkiye · OSCE Secretary General, former foreign minister")),
                ("Olara Otunnu", ("Ouganda · ancien ministre des Affaires étrangères et ancien haut fonctionnaire de l'ONU", "Uganda · former foreign minister and former senior UN official")),
            ]),
        ], "src": [_SG_W]},
        {"id": "blocage", "t": ("Onze votes, aucun gagnant", "Eleven polls, no winner"), "blocks": [
            ("steps", [
                (("30 juillet 2026", "30 July 2026"), ("Premier vote indicatif", "First straw poll"), ("Le Conseil de sécurité commence ses votes à huis clos. Rebeca Grynspan et Carolyn Rodrigues arrivent en tête des premiers tours, sans dépasser 10 voix favorables.", "The Security Council begins its closed-door polls. Rebeca Grynspan and Carolyn Rodrigues lead the first rounds, without exceeding 10 encouraging votes.")),
                (("16 octobre 2026", "16 October 2026"), ("Les menaces de veto apparaissent", "Vetoes come into view"), ("Premier vote avec des bulletins de couleur pour les membres permanents : chaque candidat reçoit au moins deux votes défavorables de leur part, une situation sans précédent.", "First poll with colour-coded ballots for the permanent members: every candidate receives at least two negative votes from them, an unprecedented situation.")),
                (("30 novembre 2026", "30 November 2026"), ("Deux candidates se détachent", "Two candidates pull ahead"), ("Rebeca Grynspan est la seule à réunir au moins 9 voix favorables, mais les États-Unis et la Russie s'y opposent. Lana Nusseibeh n'a plus qu'un vote défavorable d'un membre permanent, celui du Royaume-Uni, mais il lui manque une voix favorable.", "Rebeca Grynspan is the only one with at least 9 encouraging votes, but the United States and Russia oppose her. Lana Nusseibeh is down to one negative vote from a permanent member, the United Kingdom, but she is one encouraging vote short.")),
                (("16 décembre 2026", "16 December 2026"), ("Onzième vote, record historique", "Eleventh poll, a historical record"), ("Après un sommet du G20 qui n'a pas débloqué la situation, le Conseil vote une onzième fois, un record. Les résultats ne changent pas : Rebeca Grynspan reste en tête, mais sous le coup de deux vetos.", "After a G20 summit that failed to break the deadlock, the Council votes for an eleventh time, a record. The results do not change: Rebeca Grynspan stays ahead, but faces two vetoes.")),
            ]),
            ("p", ("D'autres débats ont pesé sur la course. Le Soudan a annoncé que, si Lana Nusseibeh était recommandée, il s'opposerait à une nomination par acclamation et demanderait un vote à bulletin secret à l'Assemblée générale. Fin octobre, la presse américaine a évoqué une candidature de l'ancien Premier ministre hongrois Viktor Orbán soutenue par les États-Unis, la Chine et la Russie ; Moscou a démenti qu'un pays le présenterait, la France s'y est dite opposée, et aucune candidature de ce type n'a été déposée.",
                   "Other disputes weighed on the race. Sudan announced that if Lana Nusseibeh were recommended, it would object to appointment by acclamation and demand a secret ballot in the General Assembly. In late October, the US press reported a possible candidacy by former Hungarian prime minister Viktor Orbán backed by the United States, China and Russia; Moscow denied that any country would nominate him, France said it was opposed, and no such nomination has been filed.")),
        ], "src": [_SG_W, _SG_PB2, _SG_PB]},
        {"id": "apres", "t": ("Et après le 31 décembre ?", "What happens after 31 December?"), "blocks": [
            ("p", ("Le 18 décembre est le dernier jour ouvré du Conseil de sécurité en 2026, et aucun nouveau vote n'est prévu. La Charte ne dit rien du cas où aucun successeur n'est nommé à temps. L'ambassadeur du Panama à l'ONU, membre du Conseil, dit ne pas voir comment sortir du blocage avec les mêmes candidats. La désignation d'un secrétaire général par intérim, choisi parmi les hauts fonctionnaires de l'ONU, est donc jugée probable. Ce serait une première depuis 1961 : après la mort de Dag Hammarskjöld dans un accident d'avion, U Thant avait d'abord été nommé secrétaire général par intérim.",
                   "18 December is the Security Council's last working day of 2026, and no further poll is planned. The Charter says nothing about what happens if no successor is appointed in time. Panama's ambassador to the UN, a Council member, says he cannot see how the deadlock can be broken with the same candidates. An acting Secretary-General, chosen from among senior UN officials, is therefore considered likely. It would be the first time since 1961: after Dag Hammarskjöld died in a plane crash, U Thant was first appointed acting Secretary-General.")),
            ("p", ("Mise à jour du 20 décembre. Selon des diplomates, les cinq membres permanents se sont entendus le 17 décembre sur le nom de Catherine Pollard (Guyana), l'une des secrétaires générales adjointes de l'ONU, pour un intérim d'environ deux mois. Le 19 décembre, le Conseil a publié un projet de résolution qui la désigne comme secrétaire générale intérimaire et précise que, contrairement à U Thant en 1961, elle ne pourra pas ensuite être nommée secrétaire générale. Les dix membres élus du Conseil consultent leurs gouvernements avant un vote prévu le 21 décembre.",
                   "Update of 20 December. According to diplomats, the five permanent members agreed on 17 December on Catherine Pollard (Guyana), one of the UN's under-secretaries-general, for an interim of about two months. On 19 December, the Council published a draft resolution naming her caretaker Secretary-General and stating that, unlike U Thant in 1961, she could not then be appointed Secretary-General. The ten elected Council members are consulting their governments ahead of a vote planned for 21 December.")),
            ("p", ("La course pourrait aussi s'ouvrir à de nouveaux candidats en 2027. Archè mettra cet article à jour après le vote du 21 décembre, puis dès que le Conseil de sécurité aura fait une recommandation.",
                   "The race could also open up to new candidates in 2027. Archè will update this article after the 21 December vote, and again as soon as the Security Council makes a recommendation.")),
            ("links",),
        ], "src": [_SG_W, _SG_NBC, _SG_PB3, _SG_PB]},
    ],
    "links": [("un", ("La fiche ONU", "The UN profile")), ("unsg", ("La fiche Secrétaire général", "The Secretary-General profile")),
              ("unsc", ("La fiche Conseil de sécurité", "The Security Council profile")), ("unga", ("La fiche Assemblée générale", "The General Assembly profile"))],
}


_HZ_PHOTO = {"src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/16/Strait_of_Hormuz_and_Musandam_Peninsula_%28MODIS_2018-12-10%29.jpg/960px-Strait_of_Hormuz_and_Musandam_Peninsula_%28MODIS_2018-12-10%29.jpg",
             "w": 960, "h": 770, "alt": ("Le détroit d'Ormuz vu par satellite : l'Iran au nord, la péninsule omanaise de Musandam au sud", "The Strait of Hormuz seen from space: Iran to the north, Oman's Musandam Peninsula to the south"),
             "credit": "NASA, MODIS, 2018", "lic": ("domaine public", "public domain"), "page": "https://commons.wikimedia.org/wiki/File:Strait_of_Hormuz_and_Musandam_Peninsula_(MODIS_2018-12-10).jpg"}
_HZ_W = (("Wikipédia (anglais) : détroit d'Ormuz", "Wikipedia: Strait of Hormuz"), _WK + "Strait_of_Hormuz")
_HZ_C = (("Wikipédia (anglais) : crise du détroit d'Ormuz de 2026", "Wikipedia: 2026 Strait of Hormuz crisis"), _WK + "2026_Strait_of_Hormuz_crisis")
_HZ_WAR = (("Wikipédia (anglais) : guerre d'Iran de 2026", "Wikipedia: 2026 Iran war"), _WK + "2026_Iran_war")
_HZ_UNCLOS = (("Convention des Nations unies sur le droit de la mer", "United Nations Convention on the Law of the Sea"), "https://www.un.org/depts/los/convention_agreements/texts/unclos/unclos_e.pdf")

ARTICLE_HZ = {
    "id": "detroit-d-ormuz",
    "slug": ("detroit-d-ormuz", "strait-of-hormuz"),
    "date": ("2 janvier 2027", "2 January 2027"),
    "country": "iran",
    "tags": ["guerre", "diplomatie"],
    "title": ("Le détroit d'Ormuz : pourquoi il compte autant", "The Strait of Hormuz: why it matters so much"),
    "summary": ("Par ce passage de 34 kilomètres de large transitait avant la guerre environ un cinquième du pétrole transporté par mer. Fermé par l'Iran depuis le 28 février 2026, il est au cœur de la crise énergétique mondiale.",
                "About a fifth of the world's seaborne oil passed through this 34-kilometre-wide channel before the war. Closed by Iran since 28 February 2026, it is at the heart of the global energy crisis."),
    "photo": _HZ_PHOTO,
    "sections": [
        {"id": "en-bref", "t": ("En bref", "In brief"), "blocks": [
            ("hero",),
            ("box", ("L'essentiel", "Key points"),
             ("Le détroit d'Ormuz relie le golfe Persique à la mer d'Oman, entre l'Iran au nord et la péninsule omanaise de Musandam au sud. Depuis l'attaque américano-israélienne contre l'Iran, le 28 février 2026, l'Iran en bloque largement le passage. Les États-Unis répondent par un blocus des ports iraniens. Les négociations, conduites notamment par le Qatar, n'ont pas abouti, et les États-Unis et Israël ont relancé leurs frappes dans la nuit du 1er au 2 janvier 2027.",
              "The Strait of Hormuz links the Persian Gulf to the Gulf of Oman, between Iran to the north and Oman's Musandam Peninsula to the south. Since the US-Israeli attack on Iran on 28 February 2026, Iran has largely blocked passage. The United States has responded with a blockade of Iranian ports. Negotiations, led in particular by Qatar, have failed, and the United States and Israel resumed strikes in the night of 1 to 2 January 2027.")),
            ("p", ("Archè présente les faits et les positions de chaque partie telles que les rapportent les organismes maritimes, les gouvernements et la presse, sans prendre parti. Les bilans d'attaques sont souvent impossibles à vérifier de façon indépendante.",
                   "Archè sets out the facts and each party's position as reported by maritime bodies, governments and the press, without taking sides. Reports of attacks often cannot be independently verified.")),
        ], "src": [_HZ_W, _HZ_C]},
        {"id": "pourquoi", "t": ("Un passage obligé pour l'énergie du monde", "A vital route for the world's energy"), "blocks": [
            ("p", ("Au plus étroit, le détroit mesure 34 kilomètres de large. Les navires y circulent dans deux couloirs, un dans chaque sens. Avant la guerre, environ 20 millions de barils de pétrole y passaient chaque jour : du pétrole d'Arabie saoudite, d'Irak, des Émirats arabes unis, du Koweït et de l'Iran lui-même.",
                   "At its narrowest, the strait is 34 kilometres wide. Ships use two lanes, one in each direction. Before the war, about 20 million barrels of oil passed through it every day: oil from Saudi Arabia, Iraq, the United Arab Emirates, Kuwait and Iran itself.")),
            ("list", [("<b>Le pétrole</b> : environ un cinquième du pétrole transporté par mer dans le monde. En 2024, 84 % du pétrole brut qui y passait partait vers l'Asie ; la Chine y faisait transiter environ un tiers de son pétrole.", "<b>Oil</b>: about a fifth of the oil shipped by sea worldwide. In 2024, 84% of the crude passing through went to Asia; China moved about a third of its oil through it."),
                      ("<b>Le gaz</b> : environ 20 % du gaz naturel liquéfié échangé dans le monde, en grande partie qatari. L'Europe tire 12 à 14 % de son gaz liquéfié du Qatar.", "<b>Gas</b>: about 20% of the world's liquefied natural gas trade, much of it from Qatar. Europe gets 12 to 14% of its liquefied gas from Qatar."),
                      ("<b>Les engrais</b> : jusqu'à 30 % des engrais échangés dans le monde, ce qui fait du détroit un enjeu pour la sécurité alimentaire.", "<b>Fertiliser</b>: up to 30% of internationally traded fertiliser, which makes the strait a food-security issue too.")]),
            ("p", ("Il existe des routes de contournement : un oléoduc saoudien vers le port de Yanbou, sur la mer Rouge, un oléoduc émirien vers Fujaïrah, sur la mer d'Oman, et un oléoduc irakien vers la Turquie. Ensemble, ils peuvent transporter environ 9 millions de barils par jour, moins de la moitié de ce qui passait par le détroit.",
                   "There are bypass routes: a Saudi pipeline to the port of Yanbu on the Red Sea, an Emirati pipeline to Fujairah on the Gulf of Oman, and an Iraqi pipeline to Türkiye. Together they can carry about 9 million barrels a day, less than half of what used to pass through the strait.")),
        ], "src": [_HZ_W, _HZ_C]},
        {"id": "chronologie", "t": ("2026 : dix mois de crise", "2026: ten months of crisis"), "blocks": [
            ("steps", [
                (("28 février 2026", "28 February 2026"), ("Le détroit se ferme", "The strait closes"), ("Les États-Unis et Israël lancent une guerre aérienne contre l'Iran. Les Gardiens de la révolution interdisent le passage, attaquent des navires et posent des mines. Le trafic des pétroliers tombe presque à zéro.", "The United States and Israel launch an air war against Iran. The Revolutionary Guards forbid passage, attack ships and lay mines. Tanker traffic falls almost to zero.")),
                (("Mars 2026", "March 2026"), ("Le choc pétrolier", "The oil shock"), ("Le baril de Brent dépasse 100 dollars le 8 mars, puis atteint 126 dollars au plus haut. C'est la plus forte perturbation de l'approvisionnement énergétique mondial depuis les années 1970. En avril, l'Organisation maritime internationale compte environ 2 000 navires et 20 000 marins bloqués dans le Golfe.", "Brent crude passes 100 dollars a barrel on 8 March, then peaks at 126 dollars. It is the largest disruption to world energy supply since the 1970s. In April, the International Maritime Organization counts about 2,000 ships and 20,000 seafarers stranded in the Gulf.")),
                (("Avril et mai 2026", "April and May 2026"), ("Le double blocus", "The dual blockade"), ("Après l'échec de pourparlers à Islamabad, la marine américaine bloque les ports iraniens à partir du 13 avril. Le 5 mai, l'Iran crée une autorité chargée d'autoriser et de réglementer le passage, et envisage de faire payer un péage aux navires.", "After talks in Islamabad fail, the US Navy blockades Iranian ports from 13 April. On 5 May, Iran sets up an authority to authorise and regulate transit, and considers charging ships a toll.")),
                (("17 juin 2026", "17 June 2026"), ("Un accord de courte durée", "A short-lived agreement"), ("Donald Trump et le président iranien Massoud Pezeshkian signent un protocole d'accord pour mettre fin à la guerre et aux blocus. Dès le 20 juin, l'Iran annonce refermer le détroit, en invoquant les frappes israéliennes au Liban ; la trêve s'effondre le 8 juillet et le blocus américain reprend.", "Donald Trump and Iranian president Masoud Pezeshkian sign a memorandum of understanding to end the war and the blockades. On 20 June, Iran says it is closing the strait again, citing Israeli strikes in Lebanon; the truce collapses on 8 July and the US blockade resumes.")),
                (("Septembre à décembre 2026", "September to December 2026"), ("Attaques en série", "Repeated attacks"), ("Les attaques contre les navires culminent en octobre, avec une douzaine par semaine. En novembre, l'Iran se dit prêt à rouvrir le détroit si les États-Unis lèvent leurs sanctions et dégèlent ses avoirs, tandis que Washington durcit son blocus. Selon l'organisme de sécurité maritime JMIC, 17 navires ont été attaqués dans le détroit du 1er au 29 novembre.", "Attacks on ships peak in October, at about a dozen a week. In November, Iran says it is ready to reopen the strait if the United States lifts its sanctions and unfreezes its assets, while Washington tightens its blockade. According to the JMIC maritime security centre, 17 vessels were attacked in the strait between 1 and 29 November.")),
                (("2 janvier 2027", "2 January 2027"), ("La guerre reprend", "The war resumes"), ("Après de nouvelles frappes américaines et israéliennes, les Gardiens de la révolution interdisent aux pétroliers d'accoster dans les terminaux du Golfe et menacent les installations qui les accueilleraient. Le Brent avait clôturé à 90,33 dollars le 31 décembre.", "After new US and Israeli strikes, the Revolutionary Guards ban oil tankers from docking at Gulf terminals and threaten facilities that receive them. Brent crude had closed at 90.33 dollars on 31 December.")),
            ]),
            ("p", ("Les estimations du trafic varient selon les sources. Mi-octobre, l'organisme britannique UKMTO estimait le nombre de navires 70 % inférieur à l'avant-guerre ; le cabinet Kpler estimait de son côté les volumes de pétrole passant par Ormuz à environ 82 % de leur niveau d'avant-guerre, en comptant les transbordements en mer d'Oman. Depuis le début de la crise, au moins 24 marins ont été tués.",
                   "Traffic estimates vary between sources. In mid-October, the British UKMTO estimated the number of ships to be 70% below pre-war levels; the firm Kpler estimated oil volumes passing through Hormuz at about 82% of their pre-war level, counting ship-to-ship transfers in the Gulf of Oman. At least 24 seafarers have been killed since the crisis began.")),
        ], "src": [(("Al Jazeera, 2 janvier 2027", "Al Jazeera, 2 January 2027"), "https://www.aljazeera.com/news/2027/1/2/us-and-israel-attack-iran-again-what-we-know-so-far"), _HZ_C, _HZ_WAR]},
        {"id": "droit", "t": ("Ce que dit le droit de la mer", "What the law of the sea says"), "blocks": [
            ("p", ("La Convention des Nations unies sur le droit de la mer prévoit, dans les détroits servant à la navigation internationale, un droit de « passage en transit » que les États riverains ne peuvent pas suspendre. Elle interdit aussi de faire payer un navire pour le seul fait de passer. L'Iran a signé cette convention mais ne l'a pas ratifiée, et considère qu'elle ne l'engage pas sur ce point.",
                   "The United Nations Convention on the Law of the Sea provides, in straits used for international navigation, a right of \"transit passage\" that coastal states may not suspend. It also forbids charging a ship merely for passing through. Iran has signed the convention but not ratified it, and considers that it is not bound on this point.")),
            ("list", [("<b>L'Iran</b> affirme sa souveraineté sur le détroit et conditionne sa réouverture à la levée du blocus et des sanctions américaines. Il annonce qu'à partir de janvier 2027, tout navire ayant fait escale dans un port israélien sera interdit de passage pendant deux ans.", "<b>Iran</b> asserts sovereignty over the strait and makes reopening conditional on the lifting of the US blockade and sanctions. It has announced that from January 2027, any ship that has called at an Israeli port will be barred from passage for two years."),
                      ("<b>Les États-Unis</b> défendent la liberté de navigation, escortent des navires et ont fait déminer une partie du détroit, tout en maintenant le blocus des ports iraniens.", "<b>The United States</b> defends freedom of navigation, escorts ships and has had part of the strait cleared of mines, while maintaining the blockade of Iranian ports."),
                      ("<b>Les pays du Golfe</b> détournent une partie de leurs exportations par oléoduc ; plusieurs ont été visés par des frappes iraniennes. Le Qatar joue un rôle de médiateur, comme le Pakistan, qui a accueilli des pourparlers à Islamabad.", "<b>The Gulf states</b> are diverting part of their exports by pipeline; several have been hit by Iranian strikes. Qatar acts as a mediator, as does Pakistan, which hosted talks in Islamabad."),
                      ("<b>Le Royaume-Uni</b> a rejeté l'idée d'un péage iranien, au nom de la liberté de navigation.", "<b>The United Kingdom</b> has rejected the idea of an Iranian toll, citing freedom of navigation.")]),
        ], "src": [_HZ_UNCLOS, _HZ_C]},
        {"id": "apres", "t": ("Et après ?", "What comes next?"), "blocks": [
            ("p", ("Au 2 janvier 2027, le détroit reste en grande partie fermé. Les frappes ont repris et aucune nouvelle négociation entre l'Iran et les États-Unis n'est annoncée. Pour suivre l'évolution de la situation, consultez les fiches des pays concernés, mises à jour régulièrement.",
                   "As of 2 January 2027, the strait remains largely closed. Strikes have resumed and no new negotiations between Iran and the United States have been announced. To follow developments, see the profiles of the countries concerned, which are updated regularly.")),
            ("links",),
        ], "src": [_HZ_C]},
    ],
    "links": [("iran", ("La fiche Iran", "The Iran profile")), ("oman", ("La fiche Oman", "The Oman profile")), ("qatar", ("La fiche Qatar", "The Qatar profile")),
              ("uae", ("La fiche Émirats arabes unis", "The United Arab Emirates profile")), ("saudi-arabia", ("La fiche Arabie saoudite", "The Saudi Arabia profile")),
              ("usa", ("La fiche États-Unis", "The United States profile"))],
}


ARTICLES = [
    ARTICLE_SG,
    ARTICLE_HZ,
    ARTICLE_EH,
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
