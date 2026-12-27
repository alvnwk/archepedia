"""Archè · Colombie / Colombia. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_br import LATAM

D8 = ("8 décembre 2026", "8 December 2026")

CO = {
    "name": ("Colombie", "Colombia"),
    "date": D8,
    "region": LATAM,
    "desc": ("La vie politique colombienne en clair : le président Abelardo de la Espriella élu en juin 2026, le Congrès élu en mars, la fin de la « paix totale » de Gustavo Petro, les groupes armés et les enjeux. Archè, une création Stoicism.",
             "Colombian politics explained: President Abelardo de la Espriella, elected in June 2026, the Congress elected in March, the end of Gustavo Petro's “total peace”, armed groups and the issues. Archè, a Stoicism creation."),
    "flag": ["#fcd116", "#003893", "#ce1126"],
    "lead": ("La Colombie est une république présidentielle de plus de 50 millions d'habitants. Le 21 juin 2026, l'avocat de droite Abelardo de la Espriella, soutenu par Donald Trump, a remporté de justesse le second tour face au sénateur de gauche Iván Cepeda. Investi le 7 août, il succède à Gustavo Petro, premier président de gauche du pays. Il doit composer avec un Congrès fragmenté, où la gauche du Pacte historique est le premier groupe au Sénat. En novembre, le Congrès a voté sa loi qui remplace la « paix totale » de Petro par des conditions plus dures pour les groupes armés.",
             "Colombia is a presidential republic of more than 50 million people. On 21 June 2026, right-wing lawyer Abelardo de la Espriella, backed by Donald Trump, narrowly won the runoff against left-wing senator Iván Cepeda. Sworn in on 7 August, he succeeds Gustavo Petro, the country's first left-wing president. He must deal with a fragmented Congress, where the left-wing Historic Pact is the largest group in the Senate. In November, Congress passed his law replacing Petro's “total peace” with tougher terms for armed groups."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1991", "1991 constitution")),
        (("Président", "President"), ("Abelardo de la Espriella", "Abelardo de la Espriella"), ("Depuis le 7 août 2026", "Since 7 August 2026")),
        (("Vice-président", "Vice-president"), ("José Manuel Restrepo", "José Manuel Restrepo"), ("Ancien ministre", "Former minister")),
        (("Mandat", "Term"), ("Quatre ans, non renouvelable", "Four years, non-renewable"), ("Jusqu'en 2030", "Until 2030")),
        (("Congrès", "Congress"), ("Bicaméral", "Bicameral"), ("Sénat et Chambre des représentants, élus en mars 2026", "Senate and House of Representatives, elected in March 2026")),
        (("Second tour 2026", "2026 runoff"), ("Environ 1 point d'écart", "About 1 point apart"), ("Participation record : 63,6 %", "Record turnout: 63.6%")),
        (("Capitale", "Capital"), ("Bogotá", "Bogotá"), ("Plus de 50 millions d'habitants", "More than 50 million people")),
        (("Conflit", "Conflict"), ("Accord de paix avec les FARC", "Peace deal with the FARC"), ("Signé en 2016", "Signed in 2016")),
    ],
    "sections": secs(),
    "agenda": {
        "next": [
            {"d": ("Octobre 2027", "October 2027"), "h": ("Élections régionales et municipales", "Regional and local elections"), "p": ("Gouverneurs, maires et assemblées locales sont renouvelés tous les quatre ans.", "Governors, mayors and local assemblies are renewed every four years.")},
        ],
        "next_src": [("Registraduría nacional", "https://www.registraduria.gov.co/")],
        "news": [
            {"d": ("Vers le 26 décembre 2026", "Around 26 December 2026"), "h": ("Plan d'économies dans l'administration", "Plan to cut public administration"), "p": ("Abelardo de la Espriella annonce vouloir réduire de 40 % le coût de la bureaucratie.", "Abelardo de la Espriella says he wants to cut the cost of bureaucracy by 40%.")},
            {"d": ("9 décembre 2026", "9 December 2026"), "h": ("Attaque contre l'hélicoptère présidentiel", "Attack on the presidential helicopter"), "p": ("Une attaque de drone vise l'hélicoptère d'Abelardo de la Espriella à Pasto : une personne est tuée, le président est indemne.", "A drone attack targets Abelardo de la Espriella's helicopter in Pasto: one person is killed; the president is unharmed.")},
            {"d": ("15 décembre 2026", "15 December 2026"), "h": ("Rupture avec Cuba et le Nicaragua", "Ties cut with Cuba and Nicaragua"), "p": ("Le président Abelardo de la Espriella rompt les relations diplomatiques avec les deux pays et donne 24 heures à leurs diplomates pour quitter la Colombie.", "President Abelardo de la Espriella severs diplomatic relations with both countries and gives their diplomats 24 hours to leave Colombia."), "hot": True},
            {"d": ("Novembre 2026", "November 2026"), "h": ("Fin de la « paix totale »", "End of “total peace”"), "p": ("Le Congrès adopte la « loi de soumission » : les groupes armés qui rendent armes et biens obtiennent des peines réduites, à des conditions plus strictes. Le vote a été serré.", "Congress adopts the “surrender law”: armed groups that hand over weapons and assets get reduced sentences, on stricter terms. The vote was close."), "hot": True},
            {"d": ("7 août 2026", "7 August 2026"), "h": ("Investiture à Cali", "Inauguration in Cali"), "p": ("Pour la première fois, un président colombien prête serment hors de Bogotá.", "For the first time, a Colombian president is sworn in outside Bogotá.")},
            {"d": ("20 juillet 2026", "20 July 2026"), "h": ("Premier revers au Sénat", "First setback in the Senate"), "p": ("Le candidat du président à la présidence du Sénat est battu par Honorio Henríquez, du Centre démocratique, grâce à une alliance avec la gauche.", "The president's candidate for Senate president is beaten by Honorio Henríquez of the Democratic Centre, thanks to an alliance with the left.")},
            {"d": ("21 juin 2026", "21 June 2026"), "h": ("Second tour présidentiel", "Presidential runoff"), "p": ("De la Espriella bat Iván Cepeda avec environ 251 000 voix d'avance.", "De la Espriella beats Iván Cepeda by about 251,000 votes.")},
        ],
        "src": [("Primicias", "https://www.primicias.ec/internacional/presidente-colombia-espriella-recortes-gasto-burocracia-milei-140338/"), ("Reuters, 9 décembre 2026", "https://www.reuters.com/world/americas/colombia-president-says-he-was-target-attack-which-killed-one-person-2026-12-09"), ("Al Jazeera, 15 décembre 2026", "https://www.aljazeera.com/news/2026/12/15/colombia-cuts-ties-with-cuba-and-nicaragua-orders-diplomats-to-leave"), ("Modern Diplomacy, novembre 2026", "https://moderndiplomacy.eu/2026/11/04/colombia-ends-petros-total-peace-approach-with-tougher-rules-for-armed-groups/"), ("Colombia Reports, août 2026", "https://colombiareports.com/de-la-espriella-sworn-in-as-colombias-new-president/"),
                ("Emol, juillet 2026", "https://www.emol.com/noticias/Internacional/2026/07/21/1206221/senado-colombia-presidente-derrota-espriella.html"), ("Al Jazeera, juin 2026", "https://www.aljazeera.com/news/2026/6/22/colombian-right-wing-candidate-de-la-espriella-wins-tight-presidential-race")],
    },
    "regime": {
        "intro": ("Un régime présidentiel avec un Congrès puissant et une Cour constitutionnelle active.", "A presidential system with a powerful Congress and an active Constitutional Court."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour quatre ans au suffrage direct, il ne peut pas se représenter.", "Directly elected for four years, he cannot run again.")},
            {"k": ("Le Congrès", "Congress"), "h": ("Deux chambres", "Two chambers"), "p": ("Le Sénat est élu dans une circonscription nationale, la Chambre par département.", "The Senate is elected in a single national constituency, the House by department.")},
            {"k": ("La Cour constitutionnelle", "The Constitutional Court"), "h": ("Gardienne de la Constitution", "Guardian of the constitution"), "p": ("Elle a bloqué en 2010 un troisième mandat d'Álvaro Uribe.", "In 2010 it blocked a third term for Álvaro Uribe.")},
            {"k": ("La Juridiction spéciale pour la paix", "The Special Jurisdiction for Peace"), "h": ("Justice transitionnelle", "Transitional justice"), "p": ("Créée par l'accord de 2016 pour juger les crimes du conflit.", "Created by the 2016 deal to try crimes committed during the conflict.")},
        ],
        "callout": ("Le candidat arrivé deuxième à la présidentielle obtient un siège au Sénat : Iván Cepeda y siège donc dans l'opposition.", "The runner-up in the presidential election gets a Senate seat: Iván Cepeda therefore sits there in opposition."),
        "src": [("Constitution de la Colombie", "https://www.constituteproject.org/constitution/Colombia_2015")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Abelardo de la Espriella", "photo": "Abelardo de la Espriella",
             "text": ("Avocat médiatique sans mandat électif avant 2026, surnommé « le Tigre » ; il promet la « main de fer » contre les groupes armés.", "A high-profile lawyer with no elected office before 2026, nicknamed “the Tiger”; he promises an “iron fist” against armed groups."),
             "facts": [(("En fonction depuis", "In office since"), ("7 août 2026", "7 August 2026"))]},
            {"role": ("Président du Sénat", "President of the Senate"), "name": "Honorio Henríquez", "photo": "Honorio Henríquez",
             "text": ("Sénateur du Centre démocratique, élu contre le candidat du gouvernement.", "A Democratic Centre senator, elected against the government's candidate."),
             "facts": []},
            {"role": ("Chef de l'opposition", "Opposition leader"), "name": "Iván Cepeda", "photo": "Iván Cepeda",
             "text": ("Sénateur du Pacte historique, battu au second tour.", "Historic Pact senator, defeated in the runoff."),
             "facts": []},
        ],
        "table": {"h": ("Les derniers présidents", "Recent presidents"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Álvaro Uribe", "2002 - 2010"], ["Juan Manuel Santos", "2010 - 2018"], ["Iván Duque", "2018 - 2022"], ["Gustavo Petro", "2022 - 2026"], ["Abelardo de la Espriella", ("depuis 2026", "since 2026")]]},
        "src": [("Sénat de Colombie", "https://www.senado.gov.co/index.php/el-senado/noticias/7506-como-fue-la-sesion-del-congreso-en-pleno-en-la-que-se-posesiono-abelardo-de-la-espriella")],
    },
    "parl": {
        "chambers": [
            {"name": ("Sénat", "Senate"), "meta": ("Élu le 8 mars 2026", "Elected on 8 March 2026"), "rows": 6, "maj": 52,
             "groups": [["PH", ("Pacte historique", "Historic Pact"), 25, "#7b2d8b"],
                        ["AV", ("Alliance verte", "Green Alliance"), 10, "#3aa655"],
                        ["Autres", ("Autres partis", "Other parties"), 11, "#a7adb8"],
                        ["PL", ("Parti libéral", "Liberal Party"), 13, "#e3001b"],
                        ["U", ("Parti de la U", "Party of the U"), 9, "#f39200"],
                        ["CR", ("Changement radical", "Radical Change"), 7, "#1a4f9c"],
                        ["PC", ("Parti conservateur", "Conservative Party"), 10, "#0b5fa5"],
                        ["CD", ("Centre démocratique", "Democratic Centre"), 17, "#003b7a"]],
             "note": ("Résultats des 102 sièges élus. Le Sénat compte aussi un siège pour le candidat battu au second tour. Aucun parti n'a la majorité.", "Results for the 102 elected seats. The Senate also has a seat for the runoff loser. No party has a majority."),
             "src": [("Reuters via The Star, mars 2026", "https://www.thestar.com.my/news/world/2026/03/10/colombia039s-ruling-party-to-be-top-force-in-senate-but-without-majority")]},
        ],
    },
    "parties": {
        "intro": ("Un paysage très fragmenté.", "A highly fragmented landscape."),
        "list": [
            (("Pacte historique", "Historic Pact"), "PH", ("Gauche, opposition", "Left, opposition"), ("Le parti de Gustavo Petro et d'Iván Cepeda, premier au Sénat.", "Gustavo Petro's and Iván Cepeda's party, first in the Senate.")),
            (("Centre démocratique", "Democratic Centre"), "CD", ("Droite", "Right"), ("Le parti d'Álvaro Uribe, premier à la Chambre avec 32 sièges.", "Álvaro Uribe's party, first in the House with 32 seats.")),
            (("Parti libéral", "Liberal Party"), "PL", ("Centre", "Centre"), ("Parti historique, deuxième à la Chambre.", "A historic party, second in the House.")),
            (("Parti conservateur", "Conservative Party"), "PC", ("Droite", "Right"), ("L'autre parti historique.", "The other historic party.")),
        ],
        "src": [("MercoPress, mars 2026", "https://en.mercopress.com/2026/03/09/historic-pact-and-democratic-center-lead-colombia-s-senate-race-after-legislative-vote")],
    },
    "elections": {
        "intro": ("Les élections de 2026.", "The 2026 elections."),
        "list": [
            {"k": ("Présidentielle, 31 mai et 21 juin 2026", "Presidential, 31 May and 21 June 2026"), "h": ("De la Espriella élu", "De la Espriella elected"),
             "p": ("Il bat Iván Cepeda d'environ un point au second tour, avec une participation record de 63,6 %. Cepeda reconnaît sa défaite le 24 juin.", "He beats Iván Cepeda by about one point in the runoff, on a record 63.6% turnout. Cepeda concedes on 24 June."),
             "src": [("CBS News", "https://www.cbsnews.com/news/colombia-presidential-election-abelardo-de-la-espriella-winner/")]},
            {"k": ("Législatives, 8 mars 2026", "Legislative, 8 March 2026"), "h": ("Un Congrès sans majorité", "A Congress without a majority"),
             "p": ("Le Pacte historique arrive en tête au Sénat, le Centre démocratique à la Chambre. Candidat sur la liste de son parti, Álvaro Uribe n'est pas élu.", "The Historic Pact comes first in the Senate, the Democratic Centre in the House. Running on his party's list, Álvaro Uribe is not elected."),
             "src": [("Fides", "https://fides.org/en/news/77486")]},
        ],
        "systems": [
            {"k": ("Président", "President"), "h": ("Majoritaire à deux tours", "Two-round majority"), "p": ("Quatre ans, sans réélection.", "Four years, no re-election.")},
            {"k": ("Sénat", "Senate"), "h": ("Proportionnelle nationale", "National proportional"), "p": ("Seuil de 3 %, plus deux sièges réservés aux peuples autochtones.", "3% threshold, plus two seats reserved for Indigenous peoples.")},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La sécurité", "Security"), ("Guérilla de l'ELN, dissidents des FARC et Clan du Golfe se disputent les zones de coca et de mines.", "The ELN guerrilla, FARC dissidents and the Gulf Clan fight over coca and mining areas.")),
            (("La drogue", "Drugs"), ("Premier producteur mondial de cocaïne ; relation tendue avec Washington sous Petro, rapprochement depuis août.", "The world's largest cocaine producer; strained ties with Washington under Petro, a rapprochement since August.")),
            (("L'accord de paix de 2016", "The 2016 peace deal"), ("Sa mise en œuvre et la justice transitionnelle restent débattues.", "Its implementation and transitional justice remain debated.")),
            (("La violence politique", "Political violence"), ("Le candidat Miguel Uribe Turbay est mort en 2025 après avoir été blessé par balle en campagne.", "Candidate Miguel Uribe Turbay died in 2025 after being shot while campaigning.")),
        ],
        "src": [("International Crisis Group, 2026", "https://crisisgroup.org/sites/default/files/2026-08/b056-colombia-risky-turn%20%281%29.pdf")],
    },
    "history": [
        ("1810", ("Indépendance proclamée.", "Independence proclaimed.")),
        ("1948", ("Assassinat de Gaitán ; début de « la Violence ».", "Gaitán assassinated; start of “La Violencia”.")),
        ("1964", ("Naissance des FARC.", "The FARC are born.")),
        ("1991", ("Nouvelle Constitution.", "New constitution.")),
        ("2016", ("Accord de paix avec les FARC ; prix Nobel pour Juan Manuel Santos.", "Peace deal with the FARC; Nobel Prize for Juan Manuel Santos.")),
        ("2022", ("Gustavo Petro, premier président de gauche.", "Gustavo Petro, first left-wing president.")),
        ("2026", ("Élection d'Abelardo de la Espriella.", "Abelardo de la Espriella elected.")),
    ],
    "lexicon": [
        (("Paix totale", "Total peace"), ("Politique de Petro : négocier avec tous les groupes armés.", "Petro's policy: negotiating with all armed groups.")),
        (("ELN", "ELN"), ("Armée de libération nationale, guérilla toujours active.", "National Liberation Army, a still-active guerrilla.")),
        (("JEP", "JEP"), ("Juridiction spéciale pour la paix.", "Special Jurisdiction for Peace.")),
    ],
    "sources": [
        (("Registraduría nacional", "National Registry"), "https://www.registraduria.gov.co/"),
        (("Sénat de Colombie", "Senate of Colombia"), "https://www.senado.gov.co/"),
        (("Colombia Reports", "Colombia Reports"), "https://colombiareports.com/"),
    ],
}
