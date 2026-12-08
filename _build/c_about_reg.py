"""Archè · pages « about » des organisations régionales. Vérifié le 8 décembre 2026."""
from c_regorgs_common import D8

T_BIRTH = ("Sa naissance", "How it was born")
T_TREATY = ("Ce que disent les textes aujourd'hui", "What the texts say today")
T_REAL = ("Son rôle réel", "Its real role")
T_MOMENTS = ("Les moments qui l'ont façonnée", "The moments that shaped it")
T_DEBATE = ("Critiques et débats", "Criticism and debate")

ABOUT_REG = {}

# ------------------------------------------------------------------------------------------------
ABOUT_REG["african-union"] = {
    "date": D8,
    "lead": ("L'Union africaine est née en 2002 sur les cendres de l'Organisation de l'unité africaine, l'OUA, fondée en 1963 au temps des indépendances. Elle a changé de doctrine, passant de la non-ingérence au droit d'intervenir, mais ses ambitions restent limitées par ses moyens.",
             "The African Union was born in 2002 from the ashes of the Organisation of African Unity, the OAU, founded in 1963 in the era of independence. It changed doctrine, from non-interference to a right to intervene, but its ambitions remain limited by its means."),
    "facts": [
        (("OUA fondée", "OAU founded"), ("25 mai 1963", "25 May 1963"), ("Par 32 États à Addis-Abeba", "By 32 states in Addis Ababa")),
        (("UA lancée", "AU launched"), ("9 juillet 2002", "9 July 2002"), ("À Durban, en Afrique du Sud", "In Durban, South Africa")),
        (("Zone de libre-échange", "Free trade area"), ("ZLECAf", "AfCFTA"), ("Échanges lancés en janvier 2021", "Trading started in January 2021")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("En 1963, les États tout juste indépendants se divisent entre partisans d'une union politique immédiate, autour du Ghanéen Kwame Nkrumah, et défenseurs d'une coopération entre États souverains. Les seconds l'emportent : l'OUA protège les frontières héritées de la colonisation et interdit de s'ingérer dans les affaires intérieures. Elle soutient les luttes de libération et la fin de l'apartheid, mais reste silencieuse face aux dictatures et aux massacres.",
              "In 1963, newly independent states split between supporters of immediate political union, around Ghana's Kwame Nkrumah, and defenders of cooperation between sovereign states. The latter win: the OAU protects the borders inherited from colonisation and forbids interference in internal affairs. It supports liberation struggles and the end of apartheid, but stays silent on dictatorships and massacres."),
             ("Le génocide des Tutsi au Rwanda, en 1994, montre l'impuissance de ce modèle. À l'initiative notamment de la Libye de Kadhafi, de l'Afrique du Sud de Thabo Mbeki et du Nigeria, la déclaration de Syrte (1999) puis l'Acte constitutif de Lomé (2000) créent une nouvelle organisation, lancée à Durban en 2002.",
              "The 1994 genocide of the Tutsi in Rwanda shows the impotence of that model. At the initiative of, among others, Gaddafi's Libya, Thabo Mbeki's South Africa and Nigeria, the Sirte Declaration (1999) and then the Lomé Constitutive Act (2000) create a new organisation, launched in Durban in 2002."),
         ],
         "tl": [("1963", ("Création de l'OUA à Addis-Abeba.", "The OAU is founded in Addis Ababa.")),
                ("1984", ("Le Maroc quitte l'OUA après l'admission de la République sahraouie.", "Morocco leaves the OAU after the Sahrawi Republic is admitted.")),
                ("1999", ("Déclaration de Syrte.", "Sirte Declaration.")),
                ("2000", ("Acte constitutif adopté à Lomé.", "Constitutive Act adopted in Lomé.")),
                ("2002", ("Lancement de l'Union africaine à Durban.", "The African Union is launched in Durban."))],
         "src": [("Union africaine, histoire", "https://au.int/en/history/oau-and-au")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("L'Acte constitutif de 2000 fixe les principes et les organes de l'Union.", "The 2000 Constitutive Act sets the Union's principles and bodies."),
         "cards": [
             {"k": ("Article 4 (b)", "Article 4 (b)"), "h": ("Les frontières", "Borders"), "p": ("Respect des frontières existantes au moment de l'indépendance.", "Respect for borders existing at independence.")},
             {"k": ("Article 4 (h)", "Article 4 (h)"), "h": ("Le droit d'intervenir", "The right to intervene"), "p": ("En cas de crimes de guerre, de génocide ou de crimes contre l'humanité.", "In cases of war crimes, genocide or crimes against humanity.")},
             {"k": ("Article 4 (p)", "Article 4 (p)"), "h": ("Contre les coups d'État", "Against coups"), "p": ("Condamnation et rejet des changements anticonstitutionnels de gouvernement.", "Condemnation and rejection of unconstitutional changes of government.")},
             {"k": ("Article 30", "Article 30"), "h": ("La suspension", "Suspension"), "p": ("Un gouvernement arrivé au pouvoir de façon anticonstitutionnelle ne participe plus aux activités de l'Union.", "A government that took power unconstitutionally may not take part in the Union's activities.")},
         ],
         "src": [("Acte constitutif de l'UA", "https://au.int/en/constitutive-act")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("L'UA suspend presque systématiquement les pays où l'armée prend le pouvoir, du Mali au Gabon, mais ces suspensions ont peu d'effet sur des régimes qui s'installent dans la durée. Ses missions de paix, comme en Somalie depuis 2007, dépendent largement de financements européens et onusiens.",
              "The AU almost systematically suspends countries where the army seizes power, from Mali to Gabon, but these suspensions have little effect on regimes that dig in. Its peace missions, as in Somalia since 2007, rely heavily on European and UN funding."),
             ("Son principal chantier économique est la Zone de libre-échange continentale africaine, entrée en vigueur en 2019. Sa voix compte davantage dans le monde depuis son entrée au G20 en 2023.",
              "Its main economic project is the African Continental Free Trade Area, in force since 2019. Its voice carries further in the world since it joined the G20 in 2023."),
         ],
         "cards": [
             {"k": ("Ce qu'elle pèse", "What it weighs"), "h": ("La légitimité", "Legitimacy"), "p": ("Elle parle au nom de tout un continent.", "It speaks for a whole continent.")},
             {"k": ("Ce qu'elle ne peut pas", "What it cannot do"), "h": ("Imposer", "Enforce"), "p": ("Sans budget propre suffisant, elle ne peut pas contraindre ses membres.", "Without enough funds of its own, it cannot force its members.")},
         ],
         "src": [("ISS Africa", "https://issafrica.org/pscreport")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("2007", "2007"), "h": ("La Somalie", "Somalia"), "p": ("Déploiement de l'AMISOM, sa plus grande mission de paix.", "Deployment of AMISOM, its largest peace mission.")},
             {"k": ("2011", "2011"), "h": ("La Libye", "Libya"), "p": ("Sa médiation est écartée par l'intervention de l'OTAN.", "Its mediation is sidelined by NATO's intervention.")},
             {"k": ("2017", "2017"), "h": ("Le retour du Maroc", "Morocco returns"), "p": ("Rabat réintègre l'organisation continentale.", "Rabat rejoins the continental organisation.")},
             {"k": ("2023", "2023"), "h": ("Le G20", "The G20"), "p": ("L'UA devient membre permanent du G20.", "The AU becomes a permanent G20 member.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Le financement", "Funding"), ("Une taxe de 0,2 % sur les importations a été décidée en 2016 pour réduire la dépendance aux bailleurs étrangers, mais elle reste peu appliquée.", "A 0.2% levy on imports was decided in 2016 to cut reliance on foreign donors, but it is little applied.")),
             (("Les coups d'État", "Coups"), ("Faut-il suspendre les juntes ou dialoguer avec elles ? La vague sahélienne a divisé les membres.", "Should juntas be suspended or engaged? The Sahel wave has divided members.")),
             (("Le Sahara occidental", "Western Sahara"), ("La présence côte à côte du Maroc et de la République sahraouie reste une source de tension.", "Morocco and the Sahrawi Republic sitting side by side remains a source of tension.")),
         ]},
    ],
    "myths": [
        (("L'UA est l'Union européenne de l'Afrique.", "The AU is Africa's European Union."), ("Elle n'adopte pas de lois directement applicables et n'a pas de marché unique.", "It does not adopt directly applicable laws and has no single market.")),
        (("Elle ne réagit jamais aux coups d'État.", "It never reacts to coups."), ("Elle suspend presque toujours les pays concernés ; c'est l'effet de ces suspensions qui est limité.", "It almost always suspends the countries concerned; it is the effect of these suspensions that is limited.")),
    ],
    "sources": [
        (("Union africaine, site officiel", "African Union, official site"), "https://au.int/"),
        (("Acte constitutif de l'UA", "AU Constitutive Act"), "https://au.int/en/constitutive-act"),
        (("ISS Africa, rapports du CPS", "ISS Africa, PSC reports"), "https://issafrica.org/pscreport"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT_REG["asean"] = {
    "date": D8,
    "lead": ("Créée en pleine guerre du Vietnam par cinq pays anticommunistes, l'ASEAN est devenue le cadre de coopération de toute l'Asie du Sud-Est. Sa méthode, la « voie ASEAN », repose sur le consensus et la non-ingérence : c'est sa force et sa limite.",
             "Created during the Vietnam War by five anti-communist countries, ASEAN has become the cooperation framework for the whole of Southeast Asia. Its method, the “ASEAN way”, rests on consensus and non-interference: that is both its strength and its limit."),
    "facts": [
        (("Déclaration de Bangkok", "Bangkok Declaration"), ("8 août 1967", "8 August 1967"), ("Par cinq pays fondateurs", "By five founding countries")),
        (("Charte", "Charter"), ("En vigueur en 2008", "In force in 2008"), ("Elle donne une personnalité juridique", "It grants legal personality")),
        (("Membres", "Members"), ("11", "11"), ("Le Timor oriental depuis 2025", "Timor-Leste since 2025")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("En 1967, l'Indonésie sort de la « Confrontation » avec la Malaisie, et la guerre fait rage au Vietnam. L'Indonésie, la Malaisie, les Philippines, Singapour et la Thaïlande signent à Bangkok une courte déclaration : coopérer pour la croissance et la stabilité, et éviter que les grandes puissances ne se disputent la région.",
              "In 1967, Indonesia was emerging from its “Confrontation” with Malaysia, and war raged in Vietnam. Indonesia, Malaysia, the Philippines, Singapore and Thailand signed a short declaration in Bangkok: cooperate for growth and stability, and keep great powers from fighting over the region."),
             ("Après la guerre froide, l'ASEAN s'élargit à ses anciens adversaires : le Vietnam en 1995, le Laos et la Birmanie en 1997, le Cambodge en 1999. Le Timor oriental devient le onzième membre en 2025.",
              "After the Cold War, ASEAN expanded to its former adversaries: Vietnam in 1995, Laos and Myanmar in 1997, Cambodia in 1999. Timor-Leste became the eleventh member in 2025."),
         ],
         "tl": [("1967", ("Déclaration de Bangkok.", "Bangkok Declaration.")),
                ("1976", ("Premier sommet, à Bali ; traité d'amitié et de coopération.", "First summit, in Bali; Treaty of Amity and Cooperation.")),
                ("1984", ("Entrée de Brunei.", "Brunei joins.")),
                ("1995-1999", ("Entrée du Vietnam, du Laos, de la Birmanie et du Cambodge.", "Vietnam, Laos, Myanmar and Cambodia join.")),
                ("2025", ("Entrée du Timor oriental.", "Timor-Leste joins."))],
         "src": [("ASEAN, histoire", "https://asean.org/about-asean/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("La Charte de l'ASEAN, signée en 2007, codifie des principes anciens.", "The ASEAN Charter, signed in 2007, codifies long-standing principles."),
         "cards": [
             {"k": ("Article 2", "Article 2"), "h": ("La non-ingérence", "Non-interference"), "p": ("Pas d'intervention dans les affaires intérieures des membres.", "No interference in members' internal affairs.")},
             {"k": ("Article 20", "Article 20"), "h": ("Le consensus", "Consensus"), "p": ("Les décisions se prennent par consultation et consensus.", "Decisions are taken through consultation and consensus.")},
             {"k": ("Article 31", "Article 31"), "h": ("La présidence", "The chair"), "p": ("Elle tourne chaque année, par ordre alphabétique des noms anglais.", "It rotates every year, in the alphabetical order of English names.")},
         ],
         "src": [("Charte de l'ASEAN", "https://asean.org/asean-charter/")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("L'ASEAN est surtout un lieu de rencontre. Ses sommets réunissent chaque année les États-Unis, la Chine, le Japon, l'Inde ou la Russie, au sein du Sommet de l'Asie de l'Est. Sur le plan économique, elle a supprimé la plupart des droits de douane entre ses membres et porté le partenariat RCEP, en vigueur depuis 2022, le plus grand accord commercial du monde.",
              "ASEAN is above all a meeting place. Its summits bring together the United States, China, Japan, India and Russia every year, in the East Asia Summit. Economically, it has removed most tariffs between its members and led the RCEP partnership, in force since 2022, the world's largest trade agreement."),
             ("Sa règle du consensus la paralyse lorsqu'un membre s'y oppose, comme sur la mer de Chine méridionale ou la crise birmane.",
              "Its consensus rule paralyses it whenever one member objects, as on the South China Sea or the Myanmar crisis."),
         ],
         "src": [("ASEAN, RCEP", "https://rcepsec.org/")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1979", "1979"), "h": ("Le Cambodge", "Cambodia"), "p": ("L'ASEAN s'oppose à l'occupation vietnamienne du Cambodge.", "ASEAN opposes Vietnam's occupation of Cambodia.")},
             {"k": ("2012", "2012"), "h": ("Phnom Penh", "Phnom Penh"), "p": ("Pour la première fois, aucun communiqué commun, faute d'accord sur la mer de Chine.", "For the first time, no joint communiqué, for lack of agreement on the South China Sea.")},
             {"k": ("2021", "2021"), "h": ("Le coup d'État birman", "Myanmar's coup"), "p": ("Le « consensus en cinq points » n'est pas appliqué ; les chefs de la junte sont écartés des sommets.", "The “Five-Point Consensus” is not implemented; junta leaders are barred from summits.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("La Birmanie", "Myanmar"), ("Faut-il exclure la junte ou maintenir le dialogue ?", "Should the junta be excluded or dialogue maintained?")),
             (("La Chine", "China"), ("Certains membres dépendent économiquement de Pékin, d'autres s'opposent à ses revendications maritimes.", "Some members depend economically on Beijing, others oppose its maritime claims.")),
             (("La règle du consensus", "The consensus rule"), ("Garantie d'unité ou cause d'immobilisme ?", "Guarantee of unity or cause of paralysis?")),
         ]},
    ],
    "myths": [
        (("L'ASEAN est une union comme l'UE.", "ASEAN is a union like the EU."), ("Elle n'a ni monnaie commune, ni Parlement, ni Cour de justice dotée de vrais pouvoirs.", "It has no common currency, no parliament and no court with real powers.")),
        (("La Chine en fait partie.", "China is a member."), ("La Chine est un partenaire, comme le Japon ou la Corée du Sud, mais pas un membre.", "China is a partner, like Japan or South Korea, but not a member.")),
    ],
    "sources": [
        (("ASEAN, site officiel", "ASEAN, official site"), "https://asean.org/"),
        (("Charte de l'ASEAN", "ASEAN Charter"), "https://asean.org/asean-charter/"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT_REG["arab-league"] = {
    "date": D8,
    "lead": ("Fondée avant l'ONU, la Ligue arabe devait exprimer l'unité des peuples arabes. Elle est surtout devenue le reflet de leurs divisions, entre monarchies et républiques, alliés de Washington et de Moscou, rivaux du Golfe.",
             "Founded before the UN, the Arab League was meant to express the unity of Arab peoples. It has mostly mirrored their divisions, between monarchies and republics, allies of Washington and Moscow, and Gulf rivals."),
    "facts": [
        (("Protocole d'Alexandrie", "Alexandria Protocol"), ("7 octobre 1944", "7 October 1944"), ("Le texte préparatoire", "The preparatory text")),
        (("Pacte signé", "Pact signed"), ("22 mars 1945", "22 March 1945"), ("Au Caire", "In Cairo")),
        (("Secrétaires généraux", "Secretaries-General"), ("Neuf", "Nine"), ("Tous égyptiens sauf un, le Tunisien Chedli Klibi", "All Egyptian but one, Tunisia's Chedli Klibi")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("À la fin de la Seconde Guerre mondiale, le panarabisme gagne du terrain et le Royaume-Uni encourage une organisation régionale. Les États arabes indépendants se réunissent à Alexandrie en 1944 et choisissent une ligue d'États souverains plutôt qu'une fédération. Le Pacte est signé au Caire le 22 mars 1945.",
              "At the end of the Second World War, pan-Arabism was gaining ground and Britain encouraged a regional organisation. Independent Arab states met in Alexandria in 1944 and chose a league of sovereign states rather than a federation. The Pact was signed in Cairo on 22 March 1945."),
             ("La cause palestinienne en devient le ciment, de la guerre de 1948 au sommet de Khartoum en 1967. La paix séparée de l'Égypte avec Israël, en 1979, provoque sa suspension et le transfert du siège à Tunis pour dix ans.",
              "The Palestinian cause became its glue, from the 1948 war to the 1967 Khartoum summit. Egypt's separate peace with Israel in 1979 led to its suspension and the transfer of the headquarters to Tunis for ten years."),
         ],
         "tl": [("1944", ("Protocole d'Alexandrie.", "Alexandria Protocol.")),
                ("1945", ("Pacte de la Ligue.", "Pact of the League.")),
                ("1950", ("Traité de défense commune.", "Joint Defence Treaty.")),
                ("1979", ("Suspension de l'Égypte, siège à Tunis.", "Egypt suspended, headquarters in Tunis.")),
                ("1990", ("Retour au Caire.", "Return to Cairo."))],
         "src": [("Pacte de la Ligue (Avalon)", "https://avalon.law.yale.edu/20th_century/arableag.asp")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("Le Pacte de 1945, court, protège avant tout la souveraineté des membres.", "The short 1945 Pact above all protects members' sovereignty."),
         "cards": [
             {"k": ("Article 5", "Article 5"), "h": ("Pas de recours à la force", "No use of force"), "p": ("Les différends entre membres doivent se régler pacifiquement.", "Disputes between members must be settled peacefully.")},
             {"k": ("Article 7", "Article 7"), "h": ("La règle clé", "The key rule"), "p": ("Les décisions unanimes lient tous les membres ; celles prises à la majorité, seulement ceux qui les acceptent.", "Unanimous decisions bind all members; majority ones only those who accept them.")},
             {"k": ("Article 8", "Article 8"), "h": ("La non-ingérence", "Non-interference"), "p": ("Chaque membre respecte le régime politique des autres.", "Each member respects the others' political system.")},
         ],
         "src": [("Pacte de la Ligue (Avalon)", "https://avalon.law.yale.edu/20th_century/arableag.asp")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("La Ligue n'a pas d'armée et ses décisions s'appliquent rarement. Elle compte surtout comme source de légitimité : son soutien à une zone d'exclusion aérienne en Libye, en 2011, a ouvert la voie à la résolution du Conseil de sécurité.",
              "The League has no army and its decisions are rarely implemented. It matters mostly as a source of legitimacy: its support for a no-fly zone over Libya in 2011 paved the way for the Security Council resolution."),
             ("Les grandes initiatives viennent souvent d'un membre puissant qui obtient l'aval de la Ligue, comme le plan égyptien pour la reconstruction de Gaza, adopté en mars 2025.",
              "Major initiatives often come from a powerful member that wins the League's endorsement, like Egypt's plan for Gaza's reconstruction, adopted in March 2025."),
         ],
         "src": [("Wikipédia, Ligue arabe", "https://en.wikipedia.org/wiki/Arab_League")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1967", "1967"), "h": ("Khartoum", "Khartoum"), "p": ("Après la guerre des Six Jours : ni paix, ni reconnaissance, ni négociation avec Israël.", "After the Six-Day War: no peace, no recognition, no negotiation with Israel.")},
             {"k": ("1990", "1990"), "h": ("Le Koweït", "Kuwait"), "p": ("La Ligue se divise sur l'appel aux troupes étrangères contre l'Irak.", "The League splits over calling in foreign troops against Iraq.")},
             {"k": ("2002", "2002"), "h": ("Beyrouth", "Beirut"), "p": ("Initiative de paix arabe : reconnaissance d'Israël contre un État palestinien.", "Arab Peace Initiative: recognition of Israel in exchange for a Palestinian state.")},
             {"k": ("2011-2023", "2011-2023"), "h": ("La Syrie", "Syria"), "p": ("Suspendue pour la répression, puis réintégrée.", "Suspended over the crackdown, then readmitted.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Une Ligue égyptienne ?", "An Egyptian League?"), ("Le siège et presque tous les secrétaires généraux sont égyptiens ; certains membres le contestent.", "The headquarters and almost all Secretaries-General are Egyptian; some members object.")),
             (("La normalisation avec Israël", "Normalisation with Israel"), ("Les accords d'Abraham de 2020 ont rompu avec l'Initiative de paix arabe.", "The 2020 Abraham Accords broke with the Arab Peace Initiative.")),
             (("La force arabe commune", "A joint Arab force"), ("Décidée en principe en 2015, elle n'a jamais vu le jour.", "Agreed in principle in 2015, it never materialised.")),
         ]},
    ],
    "myths": [
        (("Toutes ses décisions s'imposent aux membres.", "All its decisions bind members."), ("Seules les décisions unanimes lient tout le monde.", "Only unanimous decisions bind everyone.")),
        (("Tous les membres sont arabophones.", "All members are Arabic-speaking."), ("La Somalie, Djibouti ou les Comores ont l'arabe parmi d'autres langues officielles.", "Somalia, Djibouti and the Comoros have Arabic among other official languages.")),
    ],
    "sources": [
        (("Pacte de la Ligue (Avalon)", "Pact of the League (Avalon)"), "https://avalon.law.yale.edu/20th_century/arableag.asp"),
        (("Wikipédia : Ligue arabe", "Wikipedia: Arab League"), "https://en.wikipedia.org/wiki/Arab_League"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT_REG["mercosur"] = {
    "date": D8,
    "lead": ("Le Mercosur est né de la réconciliation entre l'Argentine et le Brésil, longtemps rivaux, après le retour de la démocratie dans les années 1980. Devenu une union douanière, il oscille depuis entre protection commerciale et ouverture au monde.",
             "Mercosur was born of the reconciliation between Argentina and Brazil, long rivals, after democracy returned in the 1980s. Having become a customs union, it has since swung between trade protection and openness to the world."),
    "facts": [
        (("Traité d'Asunción", "Treaty of Asunción"), ("26 mars 1991", "26 March 1991"), ("Par quatre pays", "By four countries")),
        (("Protocole d'Ouro Preto", "Ouro Preto Protocol"), ("Décembre 1994", "December 1994"), ("Union douanière et personnalité juridique", "Customs union and legal personality")),
        (("Négociation avec l'UE", "Negotiation with the EU"), ("26 ans", "26 years"), ("De 1999 à la signature en 2026", "From 1999 to signature in 2026")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("En 1985, les présidents Raúl Alfonsín et José Sarney, tout juste élus après les dictatures, signent la déclaration d'Iguaçu et tournent la page de la rivalité nucléaire et militaire. En 1991, l'Uruguay et le Paraguay les rejoignent pour fonder un marché commun.",
              "In 1985, Presidents Raúl Alfonsín and José Sarney, newly elected after the dictatorships, signed the Iguaçu Declaration and turned the page on nuclear and military rivalry. In 1991, Uruguay and Paraguay joined them to found a common market."),
             ("Le protocole d'Ouro Preto crée en 1995 un tarif extérieur commun. La crise argentine de 2001 et les dévaluations freinent ensuite l'intégration, qui ne devient jamais un véritable marché commun.",
              "The Ouro Preto Protocol created a common external tariff in 1995. Argentina's 2001 crisis and devaluations then slowed integration, which never became a true common market."),
         ],
         "tl": [("1985", ("Déclaration d'Iguaçu.", "Iguaçu Declaration.")),
                ("1991", ("Traité d'Asunción.", "Treaty of Asunción.")),
                ("1995", ("Tarif extérieur commun.", "Common external tariff.")),
                ("1998", ("Protocole d'Ushuaïa : clause démocratique.", "Ushuaia Protocol: democratic clause."))],
         "src": [("Mercosur, histoire", "https://www.mercosur.int/quienes-somos/en-pocas-palabras/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("Plusieurs protocoles complètent le traité d'Asunción.", "Several protocols supplement the Treaty of Asunción."),
         "cards": [
             {"k": ("Asunción, 1991", "Asunción, 1991"), "h": ("Le marché commun", "The common market"), "p": ("Libre circulation des biens et politique commerciale commune.", "Free movement of goods and a common trade policy.")},
             {"k": ("Ushuaïa, 1998", "Ushuaia, 1998"), "h": ("La démocratie", "Democracy"), "p": ("Un pays qui rompt l'ordre démocratique peut être suspendu.", "A country that breaks democratic order can be suspended.")},
             {"k": ("Olivos, 2002", "Olivos, 2002"), "h": ("Les litiges", "Disputes"), "p": ("Un tribunal permanent de révision, à Asunción.", "A permanent review tribunal, in Asunción.")},
         ],
         "src": [("Mercosur, textes", "https://www.mercosur.int/documentos-y-normativa/")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("Le commerce entre membres a fortement augmenté dans les années 1990, puis stagné. Les exceptions au tarif commun sont nombreuses et les différends commerciaux fréquents entre l'Argentine et le Brésil.",
              "Trade between members rose sharply in the 1990s, then stagnated. Exceptions to the common tariff are many and trade disputes between Argentina and Brazil frequent."),
             ("Sa principale force est de négocier en bloc : l'accord avec l'Union européenne, appliqué à titre provisoire depuis 2026, crée l'une des plus grandes zones de libre-échange du monde.",
              "Its main strength is negotiating as a bloc: the agreement with the European Union, provisionally applied since 2026, creates one of the world's largest free trade areas."),
         ],
         "src": [("Commission européenne, UE-Mercosur", "https://trade.ec.europa.eu/access-to-markets/en/content/eu-mercosur-partnership-agreement-and-interim-trade-agreement")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("2012", "2012"), "h": ("Paraguay et Venezuela", "Paraguay and Venezuela"), "p": ("Le Paraguay est suspendu après la destitution de Fernando Lugo ; le Venezuela entre.", "Paraguay is suspended after Fernando Lugo's impeachment; Venezuela joins.")},
             {"k": ("2016-2017", "2016-2017"), "h": ("Le Venezuela suspendu", "Venezuela suspended"), "p": ("Pour manquements, puis au titre de la clause démocratique.", "For non-compliance, then under the democratic clause.")},
             {"k": ("2024", "2024"), "h": ("La Bolivie", "Bolivia"), "p": ("Elle devient le cinquième membre actif.", "It becomes the fifth active member.")},
             {"k": ("2026", "2026"), "h": ("L'accord avec l'UE", "The EU deal"), "p": ("Signé en janvier, appliqué à titre provisoire en mai.", "Signed in January, provisionally applied in May.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Ouvrir ou protéger ?", "Open up or protect?"), ("L'Argentine et l'Uruguay veulent négocier seuls ; le Brésil défend la discipline du bloc.", "Argentina and Uruguay want to negotiate alone; Brazil defends bloc discipline.")),
             (("L'accord avec l'UE", "The EU deal"), ("En Europe, les agriculteurs et des défenseurs de l'environnement s'y opposent.", "In Europe, farmers and environmental advocates oppose it.")),
         ]},
    ],
    "myths": [
        (("Le Mercosur est un marché unique.", "Mercosur is a single market."), ("C'est une union douanière incomplète, sans libre circulation des services ni des capitaux.", "It is an incomplete customs union, without free movement of services or capital.")),
        (("Le Venezuela en est exclu.", "Venezuela has been expelled."), ("Il est suspendu, pas exclu.", "It is suspended, not expelled.")),
    ],
    "sources": [
        (("Mercosur, site officiel", "Mercosur, official site"), "https://www.mercosur.int/"),
        (("Commission européenne, accord UE-Mercosur", "European Commission, EU-Mercosur agreement"), "https://trade.ec.europa.eu/access-to-markets/en/content/eu-mercosur-partnership-agreement-and-interim-trade-agreement"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT_REG["ecowas"] = {
    "date": D8,
    "lead": ("Conçue en 1975 comme un projet économique, la Cédéao est devenue aussi une organisation de sécurité et de défense de la démocratie. La vague de coups d'État au Sahel a mis ce modèle à l'épreuve et provoqué le départ de trois membres.",
             "Conceived in 1975 as an economic project, ECOWAS also became an organisation for security and the defence of democracy. The wave of coups in the Sahel tested this model and led three members to leave."),
    "facts": [
        (("Traité de Lagos", "Treaty of Lagos"), ("28 mai 1975", "28 May 1975"), ("Par 15 États", "By 15 states")),
        (("Libre circulation", "Free movement"), ("Depuis 1979", "Since 1979"), ("Séjour sans visa de 90 jours", "90-day visa-free stay")),
        (("Départs", "Departures"), ("Quatre pays", "Four countries"), ("La Mauritanie en 2000, puis le Mali, le Burkina Faso et le Niger en 2025", "Mauritania in 2000, then Mali, Burkina Faso and Niger in 2025")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("Au lendemain de la guerre du Biafra, le Nigeria du général Yakubu Gowon et le Togo du général Gnassingbé Eyadéma veulent rapprocher pays anglophones et francophones. Quinze États signent le traité de Lagos en 1975 ; le Cap-Vert les rejoint en 1977.",
              "After the Biafran war, General Yakubu Gowon's Nigeria and General Gnassingbé Eyadéma's Togo wanted to bring English- and French-speaking countries together. Fifteen states signed the Treaty of Lagos in 1975; Cape Verde joined in 1977."),
             ("Dans les années 1990, les guerres du Liberia et de la Sierra Leone la transforment : sa force, l'Ecomog, intervient. Le traité révisé de 1993 ajoute la paix et la sécurité à ses missions.",
              "In the 1990s, the wars in Liberia and Sierra Leone transformed it: its force, Ecomog, intervened. The revised treaty of 1993 added peace and security to its missions."),
         ],
         "tl": [("1975", ("Traité de Lagos.", "Treaty of Lagos.")),
                ("1979", ("Libre circulation des personnes.", "Free movement of persons.")),
                ("1990", ("Ecomog au Liberia.", "Ecomog in Liberia.")),
                ("1993", ("Traité révisé de Cotonou.", "Revised Treaty of Cotonou.")),
                ("2001", ("Protocole sur la démocratie.", "Protocol on democracy."))],
         "src": [("Cédéao, histoire", "https://www.ecowas.int/about-ecowas/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("Le traité révisé et ses protocoles fixent ses règles.", "The revised treaty and its protocols set its rules."),
         "cards": [
             {"k": ("Protocole de 1999", "1999 Protocol"), "h": ("Sécurité", "Security"), "p": ("Mécanisme de prévention et de gestion des conflits.", "Mechanism for conflict prevention and management.")},
             {"k": ("Protocole de 2001", "2001 Protocol"), "h": ("Démocratie", "Democracy"), "p": ("Tolérance zéro pour les prises de pouvoir anticonstitutionnelles.", "Zero tolerance for unconstitutional seizures of power.")},
             {"k": ("Cour de justice", "Court of Justice"), "h": ("Accès direct", "Direct access"), "p": ("Depuis 2005, les particuliers peuvent la saisir pour violation des droits de l'homme.", "Since 2005, individuals can bring human rights cases.")},
         ],
         "src": [("Cédéao, protocoles", "https://www.ecowas.int/")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("Son acquis le plus concret est la libre circulation : un Ouest-Africain peut voyager sans visa dans les pays membres. Le commerce intérieur reste pourtant faible, et la monnaie unique Eco sans cesse reportée.",
              "Its most concrete achievement is free movement: a West African can travel visa-free in member countries. Internal trade remains low, though, and the Eco single currency keeps being postponed."),
             ("Sur la démocratie, elle a réussi en Gambie en 2017 mais échoué au Sahel : ses sanctions contre le Mali et le Niger ont renforcé les juntes, qui ont fini par partir.",
              "On democracy, it succeeded in the Gambia in 2017 but failed in the Sahel: its sanctions against Mali and Niger strengthened the juntas, which eventually left."),
         ],
         "src": [("ISS Africa", "https://issafrica.org/pscreport")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("1990-1998", "1990-1998"), "h": ("Liberia et Sierra Leone", "Liberia and Sierra Leone"), "p": ("Interventions de l'Ecomog, dominée par le Nigeria.", "Ecomog interventions, dominated by Nigeria.")},
             {"k": ("2017", "2017"), "h": ("La Gambie", "The Gambia"), "p": ("Yahya Jammeh, battu, doit quitter le pouvoir face à la menace d'intervention.", "Defeated, Yahya Jammeh has to leave power under threat of intervention.")},
             {"k": ("2023", "2023"), "h": ("Le Niger", "Niger"), "p": ("Menace d'intervention après le coup d'État, jamais mise à exécution.", "Threat of intervention after the coup, never carried out.")},
             {"k": ("2025", "2025"), "h": ("Le départ de l'AES", "The AES departure"), "p": ("Le Mali, le Burkina Faso et le Niger quittent la Communauté.", "Mali, Burkina Faso and Niger leave the Community.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Les troisièmes mandats", "Third terms"), ("La Cédéao condamne les coups militaires, mais pas les présidents qui contournent la limite des mandats.", "ECOWAS condemns military coups, but not presidents who get round term limits.")),
             (("Un club de chefs d'État ?", "A heads-of-state club?"), ("Ses critiques lui reprochent de protéger les dirigeants plus que les citoyens.", "Critics say it protects leaders more than citizens.")),
             (("Le poids du Nigeria", "Nigeria's weight"), ("Plus de la moitié de la population et de l'économie de la Communauté.", "More than half of the Community's population and economy.")),
         ]},
    ],
    "myths": [
        (("La Cédéao et l'UEMOA, c'est pareil.", "ECOWAS and WAEMU are the same."), ("L'UEMOA réunit les huit pays du franc CFA ; la Cédéao est plus large.", "WAEMU brings together the eight CFA franc countries; ECOWAS is wider.")),
        (("Elle est contrôlée par la France.", "It is controlled by France."), ("La majorité de sa population et de son budget vient de pays anglophones, à commencer par le Nigeria.", "Most of its population and budget comes from English-speaking countries, starting with Nigeria.")),
    ],
    "sources": [
        (("Cédéao, site officiel", "ECOWAS, official site"), "https://www.ecowas.int/"),
        (("ISS Africa", "ISS Africa"), "https://issafrica.org/"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT_REG["aes"] = {
    "date": D8,
    "lead": ("L'Alliance des États du Sahel est née d'une menace : celle d'une intervention de la Cédéao au Niger après le coup d'État de juillet 2023. Les trois juntes sahéliennes en ont fait une confédération qui rompt avec leurs anciens partenaires.",
             "The Alliance of Sahel States was born of a threat: that of an ECOWAS intervention in Niger after the July 2023 coup. The three Sahel juntas turned it into a confederation that breaks with their former partners."),
    "facts": [
        (("Charte du Liptako-Gourma", "Liptako-Gourma Charter"), ("16 septembre 2023", "16 September 2023"), ("Pacte de défense mutuelle", "Mutual defence pact")),
        (("Confédération", "Confederation"), ("6 juillet 2024", "6 July 2024"), ("Traité de Niamey", "Treaty of Niamey")),
        (("Sortie de la Cédéao", "Exit from ECOWAS"), ("29 janvier 2025", "29 January 2025"), ("Un an après l'annonce", "One year after the announcement")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("Le 26 juillet 2023, l'armée renverse le président nigérien Mohamed Bazoum. La Cédéao impose de lourdes sanctions et menace d'intervenir ; le Mali et le Burkina Faso, eux aussi dirigés par des militaires, déclarent qu'une attaque contre le Niger serait une attaque contre eux. Le 16 septembre, ils signent la charte du Liptako-Gourma.",
              "On 26 July 2023, the army overthrew Niger's President Mohamed Bazoum. ECOWAS imposed heavy sanctions and threatened to intervene; Mali and Burkina Faso, also ruled by soldiers, declared that an attack on Niger would be an attack on them. On 16 September, they signed the Liptako-Gourma Charter."),
             ("En janvier 2024, les trois pays annoncent leur départ de la Cédéao. Le 6 juillet 2024, à Niamey, ils fondent une confédération dirigée par un Collège des chefs d'État.",
              "In January 2024, the three countries announced their departure from ECOWAS. On 6 July 2024, in Niamey, they founded a confederation led by a College of Heads of State."),
         ],
         "tl": [("2023", ("Coup au Niger ; charte du Liptako-Gourma.", "Coup in Niger; Liptako-Gourma Charter.")),
                ("2024", ("Annonce du retrait de la Cédéao ; traité de Niamey.", "Withdrawal from ECOWAS announced; Treaty of Niamey.")),
                ("2025", ("Sortie effective de la Cédéao ; force unifiée lancée en décembre.", "Formal exit from ECOWAS; unified force launched in December."))],
         "src": [("Le360, juillet 2024", "https://afrique.le360.ma/politique/le-burkina-faso-le-mali-et-le-niger-sunissent-en-confederation-et-actent-le-divorce-avec-la-cedeao_FSZDHK5HFJAFFN6SB67L2AJNZM/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("Deux textes fondent l'Alliance.", "Two texts found the Alliance."),
         "cards": [
             {"k": ("Charte, article 6", "Charter, Article 6"), "h": ("Défense mutuelle", "Mutual defence"), "p": ("Toute atteinte à la souveraineté d'un membre est une agression contre tous.", "Any attack on one member's sovereignty is aggression against all.")},
             {"k": ("Traité de 2024", "2024 Treaty"), "h": ("La confédération", "The confederation"), "p": ("Coordination de la diplomatie, de la défense et de projets communs, sous l'autorité des chefs d'État.", "Coordination of diplomacy, defence and joint projects, under the heads of state.")},
         ],
         "src": [("Alwihda Info", "https://www.alwihdainfo.com/Le-Mali-le-Burkina-et-le-Niger-approuvent-le-Traite-portant-creation-de-la-Confederation-AES_a133669.html")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("L'AES coordonne surtout la diplomatie des trois juntes : départ des troupes françaises, rapprochement avec la Russie, retrait de l'Organisation internationale de la Francophonie en 2025. Elle a lancé un passeport commun, une taxe sur les importations et une banque d'investissement.",
              "The AES mainly coordinates the three juntas' diplomacy: departure of French troops, closer ties with Russia, withdrawal from the International Organisation of La Francophonie in 2025. It has launched a common passport, an import levy and an investment bank."),
             ("Sur le terrain, la force unifiée n'a pas encore inversé le rapport de force face aux groupes djihadistes, qui ont imposé un blocus du carburant au Mali en 2025.",
              "On the ground, the unified force has not yet turned the tide against jihadist groups, which imposed a fuel blockade on Mali in 2025."),
         ],
         "src": [("ISS, 2026", "https://issafrica.org/iss-today/will-the-aes-unified-force-succeed-where-the-g5-sahel-failed")]},
        {"id": "moments", "t": T_MOMENTS,
         "cards": [
             {"k": ("2023", "2023"), "h": ("La menace d'intervention", "The threat of intervention"), "p": ("La Cédéao recule ; les trois pays font bloc.", "ECOWAS backs down; the three countries close ranks.")},
             {"k": ("2025", "2025"), "h": ("Le divorce", "The divorce"), "p": ("Sortie effective de la Cédéao et passeport AES.", "Formal exit from ECOWAS and the AES passport.")},
             {"k": ("Décembre 2025", "December 2025"), "h": ("Bamako", "Bamako"), "p": ("Ibrahim Traoré prend la présidence ; lancement de la force unifiée.", "Ibrahim Traoré takes the presidency; the unified force is launched.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Souveraineté ou isolement ?", "Sovereignty or isolation?"), ("Ses partisans y voient une émancipation ; ses critiques, un repli de régimes sans élections.", "Supporters see emancipation; critics, the retreat of regimes without elections.")),
             (("Sécurité", "Security"), ("Les attaques djihadistes et les violences contre les civils ont augmenté depuis les coups d'État.", "Jihadist attacks and violence against civilians have increased since the coups.")),
         ]},
    ],
    "myths": [
        (("L'AES a sa propre monnaie.", "The AES has its own currency."), ("Les trois pays utilisent toujours le franc CFA ouest-africain.", "The three countries still use the West African CFA franc.")),
        (("Leurs citoyens ne peuvent plus voyager en Afrique de l'Ouest.", "Their citizens can no longer travel in West Africa."), ("La Cédéao a maintenu provisoirement la libre circulation pour eux.", "ECOWAS has provisionally maintained free movement for them.")),
    ],
    "sources": [
        (("ISS Africa", "ISS Africa"), "https://issafrica.org/iss-today/will-the-aes-unified-force-succeed-where-the-g5-sahel-failed"),
        (("Al Jazeera, décembre 2025", "Al Jazeera, December 2025"), "https://www.aljazeera.com/features/2025/12/31/a-marriage-of-three-will-mali-niger-burkina-faso-bloc-reshape-the-sahel"),
        (("APA News", "APA News"), "https://fr.apanews.net/diplomacy/a-bamako-les-chefs-detat-de-laes-resserrent-les-rangs/"),
    ],
}
