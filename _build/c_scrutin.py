"""Archè · traductions et explications pour la rubrique « Mode de scrutin ».

Les données viennent de la page Wikipédia « List of electoral systems by country » (cat_fetch.py → categories.json).
Ici : noms des assemblées et fonctions, types de mode de scrutin, et familles pour la carte.
"""
import re

BODY = {
    "Alþing": "Althing", "Amyotha Hluttaw": "Chambre des nationalités (Amyotha Hluttaw)", "Assembly": "Assemblée",
    "Assembly of Experts": "Assemblée des experts", "Assembly of Representatives": "Assemblée des représentants",
    "Assembly of the Representatives of the People": "Assemblée des représentants du peuple", "Assembly of the Republic": "Assemblée de la République",
    "Bundesrat": "Bundesrat", "Bundestag": "Bundestag", "Captains Regent": "Capitaines-régents", "Chamber of Deputies": "Chambre des députés",
    "Chamber of Representatives": "Chambre des représentants", "Chamber of Senators": "Chambre des sénateurs", "Co-Princes": "Coprinces",
    "Congress of Deputies": "Congrès des députés", "Congress of the Republic": "Congrès de la République", "Consultative Assembly": "Assemblée consultative",
    "Consultative Council": "Conseil consultatif", "Council of Representatives": "Conseil des représentants", "Council of Republic": "Conseil de la République",
    "Council of State": "Conseil d'État", "Council of States": "Conseil des États", "Council of the Nation": "Conseil de la nation",
    "Dewan Negara": "Sénat (Dewan Negara)", "Dewan Rakyat": "Chambre des représentants (Dewan Rakyat)", "Dáil Éireann": "Dáil Éireann", "Emir": "Émir",
    "Emperor": "Empereur", "Federal Council": "Conseil fédéral", "Federation Council": "Conseil de la Fédération", "Folketing": "Folketing",
    "General Council": "Conseil général", "Grand Duke": "Grand-duc", "Grand National Assembly": "Grande Assemblée nationale",
    "Grand and General Council": "Grand Conseil général", "Hellenic Parliament": "Parlement grec", "House of Assembly": "Chambre d'assemblée",
    "House of Commons": "Chambre des communes", "House of Councillors": "Chambre des conseillers", "House of Federation": "Chambre de la Fédération",
    "House of Lords": "Chambre des lords", "House of Peoples": "Chambre des peuples", "House of Peoples' Representatives": "Chambre des représentants des peuples",
    "House of Representatives": "Chambre des représentants", "Islamic Consultative Assembly": "Assemblée consultative islamique",
    "Jatiya Sangsad": "Parlement (Jatiya Sangsad)", "King": "Roi", "Knesset": "Knesset", "Kurultai": "Kouroultaï", "Landtag": "Landtag",
    "Legislative Assembly": "Assemblée législative", "Legislative Chamber": "Chambre législative", "Legislative Yuan": "Yuan législatif",
    "Lok Sabha": "Lok Sabha", "National Assembly": "Assemblée nationale", "National Assembly of People's Power": "Assemblée nationale du pouvoir populaire",
    "National Congress": "Congrès national", "National Council": "Conseil national", "National Council of Provinces": "Conseil national des provinces",
    "National Council of Regions and Districts": "Conseil national des régions et des districts", "National Parliament": "Parlement national",
    "Parliament": "Parlement", "People's National Assembly": "Assemblée populaire nationale", "People's Representative Council": "Conseil représentatif du peuple",
    "Presidency": "Présidence collégiale", "President": "Président", "Prince": "Prince", "Pyithu Hluttaw": "Chambre des représentants (Pyithu Hluttaw)",
    "Rajya Sabha": "Rajya Sabha", "Regional Representative Council": "Conseil représentatif régional", "Riigikogu": "Riigikogu", "Riksdag": "Riksdag",
    "Saeima": "Saeima", "Seanad Éireann": "Seanad Éireann", "Seimas": "Seimas", "Sejm": "Diète (Sejm)", "Senate": "Sénat", "State Duma": "Douma d'État",
    "State Great Khural": "Grand Khoural d'État", "Storting": "Storting", "Sultan": "Sultan", "Supreme Council": "Conseil suprême",
    "Supreme Leader": "Guide suprême", "Supreme People's Assembly": "Assemblée populaire suprême", "Verkhovna Rada": "Rada (Verkhovna Rada)",
    "Yang di-Pertuan Agong": "Roi (Yang di-Pertuan Agong)",
}

ROLE = {
    "Head of State": ("Chef de l'État", "Head of state"), "Heads of State": ("Chefs de l'État", "Heads of state"),
    "Head of State and Government": ("Chef de l'État et du gouvernement", "Head of state and government"),
    "Head of Government": ("Chef du gouvernement", "Head of government"), "Unicameral legislature": ("Parlement à une chambre", "Single-chamber parliament"),
    "Unicameral of legislature": ("Parlement à une chambre", "Single-chamber parliament"), "Upper chamber of legislature": ("Chambre haute", "Upper house"),
    "Upper chamber legislature": ("Chambre haute", "Upper house"), "Lower chamber of legislature": ("Chambre basse", "Lower house"),
    "Electoral College": ("Collège électoral", "Electoral college"),
}

# Mode de scrutin (phrase de base, sans la parenthèse finale) → (français, famille pour la carte)
SYS = {
    "Party-list proportional representation": ("Proportionnelle de listes", "prop"),
    "Party-list proportional representation with at-large districting": ("Proportionnelle de listes, circonscription nationale unique", "prop"),
    "Party-list proportional representation, with at-large districting": ("Proportionnelle de listes, circonscription nationale unique", "prop"),
    "Party-list proportional representation with majority bonus system": ("Proportionnelle de listes avec prime majoritaire", "prime"),
    "Party-list proportional representation with majority jackpot system": ("Proportionnelle de listes avec prime majoritaire", "prime"),
    "Party-list proportional representation with a conditional majority jackpot": ("Proportionnelle de listes avec prime majoritaire conditionnelle", "prime"),
    "Two-round party-list proportional representation with a majority jackpot in the second round only.": ("Proportionnelle de listes à deux tours, prime majoritaire au second tour", "prime"),
    "Two-round party-list proportional representation with majority/minority jackpot": ("Proportionnelle de listes à deux tours avec prime majoritaire", "prime"),
    "Two-round system": ("Scrutin majoritaire à deux tours", "deux"),
    "Two-round plurality block voting": ("Scrutin plurinominal majoritaire à deux tours", "deux"),
    "First-past-the-post": ("Scrutin majoritaire à un tour", "un"),
    "First-past-the-post/Party block voting": ("Scrutin majoritaire à un tour, uninominal ou de liste", "un"),
    "Plurality block voting": ("Scrutin plurinominal majoritaire à un tour", "un"),
    "plurality block voting": ("Scrutin plurinominal majoritaire à un tour", "un"),
    "Party block voting": ("Scrutin de liste majoritaire à un tour", "un"),
    "Limited voting": ("Vote limité", "un"),
    "Single non-transferable vote": ("Vote unique non transférable", "un"),
    "Instant-runoff voting": ("Vote alternatif (classement des candidats)", "alt"),
    "Instant runoff voting": ("Vote alternatif (classement des candidats)", "alt"),
    "Single transferable vote": ("Vote unique transférable (proportionnel)", "prop"),
    "Mixed-member proportional representation": ("Scrutin mixte à compensation proportionnelle", "mixte"),
    "Mixed-member proportional": ("Scrutin mixte à compensation proportionnelle", "mixte"),
    "Mixed-member majoritarian representation": ("Scrutin mixte parallèle (sans compensation)", "mixte"),
    "Mixed-member majoritarian representation (de facto)": ("Scrutin mixte parallèle (sans compensation), de fait", "mixte"),
    "Parallel voting": ("Scrutin mixte parallèle (sans compensation)", "mixte"),
    "Nonpartisan blanket primary": ("Primaire ouverte à tous les partis, puis second tour", "deux"),
    "Hereditary monarchy": ("Monarchie héréditaire", "her"),
    "Elective monarchy": ("Monarchie élective", "ind"),
    "Indirectly elected": ("Élection indirecte", "ind"),
    "Appointed": ("Nomination", "nom"),
    "Attorney General": ("Procureur général, membre de droit", "nom"),
    "Speaker": ("Président de la chambre, membre de droit", "nom"),
    "Best losers": ("Sièges de « meilleurs perdants » (nommés)", "nom"),
    "Landsgemeinde": ("Assemblée populaire à main levée (Landsgemeinde)", "un"),
    "Lords Spiritual appointed by the Church of England": ("Évêques de l'Église d'Angleterre (lords spirituels)", "nom"),
    "Life peer appointed by the King": ("Pairs à vie nommés par le roi", "nom"),
    "Reserved for women": ("Sièges réservés aux femmes", "nom"),
    "Reserved for women and minorities appointed to parties proportionally to seats already won": ("Sièges réservés aux femmes et aux minorités, répartis entre partis selon les sièges gagnés", "nom"),
    "Senator for life": ("Sénateurs à vie", "nom"),
    "Staggered terms": ("Renouvellement par fractions", "ind"),
    "Nominated Member of Parliament": ("Députés nommés", "nom"),
}

BY = {
    "State Governments": "les gouvernements des Länder", "all members of the Senate and House of Representatives": "l'ensemble des sénateurs et des représentants",
    "deputies of local majlisi": "les élus des conseils locaux (majlis)", "entities legislatures": "les parlements des entités",
    "federal subjects' legislatures": "les parlements des sujets fédéraux", "groups of experts": "des collèges d'experts",
    "local and national councils": "les conseils locaux et nationaux", "local councillors": "les élus locaux", "members of local councils": "les membres des conseils locaux",
    "municipal councils": "les conseils municipaux", "provincial councils": "les conseils provinciaux", "provincial parliaments": "les parlements provinciaux",
    "regional councils": "les conseils régionaux", "regional legislatures": "les parlements régionaux", "regional parliaments": "les parlements régionaux",
    "regions": "les régions", "state legislative assemblies": "les assemblées des États", "the Assembly of Experts": "l'Assemblée des experts",
    "the Assembly or appointed by the President": "l'Assemblée ou nommés par le président", "the Council of Representatives": "le Conseil des représentants",
    "the Electoral College": "le Collège électoral", "the Federal Assembly": "l'Assemblée fédérale", "the Federal Convention": "l'Assemblée fédérale (Bundesversammlung)",
    "the Federal Parliamentary Assembly": "l'Assemblée parlementaire fédérale", "the Grand and General Council": "le Grand Conseil général",
    "the Hellenic Parliament": "le Parlement", "the House of Assembly": "la Chambre d'assemblée", "the House of Representatives": "la Chambre des représentants",
    "the Italian Parliament and regional councils": "le Parlement et des délégués des régions", "the Jatiya Sangsad": "le Parlement",
    "the Knesset": "la Knesset", "the National Assembly": "l'Assemblée nationale", "the Parliament": "le Parlement",
    "the Presidential Electoral College": "un collège électoral présidentiel", "the Provinces' Legislatures": "les parlements des provinces",
    "the Riigikogu": "le Riigikogu (puis un collège élargi si besoin)", "the Saeima": "la Saeima", "the Senate": "le Sénat", "the State Councils": "les conseils d'État des provinces",
    "the electoral colleges of the provinces": "les collèges électoraux des provinces", "the graduates of 2 universities": "les diplômés de deux universités",
    "the provincial assemblies": "les assemblées provinciales", "the regional and district councils": "les conseils régionaux et de district",
    "the state legislative assemblies": "les assemblées des États", "vocational panels": "des collèges professionnels",
    "the Governor General": "le gouverneur général", "the Governor-General": "le gouverneur général", "the King": "le roi",
    "the National Assembly ": "l'Assemblée nationale", "the Pope": "le pape", "the President": "le président", "the Sultan": "le sultan",
    "the Taoiseach": "le Premier ministre (Taoiseach)", "the Yang di-Pertuan Agong": "le roi", "federal states' legislatures": "les parlements des États fédérés",
}

PAREN = [
    (r"(\d+) seats in (\d+) districts", r"\1 sièges dans \2 circonscriptions"), (r"(\d+) seats, two-seat contests", r"\1 sièges, circonscriptions de deux sièges"),
    (r"appointed, up to (\d+) seats", r"nommés, jusqu'à \1 sièges"), (r"appointed by the president, up to (\d+) seats", r"nommés par le président, jusqu'à \1 sièges"),
    (r"(\d+) seats?", r"\1 sièges"), (r"(\d+) States", r"\1 États"), (r"variable seats", "nombre variable"), (r"French Prince", "coprince français"),
    (r"Episcopal Prince", "coprince épiscopal"), (r"plurality at-large voting", "circonscription unique"), (r"de facto", "de fait"),
    (r"limit on size of party slates, to produce mixed representation", "listes de taille limitée pour mêler les partis"),
    (r"1/3", "un tiers"), (r"2/3", "deux tiers"), (r"1 sièges", "1 siège"),
]


def _paren(p):
    p = p.strip()
    for a, b in PAREN:
        p = re.sub(r"^" + a + r"$", b, p)
    return re.sub(r"^1 sièges", "1 siège", p)


def sys_fr(line):
    """Une ligne de mode de scrutin (anglais) → (français, anglais propre, famille ou None)."""
    s = line.strip().strip("*").strip().rstrip(":").strip()
    extra = ""
    m = re.match(r"^(First-past-the-post) \((\d+) seats\), three Indigenous seats$", s)
    if m:
        return f"Scrutin majoritaire à un tour ({m.group(2)} sièges), plus trois sièges autochtones", s, "un"
    parens = re.findall(r"\(([^()]*)\)", s)
    base = re.sub(r"\s*\([^()]*\)", "", s).strip()
    if parens:
        extra = " (" + " ; ".join(_paren(p) for p in parens) + ")"
    if base in SYS:
        fr, fam = SYS[base]
        return fr + extra, s, fam
    m = re.match(r"^(Elected|Appointed) by (.+)$", base)
    if m:
        who = BY.get(m.group(2)) or BY.get("the " + m.group(2)) or m.group(2)
        verb = "Élu par " if m.group(1) == "Elected" else "Nommé par "
        return verb + who + extra, s, "ind" if m.group(1) == "Elected" else "nom"
    return None, s, None


FAM = {
    "prop": ("Proportionnelle", "Proportional", "#3f6fb5"),
    "mixte": ("Mixte", "Mixed", "#7d5ba6"),
    "un": ("Majoritaire à un tour", "First-past-the-post / plurality", "#c0392b"),
    "deux": ("Majoritaire à deux tours", "Two-round", "#e08a2e"),
    "prime": ("Proportionnelle avec prime majoritaire", "Proportional with majority bonus", "#2a9d8f"),
    "alt": ("Vote alternatif", "Instant-runoff", "#b5838d"),
    "aucune": ("Pas d'élection nationale", "No national election", "#9e9e9e"),
}

EXPL = {
    "prop": ("Les sièges sont répartis entre les listes selon leur part des voix. Le Parlement reflète bien la diversité des votes, mais il faut souvent une coalition pour gouverner.",
             "Seats are shared between lists according to their share of the vote. Parliament mirrors the vote closely, but governing often takes a coalition."),
    "mixte": ("Une partie des élus est choisie dans des circonscriptions, l'autre à la proportionnelle. Selon les cas, la proportionnelle corrige ou non les écarts des circonscriptions.",
              "Some members are elected in constituencies, the rest by proportional lists. Depending on the system, the lists do or do not offset the constituency results."),
    "un": ("Dans chaque circonscription, le candidat arrivé en tête l'emporte, même sans majorité absolue. Ce mode favorise les grands partis et les majorités nettes.",
           "In each constituency, the candidate with the most votes wins, even without an absolute majority. This favours large parties and clear majorities."),
    "deux": ("Il faut la majorité absolue au premier tour ; sinon, un second tour départage les candidats qualifiés. Les alliances entre les deux tours comptent beaucoup.",
             "An absolute majority is needed in the first round; otherwise a second round decides between the qualified candidates. Alliances between rounds matter a lot."),
    "prime": ("Répartition proportionnelle, avec des sièges en plus pour la liste ou la coalition arrivée en tête, afin de lui donner une majorité.",
              "Proportional allocation, with extra seats for the leading list or coalition to give it a majority."),
    "alt": ("Les électeurs classent les candidats par ordre de préférence ; les voix des éliminés sont reportées jusqu'à ce qu'un candidat obtienne la majorité.",
            "Voters rank the candidates; votes for eliminated candidates are transferred until one candidate has a majority."),
}
