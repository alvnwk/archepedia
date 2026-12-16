"""Archè · intitulés français et anglais des idéologies de partis (liens de l'encadré Wikipédia → étiquette affichée).

Seules les idéologies de ce dictionnaire sont affichées : les liens vers des personnes, des institutions,
des lieux ou des groupes de population, que certains encadrés mêlent aux idéologies, sont écartés.
Les variantes nationales (« Conservatism in Japan ») sont ramenées au courant général.
"""
import re

FR = {
    "Social democracy": "Social-démocratie", "Conservatism": "Conservatisme", "Liberalism": "Libéralisme", "Right-wing populism": "Populisme de droite",
    "Pro-Europeanism": "Européisme", "Economic liberalism": "Libéralisme économique", "National conservatism": "Conservatisme national",
    "Populism": "Populisme", "Progressivism": "Progressisme", "Social conservatism": "Conservatisme social", "Liberal conservatism": "Conservatisme libéral",
    "Christian democracy": "Démocratie chrétienne", "Social liberalism": "Libéralisme social", "Democratic socialism": "Socialisme démocratique",
    "Euroscepticism": "Euroscepticisme", "Green politics": "Écologisme", "Conservative liberalism": "Libéralisme conservateur",
    "Left-wing populism": "Populisme de gauche", "Nationalism": "Nationalisme", "Left-wing nationalism": "Nationalisme de gauche",
    "Marxism–Leninism": "Marxisme-léninisme", "Big tent": "Attrape-tout", "Communism": "Communisme", "Civic nationalism": "Nationalisme civique",
    "Anti-corruption": "Lutte contre la corruption", "Secularism": "Sécularisme", "Ultranationalism": "Ultranationalisme", "Socialism": "Socialisme",
    "Monarchism": "Monarchisme", "Neoliberalism": "Néolibéralisme", "Islamism": "Islamisme", "Agrarianism": "Agrarisme",
    "Ultraconservatism": "Ultraconservatisme", "Reformism": "Réformisme", "Regionalism": "Régionalisme", "Classical liberalism": "Libéralisme classique",
    "Environmentalism": "Environnementalisme", "Third Way": "Troisième voie", "Left-conservatism": "Conservatisme de gauche", "Left conservatism": "Conservatisme de gauche",
    "Republicanism": "Républicanisme", "Right-libertarianism": "Libertarianisme de droite", "Anti-communism": "Anticommunisme", "Eco-socialism": "Écosocialisme",
    "Minority politics": "Défense des minorités", "Political parties of minorities": "Défense des minorités", "Minority rights": "Défense des minorités",
    "Islamic democracy": "Démocratie islamique", "Authoritarianism": "Autoritarisme", "Statism": "Étatisme", "Nordic agrarian parties": "Agrarisme",
    "Green conservatism": "Conservatisme vert", "Anti-capitalism": "Anticapitalisme", "Serbian nationalism": "Nationalisme serbe",
    "Multiculturalism": "Multiculturalisme", "Social market economy": "Économie sociale de marché", "Socialism of the 21st century": "Socialisme du XXIe siècle",
    "Algerian nationalism": "Nationalisme algérien", "Lebanese nationalism": "Nationalisme libanais", "Palestinian nationalism": "Nationalisme palestinien",
    "Militarism": "Militarisme", "Irish republicanism": "Républicanisme irlandais", "Neo-fascism": "Néofascisme", "Hard Euroscepticism": "Euroscepticisme",
    "Soft Euroscepticism": "Euroscepticisme modéré", "Federalism": "Fédéralisme", "Centrism": "Centrisme", "Russophilia": "Russophilie",
    "Soft Russophilia": "Russophilie", "Socialism with Chinese characteristics": "Socialisme aux caractéristiques chinoises",
    "Japanese nationalism": "Nationalisme japonais", "Libertarian conservatism": "Conservatisme libertarien", "E-democracy": "Démocratie électronique",
    "Khomeinism": "Khomeinisme", "Islamic fundamentalism": "Fondamentalisme islamique", "Pan-Africanism": "Panafricanisme",
    "Greenlandic independence": "Indépendantisme groenlandais", "Labourism": "Travaillisme", "Laborism": "Travaillisme", "Cultural conservatism": "Conservatisme culturel",
    "British unionism": "Unionisme britannique", "Political unitarism": "Unitarisme", "Catalan independence": "Indépendantisme catalan",
    "Anti-Zionism": "Antisionisme", "Liberal Zionism": "Sionisme libéral", "Labor Zionism": "Sionisme travailliste", "Soviet patriotism": "Patriotisme soviétique",
    "Communitarianism": "Communautarisme", "Russian nationalism": "Nationalisme russe", "Marxism": "Marxisme", "Anti-revisionism": "Antirévisionnisme",
    "Localism": "Localisme", "Illiberalism": "Illibéralisme", "European federalism": "Fédéralisme européen", "Christian right": "Droite chrétienne",
    "Economic nationalism": "Nationalisme économique", "Croatian nationalism": "Nationalisme croate", "Anti-establishment": "Antisystème",
    "Sovereigntism": "Souverainisme", "Souverainism": "Souverainisme", "National Democracy": "Démocratie nationale", "Moldovenism": "Moldavisme",
    "Bosniak nationalism": "Nationalisme bosniaque", "Atlanticism": "Atlantisme", "Green liberalism": "Libéralisme vert", "Anti-neoliberalism": "Antinéolibéralisme",
    "Albanian nationalism": "Nationalisme albanais", "Unification of Albania and Kosovo": "Union de l'Albanie et du Kosovo",
    "Constitutional monarchism": "Monarchie constitutionnelle", "Technocracy": "Technocratie", "Armenian nationalism": "Nationalisme arménien",
    "Pragmatism": "Pragmatisme", "Arab nationalism": "Nationalisme arabe", "Moroccan nationalism": "Nationalisme marocain", "Shia Islamism": "Islamisme chiite",
    "Kurdish nationalism": "Nationalisme kurde", "Ketuanan Melayu": "Suprématie malaise (Ketuanan Melayu)", "Pancasila": "Pancasila", "Chavismo": "Chavisme",
    "Ho Chi Minh Thought": "Pensée Hô Chi Minh", "Welfare state": "État-providence", "Multiracialism": "Multiracialisme", "Indigenismo": "Indigénisme",
    "Indigenism": "Indigénisme", "Anti-imperialism": "Anti-impérialisme", "Christian left": "Gauche chrétienne", "Industrialism": "Industrialisme",
    "Agrarian reform": "Réforme agraire", "Centre-right politics": "Centre droit", "Scottish nationalism": "Nationalisme écossais",
    "Scottish independence": "Indépendantisme écossais", "Welsh nationalism": "Nationalisme gallois", "Welsh independence": "Indépendantisme gallois",
    "British nationalism": "Nationalisme britannique", "Ulster loyalism": "Loyalisme d'Ulster", "Basque independence": "Indépendantisme basque",
    "Abertzale left": "Gauche abertzale", "Basque nationalism": "Nationalisme basque", "Direct democracy": "Démocratie directe", "Post-fascism": "Postfascisme",
    "Trumpism": "Trumpisme", "Neo-nationalism": "Néonationalisme", "National liberalism": "Libéralisme national", "Kahanism": "Kahanisme",
    "Putinism": "Poutinisme", "Pan-Slavism": "Panslavisme", "Pacifism": "Pacifisme", "Feminism": "Féminisme", "Fortuynism": "Fortuynisme",
    "Flemish nationalism": "Nationalisme flamand", "Flemish Movement": "Mouvement flamand", "Marxism–Leninism–Maoism": "Marxisme-léninisme-maoïsme",
    "Paternalistic conservatism": "Conservatisme paternaliste", "Illiberal democracy": "Démocratie illibérale", "Libertarian socialism": "Socialisme libertaire",
    "Liberal socialism": "Socialisme libéral", "Völkisch nationalism": "Nationalisme völkisch", "Ecofeminism": "Écoféminisme",
    "Popular socialism": "Socialisme populaire", "Danish nationalism": "Nationalisme danois", "Pirate politics": "Mouvement pirate",
    "Anti-environmentalism": "Anti-écologisme", "Christian nationalism": "Nationalisme chrétien", "Hungarian irredentism": "Irrédentisme hongrois",
    "Transylvanianism": "Transylvanisme", "Cypriotism": "Chypriotisme", "Metaxism": "Métaxisme", "Neo-Nazism": "Néonazisme",
    "Greek Cypriot nationalism": "Nationalisme chypriote grec", "Estonian nationalism": "Nationalisme estonien", "Italophilia": "Italophilie",
    "Slovenian nationalism": "Nationalisme slovène", "Radical centrism": "Centrisme radical", "Valence populism": "Populisme de valence",
    "Ukrainian nationalism": "Nationalisme ukrainien", "Serbian irredentism": "Irrédentisme serbe", "Catch-all party": "Attrape-tout",
    "Catch-all politics": "Attrape-tout", "Montenegrin nationalism": "Nationalisme monténégrin", "Macedonian nationalism": "Nationalisme macédonien",
    "Kemalism": "Kémalisme", "Turkish nationalism": "Nationalisme turc", "United Armenia": "Arménie unie", "Azerbaijani nationalism": "Nationalisme azerbaïdjanais",
    "Engaged Buddhism": "Bouddhisme engagé", "Pluralism": "Pluralisme", "Quebec nationalism": "Nationalisme québécois",
    "Quebec sovereignty movement": "Souverainisme québécois", "Post-neoliberalism": "Postnéolibéralisme", "Corporatism": "Corporatisme",
    "Revolutionary nationalism": "Nationalisme révolutionnaire", "Maoism": "Maoïsme", "Pan-Arabism": "Panarabisme", "Arab socialism": "Socialisme arabe",
    "Berberism": "Berbérisme", "Shia theocracy": "Théocratie chiite", "Guardianship of the Islamic Jurist": "Velayat-e faqih", "Mahdism": "Mahdisme",
    "Iraqi nationalism": "Nationalisme irakien", "Islamic nationalism": "Nationalisme islamique", "Jihadism": "Djihadisme",
    "Right-wing nationalism": "Nationalisme de droite", "Moderate conservatism": "Conservatisme modéré", "Liberal democracy": "Démocratie libérale",
    "Hansonism": "Hansonisme", "Australian nationalism": "Nationalisme australien", "Ultra-royalism": "Ultraroyalisme",
    "Melayu Islam Beraja": "Monarchie islamique malaise (MIB)", "Political Islam": "Islam politique", "Malay nationalism": "Nationalisme malais",
    "Anti-colonial nationalism": "Nationalisme anticolonial", "Bolsonarism": "Bolsonarisme", "African nationalism": "Nationalisme africain",
    "Sankarism": "Sankarisme", "Economic conservatism": "Conservatisme économique", "South Korean nationalism": "Nationalisme sud-coréen",
    "Indonesian nationalism": "Nationalisme indonésien", "Marhaenism": "Marhaénisme", "Developmentalism": "Développementalisme",
    "Sunni Islamism": "Islamisme sunnite", "Revolutionary socialism": "Socialisme révolutionnaire", "Bolivarianism": "Bolivarisme",
    "Pakistani nationalism": "Nationalisme pakistanais", "Conservative democracy": "Démocratie conservatrice", "Pinochetism": "Pinochétisme",
    "Fujimorism": "Fujimorisme", "Anti-Fujimorism": "Antifujimorisme", "Thaksinomics": "Thaksinomics", "Thai nationalism": "Nationalisme thaïlandais",
    "Modern conservatism": "Conservatisme moderne", "Māori rights": "Droits des Maoris", "Tino rangatiratanga": "Autodétermination maorie",
    "Open government": "Gouvernement ouvert", "Tigrayan nationalism": "Nationalisme tigréen", "Amhara nationalism": "Nationalisme amhara",
    "Ethnic nationalism": "Nationalisme ethnique", "Decentralization": "Décentralisation", "Decentralisation": "Décentralisation",
    "Participatory politics": "Démocratie participative", "Religious conservatism": "Conservatisme religieux", "Christian humanism": "Humanisme chrétien",
    "Taiwanese nationalism": "Nationalisme taïwanais", "Chinese nationalism": "Nationalisme chinois", "Three Principles of the People": "Trois principes du peuple",
    "Pragmatic conservatism": "Conservatisme pragmatique", "Singaporean nationalism": "Nationalisme singapourien", "Planned liberalism": "Libéralisme planifié",
    "African socialism": "Socialisme africain", "Progressive conservatism": "Conservatisme progressiste", "Identitarianism": "Identitarisme",
    "Stalinism": "Stalinisme", "Buddhist nationalism": "Nationalisme bouddhiste", "Libyan nationalism": "Nationalisme libyen", "Pan-Islamism": "Panislamisme",
    "Bukelism": "Bukélisme", "Latin American liberation theology": "Théologie de la libération", "Sandinista ideology": "Sandinisme",
    "Christian socialism": "Socialisme chrétien", "Labor rights": "Droits des travailleurs", "Political moderate": "Modération",
    "Autonomism": "Autonomisme", "Self-determination": "Autodétermination", "Labour movement": "Mouvement ouvrier", "Democratic centralism": "Centralisme démocratique",
    "Grassroots politics": "Démocratie de terrain", "Eurocommunism": "Eurocommunisme", "Alter-globalization": "Altermondialisme",
    "French nationalism": "Nationalisme français", "Democracy": "Démocratie", "Realpolitik": "Realpolitik", "Islam and democracy": "Démocratie islamique",
    "Conspiracy theory": "Complotisme", "Ecology": "Écologisme", "Gaullism": "Gaullisme", "Radicalism": "Radicalisme", "Social Gaullism": "Gaullisme social",
    "Ecologism": "Écologisme", "Sovereignism": "Souverainisme", "Economic development": "Développement économique",
}
# Libellés anglais affichés (pour les liens dont le titre n'est pas un bon intitulé)
EN = {"Big tent": "Big tent", "Nordic agrarian parties": "Agrarianism", "Political parties of minorities": "Minority interests",
      "Minority politics": "Minority interests", "Minority rights": "Minority interests", "Hard Euroscepticism": "Euroscepticism",
      "Soft Russophilia": "Russophilia", "Catch-all party": "Big tent", "Catch-all politics": "Big tent", "Laborism": "Labourism",
      "Souverainism": "Sovereigntism", "Sovereignism": "Sovereigntism", "Decentralisation": "Decentralization", "Indigenismo": "Indigenism",
      "Left conservatism": "Left-conservatism", "Islam and democracy": "Islamic democracy", "Political moderate": "Moderation",
      "Centre-right politics": "Centre-right", "Guardianship of the Islamic Jurist": "Guardianship of the Islamic Jurist"}


def norm(title):
    """Titre de lien → clé du dictionnaire (variantes nationales ramenées au courant général)."""
    t = re.sub(r"\s*\(.*?\)$", "", title.replace("&nbsp;", " ")).strip()
    t = t[:1].upper() + t[1:]
    m = re.match(r"(Conservatism|Liberalism|Progressivism|Communism|Republicanism|Federalism|Liberalism and centrism|Liberalism and radicalism) in ", t)
    if m:
        return {"Liberalism and centrism": "Liberalism", "Liberalism and radicalism": "Liberalism"}.get(m.group(1), m.group(1))
    if t == "Modern liberalism in the United States":
        return "Liberalism"
    if t.lower() in ("neo-fascist",):
        return "Neo-fascism"
    if t.lower() in ("labor zionist",):
        return "Labor Zionism"
    if t == "Civic Nationalism":
        return "Civic nationalism"
    if t == "Big Tent":
        return "Big tent"
    if t == "Third way":
        return "Third Way"
    return t


def label(title):
    k = norm(title)
    if k not in FR:
        return None
    return FR[k], EN.get(k, k)
