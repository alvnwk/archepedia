"""Archè · Mandats d'arrêt internationaux (page /fr/mandats-d-arret/, /arrest-warrants/).
Vérifié le 10 décembre 2026, d'après la liste publique de la Cour pénale internationale (mandats non scellés).
Statuts : "fug" en fuite, "dead" décès signalé mais procédure non close."""

DATE = ("10 décembre 2026", "10 December 2026")

W_LIST = "https://en.wikipedia.org/wiki/List_of_people_indicted_in_the_International_Criminal_Court"
ICC_DEF = "https://www.icc-cpi.int/defendants"
ICC_STATES = "https://en.wikipedia.org/wiki/States_parties_to_the_Rome_Statute"

# Les « situations » : le pays ou le conflit sur lequel la Cour enquête ; "k" = fiche Archè liée (ou None)
SITUATIONS = [
    ("ukraine", ("Ukraine", "Ukraine"), "ukraine", ("Guerre menée par la Russie en Ukraine depuis 2022. La Russie ne reconnaît pas la Cour ; l'Ukraine en est devenue membre en 2025.", "Russia's war in Ukraine since 2022. Russia does not recognise the Court; Ukraine joined it in 2025.")),
    ("palestine", ("Palestine", "Palestine"), "palestine", ("Guerre à Gaza après les attaques du 7 octobre 2023. Israël, qui n'est pas membre, conteste la compétence de la Cour.", "War in Gaza after the attacks of 7 October 2023. Israel, which is not a member, disputes the Court's jurisdiction.")),
    ("afghanistan", ("Afghanistan", "Afghanistan"), "afghanistan", ("Persécution des femmes et des filles par le régime taliban, au pouvoir depuis 2021. Les talibans déclarent ne pas être liés par le Statut de Rome.", "Persecution of women and girls by the Taliban regime, in power since 2021. The Taliban say they are not bound by the Rome Statute.")),
    ("philippines", ("Philippines", "Philippines"), "philippines", ("Meurtres commis pendant la « guerre contre la drogue » (2011-2019). Les Philippines ont quitté la Cour en 2019, mais elle reste compétente pour les faits antérieurs.", "Killings during the \"war on drugs\" (2011-2019). The Philippines left the Court in 2019, but it keeps jurisdiction over earlier events.")),
    ("darfour", ("Soudan (Darfour)", "Sudan (Darfur)"), "sudan", ("Crimes commis au Darfour à partir de 2003. Affaire renvoyée par le Conseil de sécurité de l'ONU en 2005.", "Crimes committed in Darfur from 2003. Case referred by the UN Security Council in 2005.")),
    ("libye", ("Libye", "Libya"), None, ("Répression de 2011, puis crimes commis dans les prisons et par les milices. Affaire renvoyée par le Conseil de sécurité de l'ONU en 2011.", "The 2011 crackdown, then crimes committed in prisons and by militias. Case referred by the UN Security Council in 2011.")),
    ("georgie", ("Géorgie", "Georgia"), "georgia", ("Guerre d'août 2008 en Ossétie du Sud.", "The August 2008 war in South Ossetia.")),
    ("mali", ("Mali", "Mali"), "mali", ("Occupation du nord du Mali par des groupes armés en 2012 et 2013.", "Occupation of northern Mali by armed groups in 2012 and 2013.")),
    ("rca", ("Centrafrique", "Central African Republic"), None, ("Conflit entre la Séléka et les anti-balaka à partir de 2013.", "Conflict between the Séléka and the anti-balaka from 2013.")),
    ("ouganda", ("Ouganda", "Uganda"), None, ("Crimes de l'Armée de résistance du Seigneur (LRA) dans le nord de l'Ouganda.", "Crimes by the Lord's Resistance Army (LRA) in northern Uganda.")),
    ("kenya", ("Kenya", "Kenya"), "kenya", ("Pressions présumées sur des témoins dans les affaires des violences post-électorales de 2007-2008.", "Alleged pressure on witnesses in the cases over the 2007-2008 post-election violence.")),
]

_CH = ("Crimes contre l'humanité", "Crimes against humanity")
_CG = ("Crimes de guerre", "War crimes")
_ENF = ("Crime de guerre de déportation et de transfert illégaux d'enfants des zones occupées d'Ukraine vers la Russie.", "War crime of unlawful deportation and transfer of children from occupied areas of Ukraine to Russia.")
_ELEC = ("Frappes contre le réseau électrique ukrainien en 2022 et 2023 : crimes de guerre (attaques contre des biens civils, dommages excessifs) et crime contre l'humanité (actes inhumains).", "Strikes on Ukraine's electricity grid in 2022 and 2023: war crimes (attacks on civilian objects, excessive harm) and a crime against humanity (inhumane acts).")
_GAZA = ("Crime de guerre d'utilisation de la famine comme méthode de guerre et d'attaques contre des civils ; crimes contre l'humanité de meurtre, de persécution et d'autres actes inhumains.", "War crime of starvation as a method of warfare and of attacks on civilians; crimes against humanity of murder, persecution and other inhumane acts.")
_TAL = ("Crime contre l'humanité de persécution pour des motifs liés au genre, visant les femmes et les filles, ainsi que les personnes perçues comme opposées à cette politique.", "Crime against humanity of persecution on gender grounds, targeting women and girls and people seen as opposing this policy.")
_DARF = ("Crimes contre l'humanité et crimes de guerre commis au Darfour en 2003 et 2004.", "Crimes against humanity and war crimes committed in Darfur in 2003 and 2004.")
_TARH = ("Crimes de guerre (meurtres, torture, détentions) commis à Tarhounah par la milice Al-Kaniyat, entre 2015 et 2020.", "War crimes (murder, torture, detention) committed in Tarhuna by the Al-Kaniyat militia between 2015 and 2020.")
_OSS = ("Crimes de guerre commis contre des civils géorgiens pendant la guerre de 2008 : détentions illégales, mauvais traitements, prises d'otages et transferts forcés.", "War crimes against Georgian civilians during the 2008 war: unlawful detention, ill-treatment, hostage-taking and forced transfers.")
_KEN = ("Atteintes à l'administration de la justice : subornation présumée de témoins.", "Offences against the administration of justice: alleged witness tampering.")

# (id, nom (fr, en), fonction (fr, en), situation, date du mandat (fr, en), charges (fr, en), statut, note (fr, en) ou None, fiche où la personne apparaît)
WANTED = [
    ("poutine", ("Vladimir Poutine", "Vladimir Putin"), ("Président de la Russie", "President of Russia"), "ukraine", ("17 mars 2023", "17 March 2023"), _ENF, "fug",
     ("Il s'est rendu depuis dans plusieurs États membres de la Cour, dont la Mongolie et le Tadjikistan, sans être arrêté.", "He has since visited several member states of the Court, including Mongolia and Tajikistan, without being arrested."), "russia"),
    ("lvova-belova", ("Maria Lvova-Belova", "Maria Lvova-Belova"), ("Commissaire du président russe aux droits de l'enfant", "Russian presidential commissioner for children's rights"), "ukraine", ("17 mars 2023", "17 March 2023"), _ENF, "fug", None, None),
    ("kobylach", ("Sergueï Kobylach", "Sergei Kobylash"), ("Commandant de l'aviation stratégique russe", "Commander of Russia's long-range aviation"), "ukraine", ("5 mars 2024", "5 March 2024"), _ELEC, "fug", None, None),
    ("sokolov", ("Viktor Sokolov", "Viktor Sokolov"), ("Ancien commandant de la flotte russe de la mer Noire", "Former commander of Russia's Black Sea Fleet"), "ukraine", ("5 mars 2024", "5 March 2024"), _ELEC, "fug", None, None),
    ("choigou", ("Sergueï Choïgou", "Sergei Shoigu"), ("Ministre russe de la Défense au moment des faits", "Russian defence minister at the time"), "ukraine", ("24 juin 2024", "24 June 2024"), _ELEC, "fug", None, None),
    ("guerassimov", ("Valeri Guerassimov", "Valery Gerasimov"), ("Chef d'état-major général des armées russes", "Chief of the Russian General Staff"), "ukraine", ("24 juin 2024", "24 June 2024"), _ELEC, "fug", None, None),
    ("netanyahou", ("Benjamin Netanyahou", "Benjamin Netanyahu"), ("Chef de l'opposition, Premier ministre d'Israël jusqu'au 10 décembre 2026", "Leader of the opposition, Prime Minister of Israel until 10 December 2026"), "palestine", ("21 novembre 2024", "21 November 2024"), _GAZA, "fug",
     ("Israël a fait appel de la compétence de la Cour. En avril 2025, la Hongrie l'a reçu sans l'arrêter.", "Israel has appealed against the Court's jurisdiction. In April 2025 Hungary hosted him without arresting him."), "israel"),
    ("gallant", ("Yoav Gallant", "Yoav Gallant"), ("Ministre israélien de la Défense au moment des faits", "Israeli defence minister at the time"), "palestine", ("21 novembre 2024", "21 November 2024"), _GAZA, "fug", None, None),
    ("akhundzada", ("Hibatullah Akhundzada", "Hibatullah Akhundzada"), ("Guide suprême des talibans", "Supreme leader of the Taliban"), "afghanistan", ("8 juillet 2025", "8 July 2025"), _TAL, "fug", None, "afghanistan"),
    ("haqqani", ("Abdul Hakim Haqqani", "Abdul Hakim Haqqani"), ("Président de la Cour suprême du régime taliban", "Chief justice of the Taliban regime"), "afghanistan", ("8 juillet 2025", "8 July 2025"), _TAL, "fug", None, None),
    ("agha", ("Habibullah Agha", "Habibullah Agha"), ("Responsable taliban", "Taliban official"), "afghanistan", ("9 septembre 2025", "9 September 2025"), _TAL, "fug",
     ("Mandat rendu public le 5 octobre 2026.", "Warrant made public on 5 October 2026."), None),
    ("nadim", ("Neda Mohammad Nadim", "Neda Mohammad Nadim"), ("Ancien ministre taliban de l'Enseignement supérieur", "Former Taliban minister of higher education"), "afghanistan", ("9 septembre 2025", "9 September 2025"), _TAL, "fug",
     ("Mandat rendu public le 5 octobre 2026.", "Warrant made public on 5 October 2026."), None),
    ("dela-rosa", ("Ronald dela Rosa", "Ronald dela Rosa"), ("Sénateur, ancien chef de la police nationale", "Senator, former national police chief"), "philippines", ("6 novembre 2025", "6 November 2025"),
     ("Crime contre l'humanité de meurtre, dans le cadre de la « guerre contre la drogue ».", "Crime against humanity of murder, in the \"war on drugs\"."), "fug",
     ("Mandat délivré sous scellés, rendu public le 11 mai 2026.", "Warrant issued under seal, made public on 11 May 2026."), None),
    ("bechir", ("Omar al-Bachir", "Omar al-Bashir"), ("Ancien président du Soudan (1989-2019)", "Former President of Sudan (1989-2019)"), "darfour", ("4 mars 2009", "4 March 2009"),
     ("Génocide, crimes contre l'humanité et crimes de guerre commis au Darfour. Premier chef d'État en exercice visé par un mandat de la Cour.", "Genocide, crimes against humanity and war crimes in Darfur. The first sitting head of state subject to a Court warrant."), "fug",
     ("Renversé en 2019 et détenu au Soudan, il n'a jamais été remis à la Cour.", "Ousted in 2019 and held in Sudan, he was never handed to the Court."), None),
    ("haroun", ("Ahmed Haroun", "Ahmed Haroun"), ("Ancien ministre soudanais", "Former Sudanese minister"), "darfour", ("27 avril 2007", "27 April 2007"), _DARF, "fug", None, None),
    ("hussein", ("Abdel Rahim Hussein", "Abdel Rahim Hussein"), ("Ancien ministre soudanais de la Défense", "Former Sudanese defence minister"), "darfour", ("1er mars 2012", "1 March 2012"), _DARF, "fug", None, None),
    ("kadhafi", ("Saïf al-Islam Kadhafi", "Saif al-Islam Gaddafi"), ("Fils de Mouammar Kadhafi", "Son of Muammar Gaddafi"), "libye", ("27 juin 2011", "27 June 2011"),
     ("Crimes contre l'humanité (meurtres et persécutions) pendant la répression de 2011.", "Crimes against humanity (murder and persecution) during the 2011 crackdown."), "dead",
     ("Sa mort a été annoncée le 3 février 2026 ; la Cour n'a pas encore clos la procédure.", "His death was reported on 3 February 2026; the Court has not yet closed the case."), None),
    ("njeem", ("Osama Elmasry Njeem", "Osama Elmasry Njeem"), ("Ancien responsable de la prison de Mitiga, à Tripoli", "Former head of Mitiga prison in Tripoli"), "libye", ("18 janvier 2025", "18 January 2025"),
     ("Crimes contre l'humanité et crimes de guerre commis contre des détenus.", "Crimes against humanity and war crimes against detainees."), "fug",
     ("Arrêté en Italie en janvier 2025, il a été libéré et renvoyé en Libye quelques jours plus tard.", "Arrested in Italy in January 2025, he was released and flown back to Libya days later."), None),
    ("sneidel", ("Saïf Souleiman Sneidel", "Saif Suleiman Sneidel"), ("Ressortissant libyen", "Libyan national"), "libye", ("10 novembre 2020", "10 November 2020"),
     ("Trois chefs de crimes de guerre.", "Three counts of war crimes."), "fug", None, None),
    ("douma", ("Makhlouf Douma", "Makhlouf Douma"), ("Membre présumé de la milice Al-Kaniyat", "Alleged member of the Al-Kaniyat militia"), "libye", ("6 avril 2023", "6 April 2023"), _TARH, "fug", None, None),
    ("al-kani", ("Abdulrahem Al Kani", "Abdulrahem Al Kani"), ("Membre présumé de la milice Al-Kaniyat", "Alleged member of the Al-Kaniyat militia"), "libye", ("6 avril 2023", "6 April 2023"), _TARH, "fug", None, None),
    ("al-lahsa", ("Nasser Al Lahsa", "Nasser Al Lahsa"), ("Membre présumé de la milice Al-Kaniyat", "Alleged member of the Al-Kaniyat militia"), "libye", ("6 avril 2023", "6 April 2023"), _TARH, "fug", None, None),
    ("salheen", ("Mohamed Salheen", "Mohamed Salheen"), ("Membre présumé de la milice Al-Kaniyat", "Alleged member of the Al-Kaniyat militia"), "libye", ("6 avril 2023", "6 April 2023"), _TARH, "fug", None, None),
    ("al-shaqaqi", ("Abdelbari Al Shaqaqi", "Abdelbari Al Shaqaqi"), ("Membre présumé de la milice Al-Kaniyat", "Alleged member of the Al-Kaniyat militia"), "libye", ("18 juillet 2023", "18 July 2023"), _TARH, "fug", None, None),
    ("al-zinkal", ("Fathi Al Zinkal", "Fathi Al Zinkal"), ("Membre présumé de la milice Al-Kaniyat", "Alleged member of the Al-Kaniyat militia"), "libye", ("18 juillet 2023", "18 July 2023"), _TARH, "fug", None, None),
    ("guchmazov", ("Hamlet Gouchmazov", "Hamlet Guchmazov"), ("Responsable d'un centre de détention de facto d'Ossétie du Sud", "Head of a de facto South Ossetian detention centre"), "georgie", ("24 juin 2022", "24 June 2022"), _OSS, "fug", None, None),
    ("mindzaev", ("Mikhaïl Mindzaïev", "Mikhail Mindzaev"), ("Ancien ministre de l'Intérieur de facto d'Ossétie du Sud", "Former de facto South Ossetian interior minister"), "georgie", ("24 juin 2022", "24 June 2022"), _OSS, "fug", None, None),
    ("sanakoev", ("David Sanakoïev", "David Sanakoev"), ("Ancien représentant de facto d'Ossétie du Sud pour les droits humains", "Former de facto South Ossetian human rights representative"), "georgie", ("24 juin 2022", "24 June 2022"), _OSS, "fug", None, None),
    ("ag-ghaly", ("Iyad Ag Ghaly", "Iyad Ag Ghaly"), ("Chef du groupe jihadiste JNIM, fondateur d'Ansar Dine", "Leader of the JNIM jihadist group, founder of Ansar Dine"), "mali", ("18 juillet 2017", "18 July 2017"),
     ("Crimes contre l'humanité et crimes de guerre commis à Tombouctou en 2012 et 2013.", "Crimes against humanity and war crimes committed in Timbuktu in 2012 and 2013."), "fug",
     ("Mandat rendu public en juin 2024.", "Warrant made public in June 2024."), None),
    ("adam", ("Noureddine Adam", "Noureddine Adam"), ("Ancien chef de la Séléka", "Former Séléka leader"), "rca", ("7 janvier 2019", "7 January 2019"),
     ("Crimes contre l'humanité et crimes de guerre commis à Bangui en 2013.", "Crimes against humanity and war crimes committed in Bangui in 2013."), "fug", None, None),
    ("kony", ("Joseph Kony", "Joseph Kony"), ("Chef de l'Armée de résistance du Seigneur", "Leader of the Lord's Resistance Army"), "ouganda", ("8 juillet 2005", "8 July 2005"),
     ("Crimes contre l'humanité et crimes de guerre, dont l'enlèvement d'enfants soldats. Le plus ancien mandat encore en cours.", "Crimes against humanity and war crimes, including the abduction of child soldiers. The oldest warrant still outstanding."), "fug", None, None),
    ("barasa", ("Walter Barasa", "Walter Barasa"), ("Journaliste kényan", "Kenyan journalist"), "kenya", ("2 août 2013", "2 August 2013"), _KEN, "fug", None, None),
    ("bett", ("Philip Kipkoech Bett", "Philip Kipkoech Bett"), ("Ressortissant kényan", "Kenyan national"), "kenya", ("10 mars 2015", "10 March 2015"), _KEN, "fug", None, None),
]

# Personnes arrêtées dont l'affaire est en cours
HELD = [
    (("Rodrigo Duterte", "Rodrigo Duterte"), ("Ancien président des Philippines", "Former President of the Philippines"), "philippines",
     ("Arrêté à Manille le 11 mars 2025 et remis à la Cour. Son procès pour crimes contre l'humanité s'est ouvert le 30 novembre 2026.", "Arrested in Manila on 11 March 2025 and handed to the Court. His trial for crimes against humanity opened on 30 November 2026.")),
    (("Khaled El Hishri", "Khaled El Hishri"), ("Ancien responsable de la prison de Mitiga (Libye)", "Former official at Mitiga prison (Libya)"), "libye",
     ("Arrêté en Allemagne et remis à la Cour le 1er décembre 2025. Affaire au stade préliminaire.", "Arrested in Germany and handed to the Court on 1 December 2025. Case at the pre-trial stage.")),
    (("Mahamat Saïd Abdel Kani", "Mahamat Said Abdel Kani"), ("Ancien commandant de la Séléka", "Former Séléka commander"), "rca",
     ("Reconnu coupable le 23 septembre 2026 ; en attente de sa peine.", "Convicted on 23 September 2026; awaiting sentencing.")),
    (("Ali Kushayb", "Ali Kushayb"), ("Ancien chef de milice janjawid", "Former Janjaweed militia leader"), "darfour",
     ("Condamné à 20 ans de prison ; procédure d'appel en cours.", "Sentenced to 20 years in prison; appeal under way.")),
    (("Alfred Yekatom et Patrice-Édouard Ngaïssona", "Alfred Yekatom and Patrice-Edouard Ngaïssona"), ("Anciens chefs anti-balaka", "Former anti-balaka leaders"), "rca",
     ("Condamnés à 15 et 12 ans de prison ; procédures d'appel en cours.", "Sentenced to 15 and 12 years in prison; appeals under way.")),
]

# Visites d'une personne visée dans un État membre, sans arrestation
NOT_ARRESTED = [
    (("2015", "2015"), ("Afrique du Sud", "South Africa"), "south-africa", ("Omar al-Bachir assiste à un sommet de l'Union africaine à Johannesburg et repart librement. La Cour constate en 2017 que l'Afrique du Sud a manqué à ses obligations.", "Omar al-Bashir attends an African Union summit in Johannesburg and leaves freely. In 2017 the Court finds that South Africa failed to meet its obligations.")),
    (("2017", "2017"), ("Jordanie", "Jordan"), "jordan", ("Omar al-Bachir participe au sommet de la Ligue arabe à Amman. La Cour constate un manquement de la Jordanie.", "Omar al-Bashir attends the Arab League summit in Amman. The Court finds that Jordan failed to comply.")),
    (("Septembre 2024", "September 2024"), ("Mongolie", "Mongolia"), None, ("Vladimir Poutine effectue une visite officielle. La Cour constate un manquement en octobre 2024.", "Vladimir Putin makes an official visit. The Court finds a failure to comply in October 2024.")),
    (("Janvier 2025", "January 2025"), ("Italie", "Italy"), "italy", ("Osama Elmasry Njeem est arrêté à Turin, puis libéré et renvoyé à Tripoli par un vol d'État.", "Osama Elmasry Njeem is arrested in Turin, then released and flown back to Tripoli on a government plane.")),
    (("Avril 2025", "April 2025"), ("Hongrie", "Hungary"), "hungary", ("Benjamin Netanyahou est reçu à Budapest ; le gouvernement Orbán annonce le retrait de la Cour, annulé en mai 2026 par le gouvernement Magyar.", "Benjamin Netanyahu is received in Budapest; the Orbán government announces its withdrawal from the Court, reversed in May 2026 by the Magyar government.")),
    (("2025 et novembre 2026", "2025 and November 2026"), ("Tadjikistan", "Tajikistan"), None, ("Vladimir Poutine s'y rend à deux reprises. La Cour rejette en mars 2026 les arguments du pays ; en novembre 2026, le Tadjikistan notifie son retrait.", "Vladimir Putin visits twice. In March 2026 the Court rejects the country's arguments; in November 2026 Tajikistan notifies its withdrawal.")),
]

# Carte : États parties au Statut de Rome parmi les pays couverts
NOT_PARTY = ["algeria", "azerbaijan", "belarus", "brunei", "china", "cuba", "egypt", "ethiopia", "india", "indonesia", "iran", "iraq", "israel", "kazakhstan", "kosovo",
             "lebanon", "malaysia", "monaco", "morocco", "pakistan", "qatar", "russia", "saudi-arabia", "sudan", "syria", "thailand", "turkey", "uae", "usa", "vatican", "vietnam"]
LEAVING = ["mali", "burkina-faso", "niger", "venezuela"]
WITHDREW = ["philippines"]
MAP_CATS = [
    ("party", ("État partie : doit arrêter et remettre les personnes visées", "State party: must arrest and surrender wanted persons"), "#2f6f8f"),
    ("leaving", ("Retrait notifié, effectif en 2027 : reste tenu jusque-là", "Withdrawal notified, effective in 2027: still bound until then"), "#e0a040"),
    ("withdrew", ("A quitté la Cour (compétence maintenue pour les faits antérieurs)", "Left the Court (jurisdiction kept over earlier events)"), "#b9daea"),
    ("out", ("Non membre : aucune obligation d'arrêter", "Not a member: no obligation to arrest"), "#9b3a30"),
]

SOURCES = [
    (("Cour pénale internationale, affaires et accusés", "International Criminal Court, defendants"), ICC_DEF),
    (("Wikipédia, liste des personnes inculpées par la CPI", "Wikipedia, list of people indicted by the ICC"), W_LIST),
    (("Wikipédia, États parties au Statut de Rome", "Wikipedia, states parties to the Rome Statute"), ICC_STATES),
    (("CPI, Statut de Rome (articles 58, 86 et 89)", "ICC, Rome Statute (articles 58, 86 and 89)"), "https://www.icc-cpi.int/sites/default/files/Publications/Rome-Statute-fra.pdf"),
    (("CPI, mandats rendus publics en Afghanistan (5 octobre 2026)", "ICC, Afghanistan warrants made public (5 October 2026)"), "https://www.icc-cpi.int/news/icc-pre-trial-chamber-ii-unseals-four-arrest-warrants-situation-afghanistan"),
    (("Rappler, mandat contre Ronald dela Rosa", "Rappler, warrant against Ronald dela Rosa"), "https://www.rappler.com/philippines/icc-confirmation-warrant-bato-dela-rosa/"),
]

# Les fiches Archè dont un portrait porte la mention « Mandat d'arrêt international en cours » : nom affiché -> id du mandat
BADGE = {"Vladimir Putin": "poutine", "Benjamin Netanyahu": "netanyahou", "Hibatullah Akhundzada": "akhundzada"}

# Lien vers le mandat sur le site de la CPI : la page de la personne (/defendant/...) ou de l'affaire quand elle existe,
# sinon le communiqué de la Cour annonçant le mandat. Relevé le 12 décembre 2026 (le site de la CPI bloque les robots :
# adresses trouvées via les sources de Wikipédia et la recherche). Pas d'entrée = aucune page fiable trouvée.
_N = "https://www.icc-cpi.int/news/"
_D = "https://www.icc-cpi.int/defendant/"
_UA1 = _N + "situation-ukraine-icc-judges-issue-arrest-warrants-against-vladimir-vladimirovich-putin-and"
_UA2 = _N + "situation-ukraine-icc-judges-issue-arrest-warrants-against-sergei-ivanovich-kobylash-and"
_UA3 = _N + "situation-ukraine-icc-judges-issue-arrest-warrants-against-sergei-kuzhugetovich-shoigu-and"
_PS = _N + "situation-state-palestine-icc-pre-trial-chamber-i-rejects-state-israels-challenges"
_AF1 = _N + "situation-afghanistan-icc-pre-trial-chamber-ii-issues-arrest-warrants-haibatullah-akhundzada"
_AF2 = _N + "icc-pre-trial-chamber-ii-unseals-four-arrest-warrants-situation-afghanistan"
_TH = _N + "libya-situation-icc-pre-trial-chamber-i-unseals-six-arrest-warrants"
_GE = _N + "situation-georgia-icc-pre-trial-chamber-delivers-three-arrest-warrants"
ICC_URL = {
    "poutine": _UA1, "lvova-belova": _UA1, "kobylach": _UA2, "sokolov": _UA2, "choigou": _UA3, "guerassimov": _UA3,
    "netanyahou": _PS, "gallant": _PS, "akhundzada": _AF1, "haqqani": _AF1, "agha": _AF2, "nadim": _AF2,
    "dela-rosa": _N + "situation-philippines-icc-judges-unseal-arrest-warrant-against-ronald-marapon-dela-rosa",
    "bechir": "https://www.icc-cpi.int/sites/default/files/CaseInformationSheets/AlBashirEng.pdf",
    "kadhafi": _D + "saif-al-islam-gaddafi",
    "njeem": _N + "situation-libya-icc-arrest-warrant-against-osama-elmasry-njeem-alleged-crimes-against-humanity",
    "sneidel": _D + "sneidel", "douma": _D + "douma", "al-kani": _D + "al-khani", "al-zinkal": _D + "al-zinkal",
    "al-lahsa": _TH, "salheen": _TH, "al-shaqaqi": _TH,
    "guchmazov": _GE, "mindzaev": _GE, "sanakoev": _GE,
    "ag-ghaly": _N + "situation-mali-icc-unseals-arrest-warrant-against-iyad-ag-ghaly",
    "adam": _D + "nouradine", "kony": "https://www.icc-cpi.int/uganda/kony",
    "bett": _D + "bett",
}
# Personnes arrêtées (clé = nom anglais)
ICC_HELD = {
    "Khaled El Hishri": "https://www.icc-cpi.int/libya/el-hishri",
    "Ali Kushayb": "https://www.icc-cpi.int/darfur/abd-al-rahman",
    "Alfred Yekatom and Patrice-Edouard Ngaïssona": "https://www.icc-cpi.int/carII/yekatom-nga%C3%AFssona",
}
