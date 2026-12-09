"""Archè · Kenya. Vérifié le 9 décembre 2026."""
from common import ISSUES_I, secs
from c_et import EAF

D9 = ("9 décembre 2026", "9 December 2026")

KE = {
    "name": ("Kenya", "Kenya"),
    "date": D9,
    "region": EAF,
    "desc": ("La vie politique kényane en clair : le président William Ruto, le « gouvernement élargi » avec l'ODM, l'opposition unie en quête de candidat, la mort de Raila Odinga, les manifestations de la génération Z et les élections du 10 août 2027. Archè, une création Nova Civic.",
             "Kenyan politics explained: President William Ruto, the \"broad-based government\" with the ODM, the united opposition seeking a candidate, the death of Raila Odinga, the Gen Z protests and the election of 10 August 2027. Archè, a Nova Civic creation."),
    "flag": ["#000000", "#ffffff", "#bb0000", "#ffffff", "#006600"],
    "lead": ("Première économie d'Afrique de l'Est, le Kenya est une république présidentielle dotée depuis 2010 d'une Constitution qui a créé 47 comtés décentralisés et une Cour suprême capable d'annuler une présidentielle, ce qu'elle a fait en 2017. Élu de justesse en 2022, William Ruto a fait face en 2024 et 2025 à de grandes manifestations de jeunes contre les hausses d'impôts et les violences policières. Il s'est allié en 2024 au parti de son ancien rival Raila Odinga, mort en octobre 2025. Les élections générales auront lieu le 10 août 2027.",
             "East Africa's largest economy, Kenya is a presidential republic whose 2010 constitution created 47 devolved counties and a Supreme Court able to annul a presidential election, which it did in 2017. Narrowly elected in 2022, William Ruto faced large youth protests in 2024 and 2025 against tax rises and police violence. In 2024 he allied with the party of his former rival Raila Odinga, who died in October 2025. The general election will take place on 10 August 2027."),
    "facts": [
        (("Régime", "System"), ("République présidentielle", "Presidential republic"), ("Constitution de 2010", "2010 constitution")),
        (("Président", "President"), ("William Ruto (UDA)", "William Ruto (UDA)"), ("Depuis le 13 septembre 2022", "Since 13 September 2022")),
        (("Vice-président", "Deputy President"), ("Kithure Kindiki", "Kithure Kindiki"), ("Depuis novembre 2024, après la destitution de Rigathi Gachagua", "Since November 2024, after Rigathi Gachagua's impeachment")),
        (("Parlement", "Parliament"), ("Assemblée nationale (349) et Sénat (67)", "National Assembly (349) and Senate (67)"), ("Majorité présidentielle élargie à l'ODM", "Presidential majority broadened to the ODM")),
        (("Prochaines élections", "Next election"), ("10 août 2027", "10 August 2027"), ("Six scrutins le même jour", "Six votes on the same day")),
        (("Décentralisation", "Devolution"), ("47 comtés", "47 counties"), ("Chacun avec gouverneur et assemblée", "Each with a governor and assembly")),
        (("Capitale", "Capital"), ("Nairobi", "Nairobi"), ("Environ 56 millions d'habitants", "About 56 million people")),
        (("Dans le monde", "In the world"), ("Communauté d'Afrique de l'Est, Commonwealth", "East African Community, Commonwealth"), ("Mission de sécurité en Haïti depuis 2024", "Security mission in Haiti since 2024")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("10 août 2027", "10 August 2027"), "h": ("Élections générales", "General election"), "p": ("Président, députés, sénateurs, gouverneurs, représentantes des femmes et élus de comté. William Ruto brigue un second mandat ; l'opposition unie n'a pas encore désigné de candidat commun.", "President, MPs, senators, governors, women representatives and county members. William Ruto is seeking a second term; the united opposition has not yet chosen a joint candidate."), "hot": True},
        ],
        "next_src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Kenyan_general_election"), ("Commission électorale (IEBC)", "https://www.iebc.or.ke/")],
        "news": [
            {"d": ("2026", "2026"), "h": ("L'opposition cherche un candidat", "The opposition seeks a candidate"), "p": ("Kalonzo Musyoka, Rigathi Gachagua, Fred Matiang'i et Edwin Sifuna sont cités ; les slogans « Wantam » (un seul mandat) et « Tutam » (deux mandats) résument le débat.", "Kalonzo Musyoka, Rigathi Gachagua, Fred Matiang'i and Edwin Sifuna are among the names; the slogans \"Wantam\" (one term) and \"Tutam\" (two terms) sum up the debate.")},
            {"d": ("15 octobre 2025", "15 October 2025"), "h": ("Mort de Raila Odinga", "Raila Odinga dies"), "p": ("L'ancien Premier ministre et figure de l'opposition, cinq fois candidat à la présidence, meurt en Inde à 80 ans.", "The former prime minister and opposition figure, a five-time presidential candidate, dies in India aged 80.")},
            {"d": ("Juin-juillet 2025", "June-July 2025"), "h": ("Nouvelles manifestations meurtrières", "New deadly protests"), "p": ("Après la mort en garde à vue d'un blogueur, des dizaines de manifestants sont tués lors des marches du 25 juin et de « Saba Saba » (7 juillet).", "After a blogger died in police custody, dozens of protesters are killed during the 25 June and \"Saba Saba\" (7 July) marches.")},
        ],
        "src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Kenyan_general_election"), ("Wikipédia, Raila Odinga", "https://en.wikipedia.org/wiki/Raila_Odinga")],
    },
    "regime": {
        "intro": ("Un régime présidentiel avec de forts contre-pouvoirs judiciaires et locaux.", "A presidential system with strong judicial and local checks."),
        "cards": [
            {"k": ("Le président", "The president"), "h": ("Chef de l'État et du gouvernement", "Head of state and government"), "p": ("Élu pour cinq ans, une seule réélection. Il doit obtenir plus de 50 % des voix et au moins 25 % dans 24 des 47 comtés.", "Elected for five years, re-electable once. He needs more than 50% of the vote and at least 25% in 24 of the 47 counties.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Deux chambres", "Two chambers"), "p": ("L'Assemblée nationale vote lois et budget ; le Sénat défend les intérêts des comtés. Les ministres (« secrétaires de cabinet ») ne sont pas parlementaires.", "The National Assembly passes laws and the budget; the Senate defends the counties' interests. Ministers (\"cabinet secretaries\") are not MPs.")},
            {"k": ("Les comtés", "The counties"), "h": ("47 gouvernements locaux", "47 local governments"), "p": ("Compétents pour la santé, l'agriculture et les routes locales.", "Responsible for health, agriculture and local roads.")},
            {"k": ("La Cour suprême", "The Supreme Court"), "h": ("Arbitre des présidentielles", "Referee of presidential elections"), "p": ("Elle a annulé l'élection de 2017, une première en Afrique, et validé celles de 2013 et 2022.", "It annulled the 2017 election, a first in Africa, and upheld those of 2013 and 2022.")},
        ],
        "callout": ("En 2024, la Cour suprême a définitivement bloqué la réforme constitutionnelle « BBI » portée par Uhuru Kenyatta et Raila Odinga, qui voulait recréer un poste de Premier ministre.", "In 2024, the Supreme Court definitively blocked the \"BBI\" constitutional reform pushed by Uhuru Kenyatta and Raila Odinga, which aimed to recreate a prime minister's post."),
        "src": [("Kenya Law, Constitution de 2010", "https://new.kenyalaw.org/akn/ke/act/2010/constitution/eng@2010-09-03"), ("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Kenyan_general_election")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 9 décembre 2026.", "The main offices on 9 December 2026."),
        "people": [
            {"role": ("Président de la République", "President"), "name": "William Ruto", "photo": "William Ruto",
             "text": ("Ancien vice-président d'Uhuru Kenyatta (2013-2022), il s'est présenté en « débrouillard » (hustler) face aux dynasties politiques.", "Uhuru Kenyatta's former deputy (2013-2022), he ran as a \"hustler\" against the political dynasties."),
             "facts": [(("En fonction depuis", "In office since"), ("13 septembre 2022", "13 September 2022"))]},
            {"role": ("Vice-président", "Deputy President"), "name": "Kithure Kindiki", "photo": "Kithure Kindiki",
             "text": ("Ancien ministre de l'Intérieur, nommé après la destitution de Rigathi Gachagua par le Parlement.", "A former interior minister, appointed after parliament impeached Rigathi Gachagua."),
             "facts": [(("En fonction depuis", "In office since"), ("1er novembre 2024", "1 November 2024"))]},
        ],
        "list_h": ("Autres responsables", "Other officials"),
        "list": [
            ("Musalia Mudavadi", ("Premier secrétaire de cabinet, Affaires étrangères", "Prime Cabinet Secretary, Foreign Affairs"), "ANC"),
            ("Moses Wetangula", ("Président de l'Assemblée nationale", "Speaker of the National Assembly"), "Ford-Kenya"),
            ("Amason Kingi", ("Président du Sénat", "Speaker of the Senate"), "PAA"),
            ("Martha Koome", ("Présidente de la Cour suprême", "Chief Justice"), ""),
        ],
        "table": {"h": ("Les présidents depuis l'indépendance", "Presidents since independence"), "head": [("Nom", "Name"), ("Période", "Period")],
                  "rows": [["Jomo Kenyatta", "1964 - 1978"], ["Daniel arap Moi", "1978 - 2002"], ["Mwai Kibaki", "2002 - 2013"], ["Uhuru Kenyatta", "2013 - 2022"], ["William Ruto", ("depuis 2022", "since 2022")]]},
        "src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Kenyan_general_election"), ("Présidence du Kenya", "https://www.president.go.ke/")],
    },
    "parties": {
        "intro": ("Des coalitions souvent bâties sur des alliances régionales et ethniques.", "Coalitions often built on regional and ethnic alliances."),
        "list": [
            (("Alliance démocratique unie", "United Democratic Alliance"), "UDA", ("Au pouvoir", "In power"), ("Parti de William Ruto, cœur de la coalition Kenya Kwanza.", "William Ruto's party, the core of the Kenya Kwanza coalition.")),
            (("Mouvement démocratique orange", "Orange Democratic Movement"), "ODM", ("Centre gauche, allié du pouvoir", "Centre-left, allied with the government"), ("Parti de Raila Odinga, entré au « gouvernement élargi » en 2024 ; divisé sur 2027 depuis la mort de son fondateur.", "Raila Odinga's party, which joined the \"broad-based government\" in 2024; divided over 2027 since its founder's death.")),
            (("Wiper", "Wiper"), "", ("Opposition", "Opposition"), ("Parti de Kalonzo Musyoka, pilier de l'opposition unie.", "Kalonzo Musyoka's party, a pillar of the united opposition.")),
            (("Parti démocratique pour la citoyenneté", "Democracy for Citizens Party"), "DCP", ("Opposition", "Opposition"), ("Fondé en 2025 par l'ancien vice-président Rigathi Gachagua.", "Founded in 2025 by former deputy president Rigathi Gachagua.")),
            (("Jubilee", "Jubilee"), "", ("Opposition", "Opposition"), ("Parti d'Uhuru Kenyatta ; soutient la candidature de Fred Matiang'i.", "Uhuru Kenyatta's party; backs Fred Matiang'i's candidacy.")),
        ],
        "src": [("Wikipédia, élections de 2027", "https://en.wikipedia.org/wiki/2027_Kenyan_general_election")],
    },
    "elections": {
        "intro": ("La dernière présidentielle.", "The latest presidential election."),
        "list": [
            {"k": ("Présidentielle, 9 août 2022", "Presidential, 9 August 2022"), "h": ("William Ruto élu de justesse", "William Ruto narrowly elected"),
             "p": ("En % des voix ; résultat confirmé par la Cour suprême malgré le désaveu de quatre des sept membres de la commission électorale.", "In % of votes; result upheld by the Supreme Court despite four of the seven electoral commissioners disowning it."),
             "bars": [("William Ruto", 50.49), ("Raila Odinga", 48.85)],
             "src": [("Wikipédia, d'après l'IEBC", "https://en.wikipedia.org/wiki/2022_Kenyan_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le coût de la vie et les impôts", "Cost of living and taxes"), ("La loi de finances 2024, retirée après l'envahissement du Parlement, a cristallisé la colère contre la dette et les taxes.", "The 2024 finance bill, withdrawn after parliament was stormed, crystallised anger over debt and taxes.")),
            (("Les violences policières", "Police violence"), ("Plus de 60 morts lors des manifestations de 2024 et des dizaines en 2025, selon les organisations de défense des droits.", "More than 60 dead in the 2024 protests and dozens in 2025, according to rights groups.")),
            (("La jeunesse", "Youth"), ("Chômage élevé ; la génération Z, mobilisée en ligne, pourrait peser en 2027.", "High unemployment; Gen Z, mobilised online, could weigh in 2027.")),
            (("La corruption", "Corruption"), ("Sujet récurrent, de la santé publique aux marchés de l'État.", "A recurring issue, from public health to state contracts.")),
            (("La sécurité régionale", "Regional security"), ("Attaques des shebabs somaliens près de la frontière ; mission kényane en Haïti.", "Attacks by Somalia's al-Shabaab near the border; Kenyan mission in Haiti.")),
        ],
        "src": [("Amnesty International, Kenya", "https://www.amnesty.org/en/location/africa/east-africa-the-horn-and-great-lakes/kenya/"), ("Wikipédia, manifestations de 2024", "https://en.wikipedia.org/wiki/2024_Kenya_Finance_Bill_protests")],
    },
    "history": [
        ("1952", ("Révolte des Mau Mau contre la colonisation britannique.", "Mau Mau uprising against British colonial rule.")),
        ("1963", ("Indépendance ; Jomo Kenyatta au pouvoir.", "Independence; Jomo Kenyatta in power.")),
        ("1982", ("Le Kenya devient officiellement un État à parti unique.", "Kenya officially becomes a one-party state.")),
        ("1991", ("Retour du multipartisme.", "Multiparty politics restored.")),
        ("2002", ("Première alternance : Mwai Kibaki élu.", "First change of power: Mwai Kibaki elected.")),
        ("2007", ("Violences post-électorales : plus de 1 100 morts.", "Post-election violence: more than 1,100 dead.")),
        ("2010", ("Nouvelle Constitution par référendum.", "New constitution by referendum.")),
        ("2017", ("La Cour suprême annule la présidentielle.", "The Supreme Court annuls the presidential election.")),
        ("2024", ("Manifestations de la génération Z ; destitution du vice-président.", "Gen Z protests; deputy president impeached.")),
        ("2025", ("Mort de Raila Odinga.", "Raila Odinga dies.")),
    ],
    "lexicon": [
        (("Gouvernement élargi", "Broad-based government"), ("Alliance conclue en 2024 entre William Ruto et l'ODM de Raila Odinga.", "The 2024 alliance between William Ruto and Raila Odinga's ODM.")),
        (("Wantam", "Wantam"), ("« One term » : slogan de ceux qui veulent limiter Ruto à un mandat.", "\"One term\": the slogan of those who want Ruto limited to one term.")),
        (("Saba Saba", "Saba Saba"), ("« Sept sept » : le 7 juillet, date de manifestations pour la démocratie depuis 1990.", "\"Seven seven\": 7 July, a date of pro-democracy protests since 1990.")),
        (("Women representative", "Women representative"), ("Députée élue dans chaque comté par tous les électeurs, pour améliorer la place des femmes au Parlement.", "A woman MP elected in each county by all voters, to increase women's presence in parliament.")),
    ],
    "sources": [
        (("Présidence du Kenya", "Office of the President"), "https://www.president.go.ke/"),
        (("Commission électorale (IEBC)", "Independent Electoral and Boundaries Commission"), "https://www.iebc.or.ke/"),
        (("Parlement du Kenya", "Parliament of Kenya"), "http://www.parliament.go.ke/"),
    ],
}
