"""Archè · Afrique subsaharienne (suite) : Tanzanie, Ouganda, Angola, Mozambique, Zambie, Zimbabwe, Tchad, Somalie,
Soudan du Sud, Bénin. Faits tirés des articles Wikipédia (anglais) cités sous chaque fiche, vérifiés le 24 décembre 2026."""
from common import ISSUES_I, secs
from c_et import EAF
from c_mg import OI
from c_cg import CAF
from c_sn import WAF

D24 = ("24 décembre 2026", "24 December 2026")
W = lambda slug: ("Wikipédia", "https://en.wikipedia.org/wiki/" + slug)
GRAY = "#a7adb8"


def facts_gov(intro_d):
    return ("Les principales fonctions au " + intro_d[0] + ".", "The main offices on " + intro_d[1] + ".")


# --------------------------------------------------------------------------------------------
TZ = {
    "name": ("Tanzanie", "Tanzania"),
    "date": D24,
    "region": EAF,
    "desc": ("La vie politique tanzanienne en clair : la présidente Samia Suluhu Hassan, le parti Chama Cha Mapinduzi, les élections contestées d'octobre 2025, Zanzibar et les enjeux. Archè, une création Stoicism.",
             "Tanzanian politics explained: President Samia Suluhu Hassan, the Chama Cha Mapinduzi party, the disputed October 2025 elections, Zanzibar and the issues. Archè, a Stoicism creation."),
    "flag": ["#1eb53a", "#fcd116", "#00a3dd"],
    "lead": ("Née en 1964 de l'union du Tanganyika et de Zanzibar, la Tanzanie est une république présidentielle dominée depuis l'indépendance par le même parti, aujourd'hui le Chama Cha Mapinduzi (CCM). Samia Suluhu Hassan, devenue présidente à la mort de John Magufuli en 2021, a été réélue en octobre 2025 avec 97,7 % des voix, après l'exclusion des deux principaux partis d'opposition. Les manifestations qui ont suivi ont fait des centaines de morts selon plusieurs sources ; l'opposition parle de 1 000 à 2 000 morts. Zanzibar garde son propre président et son propre parlement.",
             "Born in 1964 from the union of Tanganyika and Zanzibar, Tanzania is a presidential republic dominated since independence by the same party, now the Chama Cha Mapinduzi (CCM). Samia Suluhu Hassan, who became president on John Magufuli's death in 2021, was re-elected in October 2025 with 97.7% of the vote, after the two main opposition parties were excluded. The protests that followed left hundreds dead according to several sources; the opposition speaks of 1,000 to 2,000 deaths. Zanzibar keeps its own president and parliament."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Parti dominant depuis l'indépendance", "Dominant party since independence")),
        (("Présidente", "President"), ("Samia Suluhu Hassan (CCM)", "Samia Suluhu Hassan (CCM)"), ("Depuis le 19 mars 2021, réélue en 2025", "Since 19 March 2021, re-elected in 2025")),
        (("Vice-président", "Vice-President"), ("Deogratius Ndejembi", "Deogratius Ndejembi"), ("Depuis août 2026, après la démission d'Emmanuel Nchimbi", "Since August 2026, after Emmanuel Nchimbi resigned")),
        (("Premier ministre", "Prime Minister"), ("Mwigulu Nchemba", "Mwigulu Nchemba"), ("Nommé le 13 novembre 2025", "Appointed on 13 November 2025")),
        (("Parlement", "Parliament"), ("Assemblée nationale", "National Assembly"), ("383 sièges sur 393 environ pour le CCM", "About 383 of the 393 seats held by the CCM")),
        (("Prochaines élections", "Next elections"), ("Générales", "General"), ("2030", "2030")),
        (("Capitale", "Capital"), ("Dodoma", "Dodoma"), ("Plus grande ville : Dar es Salaam", "Largest city: Dar es Salaam")),
        (("Population", "Population"), ("67,5 millions (estimation 2024)", "67.5 million (2024 estimate)"), ("Langues : swahili, anglais", "Languages: Swahili, English")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [
            {"d": ("2030", "2030"), "h": ("Élections générales", "General election"), "p": ("Présidentielle, législatives et locales, cinq ans après le scrutin d'octobre 2025. La présidente ne peut pas briguer un troisième mandat.", "Presidential, parliamentary and local elections, five years after the October 2025 vote. The president cannot seek a third term.")},
        ],
        "next_src": [W("2025_Tanzanian_general_election")],
        "news": [
            {"d": ("26 août 2026", "26 August 2026"), "h": ("Démission du vice-président", "The vice-president resigns"), "p": ("Emmanuel Nchimbi quitte ses fonctions moins d'un an après son entrée en fonction, sans raison annoncée ; le CCM désigne le ministre de l'Énergie Deogratius Ndejembi.", "Emmanuel Nchimbi steps down less than a year after taking office, with no reason given; the CCM nominates energy minister Deogratius Ndejembi.")},
            {"d": ("Juin-juillet 2026", "June-July 2026"), "h": ("Rassemblements interdits", "Rallies banned"), "p": ("Le gouvernement interdit les rassemblements politiques avant des manifestations prévues le 7 juillet ; la police annonce ensuite 130 arrestations.", "The government bans political rallies ahead of protests planned for 7 July; police then announce 130 arrests.")},
            {"d": ("21 mai 2026", "21 May 2026"), "h": ("Sanctions américaines", "US sanctions"), "p": ("Les États-Unis sanctionnent un haut responsable de la police, pour des violations des droits humains.", "The United States sanctions a senior police official over human rights violations.")},
            {"d": ("29 octobre 2025", "29 October 2025"), "h": ("Élections meurtrières", "Deadly elections"), "p": ("Réélection de Samia Suluhu Hassan avec 97,7 % ; le Chadema et l'ACT-Wazalendo avaient été écartés. Les manifestations sont réprimées.", "Samia Suluhu Hassan is re-elected with 97.7%; Chadema and ACT-Wazalendo had been excluded. Protests are put down.")},
        ],
        "src": [W("2026_in_Tanzania"), W("2025_Tanzanian_general_election")],
    },
    "regime": {
        "intro": ("Une république unie, avec une région autonome : Zanzibar.", "A united republic, with one autonomous region: Zanzibar."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu au suffrage direct pour cinq ans, deux mandats au plus. Il nomme le Premier ministre et les ministres.", "Directly elected for five years, two terms at most. They appoint the prime minister and ministers.")},
            {"k": ("Le Premier ministre", "The prime minister"), "h": ("Chef de l'action gouvernementale", "Leader of government business"), "p": ("Nommé par le président parmi les députés, il dirige le gouvernement au Parlement.", "Appointed by the president from among MPs, they lead government business in parliament.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Le Bunge", "The Bunge"), "p": ("Des députés élus en circonscription, des sièges réservés aux femmes, des membres nommés et cinq élus par la Chambre des représentants de Zanzibar.", "MPs elected in constituencies, seats reserved for women, appointed members and five chosen by Zanzibar's House of Representatives.")},
            {"k": ("Zanzibar", "Zanzibar"), "h": ("Un gouvernement autonome", "An autonomous government"), "p": ("L'archipel élit son président, Hussein Mwinyi (CCM), et sa Chambre des représentants.", "The archipelago elects its own president, Hussein Mwinyi (CCM), and House of Representatives.")},
        ],
        "callout": ("Le multipartisme a été rétabli en 1992 ; jusqu'en 2025, les grands partis d'opposition avaient participé à toutes les élections depuis 1995.", "Multiparty politics returned in 1992; until 2025, the main opposition parties had taken part in every election since 1995."),
        "src": [W("Politics_of_Tanzania"), W("Tanzania")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Présidente de la République", "President"), "name": "Samia Suluhu Hassan", "photo": "Samia Suluhu Hassan",
             "text": ("Originaire de Zanzibar, vice-présidente de 2015 à 2021, elle est la première femme à diriger le pays.", "From Zanzibar, vice-president from 2015 to 2021, she is the first woman to lead the country."),
             "facts": [(("En fonction depuis", "In office since"), ("19 mars 2021", "19 March 2021"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Mwigulu Nchemba", "photo": "Mwigulu Nchemba",
             "text": ("Ancien ministre des Finances, il succède à Kassim Majaliwa après les élections de 2025.", "A former finance minister, he succeeded Kassim Majaliwa after the 2025 elections."),
             "facts": [(("Nommé le", "Appointed on"), ("13 novembre 2025", "13 November 2025"))]},
        ],
        "src": [W("Tanzania"), W("Mwigulu_Nchemba")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 29 octobre 2025", "Elected on 29 October 2025"), "rows": 4,
         "groups": [["CCM", ("Chama Cha Mapinduzi", "Chama Cha Mapinduzi"), 383, "#1eb53a"], ["ACT", ("ACT-Wazalendo", "ACT-Wazalendo"), 2, "#6c3483"],
                    ["CHAUMMA", ("Chama cha Ukombozi wa Umma", "Chama cha Ukombozi wa Umma"), 2, "#e08a1e"], ["AUT", ("Membres nommés ou désignés", "Appointed or designated members"), 16, GRAY]],
         "note": ("Résultats partiels publiés ; les autres membres sont nommés par la présidente, désignés par Zanzibar ou membres de droit.", "Partial results published; the other members are appointed by the president, chosen by Zanzibar or sit ex officio."),
         "src": [W("2025_Tanzanian_general_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("Chama Cha Mapinduzi (Parti de la révolution)", "Chama Cha Mapinduzi (Party of the Revolution)"), "CCM", ("Socialisme africain, nationalisme", "African socialism, nationalism"), ("Au pouvoir sans interruption, héritier de la TANU de Julius Nyerere.", "In power without interruption, heir to Julius Nyerere's TANU.")),
            (("Chadema", "Chadema"), "CHADEMA", ("Centre droit, libéral", "Centre-right, liberal"), ("Principal parti d'opposition, exclu des élections de 2025.", "The main opposition party, excluded from the 2025 elections.")),
            (("ACT-Wazalendo", "ACT-Wazalendo"), "ACT", ("Gauche", "Left"), ("Implanté surtout à Zanzibar ; son candidat présidentiel a été écarté en 2025.", "Strongest in Zanzibar; its presidential candidate was excluded in 2025.")),
        ],
        "src": [W("2025_Tanzanian_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national.", "The latest national vote."),
        "list": [
            {"k": ("Présidentielle, 29 octobre 2025", "Presidential election, 29 October 2025"), "h": ("97,7 % pour Samia Suluhu Hassan", "97.7% for Samia Suluhu Hassan"),
             "p": ("Selon la commission électorale, 31,9 millions de voix et une participation de 86,8 %. Des observateurs étrangers ont jugé le processus frauduleux.", "According to the electoral commission, 31.9 million votes and 86.8% turnout. Foreign observers judged the process fraudulent."),
             "src": [W("2025_Tanzanian_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les morts de 2025", "The 2025 deaths"), ("L'opposition et des ONG réclament justice pour les victimes de la répression post-électorale.", "The opposition and NGOs demand justice for the victims of the post-election crackdown.")),
            (("Les libertés publiques", "Civil liberties"), ("Interdiction des rassemblements, arrestations d'opposants, dont le chef du Chadema Tundu Lissu, poursuivi pour trahison depuis avril 2025.", "Rallies banned and opponents arrested, including Chadema leader Tundu Lissu, prosecuted for treason since April 2025.")),
            (("Le gaz", "Gas"), ("Un nouveau gisement a été annoncé en octobre 2026 à Mnazi Bay ; un grand projet de gaz naturel liquéfié est en discussion.", "A new field was announced in October 2026 at Mnazi Bay; a major liquefied natural gas project is under discussion.")),
            (("Les réfugiés", "Refugees"), ("Le camp de Nduta, qui accueillait des Burundais, a été fermé en avril 2026.", "The Nduta camp, which hosted Burundians, was closed in April 2026.")),
        ],
        "src": [W("2026_in_Tanzania"), W("Tundu_Lissu")],
    },
    "history": [
        ("1961", ("Indépendance du Tanganyika, sous Julius Nyerere.", "Tanganyika becomes independent under Julius Nyerere.")),
        ("1964", ("Révolution à Zanzibar, puis union avec le Tanganyika.", "Revolution in Zanzibar, then union with Tanganyika.")),
        ("1967", ("Déclaration d'Arusha : le socialisme ujamaa.", "Arusha Declaration: ujamaa socialism.")),
        ("1977", ("Fondation du Chama Cha Mapinduzi.", "The Chama Cha Mapinduzi is founded.")),
        ("1995", ("Premières élections multipartites.", "First multiparty elections.")),
        ("2021", ("Mort de John Magufuli ; Samia Suluhu Hassan lui succède.", "John Magufuli dies; Samia Suluhu Hassan succeeds him.")),
        ("2025", ("Élections sans l'opposition et répression meurtrière.", "Elections without the opposition and a deadly crackdown.")),
    ],
    "sources": [
        (("Wikipédia : Tanzanie", "Wikipedia: Tanzania"), "https://en.wikipedia.org/wiki/Tanzania"),
        (("Wikipédia : élections générales de 2025", "Wikipedia: 2025 general election"), "https://en.wikipedia.org/wiki/2025_Tanzanian_general_election"),
        (("Wikipédia : la Tanzanie en 2026", "Wikipedia: 2026 in Tanzania"), "https://en.wikipedia.org/wiki/2026_in_Tanzania"),
    ],
}

# --------------------------------------------------------------------------------------------
UG = {
    "name": ("Ouganda", "Uganda"),
    "date": D24,
    "region": EAF,
    "desc": ("La vie politique ougandaise en clair : Yoweri Museveni, au pouvoir depuis 1986, la réélection contestée de janvier 2026, Bobi Wine, le rôle de l'armée et de Muhoozi Kainerugaba, et les enjeux. Archè, une création Stoicism.",
             "Ugandan politics explained: Yoweri Museveni, in power since 1986, the disputed January 2026 re-election, Bobi Wine, the role of the army and Muhoozi Kainerugaba, and the issues. Archè, a Stoicism creation."),
    "flag": ["#000000", "#fcdc04", "#d90000"],
    "lead": ("Yoweri Museveni dirige l'Ouganda depuis la prise de Kampala par sa rébellion en 1986. La limite du nombre de mandats a été supprimée en 2005, la limite d'âge en 2017. Le 15 janvier 2026, il a été déclaré réélu avec 71,65 % des voix pour un septième mandat, lors d'un scrutin marqué par la coupure d'internet, des arrestations d'opposants et des accusations de fraude. Son principal adversaire, le chanteur Bobi Wine, a quitté le pays en mars. Le fils du président, le général Muhoozi Kainerugaba, commande l'armée.",
             "Yoweri Museveni has ruled Uganda since his rebel army took Kampala in 1986. Term limits were scrapped in 2005, the age limit in 2017. On 15 January 2026, he was declared re-elected with 71.65% of the vote for a seventh term, in a vote marked by an internet shutdown, arrests of opponents and accusations of fraud. His main rival, the singer Bobi Wine, left the country in March. The president's son, General Muhoozi Kainerugaba, commands the army."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1995", "1995 constitution")),
        (("Président", "President"), ("Yoweri Museveni (NRM)", "Yoweri Museveni (NRM)"), ("Depuis le 29 janvier 1986 ; 7e mandat depuis mai 2026", "Since 29 January 1986; 7th term since May 2026")),
        (("Vice-présidente", "Vice-President"), ("Jessica Alupo", "Jessica Alupo"), ("Depuis 2021", "Since 2021")),
        (("Première ministre", "Prime Minister"), ("Robinah Nabbanja", "Robinah Nabbanja"), ("Depuis 2021", "Since 2021")),
        (("Parlement", "Parliament"), ("529 sièges", "529 seats"), ("372 pour le NRM en 2026", "372 for the NRM in 2026")),
        (("Prochaines élections", "Next elections"), ("Générales", "General"), ("2031", "2031")),
        (("Capitale", "Capital"), ("Kampala", "Kampala"), ("45,9 millions d'habitants (recensement 2024)", "45.9 million people (2024 census)")),
        (("Dans le monde", "In the world"), ("ONU, Union africaine, Communauté d'Afrique de l'Est", "UN, African Union, East African Community"), ("Troupes en Somalie et en RD Congo", "Troops in Somalia and DR Congo")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [
            {"d": ("2031", "2031"), "h": ("Élections générales", "General election"), "p": ("Présidentielle et législatives, cinq ans après celles de 2026.", "Presidential and parliamentary elections, five years after 2026.")},
        ],
        "next_src": [W("2026_Ugandan_general_election")],
        "news": [
            {"d": ("28 juin 2026", "28 June 2026"), "h": ("Médias fermés par l'armée", "Media shut by the army"), "p": ("Le général Muhoozi Kainerugaba ordonne la fermeture du Daily Monitor et de NTV Uganda ; des militaires sont déployés dans leurs locaux.", "General Muhoozi Kainerugaba orders the closure of the Daily Monitor and NTV Uganda; soldiers are deployed to their premises.")},
            {"d": ("18 mai 2026", "18 May 2026"), "h": ("Loi sur la souveraineté", "Sovereignty law"), "p": ("Le président promulgue une loi interdisant l'« ingérence étrangère ».", "The president signs a law banning \"foreign interference\".")},
            {"d": ("12 mai 2026", "12 May 2026"), "h": ("Septième investiture", "Seventh inauguration"), "p": ("Yoweri Museveni entame son septième mandat.", "Yoweri Museveni begins his seventh term.")},
            {"d": ("14 mars 2026", "14 March 2026"), "h": ("Bobi Wine quitte le pays", "Bobi Wine leaves the country"), "p": ("Le chef de l'opposition, caché depuis l'élection, annonce son départ.", "The opposition leader, in hiding since the election, announces his departure.")},
            {"d": ("15 janvier 2026", "15 January 2026"), "h": ("Élections sous coupure d'internet", "Elections under an internet shutdown"), "p": ("Le NRM garde le pouvoir ; Human Rights Watch dénonce des violations des droits humains.", "The NRM keeps power; Human Rights Watch reports human rights abuses.")},
        ],
        "src": [W("2026_in_Uganda"), W("2026_Ugandan_general_election")],
    },
    "regime": {
        "intro": ("Un régime présidentiel où l'armée pèse lourd.", "A presidential system in which the army carries great weight."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État, du gouvernement et des armées", "Head of state, government and armed forces"), "p": ("Élu pour cinq ans au suffrage direct, sans limite de mandats ni d'âge depuis 2005 et 2017.", "Directly elected for five years, with no term or age limit since 2005 and 2017.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("529 membres", "529 members"), "p": ("Des députés de circonscription, une femme élue par district, et des sièges réservés à l'armée, aux jeunes, aux travailleurs et aux personnes handicapées.", "Constituency MPs, one woman elected per district, and seats reserved for the army, youth, workers and people with disabilities.")},
            {"k": ("L'armée", "The army"), "h": ("Les UPDF", "The UPDF"), "p": ("Issue de la rébellion de Museveni, elle a dix sièges au Parlement ; Muhoozi Kainerugaba la commande depuis 2024.", "Born of Museveni's rebellion, it has ten seats in parliament; Muhoozi Kainerugaba has commanded it since 2024.")},
        ],
        "callout": ("Le multipartisme n'a été rétabli qu'en 2005 : de 1986 à 2005, l'Ouganda vivait sous un « système du mouvement » sans partis en compétition.", "Multiparty politics only returned in 2005: from 1986 to 2005, Uganda lived under a \"movement system\" with no competing parties."),
        "src": [W("Politics_of_Uganda"), W("Uganda")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Yoweri Museveni", "photo": "Yoweri Museveni",
             "text": ("Ancien chef de l'Armée de résistance nationale, il a pris le pouvoir en 1986 après une guerre de brousse de cinq ans.", "Former leader of the National Resistance Army, he took power in 1986 after a five-year bush war."),
             "facts": [(("En fonction depuis", "In office since"), ("29 janvier 1986", "29 January 1986"))]},
            {"role": ("Première ministre", "Prime Minister"), "name": "Robinah Nabbanja", "photo": "Robinah Nabbanja",
             "text": ("Chargée de la coordination du gouvernement depuis 2021.", "In charge of coordinating the government since 2021."),
             "facts": [(("En fonction depuis", "In office since"), ("2021", "2021"))]},
        ],
        "src": [W("Uganda"), W("Yoweri_Museveni")],
    },
    "parl": {"chambers": [
        {"name": ("Parlement", "Parliament"), "meta": ("Élu le 15 janvier 2026", "Elected on 15 January 2026"), "rows": 5,
         "groups": [["NRM", ("Mouvement de résistance nationale", "National Resistance Movement"), 372, "#e5c100"], ["NUP", ("Plateforme d'unité nationale", "National Unity Platform"), 49, "#c8102e"],
                    ["UPC", ("Congrès du peuple ougandais", "Uganda People's Congress"), 12, "#e07020"], ["FDC", ("Forum pour le changement démocratique", "Forum for Democratic Change"), 9, "#2a6db0"],
                    ["DP", ("Parti démocrate", "Democratic Party"), 6, "#2e8b57"], ["AUT", ("Autres partis", "Other parties"), 3, "#7a6bb0"], ["IND", ("Indépendants", "Independents"), 68, GRAY]],
         "note": ("Sièges élus ; s'y ajoutent des membres de droit.", "Elected seats; ex officio members are added."),
         "src": [W("2026_Ugandan_general_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("Mouvement de résistance nationale", "National Resistance Movement"), "NRM", ("Nationalisme, conservatisme", "Nationalism, conservatism"), ("Le parti du président, au pouvoir depuis 1986.", "The president's party, in power since 1986.")),
            (("Plateforme d'unité nationale", "National Unity Platform"), "NUP", ("Populisme, social-démocratie", "Populism, social democracy"), ("Parti de Bobi Wine, premier parti d'opposition.", "Bobi Wine's party, the largest opposition party.")),
            (("Forum pour le changement démocratique", "Forum for Democratic Change"), "FDC", ("Centre gauche", "Centre-left"), ("Ancien premier parti d'opposition, de Kizza Besigye.", "Former main opposition party, of Kizza Besigye.")),
        ],
        "src": [W("2026_Ugandan_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national.", "The latest national vote."),
        "list": [
            {"k": ("Présidentielle, 15 janvier 2026", "Presidential election, 15 January 2026"), "h": ("Museveni réélu", "Museveni re-elected"),
             "p": ("71,65 % pour Yoweri Museveni, 24,72 % pour Bobi Wine, selon la commission électorale ; participation de 52,5 %. Aucun décompte détaillé n'a été publié.", "71.65% for Yoweri Museveni and 24.72% for Bobi Wine, according to the electoral commission; 52.5% turnout. No detailed tally was published."),
             "bars": [("Museveni", 71.65), ("Bobi Wine", 24.72)], "aria": ("Voix en 2026 (%)", "Votes in 2026 (%)"), "src": [W("2026_Ugandan_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession", "Succession"), ("Né en 1944, le président n'a pas désigné de successeur ; le rôle de son fils, chef de l'armée, est au cœur des débats.", "Born in 1944, the president has named no successor; the role of his son, the army chief, is at the heart of debate.")),
            (("La liberté de la presse", "Press freedom"), ("Fermeture de médias par l'armée en juin 2026.", "Media closed by the army in June 2026.")),
            (("Le pétrole", "Oil"), ("L'oléoduc EACOP vers la Tanzanie est contesté par des agriculteurs, jusque devant la justice britannique.", "The EACOP pipeline to Tanzania is challenged by farmers, including in the British courts.")),
            (("Les réfugiés", "Refugees"), ("L'Ouganda est l'un des premiers pays d'accueil de réfugiés en Afrique, venus surtout du Soudan du Sud et de RD Congo.", "Uganda is one of Africa's largest refugee-hosting countries, mainly from South Sudan and DR Congo.")),
            (("La loi anti-homosexualité", "Anti-Homosexuality Act"), ("Adoptée en 2023, elle prévoit jusqu'à la peine de mort dans certains cas.", "Passed in 2023, it provides for the death penalty in some cases.")),
        ],
        "src": [W("2026_in_Uganda"), W("Uganda")],
    },
    "history": [
        ("1962", ("Indépendance vis-à-vis du Royaume-Uni.", "Independence from the United Kingdom.")),
        ("1971", ("Coup d'État d'Idi Amin.", "Idi Amin's coup.")),
        ("1979", ("Chute d'Idi Amin, chassé par l'armée tanzanienne et des exilés.", "Idi Amin is ousted by the Tanzanian army and exiles.")),
        ("1986", ("Yoweri Museveni prend Kampala.", "Yoweri Museveni takes Kampala.")),
        ("1995", ("Constitution actuelle.", "Current constitution.")),
        ("2005", ("Retour du multipartisme et fin de la limite des mandats.", "Return of multiparty politics and end of term limits.")),
        ("2026", ("Septième mandat de Museveni.", "Museveni's seventh term.")),
    ],
    "sources": [
        (("Wikipédia : Ouganda", "Wikipedia: Uganda"), "https://en.wikipedia.org/wiki/Uganda"),
        (("Wikipédia : élections générales de 2026", "Wikipedia: 2026 general election"), "https://en.wikipedia.org/wiki/2026_Ugandan_general_election"),
        (("Wikipédia : l'Ouganda en 2026", "Wikipedia: 2026 in Uganda"), "https://en.wikipedia.org/wiki/2026_in_Uganda"),
    ],
}

# --------------------------------------------------------------------------------------------
AO = {
    "name": ("Angola", "Angola"),
    "date": D24,
    "region": OI,
    "desc": ("La vie politique angolaise en clair : le président João Lourenço, le MPLA au pouvoir depuis 1975, l'UNITA, les élections d'août 2027, le pétrole et les enjeux. Archè, une création Stoicism.",
             "Angolan politics explained: President João Lourenço, the MPLA in power since 1975, UNITA, the August 2027 elections, oil and the issues. Archè, a Stoicism creation."),
    "flag": ["#cc092f", "#000000", "#ffcb00"],
    "lead": ("Ancienne colonie portugaise, indépendante en 1975, l'Angola a connu une guerre civile jusqu'en 2002 entre le MPLA, au pouvoir depuis l'indépendance, et l'UNITA. Depuis la Constitution de 2010, le président n'est pas élu directement : c'est la tête de liste du parti arrivé en tête aux législatives. João Lourenço, élu en 2017 et réélu en 2022, ne peut pas se représenter aux élections prévues d'ici août 2027. Le pays est l'un des grands producteurs de pétrole d'Afrique.",
             "A former Portuguese colony, independent in 1975, Angola went through a civil war until 2002 between the MPLA, in power since independence, and UNITA. Under the 2010 constitution, the president is not directly elected: the post goes to the head of the list of the party that wins the parliamentary election. João Lourenço, elected in 2017 and re-elected in 2022, cannot stand again in the elections due by August 2027. The country is one of Africa's major oil producers."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2010", "2010 constitution")),
        (("Président", "President"), ("João Lourenço (MPLA)", "João Lourenço (MPLA)"), ("Depuis le 26 septembre 2017", "Since 26 September 2017")),
        (("Vice-présidente", "Vice-President"), ("Esperança da Costa", "Esperança da Costa"), ("Depuis 2022", "Since 2022")),
        (("Parlement", "Parliament"), ("Assemblée nationale (220)", "National Assembly (220)"), ("124 sièges pour le MPLA", "124 seats for the MPLA")),
        (("Prochaines élections", "Next elections"), ("Générales", "General"), ("D'ici août 2027", "By August 2027")),
        (("Capitale", "Capital"), ("Luanda", "Luanda"), ("36,6 millions d'habitants (recensement)", "36.6 million people (census)")),
        (("Langue officielle", "Official language"), ("Portugais", "Portuguese"), ("Monnaie : le kwanza", "Currency: the kwanza")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [
            {"d": ("D'ici août 2027", "By August 2027"), "h": ("Élections générales", "General election"), "p": ("Les 220 députés sont élus ; la tête de liste du parti vainqueur devient président. João Lourenço a fait ses deux mandats.", "All 220 MPs are elected; the head of the winning party's list becomes president. João Lourenço has served his two terms.")},
        ],
        "next_src": [W("2027_Angolan_general_election")],
        "news": [
            {"d": ("24 juillet 2026", "24 July 2026"), "h": ("Droits de douane américains", "US tariffs"), "p": ("Les États-Unis imposent 12,5 % de droits sur les produits angolais, en invoquant du travail forcé dans les chaînes d'approvisionnement.", "The United States imposes a 12.5% tariff on Angolan goods, citing forced labour in supply chains.")},
            {"d": ("23 juillet 2026", "23 July 2026"), "h": ("Deux Russes condamnés", "Two Russians convicted"), "p": ("Pour espionnage et terrorisme : selon la justice, ils voulaient influencer les élections de 2027.", "For espionage and terrorism: according to the court, they sought to influence the 2027 elections.")},
            {"d": ("18-21 avril 2026", "18-21 April 2026"), "h": ("Visite du pape Léon XIV", "Visit by Pope Leo XIV"), "p": ("Le pape se rend en Angola.", "The pope visits Angola.")},
            {"d": ("Mars-avril 2026", "March-April 2026"), "h": ("Inondations", "Floods"), "p": ("71 morts.", "71 dead.")},
        ],
        "src": [W("2026_in_Angola")],
    },
    "regime": {
        "intro": ("Un président élu avec son parti.", "A president elected together with his party."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Élu par les législatives", "Elected through the parliamentary vote"), "p": ("Tête de liste du parti arrivé premier, il est chef de l'État et du gouvernement, pour cinq ans, deux mandats au plus.", "Head of the list of the party that comes first, they are head of state and government, for five years, two terms at most.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("220 députés", "220 MPs"), "p": ("Élus à la proportionnelle : 130 sur une liste nationale, 90 dans les 18 provinces.", "Elected by proportional representation: 130 on a national list, 90 in the 18 provinces.")},
            {"k": ("Le vice-président", "The vice-president"), "h": ("Numéro deux de la liste", "Number two on the list"), "p": ("Il remplace le président en cas d'empêchement.", "They replace the president if needed.")},
        ],
        "callout": ("José Eduardo dos Santos a dirigé le pays de 1979 à 2017 ; son successeur João Lourenço a lancé des poursuites anticorruption visant notamment sa famille.", "José Eduardo dos Santos ruled from 1979 to 2017; his successor João Lourenço launched anti-corruption cases targeting, among others, his family."),
        "src": [W("Politics_of_Angola"), W("Angola")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "João Lourenço", "photo": "João Lourenço",
             "text": ("Ancien général et ministre de la Défense, président de l'Union africaine en 2025-2026.", "A former general and defence minister, chair of the African Union in 2025-2026."),
             "facts": [(("En fonction depuis", "In office since"), ("26 septembre 2017", "26 September 2017"))]},
        ],
        "src": [W("Angola"), W("Jo%C3%A3o_Louren%C3%A7o")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 24 août 2022", "Elected on 24 August 2022"), "rows": 4,
         "groups": [["MPLA", ("Mouvement populaire de libération de l'Angola", "People's Movement for the Liberation of Angola"), 124, "#c8102e"], ["UNITA", ("Union nationale pour l'indépendance totale de l'Angola", "National Union for the Total Independence of Angola"), 90, "#2e8b57"],
                    ["PRS", ("Parti du renouveau social", "Social Renewal Party"), 2, "#e07020"], ["FNLA", ("Front national de libération de l'Angola", "National Liberation Front of Angola"), 2, "#e5c100"], ["PHA", ("Parti humaniste d'Angola", "Humanist Party of Angola"), 2, "#7a6bb0"]],
         "src": [W("2022_Angolan_general_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("Mouvement populaire de libération de l'Angola", "People's Movement for the Liberation of Angola"), "MPLA", ("Centre gauche, autrefois marxiste", "Centre-left, formerly Marxist"), ("Au pouvoir depuis 1975.", "In power since 1975.")),
            (("Union nationale pour l'indépendance totale de l'Angola", "National Union for the Total Independence of Angola"), "UNITA", ("Centre droit", "Centre-right"), ("Ancienne rébellion, premier parti d'opposition, dirigée par Adalberto Costa Júnior.", "A former rebel movement, now the main opposition party, led by Adalberto Costa Júnior.")),
        ],
        "src": [W("2022_Angolan_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national.", "The latest national vote."),
        "list": [
            {"k": ("Élections générales, 24 août 2022", "General election, 24 August 2022"), "h": ("Le MPLA l'emporte de justesse", "The MPLA wins narrowly"),
             "p": ("51,2 % pour le MPLA, 44 % pour l'UNITA, son meilleur résultat ; participation de 44,8 %. L'UNITA a contesté les résultats.", "51.2% for the MPLA, 44% for UNITA, its best result; 44.8% turnout. UNITA disputed the results."),
             "bars": [("MPLA", 124), ("UNITA", 90)], "aria": ("Sièges en 2022", "Seats in 2022"), "src": [W("2022_Angolan_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La succession de Lourenço", "Succeeding Lourenço"), ("Le MPLA doit choisir sa tête de liste pour 2027.", "The MPLA must choose its lead candidate for 2027.")),
            (("La dépendance au pétrole", "Oil dependence"), ("L'essentiel des exportations ; l'Angola a quitté l'OPEP en 2024.", "Most of its exports; Angola left OPEC in 2024.")),
            (("Les inégalités", "Inequality"), ("Indice de Gini de 51,3, parmi les plus élevés du monde.", "A Gini index of 51.3, among the highest in the world.")),
            (("Le corridor de Lobito", "The Lobito Corridor"), ("Une voie ferrée vers la Zambie et la RD Congo, soutenue par les États-Unis et l'UE.", "A railway to Zambia and DR Congo, backed by the United States and the EU.")),
        ],
        "src": [W("Angola")],
    },
    "history": [
        ("1975", ("Indépendance ; début de la guerre civile.", "Independence; civil war begins.")),
        ("1979", ("José Eduardo dos Santos devient président.", "José Eduardo dos Santos becomes president.")),
        ("1992", ("Premières élections ; la guerre reprend.", "First elections; war resumes.")),
        ("2002", ("Mort de Jonas Savimbi, chef de l'UNITA ; fin de la guerre.", "UNITA leader Jonas Savimbi is killed; the war ends.")),
        ("2010", ("Nouvelle Constitution.", "New constitution.")),
        ("2017", ("João Lourenço succède à dos Santos.", "João Lourenço succeeds dos Santos.")),
        ("2022", ("Réélection serrée du MPLA.", "Narrow MPLA re-election.")),
    ],
    "sources": [
        (("Wikipédia : Angola", "Wikipedia: Angola"), "https://en.wikipedia.org/wiki/Angola"),
        (("Wikipédia : élections de 2022", "Wikipedia: 2022 election"), "https://en.wikipedia.org/wiki/2022_Angolan_general_election"),
        (("Wikipédia : élections de 2027", "Wikipedia: 2027 election"), "https://en.wikipedia.org/wiki/2027_Angolan_general_election"),
    ],
}

# --------------------------------------------------------------------------------------------
MZ = {
    "name": ("Mozambique", "Mozambique"),
    "date": D24,
    "region": OI,
    "desc": ("La vie politique mozambicaine en clair : le président Daniel Chapo, le FRELIMO au pouvoir depuis 1975, la contestation de 2024, l'insurrection au Cabo Delgado et les enjeux. Archè, une création Stoicism.",
             "Mozambican politics explained: President Daniel Chapo, FRELIMO in power since 1975, the 2024 protests, the Cabo Delgado insurgency and the issues. Archè, a Stoicism creation."),
    "flag": ["#007168", "#fce100", "#d21034"],
    "lead": ("Indépendant du Portugal en 1975, le Mozambique est gouverné depuis par le FRELIMO. Après une guerre civile avec la RENAMO jusqu'en 1992, le pays est devenu multipartite. Daniel Chapo a été élu président en octobre 2024 avec 65 % des voix ; son rival Venâncio Mondlane a dénoncé une fraude, et des mois de manifestations ont fait plusieurs centaines de morts. Dans le nord, la province du Cabo Delgado subit depuis 2017 une insurrection jihadiste ; le grand projet gazier de TotalEnergies y a redémarré en janvier 2026.",
             "Independent from Portugal in 1975, Mozambique has been governed ever since by FRELIMO. After a civil war with RENAMO until 1992, the country became multiparty. Daniel Chapo was elected president in October 2024 with 65% of the vote; his rival Venâncio Mondlane alleged fraud, and months of protests left several hundred dead. In the north, Cabo Delgado province has faced a jihadist insurgency since 2017; TotalEnergies' major gas project there restarted in January 2026."),
    "facts": [
        (("Régime", "System"), ("République semi-présidentielle", "Semi-presidential republic"), ("Parti dominant depuis l'indépendance", "Dominant party since independence")),
        (("Président", "President"), ("Daniel Chapo (FRELIMO)", "Daniel Chapo (FRELIMO)"), ("Depuis le 15 janvier 2025", "Since 15 January 2025")),
        (("Première ministre", "Prime Minister"), ("Maria Benvinda Levy", "Maria Benvinda Levy"), ("Depuis janvier 2025", "Since January 2025")),
        (("Parlement", "Parliament"), ("Assemblée de la République (250)", "Assembly of the Republic (250)"), ("171 sièges pour le FRELIMO", "171 seats for FRELIMO")),
        (("Prochaines élections", "Next elections"), ("Générales", "General"), ("2029", "2029")),
        (("Capitale", "Capital"), ("Maputo", "Maputo"), ("34,9 millions d'habitants (estimation 2024)", "34.9 million people (2024 estimate)")),
        (("Dans le monde", "In the world"), ("ONU, Union africaine, SADC, Commonwealth", "UN, African Union, SADC, Commonwealth"), ("Langue officielle : portugais", "Official language: Portuguese")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [
            {"d": ("2029", "2029"), "h": ("Élections générales", "General election"), "p": ("Présidentielle, législatives et provinciales, cinq ans après le scrutin d'octobre 2024.", "Presidential, parliamentary and provincial elections, five years after the October 2024 vote.")},
        ],
        "next_src": [W("2024_Mozambican_general_election")],
        "news": [
            {"d": ("6 juin 2026", "6 June 2026"), "h": ("Un évêque tué", "A bishop killed"), "p": ("L'évêque de Quelimane, Osório Citora Afonso, est abattu chez lui par des inconnus.", "The bishop of Quelimane, Osório Citora Afonso, is shot dead at home by unknown gunmen.")},
            {"d": ("27 janvier 2026", "27 January 2026"), "h": ("Le gaz redémarre", "Gas restarts"), "p": ("TotalEnergies relance son projet de gaz naturel liquéfié au Cabo Delgado, suspendu depuis l'attaque de Palma en 2021.", "TotalEnergies restarts its liquefied natural gas project in Cabo Delgado, suspended since the 2021 Palma attack.")},
            {"d": ("Janvier-février 2026", "January-February 2026"), "h": ("Inondations et cyclone", "Floods and a cyclone"), "p": ("Des inondations frappent Maputo, puis le cyclone Gezani touche la province d'Inhambane.", "Floods hit Maputo, then Cyclone Gezani strikes Inhambane province.")},
        ],
        "src": [W("2026_in_Mozambique")],
    },
    "regime": {
        "intro": ("Un président élu au suffrage direct et un Premier ministre nommé.", "A directly elected president and an appointed prime minister."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu pour cinq ans, deux mandats au plus ; il préside le Conseil des ministres.", "Elected for five years, two terms at most; they chair the Council of Ministers.")},
            {"k": ("Le Premier ministre", "The prime minister"), "h": ("Nommé par le président", "Appointed by the president"), "p": ("Il coordonne le gouvernement.", "They coordinate the government.")},
            {"k": ("L'Assemblée de la République", "The Assembly of the Republic"), "h": ("250 députés", "250 MPs"), "p": ("Élus à la proportionnelle pour cinq ans.", "Elected by proportional representation for five years.")},
        ],
        "callout": ("L'accord de Rome de 1992 a mis fin à seize ans de guerre civile, qui avait fait environ un million de morts selon les estimations.", "The 1992 Rome agreement ended sixteen years of civil war, which killed around a million people according to estimates."),
        "src": [W("Politics_of_Mozambique"), W("Mozambique")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Daniel Chapo", "photo": "Daniel Chapo",
             "text": ("Ancien gouverneur de la province d'Inhambane, il est le premier président né après l'indépendance.", "A former governor of Inhambane province, he is the first president born after independence."),
             "facts": [(("En fonction depuis", "In office since"), ("15 janvier 2025", "15 January 2025"))]},
            {"role": ("Première ministre", "Prime Minister"), "name": "Maria Benvinda Levy", "photo": "Maria Benvinda Levy",
             "text": ("Nommée après l'investiture de Daniel Chapo.", "Appointed after Daniel Chapo took office."),
             "facts": [(("En fonction depuis", "In office since"), ("Janvier 2025", "January 2025"))]},
        ],
        "src": [W("Mozambique"), W("Daniel_Chapo")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée de la République", "Assembly of the Republic"), "meta": ("Élue le 9 octobre 2024", "Elected on 9 October 2024"), "rows": 4,
         "groups": [["FRELIMO", ("Front de libération du Mozambique", "Mozambique Liberation Front"), 171, "#d21034"], ["PODEMOS", ("Parti optimiste pour le développement du Mozambique", "Optimist Party for the Development of Mozambique"), 43, "#f39c12"],
                    ["RENAMO", ("Résistance nationale mozambicaine", "Mozambican National Resistance"), 28, "#1f4e9e"], ["MDM", ("Mouvement démocratique du Mozambique", "Democratic Movement of Mozambique"), 8, "#7a6bb0"]],
         "src": [W("2024_Mozambican_general_election")]},
    ]},
    "parties": {
        "intro": ("Les partis représentés.", "The parties represented."),
        "list": [
            (("Front de libération du Mozambique", "Mozambique Liberation Front"), "FRELIMO", ("Centre gauche, autrefois marxiste", "Centre-left, formerly Marxist"), ("Au pouvoir depuis 1975.", "In power since 1975.")),
            (("PODEMOS", "PODEMOS"), "PODEMOS", ("Non classé", "Unclassified"), ("Petit parti qui a soutenu Venâncio Mondlane en 2024, devenu premier parti d'opposition.", "A small party that backed Venâncio Mondlane in 2024 and became the largest opposition party.")),
            (("Résistance nationale mozambicaine", "Mozambican National Resistance"), "RENAMO", ("Conservateur", "Conservative"), ("Ancienne rébellion de la guerre civile.", "Former civil-war rebel movement.")),
        ],
        "src": [W("2024_Mozambican_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national.", "The latest national vote."),
        "list": [
            {"k": ("Présidentielle, 9 octobre 2024", "Presidential election, 9 October 2024"), "h": ("Chapo élu, Mondlane conteste", "Chapo elected, Mondlane disputes"),
             "p": ("65,2 % pour Daniel Chapo, 24,2 % pour Venâncio Mondlane, 6,6 % pour Ossufo Momade (RENAMO).", "65.2% for Daniel Chapo, 24.2% for Venâncio Mondlane, 6.6% for Ossufo Momade (RENAMO)."),
             "bars": [("Chapo", 65.17), ("Mondlane", 24.19), ("Momade", 6.62)], "aria": ("Voix en 2024 (%)", "Votes in 2024 (%)"), "src": [W("2024_Mozambican_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le Cabo Delgado", "Cabo Delgado"), ("Une insurrection liée à l'État islamique depuis 2017 ; des troupes rwandaises appuient l'armée.", "An insurgency linked to the Islamic State since 2017; Rwandan troops support the army.")),
            (("Le gaz", "Gas"), ("Les projets de gaz naturel liquéfié pourraient transformer l'économie.", "Liquefied natural gas projects could transform the economy.")),
            (("La crise post-électorale", "Post-election crisis"), ("La contestation de 2024-2025 a laissé des tensions profondes.", "The 2024-2025 protests left deep tensions.")),
            (("Le climat", "Climate"), ("Cyclones et inondations frappent régulièrement la côte.", "Cyclones and floods regularly hit the coast.")),
        ],
        "src": [W("Mozambique"), W("2026_in_Mozambique")],
    },
    "history": [
        ("1964", ("Début de la guerre d'indépendance menée par le FRELIMO.", "FRELIMO begins the war of independence.")),
        ("1975", ("Indépendance.", "Independence.")),
        ("1977", ("Début de la guerre civile avec la RENAMO.", "Civil war with RENAMO begins.")),
        ("1992", ("Accord de paix de Rome.", "Rome peace agreement.")),
        ("1994", ("Premières élections multipartites.", "First multiparty elections.")),
        ("2017", ("Début de l'insurrection au Cabo Delgado.", "The Cabo Delgado insurgency begins.")),
        ("2024", ("Élections contestées et manifestations.", "Disputed elections and protests.")),
    ],
    "sources": [
        (("Wikipédia : Mozambique", "Wikipedia: Mozambique"), "https://en.wikipedia.org/wiki/Mozambique"),
        (("Wikipédia : élections de 2024", "Wikipedia: 2024 election"), "https://en.wikipedia.org/wiki/2024_Mozambican_general_election"),
    ],
}

# --------------------------------------------------------------------------------------------
ZM = {
    "name": ("Zambie", "Zambia"),
    "date": D24,
    "region": OI,
    "desc": ("La vie politique zambienne en clair : le président Hakainde Hichilema, réélu en août 2026, l'UPND, l'opposition de Brian Mundubile, le cuivre et la dette. Archè, une création Stoicism.",
             "Zambian politics explained: President Hakainde Hichilema, re-elected in August 2026, the UPND, Brian Mundubile's opposition, copper and debt. Archè, a Stoicism creation."),
    "flag": ["#198a00", "#de2010", "#ef7d00"],
    "lead": ("La Zambie a connu plusieurs alternances pacifiques depuis le retour du multipartisme en 1991. Hakainde Hichilema, homme d'affaires et chef de l'UPND, a battu le président sortant en 2021, puis a été réélu dès le premier tour le 13 août 2026 avec 60,6 % des voix. Son principal adversaire, Brian Mundubile, a été arrêté pendant le dépouillement puis inculpé de trahison. Les observateurs ont jugé le scrutin libre et transparent mais pas équitable. L'économie dépend du cuivre.",
             "Zambia has seen several peaceful transfers of power since multiparty politics returned in 1991. Hakainde Hichilema, a businessman and UPND leader, defeated the incumbent in 2021, then was re-elected in the first round on 13 August 2026 with 60.6% of the vote. His main opponent, Brian Mundubile, was arrested during the count and then charged with treason. Observers judged the vote free and transparent but not fair. The economy depends on copper."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1991, révisée en 2016 et 2025", "1991 constitution, amended in 2016 and 2025")),
        (("Président", "President"), ("Hakainde Hichilema (UPND)", "Hakainde Hichilema (UPND)"), ("Depuis le 24 août 2021, réélu en 2026", "Since 24 August 2021, re-elected in 2026")),
        (("Vice-présidente", "Vice-President"), ("Mutale Nalumango", "Mutale Nalumango"), ("Depuis 2021", "Since 2021")),
        (("Parlement", "Parliament"), ("Assemblée nationale", "National Assembly"), ("Majorité absolue pour l'UPND", "Absolute majority for the UPND")),
        (("Prochaines élections", "Next elections"), ("Générales", "General"), ("2031", "2031")),
        (("Capitale", "Capital"), ("Lusaka", "Lusaka"), ("20,2 millions d'habitants (estimation 2023)", "20.2 million people (2023 estimate)")),
        (("Dans le monde", "In the world"), ("ONU, Union africaine, SADC, Commonwealth", "UN, African Union, SADC, Commonwealth"), ("Grand producteur de cuivre", "Major copper producer")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [
            {"d": ("2031", "2031"), "h": ("Élections générales", "General election"), "p": ("Hakainde Hichilema aura fait ses deux mandats.", "Hakainde Hichilema will have served his two terms.")},
        ],
        "next_src": [W("2026_Zambian_general_election")],
        "news": [
            {"d": ("1er septembre 2026", "1 September 2026"), "h": ("Second mandat", "Second term"), "p": ("Hakainde Hichilema prête serment.", "Hakainde Hichilema is sworn in.")},
            {"d": ("30 août 2026", "30 August 2026"), "h": ("Mundubile inculpé de trahison", "Mundubile charged with treason"), "p": ("Le candidat d'opposition avait été arrêté le 14 août à Lusaka avec dix autres personnes ; un ancien ministre est mort lors de l'opération.", "The opposition candidate had been arrested on 14 August in Lusaka with ten others; a former minister died during the operation.")},
            {"d": ("13 août 2026", "13 August 2026"), "h": ("Réélection d'Hichilema", "Hichilema re-elected"), "p": ("60,6 % contre 37,7 % pour Brian Mundubile.", "60.6% against 37.7% for Brian Mundubile.")},
            {"d": ("Avril 2026", "April 2026"), "h": ("Le corps d'Edgar Lungu", "Edgar Lungu's body"), "p": ("La justice sud-africaine ordonne le retour en Zambie du corps de l'ancien président, mort en 2025, au cœur d'un conflit entre sa famille et le gouvernement.", "A South African court orders the former president's body, who died in 2025, returned to Zambia, amid a dispute between his family and the government.")},
        ],
        "src": [W("2026_in_Zambia"), W("2026_Zambian_general_election")],
    },
    "regime": {
        "intro": ("Un régime présidentiel.", "A presidential system."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu au suffrage direct pour cinq ans, avec plus de 50 % des voix, deux mandats au plus.", "Directly elected for five years with more than 50% of the vote, two terms at most.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("Un système mixte depuis 2025", "A mixed system since 2025"), "p": ("226 députés élus en circonscription, 40 à la proportionnelle (femmes, jeunes, personnes handicapées) et des membres nommés.", "226 MPs elected in constituencies, 40 by proportional representation (women, youth, people with disabilities) and appointed members.")},
        ],
        "callout": ("En 1991, Kenneth Kaunda, président depuis l'indépendance, a accepté sa défaite face à Frederick Chiluba.", "In 1991, Kenneth Kaunda, president since independence, accepted defeat by Frederick Chiluba."),
        "src": [W("2026_Zambian_general_election"), W("Zambia")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Hakainde Hichilema", "photo": "Hakainde Hichilema",
             "text": ("Homme d'affaires, candidat malheureux à cinq présidentielles avant sa victoire de 2021.", "A businessman who lost five presidential elections before winning in 2021."),
             "facts": [(("En fonction depuis", "In office since"), ("24 août 2021", "24 August 2021"))]},
            {"role": ("Vice-présidente", "Vice-President"), "name": "Mutale Nalumango", "photo": "Mutale Nalumango",
             "text": ("Colistière du président en 2021 et en 2026.", "The president's running mate in 2021 and 2026."),
             "facts": [(("En fonction depuis", "In office since"), ("2021", "2021"))]},
        ],
        "src": [W("Zambia"), W("Hakainde_Hichilema")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 13 août 2026", "Elected on 13 August 2026"), "rows": 4,
         "groups": [["UPND", ("Parti uni pour le développement national", "United Party for National Development"), 160, "#d62828"], ["NRPUP", ("Parti de la réconciliation nationale (Alliance Tonse)", "National Reconciliation Party (Tonse Alliance)"), 76, "#2a6db0"],
                    ["AUT", ("Autres, indépendants et membres nommés", "Others, independents and appointed members"), 42, GRAY]],
         "note": ("Répartition des 278 sièges pourvus, y compris les sièges proportionnels et nommés.", "Distribution of the 278 filled seats, including proportional and appointed seats."),
         "src": [W("2026_Zambian_general_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("Parti uni pour le développement national", "United Party for National Development"), "UPND", ("Libéral", "Liberal"), ("Au pouvoir depuis 2021.", "In power since 2021.")),
            (("Parti de la réconciliation nationale pour l'unité et la prospérité", "National Reconciliation Party for Unity and Prosperity"), "NRPUP", ("Populisme", "Populism"), ("Principal parti de l'Alliance Tonse, qui réunit des héritiers du Front patriotique d'Edgar Lungu.", "Main party of the Tonse Alliance, which gathers heirs of Edgar Lungu's Patriotic Front.")),
        ],
        "src": [W("2026_Zambian_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national.", "The latest national vote."),
        "list": [
            {"k": ("Présidentielle, 13 août 2026", "Presidential election, 13 August 2026"), "h": ("Hichilema réélu au premier tour", "Hichilema re-elected in the first round"),
             "p": ("60,64 % pour Hakainde Hichilema, 37,72 % pour Brian Mundubile ; participation de 58 %.", "60.64% for Hakainde Hichilema, 37.72% for Brian Mundubile; 58% turnout."),
             "bars": [("Hichilema", 60.64), ("Mundubile", 37.72)], "aria": ("Voix en 2026 (%)", "Votes in 2026 (%)"), "src": [W("2026_Zambian_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La dette", "Debt"), ("En défaut de paiement en 2020, la Zambie a restructuré sa dette avec ses créanciers, dont la Chine.", "After defaulting in 2020, Zambia restructured its debt with creditors, including China.")),
            (("Le cuivre", "Copper"), ("Principale exportation ; le gouvernement veut tripler la production.", "The main export; the government wants to triple production.")),
            (("L'espace politique", "Political space"), ("L'arrestation du principal candidat d'opposition a été critiquée par des observateurs.", "The arrest of the main opposition candidate was criticised by observers.")),
            (("La sécheresse et l'électricité", "Drought and power"), ("La sécheresse de 2024 a réduit la production hydroélectrique du barrage de Kariba.", "The 2024 drought cut hydropower output from the Kariba dam.")),
        ],
        "src": [W("Zambia"), W("2026_Zambian_general_election")],
    },
    "history": [
        ("1964", ("Indépendance ; Kenneth Kaunda président.", "Independence; Kenneth Kaunda becomes president.")),
        ("1972", ("Parti unique.", "One-party state.")),
        ("1991", ("Retour du multipartisme, défaite de Kaunda.", "Multiparty politics returns; Kaunda is defeated.")),
        ("2011", ("Alternance au profit de Michael Sata.", "Power passes to Michael Sata.")),
        ("2021", ("Victoire d'Hakainde Hichilema.", "Hakainde Hichilema wins.")),
        ("2026", ("Réélection d'Hichilema.", "Hichilema re-elected.")),
    ],
    "sources": [
        (("Wikipédia : Zambie", "Wikipedia: Zambia"), "https://en.wikipedia.org/wiki/Zambia"),
        (("Wikipédia : élections de 2026", "Wikipedia: 2026 election"), "https://en.wikipedia.org/wiki/2026_Zambian_general_election"),
        (("Wikipédia : la Zambie en 2026", "Wikipedia: 2026 in Zambia"), "https://en.wikipedia.org/wiki/2026_in_Zambia"),
    ],
}

# --------------------------------------------------------------------------------------------
ZW = {
    "name": ("Zimbabwe", "Zimbabwe"),
    "date": D24,
    "region": OI,
    "desc": ("La vie politique zimbabwéenne en clair : le président Emmerson Mnangagwa, la ZANU-PF, la révision constitutionnelle de 2026 qui allonge les mandats à sept ans et confie l'élection du président au Parlement, et les enjeux. Archè, une création Stoicism.",
             "Zimbabwean politics explained: President Emmerson Mnangagwa, ZANU-PF, the 2026 constitutional amendment that extends terms to seven years and gives parliament the election of the president, and the issues. Archè, a Stoicism creation."),
    "flag": ["#319208", "#ffd200", "#de2010"],
    "lead": ("Gouverné depuis l'indépendance de 1980 par la ZANU-PF, le Zimbabwe a été dirigé par Robert Mugabe jusqu'à sa chute en 2017, poussé dehors par l'armée. Son ancien vice-président Emmerson Mnangagwa lui a succédé et a été réélu en 2018 et 2023. Une révision constitutionnelle promulguée le 7 juillet 2026 allonge de cinq à sept ans les mandats du président et du Parlement, avec des dispositions transitoires pour les élus en place, et remplace l'élection directe du président par un vote du Parlement. Ses critiques y voient un recul démocratique.",
             "Governed since independence in 1980 by ZANU-PF, Zimbabwe was led by Robert Mugabe until his fall in 2017, pushed out by the army. His former vice-president Emmerson Mnangagwa succeeded him and was re-elected in 2018 and 2023. A constitutional amendment signed into law on 7 July 2026 extends the terms of the president and parliament from five to seven years, with transitional provisions for current office-holders, and replaces the direct election of the president with a vote in parliament. Critics see it as a democratic setback."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Président élu par le Parlement depuis la révision de 2026", "President elected by parliament since the 2026 amendment")),
        (("Président", "President"), ("Emmerson Mnangagwa (ZANU-PF)", "Emmerson Mnangagwa (ZANU-PF)"), ("Depuis le 24 novembre 2017", "Since 24 November 2017")),
        (("Vice-présidents", "Vice-Presidents"), ("Constantino Chiwenga et Kembo Mohadi", "Constantino Chiwenga and Kembo Mohadi"), ("Chiwenga, ancien chef de l'armée", "Chiwenga, a former army chief")),
        (("Parlement", "Parliament"), ("Assemblée nationale (280) et Sénat", "National Assembly (280) and Senate"), ("Sénat porté de 80 à 90 membres en 2026", "Senate increased from 80 to 90 members in 2026")),
        (("Durée des mandats", "Terms"), ("Sept ans", "Seven years"), ("Depuis la révision de juillet 2026", "Since the July 2026 amendment")),
        (("Capitale", "Capital"), ("Harare", "Harare"), ("17,2 millions d'habitants (estimation 2026)", "17.2 million people (2026 estimate)")),
        (("Dans le monde", "In the world"), ("ONU, Union africaine, SADC", "UN, African Union, SADC"), ("Membre du Conseil de sécurité en 2027-2028", "Security Council member in 2027-2028")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [
            {"d": ("1er janvier 2027", "1 January 2027"), "h": ("Au Conseil de sécurité", "On the Security Council"), "p": ("Le Zimbabwe, élu le 3 juin 2026, siège pour deux ans.", "Zimbabwe, elected on 3 June 2026, sits for two years.")},
        ],
        "next_src": [W("2026_United_Nations_Security_Council_election")],
        "news": [
            {"d": ("11 août 2026", "11 August 2026"), "h": ("Naufrage sur le lac Kariba", "Lake Kariba ferry disaster"), "p": ("Au moins 94 morts dans le naufrage d'un ferry surchargé.", "At least 94 dead when an overloaded ferry capsizes.")},
            {"d": ("7 juillet 2026", "7 July 2026"), "h": ("Révision constitutionnelle promulguée", "Constitutional amendment signed"), "p": ("Adoptée par l'Assemblée (216 voix contre 42) puis le Sénat (75 contre 4) : mandats de sept ans, président élu par le Parlement réuni.", "Passed by the Assembly (216 to 42) then the Senate (75 to 4): seven-year terms, president elected by a joint sitting of parliament.")},
            {"d": ("3 juin 2026", "3 June 2026"), "h": ("Élu au Conseil de sécurité", "Elected to the Security Council"), "p": ("Pour 2027-2028.", "For 2027-2028.")},
            {"d": ("25 février 2026", "25 February 2026"), "h": ("Exportations de lithium suspendues", "Lithium exports suspended"), "p": ("Le gouvernement interdit l'exportation de minerais bruts et de concentré de lithium.", "The government bans exports of raw minerals and lithium concentrate.")},
        ],
        "src": [W("2026_in_Zimbabwe"), W("Constitution_of_Zimbabwe")],
    },
    "regime": {
        "intro": ("Un régime présidentiel profondément modifié en 2026.", "A presidential system profoundly changed in 2026."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Élu par le Parlement", "Elected by parliament"), "p": ("Depuis 2026, il est élu par le Sénat et l'Assemblée nationale réunis, pour sept ans. Il est chef de l'État et du gouvernement.", "Since 2026, they are elected by the Senate and the National Assembly sitting together, for seven years. They are head of state and government.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("280 députés", "280 MPs"), "p": ("210 élus en circonscription, 60 femmes et 10 jeunes à la proportionnelle.", "210 elected in constituencies, 60 women and 10 youth by proportional representation.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("90 membres", "90 members"), "p": ("Dont dix nommés par le président pour leurs compétences, depuis 2026.", "Including ten appointed by the president for their skills, since 2026.")},
        ],
        "callout": ("Les partisans de la révision invoquent la stabilité ; l'opposition et des juristes estiment qu'elle affaiblit les contre-pouvoirs de la Constitution de 2013, adoptée par référendum.", "Supporters of the amendment cite stability; the opposition and legal experts say it weakens the checks of the 2013 constitution, adopted by referendum."),
        "src": [W("Constitution_of_Zimbabwe"), W("Politics_of_Zimbabwe")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Emmerson Mnangagwa", "photo": "Emmerson Mnangagwa",
             "text": ("Vétéran de la guerre d'indépendance, longtemps proche de Robert Mugabe, surnommé « le Crocodile ».", "A veteran of the independence war, long close to Robert Mugabe, nicknamed \"the Crocodile\"."),
             "facts": [(("En fonction depuis", "In office since"), ("24 novembre 2017", "24 November 2017"))]},
            {"role": ("Premier vice-président", "First Vice-President"), "name": "Constantino Chiwenga", "photo": "Constantino Chiwenga",
             "text": ("Ancien chef de l'armée, il a dirigé l'intervention militaire de 2017.", "A former army chief, he led the 2017 military intervention."),
             "facts": [(("En fonction depuis", "In office since"), ("Décembre 2017", "December 2017"))]},
        ],
        "src": [W("Zimbabwe"), W("Emmerson_Mnangagwa")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 23 août 2023", "Elected on 23 August 2023"), "rows": 4,
         "groups": [["ZANU-PF", ("Union nationale africaine du Zimbabwe - Front patriotique", "Zimbabwe African National Union - Patriotic Front"), 177, "#138a36"], ["CCC", ("Coalition des citoyens pour le changement", "Citizens Coalition for Change"), 103, "#e5c100"]],
         "note": ("Résultat de 2023 ; le CCC s'est ensuite divisé et plusieurs de ses élus ont été révoqués.", "2023 result; the CCC later split and several of its MPs were recalled."),
         "src": [W("2023_Zimbabwean_general_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("ZANU-PF", "ZANU-PF"), "ZANU-PF", ("Nationalisme africain", "African nationalism"), ("Au pouvoir depuis 1980.", "In power since 1980.")),
            (("Coalition des citoyens pour le changement", "Citizens Coalition for Change"), "CCC", ("Centre gauche", "Centre-left"), ("Fondée par Nelson Chamisa en 2022 ; il l'a quittée en 2024.", "Founded by Nelson Chamisa in 2022; he left it in 2024.")),
        ],
        "src": [W("2023_Zimbabwean_general_election")],
    },
    "elections": {
        "intro": ("Le dernier scrutin national.", "The latest national vote."),
        "list": [
            {"k": ("Présidentielle, 23 août 2023", "Presidential election, 23 August 2023"), "h": ("Mnangagwa réélu", "Mnangagwa re-elected"),
             "p": ("52,6 % pour Emmerson Mnangagwa, 44 % pour Nelson Chamisa. La mission d'observation de la SADC a relevé de nombreuses irrégularités.", "52.6% for Emmerson Mnangagwa, 44% for Nelson Chamisa. The SADC observer mission noted many irregularities."),
             "bars": [("Mnangagwa", 52.6), ("Chamisa", 44.03)], "aria": ("Voix en 2023 (%)", "Votes in 2023 (%)"), "src": [W("2023_Zimbabwean_general_election")]},
            {"k": ("Révision de la Constitution, juin 2026", "Constitutional amendment, June 2026"), "h": ("Sans référendum", "Without a referendum"),
             "p": ("Adoptée par l'Assemblée nationale (216 contre 42) et le Sénat (75 contre 4), promulguée le 7 juillet 2026.", "Passed by the National Assembly (216 to 42) and the Senate (75 to 4), signed into law on 7 July 2026."),
             "src": [W("Constitution_of_Zimbabwe")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La durée du pouvoir", "Length of tenure"), ("La ZANU-PF a voté en 2025 pour prolonger le mandat du président jusqu'en 2030 ; la révision de 2026 allonge les mandats en cours.", "ZANU-PF voted in 2025 to extend the president's term to 2030; the 2026 amendment extends current terms.")),
            (("La monnaie", "Currency"), ("Après l'hyperinflation des années 2000, le pays a lancé en 2024 une nouvelle monnaie, le ZiG.", "After the hyperinflation of the 2000s, the country launched a new currency, the ZiG, in 2024.")),
            (("Le lithium", "Lithium"), ("Premier producteur africain ; le gouvernement veut transformer le minerai sur place.", "Africa's largest producer; the government wants the ore processed locally.")),
            (("La terre", "Land"), ("Les fermiers expropriés lors de la réforme agraire des années 2000 commencent à être indemnisés.", "Farmers expropriated in the land reform of the 2000s are starting to receive compensation.")),
        ],
        "src": [W("Emmerson_Mnangagwa"), W("Zimbabwe")],
    },
    "history": [
        ("1965", ("La Rhodésie déclare unilatéralement son indépendance.", "Rhodesia unilaterally declares independence.")),
        ("1980", ("Indépendance du Zimbabwe ; Robert Mugabe au pouvoir.", "Zimbabwe becomes independent; Robert Mugabe in power.")),
        ("2000", ("Début de la réforme agraire accélérée.", "Fast-track land reform begins.")),
        ("2008", ("Hyperinflation et élections violentes.", "Hyperinflation and violent elections.")),
        ("2013", ("Nouvelle Constitution adoptée par référendum.", "New constitution adopted by referendum.")),
        ("2017", ("L'armée pousse Mugabe au départ ; Mnangagwa lui succède.", "The army pushes Mugabe out; Mnangagwa succeeds him.")),
        ("2026", ("Mandats portés à sept ans.", "Terms extended to seven years.")),
    ],
    "sources": [
        (("Wikipédia : Zimbabwe", "Wikipedia: Zimbabwe"), "https://en.wikipedia.org/wiki/Zimbabwe"),
        (("Wikipédia : Constitution du Zimbabwe", "Wikipedia: Constitution of Zimbabwe"), "https://en.wikipedia.org/wiki/Constitution_of_Zimbabwe"),
        (("Wikipédia : le Zimbabwe en 2026", "Wikipedia: 2026 in Zimbabwe"), "https://en.wikipedia.org/wiki/2026_in_Zimbabwe"),
    ],
}

# --------------------------------------------------------------------------------------------
TD = {
    "name": ("Tchad", "Chad"),
    "date": D24,
    "region": CAF,
    "desc": ("La vie politique tchadienne en clair : le président Mahamat Idriss Déby, le MPS, la transition après la mort d'Idriss Déby, la guerre au Soudan voisin et les enjeux. Archè, une création Stoicism.",
             "Chadian politics explained: President Mahamat Idriss Déby, the MPS, the transition after Idriss Déby's death, the war in neighbouring Sudan and the issues. Archè, a Stoicism creation."),
    "flag": ["#002664", "#fecb00", "#c60c30"],
    "lead": ("Le Tchad est dirigé par la famille Déby depuis 1990. À la mort d'Idriss Déby au front en avril 2021, son fils Mahamat a pris la tête d'un conseil militaire de transition. Une nouvelle Constitution a été adoptée par référendum en décembre 2023, puis il a été élu président en mai 2024 avec 61 % des voix, résultat contesté par son principal rival, Succès Masra. Le pays accueille des centaines de milliers de réfugiés du Soudan, dont la guerre déborde sur sa frontière. Les derniers soldats français sont partis début 2025.",
             "Chad has been ruled by the Déby family since 1990. When Idriss Déby died at the front in April 2021, his son Mahamat took over a transitional military council. A new constitution was adopted by referendum in December 2023, then he was elected president in May 2024 with 61% of the vote, a result disputed by his main rival, Succès Masra. The country hosts hundreds of thousands of refugees from Sudan, whose war spills over its border. The last French soldiers left in early 2025."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2023", "2023 constitution")),
        (("Président", "President"), ("Mahamat Idriss Déby (MPS)", "Mahamat Idriss Déby (MPS)"), ("Au pouvoir depuis avril 2021, élu en 2024", "In power since April 2021, elected in 2024")),
        (("Premier ministre", "Prime Minister"), ("Allamaye Halina", "Allamaye Halina"), ("Depuis le 23 mai 2024", "Since 23 May 2024")),
        (("Parlement", "Parliament"), ("Assemblée nationale (188) et Sénat", "National Assembly (188) and Senate"), ("124 sièges pour le MPS", "124 seats for the MPS")),
        (("Capitale", "Capital"), ("N'Djamena", "N'Djamena"), ("20 millions d'habitants (estimation 2026)", "20 million people (2026 estimate)")),
        (("Langues officielles", "Official languages"), ("Français et arabe", "French and Arabic"), ("Monnaie : franc CFA", "Currency: CFA franc")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [],
        "news": [
            {"d": ("28 juillet 2026", "28 July 2026"), "h": ("Retrait de la CPI annoncé", "ICC withdrawal announced"), "p": ("Le Tchad annonce son intention de quitter la Cour pénale internationale, qu'il accuse de partialité envers l'Afrique.", "Chad announces plans to leave the International Criminal Court, which it accuses of bias against Africa.")},
            {"d": ("8 mai 2026", "8 May 2026"), "h": ("Opposants condamnés", "Opponents sentenced"), "p": ("Huit responsables du Groupe de concertation des acteurs politiques sont condamnés à huit ans de prison pour rébellion.", "Eight leaders of the opposition Political Actors Consultation Group are sentenced to eight years in prison for rebellion.")},
            {"d": ("4 mai 2026", "4 May 2026"), "h": ("Attaque de Boko Haram", "Boko Haram attack"), "p": ("23 soldats tués sur l'île de Barka Tolorom, dans le lac Tchad.", "23 soldiers killed on Barka Tolorom island, in Lake Chad.")},
            {"d": ("Février-mars 2026", "February-March 2026"), "h": ("Frontière soudanaise fermée", "Sudan border closed"), "p": ("Après des attaques venues du Soudan, dont une frappe de drone qui tue 17 personnes à Tiné.", "After attacks from Sudan, including a drone strike that kills 17 people in Tiné.")},
        ],
        "src": [W("2026_in_Chad")],
    },
    "regime": {
        "intro": ("Un régime présidentiel issu d'une transition militaire.", "A presidential system born of a military transition."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu au suffrage direct ; il nomme le Premier ministre et dirige les armées.", "Directly elected; they appoint the prime minister and command the armed forces.")},
            {"k": ("Le Premier ministre", "The prime minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Nommé par le président.", "Appointed by the president.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("L'Assemblée nationale élue en décembre 2024 et un Sénat créé par la Constitution de 2023.", "The National Assembly elected in December 2024 and a Senate created by the 2023 constitution.")},
        ],
        "callout": ("Plusieurs observateurs et organisations de défense des droits humains ont qualifié la prise de pouvoir de 2021 de coup d'État, la Constitution prévoyant alors un intérim du président de l'Assemblée.", "Several observers and human rights groups called the 2021 takeover a coup, as the constitution then provided for an interim by the Speaker of the Assembly."),
        "src": [W("Mahamat_D%C3%A9by"), W("Chad")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Mahamat Déby", "photo": "Mahamat Déby",
             "text": ("Général, fils d'Idriss Déby, élevé au rang de maréchal en décembre 2024.", "A general and Idriss Déby's son, raised to the rank of marshal in December 2024."),
             "facts": [(("Au pouvoir depuis", "In power since"), ("20 avril 2021", "20 April 2021")), (("Investi le", "Sworn in on"), ("23 mai 2024", "23 May 2024"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Allamaye Halina", "photo": "Allamaye Halina",
             "text": ("Nommé au lendemain de la démission de Succès Masra.", "Appointed the day after Succès Masra resigned."),
             "facts": [(("En fonction depuis", "In office since"), ("23 mai 2024", "23 May 2024"))]},
        ],
        "src": [W("Mahamat_D%C3%A9by")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 29 décembre 2024", "Elected on 29 December 2024"), "rows": 4,
         "groups": [["MPS", ("Mouvement patriotique du salut", "Patriotic Salvation Movement"), 124, "#1f5fa8"], ["RNDT", ("Rassemblement national des démocrates tchadiens", "National Rally of Chadian Democrats"), 11, "#e07020"],
                    ["RDP", ("Rassemblement pour la démocratie et le progrès", "Rally for Democracy and Progress"), 8, "#2e8b57"], ["UNDR", ("Union nationale pour la démocratie et le renouveau", "National Union for Democracy and Renewal"), 7, "#c8102e"],
                    ["AUT", ("Autres partis et indépendants", "Other parties and independents"), 38, GRAY]],
         "note": ("Élections boycottées par une partie de l'opposition, dont Les Transformateurs ; participation de 52 %.", "Elections boycotted by part of the opposition, including Les Transformateurs; 52% turnout."),
         "src": [W("2024_Chadian_parliamentary_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("Mouvement patriotique du salut", "Patriotic Salvation Movement"), "MPS", ("Nationalisme", "Nationalism"), ("Fondé par Idriss Déby, au pouvoir depuis 1990.", "Founded by Idriss Déby, in power since 1990.")),
            (("Les Transformateurs", "Les Transformateurs"), "LT", ("Centre gauche", "Centre-left"), ("Parti de Succès Masra, principal opposant.", "Succès Masra's party, the main opposition.")),
        ],
        "src": [W("2024_Chadian_presidential_election")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Présidentielle, 6 mai 2024", "Presidential election, 6 May 2024"), "h": ("Mahamat Déby élu", "Mahamat Déby elected"),
             "p": ("61 % pour Mahamat Déby, 18,5 % pour Succès Masra, 16,9 % pour Albert Pahimi Padacké, selon l'agence électorale ; Succès Masra a revendiqué la victoire.", "61% for Mahamat Déby, 18.5% for Succès Masra, 16.9% for Albert Pahimi Padacké, according to the electoral agency; Succès Masra claimed victory."),
             "bars": [("Déby", 61.0), ("Masra", 18.54), ("Pahimi", 16.93)], "aria": ("Voix en 2024 (%)", "Votes in 2024 (%)"), "src": [W("2024_Chadian_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La guerre au Soudan", "The war in Sudan"), ("Frappes de drones et incursions armées à la frontière ; le Tchad accueille parmi les plus grands camps de réfugiés soudanais.", "Drone strikes and armed incursions on the border; Chad hosts some of the largest Sudanese refugee camps.")),
            (("Le lac Tchad", "Lake Chad"), ("Boko Haram et l'État islamique y attaquent régulièrement l'armée.", "Boko Haram and the Islamic State regularly attack the army there.")),
            (("Les alliances", "Alliances"), ("Après le départ de l'armée française, rapprochement avec d'autres partenaires ; envoi de 1 500 soldats en Haïti annoncé en avril 2026.", "After the French army left, closer ties with other partners; 1,500 troops announced for Haiti in April 2026.")),
            (("Le pluralisme", "Pluralism"), ("Condamnations d'opposants et boycott des élections de 2024 par une partie de l'opposition.", "Opponents sentenced and the 2024 elections boycotted by part of the opposition.")),
        ],
        "src": [W("2026_in_Chad"), W("Chad")],
    },
    "history": [
        ("1960", ("Indépendance vis-à-vis de la France.", "Independence from France.")),
        ("1979", ("Guerre civile.", "Civil war.")),
        ("1982", ("Hissène Habré prend le pouvoir.", "Hissène Habré takes power.")),
        ("1990", ("Idriss Déby renverse Habré.", "Idriss Déby overthrows Habré.")),
        ("2003", ("Début de l'exploitation pétrolière.", "Oil production begins.")),
        ("2021", ("Mort d'Idriss Déby ; son fils prend le pouvoir.", "Idriss Déby dies; his son takes power.")),
        ("2024", ("Élection de Mahamat Déby.", "Mahamat Déby elected.")),
    ],
    "sources": [
        (("Wikipédia : Tchad", "Wikipedia: Chad"), "https://en.wikipedia.org/wiki/Chad"),
        (("Wikipédia : présidentielle de 2024", "Wikipedia: 2024 presidential election"), "https://en.wikipedia.org/wiki/2024_Chadian_presidential_election"),
        (("Wikipédia : le Tchad en 2026", "Wikipedia: 2026 in Chad"), "https://en.wikipedia.org/wiki/2026_in_Chad"),
    ],
}

# --------------------------------------------------------------------------------------------
SO = {
    "name": ("Somalie", "Somalia"),
    "date": D24,
    "region": EAF,
    "desc": ("La vie politique somalienne en clair : le président contesté Hassan Sheikh Mohamud, la crise constitutionnelle, les États fédérés, le Somaliland, les shebab et les enjeux. Archè, une création Stoicism.",
             "Somali politics explained: disputed President Hassan Sheikh Mohamud, the constitutional crisis, the federal member states, Somaliland, al-Shabaab and the issues. Archè, a Stoicism creation."),
    "flag": ["#4189dd", "#ffffff", "#4189dd"],
    "lead": ("République fédérale fragile, la Somalie se reconstruit depuis l'effondrement de l'État en 1991, face à l'insurrection des shebab. Le président est élu par le Parlement, lui-même désigné selon un système de répartition entre clans. Une réforme de 2024 a prévu le suffrage universel, mais les élections ont été repoussées et l'opposition considère que le mandat d'Hassan Sheikh Mohamud a expiré le 15 mai 2026. Le 5 novembre 2026, la Cour suprême lui a donné raison et a demandé d'annoncer des élections sous 90 jours. Le Puntland et d'autres États fédérés ont rompu avec Mogadiscio ; le Somaliland se proclame indépendant depuis 1991.",
             "A fragile federal republic, Somalia has been rebuilding since the state collapsed in 1991, while fighting the al-Shabaab insurgency. The president is elected by parliament, itself chosen under a clan power-sharing system. A 2024 reform provided for universal suffrage, but elections were postponed and the opposition considers that Hassan Sheikh Mohamud's term expired on 15 May 2026. On 5 November 2026, the Supreme Court agreed and ordered new elections to be announced within 90 days. Puntland and other member states have broken with Mogadishu; Somaliland has claimed independence since 1991."),
    "facts": [
        (("Régime", "System"), ("République fédérale parlementaire", "Federal parliamentary republic"), ("Constitution provisoire de 2012", "2012 provisional constitution")),
        (("Président", "President"), ("Hassan Sheikh Mohamud (contesté)", "Hassan Sheikh Mohamud (disputed)"), ("Élu en mai 2022 ; mandat expiré le 15 mai 2026 selon l'opposition et la Cour suprême", "Elected in May 2022; term expired on 15 May 2026 according to the opposition and the Supreme Court")),
        (("Premier ministre", "Prime Minister"), ("Hamza Abdi Barre", "Hamza Abdi Barre"), ("Depuis juin 2022", "Since June 2022")),
        (("Parlement", "Parliament"), ("Chambre du peuple et Sénat", "House of the People and Senate"), ("Désignés selon les clans et les États fédérés", "Chosen by clan and member state")),
        (("Prochaines élections", "Next elections"), ("À annoncer", "To be announced"), ("Sous 90 jours après l'arrêt du 5 novembre 2026", "Within 90 days of the 5 November 2026 ruling")),
        (("Capitale", "Capital"), ("Mogadiscio", "Mogadishu"), ("20,3 millions d'habitants (estimation 2026)", "20.3 million people (2026 estimate)")),
        (("Dans le monde", "In the world"), ("ONU, Union africaine, Ligue arabe, Communauté d'Afrique de l'Est", "UN, African Union, Arab League, East African Community"), ("Mission de l'UA : AUSSOM", "AU mission: AUSSOM")),
    ],
    "sections": secs("lexique", "parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("Début 2027", "Early 2027"), "h": ("Annonce d'élections", "Elections to be announced"), "p": ("La Cour suprême a demandé le 5 novembre 2026 que de nouvelles élections soient annoncées sous 90 jours.", "On 5 November 2026 the Supreme Court ordered new elections to be announced within 90 days.")},
        ],
        "next_src": [W("Constitutional_crisis_in_Somalia")],
        "news": [
            {"d": ("19 novembre 2026", "19 November 2026"), "h": ("L'ambassadeur émirien expulsé", "UAE ambassador expelled"), "p": ("Mogadiscio accuse les Émirats de soutenir des forces hors de son contrôle.", "Mogadishu accuses the UAE of backing forces outside its control.")},
            {"d": ("5 novembre 2026", "5 November 2026"), "h": ("Arrêt de la Cour suprême", "Supreme Court ruling"), "p": ("Le mandat présidentiel a expiré le 15 mai ; les prolongations sont invalidées.", "The presidential term expired on 15 May; the extensions are invalidated.")},
            {"d": ("5 août 2026", "5 August 2026"), "h": ("Combats à Galkayo", "Fighting in Galkayo"), "p": ("Les forces du Puntland s'emparent d'un camp militaire tenu par le gouvernement fédéral.", "Puntland forces seize a federal government military camp.")},
            {"d": ("15 mai 2026", "15 May 2026"), "h": ("Fin du mandat contestée", "Disputed end of term"), "p": ("Les négociations entre le gouvernement et l'opposition, sous médiation américaine et britannique, échouent.", "Talks between the government and the opposition, mediated by the US and the UK, collapse.")},
            {"d": ("Décembre 2025 - janvier 2026", "December 2025 - January 2026"), "h": ("Israël reconnaît le Somaliland", "Israel recognises Somaliland"), "p": ("Le ministre israélien des Affaires étrangères s'y rend en janvier ; Mogadiscio dénonce une atteinte à sa souveraineté.", "The Israeli foreign minister visits in January; Mogadishu denounces a breach of its sovereignty.")},
        ],
        "src": [W("2026_in_Somalia"), W("Constitutional_crisis_in_Somalia")],
    },
    "regime": {
        "intro": ("Un État fédéral en reconstruction.", "A federal state being rebuilt."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Élu par le Parlement", "Elected by parliament"), "p": ("Pour quatre ans. La réforme de 2024 lui permet de nommer le Premier ministre sans vote du Parlement.", "For four years. The 2024 reform allows them to appoint the prime minister without a parliamentary vote.")},
            {"k": ("Le Parlement fédéral", "The Federal Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("La Chambre du peuple, dont les membres sont choisis selon la formule « 4,5 » de partage entre clans, et le Sénat, qui représente les États fédérés.", "The House of the People, whose members are chosen under the \"4.5\" clan-sharing formula, and the Senate, which represents the member states.")},
            {"k": ("Les États fédérés", "The member states"), "h": ("Puntland, Jubaland, Galmudug…", "Puntland, Jubaland, Galmudug…"), "p": ("Plusieurs ont suspendu leurs relations avec le gouvernement fédéral depuis 2024.", "Several have suspended relations with the federal government since 2024.")},
        ],
        "callout": ("Le Somaliland, ancien protectorat britannique, fonctionne comme un État indépendant depuis 1991 ; Israël est le premier État membre de l'ONU à l'avoir reconnu, fin 2025.", "Somaliland, a former British protectorate, has functioned as an independent state since 1991; Israel became the first UN member state to recognise it, in late 2025."),
        "src": [W("Politics_of_Somalia"), W("Constitutional_crisis_in_Somalia")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président (contesté)", "President (disputed)"), "name": "Hassan Sheikh Mohamud", "photo": "Hassan Sheikh Mohamud",
             "text": ("Déjà président de 2012 à 2017, réélu par le Parlement en 2022.", "Already president from 2012 to 2017, re-elected by parliament in 2022."),
             "facts": [(("En fonction depuis", "In office since"), ("15 mai 2022", "15 May 2022"))]},
            {"role": ("Premier ministre", "Prime Minister"), "name": "Hamza Abdi Barre", "photo": "Hamza Abdi Barre",
             "text": ("Nommé par le président après son élection de 2022.", "Appointed by the president after his 2022 election."),
             "facts": [(("En fonction depuis", "In office since"), ("Juin 2022", "June 2022"))]},
        ],
        "src": [W("Somalia"), W("Hassan_Sheikh_Mohamud")],
    },
    "elections": {
        "intro": ("Des scrutins indirects.", "Indirect votes."),
        "list": [
            {"k": ("Présidentielle, 15 mai 2022", "Presidential election, 15 May 2022"), "h": ("Élu par les parlementaires", "Elected by MPs"),
             "p": ("Hassan Sheikh Mohamud bat le président sortant Mohamed Abdullahi « Farmajo » au troisième tour.", "Hassan Sheikh Mohamud defeats incumbent Mohamed Abdullahi \"Farmaajo\" in the third round."),
             "src": [W("Hassan_Sheikh_Mohamud")]},
            {"k": ("Nouvelle Constitution, 4 mars 2026", "New constitution, 4 March 2026"), "h": ("Vers le suffrage direct", "Towards direct elections"), "p": ("Le Parlement fédéral vote un projet prévoyant l'élection directe des députés ; l'opposition et plusieurs États fédérés le rejettent.", "The Federal Parliament votes a draft providing for direct election of MPs; the opposition and several member states reject it."),
             "src": [W("2026_in_Somalia")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La légitimité du pouvoir", "Legitimacy"), ("Depuis mai 2026, le mandat du président et du Parlement est contesté.", "Since May 2026, the mandate of the president and parliament has been disputed.")),
            (("Les shebab", "Al-Shabaab"), ("Le mouvement jihadiste contrôle encore des zones rurales et commet des attentats à Mogadiscio.", "The jihadist movement still controls rural areas and carries out attacks in Mogadishu.")),
            (("Le Somaliland", "Somaliland"), ("Sa reconnaissance par Israël relance la question de l'unité du pays.", "Its recognition by Israel revives the question of national unity.")),
            (("La piraterie", "Piracy"), ("Plusieurs navires détournés au large du Puntland en 2026.", "Several ships hijacked off Puntland in 2026.")),
            (("L'aide", "Aid"), ("Les États-Unis ont suspendu leur aide au gouvernement fédéral en janvier 2026, après des accusations de détournement.", "The United States suspended aid to the federal government in January 2026, after allegations of theft.")),
        ],
        "src": [W("2026_in_Somalia"), W("Somalia")],
    },
    "history": [
        ("1960", ("Indépendance et union des Somalies britannique et italienne.", "Independence and union of British and Italian Somaliland.")),
        ("1969", ("Coup d'État de Siad Barre.", "Siad Barre's coup.")),
        ("1991", ("Chute de Siad Barre, effondrement de l'État ; le Somaliland se proclame indépendant.", "Siad Barre falls and the state collapses; Somaliland declares independence.")),
        ("2006", ("Les tribunaux islamiques prennent Mogadiscio ; naissance des shebab.", "The Islamic Courts take Mogadishu; al-Shabaab emerges.")),
        ("2012", ("Constitution provisoire et gouvernement fédéral.", "Provisional constitution and federal government.")),
        ("2024", ("Réforme constitutionnelle contestée.", "Disputed constitutional reform.")),
        ("2026", ("Crise sur la fin du mandat présidentiel.", "Crisis over the end of the presidential term.")),
    ],
    "sources": [
        (("Wikipédia : Somalie", "Wikipedia: Somalia"), "https://en.wikipedia.org/wiki/Somalia"),
        (("Wikipédia : crise constitutionnelle", "Wikipedia: constitutional crisis"), "https://en.wikipedia.org/wiki/Constitutional_crisis_in_Somalia"),
        (("Wikipédia : la Somalie en 2026", "Wikipedia: 2026 in Somalia"), "https://en.wikipedia.org/wiki/2026_in_Somalia"),
    ],
}

# --------------------------------------------------------------------------------------------
SS = {
    "name": ("Soudan du Sud", "South Sudan"),
    "date": D24,
    "region": EAF,
    "desc": ("La vie politique sud-soudanaise en clair : le président Salva Kiir, le procès de Riek Machar, l'accord de paix de 2018, les premières élections repoussées au 11 février 2027 et les enjeux. Archè, une création Stoicism.",
             "South Sudanese politics explained: President Salva Kiir, the trial of Riek Machar, the 2018 peace deal, the first elections postponed to 11 February 2027 and the issues. Archè, a Stoicism creation."),
    "flag": ["#078930", "#da121a", "#0f47af"],
    "lead": ("Plus jeune État du monde, indépendant du Soudan depuis le 9 juillet 2011, le Soudan du Sud n'a jamais organisé d'élections nationales. Salva Kiir le dirige depuis l'indépendance. La guerre civile de 2013 à 2018 l'a opposé à son vice-président Riek Machar ; l'accord de paix de 2018 les a réunis dans un gouvernement de transition. En 2025, Riek Machar a été arrêté puis inculpé de trahison et de meurtre ; le poste de premier vice-président est vacant. Les élections, reportées à plusieurs reprises, sont fixées au 11 février 2027.",
             "The world's youngest state, independent from Sudan since 9 July 2011, South Sudan has never held national elections. Salva Kiir has led it since independence. The 2013-2018 civil war pitted him against his vice-president Riek Machar; the 2018 peace deal brought them together in a transitional government. In 2025, Riek Machar was arrested and charged with treason and murder; the post of first vice-president is vacant. The elections, postponed several times, are set for 11 February 2027."),
    "facts": [
        (("Régime", "System"), ("République présidentielle de transition", "Transitional presidential republic"), ("Constitution provisoire de 2011", "2011 transitional constitution")),
        (("Président", "President"), ("Salva Kiir (SPLM)", "Salva Kiir (SPLM)"), ("Depuis le 9 juillet 2011", "Since 9 July 2011")),
        (("Premier vice-président", "First Vice-President"), ("Vacant", "Vacant"), ("Riek Machar, détenu depuis 2025, a été écarté", "Riek Machar, detained since 2025, has been removed")),
        (("Parlement", "Parliament"), ("Assemblée législative nationale de transition (550)", "Transitional National Legislative Assembly (550)"), ("Membres nommés selon l'accord de paix", "Members appointed under the peace deal")),
        (("Prochaines élections", "Next elections"), ("Générales, les premières", "General, the first ever"), ("11 février 2027", "11 February 2027")),
        (("Capitale", "Capital"), ("Djouba", "Juba"), ("12,7 millions d'habitants (estimation 2024)", "12.7 million people (2024 estimate)")),
        (("Dans le monde", "In the world"), ("ONU, Union africaine, Communauté d'Afrique de l'Est", "UN, African Union, East African Community"), ("Mission de l'ONU : MINUSS", "UN mission: UNMISS")),
    ],
    "sections": secs("lexique", "parlement"),
    "agenda": {
        "next": [
            {"d": ("11 février 2027", "11 February 2027"), "h": ("Premières élections générales", "First general election"), "p": ("Présidentielle et législatives, repoussées le 14 novembre 2026 depuis le 22 décembre. C'est le septième report depuis 2015.", "Presidential and parliamentary elections, postponed on 14 November 2026 from 22 December. It is the seventh postponement since 2015.")},
        ],
        "next_src": [W("2026_South_Sudanese_general_election"), W("2026_in_South_Sudan")],
        "news": [
            {"d": ("14 novembre 2026", "14 November 2026"), "h": ("Élections reportées", "Elections postponed"), "p": ("La commission électorale fixe le scrutin au 11 février 2027.", "The electoral commission sets the vote for 11 February 2027.")},
            {"d": ("19 octobre 2026", "19 October 2026"), "h": ("Frappe sur Abyei", "Strike on Abyei"), "p": ("Au moins 153 morts dans une frappe de drone soudanaise sur un marché de la région disputée d'Abyei.", "At least 153 killed in a Sudanese drone strike on a market in the disputed Abyei region.")},
            {"d": ("21 septembre 2026", "21 September 2026"), "h": ("Gouvernement dissous", "Government dissolved"), "p": ("Salva Kiir dissout le gouvernement de transition avant les élections.", "Salva Kiir dissolves the transitional government ahead of the elections.")},
            {"d": ("Mars-avril 2026", "March-April 2026"), "h": ("Combats dans le Jonglei", "Fighting in Jonglei"), "p": ("L'armée et la rébellion SPLM-IO se disputent la ville d'Akobo ; un massacre fait au moins 169 morts à Abiemnom le 1er mars.", "The army and the SPLM-IO rebels fight over the town of Akobo; a massacre kills at least 169 people in Abiemnom on 1 March.")},
            {"d": ("30 avril 2026", "30 April 2026"), "h": ("MINUSS réduite", "UNMISS reduced"), "p": ("Le Conseil de sécurité ramène la mission de l'ONU de 17 000 à 12 000 personnes.", "The Security Council cuts the UN mission from 17,000 to 12,000 personnel.")},
        ],
        "src": [W("2026_in_South_Sudan")],
    },
    "regime": {
        "intro": ("Un régime de transition depuis l'accord de paix de 2018.", "A transitional system since the 2018 peace deal."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Salva Kiir, en fonction depuis l'indépendance sans avoir été élu par un scrutin national.", "Salva Kiir, in office since independence without having been elected in a national vote.")},
            {"k": ("Les vice-présidents", "The vice-presidents"), "h": ("Un partage du pouvoir", "Power-sharing"), "p": ("L'accord de 2018 prévoit un premier vice-président issu de l'opposition armée et quatre autres vice-présidents.", "The 2018 deal provides for a first vice-president from the armed opposition and four other vice-presidents.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Nommé", "Appointed"), "p": ("550 membres répartis entre les signataires de l'accord, et un Conseil des États.", "550 members shared among the signatories of the deal, and a Council of States.")},
        ],
        "callout": ("La guerre civile de 2013 à 2018 aurait fait près de 400 000 morts, selon une étude de 2018.", "The 2013-2018 civil war killed nearly 400,000 people, according to a 2018 study."),
        "src": [W("Politics_of_South_Sudan"), W("South_Sudan")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Salva Kiir", "photo": "Salva Kiir",
             "text": ("Ancien chef militaire de la rébellion SPLA, successeur de John Garang en 2005.", "A former SPLA rebel commander, John Garang's successor in 2005."),
             "facts": [(("En fonction depuis", "In office since"), ("9 juillet 2011", "9 July 2011"))]},
            {"role": ("Ancien premier vice-président, détenu", "Former first vice-president, detained"), "name": "Riek Machar", "photo": "Riek Machar",
             "text": ("Chef du SPLM-IO, en résidence surveillée depuis mars 2025, inculpé en septembre 2025 de trahison, meurtre et crimes contre l'humanité.", "Leader of the SPLM-IO, under house arrest since March 2025, charged in September 2025 with treason, murder and crimes against humanity."),
             "facts": [(("Vice-président", "Vice-president"), ("2020 - 2026", "2020 - 2026"))]},
        ],
        "src": [W("South_Sudan"), W("Riek_Machar")],
    },
    "parties": {
        "intro": ("Les principaux mouvements.", "The main movements."),
        "list": [
            (("Mouvement populaire de libération du Soudan", "Sudan People's Liberation Movement"), "SPLM", ("Nationalisme", "Nationalism"), ("Le parti de Salva Kiir, issu de la rébellion contre Khartoum.", "Salva Kiir's party, born of the rebellion against Khartoum.")),
            (("SPLM en opposition", "SPLM-in-Opposition"), "SPLM-IO", ("Nationalisme", "Nationalism"), ("Le mouvement de Riek Machar, à la fois parti et rébellion armée.", "Riek Machar's movement, both a party and an armed rebellion.")),
        ],
        "src": [W("2026_South_Sudanese_general_election")],
    },
    "elections": {
        "intro": ("Aucune élection nationale depuis l'indépendance.", "No national election since independence."),
        "list": [
            {"k": ("Référendum d'indépendance, janvier 2011", "Independence referendum, January 2011"), "h": ("98,8 % pour l'indépendance", "98.8% for independence"),
             "p": ("Prévu par l'accord de paix de 2005 avec Khartoum.", "Provided for by the 2005 peace agreement with Khartoum."), "src": [W("2011_South_Sudanese_independence_referendum")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les élections", "The elections"), ("Leur tenue en février 2027 dépend de la sécurité, du recensement et du financement.", "Holding them in February 2027 depends on security, the census and funding.")),
            (("Le procès de Machar", "Machar's trial"), ("Son parti dénonce un procès politique ; des combats ont repris avec le SPLM-IO.", "His party calls it a political trial; fighting has resumed with the SPLM-IO.")),
            (("La guerre au Soudan", "The war in Sudan"), ("Elle perturbe l'exportation du pétrole, qui passe par le Soudan, et déborde à Abyei.", "It disrupts oil exports, which pass through Sudan, and spills into Abyei.")),
            (("La crise humanitaire", "Humanitarian crisis"), ("Une large part de la population dépend de l'aide alimentaire.", "A large share of the population relies on food aid.")),
        ],
        "src": [W("2026_in_South_Sudan"), W("South_Sudan")],
    },
    "history": [
        ("1983", ("Deuxième guerre civile soudanaise ; John Garang fonde le SPLM.", "Second Sudanese civil war; John Garang founds the SPLM.")),
        ("2005", ("Accord de paix global avec Khartoum.", "Comprehensive Peace Agreement with Khartoum.")),
        ("2011", ("Référendum et indépendance.", "Referendum and independence.")),
        ("2013", ("Début de la guerre civile entre Kiir et Machar.", "Civil war between Kiir and Machar begins.")),
        ("2018", ("Accord de paix revitalisé.", "Revitalised peace agreement.")),
        ("2020", ("Gouvernement d'union avec Machar.", "Unity government with Machar.")),
        ("2025", ("Arrestation de Riek Machar.", "Riek Machar arrested.")),
    ],
    "sources": [
        (("Wikipédia : Soudan du Sud", "Wikipedia: South Sudan"), "https://en.wikipedia.org/wiki/South_Sudan"),
        (("Wikipédia : élections générales", "Wikipedia: general election"), "https://en.wikipedia.org/wiki/2026_South_Sudanese_general_election"),
        (("Wikipédia : le Soudan du Sud en 2026", "Wikipedia: 2026 in South Sudan"), "https://en.wikipedia.org/wiki/2026_in_South_Sudan"),
    ],
}

# --------------------------------------------------------------------------------------------
BJ = {
    "name": ("Bénin", "Benin"),
    "date": D24,
    "region": WAF,
    "desc": ("La vie politique béninoise en clair : le président Romuald Wadagni, élu en avril 2026, Patrice Talon à la tête du nouveau Sénat, la tentative de coup d'État de décembre 2025, les attaques jihadistes au nord et les enjeux. Archè, une création Stoicism.",
             "Benin's politics explained: President Romuald Wadagni, elected in April 2026, Patrice Talon at the head of the new Senate, the December 2025 coup attempt, jihadist attacks in the north and the issues. Archè, a Stoicism creation."),
    "flag": ["#008751", "#fcd116", "#e8112d"],
    "lead": ("Le Bénin a été dans les années 1990 un modèle de transition démocratique en Afrique de l'Ouest. Sous Patrice Talon, président de 2016 à 2026, les règles électorales ont été durcies et l'opposition a été largement écartée. Son ministre des Finances, Romuald Wadagni, a été élu président le 12 avril 2026 avec 94 % des voix, sans candidat d'opposition crédible selon les observateurs. Une réforme de novembre 2025 a créé un Sénat, que préside Patrice Talon depuis août 2026. Le 7 décembre 2025, une tentative de coup d'État a échoué.",
             "In the 1990s Benin was a model of democratic transition in West Africa. Under Patrice Talon, president from 2016 to 2026, electoral rules were tightened and the opposition largely sidelined. His finance minister, Romuald Wadagni, was elected president on 12 April 2026 with 94% of the vote, with no credible opposition candidate according to observers. A November 2025 reform created a Senate, chaired by Patrice Talon since August 2026. On 7 December 2025, a coup attempt failed."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 1990, révisée en 2019 et 2025", "1990 constitution, amended in 2019 and 2025")),
        (("Président", "President"), ("Romuald Wadagni", "Romuald Wadagni"), ("Depuis le 24 mai 2026", "Since 24 May 2026")),
        (("Vice-présidente", "Vice-President"), ("Mariam Chabi Talata", "Mariam Chabi Talata"), ("Depuis 2021", "Since 2021")),
        (("Président du Sénat", "President of the Senate"), ("Patrice Talon", "Patrice Talon"), ("Depuis le 6 août 2026 ; président de 2016 à 2026", "Since 6 August 2026; president from 2016 to 2026")),
        (("Parlement", "Parliament"), ("Assemblée nationale (109) et Sénat", "National Assembly (109) and Senate"), ("Tous les députés issus de la majorité présidentielle", "All MPs from the presidential majority")),
        (("Capitale", "Capital"), ("Porto-Novo", "Porto-Novo"), ("Siège du gouvernement : Cotonou", "Seat of government: Cotonou")),
        (("Population", "Population"), ("15,2 millions (estimation 2026)", "15.2 million (2026 estimate)"), ("Langue officielle : français", "Official language: French")),
    ],
    "sections": secs("lexique"),
    "agenda": {
        "next": [],
        "news": [
            {"d": ("6 août 2026", "6 August 2026"), "h": ("Talon préside le Sénat", "Talon chairs the Senate"), "p": ("L'ancien président est élu à la tête du Sénat, installé le 30 juillet, par 24 voix sur 25.", "The former president is elected head of the Senate, sworn in on 30 July, by 24 votes out of 25.")},
            {"d": ("24 mai 2026", "24 May 2026"), "h": ("Investiture de Romuald Wadagni", "Romuald Wadagni sworn in"), "p": ("Neuvième président du Bénin.", "Benin's ninth president.")},
            {"d": ("12 avril 2026", "12 April 2026"), "h": ("Présidentielle", "Presidential election"), "p": ("94,3 % pour Romuald Wadagni ; Les Démocrates, principal parti d'opposition, n'ont pas présenté de candidat.", "94.3% for Romuald Wadagni; The Democrats, the main opposition party, fielded no candidate.")},
            {"d": ("11 janvier 2026", "11 January 2026"), "h": ("Législatives", "Parliamentary election"), "p": ("Les deux partis de la majorité, l'UPR et le Bloc républicain, remportent les 109 sièges.", "The two majority parties, the UPR and the Republican Bloc, win all 109 seats.")},
            {"d": ("7 décembre 2025", "7 December 2025"), "h": ("Coup d'État déjoué", "Coup attempt foiled"), "p": ("Des militaires menés par Pascal Tigri annoncent avoir renversé le président ; le gouvernement reprend le contrôle le jour même.", "Soldiers led by Pascal Tigri announce they have overthrown the president; the government regains control the same day.")},
        ],
        "src": [W("2026_in_Benin"), W("Benin")],
    },
    "regime": {
        "intro": ("Un régime présidentiel, avec un Parlement à deux chambres depuis 2026.", "A presidential system, with a two-chamber parliament since 2026."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu au suffrage direct, deux mandats au plus. Il n'y a pas de Premier ministre.", "Directly elected, two terms at most. There is no prime minister.")},
            {"k": ("Le parrainage", "Endorsements"), "h": ("Un filtre pour les candidats", "A filter for candidates"), "p": ("Un candidat à la présidentielle doit obtenir le parrainage de 15 % des députés et des maires, ce qui a écarté l'opposition en 2026.", "A presidential candidate needs endorsements from 15% of MPs and mayors, which kept the opposition out in 2026.")},
            {"k": ("L'Assemblée nationale", "The National Assembly"), "h": ("109 députés", "109 MPs"), "p": ("Élus à la proportionnelle.", "Elected by proportional representation.")},
            {"k": ("Le Sénat", "The Senate"), "h": ("Créé en 2025", "Created in 2025"), "p": ("Instauré par la révision du 18 novembre 2025, adoptée par 90 voix contre 19 ; installé le 30 juillet 2026.", "Set up by the 18 November 2025 amendment, passed by 90 votes to 19; sworn in on 30 July 2026.")},
        ],
        "callout": ("La Conférence nationale de 1990 a mis fin au régime marxiste de Mathieu Kérékou et ouvert la voie aux premières alternances démocratiques de la région.", "The 1990 National Conference ended Mathieu Kérékou's Marxist regime and paved the way for the region's first democratic transfers of power."),
        "src": [W("Politics_of_Benin"), W("Benin")],
    },
    "gov": {
        "intro": facts_gov(D24),
        "people": [
            {"role": ("Président de la République", "President"), "name": "Romuald Wadagni", "photo": "Romuald Wadagni",
             "text": ("Passé par le cabinet Deloitte, ministre de l'Économie et des Finances de 2016 à 2026.", "Formerly at Deloitte, minister of economy and finance from 2016 to 2026."),
             "facts": [(("En fonction depuis", "In office since"), ("24 mai 2026", "24 May 2026"))]},
            {"role": ("Président du Sénat", "President of the Senate"), "name": "Patrice Talon", "photo": "Patrice Talon",
             "text": ("Homme d'affaires du coton, président de la République de 2016 à 2026.", "A cotton businessman, president of the republic from 2016 to 2026."),
             "facts": [(("En fonction depuis", "In office since"), ("6 août 2026", "6 August 2026"))]},
        ],
        "src": [W("Romuald_Wadagni"), W("Benin")],
    },
    "parl": {"chambers": [
        {"name": ("Assemblée nationale", "National Assembly"), "meta": ("Élue le 11 janvier 2026", "Elected on 11 January 2026"), "rows": 3,
         "groups": [["UPR", ("Union progressiste le Renouveau", "Progressive Union Renewal"), 60, "#f39200"], ["BR", ("Bloc républicain", "Republican Bloc"), 49, "#1d70b7"]],
         "note": ("Les Démocrates (16 % des voix) n'ont obtenu aucun siège, faute d'atteindre les seuils requis.", "The Democrats (16% of the vote) won no seats, as they failed to meet the required thresholds."),
         "src": [W("2026_Beninese_parliamentary_election")]},
    ]},
    "parties": {
        "intro": ("Les principaux partis.", "The main parties."),
        "list": [
            (("Union progressiste le Renouveau", "Progressive Union Renewal"), "UPR", ("Centre droit", "Centre-right"), ("Parti de la majorité présidentielle.", "A presidential majority party.")),
            (("Bloc républicain", "Republican Bloc"), "BR", ("Centre droit", "Centre-right"), ("Second parti de la majorité.", "The second majority party.")),
            (("Les Démocrates", "The Democrats"), "LD", ("Centre gauche", "Centre-left"), ("Parti de l'ancien président Thomas Boni Yayi, principal parti d'opposition.", "Former president Thomas Boni Yayi's party, the main opposition.")),
        ],
        "src": [W("2026_Beninese_parliamentary_election")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux.", "The latest national votes."),
        "list": [
            {"k": ("Présidentielle, 12 avril 2026", "Presidential election, 12 April 2026"), "h": ("Wadagni élu avec 94 %", "Wadagni elected with 94%"),
             "p": ("94,27 % pour Romuald Wadagni, 5,73 % pour le candidat des Forces cauris pour un Bénin émergent ; participation de 63,6 %. Les observateurs internationaux ont jugé le scrutin ni libre ni équitable.", "94.27% for Romuald Wadagni, 5.73% for the Cowry Forces for an Emerging Benin candidate; 63.6% turnout. International observers judged the vote neither free nor fair."),
             "src": [W("2026_Beninese_presidential_election")]},
            {"k": ("Législatives, 11 janvier 2026", "Parliamentary election, 11 January 2026"), "h": ("109 sièges pour la majorité", "All 109 seats for the majority"),
             "p": ("Participation de 36,7 %.", "36.7% turnout."), "bars": [("UPR", 60), ("BR", 49)], "aria": ("Sièges en 2026", "Seats in 2026"), "src": [W("2026_Beninese_parliamentary_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le nord du pays", "The north"), ("Les groupes jihadistes venus du Sahel, dont le JNIM, attaquent l'armée ; 15 soldats tués en mars 2026.", "Jihadist groups from the Sahel, including JNIM, attack the army; 15 soldiers killed in March 2026.")),
            (("Le pluralisme", "Pluralism"), ("Les règles de parrainage et de seuils excluent l'opposition des institutions.", "Endorsement rules and thresholds keep the opposition out of institutions.")),
            (("Les relations avec le Niger", "Relations with Niger"), ("Frontière et oléoduc au cœur d'une crise depuis le coup d'État de 2023 à Niamey.", "Border and pipeline at the heart of a crisis since the 2023 coup in Niamey.")),
            (("La croissance", "Growth"), ("Une des économies les plus dynamiques de la région, autour du port de Cotonou et du coton.", "One of the region's most dynamic economies, built on the port of Cotonou and cotton.")),
        ],
        "src": [W("2026_in_Benin"), W("Benin")],
    },
    "history": [
        ("1960", ("Indépendance du Dahomey.", "Dahomey becomes independent.")),
        ("1972", ("Mathieu Kérékou prend le pouvoir.", "Mathieu Kérékou takes power.")),
        ("1975", ("Le pays devient la République populaire du Bénin.", "The country becomes the People's Republic of Benin.")),
        ("1990", ("Conférence nationale et nouvelle Constitution.", "National Conference and new constitution.")),
        ("2016", ("Élection de Patrice Talon.", "Patrice Talon elected.")),
        ("2025", ("Création du Sénat ; coup d'État déjoué.", "Senate created; coup attempt foiled.")),
        ("2026", ("Romuald Wadagni président.", "Romuald Wadagni becomes president.")),
    ],
    "sources": [
        (("Wikipédia : Bénin", "Wikipedia: Benin"), "https://en.wikipedia.org/wiki/Benin"),
        (("Wikipédia : présidentielle de 2026", "Wikipedia: 2026 presidential election"), "https://en.wikipedia.org/wiki/2026_Beninese_presidential_election"),
        (("Wikipédia : législatives de 2026", "Wikipedia: 2026 parliamentary election"), "https://en.wikipedia.org/wiki/2026_Beninese_parliamentary_election"),
    ],
}
