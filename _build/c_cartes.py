"""Archè : données de la page « Vu sur les cartes » (/fr/cartes/, /maps/).

Chaque carte colore les pays couverts par Archè. Les classements viennent des fiches
(régime, dirigeants, avertissements) ou de listes officielles (UE, OTAN, BRICS).
Mettre à jour en même temps que les fiches.
"""

import re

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
                 "andorra", "canada", "japan", "australia", "morocco", "thailand", "new-zealand", "malaysia", "jordan"],
    "mon_abs": ["vatican", "brunei", "saudi-arabia", "uae", "qatar", "kuwait", "oman", "bahrain"],
    "rep_parl": ["germany", "italy", "israel", "poland", "greece", "finland", "ireland", "czechia", "hungary", "bulgaria", "croatia",
                 "estonia", "latvia", "malta", "slovakia", "slovenia", "iceland", "moldova", "serbia", "montenegro", "north-macedonia",
                 "albania", "kosovo", "san-marino", "georgia", "armenia", "austria", "bosnia", "switzerland", "iraq", "lebanon", "india",
                 "pakistan", "south-africa", "ethiopia", "bangladesh", "singapore", "mongolia"],
    "rep_semi": ["taiwan", "france", "portugal", "romania", "lithuania", "ukraine", "drc", "russia", "palestine"],
    "rep_pres": ["usa", "cyprus", "turkey", "mexico", "algeria", "congo", "senegal", "brazil", "south-korea", "argentina", "indonesia",
                 "tunisia", "egypt", "colombia", "chile", "peru", "belarus", "azerbaijan", "kazakhstan", "nigeria", "kenya", "philippines", "ecuador", "bolivia", "ivory-coast", "ghana", "uruguay", "rwanda", "paraguay", "cameroon"],
    "unique": ["china", "cuba", "iran", "afghanistan", "vietnam", "north-korea"],
    "mil": ["yemen", "myanmar", "libya", "haiti", "madagascar", "burkina-faso", "mali", "niger", "sudan", "syria", "venezuela"],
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
    "yemen": ("se", "Rachad al-Alimi, Conseil présidentiel (Houthis à Sanaa)"),
    "kuwait": ("np", "L'émir Michaal al-Ahmad al-Sabah"),
    "oman": ("np", "Le sultan Haitham ben Tariq"),
    "bahrain": ("np", "Le roi Hamad ben Issa Al Khalifa"),
    "rwanda": ("se", "Paul Kagame, FPR (parti dominant)"),
    "paraguay": ("d", "Pedro Alliana, Parti colorado"),
    "north-korea": ("np", "Kim Jong-un, Parti du travail de Corée"),
    "mongolia": ("cg", "Nyam-Osor Uchral, Parti du peuple mongol"),
    "nigeria": ("cd", "Bola Tinubu, APC"),
    "kenya": ("cd", "William Ruto, UDA"),
    "bangladesh": ("cd", "Tarique Rahman, Parti nationaliste du Bangladesh"),
    "taiwan": ("cg", "Lai Ching-te, Parti démocrate progressiste"),
    "singapore": ("cd", "Lawrence Wong, Parti d'action populaire"),
    "ivory-coast": ("cd", "Alassane Ouattara, RHDP"),
    "ghana": ("cg", "John Mahama, NDC"),
    "uruguay": ("g", "Yamandú Orsi, Frente Amplio"),
    "philippines": ("cd", "Ferdinand Marcos Jr., PFP"),
    "malaysia": ("cg", "Anwar Ibrahim, PKR"),
    "jordan": ("se", "Le roi Abdallah II et Jafar Hassan, indépendant"),
    "ecuador": ("cd", "Daniel Noboa, ADN"),
    "bolivia": ("cd", "Rodrigo Paz, PDC"),
    "thailand": ("d", "Anutin Charnvirakul, Bhumjaithai"),
    "new-zealand": ("cd", "Christopher Luxon, Parti national (affaires courantes)"),
    "kazakhstan": ("se", "Kassym-Jomart Tokaïev, soutenu par Adilet"),
    "vietnam": ("np", "Tô Lâm, Parti communiste du Vietnam"),
    "ethiopia": ("se", "Abiy Ahmed, Parti de la prospérité"),
    "uae": ("np", "Mohammed ben Zayed, président et émir d'Abou Dhabi"),
    "qatar": ("np", "L'émir Tamim ben Hamad Al Thani"),
    "france": ("c", "Emmanuel Macron et Sébastien Lecornu, Renaissance"),
    "germany": ("cd", "Friedrich Merz, CDU"),
    "uk": ("cg", "Andy Burnham, Parti travailliste"),
    "spain": ("cg", "Pedro Sánchez, PSOE"),
    "italy": ("d", "Giorgia Meloni, Fratelli d'Italia"),
    "usa": ("d", "Donald Trump, Parti républicain"),
    "israel": ("c", "Gadi Eisenkot, Yashar (coalition minoritaire allant de la gauche aux ultra-orthodoxes)"),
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
    "myanmar": ("se", "Min Aung Hlaing, pouvoir issu de l'armée (USDP)"),
    "libya": ("se", "Abdel Hamid Dbeibah, gouvernement d'unité nationale (Est contrôlé par Haftar)"),
    "haiti": ("se", "Alix Didier Fils-Aimé, Premier ministre de transition"),
    "cameroon": ("se", "Paul Biya, RDPC (parti dominant)"),
}
ORIENT_EN = {
    "pouvoir issu de l'armée (USDP)": "army-backed rule (USDP)", "gouvernement d'unité nationale (Est contrôlé par Haftar)": "Government of National Unity (east held by Haftar)",
    "Premier ministre de transition": "transitional prime minister", "RDPC (parti dominant)": "CPDM (dominant party)",
    "Conseil présidentiel (Houthis à Sanaa)": "Presidential Council (Houthis in Sanaa)", "L'émir": "Emir", "Le roi": "King",
    "Parti colorado": "Colorado Party", "Parti du travail de Corée": "Workers' Party of Korea", "Parti du peuple mongol": "Mongolian People's Party",
    "Parti travailliste": "Labour Party", "coalition minoritaire allant de la gauche aux ultra-orthodoxes": "minority coalition from the left to the ultra-Orthodox", "Parti républicain": "Republican Party", "sans étiquette": "independent",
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
    "Force populaire": "Popular Force", "Parti communiste de Cuba": "Communist Party of Cuba", "Parti nationaliste du Bangladesh": "Bangladesh Nationalist Party", "Parti démocrate progressiste": "Democratic Progressive Party", "Parti d'action populaire": "People's Action Party", " et ": " and ",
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
BRICS = ["brazil", "russia", "india", "china", "south-africa", "egypt", "iran", "indonesia", "ethiopia", "uae"]

# 6. Indice de démocratie (The Economist Intelligence Unit, édition 2025, publiée en 2026) -----
DEMO_CATS = [
    ("full", ("Démocratie pleine (plus de 8)", "Full democracy (above 8)"), "#1d5e4a"),
    ("flawed", ("Démocratie imparfaite (6 à 8)", "Flawed democracy (6 to 8)"), "#6fae8c"),
    ("hybrid", ("Régime hybride (4 à 6)", "Hybrid regime (4 to 6)"), "#e0b35a"),
    ("auth", ("Régime autoritaire (4 ou moins)", "Authoritarian regime (4 or less)"), "#a8433a"),
    ("na", ("Non évalué", "Not rated"), "#d9dce1"),
]
DEMO = {"myanmar": 0.96, "libya": 2.31, "haiti": 2.81, "cameroon": 2.56, "yemen": 1.95, "kuwait": 2.78, "oman": 3.05, "bahrain": 2.45, "rwanda": 3.34, "paraguay": 6.04, "north-korea": 1.08, "mongolia": 6.5, "bangladesh": 4.27, "taiwan": 8.78, "singapore": 6.18, "ivory-coast": 4.24, "ghana": 6.24, "uruguay": 8.92, "malaysia": 7.11, "philippines": 6.31, "kenya": 5.05, "nigeria": 4.1, "jordan": 3.28, "ecuador": 5.2, "bolivia": 5.38, "thailand": 6.59, "new-zealand": 9.62, "kazakhstan": 2.91, "vietnam": 2.62, "ethiopia": 3.13, "uae": 3.18, "qatar": 3.17, "afghanistan": 0.25, "albania": 6.2, "algeria": 3.55, "argentina": 6.89, "armenia": 5.35, "australia": 8.85, "austria": 8.42,
        "azerbaijan": 2.8, "belarus": 1.99, "belgium": 7.77, "bosnia": 5.23, "brazil": 6.76, "bulgaria": 6.34, "burkina-faso": 2.55,
        "canada": 9.08, "chile": 7.97, "china": 2.24, "colombia": 6.04, "congo": 2.79, "croatia": 6.5, "cuba": 2.58, "cyprus": 7.45,
        "czechia": 8.15, "denmark": 9.42, "drc": 1.92, "egypt": 2.79, "estonia": 8.07, "finland": 9.37, "france": 8.05, "georgia": 4.36,
        "germany": 8.73, "greece": 8.07, "hungary": 6.58, "iceland": 9.38, "india": 6.96, "indonesia": 6.37, "iran": 1.96, "iraq": 3.13,
        "ireland": 9.33, "israel": 7.8, "italy": 7.58, "japan": 8.85, "latvia": 7.73, "lebanon": 3.81, "lithuania": 7.55,
        "luxembourg": 9.08, "madagascar": 5.06, "mali": 2.4, "malta": 7.93, "mexico": 5.4, "moldova": 5.86, "montenegro": 6.73,
        "morocco": 4.97, "netherlands": 8.93, "niger": 1.95, "north-macedonia": 6.28, "norway": 9.81, "pakistan": 2.44,
        "palestine": 3.44, "peru": 5.88, "poland": 7.65, "portugal": 8.28, "romania": 6.11, "russia": 2.03, "saudi-arabia": 2.08,
        "senegal": 6.05, "serbia": 6.3, "slovakia": 6.94, "slovenia": 7.82, "south-africa": 7.16, "south-korea": 7.75, "spain": 8.2,
        "sudan": 1.46, "sweden": 9.35, "switzerland": 9.32, "syria": 1.37, "tunisia": 4.65, "turkey": 4.26, "uk": 8.34,
        "ukraine": 4.79, "usa": 7.65, "venezuela": 2.13}


def demo_cat(s):
    return "na" if s is None else "full" if s > 8 else "flawed" if s > 6 else "hybrid" if s > 4 else "auth"


# 7. Peine de mort (classement d'Amnesty International, repris par Wikipédia) ---------
DEATH_CATS = [
    ("A", ("Abolie pour tous les crimes", "Abolished for all crimes"), "#2f6f8f"),
    ("E", ("Abolie sauf crimes exceptionnels", "Abolished except for exceptional crimes"), "#86b5cc"),
    ("L", ("Maintenue dans la loi, plus appliquée", "Kept in law, no longer applied"), "#e6c27a"),
    ("P", ("Maintenue et appliquée", "Kept and applied"), "#9b3a30"),
]
# clé : (catégorie, année d'abolition ou None, dernière exécution ou None, note FR, note EN)
DEATH = {
    "myanmar": ("P", None, "2022"), "libya": ("L", None, "2010"), "haiti": ("A", "1987", "1972"), "cameroon": ("L", None, "1997"),
    "yemen": ("P", None, "2025"), "kuwait": ("P", None, "2025"), "oman": ("P", None, "2024"), "bahrain": ("P", None, "2019"),
    "rwanda": ("A", "2007", "1998"), "paraguay": ("A", "1992", "1928"), "north-korea": ("P", None, "2025"), "mongolia": ("A", "2017", "2008"),
    "thailand": ("P", None, "2018"), "new-zealand": ("A", "1989", "1957"), "kazakhstan": ("A", "2021", "2003"), "vietnam": ("P", None, "2024"),
    "bangladesh": ("P", None, "2023"), "taiwan": ("P", None, "2025"), "singapore": ("P", None, "2025"),
    "ivory-coast": ("A", "2015", "1960"), "ghana": ("E", "2023", "1993"), "uruguay": ("A", "1907", None),
    "malaysia": ("P", None, "2017"), "philippines": ("A", "2006", "2000"), "kenya": ("L", None, "1987"), "nigeria": ("P", None, "2016"),
    "jordan": ("P", None, "2026"), "ecuador": ("A", "1906", "1884"), "bolivia": ("A", "2009", "1973"),
    "ethiopia": ("P", None, "2007"), "uae": ("P", None, "2025"), "qatar": ("P", None, "2020"),
    "afghanistan": ("P", None, "2021"), "albania": ("A", "2007", "1995"), "algeria": ("L", None, "1993"), "andorra": ("A", "1990", "1943"),
    "argentina": ("A", "2009", "1956"), "armenia": ("A", "1998", None), "australia": ("A", "1985", "1967"), "austria": ("A", "1968", "1950"),
    "azerbaijan": ("A", "1998", "1993"), "belarus": ("P", None, "2024"), "belgium": ("A", "1996", "1950"), "bosnia": ("A", "1998", None),
    "brazil": ("E", "1979", "1876"), "brunei": ("L", None, None), "bulgaria": ("A", "1998", "1989"), "burkina-faso": ("E", "2018", "1988"),
    "canada": ("A", "1999", "1962"), "chile": ("E", "2001", "1985"), "china": ("P", None, "2026"), "colombia": ("A", "1910", "1907"),
    "congo": ("A", "2015", "1982"), "croatia": ("A", "1991", None), "cuba": ("P", None, "2003"), "cyprus": ("A", "2002", "1962"),
    "czechia": ("A", "1990", None), "denmark": ("A", "1978", "1950"), "drc": ("P", None, "2003"), "egypt": ("P", None, "2024"),
    "estonia": ("A", "1998", "1991"), "finland": ("A", "1972", "1944"), "france": ("A", "1981", "1977"), "georgia": ("A", "2006", "1995"),
    "germany": ("A", "1987", "1981"), "greece": ("A", "2004", "1972"), "hungary": ("A", "1990", "1988"), "iceland": ("A", "1928", None),
    "india": ("P", None, "2020"), "indonesia": ("P", None, "2016"), "iran": ("P", None, "2026"), "iraq": ("P", None, "2026"),
    "ireland": ("A", "1990", "1954"), "israel": ("P", None, "1962"), "italy": ("A", "1994", "1947"), "japan": ("P", None, "2026"),
    "kosovo": ("A", "2008", None), "latvia": ("A", "2012", "1996"), "lebanon": ("A", "2026", "2004"), "liechtenstein": ("A", "1989", "1785"),
    "lithuania": ("A", "1998", "1995"), "luxembourg": ("A", "1979", "1949"), "madagascar": ("A", "2014", None), "mali": ("L", None, "1980"),
    "malta": ("A", "2000", None), "mexico": ("A", "2005", "1961"), "moldova": ("A", "2005", None), "monaco": ("A", "1962", "1847"),
    "montenegro": ("A", "1995", None), "morocco": ("L", None, "1993"), "netherlands": ("A", "1982", "1952"), "niger": ("L", None, "1976"),
    "north-macedonia": ("A", "1991", None), "norway": ("A", "1979", "1948"), "pakistan": ("P", None, "2019"), "palestine": ("P", None, "2005"),
    "peru": ("E", "1979", "1979"), "poland": ("A", "1998", "1988"), "portugal": ("A", "1976", "1917"), "romania": ("A", "1990", "1989"),
    "russia": ("L", None, "1996"), "san-marino": ("A", "1865", None), "saudi-arabia": ("P", None, "2025"), "senegal": ("A", "2004", "1967"),
    "serbia": ("A", "1995", None), "slovakia": ("A", "1990", None), "slovenia": ("A", "1991", None), "south-africa": ("A", "1995", "1989"),
    "south-korea": ("L", None, "1997"), "spain": ("A", "1995", "1975"), "sudan": ("P", None, "2025"), "sweden": ("A", "1973", "1910"),
    "switzerland": ("A", "1992", "1944"), "syria": ("P", None, "2024"), "tunisia": ("L", None, "1990"), "turkey": ("A", "2004", "1984"),
    "uk": ("A", "1998", "1964"), "ukraine": ("A", "2000", "1997"), "usa": ("P", None, "2026"), "vatican": ("A", "1969", "1870"),
    "venezuela": ("A", "1863", None),
}
DEATH_NOTE = {
    "israel": ("Rétablie en 2026 pour les actes de terrorisme", "Reinstated in 2026 for acts of terrorism"),
    "usa": ("Selon les États : abolie dans une partie d'entre eux", "Varies by state: abolished in some of them"),
    "russia": ("Moratoire depuis 1996", "Moratorium since 1996"),
}

# 8. Droit de vote des femmes (année d'obtention au niveau national) ------------------------
SUFF_CATS = [
    ("y1", ("Avant 1920", "Before 1920"), "#3d2260"),
    ("y2", ("De 1920 à 1945", "1920 to 1945"), "#6a4a95"),
    ("y3", ("De 1946 à 1969", "1946 to 1969"), "#a68cc8"),
    ("y4", ("1970 ou après", "1970 or later"), "#dccdee"),
    ("none", ("Pas d'élections nationales", "No national elections"), "#9aa1ab"),
]
# clé : (année, note FR, note EN) ; l'année retenue est la première où les femmes ont voté à l'échelle nationale,
# même sous conditions ; la note précise quand le droit est devenu égal à celui des hommes.
SUFF = {
    "myanmar": (1935, "Suffrage limité dès 1922", "Limited suffrage from 1922"), "libya": (1964,), "haiti": (1950,), "cameroon": (1946,),
    "yemen": (1967, "Yémen du Sud ; Yémen du Nord en 1970", "South Yemen; North Yemen in 1970"), "kuwait": (2005,), "oman": (2002, "Vote municipal à Mascate dès 1994", "Municipal vote in Muscat from 1994"),
    "bahrain": (2002, "Aucune élection entre 1973 et 2002", "No elections between 1973 and 2002"), "rwanda": (1961,), "paraguay": (1961,), "north-korea": (1946,), "mongolia": (1924,),
    "thailand": (1932,), "new-zealand": (1893, "Premier pays au monde", "First country in the world"), "kazakhstan": (1917, "Loi électorale russe de 1917", "1917 Russian electoral law"),
    "bangladesh": (1947, "Dans le cadre du Pakistan", "As part of Pakistan"), "taiwan": (1947,), "singapore": (1947,),
    "ivory-coast": (1952,), "ghana": (1954,), "uruguay": (1938, "Droit de vote accordé en 1932", "Right to vote granted in 1932"),
    "malaysia": (1955,), "philippines": (1937,), "kenya": (1963,), "nigeria": (1958, "Dans le Sud ; le Nord en 1976", "In the South; the North in 1976"),
    "jordan": (1974,), "ecuador": (1929, "Premier pays d'Amérique du Sud", "First country in South America"), "bolivia": (1952,),
    "vietnam": (1946,), "ethiopia": (1955,), "uae": (2006, "Collège électoral restreint, hommes et femmes", "Limited electoral college, men and women"),
    "qatar": (1997, "Pour les élections municipales", "For municipal elections"),
    "afghanistan": (1919, "Élections abolies en 1929 ; aucune élection sous les talibans", "Elections abolished in 1929; no elections under the Taliban"),
    "albania": (1945,), "algeria": (1962, "À l'indépendance", "At independence"), "andorra": (1970,), "argentina": (1947,),
    "armenia": (1917, "Loi russe ; loi arménienne en 1919", "Russian law; Armenian law in 1919"),
    "australia": (1902, "Peuples autochtones en 1962", "Indigenous peoples in 1962"), "austria": (1918,), "azerbaijan": (1918,),
    "belarus": (1919,), "belgium": (1948, "Quelques veuves de guerre dès 1919", "Some war widows from 1919"),
    "bosnia": (1945, "Yougoslavie", "Yugoslavia"), "brazil": (1932,), "bulgaria": (1937, "Sous conditions ; égalité en 1944", "With conditions; equality in 1944"),
    "burkina-faso": (1958, "Haute-Volta", "Upper Volta"), "canada": (1918, "Québec en 1940, peuples autochtones en 1960", "Quebec in 1940, Indigenous peoples in 1960"),
    "chile": (1949,), "china": (1949,), "colombia": (1954,), "congo": (1963,), "croatia": (1945, "Yougoslavie", "Yugoslavia"), "cuba": (1934,),
    "cyprus": (1960,), "czechia": (1920, "Tchécoslovaquie", "Czechoslovakia"), "denmark": (1915,), "drc": (1967,), "egypt": (1956,),
    "estonia": (1917,), "finland": (1906, "Premier pays d'Europe", "First country in Europe"), "france": (1944, "Premier vote en 1945", "First vote in 1945"),
    "georgia": (1918,), "germany": (1918,), "greece": (1952, "Élections locales dès 1930", "Local elections from 1930"),
    "hungary": (1919, "Sous conditions ; égalité en 1945", "With conditions; equality in 1945"), "iceland": (1915,),
    "india": (1950, "Vote restreint dans certaines provinces dès 1921", "Restricted vote in some provinces from 1921"),
    "indonesia": (1945,), "iran": (1963,), "iraq": (1980,), "ireland": (1918, "Sous conditions ; égalité en 1922", "With conditions; equality in 1922"),
    "israel": (1948,), "italy": (1945,), "japan": (1945,), "kosovo": (1945, "Yougoslavie", "Yugoslavia"), "latvia": (1917,),
    "lebanon": (1952,), "liechtenstein": (1984, "Dernier pays d'Europe", "Last country in Europe"), "lithuania": (1918,), "luxembourg": (1919,),
    "madagascar": (1959,), "mali": (1956,), "malta": (1947,), "mexico": (1953,), "moldova": (1940,), "monaco": (1962,),
    "montenegro": (1945, "Yougoslavie", "Yugoslavia"), "morocco": (1963,), "netherlands": (1919,), "niger": (1948,),
    "north-macedonia": (1945, "Yougoslavie", "Yugoslavia"), "norway": (1913,), "pakistan": (1947,), "palestine": (1972,), "peru": (1955,),
    "poland": (1918,), "portugal": (1931, "Sous conditions ; égalité en 1976", "With conditions; equality in 1976"),
    "romania": (1939, "Sous conditions ; égalité en 1946", "With conditions; equality in 1946"), "russia": (1917,), "san-marino": (1959,),
    "saudi-arabia": (2015, "Élections municipales uniquement", "Municipal elections only"), "senegal": (1945,),
    "serbia": (1945, "Yougoslavie", "Yugoslavia"), "slovakia": (1920, "Tchécoslovaquie", "Czechoslovakia"), "slovenia": (1945, "Yougoslavie", "Yugoslavia"),
    "south-africa": (1930, "Femmes blanches ; toutes les femmes en 1994", "White women; all women in 1994"), "south-korea": (1948,),
    "spain": (1931, "Supprimé sous Franco, rétabli en 1977", "Suppressed under Franco, restored in 1977"), "sudan": (1964,),
    "sweden": (1919, "Premier vote en 1921", "First vote in 1921"), "switzerland": (1971, "Au niveau fédéral ; dernier canton en 1990", "At federal level; last canton in 1990"),
    "syria": (1949,), "tunisia": (1957,), "turkey": (1934, "Élections locales dès 1930", "Local elections from 1930"),
    "uk": (1918, "Sous conditions ; égalité en 1928", "With conditions; equality in 1928"), "ukraine": (1917,),
    "usa": (1920, "Protection effective du vote en 1965", "Voting rights effectively protected in 1965"), "venezuela": (1946,),
    "brunei": (1959, "Élections suspendues depuis 1962", "Elections suspended since 1962"),
    "vatican": (None, "Le pape est élu par les cardinaux", "The pope is elected by the cardinals"),
}


def suff_cat(y):
    return "none" if y is None else "y1" if y < 1920 else "y2" if y <= 1945 else "y3" if y < 1970 else "y4"


# 9. Prochaines élections nationales (législatives ou présidentielle au suffrage direct) -----
ELEC_CATS = [
    ("e27", ("D'ici fin 2027", "By the end of 2027"), "#0f4d6e"),
    ("e28", ("En 2028", "In 2028"), "#2f7fa8"),
    ("e29", ("En 2029", "In 2029"), "#6fb0d2"),
    ("e30", ("En 2030 ou après", "In 2030 or later"), "#b9daea"),
    ("unset", ("Prévues, sans date fixée", "Planned, no date set"), "#e0a040"),
    ("none", ("Pas d'élection nationale directe", "No direct national election"), "#9aa1ab"),
]
_L = ("Élections législatives", "Parliamentary election")
_P = ("Élection présidentielle", "Presidential election")
_G = ("Élections générales", "General election")
_PL = ("Présidentielle et législatives", "Presidential and parliamentary elections")
# clé : (date FR, date EN, scrutin) ou (catégorie, note FR, note EN) pour les cas sans date
ELEC = {
    "myanmar": ("Vers 2030-2031", "Around 2030-2031", _L), "libya": ("17 février 2027", "17 February 2027", _PL),
    "haiti": ("18 juillet 2027", "18 July 2027", _G), "cameroon": ("7 février 2027", "7 February 2027", ("Législatives et municipales", "Parliamentary and local elections")),
    "yemen": ("none", "Pas d'élection depuis 2012 en raison de la guerre", "No election since 2012 because of the war"),
    "kuwait": ("none", "Assemblée nationale suspendue depuis 2024", "National Assembly suspended since 2024"),
    "oman": ("Octobre 2027", "October 2027", ("Élections au Conseil de la Choura", "Shura Council election")),
    "bahrain": ("Fin 2027", "Late 2027", _L), "rwanda": ("Juillet 2029", "July 2029", _G), "paraguay": ("Avril 2028", "April 2028", _G),
    "north-korea": ("none", "Scrutins à candidat unique", "Single-candidate votes"), "mongolia": ("Février 2027", "February 2027", _P),
    "thailand": ("Au plus tard début 2030", "By early 2030", _L), "kazakhstan": ("2029", "2029", _P), "vietnam": ("2031", "2031", ("Élections à l'Assemblée nationale", "National Assembly election")),
    "ethiopia": ("2031", "2031", _G),
    "bangladesh": ("Février 2031", "February 2031", _L), "taiwan": ("Janvier 2028", "January 2028", _PL), "singapore": ("2029", "2029", _P),
    "ivory-coast": ("Octobre 2030", "October 2030", _P), "ghana": ("7 décembre 2028", "7 December 2028", _G), "uruguay": ("Octobre 2029", "October 2029", _G),
    "nigeria": ("16 janvier 2027", "16 January 2027", _G), "kenya": ("10 août 2027", "10 August 2027", _G),
    "philippines": ("Mai 2028", "May 2028", ("Élections de mi-mandat", "Midterm elections")), "malaysia": ("Au plus tard février 2028", "By February 2028", _G),
    "jordan": ("2028", "2028", _L), "ecuador": ("Février 2029", "February 2029", _G), "bolivia": ("2030", "2030", _G),
    "new-zealand": ("unset", "Parlement sans majorité : nouvelles élections possibles", "Hung parliament: a new election is possible"),
    "uae": ("none", "Pas d'élections au suffrage universel", "No elections by universal suffrage"),
    "qatar": ("none", "Conseil de la Choura nommé depuis 2024", "Shura Council appointed since 2024"),
    "albania": ("Au plus tard juin 2029", "By June 2029", _L), "algeria": ("Septembre 2029", "September 2029", _P),
    "andorra": ("Au plus tard juin 2027", "By June 2027", _L), "argentina": ("Octobre 2027", "October 2027", _G),
    "armenia": ("2031", "2031", _L), "australia": ("2028", "2028", ("Élections fédérales", "Federal election")),
    "austria": ("Automne 2028", "Autumn 2028", _P), "azerbaijan": ("2029", "2029", _L), "belarus": ("Février 2029", "February 2029", _L),
    "belgium": ("Juin 2029", "June 2029", ("Élections fédérales", "Federal election")), "bosnia": ("Octobre 2030", "October 2030", _G),
    "brazil": ("Octobre 2030", "October 2030", _G), "bulgaria": ("Au plus tard 2030", "By 2030", _L),
    "canada": ("Au plus tard octobre 2029", "By October 2029", ("Élection fédérale", "Federal election")),
    "chile": ("Novembre 2029", "November 2029", _PL), "colombia": ("2030", "2030", _PL),
    "congo": ("2027", "2027", _L), "croatia": ("Au plus tard avril 2028", "By April 2028", _L),
    "cuba": ("2028", "2028", ("Élections à l'Assemblée nationale", "National Assembly election")), "cyprus": ("Février 2028", "February 2028", _P),
    "czechia": ("Janvier 2028", "January 2028", _P), "denmark": ("Au plus tard mars 2030", "By March 2030", _L),
    "drc": ("Décembre 2028", "December 2028", _G), "egypt": ("2030", "2030", _P), "estonia": ("7 mars 2027", "7 March 2027", _L),
    "finland": ("18 avril 2027", "18 April 2027", _L), "france": ("Avril 2027", "April 2027", _P),
    "georgia": ("Octobre 2028", "October 2028", _L), "germany": ("Au plus tard mars 2029", "By March 2029", ("Élections fédérales", "Federal election")),
    "greece": ("Printemps 2027", "Spring 2027", _L), "hungary": ("Au plus tard mai 2030", "By May 2030", _L),
    "iceland": ("Juin 2028", "June 2028", _P), "india": ("2029", "2029", _G), "indonesia": ("2029", "2029", _G),
    "iran": ("2028", "2028", _PL), "iraq": ("Fin 2029", "Late 2029", _L), "ireland": ("Au plus tard janvier 2030", "By January 2030", _L),
    "israel": ("2030", "2030", _L), "italy": ("2027", "2027", _G),
    "japan": ("Été 2028", "Summer 2028", ("Élection de la Chambre des conseillers", "House of Councillors election")),
    "kosovo": ("2030", "2030", _L), "latvia": ("Octobre 2030", "October 2030", _L), "lebanon": ("Mai 2028", "May 2028", _L),
    "liechtenstein": ("Février 2029", "February 2029", _L), "lithuania": ("8 octobre 2028", "8 October 2028", _L),
    "luxembourg": ("Au plus tard octobre 2028", "By October 2028", _L), "madagascar": ("Fin 2027", "Late 2027", _P),
    "malta": ("Au plus tard 2031", "By 2031", _L), "mexico": ("Juin 2027", "June 2027", ("Élections intermédiaires", "Midterm elections")),
    "moldova": ("Automne 2028", "Autumn 2028", _P), "monaco": ("Février 2028", "February 2028", ("Élections nationales", "National Council election")),
    "montenegro": ("Au plus tard juin 2027", "By June 2027", _L), "morocco": ("2031", "2031", _L),
    "netherlands": ("Au plus tard mai 2030", "By May 2030", _L), "north-macedonia": ("Printemps 2028", "Spring 2028", _L),
    "norway": ("Septembre 2029", "September 2029", _L), "pakistan": ("2029", "2029", _G),
    "palestine": ("11 septembre 2027", "11 September 2027", _PL), "peru": ("2031", "2031", _G), "poland": ("Automne 2027", "Autumn 2027", _L),
    "portugal": ("Automne 2029", "Autumn 2029", _L), "romania": ("Au plus tard novembre 2028", "By November 2028", _L),
    "russia": ("Mars 2030", "March 2030", _P), "san-marino": ("Au plus tard 2029", "By 2029", _G),
    "senegal": ("2029", "2029", _P), "serbia": ("27 décembre 2026", "27 December 2026", _P),
    "slovakia": ("Au plus tard septembre 2027", "By September 2027", _L), "slovenia": ("Automne 2027", "Autumn 2027", _P),
    "south-africa": ("2029", "2029", _G), "south-korea": ("Avril 2028", "April 2028", _L), "spain": ("2030", "2030", _G),
    "sweden": ("8 septembre 2030", "8 September 2030", _L), "switzerland": ("24 octobre 2027", "24 October 2027", ("Élections fédérales", "Federal election")),
    "tunisia": ("2029", "2029", _P), "turkey": ("Au plus tard mai 2028", "By May 2028", _PL),
    "uk": ("Au plus tard août 2029", "By August 2029", _G), "usa": ("7 novembre 2028", "7 November 2028", _P),
    # sans date
    "burkina-faso": ("unset", "Élections de fin de transition, non fixées", "End-of-transition elections, not scheduled"),
    "mali": ("unset", "Transition militaire, élections non fixées", "Military transition, elections not scheduled"),
    "niger": ("unset", "Fin théorique de la transition en 2030", "Transition due to end in 2030"),
    "sudan": ("unset", "Guerre civile, élections non fixées", "Civil war, elections not scheduled"),
    "ukraine": ("unset", "Reportées tant que dure la loi martiale", "Postponed while martial law lasts"),
    "venezuela": ("unset", "Régionales puis présidentielle, non fixées", "Regional then presidential elections, not scheduled"),
    "afghanistan": ("none", "Pas d'élections sous les talibans", "No elections under the Taliban"),
    "brunei": ("none", "Monarchie absolue", "Absolute monarchy"),
    "china": ("none", "Assemblée élue par les assemblées locales", "Legislature chosen by local assemblies"),
    "saudi-arabia": ("none", "Monarchie absolue", "Absolute monarchy"),
    "syria": ("none", "Assemblée désignée ; transition jusqu'en 2029", "Appointed assembly; transition until 2029"),
    "vatican": ("none", "Le pape est élu par les cardinaux", "The pope is elected by the cardinals"),
}


def elec_cat(datefr):
    y = int(re.findall(r"20\d\d", datefr)[0])
    return "e27" if y <= 2027 else "e28" if y == 2028 else "e29" if y == 2029 else "e30"
