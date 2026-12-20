"""Schéma « Qui fait quoi » de chaque fiche pays, sur le modèle de la fiche France.

Le schéma est construit à partir du type de régime (c_cartes.REGIME), des fonctions indiquées dans
l'en-tête de la fiche, des chambres du Parlement (rubrique Parlement) et des modes de scrutin
(categories.json). Il est volontairement simplifié : chaque fiche détaille les règles et les sources.
"""
import re
from html import escape as _esc

ELECTED = {"prop", "un", "deux", "mixte", "alt", "prime"}
HOS_LABELS = ["Guide suprême", "Roi", "Reine", "Empereur", "Émir", "Sultan", "Chef de l'État", "Chef de l'État et du Parti", "Président de l'État",
              "Président de la transition", "Président du Faso", "Président", "Présidente", "Président par intérim", "Présidente par intérim", "Coprésidents", "Coprésident", "Coprésidente"]
HOG_LABELS = ["Premier ministre", "Première ministre", "Chef du gouvernement", "Cheffe du gouvernement", "Prince héritier et Premier ministre",
              "Vice-président et Premier ministre", "Président du Conseil des ministres"]
# Pas de schéma : régimes militaires ou de transition, cas trop particuliers pour un modèle commun
SKIP = {"kuwait", "iran", "afghanistan", "palestine", "bosnia", "western-sahara", "san-marino", "andorra", "vatican", "greenland"}
# Pas de dissolution possible de la chambre élue par l'exécutif
NODISS = {"norway", "switzerland", "israel", "south-africa"}
# Pas de vote de défiance contre l'exécutif
NOCENS = {"switzerland"}
# Titres à préciser
HOS_OVERRIDE = {"switzerland": (("Conseil fédéral", "Federal Council"), ("7 membres, gouvernement collégial", "7 members, a collective government"))}


def is_hos(l):
    if any(x in l for x in ("Vice", "vice", "Chambre", "Parlement", "Assemblée", "Sénat", "du Conseil", "du gouvernement", "opposition", "Prince héritier", "Ancien", "destitué", "renversé", "Halk")):
        return "Chef de l'État et du gouvernement" in l
    return l.startswith(("Président", "Présidente", "Chef de l'État", "Cheffe de l'État", "Dirigeant", "Roi", "Reine", "Émir", "Sultan", "Empereur", "Guide"))


def is_hog(l):
    return any(x in l for x in ("Premier ministre", "Première ministre", "Chancelier", "Taoiseach", "Chef du gouvernement", "Cheffe du gouvernement",
                                "Présidente du Conseil", "Président du Conseil", "Président du gouvernement", "Présidente du gouvernement")) and "Vice" not in l and "Ancien" not in l


def _facts(d):
    return {f[0][0]: f for f in d.get("facts", [])}


def _name(v):
    return re.sub(r"\s*\([^()]*\)", "", v).strip()


def _fit(t, n=30):
    return t if len(t) <= n else t[: n - 1].rstrip(" ,;:") + "…"


def model(k, d, regime, direct_pres, fams):
    """Rôles et flèches du schéma, ou None quand il n'y en a pas."""
    if k in SKIP or regime in (None, "mil"):
        return None
    F = _facts(d)
    chambers = (d.get("parl") or {}).get("chambers") or []
    if not chambers:
        lo = next((F[l] for l in ("Chambre des députés", "Assemblée nationale", "Parlement", "Congrès") if l in F), None)
        if lo is None:
            return None
        chambers = [{"name": lo[0] if lo[0][0] != "Parlement" else lo[1], "groups": []}]
        if "Sénat" in F:
            chambers.append({"name": F["Sénat"][0], "groups": []})
    hos = next((F[l] for l in HOS_LABELS if l in F), None) or next((f for l, f in F.items() if is_hos(l)), None)
    hog = next((F[l] for l in HOG_LABELS if l in F), None) or next((f for l, f in F.items() if is_hog(l)), None)
    if hos is not None and "gouvernement" in hos[0][0]:
        hog = None
    if hog is None:
        for p in (d.get("gov") or {}).get("people", []):
            rl = p.get("role", ("", ""))
            if any(x in rl[0] for x in ("Premier ministre", "Première ministre", "Chef du gouvernement", "Cheffe du gouvernement")):
                hog = (rl, (p["name"], p["name"]), ("", ""))
                break
    if hos is None and k not in HOS_OVERRIDE:
        return None
    m = {"k": k, "regime": regime}
    if k in HOS_OVERRIDE:
        m["hos"] = HOS_OVERRIDE[k]
    else:
        m["hos"] = (hos[0], (_name(hos[1][0]), _name(hos[1][1])))
    m["hog"] = (hog[0], (_name(hog[1][0]), _name(hog[1][1]))) if hog and k not in HOS_OVERRIDE else None
    tot = lambda c: sum(g[2] for g in c.get("groups", []))
    m["lower"] = (c0 := chambers[0])["name"], tot(c0)
    m["upper"] = (chambers[1]["name"], tot(chambers[1])) if len(chambers) > 1 else None
    lf, uf = fams.get("lower", []), fams.get("upper", [])
    m["lower_elected"] = (any(f in ELECTED for f in lf) or not lf) and regime not in ("unique",) and not (regime == "mon_abs" and not any(f in ELECTED for f in lf))
    if m["upper"]:
        el = sum(f in ELECTED for f in uf)
        ot = sum(f in ("ind", "nom") for f in uf)
        m["upper_mode"] = "direct" if el and el >= ot and ot == 0 else "mixed" if el and ot else "indirect"
    monarchy = regime in ("mon_parl", "mon_abs")
    m["monarchy"] = monarchy
    m["direct"] = not monarchy and (k in direct_pres or regime in ("rep_pres", "rep_semi")) and k not in HOS_OVERRIDE
    m["indirect"] = not monarchy and not m["direct"] and regime != "unique"
    m["party"] = regime == "unique"
    parl = regime in ("mon_parl", "rep_parl", "rep_semi")
    m["censure_gov"] = (parl and m["hog"] is not None and k not in NOCENS) or k in {"algeria", "tunisia", "egypt", "senegal", "cameroon", "congo", "kazakhstan", "uzbekistan"}
    m["censure_hos"] = (parl and m["hog"] is None and k not in NOCENS)
    m["impeach"] = regime == "rep_pres" and not m["censure_gov"]
    m["dissolve"] = parl and k not in NODISS
    return m


def svg(r, m, cnum=None):
    t = r.t
    L = lambda fr, en: t((fr, en))
    W = 960
    up = m["upper"] is not None
    H = 420
    o = ['<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica Neue,Helvetica,Arial,sans-serif">' % (W, H),
         '<defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#192940"/></marker>'
         '<marker id="pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#a3342a"/></marker></defs>']
    def box(x, y, w, h, l1, l2, dark=False, dashed=False, gold=False):
        fill = "#192940" if dark else ("#f6efe1" if gold else "#fff")
        stroke = "#c9a96e" if gold else "#192940"
        c1 = "#f3efe6" if dark else "#0e0e0e"
        c2 = "#c9cfd9" if dark else "#4b5462"
        fs = 15 if len(l1) <= 28 else 13.5
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}"{" stroke-dasharray=\"4 3\"" if dashed else ""}/>'
                 f'<text x="{x + w / 2}" y="{y + 27}" text-anchor="middle" font-weight="700" font-size="{fs}" fill="{c1}">{_esc(_fit(l1, 34))}</text>'
                 f'<text x="{x + w / 2}" y="{y + 47}" text-anchor="middle" font-size="12.5" fill="{c2}">{_esc(_fit(l2, 40))}</text>')
    def arrow(d, red=False, dash=False, both=False):
        col = "#a3342a" if red else "#192940"
        mk = "pr" if red else "pa"
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"{" stroke-dasharray=\"6 4\"" if dash else ""} marker-end="url(#{mk})"{f" marker-start=\"url(#{mk})\"" if both else ""}/>')
    def label(x, y, lines, red=False, anchor="start"):
        col = "#a3342a" if red else "#192940"
        for i, ln in enumerate(lines):
            o.append(f'<text x="{x}" y="{y + 16 * i}" font-size="12.5" fill="{col}" text-anchor="{anchor}">{_esc(ln)}</text>')
    seats = lambda n: (L(f"{n:,} sièges".replace(",", "\u202f"), f"{n:,} seats") if n else "")
    # boîtes
    hos_t, hos_n = m["hos"]
    if m["party"]:
        box(330, 16, 300, 56, L("Le parti au pouvoir", "The ruling party"), L("dirige l'État et désigne les candidats", "leads the state and picks the candidates"), gold=True)
    else:
        box(330, 16, 300, 56, L("Les citoyens", "Citizens"), L("élisent leurs représentants", "elect their representatives") if m["lower_elected"] else L("peu ou pas de vote national", "little or no national vote"), gold=True)
    sub_hos = t(hos_n) if isinstance(hos_n, tuple) else hos_n
    if m["monarchy"]:
        for pre in ("Le roi ", "La reine ", "King ", "Queen "):
            if sub_hos.startswith(pre):
                sub_hos = sub_hos[len(pre):]
        sub_hos = (sub_hos + " · " if sub_hos and len(sub_hos) < 22 else "") + L("fonction héréditaire", "hereditary office") if not sub_hos or len(sub_hos) < 22 else sub_hos
    box(40, 170, 250, 64, t(hos_t), sub_hos, dark=True)
    gov_sub = ((f'{t(m["hog"][0])} : {t(m["hog"][1])}' if len(t(m["hog"][0]) + t(m["hog"][1])) < 36 else t(m["hog"][1])) if m["hog"] else L("ministres choisis par le chef de l'État", "ministers chosen by the head of state"))
    if m["k"] in HOS_OVERRIDE:
        gov_sub = L("le Conseil fédéral lui-même", "the Federal Council itself")
    if m["k"] not in HOS_OVERRIDE:
        box(40, 330, 250, 64, L("Gouvernement", "Government"), gov_sub)
    ln, lt = m["lower"]
    box(380, 170, 250, 64, _name(t(ln)), seats(lt))
    if up:
        un, ut = m["upper"]
        mode = m["upper_mode"]
        msub = {"direct": seats(ut), "mixed": L(f"{ut:,} sièges, en partie élus".replace(",", "\u202f") if ut else "en partie élus", f"{ut} seats, partly elected" if ut else "partly elected"),
                "indirect": L(f"{ut} sièges, sans élection directe" if ut else "sans élection directe", f"{ut} seats, not directly elected" if ut else "not directly elected")}[mode]
        box(690, 170, 240, 64, _name(t(un)), msub)
    # flèches
    if m["party"]:
        arrow("M380 72 C300 110 200 130 175 168")
        label(230, 112, [L("dirige", "leads")])
        arrow("M520 72 L515 168")
        label(526, 120, [L("propose les candidats", "nominates the candidates")])
    else:
        if m["direct"]:
            arrow("M380 72 C300 110 200 130 175 168")
            label(232, 112, [L("élisent", "elect")])
        if m["lower_elected"]:
            arrow("M500 72 L510 168")
            label(516, 120, [L("élisent", "elect")])
        if up and m["upper_mode"] in ("direct", "mixed") and m["lower_elected"]:
            arrow("M630 60 C720 80 790 110 805 168")
            label(760, 104, [L("élisent", "elect") if m["upper_mode"] == "direct" else L("élisent en partie", "partly elect")])
    if m["k"] == "switzerland":
        arrow("M380 222 L292 222")
        label(300, 244, [L("les deux chambres", "both chambers"), L("réunies élisent", "jointly elect"), L("le Conseil fédéral", "the Federal Council")])
    elif m["indirect"] or m["party"]:
        arrow("M380 222 L292 222")
        label(300, 244, [L("élit le chef", "elects the head"), L("de l'État", "of state")] + ([L("(parfois avec", "(sometimes with"), L("d'autres élus)", "other officials)")] if m["indirect"] and not m["party"] else []))
    if m["hog"]:
        nm = L("nomme le chef du gouvernement", "appoints the head of government")
        arrow("M150 234 L150 328")
        label(160, 286, [nm])
    elif m["k"] not in HOS_OVERRIDE:
        arrow("M150 234 L150 328")
        label(160, 286, [L("nomme les ministres", "appoints the ministers")])
    if m["dissolve"]:
        arrow("M292 186 L378 186", red=True, dash=True)
        label(296, 172, [L("peut la dissoudre", "can dissolve it") + (L(" (sous conditions)", " (with limits)") if m["regime"] == "rep_parl" else "")], red=True)
    if m["censure_gov"]:
        arrow("M500 234 C480 320 370 362 292 368", red=True)
        label(492, 300, [L("peut le renverser", "can bring it down"), L("(vote de défiance)", "(no-confidence vote)")], red=True)
    if m["censure_hos"]:
        arrow("M520 234 C520 390 280 390 268 236", red=True)
        label(452, 350, [L("peut le renverser", "can remove it"), L("(vote de défiance)", "(no-confidence vote)")], red=True)
    if m["impeach"]:
        arrow("M520 234 C520 390 280 390 268 236", red=True)
        label(452, 350, [L("peut le destituer", "can remove the president"), L("(procédure exceptionnelle)", "(exceptional procedure)")], red=True)
    if m["regime"] == "mon_abs":
        arrow("M150 234 L150 328")
        if not m["lower_elected"]:
            arrow("M292 222 L378 222")
            label(298, 192, [L("nomme", "appoints"), L("ses membres", "its members")])
    if up:
        arrow("M632 202 L688 202", both=True)
        label(642, 262, [L("votent la loi", "pass laws"), L("ensemble", "together")])
    o.append("</svg>")
    return "".join(o)


def aria(r, m):
    t = r.t
    parts = []
    if m["direct"]:
        parts.append(t(("les citoyens élisent le chef de l'État", "citizens elect the head of state")))
    if m["lower_elected"]:
        parts.append(t(("les citoyens élisent la chambre basse", "citizens elect the lower house")))
    if m["indirect"]:
        parts.append(t(("le Parlement élit le chef de l'État", "parliament elects the head of state")))
    if m["hog"]:
        parts.append(t(("le chef de l'État nomme le chef du gouvernement", "the head of state appoints the head of government")))
    if m["dissolve"]:
        parts.append(t(("il peut dissoudre la chambre basse", "they can dissolve the lower house")))
    if m["censure_gov"] or m["censure_hos"]:
        parts.append(t(("la chambre basse peut renverser le gouvernement", "the lower house can bring down the government")))
    if m["impeach"]:
        parts.append(t(("le Parlement peut destituer le président", "parliament can remove the president")))
    return t(("Schéma des pouvoirs : ", "Diagram of powers: ")) + " ; ".join(parts) + "."
