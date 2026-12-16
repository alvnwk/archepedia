"""Archè · bilan des élections nationales de l'année (page « Élections de l'année »).

Source : page Wikipédia « 2026 national electoral calendar » (dates, pays, articles), puis l'encadré de chaque
article : participation, candidat ou parti arrivé en tête. Noms français des partis et personnes : Wikidata.
Seuls les pays qui ont une fiche Archè sont retenus, et seuls les scrutins déjà tenus.

Usage : python3 _build/elec2026_fetch.py [dossier_cache]   → écrit _build/elections2026.json
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cat_fetch as F  # noqa: E402  (cache, raw, sparql, iso, en_name)
import countries as C  # noqa: E402

TODAY = "2026-12-16"
MONTHS = F.MONTHS


def parse_calendar():
    t = F.raw("2026 national electoral calendar")
    out, cur_date = [], None
    month = None
    for ln in t.split("\n"):
        m = re.match(r"==\s*(\w+)\s*==", ln)
        if m and m.group(1) in MONTHS:
            month = MONTHS[m.group(1)]
            continue
        if month is None:
            continue
        m = re.match(r"\*\s*(\d{1,2})(?:[–-]\d{1,2})? (\w+):(.*)", ln)
        if m and m.group(2) in MONTHS:
            cur_date = f"2026-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"
            rest = m.group(3)
        elif ln.startswith("**") and cur_date:
            rest = ln[2:]
        else:
            continue
        rest = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", rest)
        mm = re.search(r"\[\[Elections in ([^|\]]+)\|[^\]]*\]\],\s*(.*)", rest)
        if not mm:
            continue
        country = mm.group(1).strip()
        for a, lab in re.findall(r"\[\[([^\]|]+)\|([^\]]+)\]\]", mm.group(2)):
            out.append({"date": cur_date, "country": country, "t": a.strip(), "lab": F.clean(lab)})
    return out


def leader(t, lab):
    """Vainqueur prudent : parti qui a le plus de sièges (législatives) ; candidat au meilleur score
    seulement pour un scrutin présidentiel à un seul tour dans l'article. Sinon rien."""
    box = t[:t.find("\n}}") + 3] if "{{Infobox election" in t else ""
    box = t[t.find("{{Infobox election"):] if "{{Infobox election" in t else ""

    def f(name):
        m = re.search(r"\|\s*" + name + r"\s*=\s*([^\n]*)", box)
        return m.group(1).strip() if m else ""
    best = None
    if f("seats1") or f("seats_after1"):
        for i in range(1, 15):
            v = F.num(f(f"seats{i}") or f(f"seats_after{i}"))
            p = f(f"party{i}")
            if v and p and (not best or v > best["seats"]):
                best = {"seats": v, "party": F.clean(p), "party_link": (re.search(r"\[\[([^\]|]+)", p) or [None, None])[1]}
        if best:
            tot = sum(F.num(f(f"seats{i}") or f(f"seats_after{i}")) or 0 for i in range(1, 15))
            best["of"] = F.num(f("seats_for_election")) or None
            return best
    if "round" in lab.lower() or "1data2" in box or "_round2" in box or f("percentage1_2"):
        return None
    for i in range(1, 12):
        pc = F.pct(f(f"percentage{i}") + "%") if f(f"percentage{i}") else None
        c = f(f"candidate{i}") or f(f"nominee{i}")
        if pc and c and (not best or pc > best["pct"]):
            best = {"pct": pc, "cand": F.clean(c), "cand_link": (re.search(r"\[\[([^\]|]+)", c) or [None, None])[1],
                    "party": F.clean(f(f"party{i}")), "party_link": (re.search(r"\[\[([^\]|]+)", f(f"party{i}")) or [None, None])[1]}
    return best


def main():
    keys = [k for k in C.ORDER if k not in F.ORGS]
    names = {}
    for k in keys:
        for n in (F.en_name(k), F.en_name(k).replace("the ", ""), C.COUNTRIES[k]["name"][1] if k in C.COUNTRIES else ""):
            if n:
                names[n.lower()] = k
    rows = []
    for x in parse_calendar():
        k = names.get(x["country"].lower()) or names.get(x["country"].replace("the ", "").lower())
        if not k or x["date"] > TODAY:
            continue
        t = F.raw(x["t"])
        if not t:
            continue
        x["slug"] = k
        x["turnout"] = F.pct(F.infobox_field(t, "turnout"))
        x["ongoing"] = bool(re.search(r"\{\{\s*(Current|Ongoing)", t, re.I)) or x["date"] >= TODAY
        if not x["ongoing"] and not re.search(r"referend", x["lab"], re.I):
            x["win"] = leader(t, x["lab"])
        rows.append(x)
        print(x["date"], k, x["lab"], "|", x.get("win"), x["turnout"], flush=True)
    links = sorted({v for r in rows for v in ((r.get("win") or {}).get("cand_link"), (r.get("win") or {}).get("party_link"), r["t"]) if v})
    fr = {}
    for i in range(0, len(links), 80):
        vals = " ".join("<https://en.wikipedia.org/wiki/" + F.requests.utils.quote(t.replace(" ", "_"), safe="()',-_.!:") + ">" for t in links[i:i + 80])
        for b in F.sparql(f"""SELECT ?en ?fr ?lab WHERE {{ VALUES ?en {{{vals}}} ?en schema:about ?it.
            OPTIONAL {{ ?fr schema:about ?it; schema:isPartOf <https://fr.wikipedia.org/> }} OPTIONAL {{ ?it rdfs:label ?lab FILTER(lang(?lab)="fr") }} }}"""):
            t = F.requests.utils.unquote(b["en"]["value"].split("/wiki/", 1)[1]).replace("_", " ")
            fr[t] = {"url": b.get("fr", {}).get("value"), "lab": b.get("lab", {}).get("value")}
    for r in rows:
        if r["t"] in fr:
            r["t_fr"] = fr[r["t"]]
        w = r.get("win") or {}
        for k in ("cand_link", "party_link"):
            if w.get(k) and w[k] in fr:
                w[k + "_fr"] = fr[w[k]]
    (HERE / "elections2026.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(rows), "scrutins")


if __name__ == "__main__":
    main()
