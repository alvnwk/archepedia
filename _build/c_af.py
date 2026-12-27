"""Archè · Afghanistan. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_in import SAS

D8 = ("8 décembre 2026", "8 December 2026")

AF = {
    "name": ("Afghanistan", "Afghanistan"),
    "date": D8,
    "region": SAS,
    "desc": ("La vie politique afghane en clair : l'Émirat islamique des talibans depuis 2021, le guide suprême Hibatullah Akhundzada, l'absence de parlement et d'élections, les droits des femmes, la reconnaissance internationale et le conflit avec le Pakistan. Archè, une création Stoicism.",
             "Afghan politics explained: the Taliban's Islamic Emirate since 2021, supreme leader Hibatullah Akhundzada, no parliament and no elections, women's rights, international recognition and the conflict with Pakistan. Archè, a Stoicism creation."),
    "flag": ["#000000", "#d32011", "#007a36"],
    "lead": ("Depuis la prise de Kaboul le 15 août 2021, les talibans gouvernent l'Afghanistan sous le nom d'« Émirat islamique ». Le pouvoir appartient à un guide suprême, Hibatullah Akhundzada, qui vit à Kandahar et décide par décrets. Il n'y a ni Constitution en vigueur, ni parlement, ni élections, ni partis. Les filles sont exclues de l'école après 12 ans et les femmes de l'université. Seule la Russie reconnaît officiellement le régime, depuis juillet 2025.",
             "Since taking Kabul on 15 August 2021, the Taliban have ruled Afghanistan as the “Islamic Emirate”. Power lies with a supreme leader, Hibatullah Akhundzada, who lives in Kandahar and rules by decree. There is no constitution in force, no parliament, no elections and no parties. Girls are barred from school after age 12 and women from university. Only Russia officially recognises the regime, since July 2025."),
    "facts": [
        (("Régime", "System"), ("Émirat islamique", "Islamic Emirate"), ("Pouvoir taliban depuis août 2021", "Taliban rule since August 2021")),
        (("Guide suprême", "Supreme leader"), ("Hibatullah Akhundzada", "Hibatullah Akhundzada"), ("Chef des talibans depuis 2016", "Taliban leader since 2016")),
        (("Premier ministre", "Prime minister"), ("Mohammad Hassan Akhund", "Mohammad Hassan Akhund"), ("Depuis septembre 2021", "Since September 2021")),
        (("Parlement", "Parliament"), ("Aucun", "None"), ("Dissous en 2021", "Dissolved in 2021")),
        (("Élections", "Elections"), ("Aucune prévue", "None planned"), ("La dernière date de 2019", "The last was in 2019")),
        (("Reconnaissance", "Recognition"), ("Russie seulement", "Russia only"), ("Depuis juillet 2025", "Since July 2025")),
        (("Capitale", "Capital"), ("Kaboul", "Kabul"), ("Plus de 40 millions d'habitants", "More than 40 million people")),
        (("Femmes", "Women"), ("Exclues du secondaire et de l'université", "Barred from secondary school and university"), ("Depuis 2021-2022", "Since 2021-2022")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("Mars 2027", "March 2027"), "h": ("Mandat de la mission de l'ONU", "UN mission mandate"), "p": ("Le Conseil de sécurité doit décider du renouvellement de la MANUA, la mission d'assistance des Nations unies en Afghanistan.", "The Security Council must decide on renewing UNAMA, the UN Assistance Mission in Afghanistan.")},
        ],
        "next_src": [("MANUA", "https://unama.unmissions.org/")],
        "news": [
            {"d": ("23-24 décembre 2026", "23-24 December 2026"), "h": ("Frappes pakistanaises en Paktika", "Pakistani strikes in Paktika"), "p": ("Kaboul annonce 12 civils tués et dit avoir riposté contre un site du renseignement pakistanais, ce qu'Islamabad dément.", "Kabul reports 12 civilians killed and says it struck back at a Pakistani intelligence site, which Islamabad denies."), "hot": True},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Nouveaux affrontements avec le Pakistan", "New clashes with Pakistan"), "p": ("Les forces talibanes et pakistanaises s'affrontent à plusieurs reprises le long de la frontière, malgré les trêves successives. Le commerce entre les deux pays s'est effondré.", "Taliban and Pakistani forces clash several times along the border, despite successive truces. Trade between the two countries has collapsed."), "hot": True},
            {"d": ("Août 2026", "August 2026"), "h": ("Cinq ans de pouvoir taliban", "Five years of Taliban rule"), "p": ("L'ONU juge que le pays n'est pas au bord de l'effondrement mais que sa trajectoire se dégrade, notamment pour les femmes.", "The UN finds the country is not on the brink of collapse but its trajectory is worsening, especially for women.")},
            {"d": ("Février 2026", "February 2026"), "h": ("« Guerre ouverte » avec le Pakistan", "“Open war” with Pakistan"), "p": ("Le Pakistan bombarde des positions talibanes, qu'il accuse d'abriter les combattants du TTP.", "Pakistan strikes Taliban positions, which it accuses of sheltering TTP fighters.")},
        ],
        "src": [("AP / Local 10, 24 décembre 2026", "https://www.local10.com/news/world/2026/12/24/afghanistan-claims-retaliatory-overnight-strikes-on-a-pakistani-intelligence-site/"), ("Long War Journal, octobre 2026", "https://www.longwarjournal.org/archives/2026/10/afghanistan-pakistan-border-clashes-continue-amid-reported-pakistani-outreach-to-anti-taliban-groups.php"),
                ("ACAPS / ReliefWeb, mars 2026", "https://reliefweb.int/report/afghanistan/acaps-briefing-note-afghanistan-conflict-escalation-affecting-multiple-provinces-21-february-2026-03-march-2026"),
                ("Khaleej Times", "https://www.khaleejtimes.com/world/asia/pakistan-afghanistan-latest-fighting-explainer")],
    },
    "regime": {
        "intro": ("Un pouvoir religieux et militaire sans contre-pouvoirs.", "A religious and military power without checks and balances."),
        "cards": [
            {"k": ("Le guide suprême", "The supreme leader"), "h": ("Amir al-Mouminine", "Amir al-Mu'minin"), "p": ("Il nomme les ministres, les gouverneurs et les juges, et tranche toutes les questions importantes, depuis Kandahar.", "He appoints ministers, governors and judges, and settles every important question, from Kandahar.")},
            {"k": ("Le gouvernement", "The government"), "h": ("À Kaboul", "In Kabul"), "p": ("Des ministres issus du mouvement taliban, presque tous pachtounes, sans aucune femme.", "Ministers drawn from the Taliban movement, almost all Pashtun, and no women.")},
            {"k": ("La loi", "The law"), "h": ("Charia et décrets", "Sharia and decrees"), "p": ("La Constitution de 2004 n'est plus appliquée. Une loi de 2024 sur la « promotion de la vertu » encadre la tenue et les comportements.", "The 2004 constitution is no longer applied. A 2024 law on “promoting virtue” regulates dress and behaviour.")},
            {"k": ("Les femmes", "Women"), "h": ("Exclues de la vie publique", "Excluded from public life"), "p": ("Interdites d'école secondaire, d'université, de nombreux emplois et de parcs ; elles doivent se couvrir le visage en public.", "Barred from secondary school, university, many jobs and parks; they must cover their faces in public.")},
        ],
        "callout": ("En juillet 2025, la Cour pénale internationale a émis des mandats d'arrêt contre Hibatullah Akhundzada et le président de la Cour suprême talibane pour persécution fondée sur le genre.", "In July 2025, the International Criminal Court issued arrest warrants for Hibatullah Akhundzada and the Taliban chief justice for gender-based persecution."),
        "src": [("CPI, juillet 2025", "https://www.icc-cpi.int/situations/afghanistan"), ("MANUA", "https://unama.unmissions.org/")],
    },
    "gov": {
        "intro": ("Les principaux dirigeants au 8 décembre 2026.", "The main leaders on 8 December 2026."),
        "people": [
            {"role": ("Guide suprême", "Supreme leader"), "name": "Hibatullah Akhundzada",
             "text": ("Religieux, ancien chef des tribunaux talibans ; il n'apparaît presque jamais en public.", "A cleric and former head of the Taliban courts; he almost never appears in public."),
             "facts": [(("Chef des talibans depuis", "Taliban leader since"), ("Mai 2016", "May 2016"))]},
            {"role": ("Premier ministre par intérim", "Acting prime minister"), "name": "Mohammad Hassan Akhund", "photo": "Mohammad Hassan Akhund",
             "text": ("L'un des fondateurs du mouvement, sous sanctions de l'ONU.", "One of the movement's founders, under UN sanctions."),
             "facts": []},
            {"role": ("Ministre des Affaires étrangères", "Foreign minister"), "name": "Amir Khan Muttaqi", "photo": "Amir Khan Muttaqi",
             "text": ("Le visage diplomatique du régime, reçu à Moscou, Pékin ou New Delhi.", "The regime's diplomatic face, received in Moscow, Beijing and New Delhi."),
             "facts": []},
            {"role": ("Ministre de l'Intérieur", "Interior minister"), "name": "Sirajuddin Haqqani", "photo": "Sirajuddin Haqqani",
             "text": ("Chef du réseau Haqqani, longtemps recherché par les États-Unis.", "Head of the Haqqani network, long wanted by the United States."),
             "facts": []},
        ],
        "src": [("CIA, dirigeants du monde", "https://www.cia.gov/resources/world-leaders/foreign-governments/afghanistan")],
    },
    "elections": {
        "intro": ("Il n'y a plus d'élections depuis 2021.", "There have been no elections since 2021."),
        "list": [
            {"k": ("Présidentielle, septembre 2019", "Presidential, September 2019"), "h": ("La dernière élection", "The last election"),
             "p": ("Ashraf Ghani est réélu dans un scrutin contesté et peu suivi ; il fuit le pays le 15 août 2021, à l'entrée des talibans dans Kaboul.", "Ashraf Ghani is re-elected in a disputed, low-turnout vote; he flees the country on 15 August 2021 as the Taliban enter Kabul."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2019_Afghan_presidential_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Les droits des femmes", "Women's rights"), ("Principal obstacle à la reconnaissance du régime par la plupart des pays.", "The main obstacle to recognition of the regime by most countries.")),
            (("La reconnaissance", "Recognition"), ("Plusieurs pays, dont la Chine, l'Inde ou la Turquie, entretiennent des relations sans reconnaissance officielle.", "Several countries, including China, India and Turkey, keep relations without official recognition.")),
            (("Le Pakistan", "Pakistan"), ("Islamabad accuse Kaboul d'abriter les talibans pakistanais du TTP ; la frontière est le théâtre d'affrontements depuis octobre 2025.", "Islamabad accuses Kabul of sheltering the Pakistani Taliban of the TTP; the border has seen clashes since October 2025.")),
            (("Les retours forcés", "Forced returns"), ("Des millions d'Afghans ont été renvoyés d'Iran et du Pakistan depuis 2023.", "Millions of Afghans have been sent back from Iran and Pakistan since 2023.")),
            (("La crise humanitaire", "Humanitarian crisis"), ("L'aide internationale a fortement baissé, alors que la moitié de la population en dépend.", "International aid has fallen sharply, while half the population depends on it.")),
        ],
        "src": [("NST, août 2026", "https://www.nst.com.my/amp/opinion/columnists/2026/08/1509971/taliban-govt-building-diplomacy-despite-lack-recognition"), ("HCR, Afghanistan", "https://www.unhcr.org/countries/afghanistan")],
    },
    "history": [
        ("1919", ("Indépendance vis-à-vis du Royaume-Uni.", "Independence from Britain.")),
        ("1979", ("Invasion soviétique.", "Soviet invasion.")),
        ("1996", ("Premier régime taliban.", "First Taliban regime.")),
        ("2001", ("Intervention américaine après le 11 septembre ; chute des talibans.", "US intervention after 9/11; the Taliban fall.")),
        ("2004", ("Nouvelle Constitution ; Hamid Karzaï élu président.", "New constitution; Hamid Karzai elected president.")),
        ("2021", ("Retrait américain ; retour des talibans au pouvoir.", "US withdrawal; the Taliban return to power.")),
        ("2025", ("Reconnaissance par la Russie ; mandats de la CPI.", "Recognition by Russia; ICC warrants.")),
    ],
    "lexicon": [
        (("Émirat islamique", "Islamic Emirate"), ("Nom officiel du pays pour les talibans.", "The country's official name for the Taliban.")),
        (("TTP", "TTP"), ("Tehrik-e-Taliban Pakistan, les talibans pakistanais.", "Tehrik-e-Taliban Pakistan, the Pakistani Taliban.")),
        (("MANUA", "UNAMA"), ("Mission d'assistance des Nations unies en Afghanistan.", "UN Assistance Mission in Afghanistan.")),
    ],
    "sources": [
        (("MANUA", "UNAMA"), "https://unama.unmissions.org/"),
        (("CIA, dirigeants de l'Afghanistan", "CIA, Afghanistan leaders"), "https://www.cia.gov/resources/world-leaders/foreign-governments/afghanistan"),
        (("CFR, conflit en Afghanistan", "CFR, Afghanistan conflict"), "https://www.cfr.org/global-conflict-tracker/conflict/war-afghanistan"),
    ],
}
