"""Archè : données de la page « Vu sur les cartes » (/fr/cartes/, /maps/).

Chaque carte colore les pays couverts par Archè. Les classements viennent des fiches
(régime, dirigeants, avertissements) ou de listes officielles (UE, OTAN, BRICS).
Mettre à jour en même temps que les fiches.
"""

DATE = ("8 décembre 2026", "8 December 2026")

# 1. Organisation du pouvoir ------------------------------------------------
REGIME_CATS = [
    ("mon_parl", ("Monarchie parlementaire ou constitutionnelle", "Parliamentary or constitutional monarchy"), "#7a6bb0"),
    ("mon_abs", ("Monarchie absolue", "Absolute monarchy"), "#3f2f7a"),
    ("rep_parl", ("République parlementaire", "Parliamentary republic"), "#2f7fb5"),
    ("rep_semi", ("République semi-présidentielle", "Semi-presidential republic"), "#4fb3a9"),
    ("rep_pres", ("République présidentielle", "Presidential republic"), "#c9a96e"),
    ("unique", ("Parti unique ou régime religieux", "One-party state or religious regime"), "#a3342a"),
    ("mil", ("Pouvoir militaire ou transition", "Military rule or transition"), "#5b6270"),
]
REGIME = {
    "mon_parl": ["uk", "spain", "netherlands", "belgium", "sweden", "denmark", "norway", "luxembourg", "liechtenstein", "monaco",
                 "andorra", "canada", "japan", "australia", "morocco"],
    "mon_abs": ["vatican", "brunei", "saudi-arabia"],
    "rep_parl": ["germany", "italy", "israel", "poland", "greece", "finland", "ireland", "czechia", "hungary", "bulgaria", "croatia",
                 "estonia", "latvia", "malta", "slovakia", "slovenia", "iceland", "moldova", "serbia", "montenegro", "north-macedonia",
                 "albania", "kosovo", "san-marino", "georgia", "armenia", "austria", "bosnia", "switzerland", "iraq", "lebanon", "india",
                 "pakistan", "south-africa"],
    "rep_semi": ["france", "portugal", "romania", "lithuania", "ukraine", "drc", "russia", "palestine"],
    "rep_pres": ["usa", "cyprus", "turkey", "mexico", "algeria", "congo", "senegal", "brazil", "south-korea", "argentina", "indonesia",
                 "tunisia", "egypt", "colombia", "chile", "peru", "belarus", "azerbaijan"],
    "unique": ["china", "cuba", "iran", "afghanistan"],
    "mil": ["madagascar", "burkina-faso", "mali", "niger", "sudan", "syria", "venezuela"],
}

# 2. Orientation politique de l'exécutif -----------------------------------
ORIENT_CATS = [
    ("g", ("Gauche", "Left"), "#b5413a"),
    ("cg", ("Centre gauche", "Centre-left"), "#e58c7d"),
    ("c", ("Centre", "Centre"), "#e3c46a"),
    ("cd", ("Centre droit", "Centre-right"), "#7fa7d6"),
    ("d", ("Droite", "Right"), "#24508f"),
    ("se", ("Sans étiquette, collégial ou non classé", "Independent, collegial or unclassified"), "#a7adb8"),
    ("np", ("Pas de pluralisme partisan", "No party pluralism"), "#5b6270"),
]
# clé : (catégorie, qui dirige l'exécutif et son parti)
ORIENT = {
    "france": ("c", "Emmanuel Macron et Sébastien Lecornu, Renaissance"),
    "germany": ("cd", "Friedrich Merz, CDU"),
    "uk": ("cg", "Andy Burnham, Parti travailliste"),
    "spain": ("cg", "Pedro Sánchez, PSOE"),
    "italy": ("d", "Giorgia Meloni, Fratelli d'Italia"),
    "usa": ("d", "Donald Trump, Parti républicain"),
    "israel": ("d", "Benjamin Netanyahu, Likoud"),
    "russia": ("se", "Vladimir Poutine, sans étiquette (soutenu par Russie unie)"),
    "netherlands": ("c", "Rob Jetten, D66"),
    "belgium": ("cd", "Bart De Wever, N-VA"),
    "poland": ("c", "Donald Tusk, Coalition civique"),
    "portugal": ("cd", "Luís Montenegro, PSD"),
    "sweden": ("cd", "Ulf Kristersson, Modérés"),
    "austria": ("cd", "Christian Stocker, ÖVP"),
    "greece": ("cd", "Kyriakos Mitsotakis, Nouvelle Démocratie"),
    "denmark": ("cg", "Mette Frederiksen, sociaux-démocrates"),
    "finland": ("cd", "Petteri Orpo, Coalition nationale"),
    "ireland": ("c", "Micheál Martin, Fianna Fáil"),
    "czechia": ("d", "Andrej Babiš, ANO"),
    "hungary": ("cd", "Péter Magyar, Tisza"),
    "romania": ("se", "Nicușor Dan (indépendant) et Luca Niculescu"),
    "switzerland": ("se", "Conseil fédéral collégial (UDC, PLR, PS, Centre)"),
    "norway": ("cg", "Jonas Gahr Støre, Parti travailliste"),
    "bulgaria": ("se", "Rumen Radev, coalition personnelle"),
    "croatia": ("cd", "Andrej Plenković, HDZ"),
    "cyprus": ("se", "Nikos Christodoulides, indépendant"),
    "estonia": ("cd", "Kristen Michal, Parti de la réforme"),
    "latvia": ("cd", "Andris Kulbergs, Liste unie"),
    "lithuania": ("cg", "Mindaugas Sinkevičius, sociaux-démocrates"),
    "luxembourg": ("cd", "Luc Frieden, CSV"),
    "malta": ("cg", "Robert Abela, Parti travailliste"),
    "slovakia": ("g", "Robert Fico, Smer"),
    "slovenia": ("d", "Janez Janša, SDS"),
    "iceland": ("cg", "Kristrún Frostadóttir, Alliance sociale-démocrate"),
    "ukraine": ("c", "Volodymyr Zelensky, Serviteur du peuple"),
    "moldova": ("cd", "Maia Sandu et Vasile Tofan, PAS"),
    "belarus": ("se", "Alexandre Loukachenko, sans étiquette"),
    "serbia": ("se", "Gouvernement chargé des affaires courantes"),
    "bosnia": ("se", "Présidence collégiale à trois membres"),
    "montenegro": ("c", "Milojko Spajić, L'Europe maintenant"),
    "north-macedonia": ("cd", "Hristijan Mickoski, VMRO-DPMNE"),
    "albania": ("cg", "Edi Rama, Parti socialiste"),
    "kosovo": ("cg", "Albin Kurti, Vetëvendosje"),
    "andorra": ("cd", "Xavier Espot Zamora, Démocrates pour Andorre"),
    "monaco": ("se", "Christophe Mirmand, ministre d'État nommé par le prince"),
    "san-marino": ("cd", "Coalition menée par le PDCS"),
    "liechtenstein": ("cd", "Brigitte Haas, Union patriotique"),
    "vatican": ("np", "Le pape Léon XIV, monarque"),
    "turkey": ("d", "Recep Tayyip Erdoğan, AKP"),
    "georgia": ("d", "Irakli Kobakhidze, Rêve géorgien"),
    "armenia": ("c", "Nikol Pachinian, Contrat civil"),
    "azerbaijan": ("se", "Ilham Aliyev, Nouvel Azerbaïdjan (parti dominant)"),
    "canada": ("c", "Mark Carney, Parti libéral"),
    "mexico": ("g", "Claudia Sheinbaum, Morena"),
    "china": ("np", "Xi Jinping, Parti communiste chinois"),
    "japan": ("cd", "Sanae Takaichi, PLD"),
    "algeria": ("se", "Abdelmadjid Tebboune, indépendant"),
    "morocco": ("c", "Fatima Ezzahra El Mansouri, PAM (le roi garde l'essentiel du pouvoir)"),
    "madagascar": ("np", "Colonel Michaël Randrianirina, pouvoir militaire"),
    "burkina-faso": ("np", "Capitaine Ibrahim Traoré, pouvoir militaire"),
    "congo": ("se", "Denis Sassou Nguesso, PCT (parti dominant)"),
    "senegal": ("g", "Bassirou Diomaye Faye, Pastef"),
    "drc": ("cg", "Félix Tshisekedi, UDPS"),
    "iran": ("np", "Le guide suprême Mojtaba Khamenei"),
    "iraq": ("se", "Ali al-Zaidi, candidat de compromis"),
    "lebanon": ("se", "Joseph Aoun et Nawaf Salam, indépendants"),
    "australia": ("cg", "Anthony Albanese, Parti travailliste"),
    "brunei": ("np", "Le sultan Hassanal Bolkiah"),
    "india": ("d", "Narendra Modi, BJP"),
    "brazil": ("cg", "Lula, Parti des travailleurs"),
    "saudi-arabia": ("np", "Le roi Salmane et le prince héritier Mohammed ben Salmane"),
    "south-africa": ("cg", "Cyril Ramaphosa, ANC"),
    "south-korea": ("c", "Lee Jae-myung, Parti démocrate"),
    "argentina": ("d", "Javier Milei, La Libertad Avanza"),
    "indonesia": ("cd", "Prabowo Subianto, Gerindra"),
    "syria": ("np", "Ahmed al-Charaa, pouvoir de transition"),
    "palestine": ("cg", "Mahmoud Abbas, Fatah"),
    "sudan": ("np", "Général Abdel Fattah al-Burhan, pouvoir militaire"),
    "venezuela": ("g", "Delcy Rodríguez, PSUV (intérim)"),
    "mali": ("np", "Général Assimi Goïta, junte"),
    "niger": ("np", "Général Abdourahamane Tiani, junte"),
    "afghanistan": ("np", "Hibatullah Akhundzada, talibans"),
    "pakistan": ("cd", "Shehbaz Sharif, PML-N"),
    "tunisia": ("se", "Kaïs Saïed, indépendant"),
    "egypt": ("se", "Abdel Fattah al-Sissi, indépendant"),
    "colombia": ("d", "Abelardo de la Espriella, Défenseurs de la patrie"),
    "chile": ("d", "José Antonio Kast, Parti républicain"),
    "peru": ("d", "Keiko Fujimori, Force populaire"),
    "cuba": ("np", "Miguel Díaz-Canel, Parti communiste de Cuba"),
}
ORIENT_EN = {
    "Parti travailliste": "Labour Party", "Parti républicain": "Republican Party", "sans étiquette": "independent",
    "soutenu par Russie unie": "backed by United Russia", "Coalition civique": "Civic Coalition", "Modérés": "Moderates",
    "Nouvelle Démocratie": "New Democracy", "sociaux-démocrates": "Social Democrats", "Coalition nationale": "National Coalition",
    "indépendant": "independent", "indépendants": "independents", "Conseil fédéral collégial": "Collegial Federal Council",
    "coalition personnelle": "personal coalition", "Parti de la réforme": "Reform Party", "Liste unie": "United List",
    "Alliance sociale-démocrate": "Social Democratic Alliance", "Serviteur du peuple": "Servant of the People",
    "Gouvernement chargé des affaires courantes": "Caretaker government", "Présidence collégiale à trois membres": "Three-member collegial presidency",
    "L'Europe maintenant": "Europe Now", "Parti socialiste": "Socialist Party", "Démocrates pour Andorre": "Democrats for Andorra",
    "ministre d'État nommé par le prince": "Minister of State appointed by the prince", "Coalition menée par le PDCS": "PDCS-led coalition",
    "Union patriotique": "Patriotic Union", "Le pape Léon XIV, monarque": "Pope Leo XIV, monarch", "Rêve géorgien": "Georgian Dream",
    "Contrat civil": "Civil Contract", "Nouvel Azerbaïdjan (parti dominant)": "New Azerbaijan (dominant party)", "Parti libéral": "Liberal Party",
    "Parti communiste chinois": "Chinese Communist Party", "le roi garde l'essentiel du pouvoir": "the king keeps most power",
    "pouvoir militaire": "military rule", "Colonel Michaël": "Colonel Michael", "Capitaine": "Captain", "(parti dominant)": "(dominant party)",
    "Le guide suprême": "Supreme Leader", "candidat de compromis": "compromise candidate", "Le sultan": "Sultan",
    "Parti des travailleurs": "Workers' Party", "Le roi Salmane et le prince héritier Mohammed ben Salmane": "King Salman and Crown Prince Mohammed bin Salman",
    "Parti démocrate": "Democratic Party", "pouvoir de transition": "transitional authority", "Général": "General",
    "(intérim)": "(interim)", "junte": "junta", "talibans": "Taliban", "Défenseurs de la patrie": "Defenders of the Homeland",
    "Force populaire": "Popular Force", "Parti communiste de Cuba": "Communist Party of Cuba", " et ": " and ",
}

# 3. Alertes : reprises des avertissements des fiches (C.ALERTS) -------------
ALERT_CATS = [
    ("war", ("Guerre ou conflit armé", "War or armed conflict"), "#a3342a"),
    ("crisis", ("Crise, transition ou situation fragile", "Crisis, transition or fragile situation"), "#e0a040"),
    ("none", ("Pas d'avertissement", "No warning"), "#9fc3a4"),
]

# 4. Femmes au pouvoir (d'après les fiches) ------------------------------------
WOMEN_CATS = [
    ("both", ("Une femme dirige l'État et le gouvernement", "A woman leads both state and government"), "#7b2d6b"),
    ("state", ("Une femme est cheffe de l'État", "A woman is head of state"), "#c06aa8"),
    ("gov", ("Une femme dirige le gouvernement", "A woman leads the government"), "#e7a9cf"),
    ("men", ("Des hommes aux deux fonctions", "Men in both roles"), "#cfd3da"),
]
WOMEN = {
    "both": {"iceland": "Halla Tómasdóttir et Kristrún Frostadóttir", "mexico": "Claudia Sheinbaum", "peru": "Keiko Fujimori",
             "venezuela": "Delcy Rodríguez (intérim)"},
    "state": {"ireland": "Catherine Connolly", "bulgaria": "Iliana Iotova", "estonia": "Ülle Madise", "malta": "Myriam Spiteri Debono",
              "slovenia": "Nataša Pirc Musar", "moldova": "Maia Sandu", "north-macedonia": "Gordana Siljanovska-Davkova",
              "kosovo": "Justina Shiroka Pula", "india": "Droupadi Murmu"},
    "gov": {"italy": "Giorgia Meloni", "denmark": "Mette Frederiksen", "liechtenstein": "Brigitte Haas", "japan": "Sanae Takaichi",
            "morocco": "Fatima Ezzahra El Mansouri", "drc": "Judith Suminwa", "tunisia": "Sarra Zaafrani Zenzri"},
}

# 5. Alliances -----------------------------------------------------------------
ALLY_CATS = [
    ("natoeu", ("Membre de l'OTAN et de l'UE", "NATO and EU member"), "#24508f"),
    ("nato", ("Membre de l'OTAN (hors UE)", "NATO member (outside the EU)"), "#7fa7d6"),
    ("eu", ("Membre de l'UE (hors OTAN)", "EU member (outside NATO)"), "#c9a96e"),
    ("brics", ("Membre des BRICS", "BRICS member"), "#a3342a"),
    ("other", ("Ni OTAN, ni UE, ni BRICS", "Neither NATO, EU nor BRICS"), "#cfd3da"),
]
EU27 = ["austria", "belgium", "bulgaria", "croatia", "cyprus", "czechia", "denmark", "estonia", "finland", "france", "germany", "greece",
        "hungary", "ireland", "italy", "latvia", "lithuania", "luxembourg", "malta", "netherlands", "poland", "portugal", "romania",
        "slovakia", "slovenia", "spain", "sweden"]
NATO32 = ["albania", "belgium", "bulgaria", "canada", "croatia", "czechia", "denmark", "estonia", "finland", "france", "germany", "greece",
          "hungary", "iceland", "italy", "latvia", "lithuania", "luxembourg", "montenegro", "netherlands", "north-macedonia", "norway",
          "poland", "portugal", "romania", "slovakia", "slovenia", "spain", "sweden", "turkey", "uk", "usa"]
# Membres pleins reconnus par l'ensemble des sources (l'Arabie saoudite, invitée, n'a pas confirmé son adhésion)
BRICS = ["brazil", "russia", "india", "china", "south-africa", "egypt", "iran", "indonesia"]
