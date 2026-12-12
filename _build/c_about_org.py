"""Archè · pages « about » de la CPI et de l'OTAN. Vérifié le 12 décembre 2026.

Mêmes rubriques que c_about.py ; les faits de 2025-2026 reprennent ceux des fiches c_icc.py et c_nato.py.
"""

D12 = ("12 décembre 2026", "12 December 2026")

T_BIRTH = ("Sa naissance", "How it was born")
T_TREATY = ("Ce que disent les textes aujourd'hui", "What the texts say today")
T_REAL = ("Son rôle réel", "Its real role")
T_MOMENTS_F = ("Les moments qui l'ont façonnée", "The moments that shaped it")
T_DEBATE = ("Critiques et débats", "Criticism and debate")

ABOUT_ORG = {}

# ------------------------------------------------------------------------------------------------
ABOUT_ORG["icc"] = {
    "date": D12,
    "lead": ("Imaginée dès 1945 à Nuremberg, bloquée par la guerre froide, la Cour pénale internationale n'est née qu'en 2002. Elle juge des personnes, jamais des États, mais n'a ni police ni prison : sa force dépend entièrement de la coopération des pays.",
             "Imagined as early as 1945 at Nuremberg, blocked by the Cold War, the International Criminal Court was only born in 2002. It tries individuals, never states, but has neither police nor prisons: its strength depends entirely on countries' cooperation."),
    "facts": [
        (("Statut de Rome adopté", "Rome Statute adopted"), ("17 juillet 1998", "17 July 1998"), ("120 voix pour, 7 contre, 21 abstentions", "120 votes in favour, 7 against, 21 abstentions")),
        (("Entrée en vigueur", "Entry into force"), ("1er juillet 2002", "1 July 2002"), ("Après la 60e ratification", "After the 60th ratification")),
        (("Condamnations pour crimes principaux", "Convictions for core crimes"), ("Une dizaine en plus de vingt ans", "About ten in over twenty years"), ("Toutes visant des Africains jusqu'ici", "All of Africans so far")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("Après la Seconde Guerre mondiale, les tribunaux de Nuremberg et de Tokyo jugent pour la première fois des dirigeants pour crimes contre la paix, crimes de guerre et crimes contre l'humanité. La convention sur le génocide de 1948 prévoit déjà une « cour criminelle internationale ». Mais la guerre froide gèle le projet pendant quarante ans : ni Washington ni Moscou ne veulent d'un juge au-dessus des États.",
              "After the Second World War, the Nuremberg and Tokyo tribunals try leaders for the first time for crimes against peace, war crimes and crimes against humanity. The 1948 Genocide Convention already foresees an \"international penal tribunal\". But the Cold War freezes the project for forty years: neither Washington nor Moscow wants a judge above states."),
             ("En 1989, Trinité-et-Tobago relance l'idée à l'ONU pour lutter contre le trafic de drogue. Les massacres en ex-Yougoslavie et le génocide des Tutsi au Rwanda poussent ensuite le Conseil de sécurité à créer deux tribunaux spéciaux, en 1993 et 1994. Leur succès, mais aussi leur caractère temporaire, convainc une majorité d'États qu'il faut une cour permanente.",
              "In 1989, Trinidad and Tobago revives the idea at the UN to fight drug trafficking. The massacres in the former Yugoslavia and the genocide of the Tutsi in Rwanda then lead the Security Council to set up two special tribunals, in 1993 and 1994. Their success, but also their temporary nature, convinces most states that a permanent court is needed."),
             ("À Rome, en juillet 1998, une coalition de pays « affinitaires » et de centaines d'ONG obtient un statut plus ambitieux que ne le souhaitaient les grandes puissances : un procureur qui peut ouvrir des enquêtes de lui-même et une Cour indépendante du Conseil de sécurité. Les États-Unis, la Chine, Israël et quatre autres pays votent contre. Le Statut entre en vigueur le 1er juillet 2002 ; la Cour ne peut juger que des crimes commis après cette date.",
              "In Rome, in July 1998, a coalition of \"like-minded\" countries and hundreds of NGOs secures a more ambitious statute than the great powers wanted: a prosecutor who can open investigations on his own initiative and a Court independent of the Security Council. The United States, China, Israel and four other countries vote against. The Statute enters into force on 1 July 2002; the Court can only try crimes committed after that date."),
         ],
         "tl": [("1945", ("Tribunal de Nuremberg.", "Nuremberg tribunal.")),
                ("1948", ("Convention sur le génocide.", "Genocide Convention.")),
                ("1993", ("Tribunal pour l'ex-Yougoslavie.", "Tribunal for the former Yugoslavia.")),
                ("1994", ("Tribunal pour le Rwanda.", "Tribunal for Rwanda.")),
                ("1998", ("Conférence de Rome : le Statut est adopté.", "Rome conference: the Statute is adopted.")),
                ("2002", ("Entrée en vigueur ; la Cour s'installe à La Haye.", "Entry into force; the Court settles in The Hague.")),
                ("2003", ("Élection des 18 premiers juges et du premier procureur, Luis Moreno Ocampo.", "The first 18 judges and the first prosecutor, Luis Moreno Ocampo, are elected."))],
         "src": [("CPI, à propos de la Cour", "https://www.icc-cpi.int/fr/about/the-court"), ("Nations unies, conférence de Rome", "https://legal.un.org/icc/")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("Le Statut de Rome compte 128 articles. Il a été complété en 2010 à Kampala par la définition du crime d'agression.", "The Rome Statute has 128 articles. It was completed in 2010 in Kampala with a definition of the crime of aggression."),
         "cards": [
             {"k": ("Article 5", "Article 5"), "h": ("Quatre crimes", "Four crimes"), "p": ("Génocide, crimes contre l'humanité, crimes de guerre et crime d'agression.", "Genocide, crimes against humanity, war crimes and the crime of aggression.")},
             {"k": ("Article 12", "Article 12"), "h": ("Territoire ou nationalité", "Territory or nationality"), "p": ("La Cour est compétente si le crime est commis sur le territoire d'un État partie ou par l'un de ses ressortissants.", "The Court has jurisdiction if the crime is committed on a state party's territory or by one of its nationals.")},
             {"k": ("Article 13", "Article 13"), "h": ("Trois portes d'entrée", "Three ways in"), "p": ("Un État partie, le Conseil de sécurité de l'ONU ou le procureur de sa propre initiative peuvent déclencher une enquête.", "A state party, the UN Security Council or the prosecutor on his own initiative can trigger an investigation.")},
             {"k": ("Article 17", "Article 17"), "h": ("La complémentarité", "Complementarity"), "p": ("La Cour n'agit que si les tribunaux nationaux ne peuvent pas ou ne veulent pas juger.", "The Court acts only when national courts are unable or unwilling to try a case.")},
             {"k": ("Article 27", "Article 27"), "h": ("Pas d'immunité", "No immunity"), "p": ("La qualité de chef d'État ou de gouvernement ne protège pas des poursuites.", "Being a head of state or government gives no protection from prosecution.")},
             {"k": ("Article 86", "Article 86"), "h": ("L'obligation de coopérer", "The duty to cooperate"), "p": ("Les États parties doivent arrêter et remettre les suspects visés par un mandat.", "States parties must arrest and surrender suspects subject to a warrant.")},
         ],
         "src": [("Statut de Rome", "https://www.icc-cpi.int/sites/default/files/RS-Eng.pdf")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("La Cour n'a pas de police. Elle émet des mandats d'arrêt, mais ce sont les États qui doivent arrêter les suspects. Beaucoup ne le font pas quand le suspect est un dirigeant en exercice : Omar el-Béchir, visé dès 2009, a voyagé dans plusieurs pays membres sans être inquiété, et Vladimir Poutine s'est rendu en Mongolie en 2024 et au Tadjikistan en 2026. La plupart des personnes jugées étaient déjà détenues ou ont été remises après un changement de pouvoir.",
              "The Court has no police. It issues arrest warrants, but states have to arrest the suspects. Many do not when the suspect is a sitting leader: Omar al-Bashir, wanted from 2009, travelled to several member countries undisturbed, and Vladimir Putin visited Mongolia in 2024 and Tajikistan in 2026. Most of those tried were already in custody or were handed over after a change of government."),
             ("Son champ est aussi limité par ceux qui n'en sont pas membres. Les États-Unis, la Chine, la Russie, l'Inde ou Israël ne reconnaissent pas sa compétence. Elle peut pourtant viser leurs ressortissants pour des crimes commis sur le territoire d'un État partie : c'est le cas pour l'Ukraine, qui a accepté sa compétence dès 2014, ou pour la Palestine, membre depuis 2015. D'où les mandats contre Vladimir Poutine en 2023 et contre Benyamin Netanyahou en 2024.",
              "Its reach is also limited by those who are not members. The United States, China, Russia, India and Israel do not recognise its jurisdiction. Yet it can target their nationals for crimes committed on a state party's territory: that is the case for Ukraine, which accepted its jurisdiction in 2014, and for Palestine, a member since 2015. Hence the warrants against Vladimir Putin in 2023 and against Benjamin Netanyahu in 2024."),
             ("Son poids est souvent ailleurs que dans les verdicts : un mandat isole un dirigeant, limite ses voyages et fixe un récit judiciaire des faits. La Cour a aussi créé un fonds au profit des victimes, qui peuvent participer aux procès, une nouveauté par rapport à Nuremberg.",
              "Its weight often lies elsewhere than in verdicts: a warrant isolates a leader, limits his travel and establishes a judicial record of events. The Court has also created a trust fund for victims, who can take part in trials, an innovation compared with Nuremberg."),
         ],
         "cards": [
             {"k": ("Ce qu'elle pèse", "What it weighs"), "h": ("Isoler et documenter", "Isolating and documenting"), "p": ("Un mandat réduit les déplacements d'un dirigeant et fixe les faits.", "A warrant restricts a leader's travel and establishes the facts.")},
             {"k": ("Ce qu'elle ne peut pas", "What it cannot do"), "h": ("Arrêter elle-même", "Arrest anyone itself"), "p": ("Sans coopération des États, ses mandats restent sur le papier.", "Without states' cooperation, its warrants stay on paper.")},
             {"k": ("Son innovation", "Its innovation"), "h": ("La place des victimes", "A role for victims"), "p": ("Elles peuvent être représentées au procès et obtenir réparation.", "They can be represented at trial and obtain reparations.")},
         ],
         "src": [("CPI, affaires", "https://www.icc-cpi.int/fr/cases"), ("CPI, Fonds au profit des victimes", "https://www.trustfundforvictims.org/fr")]},
        {"id": "moments", "t": T_MOMENTS_F,
         "cards": [
             {"k": ("2005", "2005"), "h": ("Le Darfour, saisi par le Conseil", "Darfur, referred by the Council"), "p": ("Première saisine par le Conseil de sécurité ; les États-Unis s'abstiennent. Elle mène au mandat contre Omar el-Béchir en 2009.", "The first referral by the Security Council; the United States abstains. It leads to the warrant against Omar al-Bashir in 2009.")},
             {"k": ("2012", "2012"), "h": ("Premier verdict", "First verdict"), "p": ("Thomas Lubanga, chef de milice congolais, est condamné pour l'enrôlement d'enfants soldats.", "Thomas Lubanga, a Congolese militia leader, is convicted of enlisting child soldiers.")},
             {"k": ("2016", "2016"), "h": ("La vague de retraits africains", "The wave of African withdrawals"), "p": ("Le Burundi part, l'Afrique du Sud et la Gambie annoncent leur retrait puis y renoncent ; l'Union africaine accuse la Cour de ne viser que l'Afrique.", "Burundi leaves, South Africa and the Gambia announce withdrawal then reverse; the African Union accuses the Court of targeting only Africa.")},
             {"k": ("2019-2021", "2019-2021"), "h": ("Acquittement de Gbagbo", "Gbagbo acquitted"), "p": ("L'ancien président ivoirien est acquitté, un revers pour l'accusation.", "The former Ivorian president is acquitted, a setback for the prosecution.")},
             {"k": ("2023-2024", "2023-2024"), "h": ("Poutine, puis Netanyahou", "Putin, then Netanyahu"), "p": ("Pour la première fois, la Cour vise des dirigeants de pays proches des grandes puissances occidentales comme de la Russie.", "For the first time, the Court targets leaders of countries close to Western powers as well as of Russia.")},
             {"k": ("2025", "2025"), "h": ("Duterte à La Haye", "Duterte in The Hague"), "p": ("L'ancien président philippin est arrêté à Manille et remis à la Cour, le premier ex-chef d'État asiatique à y comparaître.", "The former Philippine president is arrested in Manila and handed to the Court, the first former Asian head of state to appear there.")},
             {"k": ("2026", "2026"), "h": ("La crise", "The crisis"), "p": ("Sanctions américaines, révocation du procureur Karim Khan, retraits annoncés du Sahel, du Venezuela et du Tadjikistan.", "US sanctions, removal of Prosecutor Karim Khan, announced withdrawals by Sahel states, Venezuela and Tajikistan.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Une justice pour l'Afrique ?", "Justice only for Africa?"), ("Pendant quinze ans, presque toutes les affaires concernaient l'Afrique, souvent à la demande des États africains eux-mêmes. Les enquêtes sur l'Ukraine, la Palestine, l'Afghanistan, le Venezuela ou les Philippines ont élargi la carte, sans éteindre la critique.", "For fifteen years, almost all cases concerned Africa, often at the request of African states themselves. Investigations into Ukraine, Palestine, Afghanistan, Venezuela and the Philippines have widened the map without silencing the criticism.")),
             (("Les grandes puissances hors jeu", "Great powers outside"), ("Trois membres permanents du Conseil de sécurité ne sont pas membres mais peuvent lui renvoyer des affaires, et bloquer celles qui les gênent.", "Three permanent Security Council members are not parties but can refer cases to it, and block those that bother them.")),
             (("Paix contre justice", "Peace versus justice"), ("Un mandat contre un dirigeant peut compliquer une négociation de paix. Pour ses défenseurs, l'impunité nourrit au contraire les crimes futurs.", "A warrant against a leader can complicate peace talks. For supporters, impunity instead fuels future crimes.")),
             (("Lenteur et coût", "Slowness and cost"), ("Des procès de plusieurs années, un budget annuel d'environ 200 millions d'euros et peu de condamnations.", "Trials lasting years, an annual budget of about 200 million euros and few convictions.")),
         ],
         "callout": ("La Cour ne remplace pas la justice nationale : elle est conçue comme un dernier recours.", "The Court does not replace national justice: it is designed as a last resort."),
         "src": [("Human Rights Watch, CPI", "https://www.hrw.org/topic/international-justice/international-criminal-court")]},
    ],
    "myths": [
        (("La CPI fait partie de l'ONU.", "The ICC is part of the UN."), ("C'est une organisation indépendante, créée par un traité ; un accord la lie à l'ONU.", "It is an independent organisation created by a treaty; an agreement links it to the UN.")),
        (("La CPI juge des États.", "The ICC tries states."), ("Elle juge des personnes. Les litiges entre États relèvent de la Cour internationale de justice, autre juridiction installée à La Haye.", "It tries individuals. Disputes between states belong to the International Court of Justice, another court in The Hague.")),
        (("Elle peut juger n'importe qui, n'importe où.", "It can try anyone, anywhere."), ("Seulement pour des crimes commis sur le territoire ou par un ressortissant d'un État partie, sauf saisine par le Conseil de sécurité.", "Only for crimes committed on a state party's territory or by its national, unless the Security Council refers a case.")),
    ],
    "sources": [
        (("Cour pénale internationale", "International Criminal Court"), "https://www.icc-cpi.int/fr"),
        (("Statut de Rome", "Rome Statute"), "https://www.icc-cpi.int/sites/default/files/RS-Eng.pdf"),
        (("Nations unies, conférence de Rome", "United Nations, Rome conference"), "https://legal.un.org/icc/"),
        (("Coalition pour la CPI", "Coalition for the ICC"), "https://www.coalitionfortheicc.org/"),
    ],
}

# ------------------------------------------------------------------------------------------------
ABOUT_ORG["nato"] = {
    "date": D12,
    "lead": ("Créée en 1949 pour « garder les Américains dedans, les Russes dehors et les Allemands sous contrôle », selon le mot prêté à son premier secrétaire général, l'OTAN a survécu à l'ennemi pour lequel elle était née. Elle n'a jamais été aussi grande, ni ses membres aussi divisés sur ce qu'ils se doivent.",
             "Created in 1949 to \"keep the Americans in, the Russians out and the Germans down\", in the words attributed to its first Secretary General, NATO has outlived the enemy it was born to face. It has never been bigger, nor its members so divided over what they owe one another."),
    "facts": [
        (("Traité signé", "Treaty signed"), ("4 avril 1949", "4 April 1949"), ("Par 12 pays à Washington", "By 12 countries in Washington")),
        (("Article 5 invoqué", "Article 5 invoked"), ("Une seule fois", "Once"), ("Après les attentats du 11 septembre 2001", "After the 11 September 2001 attacks")),
        (("Élargissements", "Enlargements"), ("Dix", "Ten"), ("De 12 à 32 membres", "From 12 to 32 members")),
    ],
    "sections": [
        {"id": "naissance", "t": T_BIRTH,
         "prose": [
             ("En 1947-1948, l'Europe de l'Ouest, ruinée, craint l'Union soviétique : coup de Prague en février 1948, blocus de Berlin à partir de juin. Le Royaume-Uni, la France et le Benelux signent le traité de Bruxelles en mars 1948, mais savent qu'ils ne peuvent pas se défendre seuls. Il faut convaincre les États-Unis, traditionnellement hostiles aux alliances permanentes, de s'engager en temps de paix.",
              "In 1947-1948, a ruined Western Europe fears the Soviet Union: the Prague coup in February 1948, the Berlin blockade from June. The United Kingdom, France and the Benelux countries sign the Treaty of Brussels in March 1948, but know they cannot defend themselves alone. The United States, traditionally wary of permanent alliances, has to be persuaded to commit in peacetime."),
             ("La résolution Vandenberg, votée par le Sénat américain en juin 1948, ouvre la voie. Le 4 avril 1949, douze pays signent à Washington un traité de quatorze articles : les États-Unis, le Canada, le Royaume-Uni, la France, la Belgique, les Pays-Bas, le Luxembourg, l'Italie, le Portugal, la Norvège, le Danemark et l'Islande. L'article 5 promet une assistance mutuelle, mais laisse chaque pays libre de choisir les moyens, une concession au Congrès américain.",
              "The Vandenberg Resolution, passed by the US Senate in June 1948, opens the way. On 4 April 1949, twelve countries sign a fourteen-article treaty in Washington: the United States, Canada, the United Kingdom, France, Belgium, the Netherlands, Luxembourg, Italy, Portugal, Norway, Denmark and Iceland. Article 5 promises mutual assistance but leaves each country free to choose its means, a concession to the US Congress."),
             ("Au départ, l'alliance n'est qu'un traité. C'est la guerre de Corée, en 1950, qui la transforme en organisation : un commandement intégré, confié au général Eisenhower, un état-major à Paris, puis un secrétaire général. La RFA entre en 1955 ; l'URSS répond la même année par le pacte de Varsovie.",
              "At first the alliance is just a treaty. The Korean War, in 1950, turns it into an organisation: an integrated command, entrusted to General Eisenhower, a headquarters in Paris, then a Secretary General. West Germany joins in 1955; the USSR responds the same year with the Warsaw Pact."),
         ],
         "tl": [("1948", ("Coup de Prague, traité de Bruxelles, blocus de Berlin.", "Prague coup, Treaty of Brussels, Berlin blockade.")),
                ("1949", ("Traité de Washington, signé par 12 pays.", "Washington Treaty, signed by 12 countries.")),
                ("1950", ("Guerre de Corée : création du commandement intégré.", "Korean War: integrated command created.")),
                ("1952", ("Entrée de la Grèce et de la Turquie ; premier secrétaire général, Lord Ismay.", "Greece and Türkiye join; first Secretary General, Lord Ismay.")),
                ("1955", ("Entrée de la RFA ; naissance du pacte de Varsovie.", "West Germany joins; the Warsaw Pact is born.")),
                ("1966", ("La France quitte le commandement intégré ; le siège part pour Bruxelles.", "France leaves the integrated command; headquarters move to Brussels."))],
         "src": [("OTAN, histoire", "https://www.nato.int/cps/fr/natohq/declassified_139339.htm")]},
        {"id": "textes", "t": T_TREATY,
         "intro": ("Le traité de l'Atlantique Nord n'a jamais été modifié depuis 1949. Les grandes orientations sont fixées par les « concepts stratégiques », le dernier adopté à Madrid en 2022.", "The North Atlantic Treaty has never been amended since 1949. Broad direction comes from \"strategic concepts\", the latest adopted in Madrid in 2022."),
         "cards": [
             {"k": ("Article 3", "Article 3"), "h": ("Se défendre soi-même", "Self-help"), "p": ("Chaque Allié entretient sa capacité de résister à une attaque : la base juridique des objectifs de dépenses.", "Each Ally maintains its capacity to resist attack: the legal basis for spending targets.")},
             {"k": ("Article 4", "Article 4"), "h": ("Les consultations", "Consultations"), "p": ("Un Allié qui se sent menacé peut réunir les autres ; invoqué à plusieurs reprises, notamment par la Pologne et l'Estonie en 2025.", "An Ally that feels threatened can call the others together; invoked several times, notably by Poland and Estonia in 2025.")},
             {"k": ("Article 5", "Article 5"), "h": ("La défense collective", "Collective defence"), "p": ("Une attaque armée contre l'un est une attaque contre tous ; chacun aide « par l'action qu'il juge nécessaire ».", "An armed attack on one is an attack on all; each helps \"by such action as it deems necessary\".")},
             {"k": ("Article 6", "Article 6"), "h": ("Une zone limitée", "A limited area"), "p": ("La garantie couvre l'Europe et l'Amérique du Nord, pas les territoires d'outre-mer hors de l'Atlantique Nord.", "The guarantee covers Europe and North America, not overseas territories outside the North Atlantic.")},
             {"k": ("Article 10", "Article 10"), "h": ("La porte ouverte", "The open door"), "p": ("Tout État européen peut être invité, à l'unanimité des Alliés.", "Any European state may be invited, by unanimous agreement of the Allies.")},
             {"k": ("Article 13", "Article 13"), "h": ("Le droit de partir", "The right to leave"), "p": ("Un Allié peut se retirer un an après l'avoir notifié ; aucun ne l'a jamais fait.", "An Ally may withdraw one year after giving notice; none ever has.")},
         ],
         "src": [("Traité de l'Atlantique Nord", "https://www.nato.int/cps/fr/natohq/official_texts_17120.htm")]},
        {"id": "role-reel", "t": T_REAL,
         "prose": [
             ("L'OTAN n'a presque pas de forces à elle : ce sont les armées nationales qui sont placées, pour une mission, sous commandement allié. Ses décisions se prennent par consensus au Conseil de l'Atlantique Nord, où chaque Allié a le même poids formel. Mais les États-Unis assurent l'essentiel de la dissuasion nucléaire, du renseignement et de la logistique : sans eux, l'Alliance perdrait l'essentiel de sa crédibilité.",
              "NATO has almost no forces of its own: national armies are placed under allied command for a mission. It decides by consensus in the North Atlantic Council, where every Ally carries the same formal weight. But the United States provides most of the nuclear deterrence, intelligence and logistics: without it, the Alliance would lose most of its credibility."),
             ("Après 1991, privée d'adversaire, elle se cherche un rôle hors de ses frontières : Bosnie en 1995, Kosovo en 1999 sans mandat de l'ONU, Afghanistan de 2003 à 2021, Libye en 2011. L'invasion de l'Ukraine par la Russie, en 2022, la ramène à sa mission d'origine : défendre le territoire des Alliés, avec des troupes déployées en permanence sur le flanc est.",
              "After 1991, without an adversary, it looks for a role beyond its borders: Bosnia in 1995, Kosovo in 1999 without a UN mandate, Afghanistan from 2003 to 2021, Libya in 2011. Russia's invasion of Ukraine in 2022 brings it back to its original mission: defending Allied territory, with troops permanently stationed on the eastern flank."),
             ("Sa force tient autant à la dissuasion qu'aux combats : depuis 1949, le territoire européen ou nord-américain d'aucun Allié n'a été envahi. C'est cette promesse, et la question de savoir si Washington la tiendrait, qui domine les débats depuis 2025.",
              "Its strength lies as much in deterrence as in fighting: since 1949, no Ally's European or North American territory has been invaded. That promise, and whether Washington would keep it, has dominated debate since 2025."),
         ],
         "cards": [
             {"k": ("Ce qu'elle pèse", "What it weighs"), "h": ("La dissuasion", "Deterrence"), "p": ("Trois puissances nucléaires et la première armée du monde derrière l'article 5.", "Three nuclear powers and the world's largest military behind Article 5.")},
             {"k": ("Ce qu'elle ne peut pas", "What it cannot do"), "h": ("Obliger un Allié", "Force an Ally"), "p": ("Chaque pays choisit sa réponse, et un seul peut bloquer une décision.", "Each country picks its response, and a single one can block a decision.")},
             {"k": ("Son effet le plus visible", "Its most visible effect"), "h": ("Le flanc est", "The eastern flank"), "p": ("Groupements multinationaux de la Baltique à la Roumanie depuis 2017 et 2022.", "Multinational battlegroups from the Baltic to Romania since 2017 and 2022.")},
         ],
         "src": [("OTAN, posture de dissuasion", "https://www.nato.int/cps/fr/natohq/topics_136388.htm")]},
        {"id": "moments", "t": T_MOMENTS_F,
         "cards": [
             {"k": ("1966", "1966"), "h": ("De Gaulle quitte le commandement", "De Gaulle leaves the command"), "p": ("La France reste alliée mais sort du commandement intégré ; elle y revient en 2009.", "France stays an Ally but leaves the integrated command; it returns in 2009.")},
             {"k": ("1979", "1979"), "h": ("La double décision", "The dual-track decision"), "p": ("Face aux SS-20 soviétiques, l'Alliance déploie des missiles en Europe tout en proposant de négocier.", "Facing Soviet SS-20s, the Alliance deploys missiles in Europe while offering talks.")},
             {"k": ("1999", "1999"), "h": ("Kosovo et premier élargissement à l'Est", "Kosovo and first eastward enlargement"), "p": ("Pologne, Hongrie et République tchèque entrent ; l'OTAN bombarde la Serbie sans mandat de l'ONU.", "Poland, Hungary and the Czech Republic join; NATO bombs Serbia without a UN mandate.")},
             {"k": ("2001", "2001"), "h": ("L'article 5, une seule fois", "Article 5, just once"), "p": ("Invoqué au lendemain du 11 septembre, au profit des États-Unis.", "Invoked the day after 11 September, in support of the United States.")},
             {"k": ("2008", "2008"), "h": ("Bucarest", "Bucharest"), "p": ("L'Ukraine et la Géorgie « deviendront membres », sans calendrier : Moscou y voit une ligne rouge.", "Ukraine and Georgia \"will become members\", with no timetable: Moscow sees a red line.")},
             {"k": ("2022-2024", "2022-2024"), "h": ("Finlande et Suède", "Finland and Sweden"), "p": ("L'invasion de l'Ukraine pousse deux pays neutres à rejoindre l'Alliance.", "The invasion of Ukraine pushes two neutral countries to join the Alliance.")},
             {"k": ("2025", "2025"), "h": ("L'objectif de 5 %", "The 5% target"), "p": ("À La Haye, les Alliés s'engagent à consacrer 5 % du PIB à la défense et à la sécurité d'ici 2035.", "In The Hague, Allies pledge to spend 5% of GDP on defence and security by 2035.")},
         ]},
        {"id": "debats", "t": T_DEBATE,
         "issues": [
             (("Le partage du fardeau", "Burden-sharing"), ("Depuis les années 1960, Washington reproche aux Européens de ne pas payer assez. L'objectif de 2 % du PIB (2014) puis de 5 % (2025) en est la réponse ; tous les Alliés ne suivent pas au même rythme.", "Since the 1960s, Washington has accused Europeans of not paying enough. The 2% of GDP target (2014) and then 5% (2025) are the answer; not all Allies keep the same pace.")),
             (("La fiabilité américaine", "US reliability"), ("Les déclarations américaines sur le Groenland et le Canada en 2025-2026 ont fait douter de l'engagement de Washington. Certains plaident pour une défense européenne plus autonome.", "US statements on Greenland and Canada in 2025-2026 raised doubts about Washington's commitment. Some argue for a more autonomous European defence.")),
             (("L'élargissement et la Russie", "Enlargement and Russia"), ("Moscou présente l'élargissement comme une menace et une promesse trahie ; les Alliés répondent qu'aucun traité n'a jamais exclu ces adhésions, demandées par les pays eux-mêmes.", "Moscow presents enlargement as a threat and a broken promise; Allies reply that no treaty ever ruled out these memberships, which the countries themselves requested.")),
             (("Le consensus", "Consensus"), ("Un seul pays peut bloquer : la Turquie et la Hongrie ont ainsi retardé l'entrée de la Suède pendant près de deux ans.", "A single country can block: Türkiye and Hungary delayed Sweden's entry for almost two years.")),
         ],
         "callout": ("L'OTAN n'est pas une armée européenne : c'est une alliance entre États souverains, dont chacun reste maître de ses troupes.", "NATO is not a European army: it is an alliance of sovereign states, each of which keeps control of its troops."),
         "src": [("OTAN, sommet de La Haye", "https://www.nato.int/cps/fr/natohq/official_texts_236705.htm")]},
    ],
    "myths": [
        (("L'article 5 oblige à entrer en guerre.", "Article 5 obliges members to go to war."), ("Chaque Allié aide « par l'action qu'il juge nécessaire », qui peut aller de l'envoi de troupes à un soutien plus limité.", "Each Ally helps \"by such action as it deems necessary\", from sending troops to more limited support.")),
        (("L'OTAN a sa propre armée.", "NATO has its own army."), ("Elle dispose surtout de quartiers généraux et de quelques moyens communs ; les soldats sont prêtés par les États.", "It mainly has headquarters and a few common assets; soldiers are lent by member states.")),
        (("L'OTAN et l'Union européenne, c'est pareil.", "NATO and the EU are the same thing."), ("23 pays sont membres des deux ; l'Autriche, l'Irlande, Chypre et Malte sont dans l'UE mais pas dans l'OTAN, les États-Unis, le Canada, le Royaume-Uni, la Norvège ou la Turquie dans l'OTAN mais pas dans l'UE.", "23 countries belong to both; Austria, Ireland, Cyprus and Malta are in the EU but not NATO, while the United States, Canada, the UK, Norway and Türkiye are in NATO but not the EU.")),
    ],
    "sources": [
        (("OTAN, site officiel", "NATO, official website"), "https://www.nato.int/"),
        (("Traité de l'Atlantique Nord", "North Atlantic Treaty"), "https://www.nato.int/cps/fr/natohq/official_texts_17120.htm"),
        (("OTAN, archives déclassifiées", "NATO declassified archives"), "https://www.nato.int/cps/fr/natohq/declassified_139339.htm"),
        (("CVCE.eu, Université du Luxembourg", "CVCE.eu, University of Luxembourg"), "https://www.cvce.eu/"),
    ],
}
