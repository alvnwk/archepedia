"""Archè · Mercosur. Vérifié le 8 décembre 2026."""
from common import ISSUES_I
from c_g7 import S
from c_regorgs_common import D8, REG

MERCOSUR = {
    "name": ("Mercosur", "Mercosur"),
    "date": D8,
    "region": REG,
    "own_titles": True,
    "desc": ("Le Mercosur en clair : le marché commun d'Amérique du Sud, la présidence argentine de Javier Milei depuis décembre 2026, l'accord avec l'Union européenne appliqué depuis mai 2026, le Venezuela suspendu et les tensions entre Brasília et Buenos Aires. Archè, une création Nova Civic.",
             "Mercosur explained: South America's common market, Javier Milei's Argentine presidency since December 2026, the EU agreement applied since May 2026, suspended Venezuela and tensions between Brasília and Buenos Aires. Archè, a Nova Civic creation."),
    "flag": ["#003399", "#ffffff", "#009b3a"],
    "lead": ("Le Marché commun du Sud est né en 1991 entre l'Argentine, le Brésil, le Paraguay et l'Uruguay, rejoints par la Bolivie. C'est une union douanière : ses membres appliquent un tarif extérieur commun et négocient ensemble leurs accords commerciaux. Celui avec l'Union européenne, signé en janvier 2026, s'applique à titre provisoire depuis le 1er mai 2026. Depuis le 4 décembre, la présidence tournante revient à l'Argentine de Javier Milei, qui veut assouplir le bloc.",
             "The Southern Common Market was born in 1991 between Argentina, Brazil, Paraguay and Uruguay, later joined by Bolivia. It is a customs union: its members apply a common external tariff and negotiate trade deals together. The one with the European Union, signed in January 2026, has applied provisionally since 1 May 2026. Since 4 December, the rotating presidency has belonged to Javier Milei's Argentina, which wants to loosen the bloc."),
    "facts": [
        (("Nature", "Nature"), ("Union douanière", "Customs union"), ("Traité d'Asunción, 1991", "Treaty of Asunción, 1991")),
        (("Membres", "Members"), ("5 actifs", "5 active"), ("Argentine, Brésil, Paraguay, Uruguay, Bolivie", "Argentina, Brazil, Paraguay, Uruguay, Bolivia")),
        (("Suspendu", "Suspended"), ("Venezuela", "Venezuela"), ("Depuis 2016", "Since 2016")),
        (("Présidence pro tempore", "Pro tempore presidency"), ("Argentine", "Argentina"), ("Depuis le 4 décembre 2026, pour six mois", "Since 4 December 2026, for six months")),
        (("Accord avec l'UE", "EU agreement"), ("Appliqué à titre provisoire", "Provisionally applied"), ("Depuis le 1er mai 2026", "Since 1 May 2026")),
        (("Siège", "Headquarters"), ("Montevideo", "Montevideo"), ("Uruguay", "Uruguay")),
        (("Décisions", "Decisions"), ("Par consensus", "By consensus"), ("Des États membres", "Of member states")),
        (("Poids", "Weight"), ("Environ 290 millions d'habitants", "About 290 million people"), ("Dominé par le Brésil", "Dominated by Brazil")),
    ],
    "sections": S(None, ("Les organes", "The bodies"), ("Sommets", "Summits")),
    "agenda": {
        "next": [
            {"d": ("Mi-2027", "Mid-2027"), "h": ("70e sommet, en Argentine", "70th summit, in Argentina"), "p": ("Fin de la présidence argentine ; elle passera au Brésil, selon l'ordre alphabétique.", "End of the Argentine presidency; it will pass to Brazil, following alphabetical order.")},
            {"d": ("Non fixée", "Not set"), "h": ("Avis de la Cour de justice de l'UE", "EU Court of Justice opinion"), "p": ("Saisie par le Parlement européen, la Cour doit dire si l'accord est compatible avec les traités européens ; le Parlement ne votera qu'ensuite.", "At the European Parliament's request, the Court must rule on whether the deal is compatible with the EU treaties; Parliament will vote only afterwards."), "hot": True},
        ],
        "next_src": [("Elcano, 2026", "https://www.realinstitutoelcano.org/en/commentaries/the-european-parliament-halts-the-eu-mercosur-agreement-in-court-what-is-at-stake/")],
        "news": [
            {"d": ("4 décembre 2026", "4 December 2026"), "h": ("Sommet de Montevideo", "Montevideo summit"), "p": ("L'Uruguayen Yamandú Orsi transmet la présidence à Javier Milei, qui réclame plus de liberté pour négocier seul des accords. Lula et Milei siègent à la même table malgré leurs tensions.", "Uruguay's Yamandú Orsi hands the presidency to Javier Milei, who wants more freedom to negotiate deals alone. Lula and Milei sit at the same table despite their tensions."), "hot": True},
            {"d": ("1er mai 2026", "1 May 2026"), "h": ("L'accord avec l'UE s'applique", "The EU agreement applies"), "p": ("L'accord commercial intérimaire entre en application provisoire, malgré la saisine de la Cour de justice par le Parlement européen.", "The interim trade agreement enters provisional application, despite the European Parliament's referral to the Court of Justice.")},
            {"d": ("17 janvier 2026", "17 January 2026"), "h": ("Signature avec l'UE", "Signature with the EU"), "p": ("Après vingt-six ans de négociations, l'accord de partenariat et l'accord commercial sont signés.", "After twenty-six years of negotiations, the partnership agreement and the trade agreement are signed.")},
        ],
        "src": [("MercoPress, décembre 2026", "https://en.mercopress.com/2026/12/04/mercosur-summit-opens-in-montevideo-with-lula-and-milei-at-the-same-table"), ("Buenos Aires Times, décembre 2026", "https://batimes.com.ar/news/economy/milei-takes-mercosur-presidency-amid-tensions-over-trade-strategy.phtml"),
                ("Commission européenne, mai 2026", "https://trade.ec.europa.eu/access-to-markets/en/news/application-eu-mercosur-interim-trade-agreement-1-may-2026")],
    },
    "regime": {
        "intro": ("Une organisation intergouvernementale : tout se décide entre les présidents et les ministres.", "An intergovernmental organisation: everything is decided between presidents and ministers."),
        "cards": [
            {"k": ("Le Conseil du marché commun", "The Common Market Council"), "h": ("Les ministres", "Ministers"), "p": ("Les ministres des Affaires étrangères et de l'Économie ; les présidents le rejoignent lors des sommets semestriels.", "Foreign and economy ministers; presidents join at the half-yearly summits.")},
            {"k": ("La présidence pro tempore", "The pro tempore presidency"), "h": ("Six mois", "Six months"), "p": ("Elle tourne entre les membres par ordre alphabétique et se transmet à chaque sommet.", "It rotates between members in alphabetical order and passes on at each summit.")},
            {"k": ("Le Parlasur", "Parlasur"), "h": ("Parlement du Mercosur", "Mercosur Parliament"), "p": ("Consultatif ; certains pays élisent leurs membres au suffrage direct.", "Advisory; some countries elect its members directly.")},
            {"k": ("Le tarif extérieur commun", "The common external tariff"), "h": ("L'union douanière", "The customs union"), "p": ("Les membres appliquent les mêmes droits de douane aux importations venant de l'extérieur, avec de nombreuses exceptions.", "Members apply the same tariffs to imports from outside, with many exceptions.")},
        ],
        "callout": ("Un membre ne peut pas signer seul un accord de libre-échange avec un pays tiers : c'est ce que contestent l'Argentine de Milei et l'Uruguay.", "A member cannot sign a free trade agreement with a third country on its own: this is what Milei's Argentina and Uruguay are challenging."),
        "src": [("Mercosur, site officiel", "https://www.mercosur.int/"), ("Wikipédia, Mercosur", "https://en.wikipedia.org/wiki/Mercosur")],
    },
    "gov": {
        "intro": ("La direction du bloc au 8 décembre 2026.", "The bloc's leadership on 8 December 2026."),
        "people": [
            {"role": ("Président pro tempore du Mercosur", "Pro tempore President of Mercosur"), "name": "Javier Milei", "photo": "Javier Milei",
             "text": ("Président de l'Argentine. À Montevideo, il a placé sa présidence sous le signe du libre-échange et de la revendication sur les Malouines.", "President of Argentina. In Montevideo, he set his presidency under the banner of free trade and the claim to the Falklands."),
             "facts": [(("Depuis", "Since"), ("4 décembre 2026", "4 December 2026"))]},
            {"role": ("Président du Brésil", "President of Brazil"), "name": "Luiz Inácio Lula da Silva", "photo": "Luiz Inácio Lula da Silva",
             "text": ("Le poids lourd du bloc, réélu en octobre 2026 ; il a porté la conclusion de l'accord avec l'UE.", "The bloc's heavyweight, re-elected in October 2026; he championed concluding the EU deal."),
             "facts": []},
        ],
        "src": [("Conclusión, décembre 2026", "https://www.conclusion.com.ar/?p=1478116")],
    },
    "parties": {
        "intro": ("Les membres et les pays associés.", "Members and associated countries."),
        "list": [
            (("Fondateurs, 1991", "Founders, 1991"), "", ("4 pays", "4 countries"), ("Argentine, Brésil, Paraguay, Uruguay.", "Argentina, Brazil, Paraguay, Uruguay.")),
            (("Bolivie", "Bolivia"), "", ("Membre depuis 2024", "Member since 2024"), ("Elle adopte progressivement les règles du bloc.", "It is gradually adopting the bloc's rules.")),
            (("Venezuela", "Venezuela"), "", ("Suspendu", "Suspended"), ("Entré en 2012, suspendu depuis 2016 puis pour rupture de l'ordre démocratique en 2017.", "Joined in 2012, suspended since 2016 and then for breaking democratic order in 2017.")),
            (("États associés", "Associated states"), "", ("Sans le tarif commun", "Without the common tariff"), ("Chili, Colombie, Équateur, Pérou, Guyana, Suriname et Panama.", "Chile, Colombia, Ecuador, Peru, Guyana, Suriname and Panama.")),
        ],
        "src": [("Mercosur, pays", "https://www.mercosur.int/quienes-somos/paises-del-mercosur/")],
    },
    "elections": {
        "intro": ("Deux sommets par an, chacun transmet la présidence.", "Two summits a year, each passing on the presidency."),
        "list": [
            {"k": ("68e sommet, Luque (Paraguay), 1er juillet 2026", "68th summit, Luque (Paraguay), 1 July 2026"), "h": ("L'Uruguay prend la présidence", "Uruguay takes the presidency"),
             "p": ("Yamandú Orsi promet de moderniser et d'ouvrir le bloc.", "Yamandú Orsi pledges to modernise and open up the bloc."),
             "src": [("MercoPress", "https://en.mercopress.com/2026/07/01/uruguay-takes-over-the-mercosur-presidency-vowing-to-modernize-and-open-the-bloc")]},
            {"k": ("69e sommet, Montevideo, 4 décembre 2026", "69th summit, Montevideo, 4 December 2026"), "h": ("L'Argentine prend la présidence", "Argentina takes the presidency"),
             "p": ("Un sommet tendu, marqué par les divergences commerciales entre l'Argentine et le Brésil.", "A tense summit, marked by trade differences between Argentina and Brazil."),
             "src": [("Latin Times", "https://latintimes.com/milei-mercosur-presidency-brazil-trade-rift-602269")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("L'accord avec l'UE", "The EU agreement"), ("Appliqué à titre provisoire, il reste contesté par des agriculteurs européens et suspendu à l'avis de la Cour de justice.", "Provisionally applied, it is still opposed by European farmers and awaits the Court of Justice's opinion.")),
            (("Flexibiliser le bloc", "Loosening the bloc"), ("L'Argentine et l'Uruguay veulent pouvoir signer seuls des accords, notamment avec les États-Unis ou la Chine.", "Argentina and Uruguay want to be able to sign deals alone, notably with the United States or China.")),
            (("Brésil et Argentine", "Brazil and Argentina"), ("Les relations entre Lula et Milei sont tendues.", "Relations between Lula and Milei are strained.")),
            (("Le Venezuela", "Venezuela"), ("Sa suspension pourrait être réexaminée selon l'issue de la transition à Caracas.", "Its suspension could be reviewed depending on the outcome of the transition in Caracas.")),
        ],
        "src": [("Buenos Aires Times", "https://batimes.com.ar/news/economy/milei-takes-mercosur-presidency-amid-tensions-over-trade-strategy.phtml")],
    },
    "history": [
        ("1991", ("Traité d'Asunción.", "Treaty of Asunción.")),
        ("1994", ("Protocole d'Ouro Preto : union douanière et tarif extérieur commun.", "Ouro Preto Protocol: customs union and common external tariff.")),
        ("1999", ("Début des négociations avec l'Union européenne.", "Negotiations with the European Union begin.")),
        ("2012", ("Entrée du Venezuela ; suspension temporaire du Paraguay.", "Venezuela joins; Paraguay temporarily suspended.")),
        ("2016", ("Suspension du Venezuela.", "Venezuela suspended.")),
        ("2024", ("La Bolivie devient membre à part entière.", "Bolivia becomes a full member.")),
        ("2026", ("Signature et application provisoire de l'accord avec l'UE.", "EU agreement signed and provisionally applied.")),
    ],
    "lexicon": [
        (("TEC", "CET"), ("Tarif extérieur commun.", "Common external tariff.")),
        (("Présidence pro tempore", "Pro tempore presidency"), ("Présidence tournante de six mois.", "The six-month rotating presidency.")),
        (("Parlasur", "Parlasur"), ("Parlement du Mercosur, à Montevideo.", "Mercosur Parliament, in Montevideo.")),
    ],
    "sources": [
        (("Mercosur, site officiel", "Mercosur, official site"), "https://www.mercosur.int/"),
        (("Commission européenne, accord UE-Mercosur", "European Commission, EU-Mercosur agreement"), "https://trade.ec.europa.eu/access-to-markets/en/content/eu-mercosur-partnership-agreement-and-interim-trade-agreement"),
        (("MercoPress", "MercoPress"), "https://en.mercopress.com/"),
    ],
}
