"""Archè · appartenances internationales des pays (situation au 16 décembre 2026).

Chaque organisation : nom, fiche Archè éventuelle, page officielle des membres, membres (identifiants des fiches),
et les membres suspendus. Seuls les membres de plein droit sont listés (pas les observateurs ni les candidats).
"""

ORGS = [
    # (clé, (fr, en), fiche Archè, source officielle, membres, suspendus)
    ("un", ("Nations unies (ONU)", "United Nations (UN)"), "un", "https://www.un.org/fr/about-us/member-states", "*", set()),
    ("eu", ("Union européenne", "European Union"), "eu", "https://european-union.europa.eu/principles-countries-history/eu-countries_fr",
     "france germany spain italy netherlands belgium poland portugal sweden austria greece denmark finland ireland czechia hungary romania bulgaria croatia cyprus estonia latvia lithuania luxembourg malta slovakia slovenia", set()),
    ("nato", ("OTAN", "NATO"), "nato", "https://www.nato.int/cps/fr/natohq/topics_52044.htm",
     "usa canada uk france germany italy spain portugal netherlands belgium luxembourg denmark norway iceland poland czechia hungary slovakia slovenia romania bulgaria croatia albania montenegro north-macedonia estonia latvia lithuania greece turkey finland sweden", set()),
    ("coe", ("Conseil de l'Europe", "Council of Europe"), "coe", "https://www.coe.int/fr/web/about-us/our-member-states",
     "france germany uk spain italy netherlands belgium poland portugal sweden austria greece denmark finland ireland czechia hungary romania switzerland norway bulgaria croatia cyprus estonia latvia lithuania luxembourg malta slovakia slovenia iceland ukraine moldova serbia bosnia montenegro north-macedonia albania andorra monaco san-marino liechtenstein turkey georgia armenia azerbaijan", set()),
    ("osce", ("OSCE", "OSCE"), "osce", "https://www.osce.org/fr/participating-states",
     "france germany uk spain italy netherlands belgium poland portugal sweden austria greece denmark finland ireland czechia hungary romania switzerland norway bulgaria croatia cyprus estonia latvia lithuania luxembourg malta slovakia slovenia iceland ukraine moldova belarus russia serbia bosnia montenegro north-macedonia albania andorra monaco san-marino liechtenstein vatican turkey georgia armenia azerbaijan usa canada kazakhstan uzbekistan turkmenistan kyrgyzstan tajikistan mongolia", set()),
    ("oecd", ("OCDE", "OECD"), "oecd", "https://www.oecd.org/fr/about/members-partners.html",
     "australia austria belgium canada chile colombia costa-rica czechia denmark estonia finland france germany greece hungary iceland ireland israel italy japan south-korea latvia lithuania luxembourg mexico netherlands new-zealand norway poland portugal slovakia slovenia spain sweden switzerland turkey uk usa", set()),
    ("g7", ("G7", "G7"), "g7", "https://www.elysee.fr/g7", "usa canada uk france germany italy japan", set()),
    ("g20", ("G20", "G20"), "g20", "https://g20.org/about-g20/",
     "argentina australia brazil canada china france germany india indonesia italy japan mexico russia saudi-arabia south-africa south-korea turkey uk usa", set()),
    ("brics", ("BRICS", "BRICS"), "brics", "https://en.wikipedia.org/wiki/BRICS",
     "brazil russia india china south-africa egypt ethiopia iran uae indonesia", set()),
    ("commonwealth", ("Commonwealth", "Commonwealth of Nations"), "commonwealth", "https://thecommonwealth.org/our-member-countries",
     "uk canada australia new-zealand india pakistan bangladesh south-africa nigeria ghana kenya rwanda cameroon malaysia singapore brunei cyprus malta jamaica bahamas trinidad-and-tobago dominica saint-lucia guyana belize papua-new-guinea sri-lanka maldives", set()),
    ("oif", ("Francophonie (OIF)", "Francophonie (OIF)"), "oif", "https://www.francophonie.org/88-etats-et-gouvernements-125",
     "france belgium switzerland luxembourg monaco andorra canada romania bulgaria albania north-macedonia moldova armenia greece lebanon egypt tunisia morocco madagascar congo senegal drc cameroon ivory-coast rwanda haiti dominica saint-lucia vietnam ghana cambodia laos", set()),
    ("au", ("Union africaine", "African Union"), "african-union", "https://au.int/fr/member_states/countryprofiles2",
     "algeria morocco madagascar burkina-faso congo senegal drc sudan mali niger tunisia egypt ethiopia nigeria kenya ivory-coast ghana rwanda libya cameroon south-africa",
     {"mali", "burkina-faso", "niger", "sudan", "madagascar"}),
    ("ecowas", ("CEDEAO", "ECOWAS"), "ecowas", "https://ecowas.int/member-states/?lang=fr", "senegal nigeria ivory-coast ghana", set()),
    ("aes", ("Alliance des États du Sahel", "Alliance of Sahel States"), "aes", "https://en.wikipedia.org/wiki/Alliance_of_Sahel_States", "mali burkina-faso niger", set()),
    ("eac", ("Communauté d'Afrique de l'Est", "East African Community"), "eac", "https://www.eac.int/eac-partner-states", "kenya rwanda drc", set()),
    ("sadc", ("SADC (Afrique australe)", "SADC (Southern Africa)"), "sadc", "https://www.sadc.int/member-states", "south-africa drc madagascar", set()),
    ("arab", ("Ligue arabe", "Arab League"), "arab-league", "https://en.wikipedia.org/wiki/Arab_League",
     "algeria morocco tunisia egypt libya sudan saudi-arabia uae qatar kuwait oman bahrain yemen jordan iraq syria lebanon palestine", set()),
    ("gcc", ("Conseil de coopération du Golfe", "Gulf Cooperation Council"), "gcc", "https://www.gcc-sg.org/", "saudi-arabia uae qatar kuwait oman bahrain", set()),
    ("opec", ("OPEP", "OPEC"), "opec", "https://www.opec.org/opec_web/en/about_us/25.htm", "algeria congo iran iraq kuwait libya nigeria saudi-arabia venezuela", set()),
    ("asean", ("ASEAN", "ASEAN"), "asean", "https://asean.org/member-states/", "brunei indonesia malaysia philippines singapore thailand vietnam myanmar cambodia laos east-timor", set()),
    ("sco", ("Organisation de coopération de Shanghai", "Shanghai Cooperation Organisation"), "sco", "https://eng.sectsco.org/",
     "china russia india pakistan iran kazakhstan uzbekistan kyrgyzstan tajikistan belarus", set()),
    ("oas", ("Organisation des États américains", "Organization of American States"), "oas", "https://www.oas.org/fr/etats_membres/default.asp",
     "usa canada mexico brazil argentina colombia chile peru ecuador bolivia uruguay paraguay guatemala belize honduras el-salvador costa-rica panama dominican-republic jamaica bahamas trinidad-and-tobago dominica saint-lucia guyana suriname haiti", set()),
    ("mercosur", ("Mercosur", "Mercosur"), "mercosur", "https://www.mercosur.int/fr/", "argentina brazil paraguay uruguay bolivia venezuela", {"venezuela"}),
    ("caricom", ("CARICOM (Caraïbes)", "CARICOM (Caribbean)"), "caricom", "https://caricom.org/member-states-and-associate-members/",
     "jamaica bahamas trinidad-and-tobago dominica saint-lucia guyana suriname belize haiti", set()),
]

NOT_UN = {"kosovo", "taiwan", "palestine", "vatican", "greenland", "western-sahara"}
UN_OBS = {"palestine": ("État observateur à l'ONU", "UN observer state"), "vatican": ("État observateur à l'ONU (Saint-Siège)", "UN observer state (Holy See)")}


def memberships(slug):
    """Liste (clé, nom, fiche, source, suspendu) des organisations dont le pays est membre."""
    out = []
    for key, name, page, url, members, susp in ORGS:
        if members == "*":
            ok = slug not in NOT_UN
        else:
            ok = slug in members.split()
        if ok:
            out.append((key, name, page, url, slug in susp))
    return out
