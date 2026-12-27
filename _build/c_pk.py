"""Archè · Pakistan. Vérifié le 8 décembre 2026."""
from common import ISSUES_I, secs
from c_in import SAS

D8 = ("8 décembre 2026", "8 December 2026")

PK = {
    "name": ("Pakistan", "Pakistan"),
    "date": D8,
    "region": SAS,
    "desc": ("La vie politique pakistanaise en clair : le gouvernement de Shehbaz Sharif, le président Asif Ali Zardari, le poids de l'armée et du maréchal Asim Munir, l'emprisonnement d'Imran Khan, les tensions avec l'Inde et l'Afghanistan. Archè, une création Stoicism.",
             "Pakistani politics explained: Shehbaz Sharif's government, President Asif Ali Zardari, the weight of the army and Field Marshal Asim Munir, Imran Khan's imprisonment, tensions with India and Afghanistan. Archè, a Stoicism creation."),
    "flag": ["#ffffff", "#01411c", "#01411c"],
    "lead": ("Le Pakistan est une république fédérale parlementaire et une puissance nucléaire de près de 250 millions d'habitants. Le Premier ministre Shehbaz Sharif gouverne depuis 2024 avec le Parti du peuple pakistanais du président Asif Ali Zardari. Mais l'armée reste la première force du pays : son chef, le maréchal Asim Munir, est devenu en 2025 chef des forces de défense. L'ancien Premier ministre Imran Khan, dont le parti avait remporté le plus de sièges en 2024, est en prison depuis 2023.",
             "Pakistan is a federal parliamentary republic and a nuclear power of almost 250 million people. Prime Minister Shehbaz Sharif has governed since 2024 with President Asif Ali Zardari's Pakistan Peoples Party. But the army remains the country's strongest force: its chief, Field Marshal Asim Munir, became Chief of Defence Forces in 2025. Former Prime Minister Imran Khan, whose party won the most seats in 2024, has been in prison since 2023."),
    "facts": [
        (("Régime", "System"), ("République fédérale parlementaire", "Federal parliamentary republic"), ("Constitution de 1973", "1973 constitution")),
        (("Premier ministre", "Prime minister"), ("Shehbaz Sharif", "Shehbaz Sharif"), ("PML-N, depuis mars 2024", "PML-N, since March 2024")),
        (("Président", "President"), ("Asif Ali Zardari", "Asif Ali Zardari"), ("PPP, depuis mars 2024", "PPP, since March 2024")),
        (("Chef des forces de défense", "Chief of Defence Forces"), ("Asim Munir", "Asim Munir"), ("Maréchal, chef de l'armée depuis 2022", "Field marshal, army chief since 2022")),
        (("Parlement", "Parliament"), ("Bicaméral", "Bicameral"), ("Assemblée nationale (336) et Sénat (96)", "National Assembly (336) and Senate (96)")),
        (("Prochaines élections générales", "Next general election"), ("Au plus tard en 2029", "By 2029 at the latest"), ("Mandat de cinq ans", "Five-year term")),
        (("Capitale", "Capital"), ("Islamabad", "Islamabad"), ("Environ 240 millions d'habitants au recensement de 2023", "About 240 million people at the 2023 census")),
        (("Défense", "Defence"), ("Puissance nucléaire", "Nuclear power"), ("Depuis 1998", "Since 1998")),
    ],
    "sections": secs("parlement"),
    "agenda": {
        "next": [
            {"d": ("2029", "2029"), "h": ("Élections générales", "General election"), "p": ("L'Assemblée nationale élue en février 2024 achève son mandat de cinq ans.", "The National Assembly elected in February 2024 completes its five-year term.")},
        ],
        "next_src": [("Commission électorale du Pakistan", "https://www.ecp.gov.pk/")],
        "news": [
            {"d": ("23-24 décembre 2026", "23-24 December 2026"), "h": ("Frappes en Afghanistan et attentat meurtrier", "Strikes in Afghanistan and a deadly bombing"), "p": ("Kaboul accuse Islamabad d'avoir tué 12 civils en Paktika. Le lendemain, un attentat-suicide lors de funérailles dans le Khyber Pakhtunkhwa fait au moins 27 morts ; il n'est pas revendiqué.", "Kabul accuses Islamabad of killing 12 civilians in Paktika. The next day, a suicide bombing at a funeral in Khyber Pakhtunkhwa kills at least 27 people; no one has claimed it."), "hot": True},
            {"d": ("Octobre 2026", "October 2026"), "h": ("Affrontements à la frontière afghane", "Clashes on the Afghan border"), "p": ("Les combats reprennent avec les talibans afghans, qu'Islamabad accuse de protéger les talibans pakistanais du TTP.", "Fighting resumes with the Afghan Taliban, whom Islamabad accuses of protecting the Pakistani Taliban of the TTP."), "hot": True},
            {"d": ("Décembre 2025", "December 2025"), "h": ("Nouvelle condamnation d'Imran Khan", "New conviction for Imran Khan"), "p": ("17 ans de prison dans une deuxième affaire de cadeaux d'État, en plus de sa peine de 14 ans.", "17 years in prison in a second state-gifts case, on top of his 14-year sentence.")},
            {"d": ("Novembre 2025", "November 2025"), "h": ("27e amendement", "27th Amendment"), "p": ("Il crée le poste de chef des forces de défense et une Cour constitutionnelle fédérale.", "It creates the post of Chief of Defence Forces and a Federal Constitutional Court.")},
            {"d": ("Mai 2025", "May 2025"), "h": ("Conflit avec l'Inde", "Conflict with India"), "p": ("Quatre jours de frappes après l'attentat de Pahalgam, au Cachemire indien, puis un cessez-le-feu le 10 mai.", "Four days of strikes after the Pahalgam attack in Indian Kashmir, then a ceasefire on 10 May.")},
        ],
        "src": [("AP / Local 10, 24 décembre 2026", "https://www.local10.com/news/world/2026/12/24/afghanistan-claims-retaliatory-overnight-strikes-on-a-pakistani-intelligence-site/"), ("The Storm Media", "https://world.storm.mg/articles/1194468"), ("Long War Journal, octobre 2026", "https://www.longwarjournal.org/archives/2026/10/afghanistan-pakistan-border-clashes-continue-amid-reported-pakistani-outreach-to-anti-taliban-groups.php"),
                ("Dawn, décembre 2025", "https://www.dawn.com/news/1962237"), ("Arab News", "https://www.arabnews.pk/node/2564881")],
    },
    "regime": {
        "intro": ("Un régime parlementaire où l'armée garde le dernier mot.", "A parliamentary system where the army keeps the final say."),
        "cards": [
            {"k": ("Le Premier ministre", "The prime minister"), "h": ("Chef du gouvernement", "Head of government"), "p": ("Élu par l'Assemblée nationale, responsable devant elle.", "Elected by the National Assembly and accountable to it.")},
            {"k": ("Le président", "The president"), "h": ("Chef de l'État", "Head of state"), "p": ("Élu par le Parlement et les assemblées provinciales pour cinq ans ; rôle surtout honorifique.", "Elected by Parliament and the provincial assemblies for five years; a mostly ceremonial role.")},
            {"k": ("L'armée", "The army"), "h": ("L'« establishment »", "The “establishment”"), "p": ("Elle a gouverné directement pendant plus de trente ans et pèse sur la politique étrangère, la sécurité et l'économie.", "It ruled directly for more than thirty years and weighs on foreign policy, security and the economy.")},
            {"k": ("Les provinces", "The provinces"), "h": ("Fédéralisme", "Federalism"), "p": ("Pendjab, Sind, Khyber Pakhtunkhwa et Baloutchistan ont chacune leur gouvernement.", "Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan each have their own government.")},
        ],
        "callout": ("Aucun Premier ministre pakistanais n'a jamais achevé un mandat complet de cinq ans.", "No Pakistani prime minister has ever completed a full five-year term."),
        "src": [("Constitution du Pakistan", "https://www.pakistani.org/pakistan/constitution/")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 8 décembre 2026.", "The main offices on 8 December 2026."),
        "people": [
            {"role": ("Premier ministre", "Prime minister"), "name": "Shehbaz Sharif", "photo": "Shehbaz Sharif",
             "text": ("Frère de l'ancien Premier ministre Nawaz Sharif, déjà chef du gouvernement de 2022 à 2023.", "Brother of former Prime Minister Nawaz Sharif, already head of government from 2022 to 2023."),
             "facts": [(("En fonction depuis", "In office since"), ("4 mars 2024", "4 March 2024"))]},
            {"role": ("Président de la République", "President"), "name": "Asif Ali Zardari", "photo": "Asif Ali Zardari",
             "text": ("Veuf de Benazir Bhutto, déjà président de 2008 à 2013.", "Widower of Benazir Bhutto, already president from 2008 to 2013."),
             "facts": [(("En fonction depuis", "In office since"), ("10 mars 2024", "10 March 2024"))]},
            {"role": ("Chef des forces de défense et de l'armée de terre", "Chief of Defence Forces and Army Chief"), "name": "Asim Munir", "photo": "Asim Munir",
             "text": ("Promu maréchal en mai 2025 après le conflit avec l'Inde.", "Promoted to field marshal in May 2025 after the conflict with India."),
             "facts": []},
            {"role": ("Ancien Premier ministre, détenu", "Former prime minister, detained"), "name": "Imran Khan", "photo": "Imran Khan",
             "text": ("Fondateur du PTI, renversé par une motion de censure en 2022, condamné dans plusieurs affaires qu'il dit politiques.", "PTI founder, ousted by a no-confidence vote in 2022, convicted in several cases he says are political."),
             "facts": [(("En prison depuis", "In prison since"), ("Août 2023", "August 2023"))]},
        ],
        "table": {"h": ("Les derniers Premiers ministres", "Recent prime ministers"), "head": [("Nom", "Name"), ("Période", "Period"), ("Parti", "Party")],
                  "rows": [["Nawaz Sharif", "2013 - 2017", "PML-N"], ["Shahid Khaqan Abbasi", "2017 - 2018", "PML-N"], ["Nasirul Mulk", ("2018 (intérim)", "2018 (caretaker)"), ("Sans", "None")], ["Imran Khan", "2018 - 2022", "PTI"], ["Shehbaz Sharif", "2022 - 2023", "PML-N"], ["Anwaar-ul-Haq Kakar", ("2023 - 2024 (intérim)", "2023 - 2024 (caretaker)"), ("Sans", "None")], ["Shehbaz Sharif", ("depuis 2024", "since 2024"), "PML-N"]]},
        "src": [("Wikipédia, deuxième gouvernement Shehbaz Sharif", "https://en.wikipedia.org/wiki/Second_Shehbaz_Sharif_ministry")],
    },
    "parties": {
        "intro": ("Trois grands partis, chacun ancré dans une province.", "Three big parties, each rooted in a province."),
        "list": [
            (("Ligue musulmane du Pakistan (Nawaz)", "Pakistan Muslim League (Nawaz)"), "PML-N", ("Centre droit, au pouvoir", "Centre-right, in power"), ("Le parti de la famille Sharif, fort au Pendjab.", "The Sharif family's party, strong in Punjab.")),
            (("Parti du peuple pakistanais", "Pakistan Peoples Party"), "PPP", ("Centre gauche, allié", "Centre-left, ally"), ("Le parti des Bhutto, dominant au Sind.", "The Bhuttos' party, dominant in Sindh.")),
            (("Mouvement du Pakistan pour la justice", "Pakistan Tehreek-e-Insaf"), "PTI", ("Populiste, opposition", "Populist, opposition"), ("Le parti d'Imran Khan ; ses candidats ont dû se présenter en indépendants en 2024.", "Imran Khan's party; its candidates had to run as independents in 2024.")),
        ],
        "src": [("Dawn", "https://www.dawn.com/")],
    },
    "elections": {
        "intro": ("Les dernières élections générales.", "The latest general election."),
        "list": [
            {"k": ("Élections générales, 8 février 2024", "General election, 8 February 2024"), "h": ("Les indépendants proches du PTI en tête", "PTI-backed independents come first"),
             "p": ("Privé de son symbole électoral, le PTI soutient des indépendants qui arrivent en tête. La PML-N et le PPP forment une coalition. L'opposition dénonce des fraudes.", "Stripped of its electoral symbol, the PTI backs independents who come first. The PML-N and PPP form a coalition. The opposition alleges rigging."),
             "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2024_Pakistani_general_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("Le sort d'Imran Khan", "Imran Khan's fate"), ("Son parti réclame sa libération ; le gouvernement affirme que la justice est indépendante.", "His party demands his release; the government says the courts are independent.")),
            (("La sécurité", "Security"), ("Attentats du TTP au Khyber Pakhtunkhwa et des séparatistes au Baloutchistan.", "TTP attacks in Khyber Pakhtunkhwa and separatist attacks in Balochistan.")),
            (("L'Inde et l'Afghanistan", "India and Afghanistan"), ("Deux frontières sous tension depuis 2025.", "Two tense borders since 2025.")),
            (("L'économie", "The economy"), ("Programme du FMI de 7 milliards de dollars, inflation et dette élevée.", "A $7 billion IMF programme, inflation and high debt.")),
            (("Le rôle de l'armée", "The army's role"), ("Le 27e amendement renforce le pouvoir du chef militaire, ce que l'opposition critique.", "The 27th Amendment strengthens the military chief's power, which the opposition criticises.")),
        ],
        "src": [("FMI, Pakistan", "https://www.imf.org/en/Countries/PAK")],
    },
    "history": [
        ("1947", ("Partition de l'Inde britannique et indépendance.", "Partition of British India and independence.")),
        ("1971", ("Sécession du Bangladesh.", "Bangladesh secedes.")),
        ("1977", ("Coup d'État du général Zia.", "General Zia's coup.")),
        ("1998", ("Essais nucléaires.", "Nuclear tests.")),
        ("1999", ("Coup d'État du général Musharraf.", "General Musharraf's coup.")),
        ("2007", ("Assassinat de Benazir Bhutto.", "Benazir Bhutto assassinated.")),
        ("2022", ("Imran Khan renversé par une motion de censure.", "Imran Khan ousted by a no-confidence vote.")),
        ("2025", ("Conflit avec l'Inde ; 27e amendement.", "Conflict with India; 27th Amendment.")),
    ],
    "lexicon": [
        (("Establishment", "Establishment"), ("Désigne l'armée et les services de renseignement.", "Refers to the army and the intelligence services.")),
        (("TTP", "TTP"), ("Tehrik-e-Taliban Pakistan, les talibans pakistanais.", "Tehrik-e-Taliban Pakistan, the Pakistani Taliban.")),
        (("ISI", "ISI"), ("Le service de renseignement militaire.", "The military intelligence service.")),
    ],
    "sources": [
        (("Dawn", "Dawn"), "https://www.dawn.com/"),
        (("Commission électorale du Pakistan", "Election Commission of Pakistan"), "https://www.ecp.gov.pk/"),
        (("Arab News Pakistan", "Arab News Pakistan"), "https://www.arabnews.pk/"),
    ],
}
