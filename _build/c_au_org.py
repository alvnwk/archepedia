"""Archè · Union africaine / African Union. Vérifié le 8 décembre 2026."""
from common import ISSUES_I
from c_g7 import S
from c_regorgs_common import D8, REG

AUO = {
    "name": ("Union africaine", "African Union"),
    "date": D8,
    "region": REG,
    "own_titles": True,
    "desc": ("L'Union africaine en clair : 55 États membres, la présidence tournante du Burundien Évariste Ndayishimiye en 2026, la Commission de Mahmoud Ali Youssouf, le Conseil de paix et de sécurité, les suspensions après les coups d'État et l'Agenda 2063. Archè, une création Nova Civic.",
             "The African Union explained: 55 member states, Burundian President Évariste Ndayishimiye's rotating chairmanship in 2026, Mahmoud Ali Youssouf's Commission, the Peace and Security Council, suspensions after coups and Agenda 2063. Archè, a Nova Civic creation."),
    "flag": ["#078930", "#fcdd09", "#078930"],
    "lead": ("L'organisation de tout le continent : les 55 États africains en sont membres. Héritière de l'Organisation de l'unité africaine créée en 1963, l'Union africaine veut « des solutions africaines aux problèmes africains ». Elle suspend les pays où l'armée prend le pouvoir, mais manque de moyens propres et dépend largement de financements extérieurs.",
             "The organisation of the whole continent: all 55 African states are members. Heir to the Organisation of African Unity created in 1963, the African Union seeks “African solutions to African problems”. It suspends countries where the army seizes power, but lacks resources of its own and relies heavily on outside funding."),
    "facts": [
        (("Nature", "Nature"), ("Organisation continentale", "Continental organisation"), ("Acte constitutif de 2000", "2000 Constitutive Act")),
        (("Membres", "Members"), ("55 États", "55 states"), ("Dont plusieurs suspendus après un coup d'État", "Several suspended after a coup")),
        (("Président en exercice 2026", "2026 Chairperson"), ("Évariste Ndayishimiye", "Évariste Ndayishimiye"), ("Président du Burundi, élu en février 2026", "President of Burundi, elected in February 2026")),
        (("Président de la Commission", "Commission Chairperson"), ("Mahmoud Ali Youssouf", "Mahmoud Ali Youssouf"), ("Djiboutien, élu en février 2025", "From Djibouti, elected in February 2025")),
        (("Siège", "Headquarters"), ("Addis-Abeba", "Addis Ababa"), ("Éthiopie", "Ethiopia")),
        (("Création", "Founded"), ("9 juillet 2002", "9 July 2002"), ("Succède à l'OUA, née en 1963", "Succeeds the OAU, born in 1963")),
        (("Décisions", "Decisions"), ("Consensus, sinon deux tiers", "Consensus, failing that two thirds"), ("À la Conférence des chefs d'État", "At the Assembly of heads of state")),
        (("Dans le monde", "In the world"), ("Membre du G20", "G20 member"), ("Depuis septembre 2023", "Since September 2023")),
    ],
    "sections": S(None, ("Les organes", "The bodies"), ("Sommets et nominations", "Summits and appointments")),
    "agenda": {
        "next": [
            {"d": ("Février 2027", "February 2027"), "h": ("40e sommet ordinaire", "40th ordinary summit"), "p": ("À Addis-Abeba, la présidence tournante doit passer à un nouveau chef d'État. Le premier vice-président du bureau 2026 est le Ghanéen John Dramani Mahama.", "In Addis Ababa, the rotating chairmanship is due to pass to a new head of state. The first vice-chair of the 2026 bureau is Ghana's John Dramani Mahama."), "hot": True},
        ],
        "next_src": [("Union africaine, 39e sommet", "https://au.int/en/summit/39")],
        "news": [
            {"d": ("14-15 février 2026", "14-15 February 2026"), "h": ("Le Burundi prend la présidence", "Burundi takes the chair"), "p": ("Le 39e sommet élit Évariste Ndayishimiye, qui succède à l'Angolais João Lourenço. Thème de l'année : l'eau et l'assainissement.", "The 39th summit elects Évariste Ndayishimiye, succeeding Angola's João Lourenço. Theme of the year: water and sanitation.")},
            {"d": ("Février 2026", "February 2026"), "h": ("Le Soudan reste suspendu", "Sudan stays suspended"), "p": ("Le Conseil de paix et de sécurité refuse de lever la suspension du Soudan, en vigueur depuis le coup d'État d'octobre 2021.", "The Peace and Security Council refuses to lift Sudan's suspension, in force since the October 2021 coup.")},
            {"d": ("Novembre 2025", "November 2025"), "h": ("Suspension de la Guinée-Bissau", "Guinea-Bissau suspended"), "p": ("Après le coup d'État militaire, l'UA applique sa règle de « tolérance zéro » envers les changements anticonstitutionnels de gouvernement.", "After the military coup, the AU applies its “zero tolerance” rule on unconstitutional changes of government.")},
        ],
        "src": [("Outlook India, février 2026", "https://www.outlookindia.com/international/burundi-assumes-african-union-chairmanship-for-2026"), ("AllAfrica, février 2026", "https://allafrica.com/stories/202602130005.html"), ("PBS, novembre 2025", "https://www.pbs.org/newshour/world/african-union-suspends-guinea-bissau-after-military-coup")],
    },
    "regime": {
        "intro": ("Une organisation intergouvernementale : les États décident, la Commission exécute.", "An intergovernmental organisation: states decide, the Commission carries out."),
        "cards": [
            {"k": ("La Conférence", "The Assembly"), "h": ("Les chefs d'État", "Heads of state"), "p": ("L'organe suprême, réuni chaque année en février. Il élit pour un an un président en exercice, à tour de rôle entre les cinq régions.", "The supreme body, meeting every February. It elects a one-year Chairperson, rotating between the five regions.")},
            {"k": ("La Commission", "The Commission"), "h": ("Le secrétariat", "The secretariat"), "p": ("Un président, un vice-président et six commissaires, élus pour quatre ans. Elle prépare et applique les décisions.", "A chairperson, a deputy and six commissioners, elected for four years. It prepares and implements decisions.")},
            {"k": ("Le Conseil de paix et de sécurité", "The Peace and Security Council"), "h": ("15 membres élus", "15 elected members"), "p": ("Il décide des suspensions, des sanctions et du déploiement de missions de paix.", "It decides suspensions, sanctions and the deployment of peace missions.")},
            {"k": ("Le Parlement panafricain", "The Pan-African Parliament"), "h": ("Consultatif", "Advisory"), "p": ("À Midrand, en Afrique du Sud, des élus des parlements nationaux ; il ne vote pas de lois.", "In Midrand, South Africa, members of national parliaments; it does not pass laws.")},
            {"k": ("Les communautés économiques régionales", "Regional economic communities"), "h": ("Les piliers", "The pillars"), "p": ("Huit organisations reconnues, comme la Cédéao ou la SADC, sur lesquelles l'UA s'appuie.", "Eight recognised organisations, such as ECOWAS or SADC, on which the AU relies.")},
        ],
        "callout": ("Contrairement à l'OUA, qui défendait la non-ingérence, l'Acte constitutif autorise l'Union à intervenir dans un État membre en cas de crimes de guerre, de génocide ou de crimes contre l'humanité.", "Unlike the OAU, which defended non-interference, the Constitutive Act allows the Union to intervene in a member state in cases of war crimes, genocide or crimes against humanity."),
        "src": [("Union africaine, organes", "https://au.int/en/organs"), ("Acte constitutif de l'UA", "https://au.int/en/constitutive-act")],
    },
    "gov": {
        "intro": ("La direction de l'Union au 8 décembre 2026.", "The Union's leadership on 8 December 2026."),
        "people": [
            {"role": ("Président en exercice de l'Union africaine", "Chairperson of the African Union"), "name": "Évariste Ndayishimiye", "photo": "Évariste Ndayishimiye",
             "text": ("Président du Burundi depuis 2020, ancien général. Il préside la Conférence des chefs d'État pour l'année 2026.", "President of Burundi since 2020 and a former general. He chairs the Assembly of heads of state for 2026."),
             "facts": [(("Mandat", "Term"), ("Février 2026 - février 2027", "February 2026 - February 2027"))]},
            {"role": ("Président de la Commission de l'UA", "Chairperson of the AU Commission"), "name": "Mahmoud Ali Youssouf", "photo": "Mahmoud Ali Youssouf",
             "text": ("Ancien ministre des Affaires étrangères de Djibouti pendant près de vingt ans, élu face au Kényan Raila Odinga.", "Djibouti's foreign minister for almost twenty years, elected against Kenya's Raila Odinga."),
             "facts": [(("Élu", "Elected"), ("Février 2025", "February 2025")), (("Mandat", "Term"), ("Quatre ans", "Four years"))]},
        ],
        "src": [("Union africaine", "https://au.int/"), ("Wikipédia, Commission de l'UA", "https://en.wikipedia.org/wiki/African_Union_Commission")],
    },
    "parties": {
        "intro": ("Les principaux organes prévus par l'Acte constitutif et ses protocoles.", "The main bodies set up by the Constitutive Act and its protocols."),
        "list": [
            (("Conférence de l'Union", "Assembly of the Union"), "", ("Décision", "Decision-making"), ("Les 55 chefs d'État et de gouvernement.", "The 55 heads of state and government.")),
            (("Conseil exécutif", "Executive Council"), "", ("Préparation", "Preparation"), ("Les ministres des Affaires étrangères.", "Foreign ministers.")),
            (("Commission de l'Union africaine", "African Union Commission"), ("CUA", "AUC"), ("Administration", "Administration"), ("Le secrétariat, à Addis-Abeba.", "The secretariat, in Addis Ababa.")),
            (("Conseil de paix et de sécurité", "Peace and Security Council"), ("CPS", "PSC"), ("Paix et crises", "Peace and crises"), ("Créé en 2004 sur le modèle du Conseil de sécurité de l'ONU, sans droit de veto.", "Created in 2004 on the model of the UN Security Council, without a veto.")),
            (("Parlement panafricain", "Pan-African Parliament"), ("PAP", "PAP"), ("Consultatif", "Advisory"), ("Cinq élus par pays.", "Five members per country.")),
            (("Cour africaine des droits de l'homme et des peuples", "African Court on Human and Peoples' Rights"), "", ("Justice", "Justice"), ("À Arusha, en Tanzanie ; seuls une partie des États acceptent sa compétence.", "In Arusha, Tanzania; only some states accept its jurisdiction.")),
        ],
        "src": [("Union africaine, organes", "https://au.int/en/organs")],
    },
    "elections": {
        "intro": ("Les postes clés sont pourvus lors des sommets de février.", "Key posts are filled at the February summits."),
        "list": [
            {"k": ("Élection du président de la Commission, février 2025", "Commission chair election, February 2025"), "h": ("Mahmoud Ali Youssouf l'emporte", "Mahmoud Ali Youssouf wins"),
             "p": ("Il fallait les deux tiers des voix des États. Après plusieurs tours, il bat Raila Odinga, ancien Premier ministre du Kenya, et succède au Tchadien Moussa Faki Mahamat, en poste depuis 2017.", "Two thirds of states' votes were needed. After several rounds, he defeated Raila Odinga, Kenya's former prime minister, succeeding Chad's Moussa Faki Mahamat, in office since 2017."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2025_African_Union_Commission_Chairperson_election")]},
            {"k": ("39e sommet, février 2026", "39th summit, February 2026"), "h": ("Nouveau bureau", "New bureau"),
             "p": ("Évariste Ndayishimiye à la présidence, John Dramani Mahama (Ghana) premier vice-président, Samia Suluhu Hassan (Tanzanie) deuxième vice-présidente.", "Évariste Ndayishimiye in the chair, John Dramani Mahama (Ghana) first vice-chair, Samia Suluhu Hassan (Tanzania) second vice-chair."),
             "src": [("AllAfrica, février 2026", "https://allafrica.com/stories/202602160070.html")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les coups d'État", "Coups"), ("Depuis 2020, les suspensions se multiplient, mais elles n'ont pas empêché les juntes du Sahel de s'installer durablement.", "Since 2020, suspensions have multiplied, but they have not stopped the Sahel juntas from settling in.")),
            (("Le Soudan", "Sudan"), ("L'UA peine à peser face à une guerre où interviennent de nombreux acteurs étrangers.", "The AU struggles to weigh in on a war involving many foreign players.")),
            (("Le financement", "Funding"), ("Les contributions des États ne couvrent qu'une partie des besoins ; les missions de paix dépendent de l'UE et de l'ONU.", "States' contributions cover only part of its needs; peace missions depend on the EU and the UN.")),
            (("La zone de libre-échange", "The free trade area"), ("La ZLECAf, lancée en 2021, doit créer un marché continental, mais les échanges entre pays africains restent faibles.", "The AfCFTA, launched in 2021, is meant to create a continental market, but trade between African countries remains low.")),
            (("La voix de l'Afrique", "Africa's voice"), ("Membre du G20 depuis 2023, l'UA réclame aussi deux sièges permanents au Conseil de sécurité de l'ONU.", "A G20 member since 2023, the AU also seeks two permanent seats on the UN Security Council.")),
        ],
        "src": [("ISS Africa, sommet 2026", "https://issafrica.org/pscreport/psc-insights/au-summit-2026-security-realities-amid-reform-and-justice-pursuits")],
    },
    "history": [
        ("1963", ("Création de l'Organisation de l'unité africaine à Addis-Abeba.", "Organisation of African Unity founded in Addis Ababa.")),
        ("1999", ("Déclaration de Syrte : les dirigeants décident de créer l'Union africaine.", "Sirte Declaration: leaders decide to create the African Union.")),
        ("2002", ("Lancement de l'Union africaine à Durban.", "African Union launched in Durban.")),
        ("2004", ("Création du Conseil de paix et de sécurité.", "Peace and Security Council created.")),
        ("2015", ("Adoption de l'Agenda 2063.", "Agenda 2063 adopted.")),
        ("2017", ("Retour du Maroc, parti de l'OUA en 1984.", "Morocco returns, having left the OAU in 1984.")),
        ("2021", ("Lancement des échanges dans la ZLECAf.", "Trading starts under the AfCFTA.")),
        ("2023", ("Entrée au G20.", "Joins the G20.")),
    ],
    "lexicon": [
        (("OUA", "OAU"), ("Organisation de l'unité africaine, 1963-2002.", "Organisation of African Unity, 1963-2002.")),
        (("Agenda 2063", "Agenda 2063"), ("Le plan de développement à cinquante ans du continent.", "The continent's fifty-year development plan.")),
        (("ZLECAf", "AfCFTA"), ("Zone de libre-échange continentale africaine.", "African Continental Free Trade Area.")),
        (("Changement anticonstitutionnel", "Unconstitutional change"), ("Coup d'État ou maintien illégal au pouvoir, sanctionné par une suspension.", "A coup or illegal hold on power, punished by suspension.")),
    ],
    "sources": [
        (("Union africaine, site officiel", "African Union, official site"), "https://au.int/"),
        (("ISS Africa, PSC Report", "ISS Africa, PSC Report"), "https://issafrica.org/pscreport"),
        (("Wikipédia : Union africaine", "Wikipedia: African Union"), "https://en.wikipedia.org/wiki/African_Union"),
    ],
}
