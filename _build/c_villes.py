# Les grandes villes du monde : une fiche courte par ville, affichée sur le globe
# (/fr/villes-du-monde/, /world-cities/). Chaque fait vient des sources listées sous la fiche.
# Champs : id (ancre), name (fr, en), local (nom dans la langue du pays), country (slug Archè),
# iso (code numérique ISO 3166 du pays, celui de la carte world-atlas), lat, lon,
# facts [(libellé, valeur)], secs [(titre, [paragraphes])], photo, src [(titre, url)].

CITIES_DATE = ("24 décembre 2026", "24 December 2026")

CITIES = [
    {
        "id": "alep",
        "name": ("Alep", "Aleppo"),
        "slug": ("alep", "aleppo"),
        "region": (("moyen-orient", "middle-east"), ("Moyen-Orient", "Middle East")),
        "short": ("Deuxième ville de Syrie et l'une des plus anciennes villes habitées sans interruption au monde.",
                  "Syria's second city and one of the oldest continuously inhabited cities in the world."),
        "local": "حلب (Ḥalab)", "local_lang": "ar",
        "country": "syria",
        "iso": "760",
        "lat": 36.20, "lon": 37.16,
        "alert": {"d": ("19 décembre 2026", "19 December 2026"),
                  "t": ("<b>Ville en sortie de guerre.</b> Sous l'autorité du gouvernement de transition depuis fin 2024, avec des affrontements dans les quartiers kurdes jusqu'en janvier 2026 et un attentat en décembre 2025 : la situation peut évoluer rapidement.",
                        "<b>A city emerging from war.</b> Under the transitional government's authority since late 2024, with clashes in the Kurdish districts until January 2026 and an attack in December 2025: the situation can change quickly.")},
        "lead": ("Deuxième ville de Syrie après Damas, Alep est l'une des plus anciennes villes habitées sans interruption au monde. Sa vieille ville est inscrite au patrimoine mondial de l'UNESCO depuis 1986.",
                 "Syria's second city after Damascus, Aleppo is one of the oldest continuously inhabited cities in the world. Its old city has been a UNESCO World Heritage Site since 1986."),
        "facts": [
            (("Pays", "Country"), ("Syrie", "Syria")),
            (("Statut", "Status"), ("Chef-lieu du gouvernorat d'Alep, le plus peuplé du pays", "Capital of the Aleppo Governorate, the country's most populous")),
            (("Population", "Population"), ("2 098 210 habitants (estimation 2021)", "2,098,210 (2021 estimate)")),
            (("Gouverneur", "Governor"), ("Azzam al-Gharib, nommé le 21 décembre 2024 par les autorités de transition", "Azzam al-Gharib, appointed on 21 December 2024 by the transitional authorities")),
            (("Patrimoine", "Heritage"), ("Ancienne ville d'Alep, patrimoine mondial de l'UNESCO (1986)", "Ancient City of Aleppo, UNESCO World Heritage Site (1986)")),
        ],
        "aka": [
            (("Nom arabe", "Arabic name"), ("حلب (Ḥalab)", "حلب (Ḥalab)")),
            (("Surnom", "Nickname"), ("al-Chahba (« la blanche mêlée de noir »)", "al-Shahbaa (\u201cwhite mixed with black\u201d)")),
            (("Nom antique", "Ancient name"), ("Béroé (Beroea), à l'époque grecque et romaine", "Beroea, in Greek and Roman times")),
            (("Habitants", "Inhabitants"), ("les Alépins", "Aleppines")),
        ],
        "stats": [
            (("2 098 210", "2,098,210"), ("habitants (estimation 2021)", "inhabitants (2021 estimate)")),
            (("2e", "2nd"), ("ville de Syrie, après Damas", "city in Syria, after Damascus")),
            (("190 km²", "190 km²"), ("de superficie", "in area")),
            (("379 m", "379 m"), ("d'altitude, sur un plateau", "above sea level, on a plateau")),
            (("≈ 120 km", "≈ 120 km"), ("de la Méditerranée", "from the Mediterranean")),
            (("13 km", "13 km"), ("de souks couverts dans la vieille ville", "of covered souks in the old city")),
            (("UTC+3", "UTC+3"), ("fuseau horaire", "time zone")),
            (("+963 21", "+963 21"), ("indicatif téléphonique", "dialling code")),
        ],
        "blocks": [
            ("region", ("À quelle région appartient Alep ?", "Which region does Aleppo belong to?"), [
                ("kv", [
                    (("Pays", "Country"), ("Syrie", "Syria")),
                    (("Gouvernorat", "Governorate"), ("Alep (l'un des 14 gouvernorats syriens)", "Aleppo (one of Syria's 14 governorates)")),
                    (("District", "District"), ("Mont Siméon (Jabal Semaan), dont Alep est le centre", "Mount Simeon (Jabal Semaan), of which Aleppo is the centre")),
                    (("Grande région", "Wider region"), ("Nord de la Syrie, à 45 km de la frontière turque (poste de Bab al-Hawa)", "Northern Syria, 45 km from the Turkish border (Bab al-Hawa crossing)")),
                ]),
                ("p", ("Le gouvernorat d'Alep est le plus peuplé de Syrie : plus de 4,8 millions d'habitants en 2011, soit près de 23 % de la population du pays. Avec 18 482 km², il est le cinquième par la superficie, soit environ 10 % du territoire syrien.",
                       "The Aleppo Governorate is Syria's most populous: more than 4.8 million inhabitants in 2011, almost 23% of the country's population. With 18,482 km², it is the fifth largest by area, about 10% of Syrian territory.")),
                ("p", ("La ville s'étend sur un plateau traversé par la rivière Queiq. Au nord et à l'ouest, des terres agricoles plantées d'oliviers et de pistachiers ; à l'est, les zones sèches qui annoncent le désert de Syrie.",
                       "The city lies on a plateau crossed by the Queiq river. To the north and west are farmlands planted with olive and pistachio trees; to the east, the dry lands leading to the Syrian Desert.")),
            ]),
            ("gouvernance", ("Qui gouverne Alep ?", "Who governs Aleppo?"), [
                ("p", ("Alep est le chef-lieu du gouvernorat d'Alep. Le gouverneur, nommé par le président de la République, a l'autorité suprême sur la ville et sur tout le gouvernorat. La ville elle-même est administrée au quotidien par un conseil municipal, présidé par un maire. Le premier conseil municipal date de 1868.",
                       "Aleppo is the capital of the Aleppo Governorate. The governor, appointed by the President of the Republic, has supreme authority over the city and the whole governorate. The city itself is run day to day by a city council, headed by a mayor. The first city council dates from 1868.")),
                ("kv", [
                    (("Gouverneur", "Governor"), ("Azzam al-Gharib, depuis le 21 décembre 2024", "Azzam al-Gharib, since 21 December 2024")),
                    (("Nommé par", "Appointed by"), ("les autorités de transition, après la chute du régime de Bachar al-Assad", "the transitional authorities, after the fall of Bashar al-Assad's government")),
                    (("Prédécesseur", "Predecessor"), ("Ahmad Hussein Diab", "Ahmad Hussein Diab")),
                    (("Organe municipal", "Municipal body"), ("Conseil de la ville d'Alep, dirigé par un maire", "Aleppo City Council, headed by a mayor")),
                ]),
                ("p", ("Né en 1985 à Saraqeb (gouvernorat d'Idleb), Azzam al-Gharib est diplômé en chirurgie dentaire de l'université d'Alep. Pendant la guerre civile, il a combattu dans les rangs de l'opposition armée (Ahrar al-Cham, puis le Front du Levant, qu'il a dirigé à partir de 2023) et a été commandant adjoint du 3e corps de l'Armée nationale syrienne.",
                       "Born in 1985 in Saraqib (Idlib Governorate), Azzam al-Gharib graduated in dentistry from the University of Aleppo. During the civil war he fought with the armed opposition (Ahrar al-Sham, then the Levant Front, which he led from 2023) and was deputy commander of the Syrian National Army's Third Corps.")),
            ]),
            ("celebre", ("Pourquoi Alep est connue", "What Aleppo is known for"), [
                ("cards", [
                    (("La citadelle", "The Citadel"), ("Une immense forteresse sur une butte en partie artificielle qui domine la ville de 50 m. Le site remonte au Ier millénaire avant notre ère ; la plupart des bâtiments actuels datent du XIIIe siècle.", "A huge fortress on a partly artificial mound rising 50 m above the city. The site dates back to the 1st millennium BC; most of today's buildings date from the 13th century.")),
                    (("Les souks", "The souks"), ("Le souk al-Madina, environ 13 km de marchés couverts, est présenté comme le plus grand souk couvert du monde. La plupart de ses ruelles datent du XIVe siècle et portent le nom d'un métier.", "Al-Madina Souq, about 13 km of covered markets, is described as the largest covered souk in the world. Most of its lanes date from the 14th century and are named after a trade.")),
                    (("Le savon d'Alep", "Aleppo soap"), ("Fabriqué à l'huile d'olive et à l'huile de laurier, il est considéré comme le premier savon dur au monde. C'est l'un des artisanats encore pratiqués dans la vieille ville.", "Made with olive oil and laurel oil, it is considered the world's first hard soap. It is one of the crafts still practised in the old city.")),
                    (("La cuisine", "The food"), ("Récompensée en 2007 par l'Académie internationale de la gastronomie. Les Alépins ont créé plus de 17 sortes de kebbé ; le kebab halabi compte environ 26 variantes. Les pistaches d'Alep entrent dans la plupart des pâtisseries.", "Awarded a prize by the International Academy of Gastronomy in 2007. Aleppines have created more than 17 kinds of kibbeh; kebab halabi has about 26 variants. Aleppo pistachios go into most pastries.")),
                    (("La musique", "Music"), ("Alep est un grand centre de musique arabe classique : muwashshahs, maqâms et qudud halabiya, inscrites au patrimoine culturel immatériel de l'UNESCO en 2021. Le chanteur Sabah Fakhri en est originaire.", "Aleppo is a major centre of classical Arabic music: muwashshahs, maqams and qudud halabiya, added to UNESCO's intangible cultural heritage list in 2021. The singer Sabah Fakhri came from the city.")),
                    (("La Grande Mosquée", "The Great Mosque"), ("Fondée vers 715 par le calife omeyyade al-Walid Ier. Son minaret de 45 m, élevé en 1090-1092, a été entièrement détruit en mars 2013, pendant la guerre civile.", "Founded around 715 by the Umayyad caliph al-Walid I. Its 45 m minaret, built in 1090–1092, was completely destroyed in March 2013, during the civil war.")),
                    (("Le Codex d'Alep", "The Aleppo Codex"), ("Ce célèbre manuscrit de la Bible hébraïque était conservé dans la Grande Synagogue d'Alep. La ville a longtemps abrité une importante communauté juive, partie pour l'essentiel après 1947.", "This famous manuscript of the Hebrew Bible was kept in the Great Synagogue of Aleppo. The city long had a large Jewish community, most of which left after 1947.")),
                    (("Les villes mortes", "The Dead Cities"), ("À l'ouest d'Alep, des centaines de villages byzantins abandonnés, dont la basilique Saint-Siméon-le-Stylite. Ils sont inscrits au patrimoine mondial depuis 2011 (« Villages antiques du Nord de la Syrie »).", "West of Aleppo lie hundreds of abandoned Byzantine villages, including the Church of Saint Simeon Stylites. They have been a World Heritage Site since 2011 (\u201cAncient Villages of Northern Syria\u201d).")),
                ]),
                ("p", ("Alep apparaît aussi en littérature : le Crime de l'Orient-Express d'Agatha Christie s'ouvre sur le quai de la gare d'Alep, au départ du Taurus Express.",
                       "Aleppo also appears in literature: Agatha Christie's Murder on the Orient Express opens on the platform of Aleppo station, as the Taurus Express is about to leave.")),
            ]),
            ("histoire", ("Une histoire de plusieurs millénaires", "Several thousand years of history"), [
                ("steps", [
                    (("VIe millénaire av. J.-C. ?", "6th millennium BC?"), ("Premiers habitants", "First settlers"), ("Alep pourrait être habitée depuis cette époque, ce qui en fait l'une des plus anciennes villes habitées sans interruption.", "Aleppo may have been inhabited since then, making it one of the oldest continuously inhabited cities.")),
                    (("IIe millénaire av. J.-C.", "2nd millennium BC"), ("Capitale du Yamkhad", "Capital of Yamhad"), ("La ville est la capitale du royaume amorrite du Yamkhad ; les Hittites l'appellent Ḥalpa.", "The city is the capital of the Amorite kingdom of Yamhad; the Hittites call it Ḥalpa.")),
                    (("944", "944"), ("L'émirat hamdanide", "The Hamdanid emirate"), ("Alep devient le siège d'un émirat indépendant sous Sayf al-Dawla et accueille le poète al-Mutanabbi et le philosophe al-Farabi.", "Aleppo becomes the seat of an independent emirate under Sayf al-Dawla and hosts the poet al-Mutanabbi and the philosopher al-Farabi.")),
                    (("1128-1260", "1128–1260"), ("Zenguides et Ayyoubides", "Zengids and Ayyubids"), ("Capitale des Zenguides, puis passée sous Saladin en 1183, la ville est prise par les Mongols de Houlagou le 24 janvier 1260.", "Capital of the Zengids, then under Saladin from 1183, the city is taken by Hulagu's Mongols on 24 January 1260.")),
                    (("1400", "1400"), ("Tamerlan", "Tamerlane"), ("Tamerlan prend et dévaste la ville, alors aux mains des Mamelouks.", "Tamerlane captures and devastates the city, then held by the Mamluks.")),
                    (("1516", "1516"), ("Ville ottomane", "Ottoman city"), ("Alep entre dans l'Empire ottoman, dont elle devient la troisième ville après Constantinople et Le Caire, au bout de la route de la soie.", "Aleppo joins the Ottoman Empire, becoming its third city after Constantinople and Cairo, at the end of the Silk Road.")),
                    (("1822", "1822"), ("Le grand séisme", "The great earthquake"), ("Un séisme ravage la ville, suivi d'épidémies de choléra et de peste ; la population tombe d'environ 400 000 à 110 000 habitants à la fin du siècle.", "An earthquake devastates the city, followed by cholera and plague; the population falls from about 400,000 to 110,000 by the end of the century.")),
                    (("1920-1924", "1920–1924"), ("L'État d'Alep", "The State of Aleppo"), ("Sous mandat français, Alep est la capitale d'un État distinct, fusionné avec celui de Damas en décembre 1924 pour former l'État de Syrie.", "Under the French mandate, Aleppo is the capital of a separate state, merged with that of Damascus in December 1924 to form the State of Syria.")),
                    (("1939", "1939"), ("Perte de l'accès à la mer", "Loss of access to the sea"), ("Après la perte d'une partie de son arrière-pays au profit de la Turquie, Alep perd le sandjak d'Alexandrette (Hatay), son principal débouché maritime.", "Having already lost part of its hinterland to Turkey, Aleppo loses the Sanjak of Alexandretta (Hatay), its main outlet to the sea.")),
                    (("1986", "1986"), ("Patrimoine mondial", "World Heritage"), ("L'ancienne ville d'Alep est inscrite au patrimoine mondial de l'UNESCO.", "The Ancient City of Aleppo is inscribed as a UNESCO World Heritage Site.")),
                ]),
            ]),
            ("guerre", ("Guerre et reconstruction", "War and rebuilding"), [
                ("p", ("De juillet 2012 au 22 décembre 2016, la bataille d'Alep oppose le gouvernement, qui tient l'ouest de la ville, aux rebelles installés à l'est. Les souks et la Grande Mosquée des Omeyyades sont endommagés dès 2012. L'est est assiégé en 2016, avec l'appui de frappes aériennes russes, jusqu'à l'évacuation achevée le 22 décembre 2016. Environ 31 000 personnes ont été tuées.",
                       "From July 2012 to 22 December 2016, the Battle of Aleppo pitted the government, which held the west of the city, against rebels in the east. The souks and the Great Umayyad Mosque were damaged from 2012. The east was besieged in 2016, backed by Russian airstrikes, until the evacuation was completed on 22 December 2016. About 31,000 people were killed.")),
                ("p", ("Selon l'UNESCO, environ 30 % de l'ancienne ville a été détruite pendant les combats. Elle figure sur la liste du patrimoine mondial en péril depuis 2013. La population de la partie est, tenue par l'opposition, était tombée à environ 40 000 habitants en 2015.",
                       "According to UNESCO, about 30% of the ancient city was destroyed in the fighting. It has been on the List of World Heritage in Danger since 2013. The population of the opposition-held east had fallen to about 40,000 by 2015.")),
                ("p", ("La ville a aussi été touchée par le séisme du 6 février 2023.", "The city was also hit by the earthquake of 6 February 2023.")),
            ]),
            ("depuis-2024", ("Depuis 2024", "Since 2024"), [
                ("steps", [
                    (("29-30 nov. 2024", "29–30 Nov 2024"), ("Prise de la ville par l'opposition", "Opposition takes the city"), ("Une offensive menée par Hayat Tahrir al-Cham prend Alep. Le régime de Bachar al-Assad tombe le 8 décembre 2024.", "An offensive led by Hayat Tahrir al-Sham captures Aleppo. Bashar al-Assad's government falls on 8 December 2024.")),
                    (("21 déc. 2024", "21 Dec 2024"), ("Nouveau gouverneur", "New governor"), ("Les autorités de transition nomment Azzam al-Gharib gouverneur d'Alep.", "The transitional authorities appoint Azzam al-Gharib governor of Aleppo.")),
                    (("Déc. 2024 - avr. 2025", "Dec 2024 – Apr 2025"), ("Accords sur les quartiers kurdes", "Agreements on the Kurdish districts"), ("Les quartiers de Cheikh Maqsoud et d'Achrafieh restent sous le contrôle des forces kurdes, en vertu d'accords de décembre 2024 et d'avril 2025.", "The Sheikh Maqsood and Ashrafieh districts remain under Kurdish forces' control, under agreements of December 2024 and April 2025.")),
                    (("5 oct. 2025 - 10 janv. 2026", "5 Oct 2025 – 10 Jan 2026"), ("Affrontements", "Clashes"), ("Des affrontements ont lieu dans ces quartiers ; ils s'achèvent avec leur prise de contrôle par l'armée syrienne.", "Clashes take place in these districts; they end with the Syrian army taking control of them.")),
                    (("31 déc. 2025", "31 Dec 2025"), ("Attentat-suicide près d'une église", "Suicide attack near a church"), ("Un kamikaze tente de viser une église du quartier de Bab al-Faraj ; sa ceinture explose près d'une patrouille, faisant un mort et deux blessés.", "A suicide bomber tries to target a church in the Bab al-Faraj district; his belt explodes near a patrol, killing one and wounding two.")),
                    (("3 mai 2026", "3 May 2026"), ("Tornade", "Tornado"), ("Une tornade classée IF3, la plus forte de l'histoire de la Syrie et la seule à avoir jamais frappé Alep, se forme juste au sud de la ville.", "An IF3 tornado, the strongest in Syria's history and the only one ever to strike Aleppo, forms just south of the city.")),
                ]),
            ]),
            ("population", ("Population et société", "Population and society"), [
                ("bars", (("Population de la ville", "City population")), [("1922", 156748), ("1960", 425467), ("1983", 639000), ("2004", 2132100), ("2016", 1800000), ("2021", 2098210)]),
                ("list", [
                    ("Plus de 80 % des habitants sont musulmans sunnites, surtout des Arabes, puis des Turkmènes et des Kurdes.", "More than 80% of the inhabitants are Sunni Muslims, mainly Arabs, followed by Turkmens and Kurds."),
                    ("Avant la guerre, Alep comptait l'une des plus grandes communautés chrétiennes du Moyen-Orient : un peu plus de 250 000 personnes (environ 12 %), dont beaucoup d'Arméniens. Elles étaient moins de 100 000 début 2017. Une cinquantaine d'églises sont en activité.", "Before the war, Aleppo had one of the largest Christian communities in the Middle East: just over 250,000 people (about 12%), many of them Armenians. There were fewer than 100,000 by early 2017. About fifty churches are in use."),
                    ("Langues : l'arabe (dialecte syrien du Nord-Levant), puis le kurde (kurmandji), le turc parlé par les Turkmènes et l'arménien occidental.", "Languages: Arabic (North Levantine Syrian dialect), then Kurdish (Kurmanji), Turkish spoken by Turkmens, and Western Armenian."),
                    ("Près de la moitié des habitants (environ 1,2 million) vivaient avant la guerre dans 22 quartiers informels.", "Before the war, almost half of the inhabitants (about 1.2 million) lived in 22 informal settlements."),
                ]),
            ]),
            ("economie", ("Économie", "Economy"), [
                ("p", ("Ville de commerce depuis l'Antiquité, Alep était avant la guerre considérée comme la capitale industrielle de la Syrie, avec plus de la moitié des emplois manufacturiers du pays.",
                       "A trading city since antiquity, Aleppo was regarded before the war as Syria's industrial capital, with more than half of the country's manufacturing jobs.")),
                ("list", [
                    ("Principaux secteurs : textile, chimie, pharmacie, agroalimentaire, électroménager, boissons, mécanique et tourisme.", "Main sectors: textiles, chemicals, pharmaceuticals, food processing, electrical goods, beverages, engineering and tourism."),
                    ("Environ 8,5 tonnes d'or transformées chaque année, soit près de 40 % de la production syrienne.", "About 8.5 tonnes of gold processed each year, nearly 40% of Syria's output."),
                    ("La cité industrielle de Cheikh Najjar, au nord-est, couvre 4 412 hectares, l'une des plus grandes de la région.", "The Sheikh Najjar industrial city, to the north-east, covers 4,412 hectares, one of the largest in the region."),
                    ("La chambre de commerce, fondée en 1885, est l'une des plus anciennes du monde arabe.", "The chamber of commerce, founded in 1885, is one of the oldest in the Arab world."),
                    ("En juillet 2022, la centrale thermique d'Alep (200 MW) a été partiellement remise en service après restauration.", "In July 2022, the Aleppo thermal power plant (200 MW) was partly brought back into service after restoration."),
                ]),
            ]),
            ("vivre", ("Vivre à Alep", "Living in Aleppo"), [
                ("kv", [
                    (("Climat", "Climate"), ("Steppe chaude et sèche en été : 6,6 °C en moyenne en janvier, 29,8 °C en juillet ; environ 330 mm de pluie par an, surtout d'octobre à mars", "Hot steppe, dry in summer: 6.6 °C on average in January, 29.8 °C in July; about 330 mm of rain a year, mostly from October to March")),
                    (("Université", "University"), ("Université d'Alep : plus de 60 000 étudiants, 18 facultés ; deux universités privées", "University of Aleppo: more than 60,000 students, 18 faculties; two private universities")),
                    (("Musées", "Museums"), ("Musée national d'Alep, musée de la Citadelle, musée des traditions populaires (Beit Achiqbash)", "National Museum of Aleppo, Citadel Museum, Museum of Popular Traditions (Beit Achiqbash)")),
                    (("Sport", "Sport"), ("Football surtout ; clubs al-Ittihad et al-Hurriya. Stade international d'Alep : 53\u00a0200 places, le plus grand de Syrie", "Mainly football; al-Ittihad and al-Hurriya clubs. Aleppo International Stadium: 53,200 seats, the largest in Syria")),
                    (("Transports", "Transport"), ("Aéroport international d'Alep (ALP) ; siège des Chemins de fer syriens ; autoroutes M4 et M5 vers Damas et la côte", "Aleppo International Airport (ALP); headquarters of Syrian Railways; M4 and M5 motorways to Damascus and the coast")),
                    (("Villes jumelles", "Twin towns"), ("Beyrouth (Liban), Gaziantep, Kilis et Osmangazi (Turquie)", "Beirut (Lebanon), Gaziantep, Kilis and Osmangazi (Turkey)")),
                ]),
            ]),
        ],
        "photo": {
            "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/51/Aleppo_Citadel_entrance_-_seen_from_southeast_9933.jpg/960px-Aleppo_Citadel_entrance_-_seen_from_southeast_9933.jpg",
            "w": 960, "h": 639,
            "alt": ("L'entrée de la citadelle d'Alep, vue du sud-est (2010)", "The entrance to the Citadel of Aleppo, seen from the south-east (2010)"),
            "credit": "Dosseman", "lic": "CC BY-SA 4.0",
            "page": "https://commons.wikimedia.org/wiki/File:Aleppo_Citadel_entrance_-_seen_from_southeast_9933.jpg",
        },
        "src": [
            ("Wikipedia : Aleppo", "https://en.wikipedia.org/wiki/Aleppo"),
            ("Wikipedia : Battle of Aleppo (2012–2016)", "https://en.wikipedia.org/wiki/Battle_of_Aleppo_(2012%E2%80%932016)"),
            ("Wikipedia : Battle of Aleppo (2024)", "https://en.wikipedia.org/wiki/Battle_of_Aleppo_(2024)"),
            ("Wikipedia : Aleppo clashes (2025–2026)", "https://en.wikipedia.org/wiki/Aleppo_clashes_(2025%E2%80%932026)"),
            ("Wikipedia : Azzam al-Gharib", "https://en.wikipedia.org/wiki/Azzam_al-Gharib"),
            ("Wikipedia : Aleppo Governorate", "https://en.wikipedia.org/wiki/Aleppo_Governorate"),
            ("Wikipedia : Ancient Aleppo", "https://en.wikipedia.org/wiki/Ancient_Aleppo"),
            ("Wikipedia : List of World Heritage in Danger", "https://en.wikipedia.org/wiki/List_of_World_Heritage_in_Danger"),
            ("UNESCO : Ancient City of Aleppo", "https://whc.unesco.org/en/list/21"),
        ],
    },
]

from c_villes_monde import MORE  # noqa: E402
CITIES += MORE
from c_villes_monde2 import MORE2  # noqa: E402
CITIES += MORE2
