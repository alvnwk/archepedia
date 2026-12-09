"""Archè · hémicycles ajoutés le 9 décembre 2026.

- Pays qui n'avaient pas d'hémicycle (ou pas de section Parlement).
- Secondes chambres des pays bicaméraux dont seule la chambre basse était dessinée.
Compositions relevées sur Wikipédia (infobox « Political groups ») le 9 décembre 2026 ;
seules les chambres dont les chiffres tombent juste ont été retenues (TOTAL vérifié au chargement).
Chaque groupe : [id, (fr, en), sièges, couleur, (description fr, en) facultative]."""

WP = "https://en.wikipedia.org/wiki/"
GREY, VAC, APP = "#a7adb8", "#e2ddd2", "#8c8577"
MAJ, OPP = ("Majorité", "Majority"), ("Opposition", "Opposition")


def g(i, fr, en, n, col, d=None):
    return [i, (fr, en), n, col] + ([d] if d else [])


def vac(n, fr="Sièges vacants", en="Vacant seats"):
    return g("Vac", fr, en, n, VAC)


def ch(name, meta, groups, total, src, rows=None, note=None, maj_t=None, maj=None):
    s = sum(x[2] for x in groups)
    assert s == total, (name, s, total)
    c = {"name": name, "meta": meta, "groups": groups, "src": [src] if isinstance(src, tuple) else src,
         "rows": rows or (3 if total <= 20 else 4 if total <= 45 else 5 if total <= 75 else 6 if total <= 110 else 8 if total <= 180 else 10 if total <= 360 else 12 if total <= 520 else 14 if total <= 650 else 16)}
    if note: c["note"] = note
    if maj_t: c["maj_t"] = maj_t
    if maj: c["maj"] = maj
    return c


def w(label, page):
    return (f"Wikipédia, {label}", WP + page)


GOV = ("Majorité gouvernementale", "Governing majority")

# ---------------------------------------------------------------------------
# 1. Pays sans hémicycle : chambres à ajouter (et section Parlement à créer si absente)
# ---------------------------------------------------------------------------
NEW = {}

NEW["argentina"] = {
    "intro": ("Le Congrès a deux chambres. Depuis les législatives d'octobre 2025, La Libertad Avanza de Javier Milei est le premier bloc à la Chambre, sans majorité à elle seule.",
              "Congress has two chambers. Since the October 2025 midterms, Javier Milei's La Libertad Avanza has been the largest bloc in the Chamber, without a majority of its own."),
    "chambers": [
        ch(("Chambre des députés", "Chamber of Deputies"), ("moitié renouvelée le 26 octobre 2025 · mandat de 4 ans", "half renewed on 26 October 2025 · 4-year term"), [
            g("FIT-U", "Front de gauche et des travailleurs", "Workers' Left Front", 4, "#b71c1c", ("Opposition", "Opposition")),
            g("FP", "Fuerza Patria (péronistes)", "Fuerza Patria (Peronists)", 93, "#00a3e0", ("Principal bloc d'opposition", "Main opposition bloc")),
            g("PU", "Provincias Unidas", "Provincias Unidas", 18, "#26a69a", ("Gouverneurs provinciaux, indépendants du gouvernement", "Provincial governors' bloc, independent of the government")),
            g("IF", "Innovación Federal", "Innovación Federal", 7, "#4fc3f7", ("Indépendant", "Independent")),
            g("Prov", "Autres blocs provinciaux", "Other provincial blocs", 16, GREY, ("Independencia, Elijo Catamarca, País Federal, Coalition civique, Encuentro Federal et quatre élus isolés ; indépendants du gouvernement", "Independencia, Elijo Catamarca, País Federal, Civic Coalition, Encuentro Federal and four single members; independent of the government")),
            g("UCR", "Union civique radicale", "Radical Civic Union", 6, "#e10019", ("Alliée du gouvernement", "Government ally")),
            g("Alliés", "Autres alliés", "Other allies", 6, "#bcaaa4", ("MID, Producción y Trabajo, Adelante Buenos Aires, Por Santa Cruz", "MID, Producción y Trabajo, Adelante Buenos Aires, Por Santa Cruz")),
            g("PRO", "PRO", "PRO", 12, "#f5c400", ("Allié du gouvernement", "Government ally")),
            g("LLA", "La Libertad Avanza", "La Libertad Avanza", 95, "#6a1b9a", ("Parti du président Milei", "President Milei's party")),
        ], 257, w("Chambre des députés d'Argentine (blocs)", "Argentine_Chamber_of_Deputies"),
            note=("Le gouvernement et ses alliés réunissent 119 sièges : il lui faut donc des voix des blocs provinciaux.", "The government and its allies hold 119 seats, so it needs votes from the provincial blocs.")),
        ch(("Sénat", "Senate"), ("tiers renouvelé le 26 octobre 2025 · 3 sénateurs par province, mandat de 6 ans", "one third renewed on 26 October 2025 · 3 senators per province, 6-year term"), [
            g("UP", "Union pour la patrie (péronistes)", "Union for the Homeland (Peronists)", 25, "#00a3e0", ("Opposition", "Opposition")),
            g("Prov", "Blocs provinciaux", "Provincial blocs", 9, GREY, ("Convicción Federal 3, Frente Renovador de la Concordia 2, Por Santa Cruz 2, Primero los Salteños 1, La Neuquinidad 1", "Convicción Federal 3, Frente Renovador de la Concordia 2, Por Santa Cruz 2, Primero los Salteños 1, La Neuquinidad 1")),
            g("UCR", "Union civique radicale", "Radical Civic Union", 10, "#e10019"),
            g("IP", "Impulso País", "Impulso País", 7, "#f5c400"),
            g("LLA", "La Libertad Avanza", "La Libertad Avanza", 21, "#6a1b9a", ("Parti du président Milei", "President Milei's party")),
        ], 72, [w("Sénat argentin (blocs au 24 février 2026)", "Argentine_Senate"), ("senado.gob.ar", "https://www.senado.gob.ar/")]),
    ],
}

NEW["brazil"] = {
    "intro": ("Le Congrès national a deux chambres. Les élus du 4 octobre 2026 siégeront à partir du 1er février 2027 ; les hémicycles montrent la législature sortante, encore en fonction.",
              "The National Congress has two chambers. Those elected on 4 October 2026 take their seats on 1 February 2027; the hemicycles show the outgoing legislature, still in office."),
    "chambers": [
        ch(("Chambre des députés", "Chamber of Deputies"), ("57e législature (2023-2027) · élue à la proportionnelle par État", "57th legislature (2023-2027) · elected by proportional representation in each state"), [
            g("PSOL", "PSOL-REDE", "PSOL-REDE", 16, "#7b1fa2", ("Fédération, soutien du gouvernement", "Federation, backs the government")),
            g("PT", "Brésil de l'espoir (PT, PCdoB, PV)", "Brazil of Hope (PT, PCdoB, PV)", 81, "#c4122d", ("Fédération du président Lula", "President Lula's federation")),
            g("PSB", "PSB", "PSB", 17, "#f9a825", ("Gouvernement", "Government")),
            g("PDT", "PDT", "PDT", 10, "#e57373", ("Indépendant", "Independent")),
            g("Avante", "Avante", "Avante", 5, "#26a69a", ("Gouvernement", "Government")),
            g("MDB", "MDB", "MDB", 38, "#2e7d32", ("Gouvernement", "Government")),
            g("PSD", "PSD", "PSD", 48, "#ff9800", ("Gouvernement", "Government")),
            g("Rep", "Republicanos", "Republicanos", 42, "#4dd0e1", ("Indépendant", "Independent")),
            g("PODE", "Podemos", "Podemos", 27, "#66bb6a", ("Opposition", "Opposition")),
            g("PSDB", "PSDB-Cidadania", "PSDB-Cidadania", 20, "#1e88e5", ("Opposition", "Opposition")),
            g("SD", "Renovação Solidária", "Renovação Solidária", 7, "#ffb74d", ("Opposition", "Opposition")),
            g("UPB", "União Progressista (União Brasil et PP)", "União Progressista (União Brasil and PP)", 98, "#283593", ("Fédération, opposition", "Federation, opposition")),
            g("PL", "Parti libéral", "Liberal Party", 98, "#0d1b5e", ("Parti de Jair Bolsonaro, opposition", "Jair Bolsonaro's party, opposition")),
            g("NOVO", "Novo", "Novo", 5, "#f26522", ("Opposition", "Opposition")),
            g("MISSÃO", "Missão", "Missão", 1, "#5d4037", ("Opposition", "Opposition")),
        ], 513, w("Chambre des députés du Brésil", "Chamber_of_Deputies_(Brazil)"),
            note=("Élue en octobre 2026, la nouvelle Chambre aura le PL pour premier parti (121 sièges), devant la fédération Brésil de l'espoir (92).", "In the new Chamber elected in October 2026, the PL will be the largest party (121 seats), ahead of the Brazil of Hope federation (92).")),
        ch(("Sénat fédéral", "Federal Senate"), ("57e législature · 3 sénateurs par État, mandat de 8 ans", "57th legislature · 3 senators per state, 8-year term"), [
            g("PT", "PT", "PT", 9, "#c4122d", ("Gouvernement", "Government")),
            g("PSB", "PSB", "PSB", 7, "#f9a825", ("Gouvernement", "Government")),
            g("PDT", "PDT", "PDT", 1, "#e57373", ("Gouvernement", "Government")),
            g("Avante", "Avante", "Avante", 1, "#26a69a", ("Opposition", "Opposition")),
            g("MDB", "MDB", "MDB", 9, "#2e7d32", ("Gouvernement", "Government")),
            g("PSD", "PSD", "PSD", 14, "#ff9800", ("Gouvernement", "Government")),
            g("Rep", "Republicanos", "Republicanos", 6, "#4dd0e1", ("Indépendant", "Independent")),
            g("PP", "Progressistas", "Progressistas", 8, "#3f51b5", ("Indépendant", "Independent")),
            g("UNIÃO", "União Brasil", "União Brasil", 3, "#5c6bc0", ("Indépendant", "Independent")),
            g("PODE", "Podemos", "Podemos", 3, "#66bb6a", ("Opposition", "Opposition")),
            g("PSDB", "PSDB", "PSDB", 4, "#1e88e5", ("Opposition", "Opposition")),
            g("PL", "Parti libéral", "Liberal Party", 15, "#0d1b5e", ("Opposition", "Opposition")),
            g("SP", "Sans parti", "No party", 1, GREY),
        ], 81, w("Sénat fédéral du Brésil", "Federal_Senate_(Brazil)"),
            note=("Deux tiers des sièges ont été renouvelés en octobre 2026 : le PL y deviendra le premier parti (28 sièges) en février 2027.", "Two thirds of the seats were renewed in October 2026: the PL will become the largest party (28 seats) in February 2027.")),
    ],
}

NEW["venezuela"] = {
    "intro": ("L'Assemblée nationale, chambre unique, a été élue le 25 mai 2025 lors d'un scrutin boycotté par la principale opposition et dont les résultats ne sont pas reconnus par de nombreux pays.",
              "The National Assembly, the single chamber, was elected on 25 May 2025 in a vote boycotted by the main opposition, whose results many countries do not recognise."),
    "chambers": [
        ch(("Assemblée nationale", "National Assembly"), ("élue le 25 mai 2025 · mandat de 5 ans", "elected on 25 May 2025 · 5-year term"), [
            g("GPP", "Grand pôle patriotique (chavistes)", "Great Patriotic Pole (Chavistas)", 253, "#d32f2f", ("Coalition au pouvoir", "Ruling coalition")),
            g("Ind", "Sièges autochtones", "Indigenous seats", 3, "#ef9a9a", ("Rattachés à la majorité", "Counted with the majority")),
            g("UNT", "Un Nuevo Tiempo–Unión y Cambio", "Un Nuevo Tiempo–Unión y Cambio", 11, "#1565c0", ("Opposition qui a participé au scrutin", "Opposition that took part in the vote")),
            g("AD", "Action démocratique", "Democratic Action", 7, "#fbc02d", ("Opposition", "Opposition")),
            g("Autres", "Autres partis d'opposition", "Other opposition parties", 10, "#90a4ae", ("Fuerza Vecinal 4, Primero Venezuela 2, Cambiemos, El Cambio, Copei, Alianza Lápiz", "Fuerza Vecinal 4, Primero Venezuela 2, Cambiemos, El Cambio, Copei, Alianza Lápiz")),
            g("NP", "Appartenance non précisée", "Affiliation not given", 1, VAC),
        ], 285, w("Assemblée nationale du Venezuela", "National_Assembly_(Venezuela)")),
    ],
}

NEW["cuba"] = {
    "intro": ("L'Assemblée nationale du pouvoir populaire est la chambre unique. Elle ne compte ni groupes ni partis : un seul candidat par siège.",
              "The National Assembly of People's Power is the single chamber. It has no groups or parties: one candidate per seat."),
    "chambers": [
        ch(("Assemblée nationale du pouvoir populaire", "National Assembly of People's Power"), ("élue le 26 mars 2023 · mandat de 5 ans", "elected on 26 March 2023 · 5-year term"), [
            g("Dep", "Députés (candidature unique)", "Deputies (single candidacy)", 470, "#c62828", ("Une large majorité sont membres du Parti communiste", "A large majority are Communist Party members")),
        ], 470, w("Assemblée nationale du pouvoir populaire", "National_Assembly_of_People%27s_Power"),
            maj_t=("Pas d'opposition : les textes sont adoptés à l'unanimité ou presque.", "No opposition: bills pass unanimously or nearly so.")),
    ],
}

NEW["indonesia"] = {
    "intro": ("L'Assemblée délibérative du peuple (MPR) réunit deux chambres : la Chambre des représentants (DPR), qui vote les lois, et le Conseil représentatif régional (DPD), sans partis. Presque tous les partis soutiennent le président Prabowo Subianto.",
              "The People's Consultative Assembly (MPR) brings together two chambers: the House of Representatives (DPR), which passes laws, and the Regional Representative Council (DPD), without parties. Almost every party backs President Prabowo Subianto."),
    "chambers": [
        ch(("Chambre des représentants (DPR)", "House of Representatives (DPR)"), ("élue le 14 février 2024 · mandat de 5 ans", "elected on 14 February 2024 · 5-year term"), [
            g("PDI-P", "PDI-P", "PDI-P", 110, "#d32f2f", ("Hors du gouvernement", "Outside the government")),
            g("PKB", "PKB", "PKB", 68, "#2e7d32", ("Gouvernement", "Government")),
            g("NasDem", "NasDem", "NasDem", 69, "#1e3a8a", ("Soutien sans participation", "Support without joining")),
            g("PKS", "PKS", "PKS", 53, "#f57c00", ("Soutien sans participation", "Support without joining")),
            g("PAN", "PAN", "PAN", 48, "#1e88e5", ("Gouvernement", "Government")),
            g("Dem", "Parti démocrate", "Democratic Party", 44, "#0d47a1", ("Gouvernement", "Government")),
            g("Golkar", "Golkar", "Golkar", 102, "#fbc02d", ("Gouvernement", "Government")),
            g("Gerindra", "Gerindra", "Gerindra", 86, "#8d6e63", ("Parti du président Prabowo", "President Prabowo's party")),
        ], 580, w("Chambre des représentants d'Indonésie", "House_of_Representatives_(Indonesia)"),
            note=("La coalition gouvernementale compte 348 sièges, 470 avec ses soutiens.", "The governing coalition holds 348 seats, 470 with its supporters.")),
        ch(("Conseil représentatif régional (DPD)", "Regional Representative Council (DPD)"), ("élu le 14 février 2024 · 4 membres par province", "elected on 14 February 2024 · 4 members per province"), [
            g("NP", "Membres sans étiquette", "Non-partisan members", 152, APP),
        ], 152, w("Conseil représentatif régional", "Regional_Representative_Council"),
            maj_t=("Les candidats se présentent sans parti ; le Conseil donne des avis sur les lois qui touchent les régions.", "Candidates stand without a party; the Council advises on laws affecting the regions.")),
    ],
}

NEW["malaysia"] = {
    "intro": ("Le Parlement a deux chambres. Le gouvernement d'Anwar Ibrahim repose sur une large coalition au Dewan Rakyat, la chambre élue.",
              "Parliament has two chambers. Anwar Ibrahim's government rests on a broad coalition in the Dewan Rakyat, the elected chamber."),
    "chambers": [
        ch(("Dewan Rakyat (Chambre des représentants)", "Dewan Rakyat (House of Representatives)"), ("élu le 19 novembre 2022 · composition au 29 octobre 2026", "elected on 19 November 2022 · composition as of 29 October 2026"), [
            g("PH", "Pakatan Harapan", "Pakatan Harapan", 75, "#d32f2f", ("DAP 40, PKR 27, Amanah 8 ; coalition du Premier ministre", "DAP 40, PKR 27, Amanah 8; the prime minister's coalition")),
            g("GRS", "Gabungan Rakyat Sabah", "Gabungan Rakyat Sabah", 7, "#4fc3f7", ("Gouvernement", "Government")),
            g("AutresG", "Autres soutiens du gouvernement", "Other government members", 8, "#80cbc4", ("Warisan 3, KDM 2, STAR 1, PBM 1, un indépendant", "Warisan 3, KDM 2, STAR 1, PBM 1, one independent")),
            g("GPS", "Gabungan Parti Sarawak", "Gabungan Parti Sarawak", 23, "#ff8f00", ("Gouvernement", "Government")),
            g("BN", "Barisan Nasional", "Barisan Nasional", 30, "#0d47a1", ("UMNO 26, MCA 2, MIC 1, PBRS 1 ; gouvernement", "UMNO 26, MCA 2, MIC 1, PBRS 1; government")),
            g("CS", "Soutien sans participation", "Confidence and supply", 13, GREY, ("6 députés Bersatu, 6 indépendants, MUDA 1", "6 Bersatu MPs, 6 independents, MUDA 1")),
            g("PN", "Perikatan Nasional", "Perikatan Nasional", 62, "#1b5e20", ("PAS 43, Bersatu 13, Wawasan 6 ; opposition", "PAS 43, Bersatu 13, Wawasan 6; opposition")),
            vac(4),
        ], 222, w("Dewan Rakyat", "Dewan_Rakyat"),
            note=("Le gouvernement compte 143 sièges, 156 avec ses soutiens.", "The government holds 143 seats, 156 with its supporters.")),
        ch(("Dewan Negara (Sénat)", "Dewan Negara (Senate)"), ("26 sénateurs élus par les États, 44 nommés par le roi · composition au 22 novembre 2026", "26 senators elected by the states, 44 appointed by the king · composition as of 22 November 2026"), [
            g("PH", "Pakatan Harapan", "Pakatan Harapan", 20, "#d32f2f", ("PKR 10, DAP 8, Amanah 2", "PKR 10, DAP 8, Amanah 2")),
            g("GRS", "Gabungan Rakyat Sabah", "Gabungan Rakyat Sabah", 3, "#4fc3f7"),
            g("GPS", "Gabungan Parti Sarawak", "Gabungan Parti Sarawak", 5, "#ff8f00"),
            g("BN", "Barisan Nasional", "Barisan Nasional", 10, "#0d47a1", ("UMNO 7, MCA 3", "UMNO 7, MCA 3")),
            g("AutresG", "Autres membres de la majorité", "Other majority members", 8, "#80cbc4", ("STAR 1 et 7 indépendants", "STAR 1 and 7 independents")),
            g("PN", "Perikatan Nasional", "Perikatan Nasional", 8, "#1b5e20", ("PAS 7, Wawasan 1 ; opposition", "PAS 7, Wawasan 1; opposition")),
            vac(16),
        ], 70, w("Dewan Negara", "Dewan_Negara")),
    ],
}

NEW["philippines"] = {
    "intro": ("Le Congrès a deux chambres, élues le 12 mai 2025. Les partis philippins sont peu structurés : les élus se regroupent surtout en majorité et minorité autour des présidents de chambre.",
              "Congress has two chambers, elected on 12 May 2025. Philippine parties are loosely organised: members group mainly into a majority and a minority around each chamber's leadership."),
    "chambers": [
        ch(("Chambre des représentants", "House of Representatives"), ("20e Congrès · 254 sièges de circonscription et 64 de listes", "20th Congress · 254 district seats and 64 party-list seats"), [
            g("Min", "Minorité", "Minority", 27, "#1e88e5", ("Listes 20, Parti libéral 3, NUP 2, Lakas 1, Nacionalista 1", "Party lists 20, Liberal Party 3, NUP 2, Lakas 1, Nacionalista 1")),
            g("Ind", "Bloc indépendant", "Independent bloc", 5, GREY, ("Hugpong sa Tawong Lungsod 3, Lakas 1, une liste", "Hugpong sa Tawong Lungsod 3, Lakas 1, one party list")),
            g("Listes", "Listes de la majorité", "Majority party lists", 43, "#fdd835", ("Majorité", "Majority")),
            g("AutresM", "Autres partis de la majorité", "Other majority parties", 28, "#bcaaa4", ("Nacionalista 17, Parti libéral 3, MKTZNU 2 et 6 élus d'autres partis", "Nacionalista 17, Liberal Party 3, MKTZNU 2 and 6 members of other parties")),
            g("NPC", "NPC", "NPC", 36, "#43a047", ("Majorité", "Majority")),
            g("PFP", "Partido Federal ng Pilipinas", "Partido Federal ng Pilipinas", 52, "#ef6c00", ("Parti du président Marcos, majorité", "President Marcos's party, majority")),
            g("NUP", "NUP", "NUP", 54, "#8e24aa", ("Majorité", "Majority")),
            g("Lakas", "Lakas-CMD", "Lakas-CMD", 73, "#1a237e", ("Majorité", "Majority")),
        ], 318, w("Chambre des représentants des Philippines", "House_of_Representatives_of_the_Philippines"),
            note=("La majorité compte 286 membres.", "The majority has 286 members.")),
        ch(("Sénat", "Senate"), ("élu dans tout le pays · moitié renouvelée tous les 3 ans", "elected nationwide · half renewed every 3 years"), [
            g("Min", "Minorité", "Minority", 10, "#1e88e5", ("Nacionalista 3, PDP-Laban 3, NPC 1, PMP 1, 2 indépendants", "Nacionalista 3, PDP-Laban 3, NPC 1, PMP 1, 2 independents")),
            g("Maj", "Majorité", "Majority", 14, "#43a047", ("NPC 5, 4 indépendants, Akbayan, KANP, Lakas, Parti libéral, Nacionalista", "NPC 5, 4 independents, Akbayan, KANP, Lakas, Liberal Party, Nacionalista")),
        ], 24, w("Sénat des Philippines", "Senate_of_the_Philippines")),
    ],
}

NEW["pakistan"] = {
    "intro": ("Le Parlement a deux chambres. Le gouvernement de Shehbaz Sharif repose sur la PML-N et le PPP. Les députés élus avec le soutien du PTI d'Imran Khan, privé de son symbole électoral en 2024, siègent pour la plupart comme indépendants.",
              "Parliament has two chambers. Shehbaz Sharif's government rests on the PML-N and the PPP. MPs elected with the backing of Imran Khan's PTI, stripped of its electoral symbol in 2024, mostly sit as independents."),
    "chambers": [
        ch(("Assemblée nationale", "National Assembly"), ("élue le 8 février 2024 · mandat de 5 ans", "elected on 8 February 2024 · 5-year term"), [
            g("IndO", "Indépendants (opposition)", "Independents (opposition)", 75, "#e53935", ("Pour la plupart soutenus par le PTI", "Mostly backed by the PTI")),
            g("JUI", "JUI-F", "JUI-F", 10, "#2e7d32", ("Opposition", "Opposition")),
            g("AutresO", "Autres partis d'opposition", "Other opposition parties", 3, "#a5d6a7", ("PKNAP, MWM, PkMAP", "PKNAP, MWM, PkMAP")),
            g("PPP", "PPP", "PPP", 74, "#212121", ("Gouvernement", "Government")),
            g("MQM", "MQM-P", "MQM-P", 22, "#ef9a9a", ("Gouvernement", "Government")),
            g("AutresG", "Autres partis du gouvernement", "Other government parties", 16, "#bcaaa4", ("PML-Q 5, IPP 4, 4 indépendants, PML-Z, BAP, NP", "PML-Q 5, IPP 4, 4 independents, PML-Z, BAP, NP")),
            g("PMLN", "PML-N", "PML-N", 131, "#1b5e20", ("Parti du Premier ministre", "The prime minister's party")),
            vac(5),
        ], 336, w("Assemblée nationale du Pakistan", "National_Assembly_of_Pakistan"),
            note=("Le gouvernement compte 243 sièges, dont 70 sièges réservés aux femmes et aux minorités répartis entre les partis.", "The government holds 243 seats, including 70 seats reserved for women and minorities shared among the parties.")),
        ch(("Sénat", "Senate"), ("élu par les assemblées provinciales · moitié renouvelée tous les 3 ans", "elected by the provincial assemblies · half renewed every 3 years"), [
            g("PTI", "PTI", "PTI", 14, "#e53935", ("Opposition", "Opposition")),
            g("AutresO", "Autres membres de l'opposition", "Other opposition members", 16, "#ef9a9a", ("JUI-F 7, 7 indépendants, MWM, SIC", "JUI-F 7, 7 independents, MWM, SIC")),
            g("PPP", "PPP", "PPP", 26, "#212121", ("Gouvernement", "Government")),
            g("AutresG", "Autres membres de la majorité", "Other majority members", 19, "#bcaaa4", ("7 indépendants, BAP 4, MQM-P 3, ANP 3, NP, PML-Q", "7 independents, BAP 4, MQM-P 3, ANP 3, NP, PML-Q")),
            g("PMLN", "PML-N", "PML-N", 20, "#1b5e20", ("Gouvernement", "Government")),
            vac(1),
        ], 96, w("Sénat du Pakistan", "Senate_of_Pakistan")),
    ],
}

NEW["nigeria"] = {
    "intro": ("L'Assemblée nationale a deux chambres, élues en février 2023 ; les prochaines élections ont lieu en février 2027. Depuis 2023, de nombreux élus ont rejoint l'APC du président Tinubu, qui domine désormais les deux chambres.",
              "The National Assembly has two chambers, elected in February 2023; the next elections are in February 2027. Since 2023, many members have joined President Tinubu's APC, which now dominates both chambers."),
    "chambers": [
        ch(("Chambre des représentants", "House of Representatives"), ("élue le 25 février 2023 · composition en 2026", "elected on 25 February 2023 · composition in 2026"), [
            g("LP", "Labour Party", "Labour Party", 22, "#c62828"),
            g("NNPP", "NNPP", "NNPP", 15, "#ef9a9a"),
            g("Autres", "Autres partis", "Other parties", 9, GREY, ("APGA 5, SDP 2, ADC 1, YPP 1", "APGA 5, SDP 2, ADC 1, YPP 1")),
            g("PDP", "PDP", "PDP", 72, "#1e88e5", ("Principale opposition", "Main opposition")),
            g("APC", "APC", "APC", 242, "#2e7d32", ("Parti du président Tinubu", "President Tinubu's party")),
        ], 360, w("Chambre des représentants du Nigeria", "House_of_Representatives_(Nigeria)")),
        ch(("Sénat", "Senate"), ("élu le 25 février 2023 · 3 sénateurs par État et 1 pour Abuja", "elected on 25 February 2023 · 3 senators per state and 1 for Abuja"), [
            g("ADC", "ADC", "ADC", 8, "#8e24aa", ("Principale opposition", "Main opposition")),
            g("PDP", "PDP", "PDP", 4, "#1e88e5"),
            g("Autres", "Autres partis", "Other parties", 5, GREY, ("NDC 3, APGA 1, Accord 1", "NDC 3, APGA 1, Accord 1")),
            g("APC", "APC", "APC", 88, "#2e7d32", ("Parti du président Tinubu", "President Tinubu's party")),
            g("NP", "Appartenance non précisée", "Affiliation not given", 1, VAC),
            vac(3),
        ], 109, w("Sénat du Nigeria", "Senate_(Nigeria)")),
    ],
}

NEW["kenya"] = {
    "intro": ("Le Parlement a deux chambres, élues le 9 août 2022. Depuis 2024, l'ODM de Raila Odinga, principal parti de la coalition Azimio, participe au « gouvernement élargi » du président Ruto : il n'y a presque plus d'opposition organisée.",
              "Parliament has two chambers, elected on 9 August 2022. Since 2024, Raila Odinga's ODM, the main party in the Azimio coalition, has joined President Ruto's \"broad-based government\": there is almost no organised opposition left."),
    "chambers": [
        ch(("Assemblée nationale", "National Assembly"), ("élue le 9 août 2022 · prochaine élection en août 2027", "elected on 9 August 2022 · next election in August 2027"), [
            g("Azimio", "Azimio la Umoja", "Azimio la Umoja", 158, "#f57c00", ("Coalition menée par l'ODM ; associée au gouvernement depuis 2024", "Coalition led by the ODM; associated with the government since 2024")),
            g("Ind", "Indépendants", "Independents", 12, GREY),
            g("KK", "Kenya Kwanza", "Kenya Kwanza", 179, "#fdd835", ("Coalition du président Ruto, menée par l'UDA", "President Ruto's coalition, led by the UDA")),
        ], 349, w("Assemblée nationale du Kenya", "National_Assembly_(Kenya)")),
        ch(("Sénat", "Senate"), ("47 sénateurs élus, 20 désignés par les partis", "47 elected senators, 20 nominated by the parties"), [
            g("Azimio", "Azimio la Umoja", "Azimio la Umoja", 33, "#f57c00"),
            g("KK", "Kenya Kwanza", "Kenya Kwanza", 33, "#fdd835"),
            vac(1),
        ], 67, w("Sénat du Kenya", "Senate_(Kenya)")),
    ],
}

NEW["egypt"] = {
    "intro": ("Le Parlement a deux chambres, renouvelées en 2025. Les partis qui soutiennent le président al-Sissi y détiennent de très larges majorités.",
              "Parliament has two chambers, renewed in 2025. The parties that back President al-Sisi hold very large majorities in both."),
    "chambers": [
        ch(("Chambre des représentants", "House of Representatives"), ("élue en novembre 2025 · mandat de 5 ans", "elected in November 2025 · 5-year term"), [
            g("Opp", "Partis d'opposition", "Opposition parties", 40, "#e53935", ("Parti social-démocrate 12, Réforme et développement 11, Justice 11, Tagammu 5, Conservateurs 1", "Social Democratic Party 12, Reform and Development 11, Justice 11, Tagammu 5, Conservatives 1")),
            g("Ind", "Indépendants", "Independents", 109, GREY),
            g("AutresG", "Autres partis de la majorité", "Other majority parties", 27, "#bcaaa4", ("Wafd 12, Al-Nour 6, Congrès 4, et trois petits partis", "Wafd 12, Al-Nour 6, Congress 4, and three small parties")),
            g("PRP", "Parti républicain du peuple", "Republican People's Party", 28, "#90caf9"),
            g("FN", "Front national", "National Front", 70, "#5c6bc0"),
            g("HD", "Défenseurs de la patrie", "Homeland Defenders", 91, "#1565c0"),
            g("NF", "Avenir de la nation", "Nation's Future", 231, "#0d1b5e", ("Premier parti, soutien du président", "Largest party, backs the president")),
        ], 596, w("Chambre des représentants d'Égypte", "House_of_Representatives_(Egypt)"),
            note=("La majorité gouvernementale compte 447 sièges.", "The governing majority holds 447 seats.")),
        ch(("Sénat", "Senate"), ("élu en août 2025 · un tiers des membres nommés par le président", "elected in August 2025 · one third of members appointed by the president"), [
            g("Opp", "Partis d'opposition", "Opposition parties", 20, "#e53935", ("Parti social-démocrate 7, Réforme et développement 5, Justice 5, Tagammu 3", "Social Democratic Party 7, Reform and Development 5, Justice 5, Tagammu 3")),
            g("Ind", "Indépendants", "Independents", 11, GREY),
            g("AutresG", "Autres partis de la majorité", "Other majority parties", 20, "#bcaaa4", ("Wafd 6, Congrès 3, et onze petits partis", "Wafd 6, Congress 3, and eleven small parties")),
            g("PRP", "Parti républicain du peuple", "Republican People's Party", 14, "#90caf9"),
            g("FN", "Front national", "National Front", 45, "#5c6bc0"),
            g("HD", "Défenseurs de la patrie", "Homeland Defenders", 72, "#1565c0"),
            g("NF", "Avenir de la nation", "Nation's Future", 118, "#0d1b5e"),
        ], 300, w("Sénat d'Égypte", "Senate_(Egypt)")),
    ],
}

NEW["tunisia"] = {
    "intro": ("Depuis la Constitution de 2022, le Parlement a deux chambres : l'Assemblée des représentants du peuple, élue sans listes de partis, et le Conseil national des régions et des districts, élu indirectement. Les députés se regroupent en blocs parlementaires.",
              "Since the 2022 constitution, Parliament has two chambers: the Assembly of People's Representatives, elected without party lists, and the National Council of Regions and Districts, indirectly elected. Members group into parliamentary blocs."),
    "chambers": [
        ch(("Assemblée des représentants du peuple", "Assembly of People's Representatives"), ("élue en décembre 2022 et janvier 2023 · 3e législature", "elected in December 2022 and January 2023 · 3rd term"), [
            g("LSN", "Ligue souveraine nationale", "National Sovereign League", 15, "#c62828", ("Mouvement Echaab 11, PUPD 2, 2 indépendants", "Echaab Movement 11, PUPD 2, 2 independents")),
            g("PT", "Pour que le peuple triomphe", "For the People to Triumph", 15, "#ef6c00"),
            g("VR", "Voix de la République", "Voice of the Republic", 25, "#1e88e5"),
            g("BNI", "Bloc national indépendant", "National Independent Bloc", 21, "#5c6bc0"),
            g("HT", "Honnêteté et travail", "Honesty and Work", 20, "#26a69a"),
            g("Ahrar", "Al Ahrar", "Al Ahrar", 19, "#8d6e63"),
            g("NI", "Non-inscrits", "Non-attached", 39, GREY),
            vac(7),
        ], 161, w("Assemblée des représentants du peuple", "Assembly_of_the_Representatives_of_the_People"),
            maj=81, note=("Les blocs ne sont pas des partis : tous les candidats se sont présentés à titre individuel.", "The blocs are not parties: every candidate stood as an individual.")),
    ],
}

NEW["uae"] = {
    "intro": ("Le Conseil national fédéral est la seule assemblée fédérale. Il conseille le gouvernement mais ne vote pas les lois à lui seul ; il n'y a pas de partis.",
              "The Federal National Council is the only federal assembly. It advises the government but cannot pass laws on its own; there are no parties."),
    "chambers": [
        ch(("Conseil national fédéral", "Federal National Council"), ("élus du 7 octobre 2023 · mandat de 4 ans", "members elected on 7 October 2023 · 4-year term"), [
            g("Élus", "Élus par un collège électoral", "Elected by an electoral college", 20, "#26a69a", ("Collège désigné par les émirs", "College chosen by the rulers")),
            g("Nommés", "Nommés par les émirs", "Appointed by the rulers", 20, APP),
        ], 40, w("Conseil national fédéral", "Federal_National_Council"),
            maj_t=("Pas de partis ni de majorité : le Conseil a un rôle consultatif.", "No parties or majority: the Council has an advisory role.")),
    ],
}

NEW["qatar"] = {
    "intro": ("Le Conseil de la Choura est la seule assemblée. Ses 30 membres élus en 2021 ont disparu avec la révision constitutionnelle de novembre 2024 : tous sont désormais nommés par l'émir.",
              "The Shura Council is the only assembly. Its 30 members elected in 2021 disappeared with the November 2024 constitutional amendment: all are now appointed by the emir."),
    "chambers": [
        ch(("Conseil de la Choura", "Shura Council"), ("entièrement nommé depuis 2024", "fully appointed since 2024"), [
            g("Nommés", "Nommés par l'émir", "Appointed by the emir", 45, APP),
        ], 45, w("Conseil de la Choura du Qatar", "Shura_Council_of_Qatar"),
            maj_t=("Pas de partis ni d'élections : le Conseil examine les lois et le budget, l'émir décide.", "No parties or elections: the Council reviews laws and the budget, the emir decides.")),
    ],
}

NEW["mali"] = {
    "intro": ("Il n'y a plus d'Assemblée nationale élue depuis le coup d'État de 2020. Le Conseil national de transition, nommé par le président de la transition, fait office de Parlement.",
              "There has been no elected National Assembly since the 2020 coup. The National Transitional Council, appointed by the transitional president, serves as parliament."),
    "chambers": [
        ch(("Conseil national de transition", "National Transitional Council"), ("nommé par décret · composition en 2026", "appointed by decree · composition in 2026"), [
            g("Nommés", "Membres nommés", "Appointed members", 133, APP, ("93 hommes et 40 femmes ; issus de l'armée, des anciens partis et de la société civile", "93 men and 40 women; drawn from the army, former parties and civil society")),
        ], 133, w("Conseil national de transition (Mali)", "National_Transitional_Council_(Mali)"),
            maj_t=("Pas de partis (dissous en mai 2025) : les membres peuvent être révoqués par le président de la transition.", "No parties (dissolved in May 2025): members can be dismissed by the transitional president.")),
    ],
}

NEW["palestine"] = {
    "intro": ("Le Conseil législatif palestinien n'a plus siégé depuis 2007, après la rupture entre le Fatah et le Hamas ; il a été dissous en 2018. Mahmoud Abbas gouverne depuis par décrets-lois. L'hémicycle montre le dernier Conseil élu, en 2006.",
              "The Palestinian Legislative Council has not sat since 2007, after the split between Fatah and Hamas; it was dissolved in 2018. Mahmoud Abbas has since ruled by decree-law. The hemicycle shows the last elected Council, in 2006."),
    "chambers": [
        ch(("Conseil législatif palestinien (dissous)", "Palestinian Legislative Council (dissolved)"), ("élu le 25 janvier 2006 · dissous en décembre 2018", "elected on 25 January 2006 · dissolved in December 2018"), [
            g("Gauche", "Listes de gauche", "Left-wing lists", 5, "#c62828", ("Martyr Abou Ali Moustafa (FPLP) 3, L'Alternative 2", "Martyr Abu Ali Mustafa (PFLP) 3, The Alternative 2")),
            g("Fatah", "Fatah", "Fatah", 45, "#fdd835"),
            g("Autres", "Autres listes et indépendants", "Other lists and independents", 8, GREY, ("Palestine indépendante 2, Troisième voie 2, 4 indépendants", "Independent Palestine 2, Third Way 2, 4 independents")),
            g("Hamas", "Changement et réforme (Hamas)", "Change and Reform (Hamas)", 74, "#2e7d32"),
        ], 132, w("élections législatives palestiniennes de 2006", "2006_Palestinian_legislative_election"),
            maj_t=("Le Conseil ne siège plus : aucune élection législative n'a eu lieu depuis 2006.", "The Council no longer sits: no legislative election has been held since 2006.")),
    ],
}

# Fiches qui avaient déjà une section Parlement, sans hémicycle
NEW["saudi-arabia"] = {"chambers": [
    ch(("Majlis al-Choura (Conseil consultatif)", "Majlis al-Shura (Consultative Council)"), ("9e mandat (2024-2028) · nommé par le roi", "9th term (2024-2028) · appointed by the king"), [
        g("Nommés", "Membres nommés", "Appointed members", 150, APP, ("Au moins 20 % de femmes", "At least 20% women")),
    ], 150, w("Conseil consultatif d'Arabie saoudite", "Consultative_Assembly_of_Saudi_Arabia"),
        maj_t=("Pas de partis ni d'élections : le Conseil propose et commente, le roi décide.", "No parties or elections: the Council proposes and comments, the king decides.")),
]}
NEW["brunei"] = {"chambers": [
    ch(("Conseil législatif", "Legislative Council"), ("nommé par le sultan · mandat de 5 ans", "appointed by the sultan · 5-year term"), [
        g("Off", "Membres de droit (ministres)", "Ex officio members (ministers)", 14, "#5c6bc0"),
        g("Nommés", "Membres nommés", "Appointed members", 20, APP, ("Notables, représentants des districts et personnalités", "Notables, district representatives and public figures")),
    ], 34, w("Conseil législatif de Brunei", "Legislative_Council_of_Brunei"),
        maj_t=("Pas de partis ni d'élections : le Conseil approuve le budget et les lois préparés par le gouvernement.", "No parties or elections: the Council approves the budget and laws drafted by the government.")),
]}
NEW["iran"] = {"chambers": [
    ch(("Assemblée consultative islamique (Majlis)", "Islamic Consultative Assembly (Majlis)"), ("élue les 1er mars et 10 mai 2024 · mandat de 4 ans", "elected on 1 March and 10 May 2024 · 4-year term"), [
        g("Ref", "Réformateurs", "Reformists", 43, "#43a047"),
        g("Ind", "Indépendants", "Independents", 44, GREY),
        g("Princ", "Principalistes (conservateurs)", "Principlists (conservatives)", 198, "#5d4037"),
        vac(5),
    ], 290, w("Assemblée consultative islamique", "Islamic_Consultative_Assembly"),
        note=("Ce sont des tendances, pas des partis ; le Conseil des gardiens avait écarté la plupart des candidats réformateurs.", "These are factions, not parties; the Guardian Council had barred most reformist candidates.")),
]}
NEW["syria"] = {"chambers": [
    ch(("Assemblée du peuple", "People's Assembly"), ("deux tiers choisis par des collèges électoraux (octobre 2025 - mai 2026), un tiers nommé par le président", "two thirds chosen by electoral colleges (October 2025 - May 2026), one third appointed by the president"), [
        g("Ind", "Membres sans parti", "Members without party", 206, APP, ("Les partis n'ont pas d'existence légale pendant la transition", "Parties have no legal standing during the transition")),
        vac(4),
    ], 210, w("Assemblée du peuple de Syrie", "People%27s_Assembly_of_Syria"),
        maj_t=("Pas de groupes officiels : l'Assemblée siège pendant la transition, pour 30 mois renouvelables.", "No official groups: the Assembly sits during the transition, for a renewable 30 months.")),
]}
NEW["drc"] = {"chambers": [
    ch(("Assemblée nationale", "National Assembly"), ("élue le 20 décembre 2023 · mandat de 5 ans", "elected on 20 December 2023 · 5-year term"), [
        g("UDPS", "UDPS/Tshisekedi", "UDPS/Tshisekedi", 70, "#1565c0", ("Parti du président Tshisekedi", "President Tshisekedi's party")),
        g("AFDC", "AFDC-A", "AFDC-A", 35, "#42a5f5"),
        g("UCN", "A/A-UCN", "A/A-UCN", 34, "#26a69a", ("Regroupement de Vital Kamerhe", "Vital Kamerhe's grouping")),
        g("AB", "Agir et bâtir", "Act and Build", 26, "#7e57c2"),
        g("MLC", "MLC", "MLC", 19, "#ef6c00", ("Parti de Jean-Pierre Bemba", "Jean-Pierre Bemba's party")),
        g("Ens", "Ensemble pour la République", "Together for the Republic", 18, "#e53935", ("Parti de Moïse Katumbi, opposition", "Moïse Katumbi's party, opposition")),
        g("Reg", "Autres regroupements de 10 sièges et plus", "Other groupings with 10 seats or more", 144, "#90a4ae", ("AAAP 22, 2A/TDC 21, Alliance bloc 50 20, 4AC 17, AACPG 16, Alliance 2024 15, ANB 13, AA/C 10, Coalition des démocrates 10", "AAAP 22, 2A/TDC 21, Alliance bloc 50 20, 4AC 17, AACPG 16, Alliance 2024 15, ANB 13, AA/C 10, Coalition of Democrats 10")),
        g("Petits", "Partis de moins de 10 sièges", "Parties with fewer than 10 seats", 138, "#cfd8dc"),
        g("Rep", "Élus de la législature précédente", "Members carried over from the previous term", 16, VAC, ("Circonscriptions où le vote n'a pas pu avoir lieu (Kwamouth, Masisi, Rutshuru)", "Constituencies where voting could not take place (Kwamouth, Masisi, Rutshuru)")),
    ], 500, w("Assemblée nationale de RDC", "National_Assembly_(Democratic_Republic_of_the_Congo)"),
        note=("La très large majorité des élus appartient à l'Union sacrée de la nation, la coalition du président.", "The vast majority of members belong to the Sacred Union of the Nation, the president's coalition.")),
]}

# Pays sans Parlement : section explicative, sans hémicycle
NOPARL = {
    "afghanistan": (("Il n'y a plus de Parlement depuis la prise de Kaboul par les talibans en août 2021. Les lois sont des décrets du guide suprême.",
                     "There has been no parliament since the Taliban took Kabul in August 2021. Laws are decrees of the supreme leader."),
                    [{"k": ("Ancien Parlement", "Former parliament"), "h": ("Dissous de fait en 2021", "Dissolved in practice in 2021"),
                      "p": ("La Chambre du peuple (249 sièges) et la Chambre des anciens avaient été élues sous la République islamique ; elles ne se réunissent plus.", "The House of the People (249 seats) and the House of Elders had been elected under the Islamic Republic; they no longer meet.")}]),
    "niger": (("L'Assemblée nationale a été dissoute après le coup d'État du 26 juillet 2023. Un Conseil consultatif de la refondation, nommé, donne des avis au gouvernement de transition.",
               "The National Assembly was dissolved after the coup of 26 July 2023. An appointed Consultative Council for the Refoundation advises the transitional government."),
              [{"k": ("Dernière Assemblée élue", "Last elected assembly"), "h": ("171 sièges, élue en 2020-2021", "171 seats, elected in 2020-2021"),
                "p": ("Dissoute le 26 juillet 2023 ; les partis ont été dissous en mars 2025.", "Dissolved on 26 July 2023; parties were dissolved in March 2025.")}]),
    "sudan": (("Le Soudan n'a plus de Parlement depuis la chute d'Omar el-Béchir en 2019. Le Conseil législatif de transition prévu en 2019 n'a jamais été formé.",
               "Sudan has had no parliament since Omar al-Bashir's fall in 2019. The transitional legislative council planned in 2019 was never formed."),
              [{"k": ("Dernier Parlement élu", "Last elected parliament"), "h": ("Élu en 2015", "Elected in 2015"),
                "p": ("Dissous en avril 2019 ; la guerre ouverte en avril 2023 rend toute élection impossible à court terme.", "Dissolved in April 2019; the war that began in April 2023 makes any election impossible in the short term.")}]),
    "burkina-faso": (("L'Assemblée nationale élue en 2020 a été dissoute après le coup d'État de janvier 2022. Une Assemblée législative de transition, désignée, vote les lois.",
                      "The National Assembly elected in 2020 was dissolved after the January 2022 coup. An appointed Transitional Legislative Assembly passes laws."),
                     [{"k": ("Assemblée législative de transition", "Transitional Legislative Assembly"), "h": ("71 membres désignés", "71 appointed members"),
                       "p": ("Ils sont désignés par les forces armées, les régions, la société civile et le chef de l'État ; il n'y a plus de partis.", "They are chosen by the armed forces, the regions, civil society and the head of state; there are no longer any parties.")}]),
}

# ---------------------------------------------------------------------------
# 2. Secondes chambres à ajouter après la chambre déjà dessinée
# ---------------------------------------------------------------------------
UPPER = {}
UPPER["uk"] = ch(("Chambre des lords", "House of Lords"), ("nommée · composition au 2 décembre 2026", "appointed · composition as of 2 December 2026"), [
    g("Autres", "Verts, Plaid Cymru et indépendant", "Greens, Plaid Cymru and independent", 5, "#66bb6a"),
    g("Lab", "Travaillistes", "Labour", 232, "#e4003b", ("Gouvernement, dont 15 Labour Co-op", "Government, including 15 Labour Co-op")),
    g("LD", "Libéraux-démocrates", "Liberal Democrats", 79, "#faa61a"),
    g("CB", "Crossbenchers (non partisans)", "Crossbenchers (non-party)", 154, "#9e9e9e"),
    g("NA", "Non affiliés et Lord Speaker", "Non-affiliated and Lord Speaker", 46, "#cfd8dc"),
    g("Év", "Évêques de l'Église d'Angleterre", "Church of England bishops", 25, "#7e57c2"),
    g("NI", "Unionistes nord-irlandais", "Northern Irish unionists", 9, "#d46a4c", ("DUP 6, UUP 3", "DUP 6, UUP 3")),
    g("Con", "Conservateurs", "Conservatives", 245, "#0087dc", ("Opposition officielle", "Official opposition")),
], 795, w("Chambre des lords", "House_of_Lords"),
    maj_t=("Les lords sont nommés à vie ; les pairs héréditaires ont été supprimés en 2026. 19 autres pairs sont en congé ou suspendus.", "Peers are appointed for life; hereditary peers were abolished in 2026. 19 more peers are on leave or suspended."))
UPPER["poland"] = ch(("Sénat", "Senate"), ("élu le 15 octobre 2023 · scrutin majoritaire, 100 circonscriptions", "elected on 15 October 2023 · first-past-the-post, 100 constituencies"), [
    g("L", "La Gauche", "The Left", 8, "#d50000"),
    g("KO", "Coalition civique", "Civic Coalition", 42, "#f68f2d"),
    g("TD", "Troisième voie", "Third Way", 8, "#fbc02d"),
    g("NP", "Nouvelle Pologne – Centre", "New Poland – Centre", 6, "#26a69a"),
    g("NI", "Non-inscrits", "Non-attached", 2, GREY),
    g("R+", "Development Plus", "Development Plus", 2, "#90caf9"),
    g("PiS", "Droit et justice (PiS)", "Law and Justice (PiS)", 31, "#263778", ("Opposition", "Opposition")),
    vac(1),
], 100, w("Sénat de Pologne", "Senate_of_Poland"), note=("La coalition gouvernementale compte 64 sièges.", "The governing coalition holds 64 seats."))
UPPER["czechia"] = ch(("Sénat", "Senate"), ("tiers renouvelé en octobre 2026 · mandat de 6 ans", "one third renewed in October 2026 · 6-year term"), [
    g("SEN21", "SEN 21 et indépendants", "SEN 21 and independents", 5, "#ef6c00"),
    g("STAN", "Maires et indépendants (STAN)", "Mayors and Independents (STAN)", 18, "#5c9b37"),
    g("KDU", "KDU-ČSL", "KDU-ČSL", 13, "#f2c200"),
    g("ODS", "ODS et TOP 09", "ODS and TOP 09", 30, "#004494"),
    g("NI", "Non-inscrit", "Non-attached", 1, GREY),
    g("ANO", "ANO", "ANO", 14, "#261060", ("Parti du Premier ministre Babiš", "Prime Minister Babiš's party")),
], 81, w("Sénat de la République tchèque", "Senate_of_the_Czech_Republic"),
    note=("Le parti du gouvernement est minoritaire au Sénat : l'opposition en détient 67 sièges.", "The governing party is in the minority in the Senate: the opposition holds 67 seats."))
UPPER["romania"] = ch(("Sénat", "Senate"), ("élu le 1er décembre 2024 · proportionnelle", "elected on 1 December 2024 · proportional representation"), [
    g("PSD", "Parti social-démocrate", "Social Democratic Party", 44, "#ed1c24"),
    g("USR", "USR", "USR", 18, "#00a6ff"),
    g("UDMR", "UDMR (Hongrois)", "UDMR (Hungarians)", 10, "#2e7d32"),
    g("PNL", "Parti national libéral", "National Liberal Party", 25, "#ffdd00"),
    g("Ind", "Indépendants", "Independents", 7, GREY),
    g("AUR", "AUR", "AUR", 30, "#1a237e"),
    vac(2),
], 136, w("Sénat de Roumanie", "Senate_of_Romania"))
UPPER["ireland"] = ch(("Seanad Éireann (Sénat)", "Seanad Éireann (Senate)"), ("élu en janvier 2025 · 43 par des collèges professionnels, 6 par les diplômés, 11 nommés", "elected in January 2025 · 43 by vocational panels, 6 by graduates, 11 appointed"), [
    g("SF", "Sinn Féin", "Sinn Féin", 6, "#326760"),
    g("Gauche", "Travaillistes, Verts, Sociaux-démocrates", "Labour, Greens, Social Democrats", 4, "#cc0000", ("Labour 2, Verts 1, Sociaux-démocrates 1", "Labour 2, Greens 1, Social Democrats 1")),
    g("Ind", "Indépendants et Aontú", "Independents and Aontú", 14, GREY),
    g("FF", "Fianna Fáil", "Fianna Fáil", 19, "#66bb66"),
    g("FG", "Fine Gael", "Fine Gael", 17, "#6699ff"),
], 60, w("Seanad Éireann", "Seanad_%C3%89ireann"), note=("Le gouvernement compte 36 sièges.", "The government holds 36 seats."))
UPPER["belgium"] = ch(("Sénat", "Senate"), ("désigné après les élections du 9 juin 2024 · 50 élus des parlements régionaux, 10 cooptés", "chosen after the 9 June 2024 elections · 50 members from regional parliaments, 10 co-opted"), [
    g("PTB", "PVDA-PTB", "PVDA-PTB", 6, "#a50000"),
    g("PS", "PS", "PS", 6, "#e4001b"),
    g("Ecolo", "Ecolo-Groen", "Ecolo-Groen", 3, "#3fae49"),
    g("Vooruit", "Vooruit", "Vooruit", 5, "#ff2900"),
    g("Anders", "Anders", "Anders", 3, "#0071bc"),
    g("CD&V", "CD&V", "CD&V", 5, "#f5822a"),
    g("LE", "Les Engagés", "Les Engagés", 5, "#00e6d2"),
    g("MR", "MR (avec ProDG)", "MR (with ProDG)", 9, "#0047ab"),
    g("N-VA", "N-VA", "N-VA", 10, "#ffed00"),
    g("VB", "Vlaams Belang", "Vlaams Belang", 8, "#2b2b2b"),
], 60, w("Sénat de Belgique", "Belgian_Senate"), note=("Les partis de la coalition Arizona y comptent 34 sièges.", "The Arizona coalition parties hold 34 seats."))
UPPER["austria"] = ch(("Conseil fédéral (Bundesrat)", "Federal Council (Bundesrat)"), ("élu par les diètes des Länder", "elected by the state parliaments"), [
    g("Grüne", "Les Verts", "The Greens", 3, "#6ab023"),
    g("SPÖ", "SPÖ", "SPÖ", 18, "#e31e2d"),
    g("NEOS", "NEOS", "NEOS", 1, "#e84188"),
    g("ÖVP", "ÖVP", "ÖVP", 22, "#5bc0de"),
    g("FPÖ", "FPÖ", "FPÖ", 16, "#0056a2"),
], 60, w("Conseil fédéral d'Autriche", "Federal_Council_(Austria)"))
UPPER["slovenia"] = ch(("Conseil national", "National Council"), ("élu indirectement en novembre 2022 · sans partis", "indirectly elected in November 2022 · non-partisan"), [
    g("Loc", "Intérêts locaux", "Local interests", 22, "#26a69a"),
    g("NC", "Activités non commerciales", "Non-commercial activities", 6, "#7e57c2"),
    g("Emp", "Employeurs", "Employers", 4, "#1e88e5"),
    g("Sal", "Salariés", "Employees", 4, "#e53935"),
    g("Agr", "Agriculteurs, artisans et professions libérales", "Farmers, crafts and professions", 4, "#8d6e63"),
], 40, w("Conseil national de Slovénie", "National_Council_(Slovenia)"),
    maj_t=("Le Conseil représente des intérêts, pas des partis ; il peut demander un second vote sur une loi.", "The Council represents interests, not parties; it can demand a second vote on a law."))
UPPER["bosnia"] = ch(("Chambre des peuples", "House of Peoples"), ("désignée en février 2023 · 5 Bosniaques, 5 Croates, 5 Serbes", "chosen in February 2023 · 5 Bosniaks, 5 Croats, 5 Serbs"), [
    g("BosO", "Autres délégués bosniaques", "Other Bosniak delegates", 3, "#4caf50", ("SBiH, DF, Lignes rouges", "SBiH, DF, Red Lines")),
    g("SDA", "SDA", "SDA", 2, "#1b5e20"),
    g("HDZ", "HDZ BiH", "HDZ BiH", 3, "#1565c0"),
    g("CroO", "Autres délégués croates", "Other Croat delegates", 2, "#90caf9", ("HDZ 1990 et un indépendant", "HDZ 1990 and one independent")),
    g("PSS", "Mouvement Srpska sûre", "Safe Srpska Movement", 1, "#ef9a9a"),
    g("SNSD", "SNSD", "SNSD", 4, "#c62828"),
], 15, w("Chambre des peuples de Bosnie-Herzégovine", "House_of_Peoples_of_Bosnia_and_Herzegovina"),
    maj_t=("Chaque peuple dispose d'un droit de veto au nom de son « intérêt vital ».", "Each people has a veto in the name of its \"vital interest\"."))
UPPER["belarus"] = ch(("Conseil de la République", "Council of the Republic"), ("élu le 4 avril 2024 · 56 élus des conseils régionaux, 8 nommés par le président", "elected on 4 April 2024 · 56 chosen by regional councils, 8 appointed by the president"), [
    g("PCB", "Parti communiste", "Communist Party", 1, "#c62828"),
    g("BR", "Belaïa Rous", "Belaya Rus", 16, "#2e7d32"),
    g("Ind", "Sans parti", "No party", 47, APP),
], 64, w("Conseil de la République du Bélarus", "Council_of_the_Republic_(Belarus)"),
    maj_t=("Tous les membres soutiennent le président Loukachenko.", "All members support President Lukashenko."))
UPPER["russia"] = ch(("Conseil de la Fédération", "Federation Council"), ("2 membres par sujet de la Fédération, plus des membres nommés par le président", "2 members per federal subject, plus members appointed by the president"), [
    g("PCFR", "Parti communiste", "Communist Party", 2, "#c62828"),
    g("RJ", "Russie juste", "A Just Russia", 1, "#ffb300"),
    g("Ind", "Sans parti", "No party", 34, APP),
    g("RU", "Russie unie", "United Russia", 136, "#1e3a8a"),
    g("LDPR", "LDPR", "LDPR", 3, "#5c6bc0"),
    vac(2),
], 178, w("Conseil de la Fédération", "Federation_Council_(Russia)"),
    note=("Les groupes sont interdits depuis 2002 : ce sont des appartenances de fait.", "Groups have been banned since 2002: these are de facto affiliations."))
UPPER["india"] = ch(("Rajya Sabha (Conseil des États)", "Rajya Sabha (Council of States)"), ("élue par les assemblées des États · tiers renouvelé tous les 2 ans", "elected by the state assemblies · one third renewed every 2 years"), [
    g("Autres", "Autres partis", "Other parties", 28, GREY, ("DMK 8, BJD 5, YSRCP 4, AAP 3, BRS 3 et quatre petits partis", "DMK 8, BJD 5, YSRCP 4, AAP 3, BRS 3 and four small parties")),
    g("INDIA", "Autres partis de l'alliance INDIA", "Other INDIA alliance parties", 34, "#4fc3f7", ("Trinamool 9, SP 5, CPI(M) 3, JKNC 3, JMM 3, RJD 3…", "Trinamool 9, SP 5, CPI(M) 3, JKNC 3, JMM 3, RJD 3…")),
    g("INC", "Congrès national indien", "Indian National Congress", 30, "#00bfff", ("Opposition officielle", "Official opposition")),
    g("Nom", "Membres nommés", "Nominated members", 7, APP, ("Nommés par le président, votent avec la NDA", "Appointed by the president, vote with the NDA")),
    g("NDA", "Autres partis de la NDA", "Other NDA parties", 28, "#ffb74d", ("AIADMK, JD(U), NCP, TDP 4 chacun…", "AIADMK, JD(U), NCP, TDP 4 each…")),
    g("BJP", "BJP", "BJP", 117, "#ff9933", ("Parti du Premier ministre Modi", "Prime Minister Modi's party")),
    vac(1),
], 245, w("Rajya Sabha", "Rajya_Sabha"))
UPPER["south-africa"] = ch(("Conseil national des provinces", "National Council of Provinces"), ("désigné en juin 2024 · 10 délégués par province", "chosen in June 2024 · 10 delegates per province"), [
    g("EFF", "EFF", "EFF", 10, "#c8102e"),
    g("MK", "uMkhonto weSizwe", "uMkhonto weSizwe", 9, "#2e7d32"),
    g("ANC", "ANC", "ANC", 43, "#008000"),
    g("Autres", "Autres partis", "Other parties", 6, GREY, ("IFP 2, PA 2, UDM 1, ActionSA 1", "IFP 2, PA 2, UDM 1, ActionSA 1")),
    g("DA", "Alliance démocratique", "Democratic Alliance", 20, "#005ba6"),
    g("VF+", "Front de la liberté plus", "Freedom Front Plus", 2, "#ff8c00"),
], 90, w("Conseil national des provinces", "National_Council_of_Provinces"))
UPPER["australia"] = ch(("Sénat", "Senate"), ("moitié renouvelée le 3 mai 2025 · 12 sénateurs par État, 2 par territoire", "half renewed on 3 May 2025 · 12 senators per state, 2 per territory"), [
    g("Greens", "Verts", "Greens", 10, "#10c25b"),
    g("ALP", "Travaillistes", "Labor", 30, "#e53440", ("Gouvernement", "Government")),
    g("Cross", "Autres sénateurs", "Other senators", 5, GREY, ("Jacqui Lambie Network, United Australia, Australia's Voice, 2 indépendants", "Jacqui Lambie Network, United Australia, Australia's Voice, 2 independents")),
    g("Nat", "Nationaux", "Nationals", 4, "#006644"),
    g("Lib", "Libéraux", "Liberals", 22, "#1c4f9c"),
    g("ON", "One Nation", "One Nation", 5, "#f36c21"),
], 76, w("Sénat australien", "Australian_Senate"))
UPPER["colombia"] = ch(("Sénat", "Senate"), ("élu le 8 mars 2026 · circonscription nationale", "elected on 8 March 2026 · national constituency"), [
    g("PH", "Pacte historique", "Historic Pact", 26, "#8e24aa", ("Opposition", "Opposition")),
    g("AutresO", "Autres opposants", "Other opposition", 2, "#ce93d8", ("En Marcha, MAIS", "En Marcha, MAIS")),
    g("Ind", "Partis indépendants", "Independent parties", 12, "#66bb6a", ("Alliance verte 6, MIRA 3, AICO, Nouveau libéralisme, Dignidad", "Green Alliance 6, MIRA 3, AICO, New Liberalism, Dignidad")),
    g("Lib", "Parti libéral", "Liberal Party", 13, "#e53935"),
    g("U", "Parti de la U", "Party of the U", 8, "#ff9800"),
    g("CR", "Cambio Radical", "Radical Change", 7, "#1e88e5"),
    g("AutresG", "Autres partis de la majorité", "Other majority parties", 8, "#bcaaa4", ("Salvación Nacional 4, ASI 3, Parti démocrate 1", "Salvación Nacional 4, ASI 3, Democratic Party 1")),
    g("Cons", "Parti conservateur", "Conservative Party", 10, "#0d47a1"),
    g("CD", "Centre démocratique", "Democratic Centre", 17, "#1a237e"),
], 103, w("Sénat de Colombie", "Senate_of_Colombia"))
UPPER["jordan"] = ch(("Sénat", "Senate"), ("nommé par le roi · mandat de 4 ans", "appointed by the king · 4-year term"), [
    g("Nommés", "Membres nommés", "Appointed members", 69, APP),
], 69, w("Sénat de Jordanie", "Senate_of_Jordan"), maj_t=("Pas de partis : les sénateurs sont nommés par le roi.", "No parties: senators are appointed by the king."))
UPPER["thailand"] = ch(("Sénat", "Senate"), ("choisi en juin 2024 par un vote entre candidats · mandat de 5 ans", "chosen in June 2024 by a vote among candidates · 5-year term"), [
    g("NP", "Sénateurs sans étiquette", "Non-partisan senators", 200, APP),
], 200, w("Sénat de Thaïlande", "Senate_of_Thailand"),
    maj_t=("Les sénateurs n'ont pas d'étiquette ; selon la presse, une large majorité est proche du parti Bhumjaithai.", "Senators carry no label; according to the press, a large majority is close to the Bhumjaithai party."))

# ---------------------------------------------------------------------------
# 3. Complément du 9 décembre 2026 (second relevé)
# ---------------------------------------------------------------------------
NEW["iraq"] = {"chambers": [
    ch(("Conseil des représentants", "Council of Representatives"), ("résultats de l'élection du 11 novembre 2025", "results of the 11 November 2025 election"), [
        g("RDC", "Coalition Reconstruction et développement", "Reconstruction and Development Coalition", 46, "#2e7d32", ("Liste du Premier ministre sortant Mohammed Chia al-Soudani", "List of outgoing Prime Minister Mohammed Shia al-Sudani")),
        g("SoL", "Coalition de l'État de droit", "State of Law Coalition", 29, "#1565c0", ("Nouri al-Maliki", "Nouri al-Maliki")),
        g("Sad", "Bloc al-Sadiqoun", "Al-Sadiqoun Bloc", 27, "#6d4c41", ("Asaïb Ahl al-Haq", "Asa'ib Ahl al-Haq")),
        g("Badr", "Organisation Badr", "Badr Organisation", 18, "#ef6c00"),
        g("NSF", "Alliance des forces de l'État national", "Alliance of Nation State Forces", 18, "#26a69a", ("Ammar al-Hakim", "Ammar al-Hakim")),
        g("Autres", "Autres listes", "Other lists", 99, "#cfd8dc", ("Une trentaine de listes, dont al-Siyada 9, Ishraqat Kanoon 8, Coalition fondamentale 8, Tasmim 6, Huqouq 6", "About thirty lists, including al-Siyada 9, Ishraqat Kanoon 8, Fundamental Coalition 8, Tasmim 6, Huqouq 6")),
        g("Min", "Sièges réservés aux minorités", "Seats reserved for minorities", 9, APP, ("Chrétiens 5, Yézidis, Shabaks, Mandéens et Kurdes faylis 1 chacun", "Christians 5, Yazidis, Shabaks, Mandaeans and Feyli Kurds 1 each")),
        g("Takadum", "Takadum (Progrès)", "Takadum (Progress)", 27, "#8e24aa", ("Mohammed al-Halboussi", "Mohammed al-Halbousi")),
        g("Azem", "Alliance Azem", "Azem Alliance", 15, "#ba68c8"),
        g("PUK", "Union patriotique du Kurdistan", "Patriotic Union of Kurdistan", 15, "#43a047"),
        g("KDP", "Parti démocratique du Kurdistan", "Kurdistan Democratic Party", 26, "#fbc02d"),
    ], 329, w("élections législatives irakiennes de 2025", "2025_Iraqi_parliamentary_election"),
        maj=165, note=("Les listes chiites, sunnites et kurdes se répartissent les postes au sein de larges coalitions ; la composition des blocs évolue après l'élection.", "Shia, Sunni and Kurdish lists share out posts within broad coalitions; bloc membership shifts after the election.")),
]}

UPPER["chile"] = ch(("Sénat", "Senate"), ("législature ouverte le 11 mars 2026 · moitié renouvelée tous les 4 ans", "term opened on 11 March 2026 · half renewed every 4 years"), [
    g("FA", "Frente Amplio", "Frente Amplio", 2, "#7b1fa2", ("Opposition", "Opposition")),
    g("PC", "Parti communiste", "Communist Party", 3, "#c62828", ("Opposition", "Opposition")),
    g("FREVS", "FREVS", "FREVS", 2, "#66bb6a", ("Opposition", "Opposition")),
    g("PS", "Parti socialiste", "Socialist Party", 7, "#e53935", ("Opposition", "Opposition")),
    g("PPD", "PPD", "PPD", 4, "#ffb300", ("Opposition", "Opposition")),
    g("AutresO", "Libéraux et indépendants d'opposition", "Liberals and opposition independents", 3, "#bcaaa4", ("Parti libéral 1, 2 indépendants", "Liberal Party 1, 2 independents")),
    g("PDC", "Démocratie chrétienne", "Christian Democrats", 3, "#29b6f6", ("Opposition", "Opposition")),
    g("IndG", "Indépendant (majorité)", "Independent (government)", 1, GREY),
    g("Evo", "Evópoli", "Evópoli", 4, "#4fc3f7", ("Gouvernement", "Government")),
    g("RN", "Rénovation nationale", "National Renewal", 10, "#1e88e5", ("Gouvernement", "Government")),
    g("UDI", "UDI", "UDI", 5, "#283593", ("Gouvernement", "Government")),
    g("Rep", "Parti républicain", "Republican Party", 5, "#0d1b5e", ("Parti du président Kast", "President Kast's party")),
    g("PNL", "Parti national libertarien", "National Libertarian Party", 1, "#5d4037"),
], 50, ("Wikipédia, Senado de Chile", "https://es.wikipedia.org/wiki/Senado_de_Chile"),
    note=("Le gouvernement de José Antonio Kast compte 25 sénateurs sur 50.", "José Antonio Kast's government holds 25 of the 50 seats."))
UPPER["congo"] = ch(("Sénat", "Senate"), ("élu le 20 août 2023 par les conseils locaux · mandat de 6 ans", "elected on 20 August 2023 by local councils · 6-year term"), [
    g("UPADS", "UPADS", "UPADS", 1, "#26a69a", ("Principal parti d'opposition", "Main opposition party")),
    g("Autres", "Autres partis", "Other parties", 12, "#bcaaa4", ("RDPS 3, MAR 2, Club 2002 2, PRL, UDLC, MCDDI, Rassemblement citoyen, LCEM", "RDPS 3, MAR 2, Club 2002 2, PRL, UDLC, MCDDI, Citizen Rally, LCEM")),
    g("Ind", "Indépendants", "Independents", 7, GREY),
    g("PCT", "Parti congolais du travail", "Congolese Party of Labour", 52, "#c62828", ("Parti du président Sassou Nguesso", "President Sassou Nguesso's party")),
], 72, w("élections sénatoriales congolaises de 2023", "2023_Republic_of_the_Congo_Senate_election"))
UPPER["drc"] = ch(("Sénat", "Senate"), ("élu en 2024 par les assemblées provinciales · composition en 2024", "elected in 2024 by the provincial assemblies · composition in 2024"), [
    g("Ens", "Ensemble pour la République", "Together for the Republic", 3, "#e53935", ("Opposition", "Opposition")),
    g("Ind", "Indépendants", "Independents", 25, GREY),
    g("Vie", "Sénateur à vie", "Senator for life", 1, APP, ("Ancien président de la République", "Former president of the Republic")),
    g("USN", "Union sacrée de la nation", "Sacred Union of the Nation", 70, "#1565c0", ("Coalition du président Tshisekedi", "President Tshisekedi's coalition")),
    vac(10, "Sièges vacants ou non pourvus", "Vacant or unfilled seats"),
], 109, ("Wikipédia, Sénat (RDC)", "https://fr.wikipedia.org/wiki/S%C3%A9nat_(r%C3%A9publique_d%C3%A9mocratique_du_Congo)"))
