"""Page Cours : textes fondamentaux, grandes décisions, constitutions françaises, grands auteurs.

Chaque entrée est bilingue (FR, EN). Les liens « texte » pointent vers une source officielle ;
les sources de vérification sont listées en bas de chaque section.
"""

_CC = "https://www.conseil-constitutionnel.fr"

# Étiquettes des textes fondamentaux (filtre de la page), dans l'ordre d'affichage.
TAGS = [("france", ("France", "France")), ("usa", ("États-Unis", "United States")), ("germany", ("Allemagne", "Germany")), ("europe", ("Europe", "Europe"))]

# (titre, date, résumé, (libellé du lien, adresse), étiquette)
TEXTS = [
    (("Déclaration des droits de l'homme et du citoyen", "Declaration of the Rights of Man and of the Citizen"),
     ("26 août 1789", "26 August 1789"),
     ("Adoptée par l'Assemblée nationale constituante au début de la Révolution. Elle proclame des droits « naturels, inaliénables et sacrés » et fait aujourd'hui partie du bloc de constitutionnalité français.",
      "Adopted by the National Constituent Assembly at the start of the Revolution. It proclaims \"natural, inalienable and sacred\" rights and is now part of the French constitutional bloc."),
     (("Conseil constitutionnel", "French Constitutional Council"), _CC + "/le-bloc-de-constitutionnalite/declaration-des-droits-de-l-homme-et-du-citoyen-de-1789"), "france"),
    (("Préambule de la Constitution de 1946", "Preamble to the 1946 Constitution"),
     ("27 octobre 1946", "27 October 1946"),
     ("Il ajoute les droits économiques et sociaux : droit de grève, liberté syndicale, égalité entre les femmes et les hommes, droit à la protection de la santé. Il reste en vigueur sous la Ve République.",
      "It adds economic and social rights: the right to strike, trade union freedom, equality between women and men, the right to health protection. It remains in force under the Fifth Republic."),
     (("Conseil constitutionnel", "French Constitutional Council"), _CC + "/le-bloc-de-constitutionnalite/preambule-de-la-constitution-du-27-octobre-1946"), "france"),
    (("Constitution de la Ve République", "Constitution of the Fifth Republic"),
     ("4 octobre 1958", "4 October 1958"),
     ("Approuvée par référendum le 28 septembre 1958, elle organise les pouvoirs en France : président de la République, gouvernement, Parlement, Conseil constitutionnel.",
      "Approved by referendum on 28 September 1958, it organises power in France: President of the Republic, government, Parliament, Constitutional Council."),
     (("Conseil constitutionnel", "French Constitutional Council"), _CC + "/le-bloc-de-constitutionnalite/texte-integral-de-la-constitution-du-4-octobre-1958-en-vigueur"), "france"),
    (("Charte de l'environnement", "Charter for the Environment"),
     ("2004, intégrée en 2005", "2004, incorporated in 2005"),
     ("Ajoutée au préambule de la Constitution par une révision de 2005. Elle reconnaît le droit de vivre dans un environnement équilibré et respectueux de la santé.",
      "Added to the preamble of the Constitution by a 2005 amendment. It recognises the right to live in a balanced environment that respects health."),
     (("Conseil constitutionnel", "French Constitutional Council"), _CC + "/le-bloc-de-constitutionnalite/charte-de-l-environnement-de-2004"), "france"),
    (("Constitution des États-Unis", "Constitution of the United States"),
     ("17 septembre 1787", "17 September 1787"),
     ("Signée à Philadelphie, en vigueur depuis 1789. C'est la plus ancienne constitution écrite d'un État encore appliquée aujourd'hui.",
      "Signed in Philadelphia, in force since 1789. It is the oldest written national constitution still in use today."),
     (("Archives nationales américaines", "US National Archives"), "https://www.archives.gov/founding-docs/constitution-transcript"), "usa"),
    (("Loi fondamentale allemande", "Basic Law for the Federal Republic of Germany"),
     ("23 mai 1949", "23 May 1949"),
     ("Elle s'ouvre sur la dignité humaine, déclarée « intangible ». Certains principes, comme le fédéralisme et la démocratie, ne peuvent pas être modifiés, même par une révision.",
      "It opens with human dignity, declared \"inviolable\". Some principles, such as federalism and democracy, cannot be changed, even by an amendment."),
     (("Ministère fédéral de la Justice", "Federal Ministry of Justice"), "https://www.gesetze-im-internet.de/gg/"), "germany"),
    (("Convention européenne des droits de l'homme", "European Convention on Human Rights"),
     ("4 novembre 1950", "4 November 1950"),
     ("Signée à Rome par les membres du Conseil de l'Europe. Toute personne peut saisir la Cour européenne des droits de l'homme, à Strasbourg, une fois les recours nationaux épuisés.",
      "Signed in Rome by the members of the Council of Europe. Anyone can apply to the European Court of Human Rights in Strasbourg once national remedies are exhausted."),
     (("Cour européenne des droits de l'homme", "European Court of Human Rights"), "https://www.echr.coe.int/documents/d/echr/Convention_FRA"), "europe"),
    (("Charte des droits fondamentaux de l'Union européenne", "Charter of Fundamental Rights of the European Union"),
     ("2000, contraignante depuis 2009", "2000, binding since 2009"),
     ("Proclamée à Nice en 2000, elle a la même valeur juridique que les traités depuis l'entrée en vigueur du traité de Lisbonne, le 1er décembre 2009.",
      "Proclaimed in Nice in 2000, it has had the same legal value as the treaties since the Treaty of Lisbon entered into force on 1 December 2009."),
     (("EUR-Lex", "EUR-Lex"), "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016P/TXT"), "europe"),
]

# (juridiction, date, nom, résumé, source)
DECISIONS = [
    (("Cour suprême des États-Unis", "US Supreme Court"), ("24 février 1803", "24 February 1803"), "Marbury v. Madison",
     ("La Cour affirme qu'une loi contraire à la Constitution est nulle et qu'il revient aux juges de l'écarter. C'est la naissance du contrôle de constitutionnalité des lois.",
      "The Court holds that a law contrary to the Constitution is void and that it is for the judges to set it aside. This is the birth of judicial review of legislation."),
     "https://www.archives.gov/milestone-documents/marbury-v-madison"),
    (("Conseil constitutionnel (France)", "Constitutional Council (France)"), ("16 juillet 1971", "16 July 1971"), ("Décision « Liberté d'association »", "\"Freedom of association\" decision"),
     ("Pour la première fois, le Conseil censure une loi parce qu'elle porte atteinte à une liberté. Il s'appuie sur le préambule de la Constitution, qui renvoie à la Déclaration de 1789 et au préambule de 1946.",
      "For the first time, the Council strikes down a law because it infringes a freedom. It relies on the preamble of the Constitution, which refers to the 1789 Declaration and the 1946 preamble."),
     _CC + "/decision/1971/7144DC.htm"),
    (("Cour suprême de l'Inde", "Supreme Court of India"), ("24 avril 1973", "24 April 1973"), "Kesavananda Bharati",
     ("Le Parlement peut réviser la Constitution, mais pas en détruire la « structure de base » : démocratie, fédéralisme, séparation des pouvoirs. L'idée a ensuite inspiré d'autres cours.",
      "Parliament may amend the Constitution, but may not destroy its \"basic structure\": democracy, federalism, separation of powers. The idea later inspired other courts."),
     "https://en.wikipedia.org/wiki/Kesavananda_Bharati_v._State_of_Kerala"),
    (("Cour constitutionnelle fédérale (Allemagne)", "Federal Constitutional Court (Germany)"), ("29 mai 1974", "29 May 1974"), "Solange I",
     ("« Aussi longtemps » (solange) que le droit européen ne protège pas les droits fondamentaux aussi bien que la Loi fondamentale, la Cour se réserve le droit de le contrôler. Elle assouplit cette position en 1986.",
      "\"As long as\" (solange) European law does not protect fundamental rights as well as the Basic Law, the Court reserves the right to review it. It softened this position in 1986."),
     "https://en.wikipedia.org/wiki/Solange_I"),
]

# (année, nom, ce qu'elle établit)
FRISE = [
    ("1791", ("Constitution de 1791", "Constitution of 1791"), ("Première constitution écrite de la France : une monarchie constitutionnelle.", "France's first written constitution: a constitutional monarchy.")),
    ("1793", ("Constitution de l'an I", "Constitution of Year I"), ("Approuvée par référendum, elle n'est jamais appliquée.", "Approved by referendum, it is never applied.")),
    ("1795", ("Constitution de l'an III", "Constitution of Year III"), ("Elle instaure le Directoire.", "It establishes the Directory.")),
    ("1799", ("Constitution de l'an VIII", "Constitution of Year VIII"), ("Elle instaure le Consulat, dominé par Bonaparte.", "It establishes the Consulate, dominated by Bonaparte.")),
    ("1802", ("Constitution de l'an X", "Constitution of Year X"), ("Bonaparte devient consul à vie.", "Bonaparte becomes consul for life.")),
    ("1804", ("Constitution de l'an XII", "Constitution of Year XII"), ("Elle fonde le Premier Empire.", "It founds the First Empire.")),
    ("1814", ("Charte de 1814", "Charter of 1814"), ("Retour de la monarchie : la Restauration.", "Return of the monarchy: the Restoration.")),
    ("1815", ("Acte additionnel", "Additional Act"), ("Texte des Cent-Jours, pendant le retour de Napoléon.", "Text of the Hundred Days, during Napoleon's return.")),
    ("1830", ("Charte de 1830", "Charter of 1830"), ("Elle fonde la monarchie de Juillet.", "It founds the July Monarchy.")),
    ("1848", ("Constitution de 1848", "Constitution of 1848"), ("IIe République ; le président est élu au suffrage universel masculin.", "Second Republic; the president is elected by universal male suffrage.")),
    ("1852", ("Constitution de 1852", "Constitution of 1852"), ("Elle prépare puis encadre le Second Empire.", "It prepares and then frames the Second Empire.")),
    ("1875", ("Lois constitutionnelles de 1875", "Constitutional laws of 1875"), ("Trois lois courtes qui organisent la IIIe République, la plus longue jusqu'ici.", "Three short laws organising the Third Republic, the longest-lasting so far.")),
    ("1940", ("Loi constitutionnelle du 10 juillet 1940", "Constitutional law of 10 July 1940"), ("Elle donne les pleins pouvoirs au maréchal Pétain ; le régime de Vichy gouverne par « actes constitutionnels ».", "It gives full powers to Marshal Pétain; the Vichy regime rules through \"constitutional acts\".")),
    ("1945", ("Loi constitutionnelle du 2 novembre 1945", "Constitutional law of 2 November 1945"), ("Elle organise les pouvoirs publics provisoires à la Libération.", "It organises the provisional public authorities at the Liberation.")),
    ("1946", ("Constitution de 1946", "Constitution of 1946"), ("IVe République, un régime parlementaire.", "Fourth Republic, a parliamentary system.")),
    ("1958", ("Constitution de 1958", "Constitution of 1958"), ("Ve République, toujours en vigueur.", "Fifth Republic, still in force.")),
]

# (nom, dates, œuvre, résumé, source)
AUTHORS = [
    ("Montesquieu", "1689-1755", ("De l'esprit des lois, 1748", "The Spirit of Law, 1748"),
     ("Pour éviter l'abus, « il faut que, par la disposition des choses, le pouvoir arrête le pouvoir ». Il distingue les puissances législative, exécutive et judiciaire.",
      "To prevent abuse, \"power must check power by the arrangement of things\". He distinguishes legislative, executive and judicial power."),
     "https://en.wikipedia.org/wiki/The_Spirit_of_Law"),
    ("Jean-Jacques Rousseau", "1712-1778", ("Du contrat social, 1762", "The Social Contract, 1762"),
     ("La souveraineté appartient au peuple et s'exprime par la volonté générale. Elle ne peut pas être cédée ni représentée.",
      "Sovereignty belongs to the people and is expressed through the general will. It can be neither given away nor represented."),
     "https://en.wikipedia.org/wiki/The_Social_Contract"),
    ("Emmanuel-Joseph Sieyès", "1748-1836", ("Qu'est-ce que le tiers état ?, 1789", "What Is the Third Estate?, 1789"),
     ("La souveraineté appartient à la nation, qui s'exprime par ses représentants. Il distingue le pouvoir constituant, qui fait la constitution, des pouvoirs qu'elle crée.",
      "Sovereignty belongs to the nation, which speaks through its representatives. He distinguishes constituent power, which makes the constitution, from the powers it creates."),
     "https://en.wikipedia.org/wiki/What_Is_the_Third_Estate%3F"),
    ("Raymond Carré de Malberg", "1861-1935", ("Contribution à la théorie générale de l'État, 1920-1922", "Contribution to the General Theory of the State, 1920-1922"),
     ("Une théorie juridique de l'État et de la souveraineté nationale, appuyée sur le droit public français. L'ouvrage reste une référence des facultés de droit.",
      "A legal theory of the state and of national sovereignty, based on French public law. The work remains a reference in law schools."),
     "https://en.wikipedia.org/wiki/Raymond_Carr%C3%A9_de_Malberg"),
    ("Hans Kelsen", "1881-1973", ("Théorie pure du droit, 1934", "Pure Theory of Law, 1934"),
     ("Le droit forme une pyramide de normes : chacune tire sa validité de la norme supérieure, avec la constitution au sommet. Il a inspiré la Cour constitutionnelle autrichienne de 1920, premier modèle européen.",
      "Law forms a pyramid of norms: each draws its validity from the higher norm, with the constitution at the top. He inspired the 1920 Austrian Constitutional Court, the first European model."),
     "https://en.wikipedia.org/wiki/Pure_Theory_of_Law"),
]

FRISE_SRC = [(("Conseil constitutionnel : les Constitutions de la France", "French Constitutional Council: the constitutions of France"), _CC + "/les-constitutions-dans-l-histoire"),
             (("Wikipédia (anglais) : liste des constitutions de la France", "Wikipedia: list of constitutions of France"), "https://en.wikipedia.org/wiki/List_of_constitutions_of_France")]
