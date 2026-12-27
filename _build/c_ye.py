"""Archè · Yémen. Vérifié le 12 décembre 2026."""
from common import ISSUES_I, secs
from c_iq import ME

D12 = ("12 décembre 2026", "12 December 2026")

YE = {
    "name": ("Yémen", "Yemen"),
    "date": D12,
    "region": ME,
    "desc": ("La vie politique yéménite en clair : le Conseil présidentiel de direction de Rachad al-Alimi, le gouvernement de Chaya al-Zindani, les Houthis à Sanaa, la guerre relancée en 2026 et les enjeux. Archè, une création Stoicism.",
             "Yemeni politics explained: Rashad al-Alimi's Presidential Leadership Council, Shaya al-Zindani's government, the Houthis in Sanaa, the war reignited in 2026 and the issues. Archè, a Stoicism creation."),
    "flag": ["#ce1126", "#ffffff", "#000000"],
    "lead": ("Le Yémen est divisé depuis 2014. Le gouvernement reconnu par l'ONU, dirigé par un Conseil présidentiel de direction et soutenu par l'Arabie saoudite, siège à Aden. Le mouvement houthi (Ansar Allah), allié de l'Iran, contrôle la capitale Sanaa et le nord-ouest, où vit la majorité de la population. Après l'effondrement du Conseil de transition du Sud en janvier 2026, la guerre a repris : le gouvernement a lancé en octobre l'opération « Aube du Yémen », mais a reconnu fin novembre des revers face aux Houthis.",
             "Yemen has been divided since 2014. The UN-recognised government, led by a Presidential Leadership Council and backed by Saudi Arabia, sits in Aden. The Iran-allied Houthi movement (Ansar Allah) controls the capital Sanaa and the north-west, where most people live. After the collapse of the Southern Transitional Council in January 2026, the war resumed: the government launched Operation \"Dawn of Yemen\" in October, but admitted setbacks against the Houthis in late November."),
    "facts": [
        (("Régime", "System"), ("République en guerre, pouvoir divisé", "Republic at war, divided authority"), ("Constitution de 1991, suspendue de fait", "1991 constitution, suspended in practice")),
        (("Chef de l'État reconnu", "Recognised head of state"), ("Rachad al-Alimi", "Rashad al-Alimi"), ("Président du Conseil présidentiel depuis avril 2022", "Chairman of the Presidential Council since April 2022")),
        (("Premier ministre", "Prime Minister"), ("Chaya Mohsen al-Zindani", "Shaya Mohsen al-Zindani"), ("Depuis janvier 2026 ; aussi ministre des Affaires étrangères", "Since January 2026; also foreign minister")),
        (("Pouvoir houthi (Sanaa)", "Houthi authority (Sanaa)"), ("Abdelmalik al-Houthi", "Abdul-Malik al-Houthi"), ("Chef du mouvement Ansar Allah", "Leader of the Ansar Allah movement")),
        (("Parlement", "Parliament"), ("Chambre des représentants (301)", "House of Representatives (301)"), ("Élue en 2003, divisée entre Aden et Sanaa", "Elected in 2003, split between Aden and Sanaa")),
        (("Capitale", "Capital"), ("Sanaa (aux mains des Houthis)", "Sanaa (held by the Houthis)"), ("Aden, capitale provisoire du gouvernement", "Aden, the government's temporary capital")),
        (("Population", "Population"), ("Environ 40 millions", "About 40 million"), ("Plus de la moitié a besoin d'aide humanitaire (ONU)", "More than half need humanitarian aid (UN)")),
    ],
    "sections": secs("parlement", "partis"),
    "agenda": {
        "next": [
            {"d": ("En cours", "Ongoing"), "h": ("Combats sur plusieurs fronts", "Fighting on several fronts"), "p": ("Marib, Taïz et la côte de la mer Rouge restent disputés ; des appels à restructurer le Conseil présidentiel se multiplient.", "Marib, Taiz and the Red Sea coast remain contested; calls to restructure the Presidential Council are growing.")},
        ],
        "next_src": [("Al Jazeera", "https://www.aljazeera.com/news/2026/12/1/military-setbacks-cloud-future-of-yemens-presidential-leadership-council")],
        "news": [
            {"d": ("26 décembre 2026", "26 December 2026"), "h": ("Une école touchée à Taëz", "School hit in Taiz"), "p": ("Sept civils sont tués dans une école qui abritait des déplacés. Le même jour, un missile houthi intercepté fait deux mortes à Riyad.", "Seven civilians are killed in a school sheltering displaced people. The same day, an intercepted Houthi missile leaves two dead in Riyadh."), "hot": True},
            {"d": ("19 décembre 2026", "19 December 2026"), "h": ("Frappes saoudiennes sur Sanaa", "Saudi strikes on Sanaa"), "p": ("Des frappes aériennes saoudiennes tuent sept personnes à Sanaa, après des attaques houthies contre des centrales électriques du sud de l'Arabie saoudite.", "Saudi air strikes kill seven people in Sanaa, after Houthi attacks on power stations in southern Saudi Arabia."), "hot": True},
            {"d": ("17 décembre 2026", "17 December 2026"), "h": ("Manifestations à Taëz", "Protests in Taiz"), "p": ("Des habitants protestent contre l'échec du gouvernement à briser le siège de la ville par les Houthis ; l'ONU met en garde contre une catastrophe humanitaire.", "Residents protest against the government's failure to break the Houthi siege of the city; the UN warns of a humanitarian catastrophe.")},
            {"d": ("1er décembre 2026", "1 December 2026"), "h": ("Revers militaires", "Military setbacks"), "p": ("Après avoir reconnu des pertes face aux Houthis, le Conseil présidentiel fait face à des appels à se réorganiser.", "Having admitted losses to the Houthis, the Presidential Council faces calls to reorganise."), "hot": True},
            {"d": ("4 octobre 2026", "4 October 2026"), "h": ("Opération « Aube du Yémen »", "Operation \"Dawn of Yemen\""), "p": ("Rachad al-Alimi annonce une contre-offensive soutenue par l'Arabie saoudite pour reprendre les territoires houthis, Sanaa comprise.", "Rashad al-Alimi announces a Saudi-backed counter-offensive to retake Houthi-held territory, including Sanaa.")},
            {"d": ("6 février 2026", "6 February 2026"), "h": ("Nouveau gouvernement", "New government"), "p": ("Le gouvernement de Chaya al-Zindani est formé ; il se réunit à Aden à partir du 19 février.", "Shaya al-Zindani's government is formed; it meets in Aden from 19 February.")},
            {"d": ("9 janvier 2026", "9 January 2026"), "h": ("Dissolution du Conseil de transition du Sud", "Southern Transitional Council dissolved"), "p": ("Après sa percée de décembre 2025 dans le sud et l'est, le mouvement séparatiste recule face aux forces soutenues par Riyad et annonce sa dissolution.", "After its December 2025 push in the south and east, the separatist movement retreats before Riyadh-backed forces and announces its dissolution.")},
        ],
        "src": [("The National, 26 décembre 2026", "https://www.thenationalnews.com/news/mena/2026/12/26/two-women-killed-by-debris-of-houthi-cruise-missile-in-riyadh/"), ("Al Jazeera, 19 décembre 2026", "https://www.aljazeera.com/news/2026/12/19/houthis-claim-strikes-on-saudi-power-stations-urge-port-evacuations"), ("The National, 17 décembre 2026", "https://www.thenationalnews.com/news/mena/2026/12/17/protests-in-yemens-taiz-as-un-warns-of-humanitarian-catastrophe/"), ("Al Jazeera, opération du 4 octobre", "https://www.aljazeera.com/news/2026/10/4/yemens-leader-announces-military-operation-to-retake-houthi-held-territory"), ("Al Jazeera, gouvernement al-Zindani", "https://www.aljazeera.com/news/2026/2/6/new-yemen-government-formed-with-shaya-mohsin-al-zindani-as-prime-minister"), ("IDEA, janvier 2026", "https://www.idea.int/democracytracker/report/yemen/january-2026")],
    },
    "regime": {
        "intro": ("Deux pouvoirs rivaux se disputent le pays.", "Two rival authorities contest the country."),
        "cards": [
            {"k": ("Le Conseil présidentiel de direction", "The Presidential Leadership Council"), "h": ("Exécutif reconnu", "Recognised executive"), "p": ("Créé le 7 avril 2022 à Riyad pour remplacer le président Hadi, il réunit huit membres issus des forces anti-houthies.", "Created on 7 April 2022 in Riyadh to replace President Hadi, it brings together eight members from the anti-Houthi forces.")},
            {"k": ("Le gouvernement", "The government"), "h": ("Siège à Aden", "Based in Aden"), "p": ("Nommé par le Conseil présidentiel, il dépend largement de l'aide saoudienne.", "Appointed by the Presidential Council, it relies heavily on Saudi aid.")},
            {"k": ("Les Houthis", "The Houthis"), "h": ("Pouvoir de fait à Sanaa", "De facto power in Sanaa"), "p": ("Le mouvement Ansar Allah gouverne le nord par un Conseil politique suprême présidé par Mahdi al-Machat. Il n'est reconnu par aucun État membre de l'ONU.", "The Ansar Allah movement governs the north through a Supreme Political Council chaired by Mahdi al-Mashat. No UN member state recognises it.")},
            {"k": ("Le Parlement", "Parliament"), "h": ("Élu en 2003", "Elected in 2003"), "p": ("Aucune élection n'a pu avoir lieu depuis ; les députés se sont divisés entre les deux camps. Celui d'Aden a désigné les Houthis comme organisation terroriste.", "No election has been possible since; members have split between the two camps. The Aden-aligned chamber has designated the Houthis a terrorist organisation.")},
        ],
        "callout": ("Les partis existent (Congrès général du peuple, Al-Islah, Parti socialiste yéménite), mais la guerre a remplacé la compétition électorale.", "Parties exist (General People's Congress, Al-Islah, Yemeni Socialist Party), but war has replaced electoral competition."),
        "src": [("Wikipédia, Conseil présidentiel de direction", "https://en.wikipedia.org/wiki/Presidential_Leadership_Council"), ("Wikipédia, guerre civile yéménite", "https://en.wikipedia.org/wiki/Yemeni_civil_war_(2014%E2%80%93present)")],
    },
    "gov": {
        "intro": ("Les principales fonctions au 12 décembre 2026.", "The main offices on 12 December 2026."),
        "people": [
            {"role": ("Président du Conseil présidentiel de direction", "Chairman of the Presidential Leadership Council"), "name": "Rachad al-Alimi", "photo": "Rachad al-Alimi",
             "text": ("Ancien ministre de l'Intérieur, il dirige l'exécutif reconnu depuis le départ d'Abd Rabbo Mansour Hadi.", "A former interior minister, he has led the recognised executive since Abd Rabbuh Mansur Hadi stepped aside."),
             "facts": [(("En fonction depuis", "In office since"), ("7 avril 2022", "7 April 2022"))]},
            {"role": ("Premier ministre et ministre des Affaires étrangères", "Prime Minister and Foreign Minister"), "name": "Chaya Mohsen al-Zindani", "photo": "Chaya Mohsen al-Zindani",
             "text": ("Diplomate de carrière, il a remplacé Salem ben Breik.", "A career diplomat, he replaced Salem bin Breik."),
             "facts": [(("En fonction depuis", "In office since"), ("Janvier 2026", "January 2026"))]},
            {"role": ("Chef du mouvement houthi", "Leader of the Houthi movement"), "name": "Abdelmalik al-Houthi", "photo": "Abdelmalik al-Houthi",
             "text": ("Il dirige Ansar Allah depuis la mort de son frère Hussein en 2004.", "He has led Ansar Allah since his brother Hussein was killed in 2004."),
             "facts": [(("À la tête du mouvement depuis", "Leading the movement since"), ("2004", "2004"))]},
        ],
        "src": [("Al Jazeera, nouveau Premier ministre", "https://www.aljazeera.com/news/2026/1/16/yemens-saudi-backed-government-appoints-new-prime-minister-2")],
    },
    "elections": {
        "intro": ("Les derniers scrutins nationaux remontent à avant la guerre.", "The last national votes predate the war."),
        "list": [
            {"k": ("Présidentielle, 21 février 2012", "Presidential, 21 February 2012"), "h": ("Abd Rabbo Mansour Hadi, candidat unique", "Abd Rabbuh Mansur Hadi, sole candidate"),
             "p": ("Scrutin de transition après le départ d'Ali Abdallah Saleh.", "A transitional vote after Ali Abdullah Saleh stepped down."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2012_Yemeni_presidential_election")]},
            {"k": ("Législatives, 27 avril 2003", "Parliamentary, 27 April 2003"), "h": ("Le Congrès général du peuple largement en tête", "The General People's Congress far ahead"),
             "p": ("Le dernier Parlement élu siège encore, faute de nouvelles élections.", "The last elected parliament still sits, for lack of new elections."), "src": [("Wikipédia", "https://en.wikipedia.org/wiki/2003_Yemeni_parliamentary_election")]},
        ],
    },
    "issues": {
        "intro": ISSUES_I,
        "list": [
            (("La guerre", "The war"), ("Reprise des combats en 2026 après plusieurs années de trêve relative.", "Fighting resumed in 2026 after several years of relative truce.")),
            (("La crise humanitaire", "The humanitarian crisis"), ("L'une des plus graves du monde selon l'ONU : faim, choléra, effondrement de la monnaie.", "One of the world's worst according to the UN: hunger, cholera, a collapsing currency.")),
            (("La mer Rouge", "The Red Sea"), ("Les attaques houthies contre la navigation depuis 2023 ont entraîné des frappes américaines et israéliennes.", "Houthi attacks on shipping since 2023 have drawn US and Israeli strikes.")),
            (("Le personnel de l'ONU", "UN staff"), ("Les Houthis détiennent des employés des Nations unies et d'ONG.", "The Houthis are holding UN and NGO employees.")),
            (("La question du Sud", "The southern question"), ("Le séparatisme sudiste reste vivace malgré la dissolution du Conseil de transition du Sud.", "Southern separatism remains alive despite the Southern Transitional Council's dissolution.")),
        ],
        "src": [("OCHA Yémen", "https://www.unocha.org/yemen"), ("Asharq Al-Awsat", "https://english.aawsat.com/node/5304650")],
    },
    "history": [
        ("1990", ("Unification du Yémen du Nord et du Yémen du Sud.", "Unification of North and South Yemen.")),
        ("1994", ("Guerre civile : tentative de sécession du Sud écrasée.", "Civil war: a southern secession attempt crushed.")),
        ("2012", ("Ali Abdallah Saleh quitte le pouvoir après le Printemps arabe.", "Ali Abdullah Saleh leaves power after the Arab Spring.")),
        ("2014", ("Les Houthis prennent Sanaa.", "The Houthis seize Sanaa.")),
        ("2015", ("Intervention de la coalition menée par l'Arabie saoudite.", "Saudi-led coalition intervenes.")),
        ("2022", ("Trêve de l'ONU et création du Conseil présidentiel.", "UN truce and creation of the Presidential Council.")),
        ("2026", ("Fin du Conseil de transition du Sud, reprise de la guerre contre les Houthis.", "End of the Southern Transitional Council, war against the Houthis resumes.")),
    ],
    "lexicon": [
        (("Ansar Allah", "Ansar Allah"), ("« Partisans de Dieu » : nom officiel du mouvement houthi.", "\"Supporters of God\": the Houthi movement's official name.")),
        (("Conseil de transition du Sud", "Southern Transitional Council"), ("Mouvement séparatiste du Sud, soutenu par les Émirats, dissous en janvier 2026.", "UAE-backed southern separatist movement, dissolved in January 2026.")),
        (("Al-Islah", "Al-Islah"), ("Parti islamiste sunnite, allié du gouvernement reconnu.", "Sunni Islamist party, allied to the recognised government.")),
    ],
    "sources": [
        (("Agence de presse Saba (gouvernement)", "Saba news agency (government)"), "https://www.sabanew.net/"),
        (("Envoyé spécial de l'ONU pour le Yémen", "UN Special Envoy for Yemen"), "https://osesgy.unmissions.org/"),
        (("Al Jazeera, Yémen", "Al Jazeera, Yemen"), "https://www.aljazeera.com/where/yemen/"),
    ],
}
