# Les grandes villes du monde : une fiche courte par ville, affichée sur le globe
# (/fr/villes-du-monde/, /world-cities/). Chaque fait vient des sources listées sous la fiche.
# Champs : id (ancre), name (fr, en), local (nom dans la langue du pays), country (slug Archè),
# iso (code numérique ISO 3166 du pays, celui de la carte world-atlas), lat, lon,
# facts [(libellé, valeur)], secs [(titre, [paragraphes])], photo, src [(titre, url)].

CITIES_DATE = ("19 décembre 2026", "19 December 2026")

CITIES = [
    {
        "id": "alep",
        "name": ("Alep", "Aleppo"),
        "slug": ("alep", "aleppo"),
        "short": ("Deuxième ville de Syrie et l'une des plus anciennes villes habitées sans interruption au monde.",
                  "Syria's second city and one of the oldest continuously inhabited cities in the world."),
        "local": "حلب (Ḥalab)",
        "country": "syria",
        "iso": "760",
        "lat": 36.20, "lon": 37.16,
        "lead": ("Deuxième ville de Syrie après Damas, Alep est l'une des plus anciennes villes habitées sans interruption au monde. Sa vieille ville est inscrite au patrimoine mondial de l'UNESCO depuis 1986.",
                 "Syria's second city after Damascus, Aleppo is one of the oldest continuously inhabited cities in the world. Its old city has been a UNESCO World Heritage Site since 1986."),
        "facts": [
            (("Pays", "Country"), ("Syrie", "Syria")),
            (("Statut", "Status"), ("Chef-lieu du gouvernorat d'Alep, le plus peuplé du pays", "Capital of the Aleppo Governorate, the country's most populous")),
            (("Population", "Population"), ("2 098 210 habitants (estimation 2021)", "2,098,210 (2021 estimate)")),
            (("Gouverneur", "Governor"), ("Azzam al-Gharib, nommé le 21 décembre 2024 par les autorités de transition", "Azzam al-Gharib, appointed on 21 December 2024 by the transitional authorities")),
            (("Patrimoine", "Heritage"), ("Ancienne ville d'Alep, patrimoine mondial de l'UNESCO (1986)", "Ancient City of Aleppo, UNESCO World Heritage Site (1986)")),
        ],
        "secs": [
            (("Une ville de carrefour", "A crossroads city"), [
                ("Habitée peut-être depuis le VIe millénaire avant notre ère, Alep fut la capitale du royaume amorrite du Yamkhad. Elle devint ensuite un point d'arrivée de la route de la soie et, sous l'Empire ottoman, sa troisième ville après Constantinople et Le Caire.",
                 "Possibly inhabited since the 6th millennium BC, Aleppo was the capital of the Amorite kingdom of Yamhad. It later became an end point of the Silk Road and, under the Ottoman Empire, its third city after Constantinople and Cairo."),
                ("Son rôle commercial déclina après l'ouverture du canal de Suez en 1869. Après la Première Guerre mondiale, la ville perdit une partie de son arrière-pays, rattachée à la Turquie, puis la région d'Antioche et d'Alexandrette en 1939.",
                 "Its trading role declined after the Suez Canal opened in 1869. After the First World War the city lost part of its hinterland to Turkey, then the Antioch and Alexandretta region in 1939."),
            ]),
            (("Guerre et reconstruction", "War and rebuilding"), [
                ("De juillet 2012 au 22 décembre 2016, la bataille d'Alep oppose le gouvernement, qui tient l'ouest de la ville, aux rebelles installés à l'est. Les souks et la Grande Mosquée des Omeyyades sont endommagés dès 2012. L'est est assiégé en 2016, avec l'appui de frappes aériennes russes, jusqu'à l'évacuation achevée le 22 décembre 2016. Environ 31 000 personnes ont été tuées.",
                 "From July 2012 to 22 December 2016, the Battle of Aleppo pitted the government, which held the west of the city, against rebels in the east. The souks and the Great Umayyad Mosque were damaged from 2012. The east was besieged in 2016, backed by Russian airstrikes, until the evacuation was completed on 22 December 2016. About 31,000 people were killed."),
                ("La ville a aussi été touchée par le séisme du 6 février 2023.",
                 "The city was also hit by the earthquake of 6 February 2023."),
            ]),
            (("Depuis 2024", "Since 2024"), [
                ("Les 29 et 30 novembre 2024, une offensive de l'opposition menée par Hayat Tahrir al-Cham prend la ville. Le régime de Bachar al-Assad tombe le 8 décembre 2024.",
                 "On 29 and 30 November 2024, an opposition offensive led by Hayat Tahrir al-Sham captured the city. Bashar al-Assad's government fell on 8 December 2024."),
                ("Les quartiers kurdes de Cheikh Maqsoud et d'Achrafieh restent sous le contrôle des forces kurdes en vertu d'accords de décembre 2024 et d'avril 2025. Des affrontements y ont lieu du 5 octobre 2025 au 10 janvier 2026 ; ils s'achèvent avec la prise de contrôle de ces quartiers par l'armée syrienne.",
                 "The Kurdish districts of Sheikh Maqsood and Ashrafieh remained under Kurdish forces' control under agreements of December 2024 and April 2025. Clashes took place there from 5 October 2025 to 10 January 2026, ending with the Syrian army taking control of the districts."),
                ("Le 3 mai 2026, une tornade classée IF3, la plus forte jamais observée en Syrie, frappe la région d'Alep.",
                 "On 3 May 2026, an IF3 tornado, the strongest ever recorded in Syria, struck the Aleppo area."),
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
            ("UNESCO : Ancient City of Aleppo", "https://whc.unesco.org/en/list/21"),
        ],
    },
]
