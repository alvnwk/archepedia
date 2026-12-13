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

ARTICLES = [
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
