"""Archè · Éthiopie / Ethiopia. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, SECTIONS

D9 = ("9 décembre 2026", "9 December 2026")
EAF = ("Afrique de l'Est", "East Africa")

ET = {
    "name": ("Éthiopie", "Ethiopia"),
    "date": D9,
    "region": EAF,
    "desc": ("La vie politique éthiopienne en clair : le Premier ministre Abiy Ahmed et le Parti de la prospérité, les élections de juin 2026, la reprise de la guerre au Tigré, la rupture avec l'Érythrée, le fédéralisme ethnique et les enjeux. Archè, une création Nova Civic.",
             "Ethiopian politics explained: Prime Minister Abiy Ahmed and the Prosperity Party, the June 2026 election, the renewed war in Tigray, the break with Eritrea, ethnic federalism and the issues. Archè, a Nova Civic creation."),
    "flag": ["#078930", "#078930", "#fcdd09", "#da121a", "#da121a"],
    "lead": ("Deuxième pays le plus peuplé d'Afrique, siège de l'Union africaine, l'Éthiopie est une république fédérale parlementaire divisée en régions fondées sur l'appartenance ethnique. Arrivé au pouvoir en 2018 et prix Nobel de la paix en 2019, Abiy Ahmed a ensuite mené une guerre dévastatrice contre les autorités du Tigré (2020-2022). Son Parti de la prospérité a remporté 438 sièges aux élections de juin 2026, sans vote au Tigré. Depuis septembre 2026, les combats ont repris dans le nord, l'Érythrée voisine est entrée dans le conflit et les deux pays ont rompu leurs relations.",
             "Africa's second most populous country and seat of the African Union, Ethiopia is a federal parliamentary republic divided into regions based on ethnicity. In power since 2018 and Nobel Peace Prize laureate in 2019, Abiy Ahmed then waged a devastating war against Tigray's authorities (2020-2022). His Prosperity Party won 438 seats in the June 2026 election, with no voting in Tigray. Since September 2026, fighting has resumed in the north, neighbouring Eritrea has entered the conflict and the two countries have broken off relations."),
    "facts": [
        (("Régime", "System"), ("République fédérale parlementaire", "Federal parliamentary republic"), ("Constitution de 1995", "1995 constitution")),
        (("Premier ministre", "Prime Minister"), ("Abiy Ahmed (Parti de la prospérité)", "Abiy Ahmed (Prosperity Party)"), ("Depuis avril 2018, réélu le 5 octobre 2026", "Since April 2018, re-elected on 5 October 2026")),
        (("Président", "President"), ("Taye Atske Selassie", "Taye Atske Selassie"), ("Depuis octobre 2024, rôle surtout honorifique", "Since October 2024, a largely ceremonial role")),
        (("Parlement", "Parliament"), ("Chambre des représentants (547) et Chambre de la Fédération", "House of Peoples' Representatives (547) and House of Federation"), ("438 sièges pour le parti au pouvoir", "438 seats for the ruling party")),
        (("Dernières élections", "Last election"), ("1er juin 2026", "1 June 2026"), ("Pas de vote au Tigré", "No voting in Tigray")),
        (("Conflits", "Conflicts"), ("Tigré, Amhara (Fano), Oromia (OLA)", "Tigray, Amhara (Fano), Oromia (OLA)"), ("Rupture avec l'Érythrée en octobre 2026", "Break with Eritrea in October 2026")),
        (("Capitale", "Capital"), ("Addis-Abeba", "Addis Ababa"), ("Environ 130 millions d'habitants", "About 130 million people")),
        (("Dans le monde", "In the world"), ("Membre des BRICS depuis 2024", "BRICS member since 2024"), ("Siège de l'Union africaine", "Seat of the African Union")),
    ],
    "sections": SECTIONS,
    "agenda": {
        "next": [
            {"d": ("En cours", "Ongoing"), "h": ("Guerre dans le nord", "War in the north"), "p": ("Combats entre l'armée fédérale et les forces tigréennes, notamment près de la frontière érythréenne depuis le 29 novembre ; l'Union africaine appelle à la désescalade.", "Fighting between the federal army and Tigrayan forces, notably near the Eritrean border since 29 November; the African Union calls for de-escalation."), "hot": True},
            {"d": ("2031", "2031"), "h": ("Élections générales", "General election"), "p": ("La Chambre des représentants est élue pour cinq ans.", "The House of Peoples' Representatives is elected for five years.")},
        ],
        "next_src": [("Ethiopia Insight, 3 décembre 2026", "https://www.ethiopia-insight.com/2026/12/03/federal-claims-that-the-tigray-war-is-over-may-yet-again-prove-premature/"), ("Wikipédia, offensive de 2026", "https://en.wikipedia.org/wiki/2026_Ethiopian_offensive")],
        "news": [
            {"d": ("14 novembre 2026", "14 November 2026"), "h": ("Addis-Abeba accuse l'Érythrée", "Addis Ababa blames Eritrea"), "p": ("Le chef d'état-major Birhanu Jula affirme que l'Érythrée a mené l'offensive tigréenne avec l'appui logistique de l'Égypte ; ces accusations ne sont pas vérifiées de façon indépendante.", "Chief of staff Birhanu Jula says Eritrea led the Tigrayan offensive with logistical support from Egypt; these claims are not independently verified.")},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Rupture avec l'Érythrée", "Break with Eritrea"), "p": ("Les deux pays rompent leurs relations ; des troupes érythréennes entrent au Tigré.", "The two countries break off relations; Eritrean troops enter Tigray.")},
            {"d": ("5 octobre 2026", "5 October 2026"), "h": ("Abiy Ahmed reconduit", "Abiy Ahmed reappointed"), "p": ("La nouvelle Chambre le réélit Premier ministre ; son gouvernement est approuvé le 8 octobre.", "The new House re-elects him prime minister; his government is approved on 8 October.")},
            {"d": ("23 septembre 2026", "23 September 2026"), "h": ("Reprise de la guerre", "War resumes"), "p": ("Une coalition dominée par le TPLF lance une offensive au Tigré, en Afar et en Amhara ; l'armée fédérale contre-attaque et reprend Mekele. C'est la plus forte escalade depuis l'accord de paix de Pretoria (2022).", "A TPLF-dominated coalition launches an offensive in Tigray, Afar and Amhara; the federal army counter-attacks and retakes Mekelle. It is the biggest escalation since the 2022 Pretoria peace agreement."), "hot": True},
            {"d": ("1er juin 2026", "1 June 2026"), "h": ("Élections générales", "General election"), "p": ("Le Parti de la prospérité remporte 438 des 486 sièges pourvus ; pas de vote au Tigré ni dans une partie de l'Amhara.", "The Prosperity Party wins 438 of the 486 seats filled; no voting in Tigray or parts of Amhara.")},
        ],
        "src": [("Wikipédia, offensive de 2026", "https://en.wikipedia.org/wiki/2026_Ethiopian_offensive"), ("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Ethiopian_general_election"),
                ("Military Africa, novembre 2026", "https://www.military.africa/2026/11/war-returns-to-the-horn-tigray-eritrea/")],
    },
    "regime": {
        "intro": ("Un fédéralisme ethnique et un régime parlementaire dominé par un parti.", "Ethnic federalism and a parliamentary system dominated by one party."),
        "cards": [
            {"k": ("Le Premier ministre", "The Prime Minister"), "h": ("Chef de l'exécutif", "Chief executive"), "p": ("Issu de la majorité de la Chambre des représentants, il commande les forces armées et dirige le gouvernement.", "Drawn from the majority in the House of Peoples' Representatives, he commands the armed forces and runs the government.")},
            {"k": ("Le président", "The president"), "h": ("Rôle honorifique", "Ceremonial role"), "p": ("Élu pour six ans par les deux chambres réunies.", "Elected for six years by both houses sitting together.")},
            {"k": ("La Chambre des représentants des peuples", "The House of Peoples' Representatives"), "h": ("547 sièges, 5 ans", "547 seats, 5 years"), "p": ("Élue au scrutin majoritaire à un tour ; 22 sièges sont réservés aux nationalités minoritaires.", "Elected by first-past-the-post; 22 seats are reserved for minority nationalities.")},
            {"k": ("La Chambre de la Fédération", "The House of Federation"), "h": ("Représente les nations", "Represents the nations"), "p": ("Désignée par les conseils régionaux, elle interprète la Constitution et arbitre entre régions.", "Chosen by the regional councils, it interprets the constitution and arbitrates between regions.")},
            {"k": ("Les régions", "The regions"), "h": ("Douze États régionaux", "Twelve regional states"), "p": ("Fondées sur les « nations, nationalités et peuples ». L'article 39 leur reconnaît en théorie un droit à la sécession.", "Based on \"nations, nationalities and peoples\". Article 39 gives them a theoretical right to secession.")},
        ],
        "callout": ("L'opposition accuse Abiy Ahmed de vouloir passer à un régime présidentiel pour rester au pouvoir ; le gouvernement parle de réformes pour dépasser les divisions ethniques.", "The opposition accuses Abiy Ahmed of wanting to switch to a presidential system to stay in power; the government speaks of reforms to move beyond ethnic divisions."),
        "src": [("Constitute Project, Constitution de 1995", "https://www.constituteproject.org/constitution/Ethiopia_1994"), ("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Ethiopian_general_election")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime Minister"), "name": "Abiy Ahmed", "photo": "Abiy Ahmed",
             "text": ("Ancien officier du renseignement, premier Oromo à diriger le pays. Prix Nobel de la paix 2019 pour la paix avec l'Érythrée, il a fondé le Parti de la prospérité la même année.", "A former intelligence officer and the first Oromo to lead the country. Awarded the 2019 Nobel Peace Prize for peace with Eritrea, he founded the Prosperity Party the same year."),
             "facts": [(("En fonction depuis", "In office since"), ("2 avril 2018", "2 April 2018"))]},
            {"role": ("Président", "President"), "name": "Taye Atske Selassie", "photo": "Taye Atske Selassie",
             "text": ("Diplomate, ancien ministre des Affaires étrangères.", "A diplomat and former foreign minister."),
             "facts": [(("En fonction depuis", "In office since"), ("7 octobre 2024", "7 October 2024"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Temesgen Tiruneh", ("Vice-Premier ministre", "Deputy Prime Minister"), ("Parti de la prospérité", "Prosperity Party")),
            ("Adem Farah", ("Vice-Premier ministre", "Deputy Prime Minister"), ("Parti de la prospérité", "Prosperity Party")),
            ("Gedion Timotheos", ("Affaires étrangères", "Foreign Affairs"), ("Parti de la prospérité", "Prosperity Party")),
            ("Birhanu Jula", ("Chef d'état-major", "Chief of General Staff"), ("Armée", "Military")),
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Ethiopian_general_election")],
    },
    "parl": {
        "chambers": [
            {"name": ("Chambre des représentants des peuples", "House of Peoples' Representatives"), "meta": ("Élue le 1er juin 2026", "Elected on 1 June 2026"), "rows": 10, "maj": 274,
             "groups": [["Opp", ("Partis d'opposition", "Opposition parties"), 40, "#e5a03c"], ["Ind", ("Indépendants", "Independents"), 8, "#a7adb8"],
                        ["Vac", ("Sièges non pourvus (Tigré, zones en conflit)", "Unfilled seats (Tigray, conflict areas)"), 61, "#e3e5ea"], ["PP", ("Parti de la prospérité", "Prosperity Party"), 438, "#1b75bb"]],
             "note": ("486 sièges pourvus sur 547. Principaux partis d'opposition : EZEMA (13), Mouvement national amhara (6), Medrek, ADFM et FEP (3 chacun).", "486 of 547 seats filled. Main opposition parties: EZEMA (13), National Movement of Amhara (6), Medrek, ADFM and FEP (3 each)."),
             "src": [("Commission électorale (NEBE)", "https://nebe.org.et/"), ("Wikipédia", "https://en.wikipedia.org/wiki/2026_Ethiopian_general_election")]},
        ],
    },
    "parties": {
        "intro": ("Un parti dominant et une opposition fragmentée, en partie ethnique.", "A dominant party and a fragmented, partly ethnic opposition."),
        "list": [
            (("Parti de la prospérité", "Prosperity Party"), "PP", ("Au pouvoir", "In power"), ("Créé en 2019 par Abiy Ahmed à partir de l'ancienne coalition EPRDF, sans le TPLF.", "Created in 2019 by Abiy Ahmed from the former EPRDF coalition, without the TPLF.")),
            (("Front de libération du peuple du Tigré", "Tigray People's Liberation Front"), "TPLF", ("Nationaliste tigréen", "Tigrayan nationalist"), ("Domina le pays de 1991 à 2018 ; radié par la commission électorale en 2025 et en guerre avec Addis-Abeba.", "Dominated the country from 1991 to 2018; deregistered by the electoral board in 2025 and at war with Addis Ababa.")),
            (("Citoyens éthiopiens pour la justice sociale", "Ethiopian Citizens for Social Justice"), "EZEMA", ("Libéral, pan-éthiopien", "Liberal, pan-Ethiopian"), ("Premier parti d'opposition au Parlement.", "The largest opposition party in parliament.")),
            (("Mouvement national amhara", "National Movement of Amhara"), "NaMA", ("Nationaliste amhara", "Amhara nationalist"), ("Mené par Belete Molla.", "Led by Belete Molla.")),
            (("Medrek / Congrès fédéraliste oromo", "Medrek / Oromo Federalist Congress"), "", ("Opposition oromo", "Oromo opposition"), ("Mené par Merera Gudina.", "Led by Merera Gudina.")),
        ],
        "src": [("Wikipédia, élections de 2026", "https://en.wikipedia.org/wiki/2026_Ethiopian_general_election")],
    },
    "elections": {
        "intro": ("Les dernières élections générales.", "The latest general election."),
        "list": [
            {"k": ("Élections générales, 1er juin 2026", "General election, 1 June 2026"), "h": ("Victoire écrasante du Parti de la prospérité", "A landslide for the Prosperity Party"),
             "p": ("Participation annoncée de 95,7 %. Les conflits ont empêché le vote au Tigré et dans une partie de l'Amhara.", "Reported turnout of 95.7%. Conflicts prevented voting in Tigray and parts of Amhara."),
             "stack": [(("Parti de la prospérité", "Prosperity Party"), 438, "#1b75bb"), (("Opposition", "Opposition"), 40, "#e5a03c"), (("Indépendants", "Independents"), 8, "#a7adb8")],
             "aria": ("Sièges pourvus", "Seats filled"),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2026_Ethiopian_general_election")]},
            {"k": ("Élections générales, 2021", "General election, 2021"), "h": ("Premier scrutin d'Abiy Ahmed", "Abiy Ahmed's first election"),
             "p": ("Organisé en pleine guerre du Tigré, sans vote dans cette région.", "Held in the middle of the Tigray war, without voting in that region."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2021_Ethiopian_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le Tigré", "Tigray"), ("La guerre de 2020-2022 a fait plusieurs centaines de milliers de morts selon des chercheurs ; l'accord de Pretoria est menacé depuis la reprise des combats en 2026.", "The 2020-2022 war killed several hundred thousand people according to researchers; the Pretoria agreement is under threat since fighting resumed in 2026.")),
            (("L'Érythrée et la mer Rouge", "Eritrea and the Red Sea"), ("Abiy Ahmed réclame un accès à la mer ; Asmara y voit une menace pour son port d'Assab.", "Abiy Ahmed demands access to the sea; Asmara sees it as a threat to its port of Assab.")),
            (("L'Amhara et l'Oromia", "Amhara and Oromia"), ("Insurrection des milices Fano en Amhara depuis 2023 et de l'Armée de libération oromo.", "Insurgency by Fano militias in Amhara since 2023 and by the Oromo Liberation Army.")),
            (("Le barrage de la Renaissance", "The Renaissance Dam"), ("Inauguré en 2025 sur le Nil bleu, il oppose l'Éthiopie à l'Égypte et au Soudan.", "Inaugurated in 2025 on the Blue Nile, it pits Ethiopia against Egypt and Sudan.")),
            (("L'économie", "The economy"), ("Flottement de la monnaie et programme du FMI en 2024 ; forte inflation.", "Currency float and IMF programme in 2024; high inflation.")),
        ],
        "src": [("Ethiopia Insight", "https://www.ethiopia-insight.com/"), ("Human Rights Watch, Éthiopie", "https://www.hrw.org/africa/ethiopia")],
    },
    "history": [
        ("1896", ("Victoire d'Adoua sur l'Italie : l'Éthiopie reste indépendante.", "Victory at Adwa over Italy: Ethiopia stays independent.")),
        ("1930", ("Couronnement de l'empereur Haïlé Sélassié.", "Emperor Haile Selassie crowned.")),
        ("1974", ("Révolution ; la junte du Derg prend le pouvoir.", "Revolution; the Derg junta takes power.")),
        ("1991", ("Chute du Derg ; l'EPRDF au pouvoir.", "The Derg falls; the EPRDF takes power.")),
        ("1993", ("Indépendance de l'Érythrée.", "Eritrea becomes independent.")),
        ("1998", ("Guerre avec l'Érythrée (jusqu'en 2000).", "War with Eritrea (until 2000).")),
        ("2018", ("Abiy Ahmed Premier ministre ; paix avec l'Érythrée.", "Abiy Ahmed prime minister; peace with Eritrea.")),
        ("2020", ("Début de la guerre du Tigré.", "Tigray war begins.")),
        ("2022", ("Accord de paix de Pretoria.", "Pretoria peace agreement.")),
        ("2026", ("Élections ; reprise de la guerre ; rupture avec l'Érythrée.", "Election; war resumes; break with Eritrea.")),
    ],
    "lexicon": [
        (("Fédéralisme ethnique", "Ethnic federalism"), ("Organisation du pays en régions correspondant aux grands groupes ethniques, depuis 1995.", "The organisation of the country into regions matching the main ethnic groups, since 1995.")),
        (("Accord de Pretoria", "Pretoria agreement"), ("Cessation des hostilités signée en novembre 2022 entre le gouvernement et le TPLF.", "The cessation of hostilities signed in November 2022 between the government and the TPLF.")),
        (("Fano", "Fano"), ("Milices nationalistes amhara.", "Amhara nationalist militias.")),
        (("Derg", "Derg"), ("Junte militaire marxiste au pouvoir de 1974 à 1991.", "The Marxist military junta in power from 1974 to 1991.")),
    ],
    "sources": [
        (("Bureau du Premier ministre", "Office of the Prime Minister"), "https://www.pmo.gov.et/"),
        (("Commission électorale (NEBE)", "National Election Board"), "https://nebe.org.et/"),
        (("Addis Standard", "Addis Standard"), "https://addisstandard.com/"),
    ],
}
