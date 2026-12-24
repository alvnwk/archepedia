# Fiches des grandes villes (suite de c_villes_monde.py), même format.
# Faits tirés des articles Wikipédia (anglais) et de Wikidata cités sous chaque fiche, consultés le 24 décembre 2026.

from c_villes_monde import EU, AM, AS, AF, W

ME = (("moyen-orient", "middle-east"), ("Moyen-Orient", "Middle East"))


MORE2 = [
    {
        "id": "berlin", "name": ("Berlin", "Berlin"), "slug": ("berlin", "berlin"), "region": EU, "local": "",
        "short": ("Capitale de l'Allemagne, ville divisée par un mur de 1961 à 1989, devenue un grand centre culturel européen.",
                  "Capital of Germany, a city divided by a wall from 1961 to 1989, now a major European cultural centre."),
        "country": "germany", "iso": "276", "lat": 52.517, "lon": 13.383,
        "lead": ("Capitale et plus grande ville d'Allemagne, Berlin est aussi l'un des seize Länder du pays. Coupée en deux pendant la guerre froide, elle est redevenue le siège du gouvernement et du Bundestag après la réunification.",
                 "Germany's capital and largest city, Berlin is also one of the country's sixteen states. Split in two during the Cold War, it became the seat of the government and the Bundestag again after reunification."),
        "facts": [(("Pays", "Country"), ("Allemagne", "Germany"))],
        "aka": [
            (("Habitants", "Inhabitants"), ("les Berlinois", "Berliners")),
            (("Ville d'origine", "Original towns"), ("Berlin et Cölln, deux bourgs sur la Spree", "Berlin and Cölln, two towns on the Spree")),
        ],
        "stats": [
            (("3,70 M", "3.70 M"), ("habitants (fin 2025)", "inhabitants (end of 2025)")),
            (("891 km²", "891 km²"), ("de superficie", "in area")),
            (("12", "12"), ("arrondissements (Bezirke)", "boroughs (Bezirke)")),
            (("28 ans", "28 years"), ("de mur, de 1961 à 1989", "of the Wall, from 1961 to 1989")),
            (("UTC+1", "UTC+1"), ("fuseau horaire (UTC+2 en été)", "time zone (UTC+2 in summer)")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Berlin ?", "Which region does Berlin belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Allemagne", "Germany")),
                    (("Statut", "Status"), ("Ville-État : à la fois commune et Land", "City-state: both a municipality and a state")),
                    (("Entourée par", "Surrounded by"), ("Le Land de Brandebourg", "The state of Brandenburg")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Berlin ?", "Who governs Berlin?"), [
                ("p", ("La Chambre des députés (Abgeordnetenhaus) élit le bourgmestre-gouverneur, qui dirige le Sénat, le gouvernement de la ville. Aux élections du 20 septembre 2026, Die Linke est arrivée en tête avec 25,7 % des voix, devant la CDU du maire sortant Kai Wegner ; Die Linke, les Verts et le SPD ont ouvert en octobre des négociations de coalition.",
                       "The House of Representatives (Abgeordnetenhaus) elects the Governing Mayor, who leads the Senate, the city government. In the election of 20 September 2026, Die Linke came first with 25.7% of the vote, ahead of the CDU of outgoing mayor Kai Wegner; Die Linke, the Greens and the SPD opened coalition talks in October.")),
                ("kv", [
                    (("Bourgmestre-gouverneur", "Governing Mayor"), ("Kai Wegner (CDU), depuis avril 2023, qui ne se représentait pas ; candidate de Die Linke : Elif Eralp", "Kai Wegner (CDU), since April 2023, who did not seek re-election; Die Linke's candidate: Elif Eralp")),
                    (("Assemblée", "Parliament"), ("Chambre des députés, 153 sièges", "House of Representatives, 153 seats")),
                    (("Institutions fédérales", "Federal institutions"), ("Le Bundestag siège au Reichstag ; la chancellerie est voisine", "The Bundestag sits in the Reichstag; the Chancellery is next door")),
                ]),
            ]),
            ("celebre", ("Pourquoi Berlin est connue", "What Berlin is known for"), [
                ("cards", [
                    (("La porte de Brandebourg", "The Brandenburg Gate"), ("Achevée en 1791, elle était enclavée dans la zone frontière pendant la division ; elle est devenue le symbole de la réunification.", "Completed in 1791, it stood in the border zone during the division; it became the symbol of reunification.")),
                    (("Le mur", "The Wall"), ("Construit en 1961 par la RDA, il est tombé le 9 novembre 1989 ; des fragments subsistent, comme l'East Side Gallery.", "Built in 1961 by East Germany, it fell on 9 November 1989; sections survive, such as the East Side Gallery.")),
                    (("L'île aux Musées", "Museum Island"), ("Cinq grands musées sur la Spree, inscrits au patrimoine mondial de l'UNESCO en 1999.", "Five major museums on the Spree, a UNESCO World Heritage Site since 1999.")),
                    (("Le Reichstag", "The Reichstag"), ("Siège du Bundestag depuis 1999, sous une coupole de verre de Norman Foster.", "Seat of the Bundestag since 1999, under a glass dome by Norman Foster.")),
                ]),
            ]),
            ("histoire", ("Une capitale plusieurs fois réinventée", "A capital reinvented several times"), [
                ("steps", [
                    (("1237", "1237"), ("Première mention", "First mention"), ("Le bourg de Cölln apparaît dans un document ; Berlin, sur l'autre rive, en 1244.", "The town of Cölln appears in a document; Berlin, on the other bank, in 1244.")),
                    (("1701", "1701"), ("Capitale de la Prusse", "Capital of Prussia"), ("Berlin devient la capitale du royaume de Prusse.", "Berlin becomes the capital of the Kingdom of Prussia.")),
                    (("1871", "1871"), ("Capitale de l'Empire", "Imperial capital"), ("Capitale de l'Empire allemand unifié.", "Capital of the unified German Empire.")),
                    (("1945", "1945"), ("Quatre secteurs", "Four sectors"), ("La ville en ruines est partagée entre les Alliés.", "The ruined city is divided among the Allies.")),
                    (("1948-1949", "1948-1949"), ("Le blocus", "The blockade"), ("L'URSS coupe les accès à Berlin-Ouest ; les Occidentaux la ravitaillent par un pont aérien.", "The USSR cuts off West Berlin; the Western powers supply it by airlift.")),
                    (("1961-1989", "1961-1989"), ("Le mur", "The Wall"), ("Berlin-Est et Berlin-Ouest sont séparés jusqu'à la chute du mur.", "East and West Berlin are separated until the Wall falls.")),
                    (("1991", "1991"), ("De nouveau capitale", "Capital again"), ("Le Bundestag vote le retour du gouvernement à Berlin, effectif en 1999.", "The Bundestag votes to move the government back to Berlin, effective in 1999.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("L'économie berlinoise repose sur les services, l'administration, la culture, le tourisme et les jeunes entreprises du numérique. L'aéroport de Berlin-Brandebourg a ouvert en 2020, avec neuf ans de retard.",
                       "Berlin's economy is based on services, administration, culture, tourism and digital start-ups. Berlin Brandenburg Airport opened in 2020, nine years late.")),
            ]),
        ],
        "src": [W("Berlin"), W("2026_Berlin_state_election")],
    },
    {
        "id": "moscou", "name": ("Moscou", "Moscow"), "slug": ("moscou", "moscow"), "region": EU, "local": "Москва (Moskva)", "local_lang": "ru",
        "short": ("Capitale de la Russie, plus grande ville d'Europe, organisée autour du Kremlin et de la place Rouge.",
                  "Capital of Russia, the largest city in Europe, built around the Kremlin and Red Square."),
        "country": "russia", "iso": "643", "lat": 55.751, "lon": 37.618,
        "lead": ("Capitale de la Russie et plus grande ville d'Europe, Moscou est une ville fédérale, au même rang que les régions du pays. Le Kremlin y abrite la présidence.",
                 "The capital of Russia and the largest city in Europe, Moscow is a federal city, on the same footing as the country's regions. The Kremlin houses the presidency."),
        "facts": [(("Pays", "Country"), ("Russie", "Russia"))],
        "aka": [
            (("Nom russe", "Russian name"), ("Москва (Moskva), du nom de la rivière", "Москва (Moskva), named after the river")),
            (("Habitants", "Inhabitants"), ("les Moscovites", "Muscovites")),
        ],
        "stats": [
            (("13,3 M", "13.3 M"), ("habitants (2025)", "inhabitants (2025)")),
            (("2 562 km²", "2,562 km²"), ("de superficie, après l'extension de 2012", "in area, after the 2012 expansion")),
            (("12", "12"), ("districts administratifs (okrougs)", "administrative okrugs")),
            (("1935", "1935"), ("ouverture du métro", "Metro opened")),
            (("UTC+3", "UTC+3"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Moscou ?", "Which region does Moscow belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Russie", "Russia")),
                    (("Statut", "Status"), ("Ville d'importance fédérale, sujet de la Fédération", "Federal city, a subject of the Federation")),
                    (("District fédéral", "Federal district"), ("Centre, dont Moscou est le chef-lieu", "Central, of which Moscow is the seat")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Moscou ?", "Who governs Moscow?"), [
                ("p", ("Le maire est élu au suffrage direct pour cinq ans ; la Douma de la ville de Moscou vote les lois et le budget de la ville.",
                       "The mayor is directly elected for five years; the Moscow City Duma passes the city's laws and budget.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Sergueï Sobianine (Russie unie), depuis octobre 2010, réélu en 2013, 2018 et 2023", "Sergey Sobyanin (United Russia), since October 2010, re-elected in 2013, 2018 and 2023")),
                    (("Assemblée", "Council"), ("Douma de la ville de Moscou", "Moscow City Duma")),
                    (("Institutions nationales", "National institutions"), ("La présidence, le gouvernement, la Douma d'État et le Conseil de la Fédération", "The presidency, the government, the State Duma and the Federation Council")),
                ]),
            ]),
            ("celebre", ("Pourquoi Moscou est connue", "What Moscow is known for"), [
                ("cards", [
                    (("Le Kremlin et la place Rouge", "The Kremlin and Red Square"), ("Inscrits ensemble au patrimoine mondial de l'UNESCO en 1990.", "Listed together as a UNESCO World Heritage Site in 1990.")),
                    (("La cathédrale Saint-Basile", "St Basil's Cathedral"), ("Construite de 1555 à 1561 sur ordre d'Ivan le Terrible.", "Built from 1555 to 1561 on Ivan the Terrible's orders.")),
                    (("Le métro", "The Metro"), ("Ouvert en 1935, célèbre pour ses stations décorées de marbre et de mosaïques.", "Opened in 1935, famous for its stations decorated with marble and mosaics.")),
                    (("Le Bolchoï", "The Bolshoi"), ("Théâtre d'opéra et de ballet fondé en 1776.", "Opera and ballet theatre founded in 1776.")),
                ]),
            ]),
            ("histoire", ("De la principauté à la capitale fédérale", "From principality to federal capital"), [
                ("steps", [
                    (("1147", "1147"), ("Première mention", "First mention"), ("Moscou apparaît dans une chronique.", "Moscow appears in a chronicle.")),
                    (("1480", "1480"), ("Fin de la domination mongole", "End of Mongol rule"), ("La Moscovie s'affranchit de la Horde d'or.", "Muscovy throws off the Golden Horde.")),
                    (("1712", "1712"), ("Capitale déplacée", "Capital moved"), ("Pierre le Grand installe la capitale à Saint-Pétersbourg.", "Peter the Great moves the capital to Saint Petersburg.")),
                    (("1812", "1812"), ("L'incendie", "The fire"), ("La ville brûle pendant l'occupation par l'armée de Napoléon.", "The city burns during its occupation by Napoleon's army.")),
                    (("1918", "1918"), ("De nouveau capitale", "Capital again"), ("Les bolcheviks ramènent le gouvernement à Moscou.", "The Bolsheviks move the government back to Moscow.")),
                    (("1941", "1941"), ("Bataille de Moscou", "Battle of Moscow"), ("L'armée allemande est arrêtée aux portes de la ville.", "The German army is halted at the city's gates.")),
                    (("1991", "1991"), ("Fin de l'URSS", "End of the USSR"), ("Après l'échec du putsch d'août, Moscou devient la capitale de la Russie indépendante.", "After the failed August coup, Moscow becomes the capital of independent Russia.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Moscou concentre une grande part de l'activité financière, des sièges d'entreprises et des investissements de la Russie. Les sanctions occidentales prises depuis 2022 ont réduit la présence des entreprises étrangères.",
                       "Moscow concentrates a large share of Russia's financial activity, company headquarters and investment. Western sanctions imposed since 2022 have reduced the presence of foreign companies.")),
            ]),
        ],
        "src": [W("Moscow"), W("Sergey_Sobyanin")],
    },
    {
        "id": "washington", "name": ("Washington", "Washington, D.C."), "slug": ("washington", "washington-dc"), "region": AM, "local": "",
        "short": ("Capitale fédérale des États-Unis, siège de la Maison-Blanche, du Congrès et de la Cour suprême.",
                  "The federal capital of the United States, seat of the White House, Congress and the Supreme Court."),
        "country": "usa", "iso": "840", "lat": 38.895, "lon": -77.037,
        "lead": ("Washington, district de Columbia, est la capitale fédérale des États-Unis depuis 1800. Ce n'est pas un État : ses habitants n'ont pas de sénateurs et seulement une déléguée sans droit de vote à la Chambre des représentants.",
                 "Washington, District of Columbia, has been the federal capital of the United States since 1800. It is not a state: its residents have no senators and only a non-voting delegate in the House of Representatives."),
        "facts": [(("Pays", "Country"), ("États-Unis", "United States"))],
        "aka": [
            (("Nom complet", "Full name"), ("Washington, district de Columbia (D.C.)", "Washington, District of Columbia (D.C.)")),
            (("Surnom", "Nickname"), ("« D.C. », ou simplement « the District »", "\"D.C.\", or simply \"the District\"")),
            (("Habitants", "Inhabitants"), ("les Washingtoniens", "Washingtonians")),
        ],
        "stats": [
            (("689 545", "689,545"), ("habitants (recensement 2020)", "inhabitants (2020 census)")),
            (("177 km²", "177 km²"), ("de superficie", "in area")),
            (("8", "8"), ("circonscriptions (wards)", "wards")),
            (("3", "3"), ("grands électeurs à la présidentielle, depuis 1961", "presidential electors, since 1961")),
            (("UTC−5", "UTC−5"), ("fuseau horaire (UTC−4 en été)", "time zone (UTC−4 in summer)")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Washington ?", "Which region does Washington belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("États-Unis", "United States")),
                    (("Statut", "Status"), ("District fédéral, sous l'autorité du Congrès, distinct des 50 États", "A federal district under the authority of Congress, separate from the 50 states")),
                    (("Entre", "Between"), ("Le Maryland et la Virginie, sur le Potomac", "Maryland and Virginia, on the Potomac")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Washington ?", "Who governs Washington?"), [
                ("p", ("Depuis la loi sur l'autonomie de 1973, les habitants élisent un maire et un conseil de 13 membres, mais le Congrès peut annuler les lois locales et vote le budget. En août 2025, le président Donald Trump a pris temporairement le contrôle de la police de la ville et déployé la Garde nationale.",
                       "Since the 1973 Home Rule Act, residents elect a mayor and a 13-member council, but Congress can overturn local laws and approves the budget. In August 2025, President Donald Trump temporarily took control of the city's police and deployed the National Guard.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Muriel Bowser (démocrate), depuis janvier 2015, qui ne se représentait pas", "Muriel Bowser (Democrat), since January 2015, who did not seek re-election")),
                    (("Maire élue", "Mayor-elect"), ("Janeese Lewis George (démocrate), élue le 3 novembre 2026, au premier scrutin municipal par vote préférentiel", "Janeese Lewis George (Democrat), elected on 3 November 2026, in the first mayoral election held by ranked-choice voting")),
                    (("Assemblée", "Council"), ("Conseil du district de Columbia", "Council of the District of Columbia")),
                    (("Institutions nationales", "National institutions"), ("La Maison-Blanche, le Capitole et la Cour suprême", "The White House, the Capitol and the Supreme Court")),
                ]),
            ]),
            ("celebre", ("Pourquoi Washington est connue", "What Washington is known for"), [
                ("cards", [
                    (("Le Capitole", "The Capitol"), ("Siège du Congrès ; il a été envahi par des partisans de Donald Trump le 6 janvier 2021.", "Seat of Congress; it was stormed by supporters of Donald Trump on 6 January 2021.")),
                    (("Le National Mall", "The National Mall"), ("Une esplanade de trois kilomètres entre le Capitole et le mémorial de Lincoln.", "A three-kilometre esplanade between the Capitol and the Lincoln Memorial.")),
                    (("La Smithsonian Institution", "The Smithsonian Institution"), ("Une vingtaine de musées et le zoo national, en grande partie gratuits.", "Some twenty museums and the National Zoo, largely free of charge.")),
                    (("La Maison-Blanche", "The White House"), ("Résidence des présidents depuis 1800.", "Home of the presidents since 1800.")),
                ]),
            ]),
            ("histoire", ("Une capitale créée pour l'être", "A capital built for the purpose"), [
                ("steps", [
                    (("1790", "1790"), ("Le choix du site", "Choosing the site"), ("Le Congrès décide d'installer la capitale sur le Potomac.", "Congress decides to place the capital on the Potomac.")),
                    (("1800", "1800"), ("Le gouvernement s'installe", "The government moves in"), ("Le Congrès quitte Philadelphie.", "Congress leaves Philadelphia.")),
                    (("1814", "1814"), ("L'incendie", "The burning"), ("Les troupes britanniques incendient le Capitole et la Maison-Blanche.", "British troops set fire to the Capitol and the White House.")),
                    (("1963", "1963"), ("La marche sur Washington", "The March on Washington"), ("Martin Luther King y prononce son discours « I Have a Dream ».", "Martin Luther King delivers his \"I Have a Dream\" speech.")),
                    (("1973", "1973"), ("L'autonomie", "Home rule"), ("Les habitants peuvent élire leur maire.", "Residents can elect their mayor.")),
                    (("2021", "2021"), ("L'assaut du Capitole", "The Capitol attack"), ("Le 6 janvier, pendant la certification de l'élection présidentielle.", "On 6 January, during the certification of the presidential election.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("L'administration fédérale est le premier employeur, avec les organisations internationales comme le FMI et la Banque mondiale, les cabinets d'avocats, les groupes d'influence et le tourisme.",
                       "The federal government is the largest employer, along with international organisations such as the IMF and the World Bank, law firms, lobbying groups and tourism.")),
            ]),
        ],
        "src": [W("Washington,_D.C."), W("Mayor_of_the_District_of_Columbia"), W("2026_Washington,_D.C.,_mayoral_election")],
    },
    {
        "id": "mexico", "name": ("Mexico", "Mexico City"), "slug": ("mexico", "mexico-city"), "region": AM, "local": "Ciudad de México", "local_lang": "es",
        "short": ("Capitale du Mexique, bâtie sur les ruines de Tenochtitlan, la capitale aztèque.",
                  "Capital of Mexico, built on the ruins of Tenochtitlan, the Aztec capital."),
        "country": "mexico", "iso": "484", "lat": 19.433, "lon": -99.133,
        "lead": ("Capitale et plus grande ville du Mexique, Mexico s'étend à 2 240 mètres d'altitude, sur l'ancien lac Texcoco où les Aztèques avaient fondé Tenochtitlan. Son agglomération est l'une des plus peuplées des Amériques.",
                 "Mexico's capital and largest city, Mexico City lies at an altitude of 2,240 metres, on the former Lake Texcoco where the Aztecs founded Tenochtitlan. Its metropolitan area is one of the most populous in the Americas."),
        "facts": [(("Pays", "Country"), ("Mexique", "Mexico"))],
        "aka": [
            (("Nom officiel", "Official name"), ("Ciudad de México (CDMX)", "Ciudad de México (CDMX)")),
            (("Ancien nom", "Former name"), ("District fédéral (Distrito Federal), jusqu'en 2016", "Federal District (Distrito Federal), until 2016")),
            (("Habitants", "Inhabitants"), ("les Mexicains de la capitale, ou chilangos (familier)", "capitalinos, or chilangos (informal)")),
        ],
        "stats": [
            (("9,2 M", "9.2 M"), ("habitants (recensement 2020)", "inhabitants (2020 census)")),
            (("1 485 km²", "1,485 km²"), ("de superficie", "in area")),
            (("16", "16"), ("arrondissements (alcaldías)", "boroughs (alcaldías)")),
            (("2 240 m", "2,240 m"), ("d'altitude", "altitude")),
            (("1325", "1325"), ("fondation de Tenochtitlan", "Tenochtitlan founded")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Mexico ?", "Which region does Mexico City belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Mexique", "Mexico")),
                    (("Statut", "Status"), ("Entité fédérative à part entière depuis la réforme de 2016", "A full federal entity since the 2016 reform")),
                    (("Vallée", "Valley"), ("La vallée de Mexico, entourée de volcans", "The Valley of Mexico, surrounded by volcanoes")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Mexico ?", "Who governs Mexico City?"), [
                ("p", ("Les habitants élisent un chef de gouvernement pour six ans et un Congrès de la ville ; chaque arrondissement élit son maire.",
                       "Residents elect a Head of Government for six years and a City Congress; each borough elects its own mayor.")),
                ("kv", [
                    (("Cheffe du gouvernement", "Head of Government"), ("Clara Brugada (Morena), depuis octobre 2024", "Clara Brugada (Morena), since October 2024")),
                    (("Assemblée", "Council"), ("Congrès de la ville de Mexico", "Congress of Mexico City")),
                    (("Institutions nationales", "National institutions"), ("Le Palais national, siège de la présidence, sur le Zócalo", "The National Palace, seat of the presidency, on the Zócalo")),
                ]),
            ]),
            ("celebre", ("Pourquoi Mexico est connue", "What Mexico City is known for"), [
                ("cards", [
                    (("Le centre historique", "The historic centre"), ("Avec les canaux de Xochimilco, il est inscrit au patrimoine mondial de l'UNESCO depuis 1987.", "Together with the Xochimilco canals, it has been a UNESCO World Heritage Site since 1987.")),
                    (("Le Templo Mayor", "The Templo Mayor"), ("Le grand temple aztèque, mis au jour à partir de 1978 à côté de la cathédrale.", "The great Aztec temple, excavated from 1978 next to the cathedral.")),
                    (("Le musée national d'anthropologie", "The National Museum of Anthropology"), ("Il abrite la pierre du Soleil aztèque.", "It houses the Aztec Sun Stone.")),
                    (("Le stade Azteca", "The Estadio Azteca"), ("Seul stade à avoir accueilli des matchs d'ouverture de trois Coupes du monde : 1970, 1986 et 2026.", "The only stadium to have hosted the opening matches of three World Cups: 1970, 1986 and 2026.")),
                ]),
            ]),
            ("histoire", ("D'une île aztèque à une métropole", "From an Aztec island to a metropolis"), [
                ("steps", [
                    (("1325", "1325"), ("Tenochtitlan", "Tenochtitlan"), ("Les Mexicas fondent leur capitale sur une île du lac Texcoco.", "The Mexica found their capital on an island in Lake Texcoco.")),
                    (("1521", "1521"), ("La conquête", "The conquest"), ("Hernán Cortés et ses alliés prennent la ville, rebâtie comme capitale de la Nouvelle-Espagne.", "Hernán Cortés and his allies take the city, rebuilt as the capital of New Spain.")),
                    (("1821", "1821"), ("L'indépendance", "Independence"), ("Capitale du Mexique indépendant.", "Capital of independent Mexico.")),
                    (("1968", "1968"), ("Jeux olympiques", "Olympic Games"), ("Dix jours avant leur ouverture, l'armée tire sur des étudiants à Tlatelolco.", "Ten days before they open, the army fires on students at Tlatelolco.")),
                    (("1985", "1985"), ("Le séisme", "The earthquake"), ("Un tremblement de terre fait des milliers de morts.", "An earthquake kills thousands.")),
                    (("2016", "2016"), ("Une entité fédérale", "A federal entity"), ("Le District fédéral devient Ciudad de México.", "The Federal District becomes Ciudad de México.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Mexico est le premier centre économique et financier du pays. La ville s'enfonce chaque année de plusieurs centimètres à cause du pompage de sa nappe phréatique, et manque d'eau.",
                       "Mexico City is the country's leading economic and financial centre. The city sinks several centimetres a year because its aquifer is pumped, and it is short of water.")),
            ]),
        ],
        "src": [W("Mexico_City"), W("Clara_Brugada")],
    },
    {
        "id": "buenos-aires", "name": ("Buenos Aires", "Buenos Aires"), "slug": ("buenos-aires", "buenos-aires"), "region": AM, "local": "",
        "short": ("Capitale de l'Argentine sur le Río de la Plata, berceau du tango.",
                  "Capital of Argentina on the Río de la Plata, the birthplace of tango."),
        "country": "argentina", "iso": "032", "lat": -34.600, "lon": -58.382,
        "lead": ("Capitale de l'Argentine, Buenos Aires s'étend sur la rive du Río de la Plata. Depuis la réforme constitutionnelle de 1994, c'est une ville autonome, distincte de la province de Buenos Aires qui l'entoure.",
                 "The capital of Argentina, Buenos Aires lies on the shore of the Río de la Plata. Since the 1994 constitutional reform, it has been an autonomous city, separate from the surrounding province of Buenos Aires."),
        "facts": [(("Pays", "Country"), ("Argentine", "Argentina"))],
        "aka": [
            (("Nom officiel", "Official name"), ("Ciudad Autónoma de Buenos Aires (CABA)", "Ciudad Autónoma de Buenos Aires (CABA)")),
            (("Habitants", "Inhabitants"), ("les Portègnes (porteños), « gens du port »", "Porteños, \"people of the port\"")),
        ],
        "stats": [
            (("3,12 M", "3.12 M"), ("habitants (recensement 2022)", "inhabitants (2022 census)")),
            (("203 km²", "203 km²"), ("de superficie", "in area")),
            (("15", "15"), ("communes et 48 quartiers (barrios)", "communes and 48 neighbourhoods (barrios)")),
            (("1580", "1580"), ("seconde fondation, par Juan de Garay", "second founding, by Juan de Garay")),
            (("UTC−3", "UTC−3"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Buenos Aires ?", "Which region does Buenos Aires belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Argentine", "Argentina")),
                    (("Statut", "Status"), ("Ville autonome, au même rang qu'une province", "An autonomous city, on a par with a province")),
                    (("Agglomération", "Metropolitan area"), ("Le Grand Buenos Aires, qui déborde sur la province", "Greater Buenos Aires, which extends into the province")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Buenos Aires ?", "Who governs Buenos Aires?"), [
                ("p", ("Les habitants élisent un chef de gouvernement pour quatre ans et une législature de 60 membres.",
                       "Residents elect a Head of Government for four years and a 60-member legislature.")),
                ("kv", [
                    (("Chef du gouvernement", "Head of Government"), ("Jorge Macri (PRO), depuis décembre 2023", "Jorge Macri (PRO), since December 2023")),
                    (("Assemblée", "Council"), ("Législature de la ville", "City Legislature")),
                    (("Institutions nationales", "National institutions"), ("La Casa Rosada, siège de la présidence, et le Congrès", "The Casa Rosada, seat of the presidency, and Congress")),
                ]),
            ]),
            ("celebre", ("Pourquoi Buenos Aires est connue", "What Buenos Aires is known for"), [
                ("cards", [
                    (("Le tango", "Tango"), ("Né dans les quartiers populaires du Río de la Plata, il est inscrit au patrimoine immatériel de l'UNESCO depuis 2009.", "Born in the working-class districts of the Río de la Plata, it has been on UNESCO's intangible heritage list since 2009.")),
                    (("La place de Mai", "Plaza de Mayo"), ("Face à la Casa Rosada ; les Mères de la place de Mai y manifestent depuis 1977 pour les disparus de la dictature.", "Facing the Casa Rosada; the Mothers of the Plaza de Mayo have marched there since 1977 for those who disappeared under the dictatorship.")),
                    (("Le théâtre Colón", "Teatro Colón"), ("Opéra inauguré en 1908, réputé pour son acoustique.", "An opera house opened in 1908, renowned for its acoustics.")),
                    (("L'avenue 9 de Julio et l'Obélisque", "Avenida 9 de Julio and the Obelisk"), ("Une des avenues les plus larges du monde ; l'Obélisque date de 1936.", "One of the widest avenues in the world; the Obelisk dates from 1936.")),
                ]),
            ]),
            ("histoire", ("Le port du Río de la Plata", "The port of the Río de la Plata"), [
                ("steps", [
                    (("1536", "1536"), ("Première fondation", "First founding"), ("Pedro de Mendoza fonde un établissement, abandonné quelques années plus tard.", "Pedro de Mendoza founds a settlement, abandoned a few years later.")),
                    (("1580", "1580"), ("Seconde fondation", "Second founding"), ("Juan de Garay refonde la ville.", "Juan de Garay refounds the city.")),
                    (("1776", "1776"), ("Capitale d'une vice-royauté", "Capital of a viceroyalty"), ("Capitale de la vice-royauté du Río de la Plata.", "Capital of the Viceroyalty of the Río de la Plata.")),
                    (("1810", "1810"), ("La révolution de Mai", "The May Revolution"), ("Premier gouvernement autonome, prélude à l'indépendance de 1816.", "First self-governing junta, prelude to independence in 1816.")),
                    (("1880", "1880"), ("Capitale fédérale", "Federal capital"), ("La ville est séparée de la province et devient la capitale du pays.", "The city is separated from the province and becomes the national capital.")),
                    (("1994", "1994"), ("L'autonomie", "Autonomy"), ("La réforme constitutionnelle permet l'élection d'un chef de gouvernement.", "The constitutional reform allows a Head of Government to be elected.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Buenos Aires est le principal centre financier, commercial et culturel de l'Argentine, et son premier port.",
                       "Buenos Aires is Argentina's main financial, commercial and cultural centre, and its leading port.")),
            ]),
        ],
        "src": [W("Buenos_Aires"), W("Jorge_Macri")],
    },
    {
        "id": "delhi", "name": ("Delhi", "Delhi"), "slug": ("delhi", "delhi"), "region": AS, "local": "दिल्ली (Dillī)", "local_lang": "hi",
        "short": ("Territoire de la capitale de l'Inde, qui comprend New Delhi, siège du gouvernement.",
                  "India's capital territory, which includes New Delhi, the seat of government."),
        "country": "india", "iso": "356", "lat": 28.667, "lon": 77.217,
        "lead": ("Le territoire de la capitale nationale de Delhi abrite New Delhi, capitale de l'Inde depuis 1931. Ancienne capitale de sultanats et de l'Empire moghol, l'agglomération est l'une des plus peuplées du monde.",
                 "The National Capital Territory of Delhi contains New Delhi, India's capital since 1931. A former capital of sultanates and of the Mughal Empire, its urban area is one of the most populous in the world."),
        "facts": [(("Pays", "Country"), ("Inde", "India"))],
        "aka": [
            (("Nom officiel", "Official name"), ("Territoire de la capitale nationale de Delhi", "National Capital Territory of Delhi")),
            (("Ville moghole", "Mughal city"), ("Shahjahanabad, l'actuelle Vieille Delhi", "Shahjahanabad, today's Old Delhi")),
            (("Habitants", "Inhabitants"), ("les Delhiites", "Delhiites")),
        ],
        "stats": [
            (("16,8 M", "16.8 M"), ("habitants dans le territoire (recensement 2011)", "inhabitants in the territory (2011 census)")),
            (("1 484 km²", "1,484 km²"), ("de superficie", "in area")),
            (("70", "70"), ("députés à l'Assemblée législative", "members of the Legislative Assembly")),
            (("3", "3"), ("sites du patrimoine mondial de l'UNESCO", "UNESCO World Heritage Sites")),
            (("UTC+5:30", "UTC+5:30"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Delhi ?", "Which region does Delhi belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Inde", "India")),
                    (("Statut", "Status"), ("Territoire de l'Union doté d'une assemblée élue", "A union territory with an elected assembly")),
                    (("Capitale", "Capital"), ("New Delhi, à l'intérieur du territoire", "New Delhi, within the territory")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Delhi ?", "Who governs Delhi?"), [
                ("p", ("Les habitants élisent une Assemblée législative, dont la majorité forme le gouvernement dirigé par un ministre en chef. Mais la police, l'ordre public et le foncier relèvent du gouvernement de l'Union, représenté par un lieutenant-gouverneur nommé par la présidente de l'Inde.",
                       "Residents elect a Legislative Assembly, whose majority forms the government led by a Chief Minister. But the police, public order and land remain with the Union government, represented by a Lieutenant Governor appointed by the President of India.")),
                ("kv", [
                    (("Ministre en chef", "Chief Minister"), ("Rekha Gupta (BJP), depuis février 2025", "Rekha Gupta (BJP), since February 2025")),
                    (("Assemblée", "Assembly"), ("Assemblée législative de Delhi, 70 sièges", "Delhi Legislative Assembly, 70 seats")),
                    (("Institutions nationales", "National institutions"), ("Le Rashtrapati Bhavan, résidence présidentielle, et le Parlement", "Rashtrapati Bhavan, the presidential residence, and Parliament")),
                ]),
            ]),
            ("celebre", ("Pourquoi Delhi est connue", "What Delhi is known for"), [
                ("cards", [
                    (("Le Fort-Rouge", "The Red Fort"), ("Palais-forteresse de Shah Jahan, où le Premier ministre prononce le discours du jour de l'Indépendance.", "Shah Jahan's palace-fortress, where the prime minister gives the Independence Day speech.")),
                    (("Le Qutb Minar", "The Qutb Minar"), ("Minaret de 73 mètres commencé vers 1199.", "A 73-metre minaret begun around 1199.")),
                    (("Le tombeau d'Humayun", "Humayun's Tomb"), ("Mausolée moghol du XVIe siècle, modèle du Taj Mahal.", "A 16th-century Mughal mausoleum, a model for the Taj Mahal.")),
                    (("La porte de l'Inde", "India Gate"), ("Mémorial aux soldats indiens morts pendant la Première Guerre mondiale.", "A memorial to Indian soldiers who died in the First World War.")),
                ]),
            ]),
            ("histoire", ("Sept villes en une", "Seven cities in one"), [
                ("steps", [
                    (("1206", "1206"), ("Le sultanat de Delhi", "The Delhi Sultanate"), ("Delhi devient la capitale d'une succession de sultanats.", "Delhi becomes the capital of a succession of sultanates.")),
                    (("1639-1648", "1639-1648"), ("Shahjahanabad", "Shahjahanabad"), ("L'empereur moghol Shah Jahan bâtit une nouvelle capitale autour du Fort-Rouge.", "The Mughal emperor Shah Jahan builds a new capital around the Red Fort.")),
                    (("1857", "1857"), ("La révolte", "The rebellion"), ("La ville est au cœur du soulèvement contre la Compagnie des Indes.", "The city is at the heart of the uprising against the East India Company.")),
                    (("1911", "1911"), ("Capitale du Raj", "Capital of the Raj"), ("Les Britanniques transfèrent la capitale depuis Calcutta.", "The British move the capital from Calcutta.")),
                    (("1931", "1931"), ("New Delhi", "New Delhi"), ("Inauguration de la ville nouvelle d'Edwin Lutyens.", "Edwin Lutyens's new city is inaugurated.")),
                    (("1947", "1947"), ("L'indépendance", "Independence"), ("Capitale de l'Inde indépendante.", "Capital of independent India.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Delhi vit des services, du commerce et de l'administration. La pollution de l'air y atteint chaque hiver des niveaux parmi les plus élevés du monde.",
                       "Delhi lives from services, trade and administration. Every winter its air pollution reaches some of the highest levels in the world.")),
            ]),
        ],
        "src": [W("Delhi"), W("Rekha_Gupta")],
    },
    {
        "id": "seoul", "name": ("Séoul", "Seoul"), "slug": ("seoul", "seoul"), "region": AS, "local": "서울 (Seoul)", "local_lang": "ko",
        "short": ("Capitale de la Corée du Sud, à 50 kilomètres de la frontière avec le Nord.",
                  "Capital of South Korea, 50 kilometres from the border with the North."),
        "country": "south-korea", "iso": "410", "lat": 37.566, "lon": 126.978,
        "lead": ("Capitale de la Corée du Sud depuis 1948 et déjà capitale de la dynastie Joseon, Séoul s'étend sur les deux rives du fleuve Han. Avec sa région, elle concentre environ la moitié de la population du pays.",
                 "Capital of South Korea since 1948 and before that of the Joseon dynasty, Seoul spreads along both banks of the Han River. Together with its region, it is home to about half the country's population."),
        "facts": [(("Pays", "Country"), ("Corée du Sud", "South Korea"))],
        "aka": [
            (("Nom officiel", "Official name"), ("Ville spéciale de Séoul", "Seoul Special City")),
            (("Ancien nom", "Former name"), ("Hanyang, puis Hanseong sous les Joseon", "Hanyang, then Hanseong under the Joseon")),
            (("Habitants", "Inhabitants"), ("les Séoulites", "Seoulites")),
        ],
        "stats": [
            (("9,67 M", "9.67 M"), ("habitants (2020)", "inhabitants (2020)")),
            (("605 km²", "605 km²"), ("de superficie", "in area")),
            (("25", "25"), ("arrondissements (gu)", "districts (gu)")),
            (("1394", "1394"), ("capitale de la dynastie Joseon", "capital of the Joseon dynasty")),
            (("UTC+9", "UTC+9"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Séoul ?", "Which region does Seoul belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Corée du Sud", "South Korea")),
                    (("Statut", "Status"), ("Ville spéciale, au rang d'une province", "Special city, ranked as a province")),
                    (("Entourée par", "Surrounded by"), ("La province de Gyeonggi", "Gyeonggi Province")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Séoul ?", "Who governs Seoul?"), [
                ("p", ("Le maire et le conseil métropolitain sont élus au suffrage direct pour quatre ans, lors des élections locales nationales.",
                       "The mayor and the metropolitan council are directly elected for four years, in the nationwide local elections.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Oh Se-hoon (Parti du pouvoir au peuple), en fonction depuis avril 2021 selon Wikipédia", "Oh Se-hoon (People Power Party), in office since April 2021 according to Wikipedia")),
                    (("Assemblée", "Council"), ("Conseil métropolitain de Séoul", "Seoul Metropolitan Council")),
                    (("Institutions nationales", "National institutions"), ("La présidence, l'Assemblée nationale et la Cour constitutionnelle", "The presidency, the National Assembly and the Constitutional Court")),
                ]),
            ]),
            ("celebre", ("Pourquoi Séoul est connue", "What Seoul is known for"), [
                ("cards", [
                    (("Les palais royaux", "Royal palaces"), ("Gyeongbokgung, construit en 1395, et Changdeokgung, inscrit au patrimoine mondial de l'UNESCO en 1997.", "Gyeongbokgung, built in 1395, and Changdeokgung, a UNESCO World Heritage Site since 1997.")),
                    (("Le sanctuaire de Jongmyo", "Jongmyo Shrine"), ("Dédié aux rois Joseon, inscrit à l'UNESCO en 1995.", "Dedicated to the Joseon kings, listed by UNESCO in 1995.")),
                    (("Le Cheonggyecheon", "Cheonggyecheon"), ("Une rivière recouverte par une autoroute, rendue à la ville en 2005.", "A stream covered by an expressway, restored to the city in 2005.")),
                    (("La culture pop", "Pop culture"), ("Séoul est au cœur de la vague coréenne : K-pop, séries et cinéma.", "Seoul is at the heart of the Korean Wave: K-pop, TV series and cinema.")),
                ]),
            ]),
            ("histoire", ("Six siècles de capitale", "Six centuries as a capital"), [
                ("steps", [
                    (("1394", "1394"), ("Capitale des Joseon", "Joseon capital"), ("Le roi Taejo installe sa capitale à Hanyang.", "King Taejo sets up his capital at Hanyang.")),
                    (("1910-1945", "1910-1945"), ("La colonisation japonaise", "Japanese colonial rule"), ("La ville, appelée Keijō, est le siège du gouvernement colonial.", "The city, called Keijō, is the seat of the colonial government.")),
                    (("1948", "1948"), ("Capitale de la République", "Capital of the Republic"), ("Séoul devient la capitale de la République de Corée.", "Seoul becomes the capital of the Republic of Korea.")),
                    (("1950-1953", "1950-1953"), ("La guerre de Corée", "The Korean War"), ("La ville change quatre fois de mains et est en grande partie détruite.", "The city changes hands four times and is largely destroyed.")),
                    (("1988", "1988"), ("Jeux olympiques", "Olympic Games"), ("Les Jeux d'été marquent l'essor du pays.", "The Summer Games mark the country's rise.")),
                    (("2024", "2024"), ("La loi martiale", "Martial law"), ("Le 3 décembre, les députés réunis à l'Assemblée nationale votent la levée de la loi martiale décrétée par le président Yoon Suk Yeol.", "On 3 December, MPs gathered at the National Assembly vote to lift the martial law declared by President Yoon Suk Yeol.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Séoul accueille les sièges de la plupart des grands groupes coréens et une grande part de l'industrie des technologies, des médias et de la finance.",
                       "Seoul hosts the headquarters of most of Korea's major conglomerates and a large share of its technology, media and finance industries.")),
            ]),
        ],
        "src": [W("Seoul"), W("Mayor_of_Seoul")],
    },
    {
        "id": "teheran", "name": ("Téhéran", "Tehran"), "slug": ("teheran", "tehran"), "region": ME, "local": "تهران (Tehrân)", "local_lang": "fa",
        "short": ("Capitale de l'Iran depuis 1786, au pied des monts Elbourz.",
                  "Capital of Iran since 1786, at the foot of the Alborz mountains."),
        "country": "iran", "iso": "364", "lat": 35.689, "lon": 51.390,
        "lead": ("Capitale de l'Iran depuis la dynastie Qadjar, Téhéran est la plus grande ville du pays et de l'Asie occidentale. Elle s'étage entre 1 100 et 1 800 mètres d'altitude, au pied des monts Elbourz.",
                 "Capital of Iran since the Qajar dynasty, Tehran is the country's largest city and the largest in Western Asia. It rises from 1,100 to 1,800 metres in altitude, at the foot of the Alborz mountains."),
        "facts": [(("Pays", "Country"), ("Iran", "Iran"))],
        "aka": [
            (("Nom persan", "Persian name"), ("تهران (Tehrân)", "تهران (Tehrân)")),
            (("Habitants", "Inhabitants"), ("les Téhéranais", "Tehranis")),
        ],
        "stats": [
            (("8,69 M", "8.69 M"), ("habitants (recensement 2016)", "inhabitants (2016 census)")),
            (("22", "22"), ("districts municipaux", "municipal districts")),
            (("1786", "1786"), ("capitale du pays", "capital of the country")),
            (("UTC+3:30", "UTC+3:30"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Téhéran ?", "Which region does Tehran belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Iran", "Iran")),
                    (("Province", "Province"), ("Chef-lieu de la province de Téhéran", "Capital of Tehran Province")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Téhéran ?", "Who governs Tehran?"), [
                ("p", ("Les habitants élisent le conseil municipal, qui choisit le maire ; sa nomination doit être confirmée par le ministère de l'Intérieur.",
                       "Residents elect the city council, which chooses the mayor; the appointment must be confirmed by the Interior Ministry.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Alireza Zakani, depuis septembre 2021", "Alireza Zakani, since September 2021")),
                    (("Assemblée", "Council"), ("Conseil islamique de la ville de Téhéran", "Islamic City Council of Tehran")),
                    (("Institutions nationales", "National institutions"), ("Le Guide suprême, la présidence et le Parlement (Majlis)", "The Supreme Leader, the presidency and parliament (Majlis)")),
                ]),
            ]),
            ("celebre", ("Pourquoi Téhéran est connue", "What Tehran is known for"), [
                ("cards", [
                    (("La tour Azadi", "Azadi Tower"), ("Inaugurée en 1971 pour les 2 500 ans de l'Empire perse, rebaptisée « Liberté » après 1979.", "Opened in 1971 for the 2,500th anniversary of the Persian Empire, renamed \"Freedom\" after 1979.")),
                    (("Le palais du Golestan", "Golestan Palace"), ("Palais des Qadjar, inscrit au patrimoine mondial de l'UNESCO en 2013.", "The Qajar palace, a UNESCO World Heritage Site since 2013.")),
                    (("Le Grand Bazar", "The Grand Bazaar"), ("Centre historique du commerce ; ses marchands ont pesé dans les révolutions de 1906 et 1979.", "The historic centre of trade; its merchants played a role in the 1906 and 1979 revolutions.")),
                    (("La tour Milad", "Milad Tower"), ("Tour de télécommunications de 435 mètres, achevée en 2007.", "A 435-metre telecommunications tower, completed in 2007.")),
                ]),
            ]),
            ("histoire", ("Une capitale récente", "A recent capital"), [
                ("steps", [
                    (("1786", "1786"), ("Capitale des Qadjar", "Qajar capital"), ("Agha Mohammad Khan fait de Téhéran sa capitale.", "Agha Mohammad Khan makes Tehran his capital.")),
                    (("1906", "1906"), ("La révolution constitutionnelle", "The Constitutional Revolution"), ("Naissance du premier Parlement iranien.", "Iran's first parliament is born.")),
                    (("1943", "1943"), ("La conférence de Téhéran", "The Tehran Conference"), ("Roosevelt, Churchill et Staline s'y rencontrent.", "Roosevelt, Churchill and Stalin meet there.")),
                    (("1979", "1979"), ("La révolution islamique", "The Islamic Revolution"), ("Chute du chah ; en novembre, des étudiants prennent en otages des diplomates de l'ambassade américaine.", "The shah falls; in November, students take diplomats at the US embassy hostage.")),
                    (("2025", "2025"), ("La guerre des douze jours", "The Twelve-Day War"), ("En juin, la ville est frappée par l'aviation israélienne.", "In June, the city is struck by Israeli aircraft.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Téhéran concentre l'administration, l'industrie et les services du pays. La ville souffre de la pollution de l'air et d'une grave pénurie d'eau, aggravée par la sécheresse.",
                       "Tehran concentrates the country's administration, industry and services. The city suffers from air pollution and a severe water shortage, made worse by drought.")),
            ]),
        ],
        "src": [W("Tehran"), W("Alireza_Zakani")],
    },
    {
        "id": "kinshasa", "name": ("Kinshasa", "Kinshasa"), "slug": ("kinshasa", "kinshasa"), "region": AF, "local": "",
        "short": ("Capitale de la RD Congo sur le fleuve Congo, face à Brazzaville, l'une des plus grandes villes d'Afrique.",
                  "Capital of DR Congo on the Congo River, facing Brazzaville, one of Africa's largest cities."),
        "country": "drc", "iso": "180", "lat": -4.322, "lon": 15.312,
        "lead": ("Capitale de la République démocratique du Congo, Kinshasa fait face à Brazzaville, capitale de la République du Congo, de l'autre côté du fleuve : ce sont les deux capitales les plus proches du monde après Rome et le Vatican. Selon plusieurs estimations, c'est la plus grande ville francophone du monde.",
                 "The capital of the Democratic Republic of the Congo, Kinshasa faces Brazzaville, the capital of the Republic of the Congo, across the river: they are the two closest capitals in the world after Rome and the Vatican. According to several estimates, it is the largest French-speaking city in the world."),
        "facts": [(("Pays", "Country"), ("RD Congo", "DR Congo"))],
        "aka": [
            (("Ancien nom", "Former name"), ("Léopoldville, jusqu'en 1966", "Léopoldville, until 1966")),
            (("Surnom", "Nickname"), ("« Kin la belle »", "\"Kin la belle\" (Kin the beautiful)")),
            (("Habitants", "Inhabitants"), ("les Kinois", "Kinois")),
        ],
        "stats": [
            (("14,6 M", "14.6 M"), ("habitants (estimation 2020)", "inhabitants (2020 estimate)")),
            (("9 965 km²", "9,965 km²"), ("de superficie", "in area")),
            (("24", "24"), ("communes", "communes")),
            (("1881", "1881"), ("fondation du poste de Léopoldville", "Léopoldville outpost founded")),
            (("UTC+1", "UTC+1"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Kinshasa ?", "Which region does Kinshasa belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("République démocratique du Congo", "Democratic Republic of the Congo")),
                    (("Statut", "Status"), ("Ville-province, l'une des 26 provinces", "City-province, one of the 26 provinces")),
                    (("En face", "Opposite"), ("Brazzaville, sur l'autre rive du fleuve Congo", "Brazzaville, on the other bank of the Congo River")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Kinshasa ?", "Who governs Kinshasa?"), [
                ("p", ("L'Assemblée provinciale, élue par les habitants, désigne le gouverneur. Chaque commune a son bourgmestre.",
                       "The Provincial Assembly, elected by residents, chooses the governor. Each commune has its own burgomaster.")),
                ("kv", [
                    (("Gouverneur", "Governor"), ("Daniel Bumba Lubaki, depuis le 21 juin 2024", "Daniel Bumba Lubaki, since 21 June 2024")),
                    (("Assemblée", "Council"), ("Assemblée provinciale de Kinshasa", "Provincial Assembly of Kinshasa")),
                    (("Institutions nationales", "National institutions"), ("La présidence, le Parlement et le gouvernement", "The presidency, parliament and the government")),
                ]),
            ]),
            ("celebre", ("Pourquoi Kinshasa est connue", "What Kinshasa is known for"), [
                ("cards", [
                    (("La rumba", "Rumba"), ("La rumba congolaise est inscrite au patrimoine immatériel de l'UNESCO depuis 2021, avec Brazzaville.", "Congolese rumba has been on UNESCO's intangible heritage list since 2021, jointly with Brazzaville.")),
                    (("La sape", "La sape"), ("Le mouvement des sapeurs, élégants en costumes colorés.", "The sapeurs movement, dandies in colourful suits.")),
                    (("Le combat du siècle", "The Rumble in the Jungle"), ("En 1974, Mohamed Ali y bat George Foreman.", "In 1974, Muhammad Ali defeats George Foreman there.")),
                    (("Le fleuve", "The river"), ("Les rapides du fleuve Congo, juste en aval, empêchent la navigation vers l'océan.", "The Congo River rapids, just downstream, block navigation to the ocean.")),
                ]),
            ]),
            ("histoire", ("De Léopoldville à Kinshasa", "From Léopoldville to Kinshasa"), [
                ("steps", [
                    (("1881", "1881"), ("Léopoldville", "Léopoldville"), ("Henry Morton Stanley fonde un poste près du village de Kinshasa, au nom du roi des Belges Léopold II.", "Henry Morton Stanley founds an outpost near the village of Kinshasa, on behalf of King Leopold II of Belgium.")),
                    (("1923", "1923"), ("Capitale coloniale", "Colonial capital"), ("La ville est désignée capitale du Congo belge, à la place de Boma.", "The city is named capital of the Belgian Congo, in place of Boma.")),
                    (("1960", "1960"), ("L'indépendance", "Independence"), ("Le 30 juin, capitale du Congo indépendant.", "On 30 June, capital of the independent Congo.")),
                    (("1966", "1966"), ("Kinshasa", "Kinshasa"), ("Mobutu rebaptise la ville.", "Mobutu renames the city.")),
                    (("1997", "1997"), ("Chute de Mobutu", "Mobutu's fall"), ("Les troupes de Laurent-Désiré Kabila entrent dans la ville.", "Laurent-Désiré Kabila's troops enter the city.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Kinshasa concentre l'administration et le commerce du pays ; une grande partie des habitants vit de l'économie informelle. La croissance rapide de la ville dépasse ses réseaux d'eau, d'électricité et de transport.",
                       "Kinshasa concentrates the country's administration and trade; many residents live from the informal economy. The city's rapid growth outpaces its water, power and transport networks.")),
            ]),
        ],
        "src": [W("Kinshasa")],
    },
    {
        "id": "sydney", "name": ("Sydney", "Sydney"), "slug": ("sydney", "sydney"), "region": AS, "local": "",
        "short": ("Plus grande ville d'Australie, capitale de la Nouvelle-Galles du Sud, autour de sa rade et de son opéra.",
                  "Australia's largest city, capital of New South Wales, built around its harbour and opera house."),
        "country": "australia", "iso": "036", "lat": -33.868, "lon": 151.210,
        "lead": ("Plus grande ville d'Australie, Sydney est la capitale de l'État de Nouvelle-Galles du Sud, mais pas du pays : Canberra a été créée pour départager Sydney et Melbourne. La première colonie britannique d'Australie y a été fondée en 1788, sur les terres des Gadigal.",
                 "Australia's largest city, Sydney is the capital of the state of New South Wales, but not of the country: Canberra was created to settle the rivalry between Sydney and Melbourne. Australia's first British colony was founded there in 1788, on Gadigal land."),
        "facts": [(("Pays", "Country"), ("Australie", "Australia"))],
        "aka": [
            (("Nom aborigène", "Aboriginal name"), ("Warrane, nom de la crique de Sydney Cove", "Warrane, the name of Sydney Cove")),
            (("Habitants", "Inhabitants"), ("les Sydneysiders", "Sydneysiders")),
        ],
        "stats": [
            (("5,45 M", "5.45 M"), ("habitants dans le Grand Sydney (2023)", "inhabitants in Greater Sydney (2023)")),
            (("12 145 km²", "12,145 km²"), ("de superficie (Grand Sydney)", "in area (Greater Sydney)")),
            (("1788", "1788"), ("arrivée de la Première Flotte", "arrival of the First Fleet")),
            (("2000", "2000"), ("Jeux olympiques d'été", "Summer Olympics")),
            (("UTC+10", "UTC+10"), ("fuseau horaire (UTC+11 en été)", "time zone (UTC+11 in summer)")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Sydney ?", "Which region does Sydney belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Australie", "Australia")),
                    (("État", "State"), ("Nouvelle-Galles du Sud, dont Sydney est la capitale", "New South Wales, of which Sydney is the capital")),
                    (("Organisation", "Structure"), ("Une trentaine de collectivités locales, dont la Ville de Sydney au centre", "Some thirty local councils, including the City of Sydney in the centre")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Sydney ?", "Who governs Sydney?"), [
                ("p", ("Il n'y a pas de gouvernement unique pour l'agglomération : les transports, la santé, l'éducation et la police relèvent de l'État de Nouvelle-Galles du Sud, et les services locaux d'une trentaine de conseils. La Ville de Sydney, au centre, élit son lord-maire.",
                       "There is no single government for the metropolitan area: transport, health, education and police belong to the state of New South Wales, and local services to some thirty councils. The City of Sydney, in the centre, elects its Lord Mayor.")),
                ("kv", [
                    (("Gouvernement de l'État", "State government"), ("Premier ministre de Nouvelle-Galles du Sud : Chris Minns (travailliste), depuis mars 2023", "Premier of New South Wales: Chris Minns (Labor), since March 2023")),
                    (("Lord-maire de la Ville de Sydney", "Lord Mayor of the City of Sydney"), ("Clover Moore, depuis 2004", "Clover Moore, since 2004")),
                    (("Parlement de l'État", "State parliament"), ("Parlement de Nouvelle-Galles du Sud, sur Macquarie Street", "Parliament of New South Wales, on Macquarie Street")),
                ]),
            ]),
            ("celebre", ("Pourquoi Sydney est connue", "What Sydney is known for"), [
                ("cards", [
                    (("L'Opéra", "The Opera House"), ("Conçu par l'architecte danois Jørn Utzon, inauguré en 1973, inscrit au patrimoine mondial de l'UNESCO en 2007.", "Designed by Danish architect Jørn Utzon, opened in 1973, a UNESCO World Heritage Site since 2007.")),
                    (("Le Harbour Bridge", "The Harbour Bridge"), ("Le pont en arc d'acier, ouvert en 1932, surnommé « le Cintre ».", "The steel arch bridge, opened in 1932, nicknamed \"the Coathanger\".")),
                    (("Bondi Beach", "Bondi Beach"), ("La plage la plus célèbre du pays, à 7 kilomètres du centre.", "The country's most famous beach, 7 kilometres from the centre.")),
                    (("Le Nouvel An", "New Year's Eve"), ("Les feux d'artifice sur la rade sont parmi les premiers à célébrer la nouvelle année dans le monde.", "The fireworks over the harbour are among the first in the world to mark the new year.")),
                ]),
            ]),
            ("histoire", ("Des Gadigal à la métropole", "From the Gadigal to a metropolis"), [
                ("steps", [
                    (("Avant 1788", "Before 1788"), ("Les Eora", "The Eora"), ("Les peuples aborigènes vivent sur ces terres depuis des dizaines de milliers d'années.", "Aboriginal peoples have lived on this land for tens of thousands of years.")),
                    (("1770", "1770"), ("James Cook", "James Cook"), ("L'explorateur britannique aborde à Botany Bay.", "The British explorer lands at Botany Bay.")),
                    (("1788", "1788"), ("La Première Flotte", "The First Fleet"), ("Le 26 janvier, Arthur Phillip fonde une colonie pénitentiaire à Sydney Cove.", "On 26 January, Arthur Phillip founds a penal colony at Sydney Cove.")),
                    (("1901", "1901"), ("La Fédération", "Federation"), ("Sydney devient capitale d'un État de l'Australie fédérée.", "Sydney becomes the capital of a state of federated Australia.")),
                    (("1932", "1932"), ("Le pont", "The bridge"), ("Ouverture du Harbour Bridge.", "The Harbour Bridge opens.")),
                    (("2000", "2000"), ("Jeux olympiques", "Olympic Games"), ("Sydney accueille les Jeux d'été.", "Sydney hosts the Summer Games.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Sydney est le premier centre financier d'Australie et sa principale porte d'entrée touristique. Le coût du logement y est parmi les plus élevés du monde par rapport aux revenus.",
                       "Sydney is Australia's leading financial centre and its main tourist gateway. Housing costs are among the highest in the world relative to incomes.")),
            ]),
        ],
        "src": [W("Sydney"), W("Lord_Mayor_of_Sydney")],
    },
]

# Photos : ajoutées quand c_villes_photos.PH et _PHOTOS2 les connaissent.
_PHOTOS2 = {
    'berlin': (('Berlin vue depuis la colonne de la Victoire (2012)', 'Berlin seen from the Victory Column (2012)'), 'Thomas Wolf, www.foto-tw.de', 'CC BY-SA 3.0'),
    'moscou': (('La place Rouge et la cathédrale Saint-Basile', "Red Square and St Basil's Cathedral"), 'U.S. Department of State', ('domaine public', 'public domain')),
    'washington': (('Vue aérienne de la Maison-Blanche et du centre', 'Aerial view of the White House and downtown'), 'Carol M. Highsmith', ('domaine public', 'public domain')),
    'mexico': (('Mexico vue du ciel (2018)', 'Mexico City from the air (2018)'), 'Gobierno CDMX', ('domaine public (CC0)', 'public domain (CC0)')),
    'buenos-aires': (('La place du Congrès vue du ciel (2025)', 'Congress Square from the air (2025)'), 'ProtoplasmaKid', 'CC BY-SA 4.0'),
    'delhi': (('Les remparts du Fort-Rouge (2016)', 'The walls of the Red Fort (2016)'), 'A.Savin', 'Licence Art Libre'),
    'seoul': (('Le palais Deoksugung en automne (2017)', 'Deoksugung Palace in autumn (2017)'), '라성민', 'CC BY-SA 3.0'),
    'teheran': (('Le nord de Téhéran vu de la tour Milad', 'North Tehran seen from Milad Tower'), 'Amir Pashaei', 'CC BY-SA 4.0'),
    'kinshasa': (("Kinshasa vue d'un hôtel du centre (2019)", 'Kinshasa seen from a hotel in the centre (2019)'), 'Garcia-Pavilion', 'CC BY-SA 4.0'),
    'sydney': (('Sydney, sa rade et son opéra (2006)', 'Sydney, its harbour and opera house (2006)'), 'W. Bulach', 'CC BY-SA 4.0'),
}
from c_villes_monde import P  # noqa: E402
from c_villes_photos import PH as _PH  # noqa: E402
for _c in MORE2:
    if _c["id"] in _PHOTOS2 and _c["id"] in _PH:
        _a, _cr, _l = _PHOTOS2[_c["id"]]
        _c["photo"] = P(_c["id"], _a, _cr, _l, _PH[_c["id"]]["file"])
