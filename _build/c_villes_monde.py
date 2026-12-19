# Fiches des grandes villes (suite de c_villes.py). Même format que la fiche d'Alep.
# Faits tirés des articles Wikipédia (anglais) cités sous chaque fiche, consultés le 19 décembre 2026.

EU = (("europe", "europe"), ("Europe", "Europe"))
AM = (("ameriques", "americas"), ("Amériques", "Americas"))
AS = (("asie-oceanie", "asia-oceania"), ("Asie et Océanie", "Asia and Oceania"))
AF = (("afrique", "africa"), ("Afrique", "Africa"))


def W(title):
    return ("Wikipedia : " + title.replace("_", " "), "https://en.wikipedia.org/wiki/" + title)


def P(key, alt, credit, lic, page_file):
    from c_villes_photos import PH
    d = PH[key]
    return {"src": d["src"], "w": d["w"], "h": d["h"], "alt": alt, "credit": credit, "lic": lic,
            "page": "https://commons.wikimedia.org/wiki/File:" + page_file}


MORE = [
    {
        "id": "paris", "name": ("Paris", "Paris"), "slug": ("paris", "paris"), "region": EU, "local": "",
        "short": ("Capitale de la France, première aire urbaine de l'Union européenne et grande ville de musées.",
                  "Capital of France, the largest metropolitan area in the European Union and a great city of museums."),
        "country": "france", "iso": "250", "lat": 48.857, "lon": 2.352, "lab": [10, 20],
        "lead": ("Capitale et plus grande ville de France, Paris est située sur la Seine, au centre de la région Île-de-France. Son aire urbaine est la plus peuplée de l'Union européenne.",
                 "The capital and largest city of France, Paris lies on the Seine, in the centre of the Île-de-France region. Its metropolitan area is the most populous in the European Union."),
        "facts": [(("Pays", "Country"), ("France", "France"))],
        "aka": [
            (("Surnom", "Nickname"), ("la Ville Lumière, pour son rôle au siècle des Lumières", "the City of Light, for its role in the Age of Enlightenment")),
            (("Nom antique", "Ancient name"), ("Lutèce, puis Parisius à la fin de l'Empire romain", "Lutetia, then Parisius at the end of the Roman Empire")),
            (("Habitants", "Inhabitants"), ("les Parisiens et les Parisiennes", "Parisians")),
        ],
        "stats": [
            (("≈ 2,05 M", "≈ 2.05 M"), ("habitants dans la ville", "inhabitants in the city")),
            (("13,3 M", "13.3 M"), ("habitants dans l'aire urbaine (2023)", "in the metropolitan area (2023)")),
            (("105 km²", "105 km²"), ("de superficie", "in area")),
            (("20", "20"), ("arrondissements", "arrondissements")),
            (("3", "3"), ("Jeux olympiques d'été (1900, 1924, 2024)", "Summer Olympics (1900, 1924, 2024)")),
            (("UTC+1", "UTC+1"), ("fuseau horaire (UTC+2 en été)", "time zone (UTC+2 in summer)")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Paris ?", "Which region does Paris belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("France", "France")),
                    (("Région", "Region"), ("Île-de-France, dont Paris est le chef-lieu", "Île-de-France, of which Paris is the capital")),
                    (("Statut", "Status"), ("Commune et département à la fois, divisée en 20 arrondissements", "Both a commune and a département, divided into 20 arrondissements")),
                    (("Intercommunalité", "Metropolitan body"), ("Métropole du Grand Paris, créée en janvier 2016", "Métropole du Grand Paris, created in January 2016")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Paris ?", "Who governs Paris?"), [
                ("p", ("Le maire de Paris est élu indirectement : les Parisiens élisent le Conseil de Paris, qui désigne ensuite le maire. La sécurité de la ville dépend surtout de la préfecture de police, qui relève du ministère de l'Intérieur.",
                       "The Mayor of Paris is elected indirectly: Parisians elect the Council of Paris, which then chooses the mayor. Security in the city is mainly the responsibility of the Prefecture of Police, part of the Ministry of the Interior.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Emmanuel Grégoire (Parti socialiste), élu en 2026", "Emmanuel Grégoire (Socialist Party), elected in 2026")),
                    (("Assemblée", "Council"), ("Conseil de Paris", "Council of Paris")),
                    (("Institutions nationales", "National institutions"), ("Le président de la République, l'Assemblée nationale, le Sénat et les plus hautes juridictions siègent à Paris", "The President, the National Assembly, the Senate and the highest courts sit in Paris")),
                ]),
            ]),
            ("celebre", ("Pourquoi Paris est connue", "What Paris is known for"), [
                ("cards", [
                    (("Les musées", "Museums"), ("Le Louvre est le plus grand musée du monde et le plus visité. Le musée d'Orsay et l'Orangerie sont réputés pour l'impressionnisme.", "The Louvre is the largest and most visited museum in the world. The Musée d'Orsay and the Orangerie are known for Impressionism.")),
                    (("La tour Eiffel", "The Eiffel Tower"), ("Construite pour l'Exposition universelle de 1889, qui marquait le centenaire de la Révolution française.", "Built for the 1889 World's Fair, which marked the centenary of the French Revolution.")),
                    (("Les bords de Seine", "The banks of the Seine"), ("Une partie des rives de la Seine est inscrite au patrimoine mondial de l'UNESCO.", "Part of the banks of the Seine is a UNESCO World Heritage Site.")),
                    (("Le métro", "The Métro"), ("Sa première ligne a ouvert pour l'Exposition universelle de 1900 ; ses entrées Art nouveau sont devenues un symbole de la ville.", "Its first line opened for the 1900 World's Fair; its Art Nouveau entrances have become a symbol of the city.")),
                    (("Les organisations internationales", "International organisations"), ("Paris accueille notamment l'UNESCO, l'OCDE, l'Agence internationale de l'énergie et l'Agence spatiale européenne.", "Paris hosts UNESCO, the OECD, the International Energy Agency and the European Space Agency, among others.")),
                    (("L'Accord de Paris", "The Paris Agreement"), ("L'accord sur le climat porte le nom de la ville, où il a été négocié ; il a été signé par 196 États en avril 2016.", "The climate agreement is named after the city, where it was negotiated; it was signed by 196 states in April 2016.")),
                ]),
            ]),
            ("histoire", ("Une histoire de plus de deux mille ans", "More than two thousand years of history"), [
                ("steps", [
                    (("IIIe siècle av. J.-C.", "3rd century BC"), ("Les Parisii", "The Parisii"), ("Le peuple gaulois des Parisii s'installe dans la région.", "The Gallic Parisii people settle in the area.")),
                    (("52 av. J.-C.", "52 BC"), ("Conquête romaine", "Roman conquest"), ("Jules César conquiert le bassin parisien ; une ville romaine se développe sur la rive gauche.", "Julius Caesar conquers the Paris Basin; a Roman town grows on the Left Bank.")),
                    (("508", "508"), ("Capitale de Clovis", "Clovis's capital"), ("Clovis, premier roi mérovingien, fait de Paris sa capitale.", "Clovis, the first Merovingian king, makes Paris his capital.")),
                    (("1328", "1328"), ("Plus grande ville d'Europe", "Largest city in Europe"), ("Avec 200 000 habitants, Paris est la ville la plus peuplée d'Europe.", "With 200,000 inhabitants, Paris is the most populous city in Europe.")),
                    (("1789", "1789"), ("La Révolution", "The Revolution"), ("Paris est au centre de la Révolution française.", "Paris is at the centre of the French Revolution.")),
                    (("1940-1944", "1940–1944"), ("L'Occupation", "The Occupation"), ("L'armée allemande entre dans Paris le 14 juin 1940 ; la ville est libérée en août 1944.", "The German army enters Paris on 14 June 1940; the city is liberated in August 1944.")),
                    (("2024", "2024"), ("Jeux olympiques", "Olympic Games"), ("Paris accueille les Jeux olympiques d'été pour la troisième fois.", "Paris hosts the Summer Olympics for the third time.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("L'économie parisienne repose surtout sur les services et le commerce. Paris est aussi un grand carrefour ferroviaire, autoroutier et aérien : en 2024, l'aéroport Charles-de-Gaulle était le plus fréquenté de l'Union européenne.",
                       "The Paris economy is based mainly on services and trade. Paris is also a major rail, motorway and air hub: in 2024, Charles de Gaulle Airport was the busiest in the European Union.")),
            ]),
        ],
        "src": [W("Paris"), W("Mayor_of_Paris")],
    },
    {
        "id": "londres", "name": ("Londres", "London"), "slug": ("londres", "london"), "region": EU, "local": "",
        "short": ("Capitale du Royaume-Uni, grand centre financier mondial installé sur la Tamise depuis l'époque romaine.",
                  "Capital of the United Kingdom, a leading world financial centre on the Thames since Roman times."),
        "country": "uk", "iso": "826", "lat": 51.507, "lon": -0.128,
        "lead": ("Capitale et plus grande ville de l'Angleterre et du Royaume-Uni, Londres s'étend sur la Tamise. Fondée par les Romains, elle est aujourd'hui l'un des principaux centres financiers du monde.",
                 "The capital and largest city of England and the United Kingdom, London stands on the River Thames. Founded by the Romans, it is today one of the world's main financial centres."),
        "facts": [(("Pays", "Country"), ("Royaume-Uni", "United Kingdom"))],
        "aka": [
            (("Nom antique", "Ancient name"), ("Londinium, fondée par les Romains", "Londinium, founded by the Romans")),
            (("Habitants", "Inhabitants"), ("les Londoniens", "Londoners")),
        ],
        "stats": [
            (("9,8 M", "9.8 M"), ("habitants dans le Grand Londres (2025)", "inhabitants in Greater London (2025)")),
            (("15,4 M", "15.4 M"), ("habitants dans l'aire métropolitaine", "in the metropolitan area")),
            (("≈ 2 000 ans", "≈ 2,000 years"), ("d'histoire", "of history")),
            (("300+", "300+"), ("langues parlées", "languages spoken")),
            (("50+", "50+"), ("universités et écoles supérieures", "universities and colleges")),
            (("UTC+0", "UTC+0"), ("fuseau horaire (UTC+1 en été)", "time zone (UTC+1 in summer)")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Londres ?", "Which region does London belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Royaume-Uni", "United Kingdom")),
                    (("Nation", "Nation"), ("Angleterre", "England")),
                    (("Région", "Region"), ("Grand Londres, au sud-est de l'Angleterre", "Greater London, in south-east England")),
                    (("Cœur historique", "Historic core"), ("La Cité de Londres, qui a gardé ses limites médiévales", "The City of London, which has kept its medieval boundaries")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Londres ?", "Who governs London?"), [
                ("p", ("Depuis 2000, le Grand Londres est dirigé par la Greater London Authority, composée d'un maire élu et de l'Assemblée de Londres. Les services de proximité dépendent de 33 autorités locales, dont la Cité de Londres.",
                       "Since 2000, Greater London has been run by the Greater London Authority, made up of an elected mayor and the London Assembly. Local services are provided by 33 local authorities, including the City of London.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Sadiq Khan (Parti travailliste)", "Sadiq Khan (Labour Party)")),
                    (("Institutions nationales", "National institutions"), ("Le gouvernement et le Parlement siègent à Westminster depuis des siècles", "The government and Parliament have sat in Westminster for centuries")),
                ]),
            ]),
            ("celebre", ("Pourquoi Londres est connue", "What London is known for"), [
                ("cards", [
                    (("Les monuments", "Landmarks"), ("La Tour de Londres, l'abbaye de Westminster, le palais de Buckingham, la cathédrale Saint-Paul et Tower Bridge.", "The Tower of London, Westminster Abbey, Buckingham Palace, St Paul's Cathedral and Tower Bridge.")),
                    (("Greenwich", "Greenwich"), ("L'Observatoire royal de Greenwich définit le méridien d'origine (longitude 0°) et l'heure de Greenwich.", "The Royal Observatory in Greenwich defines the Prime Meridian (0° longitude) and Greenwich Mean Time.")),
                    (("Le métro", "The Underground"), ("Le métro de Londres est le plus ancien réseau de transport rapide du monde.", "The London Underground is the world's oldest rapid transit system.")),
                    (("La finance", "Finance"), ("La Cité de Londres et Canary Wharf forment l'un des plus grands centres financiers du monde. La Banque d'Angleterre date de 1694.", "The City of London and Canary Wharf form one of the world's largest financial centres. The Bank of England dates from 1694.")),
                    (("Les musées", "Museums"), ("British Museum, National Gallery, musée d'Histoire naturelle et Tate Modern, entre autres.", "The British Museum, the National Gallery, the Natural History Museum and Tate Modern, among others.")),
                ]),
            ]),
            ("histoire", ("Deux mille ans d'histoire", "Two thousand years of history"), [
                ("steps", [
                    (("Vers 47", "c. 47"), ("Londinium", "Londinium"), ("Les Romains fondent la ville quatre ans après leur invasion de la Bretagne.", "The Romans found the city four years after invading Britain.")),
                    (("886", "886"), ("Refondation", "Refoundation"), ("Selon la Chronique anglo-saxonne, le roi Alfred « refonde » Londres.", "According to the Anglo-Saxon Chronicle, King Alfred \u201crefounds\u201d London.")),
                    (("1066", "1066"), ("Guillaume le Conquérant", "William the Conqueror"), ("Il est couronné roi d'Angleterre à l'abbaye de Westminster le jour de Noël.", "He is crowned King of England in Westminster Abbey on Christmas Day.")),
                    (("1666", "1666"), ("Le grand incendie", "The Great Fire"), ("Un incendie détruit une grande partie de la ville ; la cathédrale Saint-Paul de Christopher Wren est achevée en 1710.", "A fire destroys much of the city; Christopher Wren's St Paul's Cathedral is completed in 1710.")),
                    (("XIXe siècle", "19th century"), ("Plus grande ville du monde", "Largest city in the world"), ("La révolution industrielle fait de Londres la plus grande ville du monde à l'époque.", "The Industrial Revolution makes London the largest city in the world at the time.")),
                    (("2000", "2000"), ("Un maire pour Londres", "A mayor for London"), ("Création de la Greater London Authority, après 14 ans sans administration centrale depuis la suppression du Greater London Council en 1986.", "Creation of the Greater London Authority, after 14 years without a central administration since the Greater London Council was abolished in 1986.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Londres est la première économie urbaine d'Europe et produit environ un quart du PIB du Royaume-Uni. La finance est son premier secteur, devant les médias et les technologies. C'est la ville la plus visitée d'Europe, avec le système d'aéroports urbains le plus fréquenté du monde.",
                       "London is Europe's largest city economy and produces about a quarter of UK GDP. Finance is its largest industry, ahead of media and technology. It is the most visited city in Europe and has the world's busiest city airport system.")),
            ]),
        ],
        "src": [W("London"), W("Greater_London_Authority")],
    },
    {
        "id": "kyiv", "name": ("Kyiv", "Kyiv"), "slug": ("kyiv", "kyiv"), "region": EU, "local": "Київ", "local_lang": "uk",
        "short": ("Capitale de l'Ukraine, sur le Dniepr, ancienne capitale de la Rus' de Kiev.",
                  "Capital of Ukraine, on the Dnieper, and former capital of Kievan Rus'."),
        "country": "ukraine", "iso": "804", "lat": 50.450, "lon": 30.523,
        "alert": {"d": ("19 décembre 2026", "19 December 2026"),
                  "t": ("<b>Ville en guerre.</b> Capitale d'un pays envahi par la Russie depuis février 2022, Kyiv est régulièrement visée par des frappes aériennes : la situation peut changer d'un jour à l'autre.",
                        "<b>A city at war.</b> The capital of a country invaded by Russia since February 2022, Kyiv is regularly targeted by air strikes: the situation can change from one day to the next.")},
        "lead": ("Capitale et ville la plus peuplée d'Ukraine, Kyiv s'étend sur les deux rives du Dniepr, dans le centre-nord du pays. C'est l'une des plus anciennes villes d'Europe de l'Est.",
                 "The capital and most populous city of Ukraine, Kyiv straddles both banks of the Dnieper, in the north-centre of the country. It is one of the oldest cities in Eastern Europe."),
        "facts": [(("Pays", "Country"), ("Ukraine", "Ukraine"))],
        "aka": [
            (("Nom ukrainien", "Ukrainian name"), ("Київ (Kyïv)", "Київ (Kyiv)")),
            (("Autre graphie", "Other spelling"), ("Kiev", "Kiev")),
            (("Origine du nom", "Origin of the name"), ("Kyi, l'un des quatre fondateurs légendaires de la ville", "Kyi, one of the city's four legendary founders")),
        ],
        "stats": [
            (("2 952 301", "2,952,301"), ("habitants (janvier 2022)", "inhabitants (January 2022)")),
            (("7e", "7th"), ("ville la plus peuplée d'Europe", "most populous city in Europe")),
            (("839 km²", "839 km²"), ("de superficie", "in area")),
            (("482", "482"), ("date officielle de fondation", "official founding date")),
            (("UTC+2", "UTC+2"), ("fuseau horaire (UTC+3 en été)", "time zone (UTC+3 in summer)")),
            (("+380 44", "+380 44"), ("indicatif téléphonique", "dialling code")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Kyiv ?", "Which region does Kyiv belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Ukraine", "Ukraine")),
                    (("Statut", "Status"), ("Ville au statut spécial, distincte des autres subdivisions du pays", "City with special status, separate from the country's other subdivisions")),
                    (("Grande région", "Wider region"), ("Centre-nord de l'Ukraine, sur les deux rives du Dniepr", "North-central Ukraine, on both banks of the Dnieper")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Kyiv ?", "Who governs Kyiv?"), [
                ("p", ("Le maire est élu au suffrage direct et dirige aussi l'administration de la ville. Depuis l'invasion russe, une administration militaire de la ville fonctionne à ses côtés, sous la loi martiale.",
                       "The mayor is directly elected and also heads the city administration. Since the Russian invasion, a city military administration has operated alongside him, under martial law.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Vitali Klitschko, en poste depuis le 5 juin 2014, réélu en 2020", "Vitali Klitschko, in office since 5 June 2014, re-elected in 2020")),
                    (("Administration militaire", "Military administration"), ("Andriy Tkachov (chef par intérim)", "Andrii Tkachov (acting head)")),
                ]),
            ]),
            ("celebre", ("Pourquoi Kyiv est connue", "What Kyiv is known for"), [
                ("cards", [
                    (("Berceau de la Rus'", "Cradle of Rus'"), ("Kyiv a été la capitale de la Rus' de Kiev, le premier État slave de l'Est.", "Kyiv was the capital of Kievan Rus', the first East Slavic state.")),
                    (("La laure des Grottes", "The Monastery of the Caves"), ("Fondé au XIe siècle, ce monastère est devenu au XVIIe siècle le centre d'un renouveau culturel orthodoxe.", "Founded in the 11th century, this monastery became the centre of an Orthodox cultural revival in the 17th century.")),
                    (("Babi Yar", "Babi Yar"), ("Les 29 et 30 septembre 1941, les forces nazies y massacrent près de 34 000 Juifs de Kyiv.", "On 29 and 30 September 1941, Nazi forces massacred nearly 34,000 of Kyiv's Jews there.")),
                    (("Le métro", "The metro"), ("La ville dispose d'un vaste réseau de transports publics, dont le métro de Kyiv.", "The city has an extensive public transport network, including the Kyiv Metro.")),
                ]),
            ]),
            ("histoire", ("Une ville de plus de mille ans", "A city more than a thousand years old"), [
                ("steps", [
                    (("Ve siècle ?", "5th century?"), ("Un centre commercial", "A trading centre"), ("La ville existait probablement dès cette époque, sur la route commerciale entre la Scandinavie et Constantinople.", "The city probably existed by then, on the trade route between Scandinavia and Constantinople.")),
                    (("IXe siècle", "9th century"), ("Capitale de la Rus'", "Capital of Rus'"), ("Sous les Varègues, Kyiv devient la capitale de la Rus' de Kiev.", "Under the Varangians, Kyiv becomes the capital of Kievan Rus'.")),
                    (("1240", "1240"), ("Le siège mongol", "The Mongol siege"), ("La ville est laissée en ruines et perd l'essentiel de son influence pour des siècles.", "The city is left in ruins and loses most of its influence for centuries.")),
                    (("1934", "1934"), ("Capitale de l'Ukraine soviétique", "Capital of Soviet Ukraine"), ("Après plusieurs États ukrainiens éphémères, Kyiv devient la capitale de la RSS d'Ukraine.", "After several short-lived Ukrainian states, Kyiv becomes the capital of the Ukrainian SSR.")),
                    (("1941-1943", "1941–1943"), ("Occupation allemande", "German occupation"), ("L'Allemagne nazie occupe la ville du 19 septembre 1941 au 6 novembre 1943.", "Nazi Germany occupies the city from 19 September 1941 to 6 November 1943.")),
                    (("24 août 1991", "24 August 1991"), ("Indépendance", "Independence"), ("Le Parlement ukrainien y proclame l'indépendance du pays.", "The Ukrainian parliament proclaims the country's independence there.")),
                    (("2022", "2022"), ("Invasion russe", "Russian invasion"), ("En février 2022, les forces russes tentent de prendre Kyiv mais sont repoussées aux abords de la ville. Depuis leur retrait en avril 2022, la ville subit de fréquentes frappes aériennes.", "In February 2022, Russian forces try to seize Kyiv but are repelled on the outskirts. Since their withdrawal in April 2022, the city has faced frequent air strikes.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Kyiv est la plus grande et la plus riche ville d'Ukraine, et le principal centre d'affaires du pays, où siègent les plus grandes entreprises. Depuis l'indépendance, les services et la finance ont pris le relais de l'industrie de l'armement.",
                       "Kyiv is Ukraine's largest and wealthiest city and the country's main business centre, home to its largest companies. Since independence, services and finance have taken over from the armaments industry.")),
            ]),
        ],
        "src": [W("Kyiv")],
    },
    {
        "id": "new-york", "name": ("New York", "New York"), "slug": ("new-york", "new-york"), "region": AM, "local": "",
        "short": ("Ville la plus peuplée des États-Unis, siège de l'ONU et grand centre mondial de la finance et de la culture.",
                  "The most populous city in the United States, home of the UN and a world centre of finance and culture."),
        "country": "usa", "iso": "840", "lat": 40.713, "lon": -74.006,
        "lead": ("Ville la plus peuplée des États-Unis, New York est située à l'extrémité sud de l'État de New York, sur l'un des plus grands ports naturels du monde. Elle accueille le siège des Nations unies.",
                 "The most populous city in the United States, New York lies at the southern tip of New York State, on one of the world's largest natural harbours. It is home to the headquarters of the United Nations."),
        "facts": [(("Pays", "Country"), ("États-Unis", "United States"))],
        "aka": [
            (("Surnoms", "Nicknames"), ("Big Apple, la ville qui ne dort jamais, Gotham", "The Big Apple, The City That Never Sleeps, Gotham")),
            (("Ancien nom", "Former name"), ("La Nouvelle-Amsterdam, sous les Néerlandais", "New Amsterdam, under the Dutch")),
            (("Habitants", "Inhabitants"), ("les New-Yorkais", "New Yorkers")),
        ],
        "stats": [
            (("8 804 190", "8,804,190"), ("habitants (recensement 2020)", "inhabitants (2020 census)")),
            (("20,1 M", "20.1 M"), ("habitants dans l'aire métropolitaine", "in the metropolitan area")),
            (("1 224 km²", "1,224 km²"), ("de superficie", "in area")),
            (("5", "5"), ("arrondissements (boroughs)", "boroughs")),
            (("≈ 800", "≈ 800"), ("langues parlées", "languages spoken")),
            (("UTC-5", "UTC-5"), ("fuseau horaire (UTC-4 en été)", "time zone (UTC-4 in summer)")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient New York ?", "Which region does New York belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("États-Unis", "United States")),
                    (("État", "State"), ("New York (la capitale de l'État est Albany)", "New York (the state capital is Albany)")),
                    (("Arrondissements", "Boroughs"), ("Manhattan, Brooklyn, Queens, le Bronx et Staten Island, chacun correspondant à un comté", "Manhattan, Brooklyn, Queens, the Bronx and Staten Island, each coextensive with a county")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne New York ?", "Who governs New York?"), [
                ("p", ("New York fonctionne avec un maire aux pouvoirs étendus et un conseil municipal (système « strong mayor-council »).",
                       "New York has a mayor with broad powers and a city council (a \u201cstrong mayor\u2013council\u201d system).")),
                ("kv", [
                    (("Maire", "Mayor"), ("Zohran Mamdani (Parti démocrate), élu en novembre 2025, en fonction depuis le 1er janvier 2026", "Zohran Mamdani (Democratic Party), elected in November 2025, in office since 1 January 2026")),
                    (("Rang", "Rank"), ("112e maire de la ville", "112th mayor of the city")),
                ]),
            ]),
            ("celebre", ("Pourquoi New York est connue", "What New York is known for"), [
                ("cards", [
                    (("La statue de la Liberté", "The Statue of Liberty"), ("Offerte par la France, elle est inaugurée en 1886 dans le port de New York.", "A gift from France, it was dedicated in New York Harbor in 1886.")),
                    (("L'ONU", "The UN"), ("Le siège des Nations unies fait de la ville un centre de la diplomatie mondiale.", "The headquarters of the United Nations makes the city a centre of world diplomacy.")),
                    (("Wall Street", "Wall Street"), ("New York est un centre mondial de la finance et du commerce.", "New York is a world centre of finance and commerce.")),
                    (("Une ville d'immigration", "A city of immigration"), ("Environ 800 langues y sont parlées, ce qui en fait la ville la plus diverse du monde sur le plan linguistique.", "About 800 languages are spoken there, making it the most linguistically diverse city in the world.")),
                ]),
            ]),
            ("histoire", ("Quatre siècles d'histoire", "Four centuries of history"), [
                ("steps", [
                    (("Avant 1624", "Before 1624"), ("Les Lenapes", "The Lenape"), ("La région est habitée par des Algonquiens, dont les Lenapes de langue munsee.", "The area is inhabited by Algonquians, including the Munsee-speaking Lenape.")),
                    (("1624-1626", "1624–1626"), ("La Nouvelle-Amsterdam", "New Amsterdam"), ("Les Néerlandais installent un comptoir ; la colonie prend le nom de Nouvelle-Amsterdam en 1626.", "The Dutch set up a trading post; the settlement is named New Amsterdam in 1626.")),
                    (("1664", "1664"), ("New York", "New York"), ("Les Anglais prennent la ville sans combat et la rebaptisent.", "The English take the city without a fight and rename it.")),
                    (("1785", "1785"), ("Capitale fédérale", "National capital"), ("Le Congrès de la Confédération fait de New York la capitale du pays.", "The Congress of the Confederation makes New York the national capital.")),
                    (("1898", "1898"), ("Le Grand New York", "Greater New York"), ("La ville actuelle naît de la fusion de Brooklyn, du comté de New York, de Staten Island et d'une partie du Queens.", "Today's city is formed by consolidating Brooklyn, New York County, Staten Island and part of Queens.")),
                    (("2001", "2001"), ("Le 11 Septembre", "11 September"), ("La ville subit la plus grande part des pertes humaines et des dégâts des attentats.", "The city suffers most of the loss of life and damage from the attacks.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("New York est un centre mondial de la technologie, de la finance, du commerce, de la santé et de la recherche, de la culture, des médias et de la mode. Sa région accueille la plus grande population née à l'étranger de toutes les régions métropolitaines du monde : environ 5,9 millions de personnes en 2023.",
                       "New York is a world centre of technology, finance, commerce, health care and research, culture, media and fashion. Its region has the largest foreign-born population of any metropolitan region in the world: about 5.9 million people in 2023.")),
            ]),
        ],
        "src": [W("New_York_City")],
    },
    {
        "id": "sao-paulo", "name": ("São Paulo", "São Paulo"), "slug": ("sao-paulo", "sao-paulo"), "region": AM, "local": "",
        "short": ("Plus grande ville du Brésil et des Amériques, capitale économique du pays.",
                  "The largest city in Brazil and the Americas, and the country's economic capital."),
        "country": "brazil", "iso": "076", "lat": -23.550, "lon": -46.633,
        "lead": ("Capitale de l'État du même nom, São Paulo est la plus grande ville du Brésil et la ville la plus peuplée des Amériques. C'est aussi la plus grande ville lusophone du monde.",
                 "The capital of the state of the same name, São Paulo is the largest city in Brazil and the most populous city in the Americas. It is also the largest Portuguese-speaking city in the world."),
        "facts": [(("Pays", "Country"), ("Brésil", "Brazil"))],
        "aka": [
            (("Surnoms", "Nicknames"), ("Sampa, Terra da Garoa (« la terre de la bruine »)", "Sampa, Terra da Garoa (\u201cDrizzle Land\u201d)")),
            (("Habitants", "Inhabitants"), ("les Paulistanos (les Paulistas sont les habitants de l'État)", "Paulistanos (Paulistas are the people of the state)")),
            (("Origine du nom", "Origin of the name"), ("l'apôtre Paul", "Paul the Apostle")),
        ],
        "stats": [
            (("11,9 M", "11.9 M"), ("habitants (2025)", "inhabitants (2025)")),
            (("21,5 M", "21.5 M"), ("habitants dans le Grand São Paulo", "in Greater São Paulo")),
            (("1 521 km²", "1,521 km²"), ("de superficie", "in area")),
            (("760 m", "760 m"), ("d'altitude", "above sea level")),
            (("1554", "1554"), ("année de fondation", "year founded")),
            (("UTC-3", "UTC-3"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient São Paulo ?", "Which region does São Paulo belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Brésil", "Brazil")),
                    (("Grande région", "Region"), ("Sud-Est", "Southeast")),
                    (("État", "State"), ("São Paulo, dont la ville est la capitale", "São Paulo, of which the city is the capital")),
                    (("Agglomération", "Wider area"), ("La macrométropole de São Paulo, première mégalopole de l'hémisphère sud, dépasse 30 millions d'habitants", "The São Paulo Macrometropolis, the first megalopolis in the Southern Hemisphere, has more than 30 million inhabitants")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne São Paulo ?", "Who governs São Paulo?"), [
                ("p", ("La ville est dirigée par un maire élu et un conseil municipal.", "The city is run by an elected mayor and a city council.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Ricardo Nunes (MDB)", "Ricardo Nunes (MDB)")),
                    (("Vice-maire", "Vice mayor"), ("Mello Araújo", "Mello Araújo")),
                ]),
            ]),
            ("celebre", ("Pourquoi São Paulo est connue", "What São Paulo is known for"), [
                ("cards", [
                    (("Les diasporas", "Diasporas"), ("La ville abrite les plus grandes diasporas arabe, italienne et japonaise du monde, avec des quartiers comme Bixiga, Bom Retiro et Liberdade.", "The city is home to the world's largest Arab, Italian and Japanese diasporas, with districts such as Bixiga, Bom Retiro and Liberdade.")),
                    (("La gastronomie", "Food"), ("Elle porte le titre de « capitale mondiale de la gastronomie ».", "It holds the title of \u201cWorld Capital of Gastronomy\u201d.")),
                    (("Le cinéma", "Film"), ("L'UNESCO l'a inscrite dans son réseau des villes créatives comme « ville du cinéma ».", "UNESCO has listed it in its Creative Cities Network as a \u201cCity of Film\u201d.")),
                    (("L'histoire du Brésil", "Brazilian history"), ("Le cri d'Ipiranga, la Semaine d'art moderne, la révolution de 1932 et le mouvement Diretas Já s'y sont déroulés.", "The Cry of Ipiranga, the Modern Art Week, the 1932 Revolution and the Diretas Já movement took place there.")),
                ]),
            ]),
            ("histoire", ("Une histoire de près de cinq siècles", "Nearly five centuries of history"), [
                ("steps", [
                    (("Avant 1554", "Before 1554"), ("Les peuples tupis", "The Tupi peoples"), ("La plaine de Piratininga est habitée par des peuples tupis, dont les Tupiniquim et les Guarani.", "The Piratininga plain is inhabited by Tupi peoples, including the Tupiniquim and the Guarani.")),
                    (("25 janvier 1554", "25 January 1554"), ("Fondation", "Founding"), ("Des jésuites fondent le collège de São Paulo de Piratininga.", "Jesuits found the College of São Paulo de Piratininga.")),
                    (("1711", "1711"), ("Statut de ville", "City status"), ("La bourgade est élevée au rang de ville.", "The town is raised to city status.")),
                    (("1822", "1822"), ("Indépendance", "Independence"), ("L'empereur Pierre Ier proclame l'indépendance du Brésil à São Paulo.", "Emperor Pedro I proclaims Brazil's independence in São Paulo.")),
                    (("XIXe siècle", "19th century"), ("Le cycle du café", "The coffee cycle"), ("Le café fait la fortune de la ville, reliée au port de Santos par le chemin de fer à partir de 1869.", "Coffee makes the city rich; it is linked to the port of Santos by rail from 1869.")),
                    (("1932", "1932"), ("La révolution constitutionnaliste", "The Constitutionalist Revolution"), ("São Paulo se soulève contre le gouvernement provisoire de Getúlio Vargas.", "São Paulo rises up against Getúlio Vargas's provisional government.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Au XXe siècle, l'industrialisation a fait de São Paulo le premier centre économique du Brésil. La ville a une influence internationale dans le commerce, la finance, la culture, la mode, les technologies et les médias.",
                       "In the 20th century, industrialisation made São Paulo Brazil's main economic hub. The city has international influence in commerce, finance, culture, fashion, technology and media.")),
            ]),
        ],
        "src": [W("São_Paulo")],
    },
    {
        "id": "tokyo", "name": ("Tokyo", "Tokyo"), "slug": ("tokyo", "tokyo"), "region": AS, "local": "東京", "local_lang": "ja",
        "short": ("Capitale du Japon, au cœur de la plus grande agglomération du monde.",
                  "Capital of Japan, at the heart of one of the world's largest metropolitan areas."),
        "country": "japan", "iso": "392", "lat": 35.690, "lon": 139.692,
        "lead": ("Capitale et ville la plus peuplée du Japon, Tokyo est située au fond de la baie de Tokyo, sur l'île de Honshū. C'est le centre économique du pays, le siège du gouvernement et la résidence de l'empereur.",
                 "The capital and most populous city of Japan, Tokyo lies at the head of Tokyo Bay, on the island of Honshu. It is the country's economic centre, the seat of government and the residence of the Emperor."),
        "facts": [(("Pays", "Country"), ("Japon", "Japan"))],
        "aka": [
            (("Nom japonais", "Japanese name"), ("東京 (Tōkyō, « la capitale de l'Est »)", "東京 (Tōkyō, \u201ceastern capital\u201d)")),
            (("Ancien nom", "Former name"), ("Edo, jusqu'en 1868", "Edo, until 1868")),
        ],
        "stats": [
            (("14,25 M", "14.25 M"), ("habitants (mai 2025)", "inhabitants (May 2025)")),
            (("33 M", "33 M"), ("habitants dans le Grand Tokyo", "in Greater Tokyo")),
            (("2 194 km²", "2,194 km²"), ("de superficie", "in area")),
            (("62", "62"), ("municipalités, dont 23 arrondissements spéciaux", "municipalities, including 23 special wards")),
            (("2", "2"), ("Jeux olympiques d'été (1964, 2021)", "Summer Olympics (1964, 2021)")),
            (("UTC+9", "UTC+9"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Tokyo ?", "Which region does Tokyo belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Japon", "Japan")),
                    (("Région", "Region"), ("Kantō, sur la côte centrale de Honshū", "Kantō, on the central coast of Honshu")),
                    (("Statut", "Status"), ("Métropole (to), équivalente à une préfecture depuis 1943", "Metropolis (to), equivalent to a prefecture since 1943")),
                    (("Composition", "Make-up"), ("23 arrondissements spéciaux, 26 villes, 5 bourgs, 8 villages et deux archipels", "23 special wards, 26 cities, 5 towns, 8 villages and two island chains")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Tokyo ?", "Who governs Tokyo?"), [
                ("p", ("Tokyo est administrée comme une préfecture : un gouverneur élu tous les quatre ans et une assemblée métropolitaine passent avant les gouvernements des municipalités qui la composent.",
                       "Tokyo is run like a prefecture: a governor elected every four years and a metropolitan assembly take precedence over the governments of its municipalities.")),
                ("kv", [
                    (("Gouverneure", "Governor"), ("Yuriko Koike (indépendante)", "Yuriko Koike (independent)")),
                    (("Institutions nationales", "National institutions"), ("La Diète et le palais impérial se trouvent dans l'arrondissement de Chiyoda", "The National Diet and the Imperial Palace are in Chiyoda ward")),
                ]),
            ]),
            ("celebre", ("Pourquoi Tokyo est connue", "What Tokyo is known for"), [
                ("cards", [
                    (("Le palais impérial", "The Imperial Palace"), ("Il occupe le site de l'ancien château d'Edo, bâti en 1457.", "It stands on the site of the former Edo Castle, built in 1457.")),
                    (("Shinjuku et Shibuya", "Shinjuku and Shibuya"), ("Shinjuku est le centre administratif de la ville, Shibuya un grand pôle de commerce et d'affaires.", "Shinjuku is the city's administrative centre and Shibuya a major hub of commerce and business.")),
                    (("Les grandes entreprises", "Big companies"), ("Tokyo accueille 26 des 500 plus grandes entreprises du monde selon le classement Fortune Global 500.", "Tokyo is home to 26 of the world's 500 largest companies in the Fortune Global 500.")),
                    (("Les Jeux olympiques", "The Olympics"), ("Première ville d'Asie à accueillir les Jeux d'été, en 1964 ; elle les a de nouveau organisés en 2021.", "The first city in Asia to host the Summer Games, in 1964; it hosted them again in 2021.")),
                ]),
            ]),
            ("histoire", ("D'Edo à Tokyo", "From Edo to Tokyo"), [
                ("steps", [
                    (("1457", "1457"), ("Le château d'Edo", "Edo Castle"), ("Ōta Dōkan bâtit le château d'Edo.", "Ōta Dōkan builds Edo Castle.")),
                    (("1603", "1603"), ("Siège du shogunat", "Seat of the shogunate"), ("Edo devient le siège du shogunat Tokugawa ; au milieu du XVIIIe siècle, elle dépasse un million d'habitants.", "Edo becomes the seat of the Tokugawa shogunate; by the mid-18th century it has more than a million inhabitants.")),
                    (("1868", "1868"), ("Tokyo, capitale impériale", "Tokyo, imperial capital"), ("Après la restauration Meiji, Edo est rebaptisée Tokyo et la capitale quitte Kyoto.", "After the Meiji Restoration, Edo is renamed Tokyo and the capital moves from Kyoto.")),
                    (("1923", "1923"), ("Le grand séisme du Kantō", "The Great Kantō earthquake"), ("Le séisme et les incendies qui suivent font environ 105 000 morts.", "The earthquake and the fires that follow kill about 105,000 people.")),
                    (("1943-1945", "1943–1945"), ("La guerre", "The war"), ("La ville et la préfecture fusionnent en 1943 ; Tokyo subit ensuite de lourds bombardements alliés.", "The city and prefecture merge in 1943; Tokyo then suffers heavy Allied bombing.")),
                    (("Après 1945", "After 1945"), ("Le miracle économique", "The economic miracle"), ("La reconstruction rapide de Tokyo accompagne l'essor du Japon, longtemps deuxième économie du monde.", "Tokyo's rapid rebuilding goes hand in hand with Japan's rise, long the world's second-largest economy.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Tokyo est le centre économique du Japon et l'une des premières places d'affaires du monde, avec de très nombreux sièges de grandes entreprises.",
                       "Tokyo is Japan's economic centre and one of the world's leading business locations, with a great many headquarters of large companies.")),
            ]),
        ],
        "src": [W("Tokyo")],
    },
    {
        "id": "pekin", "name": ("Pékin", "Beijing"), "slug": ("pekin", "beijing"), "region": AS, "local": "北京", "local_lang": "zh",
        "short": ("Capitale de la Chine, capitale nationale la plus peuplée du monde et ville trois fois millénaire.",
                  "Capital of China, the world's most populous national capital and a city with three thousand years of history."),
        "country": "china", "iso": "156", "lat": 39.907, "lon": 116.391,
        "lead": ("Capitale de la Chine, Pékin compte plus de 21,8 millions d'habitants : c'est la capitale nationale la plus peuplée du monde. Située dans le nord du pays, elle est administrée comme une municipalité de rang provincial.",
                 "The capital of China, Beijing has more than 21.8 million inhabitants: it is the world's most populous national capital. Located in northern China, it is governed as a provincial-level municipality."),
        "facts": [(("Pays", "Country"), ("Chine", "China"))],
        "aka": [
            (("Nom chinois", "Chinese name"), ("北京 (Běijīng, « la capitale du Nord »)", "北京 (Běijīng, \u201cnorthern capital\u201d)")),
            (("Ancienne graphie", "Former spelling"), ("Peking", "Peking")),
            (("Nom antique", "Ancient name"), ("Ji, première cité fortifiée sur le site", "Ji, the first walled city on the site")),
        ],
        "stats": [
            (("21 893 095", "21,893,095"), ("habitants (recensement 2020)", "inhabitants (2020 census)")),
            (("16 411 km²", "16,411 km²"), ("de superficie (municipalité)", "in area (municipality)")),
            (("16", "16"), ("districts", "districts")),
            (("3 000+ ans", "3,000+ years"), ("d'histoire écrite", "of recorded history")),
            (("2008 · 2022", "2008 · 2022"), ("Jeux olympiques d'été et d'hiver", "Summer and Winter Olympics")),
            (("UTC+8", "UTC+8"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Pékin ?", "Which region does Beijing belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Chine", "China")),
                    (("Statut", "Status"), ("Municipalité sous administration directe, de rang provincial, divisée en 16 districts", "Directly administered, provincial-level municipality divided into 16 districts")),
                    (("Voisins", "Neighbours"), ("Presque entièrement entourée par la province du Hebei, voisine de Tianjin", "Almost entirely surrounded by Hebei Province, next to Tianjin")),
                    (("Grande région", "Wider region"), ("Le pôle Jing-Jin-Ji (Pékin, Tianjin, Hebei), dans le nord de la Chine", "The Jing-Jin-Ji cluster (Beijing, Tianjin, Hebei), in northern China")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Pékin ?", "Who governs Beijing?"), [
                ("p", ("Le gouvernement municipal est encadré par le comité municipal du Parti communiste chinois, dirigé par le secrétaire du Parti pour Pékin. Le maire dirige l'administration de la ville.",
                       "The municipal government is overseen by the Beijing Municipal Committee of the Chinese Communist Party, led by the Beijing Party Secretary. The mayor heads the city administration.")),
                ("kv", [
                    (("Secrétaire du Parti", "Party Secretary"), ("Yin Li", "Yin Li")),
                    (("Maire", "Mayor"), ("Yin Yong", "Yin Yong")),
                    (("Assemblée populaire municipale", "Municipal People's Congress"), ("présidée par Li Xiuling", "chaired by Li Xiuling")),
                ]),
            ]),
            ("celebre", ("Pourquoi Pékin est connue", "What Beijing is known for"), [
                ("cards", [
                    (("La Cité interdite et Tiananmen", "The Forbidden City and Tiananmen"), ("Le cœur historique de la ville, qui a pris l'essentiel de sa forme actuelle au XVe siècle, sous les Ming.", "The historic heart of the city, which took most of its present shape in the 15th century, under the Ming.")),
                    (("Les hutong", "The hutongs"), ("Une moitié de la ville a été modernisée ; l'autre conserve des quartiers traditionnels de ruelles, les hutong.", "Half the city has been modernised; the other half keeps traditional alley districts, the hutongs.")),
                    (("Les Jeux olympiques", "The Olympics"), ("En 2022, Pékin est devenue la première ville à avoir accueilli les Jeux d'été (2008) et d'hiver.", "In 2022, Beijing became the first city to host both the Summer (2008) and Winter Games.")),
                    (("Les grandes entreprises", "Big companies"), ("Pékin accueille le siège de la plupart des grandes entreprises d'État chinoises et le plus grand nombre d'entreprises du Fortune Global 500.", "Beijing hosts the headquarters of most of China's large state-owned companies and the largest number of Fortune Global 500 companies.")),
                    (("L'homme de Pékin", "Peking Man"), ("Les plus anciennes traces humaines de la municipalité ont été trouvées dans les grottes de Zhoukoudian.", "The oldest traces of human life in the municipality were found in the Zhoukoudian caves.")),
                ]),
            ]),
            ("histoire", ("Une capitale impériale", "An imperial capital"), [
                ("steps", [
                    (("1045 av. J.-C.", "1045 BC"), ("La cité de Ji", "The city of Ji"), ("Date traditionnelle de fondation ; Ji est la première ville fortifiée du site.", "Traditional founding date; Ji is the first walled city on the site.")),
                    (("1368", "1368"), ("Les Ming", "The Ming"), ("Le fondateur de la dynastie Ming prend la ville de Dadu et rase les palais des Yuan.", "The founder of the Ming dynasty takes the city of Dadu and razes the Yuan palaces.")),
                    (("1644", "1644"), ("Les Qing", "The Qing"), ("Pékin devient la seule capitale de l'empire des Qing.", "Beijing becomes the sole capital of the Qing empire.")),
                    (("1860", "1860"), ("Le palais d'Été", "The Old Summer Palace"), ("Pendant la seconde guerre de l'opium, les troupes franco-britanniques pillent et incendient l'ancien palais d'Été.", "During the Second Opium War, Anglo-French troops loot and burn the Old Summer Palace.")),
                    (("31 janvier 1949", "31 January 1949"), ("République populaire", "People's Republic"), ("L'Armée populaire de libération prend le contrôle de la ville sans combat.", "The People's Liberation Army takes control of the city without a fight.")),
                    (("1966-1976", "1966–1976"), ("La Révolution culturelle", "The Cultural Revolution"), ("Le mouvement des Gardes rouges commence à Pékin.", "The Red Guard movement begins in Beijing.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Pékin est un grand centre mondial de la politique, de la finance, des affaires, de la recherche et des technologies. C'est aussi un nœud majeur des réseaux routiers et ferroviaires chinois ; son aéroport international de Daxing possède le plus grand terminal d'un seul tenant au monde.",
                       "Beijing is a major world centre of politics, finance, business, research and technology. It is also a key hub of China's road and rail networks; its Daxing International Airport has the largest single-structure terminal in the world.")),
            ]),
        ],
        "src": [W("Beijing")],
    },
    {
        "id": "bombay", "name": ("Bombay", "Mumbai"), "slug": ("bombay", "mumbai"), "region": AS, "local": "मुंबई", "local_lang": "mr",
        "short": ("Capitale financière de l'Inde et ville la plus peuplée du pays, sur la côte de la mer d'Arabie.",
                  "India's financial capital and the country's most populous city, on the Arabian Sea coast."),
        "country": "india", "iso": "356", "lat": 19.076, "lon": 72.878,
        "lead": ("Bombay, officiellement Mumbai, est la capitale de l'État indien du Maharashtra et la capitale financière de l'Inde. Selon le recensement de 2011, c'est la ville la plus peuplée du pays.",
                 "Mumbai, also known as Bombay, is the capital of the Indian state of Maharashtra and the financial capital of India. According to the 2011 census, it is the country's most populous city."),
        "facts": [(("Pays", "Country"), ("Inde", "India"))],
        "aka": [
            (("Nom officiel", "Official name"), ("Mumbai (मुंबई), sans doute d'après la déesse Mumba Devi", "Mumbai (मुंबई), probably after the goddess Mumba Devi")),
            (("Surnoms", "Nicknames"), ("la ville des rêves, la ville aux sept îles", "City of Dreams, City of Seven Islands")),
            (("Habitants", "Inhabitants"), ("les Mumbaikars", "Mumbaikars")),
        ],
        "stats": [
            (("12,4 M", "12.4 M"), ("habitants (recensement 2011)", "inhabitants (2011 census)")),
            (("20 M+", "20 M+"), ("habitants dans la région métropolitaine", "in the metropolitan region")),
            (("603 km²", "603 km²"), ("de superficie", "in area")),
            (("7", "7"), ("îles d'origine, réunies par des remblais", "original islands, joined by land reclamation")),
            (("≈ 5 %", "≈ 5%"), ("du PIB de l'Inde", "of India's GDP")),
            (("UTC+5:30", "UTC+5:30"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Bombay ?", "Which region does Mumbai belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Inde", "India")),
                    (("État", "State"), ("Maharashtra, dont Bombay est la capitale", "Maharashtra, of which Mumbai is the capital")),
                    (("Région", "Region"), ("Konkan, sur la côte ouest de l'Inde", "Konkan, on India's west coast")),
                    (("Districts", "Districts"), ("Mumbai City et Mumbai Suburban", "Mumbai City and Mumbai Suburban")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Bombay ?", "Who governs Mumbai?"), [
                ("p", ("La ville est administrée par la Brihanmumbai Municipal Corporation, créée en 1888. Son maire est choisi par les conseillers municipaux parmi eux, pour deux ans et demi.",
                       "The city is run by the Brihanmumbai Municipal Corporation, created in 1888. Its mayor is chosen by the councillors from among themselves, for two and a half years.")),
                ("kv", [
                    (("Maire", "Mayor"), ("Ritu Tawde (BJP)", "Ritu Tawde (BJP)")),
                    (("Adjoint", "Deputy mayor"), ("Sanjay Ghadi (Shiv Sena)", "Sanjay Ghadi (Shiv Sena)")),
                    (("Justice", "Courts"), ("Siège de la Haute Cour de Bombay", "Seat of the Bombay High Court")),
                ]),
            ]),
            ("celebre", ("Pourquoi Bombay est connue", "What Mumbai is known for"), [
                ("cards", [
                    (("La finance", "Finance"), ("Bombay abrite de nombreux grands conglomérats indiens et cinq entreprises du Fortune Global 500.", "Mumbai is home to many of India's conglomerates and five Fortune Global 500 companies.")),
                    (("Le port", "The port"), ("Sa profonde rade naturelle en a fait un grand port de la mer d'Arabie.", "Its deep natural harbour has made it a major port on the Arabian Sea.")),
                    (("Les grottes", "The caves"), ("Les grottes de Kanheri, creusées au Ier siècle, furent un important centre bouddhiste de l'Inde de l'Ouest.", "The Kanheri Caves, cut in the 1st century, were an important Buddhist centre in western India.")),
                    (("Le Congrès", "The Congress"), ("La session fondatrice du Congrès national indien s'y est tenue en décembre 1885.", "The founding session of the Indian National Congress was held there in December 1885.")),
                ]),
            ]),
            ("histoire", ("D'un archipel à une métropole", "From an archipelago to a metropolis"), [
                ("steps", [
                    (("IIIe siècle av. J.-C.", "3rd century BC"), ("L'Empire maurya", "The Maurya Empire"), ("Les îles sont gouvernées par l'Empire maurya ; elles sont peuplées par les Kolis.", "The islands are ruled by the Maurya Empire; they are inhabited by the Koli community.")),
                    (("1534", "1534"), ("Les Portugais", "The Portuguese"), ("Par le traité de Bassein, le sultan du Gujarat cède les sept îles aux Portugais.", "Under the Treaty of Bassein, the Sultan of Gujarat cedes the seven islands to the Portuguese.")),
                    (("1661-1668", "1661–1668"), ("Les Britanniques", "The British"), ("Les îles passent à la couronne anglaise par la dot de Catherine de Bragance, puis sont louées à la Compagnie des Indes orientales.", "The islands pass to the English Crown as part of Catherine of Braganza's dowry, then are leased to the East India Company.")),
                    (("1782-1845", "1782–1845"), ("Les remblais", "Land reclamation"), ("De grands travaux réunissent les sept îles et font de Bombay un grand port.", "Major works join the seven islands and turn Mumbai into a major port.")),
                    (("1er mai 1960", "1 May 1960"), ("Capitale du Maharashtra", "Capital of Maharashtra"), ("L'État de Bombay est divisé selon les langues entre le Maharashtra et le Gujarat.", "Bombay State is divided along linguistic lines into Maharashtra and Gujarat.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Bombay produit environ 5 % du PIB de l'Inde. Jusqu'aux années 1970, sa prospérité reposait sur les filatures de textile et le port ; elle s'est ensuite diversifiée vers la finance, l'ingénierie, la taille de diamants, la santé et l'informatique. C'est aussi l'une des villes les plus inégalitaires du monde.",
                       "Mumbai generates about 5% of India's GDP. Until the 1970s its prosperity rested on textile mills and the port; it has since diversified into finance, engineering, diamond polishing, health care and information technology. It is also one of the world's most unequal cities.")),
            ]),
        ],
        "src": [W("Mumbai")],
    },
    {
        "id": "le-caire", "name": ("Le Caire", "Cairo"), "slug": ("le-caire", "cairo"), "region": AF, "local": "القاهرة", "local_lang": "ar",
        "short": ("Capitale de l'Égypte et cœur de la plus grande agglomération d'Afrique et du monde arabe.",
                  "Capital of Egypt and heart of the largest urban area in Africa and the Arab world."),
        "country": "egypt", "iso": "818", "lat": 30.044, "lon": 31.236,
        "lead": ("Capitale et plus grande ville d'Égypte, Le Caire compte plus de 9,8 millions d'habitants. Elle est au centre de la plus grande agglomération d'Afrique, du monde arabe et du Moyen-Orient, le Grand Caire, qui dépasse 22 millions d'habitants.",
                 "The capital and largest city of Egypt, Cairo has more than 9.8 million inhabitants. It is at the centre of the largest urban area in Africa, the Arab world and the Middle East, Greater Cairo, with more than 22 million people."),
        "facts": [(("Pays", "Country"), ("Égypte", "Egypt"))],
        "aka": [
            (("Nom arabe", "Arabic name"), ("القاهرة (al-Qāhira, « la victorieuse »)", "القاهرة (al-Qāhira, \u201cthe victorious\u201d)")),
            (("Surnom", "Nickname"), ("la ville aux mille minarets", "the city of a thousand minarets")),
            (("Ville précédente", "Predecessor city"), ("Fostat, fondée en 641-642", "Fustat, founded in 641–642")),
        ],
        "stats": [
            (("9 801 536", "9,801,536"), ("habitants (2023)", "inhabitants (2023)")),
            (("22,2 M", "22.2 M"), ("habitants dans le Grand Caire", "in Greater Cairo")),
            (("606 km²", "606 km²"), ("de superficie", "in area")),
            (("969", "969"), ("année de fondation", "year founded")),
            (("1979", "1979"), ("Le Caire historique, patrimoine mondial", "Historic Cairo, World Heritage Site")),
            (("UTC+2", "UTC+2"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Le Caire ?", "Which region does Cairo belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Égypte", "Egypt")),
                    (("Gouvernorat", "Governorate"), ("Le Caire, dont la ville est le chef-lieu", "Cairo, of which the city is the capital")),
                    (("Géographie", "Geography"), ("Près du delta du Nil, à la jonction de la vallée et du delta", "Near the Nile Delta, where the valley meets the delta")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Le Caire ?", "Who governs Cairo?"), [
                ("p", ("Le Caire est dirigé par le gouverneur du gouvernorat du Caire. En Égypte, les gouverneurs sont nommés par le président de la République.",
                       "Cairo is run by the governor of the Cairo Governorate. In Egypt, governors are appointed by the President of the Republic.")),
                ("kv", [
                    (("Gouverneur", "Governor"), ("Ibrahim Saber", "Ibrahim Saber")),
                    (("Organisations", "Organisations"), ("Siège de la Ligue arabe et bureaux régionaux de l'OMS, de la FAO et du PNUD", "Headquarters of the Arab League and regional offices of the WHO, the FAO and UNDP")),
                ]),
            ]),
            ("celebre", ("Pourquoi Le Caire est connue", "What Cairo is known for"), [
                ("cards", [
                    (("Les pyramides de Gizeh", "The Giza pyramids"), ("Le complexe des pyramides de Gizeh et les anciennes cités de Memphis et d'Héliopolis se trouvent aujourd'hui dans l'agglomération.", "The Giza pyramid complex and the ancient cities of Memphis and Heliopolis now lie within the urban area.")),
                    (("Le Caire historique", "Historic Cairo"), ("Le centre historique, riche en architecture islamique, est inscrit au patrimoine mondial depuis 1979.", "The historic centre, rich in Islamic architecture, has been a World Heritage Site since 1979.")),
                    (("Al-Azhar", "Al-Azhar"), ("La plus ancienne université d'Égypte et l'une des plus anciennes du monde.", "Egypt's oldest university and one of the oldest in the world.")),
                    (("Le cinéma et la musique", "Film and music"), ("La plus ancienne et la plus grande industrie du cinéma et de la musique d'Afrique et du monde arabe.", "The oldest and largest film and music industry in Africa and the Arab world.")),
                    (("Le métro", "The metro"), ("Ouvert en 1987, c'est le plus ancien métro d'Afrique, avec plus d'un milliard de trajets par an.", "Opened in 1987, it is the oldest metro in Africa, with more than a billion trips a year.")),
                ]),
            ]),
            ("histoire", ("Six mille ans d'histoire", "Six thousand years of history"), [
                ("steps", [
                    (("Il y a 6 000 ans", "6,000 years ago"), ("L'Égypte ancienne", "Ancient Egypt"), ("La région est habitée dès les périodes prédynastique et protodynastique.", "The area is inhabited from the pre-dynastic and early dynastic periods.")),
                    (("641-642", "641–642"), ("Fostat", "Fustat"), ("Après la conquête musulmane menée par Amr ibn al-As, la ville de Fostat est fondée.", "After the Muslim conquest led by Amr ibn al-As, the city of Fustat is founded.")),
                    (("969-973", "969–973"), ("Les Fatimides", "The Fatimids"), ("Le Caire est fondé en 969 et devient en 973 la capitale du califat fatimide.", "Cairo is founded in 969 and becomes the capital of the Fatimid Caliphate in 973.")),
                    (("XIIe-XVIe siècle", "12th–16th centuries"), ("Ayyoubides et Mamelouks", "Ayyubids and Mamluks"), ("Le Caire supplante Fostat ; les Mamelouks laissent un riche patrimoine architectural.", "Cairo supersedes Fustat; the Mamluks leave a rich architectural legacy.")),
                    (("1517", "1517"), ("Les Ottomans", "The Ottomans"), ("L'Empire ottoman conquiert l'Égypte ; l'influence politique du Caire diminue.", "The Ottoman Empire conquers Egypt; Cairo's political influence declines.")),
                    (("1882", "1882"), ("Occupation britannique", "British occupation"), ("L'invasion britannique ouvre une occupation qui dure jusqu'au milieu du XXe siècle.", "The British invasion begins an occupation that lasts until the mid-20th century.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Le Caire est un centre régional de la finance, du commerce, de l'enseignement et des arts. Comme beaucoup de mégapoles, la ville souffre d'une forte pollution et d'embouteillages.",
                       "Cairo is a regional centre of finance, commerce, education and the arts. Like many megacities, it suffers from heavy pollution and traffic.")),
            ]),
        ],
        "src": [W("Cairo")],
    },
    {
        "id": "lagos", "name": ("Lagos", "Lagos"), "slug": ("lagos", "lagos"), "region": AF, "local": "Èkó", "local_lang": "yo",
        "short": ("Plus grande ville du Nigeria et première place financière d'Afrique de l'Ouest.",
                  "Nigeria's largest city and the leading financial centre of West Africa."),
        "country": "nigeria", "iso": "566", "lat": 6.456, "lon": 3.394,
        "lead": ("Grande ville portuaire du sud-ouest du Nigeria, Lagos compterait entre 17 et 21 millions d'habitants. C'est la plus grande ville du pays, la plus grande zone urbaine d'Afrique et l'une des mégapoles qui croissent le plus vite au monde.",
                 "A large port city in south-western Nigeria, Lagos is estimated to have between 17 and 21 million inhabitants. It is the country's largest city, the most populous urban area in Africa and one of the fastest-growing megacities in the world."),
        "facts": [(("Pays", "Country"), ("Nigeria", "Nigeria"))],
        "aka": [
            (("Nom yoruba", "Yoruba name"), ("Èkó", "Èkó")),
            (("Surnoms", "Nicknames"), ("Lasgidi, la Big Apple de l'Afrique", "Lasgidi, Africa's Big Apple")),
            (("Habitants", "Inhabitants"), ("les Lagosiens", "Lagosians")),
        ],
        "stats": [
            (("17-21 M", "17–21 M"), ("habitants (estimations)", "inhabitants (estimates)")),
            (("1er", "1st"), ("zone urbaine d'Afrique par la population", "urban area in Africa by population")),
            (("88 %", "88%"), ("des exportations du Nigeria passent par la ville", "of Nigeria's exports go through the city")),
            (("30-35 %", "30–35%"), ("du PIB du Nigeria", "of Nigeria's GDP")),
            (("3", "3"), ("ports (Apapa, Tin Can Island, Lekki)", "ports (Apapa, Tin Can Island, Lekki)")),
            (("UTC+1", "UTC+1"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Lagos ?", "Which region does Lagos belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Nigeria", "Nigeria")),
                    (("État", "State"), ("État de Lagos", "Lagos State")),
                    (("Géographie", "Geography"), ("Sur la lagune de Lagos, protégée de l'Atlantique par des îles-barrières", "On the Lagos Lagoon, protected from the Atlantic by barrier islands")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Lagos ?", "Who governs Lagos?"), [
                ("p", ("Lagos n'est pas une commune unique et n'a pas d'administration propre à l'ensemble de la ville : l'agglomération relève de l'État de Lagos et de plusieurs collectivités locales. Lagos a été la capitale du Nigeria jusqu'au transfert officiel du gouvernement à Abuja, le 12 décembre 1991.",
                       "Lagos is not a single municipality and has no overall city administration: the urban area falls under Lagos State and several local government areas. Lagos was Nigeria's capital until the government officially moved to Abuja on 12 December 1991.")),
                ("kv", [
                    (("Gouverneur de l'État", "State governor"), ("Babajide Sanwo-Olu", "Babajide Sanwo-Olu")),
                    (("Vice-gouverneur", "Deputy governor"), ("Femi Hamzat", "Femi Hamzat")),
                ]),
            ]),
            ("celebre", ("Pourquoi Lagos est connue", "What Lagos is known for"), [
                ("cards", [
                    (("Nollywood", "Nollywood"), ("Lagos est le centre des industries du cinéma, de la musique et de la télévision d'Afrique de l'Ouest.", "Lagos is the centre of West Africa's film, music and television industries.")),
                    (("La finance", "Finance"), ("Siège de grandes banques et du Nigerian Exchange Group, la principale bourse du pays.", "Home to major banks and the Nigerian Exchange Group, the country's main stock exchange.")),
                    (("Les start-up", "Start-ups"), ("Cinq des sept start-up africaines valorisées à plus d'un milliard de dollars y sont installées.", "Five of Africa's seven tech start-ups valued at more than US$1 billion are based there.")),
                    (("L'art et la mode", "Art and fashion"), ("Art X Lagos est la plus grande foire d'art d'Afrique de l'Ouest ; la Lagos Fashion Week, la plus grande semaine de la mode d'Afrique.", "Art X Lagos is West Africa's largest art fair; Lagos Fashion Week is Africa's largest fashion fair.")),
                ]),
            ]),
            ("histoire", ("Repères", "Milestones"), [
                ("steps", [
                    (("XVe siècle", "15th century"), ("Les Awori", "The Awori"), ("L'île de Lagos devient le foyer des Awori, un sous-groupe yoruba.", "Lagos Island becomes home to the Awori, a Yoruba subgroup.")),
                    (("Février 1976", "February 1976"), ("Déménagement de la capitale", "Moving the capital"), ("Le gouvernement décide de transférer la capitale à Abuja, au centre du pays.", "The government decides to move the capital to Abuja, in the centre of the country.")),
                    (("12 déc. 1991", "12 Dec 1991"), ("Abuja capitale", "Abuja becomes capital"), ("Le siège du gouvernement quitte officiellement Lagos.", "The seat of government officially leaves Lagos.")),
                    (("2006", "2006"), ("Mégapole", "Megacity"), ("L'agglomération déborde les limites de l'État de Lagos et atteint le statut de mégapole.", "The urban area spreads beyond Lagos State and reaches megacity status.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Lagos produit environ 30 à 35 % du PIB du Nigeria. Son port est le premier du pays et l'un des plus actifs d'Afrique. Le plus gros employeur est la raffinerie Dangote, appelée à devenir la plus grande raffinerie de pétrole du monde une fois agrandie.",
                       "Lagos generates around 30–35% of Nigeria's GDP. Its port is the country's main one and one of the busiest in Africa. The largest employer is the Dangote Refinery, which, once expanded, will be the world's largest oil refinery.")),
            ]),
        ],
        "src": [W("Lagos")],
    },
    {
        "id": "istanbul", "name": ("Istanbul", "Istanbul"), "slug": ("istanbul", "istanbul"), "region": EU, "local": "",
        "short": ("Plus grande ville de Turquie, à cheval sur l'Europe et l'Asie, ancienne capitale de deux empires.",
                  "Turkey's largest city, straddling Europe and Asia, and former capital of two empires."),
        "country": "turkey", "iso": "792", "lat": 41.014, "lon": 28.955,
        "lead": ("Plus grande ville de Turquie, Istanbul compte plus de 15 millions d'habitants, soit environ 18 % de la population du pays. Elle s'étend des deux côtés du Bosphore : deux tiers des habitants vivent en Europe, le reste en Asie.",
                 "Turkey's largest city, Istanbul has more than 15 million inhabitants, about 18% of the country's population. It spans both sides of the Bosphorus: two thirds of its people live in Europe, the rest in Asia."),
        "facts": [(("Pays", "Country"), ("Turquie", "Turkey"))],
        "aka": [
            (("Noms historiques", "Historical names"), ("Byzance, puis Constantinople", "Byzantium, then Constantinople")),
            (("Habitants", "Inhabitants"), ("les Stambouliotes", "Istanbulites")),
        ],
        "stats": [
            (("15 754 053", "15,754,053"), ("habitants (fin 2025)", "inhabitants (end of 2025)")),
            (("≈ 18 %", "≈ 18%"), ("de la population de la Turquie", "of Turkey's population")),
            (("5 343 km²", "5,343 km²"), ("de superficie (province)", "in area (province)")),
            (("≈ 1 600 ans", "≈ 1,600 years"), ("comme capitale impériale", "as an imperial capital")),
            (("2", "2"), ("continents", "continents")),
            (("UTC+3", "UTC+3"), ("fuseau horaire", "time zone")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Istanbul ?", "Which region does Istanbul belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Turquie", "Turkey")),
                    (("Région", "Region"), ("Marmara, au nord-ouest de la Turquie", "Marmara, in north-western Turkey")),
                    (("Province", "Province"), ("Istanbul, dont le territoire se confond avec celui de la ville", "Istanbul, whose territory is the same as the city's")),
                    (("Géographie", "Geography"), ("Sur le Bosphore, entre la mer de Marmara et la mer Noire", "On the Bosphorus, between the Sea of Marmara and the Black Sea")),
                ]),
            ]),
            ("gouvernance", ("Qui gouverne Istanbul ?", "Who governs Istanbul?"), [
                ("p", ("La ville est administrée par la municipalité métropolitaine d'Istanbul, créée en 1930 et réorganisée en 2004, dirigée par un maire élu. L'État y est représenté par un gouverneur nommé par le gouvernement.",
                       "The city is run by the Istanbul Metropolitan Municipality, created in 1930 and reorganised in 2004, headed by an elected mayor. The state is represented by a governor appointed by the government.")),
                ("kv", [
                    (("Maire élu", "Elected mayor"), ("Ekrem İmamoğlu (CHP), élu en 2019, réélu en 2024 ; arrêté et suspendu en 2025", "Ekrem İmamoğlu (CHP), elected in 2019, re-elected in 2024; arrested and suspended in 2025")),
                    (("Maire par intérim", "Acting mayor"), ("Nuri Aslan (CHP), depuis 2025", "Nuri Aslan (CHP), since 2025")),
                    (("Gouverneur", "Governor"), ("Davut Gül", "Davut Gül")),
                ]),
            ]),
            ("celebre", ("Pourquoi Istanbul est connue", "What Istanbul is known for"), [
                ("cards", [
                    (("Entre deux continents", "Between two continents"), ("Istanbul contrôle la seule route maritime entre la mer Noire et la Méditerranée.", "Istanbul controls the only sea route between the Black Sea and the Mediterranean.")),
                    (("Le centre historique", "The historic centre"), ("Ses palais et ses mosquées impériales sur les collines rappellent son rôle passé ; le centre historique est inscrit au patrimoine mondial de l'UNESCO.", "Its palaces and imperial mosques on the hills recall its past role; the historic centre is a UNESCO World Heritage Site.")),
                    (("Deux empires", "Two empires"), ("Capitale de l'Empire romain d'Orient puis de l'Empire ottoman, elle fut aussi le siège du dernier califat pendant quatre siècles.", "Capital of the Eastern Roman Empire, then of the Ottoman Empire, it was also the seat of the last caliphate for four centuries.")),
                    (("La route de la soie", "The Silk Road"), ("Sa position sur la route de la soie et ses liaisons ferroviaires vers l'Europe et l'Asie ont fait sa diversité.", "Its position on the Silk Road and its rail links to Europe and Asia shaped its diversity.")),
                ]),
            ]),
            ("histoire", ("Byzance, Constantinople, Istanbul", "Byzantium, Constantinople, Istanbul"), [
                ("steps", [
                    (("VIe millénaire av. J.-C.", "6th millennium BC"), ("Premiers habitants", "First settlers"), ("Des objets néolithiques montrent que la péninsule historique était déjà habitée.", "Neolithic artefacts show that the historic peninsula was already inhabited.")),
                    (("Vers 660 av. J.-C.", "c. 660 BC"), ("Byzance", "Byzantium"), ("Des colons grecs de Mégare fondent Byzance sur la rive européenne du Bosphore.", "Greek settlers from Megara found Byzantium on the European side of the Bosphorus.")),
                    (("11 mai 330", "11 May 330"), ("Constantinople", "Constantinople"), ("Constantin fait de la ville la nouvelle capitale de l'Empire romain.", "Constantine makes the city the new capital of the Roman Empire.")),
                    (("1453", "1453"), ("Conquête ottomane", "Ottoman conquest"), ("Le sultan Mehmed II prend la ville et en fait la capitale de l'Empire ottoman.", "Sultan Mehmed II takes the city and makes it the capital of the Ottoman Empire.")),
                    (("1923", "1923"), ("La République", "The Republic"), ("La République de Turquie est proclamée le 29 octobre 1923, avec Ankara pour capitale.", "The Republic of Turkey is proclaimed on 29 October 1923, with Ankara as its capital.")),
                    (("Depuis les années 1950", "Since the 1950s"), ("Une croissance très rapide", "Very fast growth"), ("La population est multipliée par dix, avec l'arrivée de migrants de toute l'Anatolie.", "The population grows tenfold, as migrants arrive from all over Anatolia.")),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Istanbul est le centre économique, culturel et historique de la Turquie. La majorité de ses habitants de nationalité turque sont d'origine turque ; les Kurdes forment la plus grande minorité.",
                       "Istanbul is Turkey's economic, cultural and historical centre. Most of its Turkish citizens are ethnic Turks; Kurds are the largest minority.")),
            ]),
        ],
        "src": [W("Istanbul"), W("Nuri_Aslan")],
    },
]


_PHOTOS = {
    "paris": (("Notre-Dame de Paris (2013)", "Notre-Dame de Paris (2013)"), "Peter Haas", "CC BY-SA 3.0"),
    "londres": (("Le palais de Westminster, siège du Parlement (2007)", "The Palace of Westminster, seat of Parliament (2007)"), "Diliff", "CC BY-SA 2.5"),
    "kyiv": (("Le pont Paton et la statue de la Mère-Patrie, la nuit (2018)", "The Paton Bridge and the Motherland Monument at night (2018)"), "Larisa Uhryn", "CC BY-SA 4.0"),
    "new-york": (("La statue de la Liberté (2014)", "The Statue of Liberty (2014)"), "Acediscovery", "CC BY 4.0"),
    "sao-paulo": (("La cathédrale de la Sé (2014)", "Sé Cathedral (2014)"), "Wilfredo Rafael Rodriguez Hernandez", ("domaine public (CC0)", "public domain (CC0)")),
    "tokyo": (("Le Fushimi-yagura, dans l'enceinte du palais impérial (2005)", "Fushimi Yagura, in the grounds of the Imperial Palace (2005)"), "Fg2", ("domaine public", "public domain")),
    "pekin": (("La porte Tiananmen, la nuit (2009)", "Tiananmen Gate at night (2009)"), "Charlie fong", ("domaine public", "public domain")),
    "bombay": (("L'hôtel Taj Mahal Palace, à Colaba (2016)", "The Taj Mahal Palace Hotel in Colaba (2016)"), "Rahul Soni 23", "CC BY-SA 4.0"),
    "le-caire": (("Le Caire vu d'une tour (2013)", "Cairo seen from a tower (2013)"), "Wael El Sisi", "CC BY-SA 3.0"),
    "lagos": (("Les Civic Towers, la nuit (2018)", "The Civic Towers at night (2018)"), "Omikunle Oladunjoye", "CC BY-SA 4.0"),
    "istanbul": (("La tour de Galata (2023)", "The Galata Tower (2023)"), "GrandEscogriffe", "CC BY-SA 4.0"),
}
from c_villes_photos import PH as _PH  # noqa: E402
for _c in MORE:
    _a, _cr, _l = _PHOTOS[_c["id"]]
    _c["photo"] = P(_c["id"], _a, _cr, _l, _PH[_c["id"]]["file"])
