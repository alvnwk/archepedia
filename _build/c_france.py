"""Archè · fiche France : en-tête, dates à venir et actualité (FR, EN).
Le reste de la fiche (régime, gouvernement, Parlement interactif, partis, élections, 2027, enjeux,
territoires, contre-pouvoirs, histoire, lexique, sources) est dans _build/france/corps.fr.html et corps.en.html."""

FRANCE = {'interactive': True,
 'body': 'france',
 'name': ('France', 'France'),
 'region': ('Europe', 'Europe'),
 'flag': ['#2b4fa3', '#f3efe6', '#d23b3b'],
 'desc': ('La vie politique française en détail : prochaines échéances, actualité, Ve République, gouvernement, Assemblée nationale et Sénat, partis, résultats électoraux, présidentielle 2027. '
          'Archè, une création Stoicism.',
          'French politics in detail: upcoming dates, latest news, the Fifth Republic, the government, the National Assembly and the Senate, parties, election results, the 2027 presidential '
          'election. Archè, a Stoicism creation.'),
 'lead': ("Une république semi-présidentielle : un président élu directement par les Français, un gouvernement responsable devant les députés. Depuis 2024, aucune majorité à l'Assemblée nationale, "
          'et une présidentielle ouverte en avril 2027.',
          'A semi-presidential republic: a president elected directly by the people, and a government answerable to the members of the National Assembly. Since 2024 no camp has held a majority in '
          'the Assembly, and the April 2027 presidential election is wide open.'),
 'facts': [(('Régime', 'System'), ('Ve République', 'Fifth Republic'), ('République semi-présidentielle', 'Semi-presidential republic')),
           (('Constitution', 'Constitution'), ('4 octobre 1958', '4 October 1958'), ('Dernière révision en mars 2024', 'Last amended in March 2024')),
           (('Président de la République', 'President of the Republic'), ('Emmanuel Macron', 'Emmanuel Macron'), ("Depuis 2017, mandat jusqu'au 13 mai 2027", 'Since 2017, term ends 13 May 2027')),
           (('Premier ministre', 'Prime Minister'), ('Sébastien Lecornu', 'Sébastien Lecornu'), ('Depuis le 9 septembre 2025', 'Since 9 September 2025')),
           (('Parlement', 'Parliament'), ('577 députés, 348 sénateurs', '577 deputies, 348 senators'), ("Aucune majorité absolue à l'Assemblée", 'No absolute majority in the Assembly')),
           (('Prochaine présidentielle', 'Next presidential election'), ('18 avril et 2 mai 2027', '18 April and 2 May 2027'), ('Dates prévues', 'Planned dates')),
           (('Capitale', 'Capital'), ('Paris', 'Paris'), ('Siège des institutions', 'Seat of the institutions')),
           (('Dans le monde', 'In the world'),
            ("Membre fondateur de l'UE", 'Founding member of the EU'),
            ("Membre permanent du Conseil de sécurité de l'ONU", 'Permanent member of the UN Security Council'))],
 'sections': [('agenda', ('Dates et actualités', 'Dates and news')),
              ('regime', ('Le régime', 'The system')),
              ('gouvernent', ('Qui gouverne', 'Who governs')),
              ('parlement', ('Parlement', 'Parliament')),
              ('partis', ('Partis', 'Parties')),
              ('elections', ('Élections', 'Elections')),
              ('y2027', ('Présidentielle 2027', '2027 election')),
              ('enjeux', ('Enjeux', 'Issues')),
              ('territoires', ('Territoires', 'Territories')),
              ('contrepouvoirs', ('Contre-pouvoirs', 'Checks and balances')),
              ('histoire', ('Histoire', 'History')),
              ('lexique', ('Lexique', 'Glossary')),
              ('sources', ('Sources', 'Sources'))],
 'own_titles': False,
 'date': ('20 décembre 2026', '20 December 2026'),
 'agenda': {'next': [{'d': ('Début 2027', 'Early 2027'),
                      'h': ('Parrainages', 'Sponsorships'),
                      'p': ("Les candidats à la présidentielle doivent réunir 500 signatures d'élus, publiées par le Conseil constitutionnel.",
                            'Presidential candidates must gather 500 signatures from elected officials, published by the Constitutional Council.')},
                     {'d': ('Mars 2027', 'March 2027'),
                      'h': ('Liste officielle des candidats', 'Official list of candidates'),
                      'p': ('Arrêtée par le Conseil constitutionnel quelques semaines avant le premier tour.', 'Set by the Constitutional Council a few weeks before the first round.')},
                     {'d': ('18 avril 2027', '18 April 2027'),
                      'h': ('Présidentielle, premier tour', 'Presidential election, first round'),
                      'p': ('Emmanuel Macron ne peut pas se représenter.', 'Emmanuel Macron cannot run again.'),
                      'hot': True},
                     {'d': ('2 mai 2027', '2 May 2027'),
                      'h': ('Présidentielle, second tour', 'Presidential election, second round'),
                      'p': ('Entre les deux candidats arrivés en tête.', 'Between the two leading candidates.'),
                      'hot': True},
                     {'d': ('13 mai 2027', '13 May 2027'),
                      'h': ("Fin du mandat d'Emmanuel Macron", "End of Emmanuel Macron's term"),
                      'p': ('Passation de pouvoir avec le nouveau président.', 'Handover to the new president.')},
                     {'d': ('Après mai 2027', 'After May 2027'),
                      'h': ('Dissolution possible', 'Possible dissolution'),
                      'p': ("Le nouveau président pourra dissoudre l'Assemblée pour chercher une majorité.", 'The new president may dissolve the Assembly to seek a majority.')},
                     {'d': ('Mars 2028', 'March 2028'),
                      'h': ('Régionales et départementales', 'Regional and departmental elections'),
                      'p': ('Les conseils élus en 2021 arrivent au terme de leur mandat de six ans.', 'The councils elected in 2021 reach the end of their six-year term.')},
                     {'d': ('2029', '2029'),
                      'h': ('Européennes, sénatoriales, législatives', 'European, Senate and legislative elections'),
                      'p': ('Les législatives au plus tard, sauf dissolution.', 'Legislative elections at the latest, barring a dissolution.')}],
            'news': [{'d': ('30 décembre 2026', '30 December 2026'),
                      'h': ("Le budget de l'État validé pour l'essentiel", 'State budget largely upheld'),
                      'p': ("Saisi notamment par le Premier ministre et par des parlementaires de plusieurs groupes, le Conseil constitutionnel valide l'essentiel de la loi de finances pour 2027. Il censure, en tout ou partie, sept articles pour des raisons de procédure et une partie d'un huitième, sur les aides au logement et la prime d'activité. La loi est promulguée le jour même.",
                            'Asked to rule by the Prime Minister and by lawmakers from several groups, among others, the Constitutional Council upholds most of the 2027 Finance Act. It strikes down provisions in seven articles on procedural grounds and part of an eighth, on housing aid and the in-work benefit. The law is promulgated the same day.'),
                      'hot': True},
                     {'d': ('18 décembre 2026', '18 December 2026'),
                      'h': ('Les budgets 2027 définitivement adoptés', '2027 budgets definitively adopted'),
                      'p': ("Les dernières motions de censure de la gauche, déposées contre les deux ultimes 49.3, sont rejetées : les budgets de l'État et de la Sécurité sociale pour 2027 sont définitivement adoptés. En deux semaines, Sébastien Lecornu a utilisé le 49.3 sept fois et quatorze motions de censure ont été rejetées ; les deux textes n'ont jamais été approuvés par un vote dans leur version finale.",
                            'The left\'s last motions of no confidence, tabled against the two final uses of Article 49.3, are rejected: the 2027 state and social security budgets are definitively adopted. In two weeks, Sébastien Lecornu used Article 49.3 seven times and fourteen motions of no confidence were rejected; neither text was ever approved by a vote in its final form.'),
                      'hot': True},
                     {'d': ('16 décembre 2026', '16 December 2026'),
                      'h': ('Censure rejetée sur les dépenses', 'No-confidence motions on spending rejected'),
                      'p': ("Les quatre motions de censure déposées par la gauche contre les 49.3 du 14 décembre sur les parties « dépenses » sont rejetées : aucune n'atteint les 288 voix nécessaires. Les budgets de la Sécurité sociale et de l'État pour 2027 sont donc considérés comme adoptés en nouvelle lecture à l'Assemblée. Depuis le 8 décembre, le gouvernement a engagé cinq fois sa responsabilité et survécu à dix motions de censure.",
                            'The four motions of no confidence tabled by the left against the 14 December uses of Article 49.3 on the "spending" parts are rejected: none reaches the 288 votes required. The 2027 social security and state budgets are therefore deemed adopted at their new reading in the Assembly. Since 8 December, the government has staked its survival five times and survived ten motions of no confidence.'),
                      },
                     {'d': ('14 décembre 2026', '14 December 2026'),
                      'h': ('Quatrième 49.3, sur les dépenses', 'A fourth 49.3, on spending'),
                      'p': ("Les quatre motions de censure déposées par la gauche contre les 49.3 du 11 décembre sont rejetées, sans les voix du RN : les parties « recettes » du budget de la Sécurité sociale et du budget de l'État sont considérées comme adoptées. Sébastien Lecornu engage aussitôt un quatrième 49.3, sur la partie « dépenses » du budget de la Sécurité sociale ; selon LCP, un autre suit sur les dépenses du budget de l'État.",
                            'The four motions of no confidence tabled by the left against the 11 December uses of Article 49.3 are rejected, without the RN\'s votes: the "revenue" parts of the social security and state budgets are deemed adopted. Sébastien Lecornu immediately triggers a fourth 49.3, on the "spending" part of the social security budget; according to LCP, another follows on the spending part of the state budget.')},
                     {'d': ('11 décembre 2026', '11 December 2026'),
                      'h': ("Troisième 49.3, sur le budget de l'État", "A third 49.3, on the state budget"),
                      'p': ("Dans l'après-midi, Sébastien Lecornu engage une troisième fois la responsabilité du gouvernement, cette fois sur la partie « recettes » du budget de l'État pour 2027. La gauche dépose deux nouvelles motions de censure : l'une des socialistes, l'autre de La France insoumise avec les écologistes et les communistes.",
                            'In the afternoon, Sébastien Lecornu stakes the government\'s survival for a third time, this time on the "revenue" part of the 2027 state budget. The left tables two new motions of no confidence: one from the Socialists, the other from La France insoumise with the Greens and the Communists.')},
                     {'d': ('11 décembre 2026', '11 December 2026'),
                      'h': ('Censure rejetée, nouveau 49.3', 'No-confidence motions rejected, a second 49.3'),
                      'p': ("Les deux motions de censure sont rejetées : celle de La France insoumise, des écologistes et des communistes obtient 125 voix, celle des socialistes 172, loin des 288 nécessaires. Le RN ne les a pas votées. La première partie du budget de la Sécurité sociale est considérée comme adoptée, et Sébastien Lecornu engage aussitôt un deuxième 49.3, sur la partie « recettes ».",
                            'Both motions of no confidence are rejected: the one from La France insoumise, the Greens and the Communists wins 125 votes, the Socialists\' 172, far short of the 288 required. The RN did not vote for them. The first part of the social security budget is deemed adopted, and Sébastien Lecornu immediately triggers a second 49.3, on the "revenue" part.')},
                     {'d': ('8 décembre 2026', '8 December 2026'),
                      'h': ('Sébastien Lecornu déclenche le 49.3', 'Sébastien Lecornu triggers Article 49.3'),
                      'p': ('Le Premier ministre engage la responsabilité du gouvernement sur la première partie du budget de la Sécurité sociale. La gauche dépose une motion de censure ; le RN '
                            "laisse entendre qu'il ne la votera pas.",
                            "The Prime Minister stakes the government's survival on the first part of the social security budget. The left tables a motion of no confidence; the RN suggests it will "
                            'not back it.')},
                     {'d': ('1er au 4 décembre 2026', '1 to 4 December 2026'),
                      'h': ('Budget 2027 : vers un passage en force ?', '2027 budget: heading for a forced vote?'),
                      'p': ("Sébastien Lecornu demande 54 milliards d'euros d'économies pour tenir un déficit de 5 % en 2027. Le Sénat a adopté la partie « recettes » ; faute de compromis, le "
                            "Premier ministre se dit prêt à utiliser le 49.3 et a saisi le Conseil d'État pour préparer une loi spéciale en cas d'absence de budget.",
                            'Sébastien Lecornu is asking for €54 billion in savings to keep the deficit at 5% in 2027. The Senate has adopted the "revenue" part; without a compromise, the Prime '
                            'Minister says he is ready to use Article 49.3 and has asked the Council of State to prepare a special law in case there is no budget.')},
                     {'d': ('4 décembre 2026', '4 December 2026'),
                      'h': ("Débat présidentiel sur l'intelligence artificielle", 'Presidential debate on artificial intelligence'),
                      'p': ("BFMTV réunit cinq candidats : Raphaël Glucksmann, Marine Le Pen, Bruno Retailleau, Gabriel Attal et Édouard Philippe. C'est le troisième débat de la campagne, après ceux "
                            'du 27 août (MEDEF, LCI) et du 16 novembre (TF1, LCI, Restos du cœur).',
                            'BFMTV brings together five candidates: Raphaël Glucksmann, Marine Le Pen, Bruno Retailleau, Gabriel Attal and Édouard Philippe. It is the third debate of the campaign, '
                            'after those of 27 August (MEDEF, LCI) and 16 November (TF1, LCI, Restos du cœur).')},
                     {'d': ('7 novembre 2026', '7 November 2026'),
                      'h': ('Ajustement du gouvernement', 'Government reshuffle'),
                      'p': ("Arnaud Viala devient ministre délégué chargé de la Ruralité. Mathieu Lefèvre assure l'intérim de porte-parole du gouvernement pendant le congé maternité de Maud Bregeon.",
                            "Arnaud Viala becomes junior minister for Rural Affairs. Mathieu Lefèvre stands in as government spokesperson during Maud Bregeon's maternity leave.")},
                     {'d': ('Depuis septembre et octobre 2026', 'Since September and October 2026'),
                      'h': ('Mobilisations sociales', 'Social protests'),
                      'p': ("Un mouvement lycéen et étudiant démarre à la rentrée, suivi d'une mobilisation contre la vie chère à partir des manifestations du 17 octobre.",
                            'A school and student movement began at the start of the academic year, followed by protests over the cost of living from the demonstrations of 17 October.')},
                     {'d': ('27 septembre 2026', '27 September 2026'),
                      'h': ('Sénatoriales : la droite et le centre gardent la main', 'Senate elections: the right and centre stay in control'),
                      'p': ("La moitié du Sénat est renouvelée. Gérard Larcher est réélu président avec 203 voix. Le RN et l'UDR forment pour la première fois un groupe au Sénat (Union nationale "
                            "pour les territoires) ; l'Union centriste devient la deuxième force.",
                            'Half of the Senate is renewed. Gérard Larcher is re-elected president with 203 votes. The RN and the UDR form a group in the Senate for the first time (Union nationale '
                            'pour les territoires); the Centrist Union becomes the second force.')},
                     {'d': ('7 juillet 2026', '7 July 2026'),
                      'h': ('Marine Le Pen condamnée en appel, mais éligible', 'Marine Le Pen convicted on appeal, but eligible'),
                      'p': ("Dans l'affaire des assistants parlementaires européens du FN, la cour d'appel de Paris la condamne à 3 ans de prison dont 2 avec sursis et à 45 mois d'inéligibilité dont "
                            '30 avec sursis. La partie ferme ayant déjà été exécutée, elle peut se présenter en 2027. Elle a formé un pourvoi en cassation.',
                            "In the case of the FN's European parliamentary assistants, the Paris Court of Appeal sentences her to 3 years in prison, 2 of them suspended, and 45 months of "
                            'ineligibility, 30 of them suspended. As the non-suspended part has already been served, she can run in 2027. She has appealed to the Court of Cassation.')},
                     {'d': ('15 et 22 mars 2026', '15 and 22 March 2026'),
                      'h': ('Municipales', 'Municipal elections'),
                      'p': ('La gauche conserve Paris (Emmanuel Grégoire succède à Anne Hidalgo), Marseille et Lyon. Le RN et ses alliés progressent, avec notamment Nice et Perpignan ; Les '
                            'Écologistes reculent.',
                            'The left keeps Paris (Emmanuel Grégoire succeeds Anne Hidalgo), Marseille and Lyon. The RN and its allies gain ground, notably in Nice and Perpignan; Les Écologistes '
                            'lose ground.')}],
            'next_src_html': ('Dates de 2027 : prévues, à confirmer par décret. Sources : franceinfo, Wikipédia, Code électoral.',
                              '2027 dates: planned, to be confirmed by decree. Sources: franceinfo, Wikipedia, Electoral Code.'),
            'src_html': ('Sources : <a href="https://www.conseil-constitutionnel.fr/actualites/la-decision-en-bref-decision-n-2026-919-dc-du-30-decembre-2026" target="_blank" rel="noopener">Conseil constitutionnel, 30 décembre 2026</a>, <a href="https://www.ici.fr/infos/politique/les-budgets-de-la-secu-et-de-l-etat-pour-2027-definitivement-adopte-apres-le-rejet-des-motions-de-censure-par-les-deputes-9675460" target="_blank" rel="noopener">ICI, 18 décembre 2026</a>, <a href="https://www.publicsenat.fr/actualites/politique/budget-2027-les-mesures-que-les-senateurs-sappretent-a-contester-devant-le-conseil-constitutionnel" target="_blank" rel="noopener">Public Sénat, saisine du Conseil constitutionnel</a>, <a href="https://nosparlementaires.fr/actualites/budget-2027-calendrier-assemblee-cinq-semaines" target="_blank" rel="noopener">NosParlementaires, calendrier du budget</a>, <a href="https://www.rcf.fr/articles/actualite/projet-de-loi-de-finance-2027-vers-un-budget-accepte-avant-la-fin-de-lannee" target="_blank" rel="noopener">RCF, 15 décembre</a>, <a href="https://lcp.fr/actualites/budget-2027-les-quatre-motions-de-censure-de-gauche-repoussees-deux-nouveaux-493" target="_blank" rel="noopener">LCP, 14 décembre</a>, <a href="https://www.franceinfo.fr/economie/budget/direct-budget-2027-sebastien-lecornu-doit-affronter-quatre-motions-de-censure-de-la-gauche-lundi_8328189.html" target="_blank" rel="noopener">franceinfo, 14 décembre</a>, <a href="https://www.ouest-france.fr/elections/presidentielle/direct-budget-sebastien-lecornu-engage-sa-responsabilite-avec-un-nouveau-49-3-une-motion-de-censure-deposee-par-la-gauche-3a2a244b-3215-43e7-a137-c7b0f21eb158" target="_blank" rel="noopener">Ouest-France</a>, <a href="https://lcp.fr/actualites/budget-de-la-securite-sociale-les-motions-de-censure-de-gauche-rejetees-par-l-assemblee" target="_blank" rel="noopener">LCP</a>, <a href="https://www.franceinfo.fr/politique/direct-budget-les-deux-motions-de-censure-contre-le-gouvernement-lecornu-examinees-a-9-heures-a-l-assemblee-nationale_8324550.html" target="_blank" rel="noopener">franceinfo, 11 décembre</a>, <a href="https://www.ouest-france.fr/elections/presidentielle/direct-budget-les-deux-motions-de-censure-rejetees-sebastien-lecornu-engage-sa-responsabilite-avec-un-nouveau-49-3-3a2a244b-3215-43e7-a137-c7b0f21eb158" target="_blank" rel="noopener">Ouest-France, 11 décembre</a>, <a '
                         'href="https://www.franceinfo.fr/politique/gouvernement-de-sebastien-lecornu/sebastien-lecornu-souhaite-une-adoption-du-budget-2027-avant-noel-et-affirme-ne-pas-exclure-le-recours-au-49-3_8310135.html" '
                         'target="_blank" rel="noopener">franceinfo</a>, <a '
                         'href="https://www.ouest-france.fr/economie/budget-collectivites-etat/budget-2027-face-a-limpasse-sebastien-lecornu-se-dit-desormais-pret-a-utiliser-le-49-3-et-risquer-une-censure-avant-la-presidentielle-bfe51d9e-ee1c-11f1-a017-cdc15e202018" '
                         'target="_blank" rel="noopener">Ouest-France</a>, <a href="https://www.cours-appel.justice.fr/sites/default/files/2026-07/20260707%20-%20CA%20Paris%20-%20CP.pdf" '
                         'target="_blank" rel="noopener">communiqué de la cour d\'appel de Paris</a>, <a '
                         'href="https://www.publicsenat.fr/actualites/politique/en-direct-elections-senatoriales-2026-suivez-tous-les-resultats-les-enjeux-les-reactions-politiques" target="_blank" '
                         'rel="noopener">Public Sénat</a>, Wikipédia (<a href="https://fr.wikipedia.org/wiki/Gouvernement_Lecornu_II" target="_blank" rel="noopener">gouvernement Lecornu II</a>, <a '
                         'href="https://fr.wikipedia.org/wiki/%C3%89lection_pr%C3%A9sidentielle_fran%C3%A7aise_de_2027" target="_blank" rel="noopener">présidentielle 2027</a>, <a '
                         'href="https://fr.wikipedia.org/wiki/%C3%89lections_municipales_fran%C3%A7aises_de_2026" target="_blank" rel="noopener">municipales 2026</a>). Consultés le 20 décembre 2026.',
                         'Sources: <a href="https://www.conseil-constitutionnel.fr/actualites/la-decision-en-bref-decision-n-2026-919-dc-du-30-decembre-2026" target="_blank" rel="noopener">Constitutional Council, 30 December 2026</a>, <a href="https://www.ici.fr/infos/politique/les-budgets-de-la-secu-et-de-l-etat-pour-2027-definitivement-adopte-apres-le-rejet-des-motions-de-censure-par-les-deputes-9675460" target="_blank" rel="noopener">ICI, 18 December 2026</a>, <a href="https://www.publicsenat.fr/actualites/politique/budget-2027-les-mesures-que-les-senateurs-sappretent-a-contester-devant-le-conseil-constitutionnel" target="_blank" rel="noopener">Public Sénat, referral to the Constitutional Council</a>, <a href="https://nosparlementaires.fr/actualites/budget-2027-calendrier-assemblee-cinq-semaines" target="_blank" rel="noopener">NosParlementaires, budget calendar</a>, <a href="https://www.rcf.fr/articles/actualite/projet-de-loi-de-finance-2027-vers-un-budget-accepte-avant-la-fin-de-lannee" target="_blank" rel="noopener">RCF, 15 December</a>, <a href="https://lcp.fr/actualites/budget-2027-les-quatre-motions-de-censure-de-gauche-repoussees-deux-nouveaux-493" target="_blank" rel="noopener">LCP, 14 December</a>, <a href="https://www.franceinfo.fr/economie/budget/direct-budget-2027-sebastien-lecornu-doit-affronter-quatre-motions-de-censure-de-la-gauche-lundi_8328189.html" target="_blank" rel="noopener">franceinfo, 14 December</a>, <a href="https://www.ouest-france.fr/elections/presidentielle/direct-budget-sebastien-lecornu-engage-sa-responsabilite-avec-un-nouveau-49-3-une-motion-de-censure-deposee-par-la-gauche-3a2a244b-3215-43e7-a137-c7b0f21eb158" target="_blank" rel="noopener">Ouest-France</a>, <a href="https://lcp.fr/actualites/budget-de-la-securite-sociale-les-motions-de-censure-de-gauche-rejetees-par-l-assemblee" target="_blank" rel="noopener">LCP</a>, <a href="https://www.franceinfo.fr/politique/direct-budget-les-deux-motions-de-censure-contre-le-gouvernement-lecornu-examinees-a-9-heures-a-l-assemblee-nationale_8324550.html" target="_blank" rel="noopener">franceinfo, 11 December</a>, <a href="https://www.ouest-france.fr/elections/presidentielle/direct-budget-les-deux-motions-de-censure-rejetees-sebastien-lecornu-engage-sa-responsabilite-avec-un-nouveau-49-3-3a2a244b-3215-43e7-a137-c7b0f21eb158" target="_blank" rel="noopener">Ouest-France, 11 December</a>, <a '
                         'href="https://www.franceinfo.fr/politique/gouvernement-de-sebastien-lecornu/sebastien-lecornu-souhaite-une-adoption-du-budget-2027-avant-noel-et-affirme-ne-pas-exclure-le-recours-au-49-3_8310135.html" '
                         'target="_blank" rel="noopener">franceinfo</a>, <a '
                         'href="https://www.ouest-france.fr/economie/budget-collectivites-etat/budget-2027-face-a-limpasse-sebastien-lecornu-se-dit-desormais-pret-a-utiliser-le-49-3-et-risquer-une-censure-avant-la-presidentielle-bfe51d9e-ee1c-11f1-a017-cdc15e202018" '
                         'target="_blank" rel="noopener">Ouest-France</a>, <a href="https://www.cours-appel.justice.fr/sites/default/files/2026-07/20260707%20-%20CA%20Paris%20-%20CP.pdf" '
                         'target="_blank" rel="noopener">Paris Court of Appeal press release</a>, <a '
                         'href="https://www.publicsenat.fr/actualites/politique/en-direct-elections-senatoriales-2026-suivez-tous-les-resultats-les-enjeux-les-reactions-politiques" target="_blank" '
                         'rel="noopener">Public Sénat</a>, Wikipedia (<a href="https://fr.wikipedia.org/wiki/Gouvernement_Lecornu_II" target="_blank" rel="noopener">Lecornu II government</a>, <a '
                         'href="https://fr.wikipedia.org/wiki/%C3%89lection_pr%C3%A9sidentielle_fran%C3%A7aise_de_2027" target="_blank" rel="noopener">2027 presidential election</a>, <a '
                         'href="https://fr.wikipedia.org/wiki/%C3%89lections_municipales_fran%C3%A7aises_de_2026" target="_blank" rel="noopener">2026 municipal elections</a>), in French. Accessed on '
                         '11 December 2026.')}}
