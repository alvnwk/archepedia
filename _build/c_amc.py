"""Archè · Amérique centrale : Guatemala, Belize, Honduras, Salvador, Nicaragua, Costa Rica, Panama.
Vérifié le 16 décembre 2026."""
from common import ISSUES_I, secs

D16 = ("16 décembre 2026", "16 December 2026")
CAM = ("Amérique centrale", "Central America")
GOV_I = ("Les principales fonctions au 16 décembre 2026.", "The main offices on 16 December 2026.")
S = secs("lexique")

GT = {
    "name": ("Guatemala", "Guatemala"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique guatémaltèque en clair : le président Bernardo Arévalo, le Congrès, la lutte contre la corruption, les élections générales de juin 2027 et les enjeux. Archè, une création Stoicism.",
             "Guatemalan politics explained: President Bernardo Arévalo, Congress, the fight against corruption, the June 2027 general election and the issues. Archè, a Stoicism creation."),
    "flag": ["#4997d0", "#ffffff", "#4997d0"],
    "lead": ("Le Guatemala, pays le plus peuplé d'Amérique centrale, est une république présidentielle. Bernardo Arévalo, élu en 2023 sur un programme de lutte contre la corruption, gouverne depuis janvier 2024 sans majorité au Congrès. Son mandat a été marqué par un conflit avec le ministère public de Consuelo Porras, qui a poursuivi son parti ; elle a été remplacée à la fin de son mandat, en mai 2026. Le président ne peut pas se représenter : les élections générales sont prévues le 27 juin 2027.",
             "Guatemala, Central America's most populous country, is a presidential republic. Bernardo Arévalo, elected in 2023 on an anti-corruption platform, has governed since January 2024 without a majority in Congress. His term has been marked by a conflict with Attorney General Consuelo Porras, whose office prosecuted his party; she was replaced when her term ended in May 2026. The president cannot run again: the general election is set for 27 June 2027."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1985", "1985 constitution")),
        (("Président", "President"), ("Bernardo Arévalo (Semilla)", "Bernardo Arévalo (Semilla)"), ("Depuis le 14 janvier 2024 ; mandat unique de quatre ans", "Since 14 January 2024; single four-year term")),
        (("Vice-présidente", "Vice-President"), ("Karin Herrera", "Karin Herrera"), ("Depuis janvier 2024", "Since January 2024")),
        (("Parlement", "Parliament"), ("Congrès de la République (160)", "Congress of the Republic (160)"), ("Aucun parti majoritaire", "No party has a majority")),
        (("Prochaines élections", "Next elections"), ("27 juin 2027", "27 June 2027"), ("Générales ; second tour le 22 août 2027", "General; runoff on 22 August 2027")),
        (("Capitale", "Capital"), ("Guatemala", "Guatemala City"), ("Environ 18 millions d'habitants", "About 18 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [
            {"d": ("22 janvier 2027", "22 January 2027"), "h": ("Convocation des élections", "Elections formally called"), "p": ("Date prévue par le calendrier préliminaire du Tribunal suprême électoral.", "Date set by the Supreme Electoral Tribunal's preliminary calendar.")},
            {"d": ("27 juin 2027", "27 June 2027"), "h": ("Élections générales", "General election"), "p": ("Présidence, Congrès et mairies ; second tour présidentiel le 22 août 2027. Le nouveau président entrera en fonction le 14 janvier 2028.", "Presidency, Congress and mayors; presidential runoff on 22 August 2027. The new president will take office on 14 January 2028.")},
        ],
        "next_src": [("AGN, Tribunal suprême électoral", "https://agn.gt/tse-anuncia-que-elecciones-generales-de-guatemala-seran-el-27-de-junio-del-2027/"), ("Prensa Latina", "https://www.prensa-latina.cu/2026/06/25/guatemala-elecciones-primera-vuelta-sera-el-27-de-junio-de-2027/")],
        "news": [
            {"d": ("3 décembre 2026", "3 December 2026"), "h": ("Bras de fer sur le budget 2027", "Standoff over the 2027 budget"), "p": ("En désaccord avec le Congrès sur le budget, qu'il a annoncé vouloir bloquer par son veto, Bernardo Arévalo ordonne d'avancer des fonds au Tribunal suprême électoral.", "At odds with Congress over the budget, which he has said he will veto, Bernardo Arévalo orders funds to be advanced to the Supreme Electoral Tribunal.")},
            {"d": ("Mai 2026", "May 2026"), "h": ("Nouveau procureur général", "New attorney general"), "p": ("À la fin du mandat de Consuelo Porras, Bernardo Arévalo nomme Gabriel García Luna à la tête du ministère public, sur une liste de six candidats.", "When Consuelo Porras's term ends, Bernardo Arévalo appoints Gabriel García Luna to head the public prosecutor's office, from a shortlist of six."), "hot": True},
            {"d": ("Avril 2026", "April 2026"), "h": ("Nouvelle Cour constitutionnelle", "New Constitutional Court"), "p": ("Les juges désignés pour 2026-2031 prennent leurs fonctions ; un nouveau Tribunal suprême électoral est aussi désigné en 2026.", "Judges appointed for 2026-2031 take office; a new Supreme Electoral Tribunal is also appointed in 2026.")},
        ],
        "src": [("Emisoras Unidas, 3 décembre 2026", "https://emisorasunidas.com/nacional/2026/12/03/bernardo-arevalo-ordena-adelantar-fondos-al-tse/"), ("WTOP (AP), mai 2026", "https://wtop.com/world/2026/05/guatemalas-president-replaces-attorney-general-after-years-long-struggle/"), ("Human Rights Watch", "https://www.hrw.org/news/2026/04/29/arevalos-narrow-path-to-change-in-guatemala")],
    },
    "regime": {
        "intro": ("Un président fort, un Congrès fragmenté.", "A strong president and a fragmented Congress."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu au suffrage universel pour quatre ans, sans réélection possible.", "Elected by universal suffrage for four years, with no re-election.")},
            {"k": ("Le Congrès", "Congress"), "h": ("Une chambre", "Single chamber"), "p": ("160 députés élus pour quatre ans à la proportionnelle.", "160 members elected for four years by proportional representation.")},
            {"k": ("Le ministère public", "The public prosecutor"), "h": ("Un pouvoir autonome", "An autonomous power"), "p": ("Le procureur général est nommé pour quatre ans par le président sur une liste proposée par une commission.", "The attorney general is appointed for four years by the president from a list drawn up by a commission.")},
        ],
        "callout": ("Les commissions qui désignent juges et procureurs sont au cœur des débats sur l'indépendance de la justice.", "The commissions that select judges and prosecutors are at the heart of debates on judicial independence."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Guatemala_1993")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Président de la République", "President"), "name": "Bernardo Arévalo", "photo": "Bernardo Arévalo",
             "text": ("Sociologue et ancien diplomate, fils du président Juan José Arévalo (1945-1951), fondateur du mouvement Semilla.", "A sociologist and former diplomat, son of President Juan José Arévalo (1945-1951) and founder of the Semilla movement."),
             "facts": [(("En fonction depuis", "In office since"), ("14 janvier 2024", "14 January 2024"))]},
            {"role": ("Vice-présidente", "Vice-President"), "name": "Karin Herrera", "photo": "Karin Herrera",
             "text": ("Biologiste et universitaire, colistière d'Arévalo en 2023.", "A biologist and academic, Arévalo's running mate in 2023."),
             "facts": [(("En fonction depuis", "In office since"), ("14 janvier 2024", "14 January 2024"))]},
        ],
        "src": [("Rio Times, portrait", "https://www.riotimesonline.com/who-is-bernardo-arevalo-guatemala-profile-2026/")],
    },
    "parties": {
        "intro": ("Un système très fragmenté, où les partis naissent et disparaissent vite.", "A very fragmented system where parties appear and vanish quickly."),
        "list": [
            (("Mouvement Semilla", "Semilla Movement"), "Semilla", ("Centre gauche", "Centre-left"), ("Parti du président ; ses députés siègent comme indépendants après sa suspension par la justice.", "The president's party; its members sit as independents after its suspension by the courts.")),
            (("Vamos", "Vamos"), "Vamos", ("Droite", "Right"), ("Parti de l'ancien président Alejandro Giammattei.", "Former president Alejandro Giammattei's party.")),
            (("Union nationale de l'espérance", "National Unity of Hope"), "UNE", ("Centre gauche", "Centre-left"), ("Parti de Sandra Torres, battue au second tour de 2023.", "Sandra Torres's party, defeated in the 2023 runoff.")),
        ],
        "src": [("Wikipédia, élections de 2023", "https://en.wikipedia.org/wiki/2023_Guatemalan_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin présidentiel.", "The last presidential vote."),
        "list": [
            {"k": ("Présidentielle, second tour, 20 août 2023", "Presidential runoff, 20 August 2023"), "h": ("Victoire de Bernardo Arévalo", "Bernardo Arévalo wins"),
             "p": ("Le résultat a ensuite été contesté par le ministère public, sans être annulé.", "The result was later challenged by the public prosecutor's office, without being overturned."),
             "bars": [("Bernardo Arévalo", 60.9), ("Sandra Torres", 39.1)], "aria": ("Résultats du second tour de 2023, en %", "2023 runoff results, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2023_Guatemalan_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Congrès de la République', 'Congress of the Republic'), 'meta': ('Élu le 25 juin 2023', 'Elected on 25 June 2023'), 'rows': 7, 'groups': [['Semilla', ('Élus de Semilla', 'Semilla members'), 24, '#00a6a6'], ['Winaq', ('Winaq-URNG', 'Winaq-URNG'), 1, '#8e24aa'], ['UNE', ("Union nationale de l'espérance", 'National Unity of Hope'), 27, '#2e7d32'], ['Autres', ('Autres partis (13)', 'Other parties (13)'), 24, '#a7a9ac'], ['Cabal', ('Cabal', 'Cabal'), 18, '#ff8f00'], ['Valor', ('Valor', 'Valor'), 11, '#5d4037'], ['Viva', ('Viva', 'Viva'), 9, '#e53935'], ['Todos', ('Todos', 'Todos'), 6, '#1e88e5'], ['Vamos', ('Vamos', 'Vamos'), 40, '#0d47a1']], 'note': ('Les députés de Semilla siègent comme indépendants depuis la suspension du parti par la justice.', "Semilla's members sit as independents since the courts suspended the party."), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Congress_of_Guatemala')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La justice et la corruption", "Justice and corruption"), ("Le remplacement du procureur général et la désignation des juges sont suivis de près.", "The replacement of the attorney general and the appointment of judges are closely watched.")),
            (("La sécurité", "Security"), ("Des évasions de chefs de gangs en 2025 ont conduit à des états d'exception.", "Gang leaders' prison escapes in 2025 led to states of emergency.")),
            (("Les migrations", "Migration"), ("Expulsions depuis les États-Unis et transferts de fonds des émigrés, qui pèsent près d'un cinquième du PIB.", "Deportations from the United States and remittances from emigrants, worth nearly a fifth of GDP.")),
            (("La pauvreté", "Poverty"), ("Plus de la moitié de la population est pauvre, en particulier dans les communautés autochtones.", "More than half the population is poor, especially in Indigenous communities.")),
        ],
        "src": [("Human Rights Watch", "https://www.hrw.org/news/2026/04/29/arevalos-narrow-path-to-change-in-guatemala")],
    },
    "history": [
        ("1821", ("Indépendance vis-à-vis de l'Espagne.", "Independence from Spain.")),
        ("1954", ("Renversement du président Árbenz avec le soutien des États-Unis.", "President Árbenz overthrown with US backing.")),
        ("1960-1996", ("Guerre civile, environ 200 000 morts ou disparus.", "Civil war, about 200,000 dead or disappeared.")),
        ("1996", ("Accords de paix.", "Peace accords.")),
        ("2015", ("Démission du président Pérez Molina pour corruption.", "President Pérez Molina resigns over corruption.")),
        ("2024", ("Bernardo Arévalo prend ses fonctions.", "Bernardo Arévalo takes office.")),
    ],
    "sources": [
        (("Tribunal suprême électoral", "Supreme Electoral Tribunal"), "https://www.tse.org.gt/"),
        (("Congrès de la République", "Congress of the Republic"), "https://www.congreso.gob.gt/"),
    ],
}

BZ = {
    "name": ("Belize", "Belize"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique bélizienne en clair : le Premier ministre John Briceño, le Parti uni du peuple, la monarchie, le différend avec le Guatemala et les enjeux. Archè, une création Stoicism.",
             "Belizean politics explained: Prime Minister John Briceño, the People's United Party, the monarchy, the dispute with Guatemala and the issues. Archè, a Stoicism creation."),
    "flag": ["#003f87", "#ce1126", "#003f87"],
    "lead": ("Le Belize, seul pays anglophone d'Amérique centrale, est une monarchie parlementaire dont le roi Charles III est le chef d'État. Le Premier ministre John Briceño, du Parti uni du peuple, a été reconduit en mars 2025 avec une large majorité. Le pays attend la décision de la Cour internationale de justice sur la revendication territoriale du Guatemala.",
             "Belize, the only English-speaking country in Central America, is a parliamentary monarchy with King Charles III as head of state. Prime Minister John Briceño of the People's United Party was returned in March 2025 with a large majority. The country awaits the International Court of Justice's ruling on Guatemala's territorial claim."),
    "facts": [
        (("Régime", "System"), ("Monarchie parlementaire", "Parliamentary monarchy"), ("Constitution de 1981", "1981 constitution")),
        (("Chef de l'État", "Head of state"), ("Le roi Charles III", "King Charles III"), ("Représenté par la gouverneure générale Froyla Tzalam", "Represented by Governor-General Froyla Tzalam")),
        (("Premier ministre", "Prime Minister"), ("John Briceño (PUP)", "John Briceño (PUP)"), ("Depuis le 12 novembre 2020", "Since 12 November 2020")),
        (("Parlement", "Parliament"), ("Chambre des représentants (31) et Sénat nommé", "House of Representatives (31) and appointed Senate"), ("PUP : 26 sièges en 2025", "PUP: 26 seats in 2025")),
        (("Capitale", "Capital"), ("Belmopan", "Belmopan"), ("Environ 420 000 habitants", "About 420,000 people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Au plus tard en 2030", "By 2030"), "h": ("Élections générales", "General election"), "p": ("La législature dure au plus cinq ans.", "Parliament sits for at most five years.")}],
        "next_src": [("Constitute Project", "https://www.constituteproject.org/constitution/Belize_2011")],
        "news": [
            {"d": ("Juillet 2026", "July 2026"), "h": ("Rencontre à Washington", "Meeting in Washington"), "p": ("John Briceño rencontre le secrétaire d'État adjoint américain Christopher Landau ; il est question de sécurité et d'un programme d'aide du Millennium Challenge Corporation.", "John Briceño meets US Deputy Secretary of State Christopher Landau; talks cover security and a Millennium Challenge Corporation aid programme.")},
            {"d": ("12 mars 2025", "12 March 2025"), "h": ("Briceño reconduit", "Briceño returned"), "p": ("Le Parti uni du peuple remporte 26 des 31 sièges.", "The People's United Party wins 26 of the 31 seats."), "hot": True},
        ],
        "src": [("Bureau de presse du gouvernement", "https://www.pressoffice.gov.bz/?p=18286"), ("Jamaica Observer", "https://www.jamaicaobserver.com/2025/03/14/john-briceno-sworn-second-consecutive-term-belize-pm/")],
    },
    "regime": {
        "intro": ("Un système parlementaire hérité du Royaume-Uni.", "A parliamentary system inherited from the United Kingdom."),
        "cards": [
            {"k": ("Le roi", "The King"), "h": ("Chef de l'État", "Head of state"), "p": ("Rôle symbolique, exercé par un gouverneur général bélizien.", "A symbolic role, exercised by a Belizean governor-general.")},
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Chef du parti majoritaire à la Chambre des représentants.", "Leader of the majority party in the House of Representatives.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("31 députés élus au scrutin majoritaire et un Sénat nommé.", "31 members elected by first-past-the-post and an appointed Senate.")},
        ],
        "callout": ("Le Belize est membre du Commonwealth, de la CARICOM et du Système d'intégration centraméricain.", "Belize belongs to the Commonwealth, CARICOM and the Central American Integration System."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Belize_2011")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "John Briceño", "photo": "John Briceño",
             "text": ("Chef du Parti uni du peuple depuis 2016, ancien vice-Premier ministre.", "Leader of the People's United Party since 2016 and a former deputy prime minister."),
             "facts": [(("En fonction depuis", "In office since"), ("12 novembre 2020", "12 November 2020"))]},
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/belize-politics-key-players-2026/")],
    },
    "parties": {
        "intro": ("Deux grands partis.", "Two main parties."),
        "list": [
            (("Parti uni du peuple", "People's United Party"), "PUP", ("Centre gauche", "Centre-left"), ("Au pouvoir depuis 2020.", "In power since 2020.")),
            (("Parti démocratique uni", "United Democratic Party"), "UDP", ("Centre droit", "Centre-right"), ("Opposition, dirigée par Tracy Panton.", "Opposition, led by Tracy Panton.")),
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/belize-politics-key-players-2026/")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Législatives, 12 mars 2025", "General election, 12 March 2025"), "h": ("Large victoire du PUP", "Large PUP victory"), "p": ("Sièges à la Chambre des représentants.", "Seats in the House of Representatives."),
             "bars": [("PUP", 26), ("UDP", 5)], "aria": ("Sièges en 2025", "Seats in 2025"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Belizean_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Chambre des représentants', 'House of Representatives'), 'meta': ('Élu le 12 mars 2025', 'Elected on 12 March 2025'), 'rows': 4, 'groups': [['PUP', ('Parti uni du peuple', "People's United Party"), 26, '#1e5bc6'], ['UDP', ('Parti démocratique uni', 'United Democratic Party'), 5, '#c8102e']], 'note': ("Le Sénat, nommé, n'est pas représenté ici.", 'The appointed Senate is not shown here.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/2025_Belizean_general_election')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le différend avec le Guatemala", "The dispute with Guatemala"), ("Le Guatemala revendique une partie du territoire ; l'affaire est devant la Cour internationale de justice depuis 2019.", "Guatemala claims part of the territory; the case has been before the International Court of Justice since 2019.")),
            (("La dette", "Debt"), ("Le gouvernement vise une dette publique sous 50 % du PIB d'ici 2030.", "The government aims to bring public debt below 50 % of GDP by 2030.")),
            (("La criminalité", "Crime"), ("Violence liée aux gangs, surtout à Belize City.", "Gang-related violence, mainly in Belize City.")),
        ],
        "src": [("Cour internationale de justice", "https://www.icj-cij.org/case/177")],
    },
    "history": [
        ("1862", ("Colonie britannique du Honduras britannique.", "Colony of British Honduras.")),
        ("1973", ("Le territoire prend le nom de Belize.", "The territory is renamed Belize.")),
        ("1981", ("Indépendance.", "Independence.")),
        ("2019", ("Référendum en faveur d'un recours à la Cour internationale de justice.", "Referendum backs taking the dispute to the International Court of Justice.")),
        ("2020", ("Victoire du PUP ; John Briceño Premier ministre.", "PUP victory; John Briceño becomes prime minister.")),
    ],
    "sources": [
        (("Bureau de presse du gouvernement", "Government Press Office"), "https://www.pressoffice.gov.bz/"),
        (("Assemblée nationale", "National Assembly"), "https://www.nationalassembly.gov.bz/"),
    ],
}

HN = {
    "name": ("Honduras", "Honduras"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique hondurienne en clair : le président Nasry Asfura, l'élection serrée de 2025, le Congrès national, la sécurité et les enjeux. Archè, une création Stoicism.",
             "Honduran politics explained: President Nasry Asfura, the close 2025 election, the National Congress, security and the issues. Archè, a Stoicism creation."),
    "flag": ["#00bce4", "#ffffff", "#00bce4"],
    "lead": ("Le Honduras est une république présidentielle. Nasry Asfura, du Parti national, a pris ses fonctions le 27 janvier 2026 après avoir devancé Salvador Nasralla d'environ 26 000 voix, au terme d'un dépouillement long et contesté. Soutenu par Donald Trump pendant la campagne, il a engagé une politique d'austérité et un rapprochement avec Washington. La gauche du parti Libre, au pouvoir de 2022 à 2026 avec Xiomara Castro, est arrivée troisième.",
             "Honduras is a presidential republic. Nasry Asfura of the National Party took office on 27 January 2026 after beating Salvador Nasralla by about 26,000 votes following a long and disputed count. Backed by Donald Trump during the campaign, he has launched an austerity drive and moved closer to Washington. The left-wing Libre party, in power from 2022 to 2026 under Xiomara Castro, came third."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1982", "1982 constitution")),
        (("Président", "President"), ("Nasry Asfura (Parti national)", "Nasry Asfura (National Party)"), ("Depuis le 27 janvier 2026", "Since 27 January 2026")),
        (("Parlement", "Parliament"), ("Congrès national (128)", "National Congress (128)"), ("Élu en même temps que le président", "Elected at the same time as the president")),
        (("Prochaines élections", "Next elections"), ("Novembre 2029", "November 2029"), ("Générales", "General")),
        (("Capitale", "Capital"), ("Tegucigalpa", "Tegucigalpa"), ("Environ 10 millions d'habitants", "About 10 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Novembre 2029", "November 2029"), "h": ("Élections générales", "General election"), "p": ("Présidence, Congrès et mairies, tous les quatre ans.", "Presidency, Congress and mayors, every four years.")}],
        "next_src": [("Constitute Project", "https://www.constituteproject.org/constitution/Honduras_2013")],
        "news": [
            {"d": ("15 décembre 2026", "15 December 2026"), "h": ("Réforme électorale sans second tour", "Electoral reform without a runoff"), "p": ("Le Congrès adopte une réforme électorale, mais l'instauration d'un second tour présidentiel échoue avec 79 voix sur les 86 nécessaires.", "Congress passes an electoral reform, but a proposed presidential runoff fails with 79 of the 86 votes needed.")},
            {"d": ("Printemps 2026", "Spring 2026"), "h": ("Austérité et réforme de l'État", "Austerity and state reform"), "p": ("Le gouvernement réduit le budget 2026, prévoit de supprimer ou fusionner une vingtaine d'institutions et réexamine ses relations avec Pékin, sans exclure un retour vers Taïwan.", "The government cuts the 2026 budget, plans to close or merge around twenty institutions and reviews its relations with Beijing, without ruling out a return to Taiwan.")},
            {"d": ("27 janvier 2026", "27 January 2026"), "h": ("Investiture de Nasry Asfura", "Nasry Asfura sworn in"), "p": ("Il succède à Xiomara Castro après l'élection du 30 novembre 2025.", "He succeeds Xiomara Castro after the election of 30 November 2025."), "hot": True},
        ],
        "src": [("The Rio Times, décembre 2026", "https://www.riotimesonline.com/honduras-congress-rejects-presidential-runoff/"), ("Americas Quarterly", "https://americasquarterly.org/article/asfuras-pragmatism-collides-with-honduras-reality/"), ("Atlantic Council", "https://www.atlanticcouncil.org/in-depth-research-reports/issue-brief/one-month-in-can-hondurass-new-president-put-the-country-on-the-path-to-lasting-economic-gains/")],
    },
    "regime": {
        "intro": ("Un président élu à un seul tour.", "A president elected in a single round."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour quatre ans à la majorité relative ; la Constitution interdit la réélection, mais une décision de justice de 2015 l'a permise.", "Elected for four years by plurality; the constitution bans re-election, but a 2015 court ruling allowed it.")},
            {"k": ("Le Congrès national", "The National Congress"), "h": ("Une chambre", "Single chamber"), "p": ("128 députés élus à la proportionnelle par département.", "128 members elected by proportional representation by department.")},
            {"k": ("Le Conseil national électoral", "The National Electoral Council"), "h": ("Arbitre des scrutins", "Election authority"), "p": ("Ses trois membres sont issus des trois grands partis.", "Its three members come from the three main parties.")},
        ],
        "callout": ("Le pays a connu un coup d'État en 2009, qui a renversé le président Manuel Zelaya.", "The country went through a coup in 2009, which overthrew President Manuel Zelaya."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Honduras_2013")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Président de la République", "President"), "name": "Nasry Asfura", "photo": "Nasry Asfura",
             "text": ("Entrepreneur du bâtiment, ancien maire de Tegucigalpa (2014-2022), battu à la présidentielle de 2021.", "A construction businessman, former mayor of Tegucigalpa (2014-2022), defeated in the 2021 presidential election."),
             "facts": [(("En fonction depuis", "In office since"), ("27 janvier 2026", "27 January 2026"))]},
        ],
        "src": [("Wikipédia, Nasry Asfura", "https://en.wikipedia.org/wiki/Nasry_Asfura")],
    },
    "parties": {
        "intro": ("Trois grandes forces.", "Three main forces."),
        "list": [
            (("Parti national", "National Party"), "PN", ("Droite", "Right"), ("Au pouvoir depuis 2026, et de 2010 à 2022.", "In power since 2026, and from 2010 to 2022.")),
            (("Parti libéral", "Liberal Party"), "PL", ("Centre", "Centre"), ("Parti de Salvador Nasralla, deuxième en 2025.", "Salvador Nasralla's party, runner-up in 2025.")),
            (("Liberté et refondation", "Liberty and Refoundation"), "Libre", ("Gauche", "Left"), ("Parti de Xiomara Castro et Manuel Zelaya, au pouvoir de 2022 à 2026.", "The party of Xiomara Castro and Manuel Zelaya, in power from 2022 to 2026.")),
        ],
        "src": [("Wikipédia, élections de 2025", "https://en.wikipedia.org/wiki/2025_Honduran_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin présidentiel.", "The last presidential vote."),
        "list": [
            {"k": ("Présidentielle, 30 novembre 2025", "Presidential, 30 November 2025"), "h": ("Asfura élu de justesse", "Asfura narrowly elected"),
             "p": ("Résultats officiels arrondis ; le dépouillement a duré plusieurs semaines et l'opposition a dénoncé des irrégularités.", "Official results, rounded; the count took several weeks and the opposition alleged irregularities."),
             "bars": [("Nasry Asfura", 40.3), ("Salvador Nasralla", 39.5), ("Rixi Moncada", 19.2)], "aria": ("Résultats de 2025, en %", "2025 results, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_Honduran_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Congrès national', 'National Congress'), 'meta': ('Élu le 30 novembre 2025', 'Elected on 30 November 2025'), 'rows': 6, 'groups': [['Libre', ('Liberté et refondation', 'Liberty and Refoundation'), 35, '#c2185b'], ['PINU', ('PINU', 'PINU'), 2, '#f39200'], ['PL', ('Parti libéral', 'Liberal Party'), 41, '#e53935'], ['DC', ('Démocratie chrétienne', 'Christian Democrats'), 1, '#7cb342'], ['PN', ('Parti national', 'National Party'), 49, '#1e5bc6']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/National_Congress_of_Honduras')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Violence des gangs et du narcotrafic ; l'état d'exception décrété en 2022 a été prolongé plusieurs fois.", "Gang and drug-trafficking violence; the state of emergency declared in 2022 was extended several times.")),
            (("La corruption", "Corruption"), ("L'ancien président Juan Orlando Hernández, condamné aux États-Unis, a été gracié par Donald Trump en décembre 2025.", "Former president Juan Orlando Hernández, convicted in the United States, was pardoned by Donald Trump in December 2025.")),
            (("Les migrations", "Migration"), ("Les envois d'argent des émigrés représentent plus d'un quart du PIB.", "Remittances from emigrants account for more than a quarter of GDP.")),
            (("La diplomatie", "Diplomacy"), ("La question d'un retour des relations avec Taïwan, rompues en 2023, est posée.", "Whether to restore relations with Taiwan, cut in 2023, is under discussion.")),
        ],
        "src": [("Americas Quarterly", "https://americasquarterly.org/article/asfuras-pragmatism-collides-with-honduras-reality/")],
    },
    "history": [
        ("1821", ("Indépendance vis-à-vis de l'Espagne.", "Independence from Spain.")),
        ("1982", ("Retour à un régime civil.", "Return to civilian rule.")),
        ("1998", ("L'ouragan Mitch fait plus de 7 000 morts.", "Hurricane Mitch kills more than 7,000 people.")),
        ("2009", ("Coup d'État contre Manuel Zelaya.", "Coup against Manuel Zelaya.")),
        ("2022", ("Xiomara Castro, première femme présidente.", "Xiomara Castro, first woman president.")),
        ("2026", ("Nasry Asfura président.", "Nasry Asfura becomes president.")),
    ],
    "sources": [
        (("Conseil national électoral", "National Electoral Council"), "https://www.cne.hn/"),
        (("Congrès national", "National Congress"), "https://www.congresonacional.hn/"),
    ],
}

SV = {
    "name": ("Salvador", "El Salvador"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique salvadorienne en clair : le président Nayib Bukele, Nouvelles idées, la réforme constitutionnelle de 2025, les élections du 28 février 2027, le régime d'exception et les enjeux. Archè, une création Stoicism.",
             "Salvadoran politics explained: President Nayib Bukele, Nuevas Ideas, the 2025 constitutional reform, the 28 February 2027 elections, the state of exception and the issues. Archè, a Stoicism creation."),
    "flag": ["#0f47af", "#ffffff", "#0f47af"],
    "lead": ("Le Salvador est dirigé depuis 2019 par Nayib Bukele, réélu en 2024 avec plus de 80 % des voix. Son parti, Nouvelles idées, contrôle l'Assemblée législative. Une réforme constitutionnelle adoptée en juillet 2025 a supprimé la limite des mandats présidentiels, porté le mandat à six ans et avancé les élections : présidentielle, législatives et municipales auront lieu ensemble le 28 février 2027, et Nayib Bukele est candidat à un troisième mandat. Sa politique contre les gangs, menée sous un régime d'exception depuis 2022, est très populaire mais critiquée par des organisations de défense des droits humains.",
             "El Salvador has been led since 2019 by Nayib Bukele, re-elected in 2024 with more than 80 % of the vote. His party, Nuevas Ideas, controls the Legislative Assembly. A constitutional reform passed in July 2025 abolished presidential term limits, extended the term to six years and brought the elections forward: presidential, legislative and municipal votes will be held together on 28 February 2027, and Nayib Bukele is running for a third term. His crackdown on gangs, carried out under a state of exception since 2022, is very popular but criticised by human rights groups."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1983, réformée en 2025", "1983 constitution, amended in 2025")),
        (("Président", "President"), ("Nayib Bukele (Nouvelles idées)", "Nayib Bukele (Nuevas Ideas)"), ("Depuis le 1er juin 2019 ; réélu en 2024", "Since 1 June 2019; re-elected in 2024")),
        (("Vice-président", "Vice-President"), ("Félix Ulloa", "Félix Ulloa"), ("Depuis 2019", "Since 2019")),
        (("Parlement", "Parliament"), ("Assemblée législative (60)", "Legislative Assembly (60)"), ("Nouvelles idées : 54 sièges en 2024", "Nuevas Ideas: 54 seats in 2024")),
        (("Prochaines élections", "Next elections"), ("28 février 2027", "28 February 2027"), ("Présidentielle, législatives et municipales", "Presidential, legislative and municipal")),
        (("Capitale", "Capital"), ("San Salvador", "San Salvador"), ("Environ 6,3 millions d'habitants", "About 6.3 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("28 février 2027", "28 February 2027"), "h": ("Élections générales", "General election"), "p": ("Un seul tour depuis la réforme de 2025 ; le mandat présidentiel en cours s'achève le 1er juin 2027 au lieu de 2029. L'élu gouvernera jusqu'en 2033.", "A single round since the 2025 reform; the current presidential term ends on 1 June 2027 instead of 2029. The winner will serve until 2033.")}],
        "next_src": [("Al Jazeera, 20 novembre 2026", "https://aljazeera.com/news/2026/11/20/el-salvadors-bukele-expected-to-formalise-bid-for-third-presidential-term"), ("WOLA", "https://www.wola.org/es/analysis/elecciones-el-salvador-bukele-2027/")],
        "news": [
            {"d": ("24 novembre 2026", "24 November 2026"), "h": ("Cinq candidats à la présidence", "Five presidential candidates"), "p": ("La candidature de Nayib Bukele est officialisée ; cinq partis présentent un candidat.", "Nayib Bukele's candidacy is made official; five parties are fielding a candidate.")},
            {"d": ("19 novembre 2026", "19 November 2026"), "h": ("Fin des inscriptions", "Registration closes"), "p": ("Clôture du dépôt des candidatures ; Nayib Bukele se présente à nouveau avec Félix Ulloa.", "Candidate registration closes; Nayib Bukele runs again with Félix Ulloa."), "hot": True},
            {"d": ("Juillet 2026", "July 2026"), "h": ("Bukele investi par son parti", "Bukele nominated by his party"), "p": ("Nouvelles idées ratifie sa candidature à un troisième mandat.", "Nuevas Ideas ratifies his bid for a third term.")},
            {"d": ("31 juillet 2025", "31 July 2025"), "h": ("Réforme constitutionnelle", "Constitutional reform"), "p": ("Réélection illimitée, mandat de six ans, suppression du second tour et élections avancées à 2027.", "Unlimited re-election, a six-year term, no runoff and elections brought forward to 2027.")},
        ],
        "src": [("Estrategia y Negocios", "https://www.revistaeyn.com/centroamericaymundo/el-salvador-cinco-candidatos-aspiran-a-presidencia-con-bukele-de-favorito-HB32881161"), ("Al Jazeera", "https://aljazeera.com/news/2026/11/20/el-salvadors-bukele-expected-to-formalise-bid-for-third-presidential-term"), ("ABC News (AP)", "https://abcnews.com/International/wireStory/el-salvadors-ruling-party-clears-bukeles-3rd-term-134732056")],
    },
    "regime": {
        "intro": ("Un pouvoir concentré autour du président.", "Power concentrated around the president."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour six ans, rééligible sans limite depuis 2025.", "Elected for six years, with no term limit since 2025.")},
            {"k": ("L'Assemblée législative", "The Legislative Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("60 députés depuis 2024, contre 84 auparavant.", "60 members since 2024, down from 84.")},
            {"k": ("La justice", "The judiciary"), "h": ("Cour suprême renouvelée en 2021", "Supreme Court replaced in 2021"), "p": ("L'Assemblée a remplacé les juges constitutionnels en 2021 ; la nouvelle chambre a autorisé la réélection en 2024.", "The Assembly replaced the constitutional judges in 2021; the new chamber allowed re-election in 2024.")},
        ],
        "callout": ("Le régime d'exception, renouvelé chaque mois depuis mars 2022, suspend certaines garanties ; plus de 80 000 personnes ont été arrêtées.", "The state of exception, renewed every month since March 2022, suspends some guarantees; more than 80,000 people have been arrested."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/El_Salvador_2014"), ("Human Rights Watch", "https://www.hrw.org/americas/el-salvador")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Président de la République", "President"), "name": "Nayib Bukele", "photo": "Nayib Bukele",
             "text": ("Ancien publicitaire et maire de San Salvador, fondateur de Nouvelles idées ; il a fait du bitcoin une monnaie légale en 2021.", "A former advertising executive and mayor of San Salvador, founder of Nuevas Ideas; he made bitcoin legal tender in 2021."),
             "facts": [(("En fonction depuis", "In office since"), ("1er juin 2019", "1 June 2019"))]},
        ],
        "src": [("Wikipédia, Nayib Bukele", "https://en.wikipedia.org/wiki/Nayib_Bukele")],
    },
    "parties": {
        "intro": ("Un parti dominant face aux deux anciens grands partis.", "One dominant party facing the two former main parties."),
        "list": [
            (("Nouvelles idées", "Nuevas Ideas"), "NI", ("Populiste", "Populist"), ("Parti du président, majoritaire depuis 2021.", "The president's party, with a majority since 2021.")),
            (("Alliance républicaine nationaliste", "Nationalist Republican Alliance"), "ARENA", ("Droite", "Right"), ("Au pouvoir de 1989 à 2009.", "In power from 1989 to 2009.")),
            (("Front Farabundo Martí de libération nationale", "Farabundo Martí National Liberation Front"), "FMLN", ("Gauche", "Left"), ("Ancienne guérilla, au pouvoir de 2009 à 2019.", "A former guerrilla group, in power from 2009 to 2019.")),
        ],
        "src": [("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Salvadoran_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin présidentiel.", "The last presidential vote."),
        "list": [
            {"k": ("Présidentielle, 4 février 2024", "Presidential, 4 February 2024"), "h": ("Bukele réélu", "Bukele re-elected"), "p": ("Résultats officiels.", "Official results."),
             "bars": [("Nayib Bukele", 84.7), ("Manuel Flores (FMLN)", 6.4), ("Joel Sánchez (ARENA)", 5.6)], "aria": ("Résultats de 2024, en %", "2024 results, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Salvadoran_presidential_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée législative', 'Legislative Assembly'), 'meta': ('Élue le 4 février 2024', 'Elected on 4 February 2024'), 'rows': 5, 'groups': [['Vamos', ('Vamos', 'Vamos'), 1, '#7b4ea3'], ['ARENA', ('ARENA', 'ARENA'), 2, '#1e5bc6'], ['PDC', ('Parti démocrate-chrétien', 'Christian Democratic Party'), 1, '#2e7d32'], ['PCN', ('Parti de concertation nationale', 'National Coalition Party'), 2, '#0d47a1'], ['NI', ('Nuevas Ideas', 'Nuevas Ideas'), 54, '#00b4c5']], 'note': ('Le PCN et le PDC votent généralement avec Nuevas Ideas.', 'The PCN and PDC usually vote with Nuevas Ideas.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Legislative_Assembly_of_El_Salvador')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Le taux d'homicides a fortement baissé ; des ONG dénoncent des arrestations arbitraires et des morts en détention.", "The murder rate has fallen sharply; NGOs denounce arbitrary arrests and deaths in custody.")),
            (("Les institutions", "Institutions"), ("La réforme de 2025 et la loi sur les agents étrangers de 2025 sont critiquées par l'opposition et des ONG.", "The 2025 reform and the 2025 foreign agents law are criticised by the opposition and NGOs.")),
            (("L'économie", "The economy"), ("Programme avec le FMI ; le bitcoin n'est plus obligatoire pour les commerces depuis 2025.", "An IMF programme; businesses have not been required to accept bitcoin since 2025.")),
            (("Les États-Unis", "The United States"), ("Le pays accueille dans sa prison CECOT des personnes expulsées par Washington.", "The country holds people deported by Washington in its CECOT prison.")),
        ],
        "src": [("Human Rights Watch", "https://www.hrw.org/americas/el-salvador"), ("WOLA", "https://www.wola.org/es/analysis/elecciones-el-salvador-bukele-2027/")],
    },
    "history": [
        ("1821", ("Indépendance vis-à-vis de l'Espagne.", "Independence from Spain.")),
        ("1980-1992", ("Guerre civile, plus de 75 000 morts.", "Civil war, more than 75,000 dead.")),
        ("1992", ("Accords de paix de Chapultepec.", "Chapultepec Peace Accords.")),
        ("2019", ("Élection de Nayib Bukele.", "Nayib Bukele elected.")),
        ("2022", ("Début du régime d'exception contre les gangs.", "State of exception against gangs begins.")),
        ("2025", ("Fin de la limite des mandats présidentiels.", "Presidential term limits abolished.")),
    ],
    "sources": [
        (("Tribunal suprême électoral", "Supreme Electoral Tribunal"), "https://www.tse.gob.sv/"),
        (("Assemblée législative", "Legislative Assembly"), "https://www.asamblea.gob.sv/"),
    ],
}

NI = {
    "name": ("Nicaragua", "Nicaragua"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique nicaraguayenne en clair : la coprésidence de Daniel Ortega et Rosario Murillo, le Front sandiniste, la répression de l'opposition, l'avenir des élections et les enjeux. Archè, une création Stoicism.",
             "Nicaraguan politics explained: Daniel Ortega and Rosario Murillo's co-presidency, the Sandinista Front, the crackdown on the opposition, the future of elections and the issues. Archè, a Stoicism creation."),
    "flag": ["#0067c6", "#ffffff", "#0067c6"],
    "lead": ("Le Nicaragua est dirigé par Daniel Ortega depuis 2007, et Rosario Murillo, son épouse, partage officiellement le pouvoir avec lui depuis la réforme constitutionnelle de 2025, qui a créé une coprésidence. Le Front sandiniste contrôle toutes les institutions. Depuis la répression des manifestations de 2018, des centaines d'opposants ont été emprisonnés, expulsés ou déchus de leur nationalité. Les élections prévues en 2026 ont été repoussées à 2027, et Daniel Ortega a déclaré en juillet 2026 qu'il n'y aurait « plus d'élections », sans préciser la portée de ses propos.",
             "Nicaragua has been led by Daniel Ortega since 2007, and his wife Rosario Murillo has officially shared power with him since the 2025 constitutional reform, which created a co-presidency. The Sandinista Front controls every institution. Since the crackdown on the 2018 protests, hundreds of opponents have been jailed, expelled or stripped of their citizenship. Elections planned for 2026 were pushed back to 2027, and Daniel Ortega said in July 2026 that there would be \"no more elections\", without spelling out what he meant."),
    "facts": [
        (("Régime", "System"), ("Pouvoir d'un parti dominant", "Dominant-party rule"), ("Constitution réformée en 2025", "Constitution amended in 2025")),
        (("Coprésident", "Co-President"), ("Daniel Ortega (FSLN)", "Daniel Ortega (FSLN)"), ("Président depuis 2007, coprésident depuis le 18 février 2025", "President since 2007, co-president since 18 February 2025")),
        (("Coprésidente", "Co-President"), ("Rosario Murillo (FSLN)", "Rosario Murillo (FSLN)"), ("Coprésidente depuis le 18 février 2025", "Co-president since 18 February 2025")),
        (("Parlement", "Parliament"), ("Assemblée nationale (91)", "National Assembly (91)"), ("FSLN : 75 sièges en 2021", "FSLN: 75 seats in 2021")),
        (("Prochaines élections", "Next elections"), ("Incertaines", "Uncertain"), ("Prévues en novembre 2027 après la réforme de 2025", "Scheduled for November 2027 after the 2025 reform")),
        (("Capitale", "Capital"), ("Managua", "Managua"), ("Environ 7 millions d'habitants", "About 7 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Novembre 2027", "November 2027"), "h": ("Élections générales, incertaines", "General election, uncertain"), "p": ("Date issue de la réforme de 2025, qui a porté le mandat à six ans ; leur tenue est mise en doute par les déclarations de juillet 2026.", "The date set by the 2025 reform, which extended the term to six years; whether they will be held is in doubt after the July 2026 statements.")}],
        "next_src": [("NPR, 21 juillet 2026", "https://npr.org/2026/07/21/nx-s1-5902228/nicaragua-ortega-no-elections")],
        "news": [
            {"d": ("26 décembre 2026", "26 December 2026"), "h": ("Daniel Ortega absent en public", "Daniel Ortega out of public view"), "p": ("Selon Infobae, il n'a plus été vu en public depuis le 9 novembre. Le pouvoir n'a rien confirmé sur son état de santé.", "According to Infobae, he has not been seen in public since 9 November. The authorities have confirmed nothing about his health.")},
            {"d": ("Juillet 2026", "July 2026"), "h": ("« Plus d'élections »", "\"No more elections\""), "p": ("Daniel Ortega déclare qu'il n'y aura plus d'élections ; Rosario Murillo assure ensuite qu'il y en aura, « fondées sur notre souveraineté ».", "Daniel Ortega says there will be no more elections; Rosario Murillo then says there will be, \"based on our sovereignty\"."), "hot": True},
            {"d": ("18 février 2025", "18 February 2025"), "h": ("Coprésidence", "Co-presidency"), "p": ("Entrée en vigueur de la réforme qui fait de Rosario Murillo coprésidente, avec un mandat porté à six ans.", "The reform making Rosario Murillo co-president, with a six-year term, comes into force.")},
        ],
        "src": [("Infobae, 26 décembre 2026", "https://www.infobae.com/nicaragua/2026/12/26/nicaragua-sin-ortega-en-publico-por-47-dias-y-los-movimientos-del-regimen-que-nadie-anticipo-en-2026/"), ("NPR", "https://npr.org/2026/07/21/nx-s1-5902228/nicaragua-ortega-no-elections"), ("La Prensa", "https://www.laprensani.com/2026/07/29/english/3749616-how-daniel-ortega-ended-elections-in-nicaragua-five-key-moments-that-led-to-dictatorship")],
    },
    "regime": {
        "intro": ("Une coprésidence qui coordonne tous les pouvoirs.", "A co-presidency that coordinates every branch."),
        "cards": [
            {"k": ("La coprésidence", "The co-presidency"), "h": ("Deux chefs de l'État", "Two heads of state"), "p": ("Depuis 2025, la Constitution confie à la présidence la coordination des pouvoirs législatif, judiciaire et électoral. Si un coprésident disparaît, l'autre reste en fonction.", "Since 2025, the constitution gives the presidency the coordination of the legislature, judiciary and electoral body. If one co-president dies, the other stays in office.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("91 députés, très majoritairement sandinistes.", "91 members, an overwhelming Sandinista majority.")},
            {"k": ("Le Conseil suprême électoral", "The Supreme Electoral Council"), "h": ("Organise les scrutins", "Runs elections"), "p": ("Il a retiré leur statut légal à la plupart des partis d'opposition.", "It has stripped most opposition parties of their legal status.")},
        ],
        "callout": ("Plus de 5 000 associations, universités et médias ont été fermés depuis 2018 selon les Nations unies.", "More than 5,000 associations, universities and media outlets have been closed since 2018, according to the United Nations."),
        "src": [("Rio Times", "https://www.riotimesonline.com/nicaragua-power-structure-explained-2026/"), ("Confidencial", "https://confidencial.digital/en/english/daniel-ortega-is-the-longest-serving-21st-century-dictator-in-the-americas-will-his-dynasty-continue/")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Coprésident", "Co-President"), "name": "Daniel Ortega", "photo": "Daniel Ortega",
             "text": ("Ancien commandant de la révolution sandiniste, président de 1985 à 1990 puis depuis 2007.", "A former commander of the Sandinista revolution, president from 1985 to 1990 and again since 2007."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("10 janvier 2007", "10 January 2007"))]},
            {"role": ("Coprésidente", "Co-President"), "name": "Rosario Murillo", "photo": "Rosario Murillo",
             "text": ("Épouse de Daniel Ortega, vice-présidente de 2017 à 2025, porte-parole du gouvernement.", "Daniel Ortega's wife, vice-president from 2017 to 2025 and government spokesperson."),
             "facts": [(("Coprésidente depuis", "Co-president since"), ("18 février 2025", "18 February 2025"))]},
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/nicaragua-politics-key-players-2026/")],
    },
    "parties": {
        "intro": ("Un parti au pouvoir ; l'opposition est en exil ou interdite.", "One ruling party; the opposition is in exile or banned."),
        "list": [
            (("Front sandiniste de libération nationale", "Sandinista National Liberation Front"), "FSLN", ("Gauche", "Left"), ("Au pouvoir depuis 2007.", "In power since 2007.")),
            (("Parti libéral constitutionnaliste", "Constitutionalist Liberal Party"), "PLC", ("Droite", "Right"), ("Opposition tolérée au Parlement.", "A tolerated opposition in parliament.")),
        ],
        "src": [("Wikipédia, élections de 2021", "https://en.wikipedia.org/wiki/2021_Nicaraguan_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin.", "The latest vote."),
        "list": [
            {"k": ("Présidentielle, 7 novembre 2021", "Presidential, 7 November 2021"), "h": ("Ortega réélu, principaux opposants emprisonnés", "Ortega re-elected, main opponents jailed"),
             "p": ("Sept candidats potentiels avaient été arrêtés avant le scrutin ; l'Union européenne et l'OEA n'ont pas reconnu le résultat.", "Seven would-be candidates were arrested before the vote; the European Union and the OAS did not recognise the result."),
             "bars": [("Daniel Ortega", 75.9), ("Walter Espinoza (PLC)", 14.3)], "aria": ("Résultats officiels de 2021, en %", "Official 2021 results, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2021_Nicaraguan_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée nationale', 'National Assembly'), 'meta': ('Élue le 7 novembre 2021', 'Elected on 7 November 2021'), 'rows': 5, 'groups': [['FSLN', ('Front sandiniste', 'Sandinista National Liberation Front'), 76, '#c8102e'], ['Autres', ('ALN, PLI, APRE', 'ALN, PLI, APRE'), 5, '#a7a9ac'], ['PLC', ('Parti libéral constitutionnaliste', 'Constitutionalist Liberal Party'), 9, '#e53935']], 'note': ("Élections sans les principaux candidats d'opposition, emprisonnés ou exclus avant le vote.", 'Elections without the main opposition candidates, who were jailed or excluded before the vote.'), 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/National_Assembly_(Nicaragua)')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les libertés", "Freedoms"), ("Opposants, journalistes et religieux emprisonnés ou expulsés ; plus de 300 personnes déchues de leur nationalité en 2023.", "Opponents, journalists and clergy jailed or expelled; more than 300 people stripped of citizenship in 2023.")),
            (("La succession", "Succession"), ("Daniel Ortega a 81 ans ; la coprésidence garantit la continuité avec Rosario Murillo.", "Daniel Ortega is 81; the co-presidency ensures continuity with Rosario Murillo.")),
            (("L'exil", "Exile"), ("Des centaines de milliers de Nicaraguayens ont quitté le pays depuis 2018.", "Hundreds of thousands of Nicaraguans have left since 2018.")),
            (("Les sanctions", "Sanctions"), ("Sanctions des États-Unis et de l'Union européenne contre des dirigeants.", "US and EU sanctions on leaders.")),
        ],
        "src": [("NPR", "https://npr.org/2026/07/21/nx-s1-5902228/nicaragua-ortega-no-elections"), ("Human Rights Watch", "https://www.hrw.org/americas/nicaragua")],
    },
    "history": [
        ("1937-1979", ("Dictature de la famille Somoza.", "Somoza family dictatorship.")),
        ("1979", ("Révolution sandiniste.", "Sandinista revolution.")),
        ("1990", ("Défaite électorale d'Ortega face à Violeta Chamorro.", "Ortega loses the election to Violeta Chamorro.")),
        ("2007", ("Retour de Daniel Ortega au pouvoir.", "Daniel Ortega returns to power.")),
        ("2018", ("Manifestations réprimées, plus de 300 morts.", "Protests crushed, more than 300 dead.")),
        ("2025", ("Coprésidence d'Ortega et Murillo.", "Ortega and Murillo co-presidency.")),
    ],
    "sources": [
        (("Confidencial", "Confidencial"), "https://confidencial.digital/"),
        (("Human Rights Watch, Nicaragua", "Human Rights Watch, Nicaragua"), "https://www.hrw.org/americas/nicaragua"),
    ],
}

CR = {
    "name": ("Costa Rica", "Costa Rica"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique costaricienne en clair : la présidente Laura Fernández, le parti Peuple souverain, l'Assemblée législative, la sécurité et les enjeux. Archè, une création Stoicism.",
             "Costa Rican politics explained: President Laura Fernández, the Sovereign People party, the Legislative Assembly, security and the issues. Archè, a Stoicism creation."),
    "flag": ["#002b7f", "#ffffff", "#ce1126"],
    "lead": ("Le Costa Rica, démocratie stable et sans armée depuis 1948, est une république présidentielle. Laura Fernández, du parti Peuple souverain, a été élue dès le premier tour en février 2026 et a pris ses fonctions le 8 mai 2026. Ancienne ministre de Rodrigo Chaves, elle poursuit sa politique et dispose d'une majorité absolue à l'Assemblée. La hausse de la criminalité liée au narcotrafic est au centre du débat.",
             "Costa Rica, a stable democracy with no army since 1948, is a presidential republic. Laura Fernández of the Sovereign People party was elected in the first round in February 2026 and took office on 8 May 2026. A former minister under Rodrigo Chaves, she is continuing his policies and has an absolute majority in the Assembly. Rising drug-related crime is at the centre of the debate."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1949", "1949 constitution")),
        (("Présidente", "President"), ("Laura Fernández (PPSO)", "Laura Fernández (PPSO)"), ("Depuis le 8 mai 2026", "Since 8 May 2026")),
        (("Parlement", "Parliament"), ("Assemblée législative (57)", "Legislative Assembly (57)"), ("Majorité absolue pour Peuple souverain", "Absolute majority for Sovereign People")),
        (("Prochaines élections", "Next elections"), ("Février 2030", "February 2030"), ("Générales", "General")),
        (("Capitale", "Capital"), ("San José", "San José"), ("Environ 5,2 millions d'habitants", "About 5.2 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Février 2030", "February 2030"), "h": ("Élections générales", "General election"), "p": ("Tous les quatre ans, le premier dimanche de février.", "Every four years, on the first Sunday of February.")}],
        "next_src": [("Tribunal suprême des élections", "https://www.tse.go.cr/")],
        "news": [
            {"d": ("Décembre 2026", "December 2026"), "h": ("Six mois de mandat", "Six months in office"), "p": ("Bilan marqué par des tensions avec la Cour suprême et des contrats passés sans appel d'offres, selon la presse costaricienne.", "A record marked by tensions with the Supreme Court and contracts awarded without tender, according to the Costa Rican press.")},
            {"d": ("8 mai 2026", "8 May 2026"), "h": ("Investiture de Laura Fernández", "Laura Fernández sworn in"), "p": ("Deuxième femme présidente du pays ; elle confie deux postes ministériels importants à son prédécesseur Rodrigo Chaves.", "The country's second woman president; she gives two key ministerial posts to her predecessor Rodrigo Chaves."), "hot": True},
        ],
        "src": [("Al Jazeera, 8 mai 2026", "https://www.aljazeera.com/news/2026/5/8/laura-fernandez-sworn-in-as-costa-ricas-new-president"), ("WTOP (AP)", "https://wtop.com/world/2026/05/laura-fernandez-sworn-in-as-costa-rica-president-keeping-outgoing-president-in-2-high-profile-posts/"), ("CRHoy", "https://crhoy.com/nacionales/seis-meses-de-laura-fernandez-choques-con-la-corte-giros-y-contratos-sin-concurso/")],
    },
    "regime": {
        "intro": ("Une démocratie ancienne, sans armée.", "A long-standing democracy, with no army."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour quatre ans ; il faut 40 % des voix pour l'emporter au premier tour. Pas de réélection immédiate.", "Elected for four years; 40 % of the vote is needed to win in the first round. No immediate re-election.")},
            {"k": ("L'Assemblée législative", "The Legislative Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("57 députés élus pour quatre ans, non rééligibles immédiatement.", "57 members elected for four years, who cannot be immediately re-elected.")},
            {"k": ("Le Tribunal suprême des élections", "The Supreme Electoral Tribunal"), "h": ("Quatrième pouvoir", "A fourth branch"), "p": ("Organe indépendant qui organise et juge les élections.", "An independent body that runs and rules on elections.")},
        ],
        "callout": ("L'armée a été abolie en 1948 ; la sécurité relève de la police.", "The army was abolished in 1948; security is handled by the police."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Costa_Rica_2020")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Présidente de la République", "President"), "name": "Laura Fernández", "photo": "Laura Fernández Delgado",
             "text": ("Politologue, ministre de la Planification puis de la Présidence sous Rodrigo Chaves.", "A political scientist, minister of planning and then of the presidency under Rodrigo Chaves."),
             "facts": [(("En fonction depuis", "In office since"), ("8 mai 2026", "8 May 2026"))]},
        ],
        "src": [("CIDOB, portrait", "https://www.cidob.org/ca/lider-politico/laura-fernandez-delgado")],
    },
    "parties": {
        "intro": ("Un paysage renouvelé depuis 2022.", "A landscape reshaped since 2022."),
        "list": [
            (("Peuple souverain", "Sovereign People's Party"), "PPSO", ("Droite populiste", "Populist right"), ("Parti de Laura Fernández et de Rodrigo Chaves.", "The party of Laura Fernández and Rodrigo Chaves.")),
            (("Parti libération nationale", "National Liberation Party"), "PLN", ("Centre", "Centre"), ("Parti historique, principale opposition.", "The historic party, the main opposition.")),
            (("Front large", "Broad Front"), "FA", ("Gauche", "Left"), ("Opposition de gauche.", "Left-wing opposition.")),
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Costa_Rican_general_election")],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée législative', 'Legislative Assembly'), 'meta': ('Élue le 1er février 2026', 'Elected on 1 February 2026'), 'rows': 5, 'groups': [['FA', ('Front large', 'Broad Front'), 7, '#f9a825'], ['PLN', ('Parti de libération nationale', 'National Liberation Party'), 17, '#2e7d32'], ['CAC', ('CAC', 'CAC'), 1, '#7b4ea3'], ['PUSC', ('Parti unité sociale-chrétienne', 'Social Christian Unity Party'), 1, '#1e5bc6'], ['PPSO', ('Parti Peuple souverain', "Sovereign People's Party"), 31, '#4a148c']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/Legislative_Assembly_of_Costa_Rica')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Les homicides ont atteint des niveaux record avec l'essor du narcotrafic.", "Murders have hit record levels with the rise of drug trafficking.")),
            (("Les contre-pouvoirs", "Checks and balances"), ("Tensions entre l'exécutif, la Cour suprême et le contrôleur général.", "Tensions between the executive, the Supreme Court and the comptroller general.")),
            (("L'environnement", "The environment"), ("Pays pionnier de la protection des forêts et des énergies renouvelables.", "A pioneer in forest protection and renewable energy.")),
        ],
        "src": [("Fondation Friedrich Naumann", "https://www.freiheit.org/es/central-america/costa-rica-100-dias-de-continuidad-y-desafios")],
    },
    "history": [
        ("1821", ("Indépendance vis-à-vis de l'Espagne.", "Independence from Spain.")),
        ("1948", ("Guerre civile courte, puis abolition de l'armée.", "A short civil war, followed by the abolition of the army.")),
        ("1987", ("Prix Nobel de la paix pour le président Óscar Arias.", "Nobel Peace Prize for President Óscar Arias.")),
        ("2022", ("Élection de Rodrigo Chaves.", "Rodrigo Chaves elected.")),
        ("2026", ("Laura Fernández présidente.", "Laura Fernández becomes president.")),
    ],
    "sources": [
        (("Tribunal suprême des élections", "Supreme Electoral Tribunal"), "https://www.tse.go.cr/"),
        (("Présidence de la République", "Presidency of the Republic"), "https://www.presidencia.go.cr/"),
    ],
}

PA = {
    "name": ("Panama", "Panama"),
    "date": D16,
    "region": CAM,
    "desc": ("La vie politique panaméenne en clair : le président José Raúl Mulino, l'Assemblée nationale, le canal, la mine de cuivre et les enjeux. Archè, une création Stoicism.",
             "Panamanian politics explained: President José Raúl Mulino, the National Assembly, the canal, the copper mine and the issues. Archè, a Stoicism creation."),
    "flag": ["#da121a", "#ffffff", "#072357"],
    "lead": ("Le Panama est une république présidentielle dont l'économie repose sur le canal interocéanique. José Raúl Mulino, élu en mai 2024 après l'exclusion de l'ancien président Ricardo Martinelli, gouverne depuis le 1er juillet 2024. Son mandat a été marqué par les pressions des États-Unis sur le canal, la sortie du pays des Nouvelles routes de la soie chinoises et le débat sur la réouverture de la mine de cuivre fermée en 2023.",
             "Panama is a presidential republic whose economy rests on the interoceanic canal. José Raúl Mulino, elected in May 2024 after former president Ricardo Martinelli was barred, has governed since 1 July 2024. His term has been marked by US pressure over the canal, the country's exit from China's Belt and Road Initiative and the debate over reopening the copper mine closed in 2023."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1972", "1972 constitution")),
        (("Président", "President"), ("José Raúl Mulino (Realizando Metas)", "José Raúl Mulino (Realizando Metas)"), ("Depuis le 1er juillet 2024", "Since 1 July 2024")),
        (("Parlement", "Parliament"), ("Assemblée nationale (71)", "National Assembly (71)"), ("Pas de majorité d'un seul parti", "No single-party majority")),
        (("Prochaines élections", "Next elections"), ("Mai 2029", "May 2029"), ("Générales", "General")),
        (("Capitale", "Capital"), ("Panama", "Panama City"), ("Environ 4,5 millions d'habitants", "About 4.5 million people")),
    ],
    "sections": S,
    "agenda": {
        "next": [{"d": ("Mai 2029", "May 2029"), "h": ("Élections générales", "General election"), "p": ("Présidence et Assemblée, tous les cinq ans.", "Presidency and Assembly, every five years.")}],
        "next_src": [("Tribunal électoral", "https://www.tribunal-electoral.gob.pa/")],
        "news": [
            {"d": ("Novembre 2026", "November 2026"), "h": ("Discussions sur la mine", "Talks on the mine"), "p": ("José Raúl Mulino propose de négocier avec Minera Panamá une éventuelle réouverture de Cobre Panamá.", "José Raúl Mulino proposes talks with Minera Panamá on a possible reopening of Cobre Panamá.")},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Budget 2027 et avenir de la mine", "2027 budget and the mine's future"), "p": ("Le budget 2027 et le sort de la mine Cobre Panamá restent les principaux dossiers devant l'Assemblée.", "The 2027 budget and the future of the Cobre Panamá mine remain the main issues before the Assembly.")},
            {"d": ("Février 2025", "February 2025"), "h": ("Sortie des Nouvelles routes de la soie", "Exit from the Belt and Road"), "p": ("Sous la pression de Washington, qui conteste l'influence chinoise sur le canal, le Panama quitte l'initiative chinoise.", "Under pressure from Washington, which objects to Chinese influence over the canal, Panama leaves the Chinese initiative.")},
        ],
        "src": [("Estrategia y Negocios", "https://www.revistaeyn.com/centroamericaymundo/mulino-negociara-con-minera-panama-opciones-para-una-reactivacion-IB32665159"), ("Rio Times, octobre 2026", "https://www.riotimesonline.com/panama-politics-key-players-2026/"), ("La Estrella de Panamá", "https://www.laestrella.com.pa/panama/nacional/transparencia-orden-fiscal-y-generacion-de-empleo-las-deudas-de-los-dos-anos-de-la-administracion-mulino-BE23729778")],
    },
    "regime": {
        "intro": ("Un président élu à un seul tour.", "A president elected in a single round."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour cinq ans à la majorité relative, sans réélection immédiate.", "Elected for five years by plurality, with no immediate re-election.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Une chambre", "Single chamber"), "p": ("71 députés élus pour cinq ans ; les indépendants forment un groupe important depuis 2024.", "71 members elected for five years; independents have formed a large group since 2024.")},
            {"k": ("Le canal", "The canal"), "h": ("Une autorité autonome", "An autonomous authority"), "p": ("Rétrocédé par les États-Unis en 1999, il est géré par l'Autorité du canal de Panama.", "Handed back by the United States in 1999, it is run by the Panama Canal Authority.")},
        ],
        "callout": ("Le Panama n'a plus d'armée depuis 1990 ; un traité garantit la neutralité du canal.", "Panama has had no army since 1990; a treaty guarantees the canal's neutrality."),
        "src": [("Constitute Project", "https://www.constituteproject.org/constitution/Panama_2004")],
    },
    "gov": {
        "intro": GOV_I,
        "people": [
            {"role": ("Président de la République", "President"), "name": "José Raúl Mulino", "photo": "José Raúl Mulino",
             "text": ("Avocat, ancien ministre de la Sécurité de Ricardo Martinelli, qui l'a remplacé comme candidat en 2024.", "A lawyer and former security minister under Ricardo Martinelli, who replaced him as candidate in 2024."),
             "facts": [(("En fonction depuis", "In office since"), ("1er juillet 2024", "1 July 2024"))]},
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/panama-politics-key-players-2026/")],
    },
    "parties": {
        "intro": ("Des partis traditionnels concurrencés par les indépendants.", "Traditional parties challenged by independents."),
        "list": [
            (("Realizando Metas", "Realizando Metas"), "RM", ("Droite", "Right"), ("Parti fondé par Ricardo Martinelli, celui du président.", "The party founded by Ricardo Martinelli, the president's party.")),
            (("Vamos", "Vamos"), "Vamos", ("Indépendants", "Independents"), ("Coalition de candidats indépendants, premier groupe à l'Assemblée en 2024.", "A coalition of independent candidates, the largest group in the Assembly in 2024.")),
            (("Parti révolutionnaire démocratique", "Democratic Revolutionary Party"), "PRD", ("Centre gauche", "Centre-left"), ("Au pouvoir de 2019 à 2024.", "In power from 2019 to 2024.")),
        ],
        "src": [("Wikipédia, élections de 2024", "https://en.wikipedia.org/wiki/2024_Panamanian_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin présidentiel.", "The last presidential vote."),
        "list": [
            {"k": ("Présidentielle, 5 mai 2024", "Presidential, 5 May 2024"), "h": ("Mulino élu", "Mulino elected"), "p": ("Résultats officiels, principaux candidats.", "Official results, main candidates."),
             "bars": [("José Raúl Mulino", 34.2), ("Ricardo Lombana", 24.6), ("Martín Torrijos", 16.0), ("Rómulo Roux", 11.4)], "aria": ("Résultats de 2024, en %", "2024 results, in %"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Panamanian_general_election")]},
        ],
    },
    "parl": {"chambers": [
        {'name': ('Assemblée nationale', 'National Assembly'), 'meta': ('Élue le 5 mai 2024', 'Elected on 5 May 2024'), 'rows': 5, 'groups': [['Vamos', ('Coalition Vamos (indépendants)', 'Vamos coalition (independents)'), 16, '#00a6a6'], ['Ind.', ('Autres indépendants', 'Other independents'), 5, '#a7a9ac'], ['MOCA', ('MOCA', 'MOCA'), 3, '#7cb342'], ['PRD', ('Parti révolutionnaire démocratique', 'Democratic Revolutionary Party'), 12, '#2e7d32'], ['PAN', ('Parti panameñiste', 'Panameñista Party'), 8, '#f9a825'], ['Autres', ('Autres partis', 'Other parties'), 2, '#8d6e63'], ['CD', ('Changement démocratique', 'Democratic Change'), 8, '#8e24aa'], ['Alianza', ('Alianza', 'Alianza'), 2, '#3949ab'], ['RM', ('Réaliser des objectifs', 'Realizing Goals'), 15, '#1e5bc6']], 'src': [('Wikipédia', 'https://en.wikipedia.org/wiki/National_Assembly_(Panama)')]},
    ]},
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le canal", "The canal"), ("Pressions américaines sur les ports gérés par des entreprises chinoises et sécheresses qui limitent le trafic.", "US pressure over ports run by Chinese companies, and droughts that limit traffic.")),
            (("La mine de cuivre", "The copper mine"), ("La mine Cobre Panamá est fermée depuis 2023 après des manifestations et une décision de la Cour suprême.", "The Cobre Panamá mine has been closed since 2023 after protests and a Supreme Court ruling.")),
            (("Les finances publiques", "Public finances"), ("Réforme contestée de la sécurité sociale en 2025.", "A contested social security reform in 2025.")),
            (("Les migrations", "Migration"), ("Le passage du Darién, longtemps emprunté par les migrants vers le nord, s'est presque tari.", "The Darién Gap, long used by migrants heading north, has almost dried up.")),
        ],
        "src": [("Rio Times", "https://www.riotimesonline.com/panama-politics-key-players-2026/")],
    },
    "history": [
        ("1903", ("Séparation de la Colombie avec l'appui des États-Unis.", "Separation from Colombia with US backing.")),
        ("1914", ("Ouverture du canal.", "The canal opens.")),
        ("1989", ("Intervention américaine contre Manuel Noriega.", "US invasion against Manuel Noriega.")),
        ("1999", ("Le canal passe sous contrôle panaméen.", "The canal comes under Panamanian control.")),
        ("2023", ("Manifestations contre le contrat minier.", "Protests against the mining contract.")),
        ("2024", ("José Raúl Mulino président.", "José Raúl Mulino becomes president.")),
    ],
    "sources": [
        (("Tribunal électoral", "Electoral Tribunal"), "https://www.tribunal-electoral.gob.pa/"),
        (("Présidence de la République", "Presidency of the Republic"), "https://www.presidencia.gob.pa/"),
    ],
}
