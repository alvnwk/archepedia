"""Archè · page Prochaines élections et pages par pays (FR, EN).

Les élections viennent des rubriques « À venir » des fiches (build.py, calendar_items) : seules les élections
nationales sont retenues (LOCAL écarte les scrutins locaux et les étapes qui ne sont pas un vote).
Ce fichier n'ajoute que ce que les fiches ne disent pas : fuseau horaire et heures d'ouverture des bureaux
(clé : pays, date ISO), avec leur source, et quelques textes propres à la France, dont la fiche est construite à part.
"""
import re

# Scrutins écartés : locaux, partiels, primaires, étapes qui ne sont pas un vote national.
LOCAL = re.compile(r"(locales|municipales|communales|provinciales|régionales|gouverneur|départementales|investiture|partielles|primaires|"
                   r"Conseil pour|État de|Votations|possibles|européennes$)", re.I)

# (pays, date) -> fuseau (décalage UTC ce jour-là), ouverture, fermeture, précision FR/EN, source.
# Ouverture et fermeture à None : heure non publiée ou variable ; le compte à rebours vise alors minuit, heure locale.
HOURS = {
    ("indonesia", "2026-12-11"): ("+07:00", None, None, ("Vote des membres de l'Assemblée délibérative du peuple (MPR), à Jakarta.",
                                                        "Vote by members of the People's Consultative Assembly (MPR), in Jakarta."), None),
    ("serbia", "2026-12-27"): ("+01:00", "07:00", "20:00", ("Les électeurs encore dans la file à 20 h peuvent voter.", "Voters still queuing at 8 pm may vote."),
                               ("Commission électorale de la République (RIK)", "https://rik.parlament.gov.rs/tekst/en/275/presidential-elections.php")),
    ("nigeria", "2027-01-16"): ("+01:00", "08:30", "14:30", ("Accréditation et vote se déroulent en même temps ; les électeurs dans la file à 14 h 30 peuvent voter.",
                                                           "Accreditation and voting take place together; voters queuing at 2.30 pm may vote."),
                                ("INEC, éducation des électeurs", "https://inecnigeria.org/voters/education")),
    ("germany", "2027-01-30"): ("+01:00", None, None, ("Vote de l'Assemblée fédérale (Bundesversammlung), à Berlin : 630 députés et autant de délégués des Länder.",
                                                     "Vote by the Federal Convention (Bundesversammlung), in Berlin: 630 MPs and as many delegates from the Länder."), None),
    ("estonia", "2027-03-07"): ("+02:00", "09:00", "20:00", ("Jour du scrutin ; le vote anticipé et le vote en ligne ont lieu les jours précédents.",
                                                           "Election day; advance and online voting take place in the preceding days."),
                                ("Loi sur l'élection du Riigikogu", "https://www.riigiteataja.ee/en/eli/ee/514122020002/consolide")),
    ("finland", "2027-04-18"): ("+03:00", "09:00", "20:00", ("Jour du scrutin ; le vote anticipé a lieu la semaine précédente.", "Election day; advance voting takes place the week before."),
                                ("Ministère de la Justice, vaalit.fi", "https://vaalit.fi/en/frontpage")),
    ("france", "2027-04-18"): ("+02:00", "08:00", "19:00", ("Jusqu'à 20 h dans les grandes villes.", "Until 8 pm in large cities."),
                               ("Service-public.fr", "https://www.service-public.fr/particuliers/vosdroits/F1939")),
    ("france", "2027-05-02"): ("+02:00", "08:00", "19:00", ("Jusqu'à 20 h dans les grandes villes.", "Until 8 pm in large cities."),
                               ("Service-public.fr", "https://www.service-public.fr/particuliers/vosdroits/F1939")),
    ("kenya", "2027-08-10"): ("+03:00", "06:00", "17:00", ("Les électeurs encore dans la file à 17 h peuvent voter.", "Voters still queuing at 5 pm may vote."),
                              ("IEBC", "https://www.iebc.or.ke/")),
    ("palestine", "2027-09-11"): ("+03:00", None, None, None, None),
    ("switzerland", "2027-10-24"): ("+02:00", None, None, ("La plupart des électeurs votent par correspondance ; les bureaux ouvrent le dimanche matin, avec des horaires fixés par chaque canton.",
                                                          "Most voters vote by post; polling stations open on Sunday morning, with hours set by each canton."),
                                    ("Chancellerie fédérale", "https://www.ch.ch/fr/votations-et-elections/")),
    ("lithuania", "2028-10-08"): ("+03:00", "07:00", "20:00", None, ("Commission électorale centrale", "https://www.vrk.lt/en/")),
    ("usa", "2028-11-07"): ("-05:00", None, None, ("Les horaires varient selon les États ; le compte à rebours vise minuit, heure de Washington.",
                                                 "Hours vary by state; the countdown is to midnight, Washington time."), None),
    ("sweden", "2030-09-08"): ("+02:00", "08:00", "20:00", None, ("Autorité électorale (Valmyndigheten)", "https://www.val.se/servicelankar/otherlanguages/englishengelska.4.2bd8e2a516e5ae9dcb3d3f3.html")),
}

# France : sa fiche est construite à part ; voici ce que les autres fiches donnent dans « Élections ».
FRANCE_SYSTEMS = [
    {"k": ("Présidentielle", "Presidential"), "h": ("Scrutin majoritaire à deux tours", "Two-round majority vote"),
     "p": ("Est élu au premier tour le candidat qui obtient la majorité absolue des suffrages exprimés ; sinon, les deux premiers s'affrontent au second tour, deux semaines plus tard.",
           "A candidate who wins an absolute majority of valid votes in the first round is elected; otherwise the top two face a run-off two weeks later.")},
    {"k": ("Candidatures", "Candidacies"), "h": ("500 parrainages", "500 sponsorships"),
     "p": ("Chaque candidat doit réunir 500 signatures d'élus (maires, parlementaires…) venant d'au moins 30 départements ou collectivités d'outre-mer, publiées par le Conseil constitutionnel.",
           "Each candidate needs 500 signatures from elected officials (mayors, MPs…) from at least 30 departments or overseas territories, published by the Constitutional Council.")},
    {"k": ("Mandat", "Term"), "h": ("Cinq ans, deux mandats consécutifs au plus", "Five years, two consecutive terms at most"),
     "p": ("Depuis la révision constitutionnelle de 2008, nul ne peut exercer plus de deux mandats consécutifs : Emmanuel Macron, élu en 2017 et réélu en 2022, ne peut pas se représenter.",
           "Since the 2008 constitutional amendment, no one may serve more than two consecutive terms: Emmanuel Macron, elected in 2017 and re-elected in 2022, cannot run again.")},
]
FRANCE_SRC = [("Constitution, articles 6 et 7", "https://www.conseil-constitutionnel.fr/le-bloc-de-constitutionnalite/texte-integral-de-la-constitution-du-4-octobre-1958-en-vigueur"),
              ("Service-public.fr", "https://www.service-public.fr/particuliers/vosdroits/F1939")]
