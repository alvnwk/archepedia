"""Page Cours : textes fondamentaux, grandes décisions, constitutions françaises, grands auteurs.

Chaque entrée est bilingue (FR, EN). Les liens « texte » pointent vers une source officielle ;
les sources de vérification sont listées en bas de chaque section.
"""

_CC = "https://www.conseil-constitutionnel.fr"

# Étiquettes des textes fondamentaux (filtre de la page), dans l'ordre d'affichage.
# Sélecteur de la page : chaque élément porte une ou plusieurs étiquettes (séparées par une espace).
# Pour ajouter un pays ou un sujet : une ligne ici, puis l'étiquette sur les éléments concernés.
TAGS = [("france", ("France", "France")), ("usa", ("États-Unis", "United States")), ("germany", ("Allemagne", "Germany")),
        ("india", ("Inde", "India")), ("europe", ("Europe", "Europe"))]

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

# (juridiction, date, nom, résumé, source, étiquettes)
DECISIONS = [
    (("Cour suprême des États-Unis", "US Supreme Court"), ("24 février 1803", "24 February 1803"), "Marbury v. Madison",
     ("La Cour affirme qu'une loi contraire à la Constitution est nulle et qu'il revient aux juges de l'écarter. C'est la naissance du contrôle de constitutionnalité des lois.",
      "The Court holds that a law contrary to the Constitution is void and that it is for the judges to set it aside. This is the birth of judicial review of legislation."),
     "https://www.archives.gov/milestone-documents/marbury-v-madison", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("6 mars 1819", "6 March 1819"), "McCulloch v. Maryland",
     ("Le Congrès dispose aussi de pouvoirs « implicites », nécessaires pour exercer ceux que la Constitution lui donne, et un État fédéré ne peut pas taxer une institution fédérale.",
      "Congress also has \"implied\" powers needed to exercise those the Constitution grants it, and a state may not tax a federal institution."),
     "https://en.wikipedia.org/wiki/McCulloch_v._Maryland", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("6 mars 1857", "6 March 1857"), "Dred Scott v. Sandford",
     ("La Cour juge que les personnes noires d'ascendance africaine ne peuvent pas être citoyennes des États-Unis. La décision est effacée après la guerre de Sécession par les 13e et 14e amendements.",
      "The Court holds that Black people of African descent cannot be citizens of the United States. The ruling is overturned after the Civil War by the 13th and 14th Amendments."),
     "https://en.wikipedia.org/wiki/Dred_Scott_v._Sandford", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("18 mai 1896", "18 May 1896"), "Plessy v. Ferguson",
     ("La ségrégation raciale est jugée conforme à la Constitution tant que les services sont « séparés mais égaux ».",
      "Racial segregation is held constitutional as long as facilities are \"separate but equal\"."),
     "https://en.wikipedia.org/wiki/Plessy_v._Ferguson", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("17 mai 1954", "17 May 1954"), "Brown v. Board of Education",
     ("La ségrégation dans les écoles publiques est jugée contraire à l'égalité garantie par le 14e amendement. La Cour revient sur « séparés mais égaux » pour l'école.",
      "Segregation in public schools is held to violate the equal protection guaranteed by the 14th Amendment. The Court abandons \"separate but equal\" in education."),
     "https://en.wikipedia.org/wiki/Brown_v._Board_of_Education", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("22 janvier 1973", "22 January 1973"), "Roe v. Wade",
     ("La Cour reconnaît un droit constitutionnel à l'avortement, rattaché au droit à la vie privée, avec des limites selon le stade de la grossesse.",
      "The Court recognises a constitutional right to abortion, tied to the right to privacy, with limits depending on the stage of pregnancy."),
     "https://en.wikipedia.org/wiki/Roe_v._Wade", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("24 juillet 1974", "24 July 1974"), "United States v. Nixon",
     ("Le privilège de l'exécutif n'est pas absolu : le président Nixon doit remettre les enregistrements demandés par la justice. Il démissionne quinze jours plus tard.",
      "Executive privilege is not absolute: President Nixon must hand over the recordings sought by the courts. He resigns two weeks later."),
     "https://en.wikipedia.org/wiki/United_States_v._Nixon", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("26 juin 2015", "26 June 2015"), "Obergefell v. Hodges",
     ("Le 14e amendement garantit aux couples de même sexe le droit de se marier, dans tous les États.",
      "The 14th Amendment guarantees same-sex couples the right to marry, in every state."),
     "https://en.wikipedia.org/wiki/Obergefell_v._Hodges", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("24 juin 2022", "24 June 2022"), "Dobbs v. Jackson Women's Health Organization",
     ("La Cour revient sur Roe v. Wade : la Constitution ne garantit pas de droit à l'avortement, et chaque État fixe désormais ses propres règles.",
      "The Court overturns Roe v. Wade: the Constitution does not guarantee a right to abortion, and each state now sets its own rules."),
     "https://en.wikipedia.org/wiki/Dobbs_v._Jackson_Women%27s_Health_Organization", "usa"),
    (("Cour suprême des États-Unis", "US Supreme Court"), ("1er juillet 2024", "1 July 2024"), "Trump v. United States",
     ("Un ancien président bénéficie d'une immunité pénale absolue pour les actes relevant de ses pouvoirs constitutionnels exclusifs, et d'une immunité au moins présumée pour ses autres actes officiels ; aucune pour ses actes privés.",
      "A former president has absolute criminal immunity for acts within his exclusive constitutional powers, and at least presumptive immunity for his other official acts, but none for unofficial acts."),
     "https://en.wikipedia.org/wiki/Trump_v._United_States", "usa"),
    (("Conseil constitutionnel (France)", "Constitutional Council (France)"), ("16 juillet 1971", "16 July 1971"), ("Décision « Liberté d'association »", "\"Freedom of association\" decision"),
     ("Pour la première fois, le Conseil censure une loi parce qu'elle porte atteinte à une liberté. Il s'appuie sur le préambule de la Constitution, qui renvoie à la Déclaration de 1789 et au préambule de 1946.",
      "For the first time, the Council strikes down a law because it infringes a freedom. It relies on the preamble of the Constitution, which refers to the 1789 Declaration and the 1946 preamble."),
     _CC + "/decision/1971/7144DC.htm", "france"),
    (("Cour suprême de l'Inde", "Supreme Court of India"), ("24 avril 1973", "24 April 1973"), "Kesavananda Bharati",
     ("Le Parlement peut réviser la Constitution, mais pas en détruire la « structure de base » : démocratie, fédéralisme, séparation des pouvoirs. L'idée a ensuite inspiré d'autres cours.",
      "Parliament may amend the Constitution, but may not destroy its \"basic structure\": democracy, federalism, separation of powers. The idea later inspired other courts."),
     "https://en.wikipedia.org/wiki/Kesavananda_Bharati_v._State_of_Kerala", "india"),
    (("Cour constitutionnelle fédérale (Allemagne)", "Federal Constitutional Court (Germany)"), ("29 mai 1974", "29 May 1974"), "Solange I",
     ("« Aussi longtemps » (solange) que le droit européen ne protège pas les droits fondamentaux aussi bien que la Loi fondamentale, la Cour se réserve le droit de le contrôler. Elle assouplit cette position en 1986.",
      "\"As long as\" (solange) European law does not protect fundamental rights as well as the Basic Law, the Court reserves the right to review it. It softened this position in 1986."),
     "https://en.wikipedia.org/wiki/Solange_I", "germany europe"),
]

# Frises par pays : (étiquette, nom du pays, [(année, nom, ce qu'elle établit)])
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

FRISE_US = [
    ("1776", ("Déclaration d'indépendance", "Declaration of Independence"), ("Le 4 juillet, treize colonies britanniques proclament leur indépendance.", "On 4 July, thirteen British colonies declare their independence.")),
    ("1781", ("Articles de la Confédération", "Articles of Confederation"), ("Adoptés en 1777, en vigueur le 1er mars 1781 : une union lâche d'États, sans véritable pouvoir central.", "Adopted in 1777, in force on 1 March 1781: a loose union of states with no real central power.")),
    ("1789", ("Constitution des États-Unis", "Constitution of the United States"), ("Signée en 1787, elle entre en vigueur le 4 mars 1789 et crée un État fédéral avec un président, un Congrès et une Cour suprême.", "Signed in 1787, it takes effect on 4 March 1789 and creates a federal state with a president, a Congress and a Supreme Court.")),
    ("1791", ("Déclaration des droits (Bill of Rights)", "Bill of Rights"), ("Les dix premiers amendements, ratifiés le 15 décembre : liberté d'expression et de religion, procès équitable, etc.", "The first ten amendments, ratified on 15 December: freedom of speech and religion, fair trial, and more.")),
    ("1865", ("13e amendement", "13th Amendment"), ("Il abolit l'esclavage.", "It abolishes slavery.")),
    ("1868", ("14e amendement", "14th Amendment"), ("Citoyenneté pour toute personne née aux États-Unis et égale protection des lois.", "Citizenship for everyone born in the United States and equal protection of the laws.")),
    ("1870", ("15e amendement", "15th Amendment"), ("Le droit de vote ne peut pas être refusé en raison de la race.", "The right to vote cannot be denied on account of race.")),
    ("1913", ("17e amendement", "17th Amendment"), ("Les sénateurs sont désormais élus directement par les électeurs.", "Senators are now elected directly by voters.")),
    ("1920", ("19e amendement", "19th Amendment"), ("Le droit de vote ne peut pas être refusé en raison du sexe.", "The right to vote cannot be denied on account of sex.")),
    ("1951", ("22e amendement", "22nd Amendment"), ("Le président ne peut pas être élu plus de deux fois.", "No one can be elected president more than twice.")),
    ("1971", ("26e amendement", "26th Amendment"), ("Droit de vote à 18 ans.", "Voting age set at 18.")),
    ("1992", ("27e amendement", "27th Amendment"), ("Le dernier en date : il encadre les hausses de salaire des parlementaires. Il avait été proposé dès 1789.", "The most recent one: it limits pay rises for members of Congress. It was first proposed in 1789.")),
]

CONSTITUTIONS = [("france", ("France", "France"), FRISE), ("usa", ("États-Unis", "United States"), FRISE_US)]

FRISE_SRC = [(("Wikipédia (anglais) : liste des amendements à la Constitution des États-Unis", "Wikipedia: list of amendments to the US Constitution"), "https://en.wikipedia.org/wiki/List_of_amendments_to_the_Constitution_of_the_United_States"),
             (("Conseil constitutionnel : les Constitutions de la France", "French Constitutional Council: the constitutions of France"), _CC + "/les-constitutions-dans-l-histoire"),
             (("Wikipédia (anglais) : liste des constitutions de la France", "Wikipedia: list of constitutions of France"), "https://en.wikipedia.org/wiki/List_of_constitutions_of_France")]
