"""Ligne « Renverser le gouvernement » de la page Comparer, pour les fiches sans entrée écrite à la main.

Une valeur par défaut selon le type de régime (c_cartes.REGIME), puis des précisions pays par pays.
Chaque valeur : [(titre FR, titre EN), (précision FR, précision EN)].
"""

DEFAULT = {
    "mon_parl": [("Vote de défiance", "No-confidence vote"), ("La chambre élue peut renverser le gouvernement", "The elected chamber can bring down the government")],
    "rep_parl": [("Vote de défiance", "No-confidence vote"), ("Le parlement peut renverser le gouvernement", "Parliament can bring down the government")],
    "rep_semi": [("Motion de censure", "Censure motion"), ("Votée par la chambre élue contre le gouvernement", "Passed by the elected chamber against the government")],
    "rep_pres": [("Destitution du président", "Removal of the president"), ("Procédure exceptionnelle devant le Parlement", "An exceptional procedure before parliament")],
    "mon_abs": [("Impossible", "Not possible"), ("Le souverain nomme et révoque le gouvernement", "The monarch appoints and dismisses the government")],
    "unique": [("Aucun mécanisme réel", "No real mechanism"), ("Les changements de dirigeants se décident au sein du parti au pouvoir", "Leadership changes are decided within the ruling party")],
    "mil": [("Pas de mécanisme établi", "No established mechanism"), ("Pouvoir de transition ou issu d'un coup d'État", "A transitional government or one born of a coup")],
}

_CENSURE_PRES = [("Motion de censure", "Censure motion"), ("Contre le gouvernement ; le président ne peut être que destitué, par une procédure exceptionnelle", "Against the government; the president can only be removed by an exceptional procedure")]

FALL = {
    # monarchies parlementaires
    "japan": [("Motion de défiance", "No-confidence motion"), ("Chambre des représentants : le gouvernement démissionne ou dissout dans les 10 jours", "House of Representatives: the cabinet resigns or dissolves within 10 days")],
    "morocco": [("Motion de censure", "Censure motion"), ("Votée par la Chambre des représentants", "Passed by the House of Representatives")],
    # monarchies absolues
    "kuwait": [("Impossible", "Not possible"), ("Le Parlement, qui pouvait interpeller les ministres, est suspendu depuis mai 2024", "Parliament, which could question ministers, has been suspended since May 2024")],
    "uae": [("Impossible", "Not possible"), ("Le gouvernement est nommé par le président de la fédération", "The government is appointed by the federation's president")],
    # républiques parlementaires
    "south-africa": [("Motion de défiance", "No-confidence motion"), ("L'Assemblée nationale peut renverser le président, qui dirige aussi le gouvernement", "The National Assembly can remove the president, who also leads the government")],
    "guyana": [("Motion de défiance", "No-confidence motion"), ("Le gouvernement démissionne et des élections ont lieu dans les trois mois", "The government resigns and elections follow within three months")],
    "suriname": [("Destitution du président", "Removal of the president"), ("Procédure exceptionnelle devant l'Assemblée nationale, qui l'a élu", "An exceptional procedure before the National Assembly, which elected the president")],
    "pakistan": [("Motion de défiance", "No-confidence motion"), ("Votée par l'Assemblée nationale ; Imran Khan renversé ainsi en avril 2022", "Passed by the National Assembly; Imran Khan was ousted this way in April 2022")],
    "india": [("Motion de défiance", "No-confidence motion"), ("Votée par la Lok Sabha, la chambre basse", "Passed by the Lok Sabha, the lower house")],
    # semi-présidentiels
    "taiwan": [("Motion de défiance", "No-confidence motion"), ("Le Yuan législatif peut renverser le Premier ministre ; le président peut alors le dissoudre", "The Legislative Yuan can bring down the premier; the president may then dissolve it")],
    "drc": [("Motion de censure", "Censure motion"), ("Votée par l'Assemblée nationale contre le gouvernement", "Passed by the National Assembly against the government")],
    "palestine": [("Aucun en pratique", "None in practice"), ("Le Conseil législatif palestinien a été dissous en 2018", "The Palestinian Legislative Council was dissolved in 2018")],
    # présidentiels
    "brazil": [("Destitution (impeachment)", "Impeachment"), ("Votée par la Chambre, jugée par le Sénat ; Dilma Rousseff en 2016", "Voted by the Chamber, tried by the Senate; Dilma Rousseff in 2016")],
    "south-korea": [("Destitution", "Impeachment"), ("Votée par l'Assemblée, confirmée par la Cour constitutionnelle ; Park Geun-hye en 2017, Yoon Suk Yeol en 2025", "Voted by the Assembly, upheld by the Constitutional Court; Park Geun-hye in 2017, Yoon Suk Yeol in 2025")],
    "peru": [("Vacance présidentielle", "Presidential vacancy"), ("Le Congrès peut destituer le président pour « incapacité morale » ; plusieurs fois depuis 2018", "Congress can remove the president for \"moral incapacity\"; several times since 2018")],
    "paraguay": [("Procès politique", "Political trial"), ("Le Congrès a destitué le président Santiago Peña le 6 novembre 2026", "Congress removed President Santiago Peña on 6 November 2026")],
    "ecuador": [("Destitution ou « mort croisée »", "Impeachment or \"mutual death\""), ("L'Assemblée peut destituer le président, qui peut lui-même la dissoudre : des élections anticipées suivent", "The Assembly can remove the president, who can in turn dissolve it: early elections follow")],
    "philippines": [("Destitution (impeachment)", "Impeachment"), ("Votée par la Chambre, jugée par le Sénat ; la vice-présidente Sara Duterte a été destituée le 17 décembre 2026", "Voted by the House, tried by the Senate; Vice President Sara Duterte was removed on 17 December 2026")],
    "kenya": [("Destitution", "Impeachment"), ("Votée par le Parlement ; le vice-président Rigathi Gachagua a été destitué en 2024", "Voted by Parliament; Deputy President Rigathi Gachagua was removed in 2024")],
    "indonesia": [("Destitution", "Impeachment"), ("Par l'Assemblée consultative du peuple (MPR), après avis de la Cour constitutionnelle", "By the People's Consultative Assembly (MPR), after a Constitutional Court ruling")],
    "algeria": _CENSURE_PRES, "tunisia": _CENSURE_PRES, "egypt": _CENSURE_PRES, "senegal": _CENSURE_PRES, "cameroon": _CENSURE_PRES,
    "congo": _CENSURE_PRES, "kazakhstan": _CENSURE_PRES, "uzbekistan": _CENSURE_PRES,
    # partis uniques et théocratie
    "vietnam": [("Aucun mécanisme réel", "No real mechanism"), ("L'Assemblée peut formellement révoquer les dirigeants ; les décisions se prennent au Parti communiste", "The Assembly can formally dismiss leaders; decisions are made within the Communist Party")],
    "iran": [("Destitution par le Majlis", "Impeachment by the Majlis"), ("Le Parlement peut destituer des ministres et, sous conditions, le président ; le Guide suprême a le dernier mot", "Parliament can impeach ministers and, under conditions, the president; the Supreme Leader has the final say")],
    "afghanistan": [("Aucun", "None"), ("Le chef suprême des talibans nomme et révoque seul les responsables", "The Taliban supreme leader alone appoints and dismisses officials")],
    # transitions
    "madagascar": [("Pas de mécanisme établi", "No established mechanism"), ("Transition militaire ; l'Assemblée nationale avait destitué Andry Rajoelina en octobre 2025", "Military transition; the National Assembly had impeached Andry Rajoelina in October 2025")],
    "western-sahara": [("Sans objet", "Not applicable"), ("Territoire au statut non réglé, contrôlé en majorité par le Maroc", "A territory of unsettled status, mostly controlled by Morocco")],
    "greenland": [("Vote de défiance", "No-confidence vote"), ("L'Inatsisartut peut renverser le gouvernement groenlandais", "The Inatsisartut can bring down the Greenlandic government")],
}


def fall(k, regime_of):
    if k in FALL:
        return FALL[k]
    t = regime_of.get(k)
    return DEFAULT.get(t)
