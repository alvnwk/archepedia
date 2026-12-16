"""Archè · frise des dirigeants depuis 1945 (chef de l'État, chef du gouvernement), d'après Wikidata.

Pour chaque fiche pays : l'élément Wikidata du pays (titre de l'article Wikipédia en anglais),
ses déclarations P35 (chef de l'État) et P6 (chef du gouvernement) avec dates de début et de fin,
le parti de chaque dirigeant pendant son mandat (P102 et ses dates) et la couleur du parti (P465).
Écrit _build/frise.json. Cache local (réponses brutes) pour relancer sans tout retélécharger.

Usage : python3 _build/frise_fetch.py [dossier_cache]
"""
import hashlib, json, sys, time
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import countries as C  # noqa: E402

CACHE = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/frise-cache")
CACHE.mkdir(parents=True, exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "ArcheBuild/1.0 (static site build; non-commercial)"
API = "https://www.wikidata.org/w/api.php"
START = 1945

ORGS = {"un", "eu", "nato", "coe", "osce", "icc", "icj", "unga", "unsc", "unsg", "ecosoc", "g7", "g20", "imf", "wb", "wto", "oecd",
        "euco", "council", "commission", "ep", "african-union", "asean", "arab-league", "mercosur", "ecowas", "aes", "western-sahara"}
TITLE = {"georgia": "Georgia (country)", "turkey": "Turkey", "bahamas": "The Bahamas", "france": "France", "ivory-coast": "Ivory Coast", "czechia": "Czech Republic", "ireland": "Republic of Ireland"}


def _get(params):
    key = CACHE / (hashlib.md5(json.dumps(params, sort_keys=True).encode()).hexdigest() + ".json")
    if key.exists():
        return json.loads(key.read_text())
    for i in range(8):
        r = S.get(API, params=dict(params, format="json"), timeout=60)
        if r.status_code == 429:
            time.sleep(int(r.headers.get("retry-after", "30")) + 2)
            continue
        r.raise_for_status()
        d = r.json()
        key.write_text(json.dumps(d))
        time.sleep(1.0)
        return d
    raise RuntimeError("429 persistant")


def entities(ids, props="labels|claims"):
    out, ids = {}, list(dict.fromkeys(i for i in ids if i))
    for i in range(0, len(ids), 50):
        d = _get({"action": "wbgetentities", "ids": "|".join(ids[i:i + 50]), "props": props, "languages": "fr|en|mul"})
        out.update(d.get("entities", {}))
    return out


def by_titles(titles):
    out = {}
    for i in range(0, len(titles), 50):
        d = _get({"action": "wbgetentities", "sites": "enwiki", "titles": "|".join(titles[i:i + 50]), "props": "claims", "languages": "en", "redirects": "yes"})
        for q, e in d.get("entities", {}).items():
            if q.startswith("Q"):
                t = e.get("sitelinks", {}).get("enwiki", {}).get("title")
                out[q] = e
    return out


def _t(snaks):
    for s in snaks or []:
        v = s.get("datavalue", {}).get("value", {})
        if "time" in v:
            t = v["time"].lstrip("+")
            y, m, d = t[:4], t[5:7], t[8:10]
            return f"{y}-{m if m != '00' else '01'}-{d if d != '00' else '01'}"
    return None


def terms(claims):
    out = []
    for c in claims:
        if c.get("rank") == "deprecated":
            continue
        q = c["mainsnak"].get("datavalue", {}).get("value", {}).get("id")
        qs = c.get("qualifiers", {})
        s, e = _t(qs.get("P580")), _t(qs.get("P582"))
        if q and s:
            out.append({"q": q, "s": s, "e": e})
    out.sort(key=lambda x: x["s"])
    return out


def lab(e, lang):
    l = e.get("labels", {})
    return (l.get(lang) or l.get("mul") or l.get("en") or l.get("fr") or {}).get("value", "")


def main():
    keys = ["france"] + [k for k in C.ORDER if k not in ORGS and k != "france"]
    titles = {k: TITLE.get(k, C.COUNTRIES[k]["name"][1] if k in C.COUNTRIES else k) for k in keys}
    # éléments pays
    ctry = {}
    tl = list(titles.values())
    for i in range(0, len(tl), 50):
        d = _get({"action": "wbgetentities", "sites": "enwiki", "titles": "|".join(tl[i:i + 50]), "props": "claims|sitelinks", "sitefilter": "enwiki", "redirects": "yes"})
        for q, e in d.get("entities", {}).items():
            t = e.get("sitelinks", {}).get("enwiki", {}).get("title")
            if q.startswith("Q") and t:
                ctry[t] = (q, e)
    res, people = {}, set()
    for k, t in titles.items():
        hit = ctry.get(t) or next((v for tt, v in ctry.items() if tt.lower() == t.lower()), None)
        if not hit:
            d = _get({"action": "wbgetentities", "sites": "enwiki", "titles": t, "props": "claims|sitelinks", "sitefilter": "enwiki", "redirects": "yes"})
            hit = next(((q, e) for q, e in d.get("entities", {}).items() if q.startswith("Q")), None)
        if not hit:
            print("introuvable", k, t)
            continue
        q, e = hit
        cl = e.get("claims", {})
        hs, hg = terms(cl.get("P35", [])), terms(cl.get("P6", []))
        off = {p: (cl.get(p, [{}])[0].get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id")) for p in ("P1906", "P1313")}
        res[k] = {"q": q, "hs": hs, "hg": hg, "off": off}
        people |= {x["q"] for x in hs + hg}
    print(len(res), "pays,", len(people), "personnes")
    pe = entities(sorted(people))
    parties, offices = set(), {v for r in res.values() for v in r["off"].values() if v}
    pp = {}
    for q, e in pe.items():
        lst = []
        for c in e.get("claims", {}).get("P102", []):
            if c.get("rank") == "deprecated":
                continue
            pq = c["mainsnak"].get("datavalue", {}).get("value", {}).get("id")
            if pq:
                qs = c.get("qualifiers", {})
                lst.append({"q": pq, "s": _t(qs.get("P580")), "e": _t(qs.get("P582")), "pref": c.get("rank") == "preferred"})
                parties.add(pq)
        pp[q] = lst
    pa = entities(sorted(parties | offices), props="labels|claims")
    out = {"people": {q: {"fr": lab(e, "fr"), "en": lab(e, "en")} for q, e in pe.items()},
           "parties": {}, "offices": {}, "countries": {}}
    for q in parties:
        e = pa.get(q, {})
        col = None
        for c in e.get("claims", {}).get("P465", []):
            col = c["mainsnak"].get("datavalue", {}).get("value")
            if col:
                break
        out["parties"][q] = {"fr": lab(e, "fr"), "en": lab(e, "en"), "c": ("#" + col.lstrip("#")) if col else None}
    for q in offices:
        e = pa.get(q, {})
        out["offices"][q] = {"fr": lab(e, "fr"), "en": lab(e, "en")}

    def party_at(person, s, e):
        lst = pp.get(person, [])
        mid = s if not e else s[:4]
        best = None
        for x in lst:
            if (not x["s"] or x["s"] <= (e or "9999")) and (not x["e"] or x["e"] >= s):
                if best is None or (x["s"] or "") > (best["s"] or ""):
                    best = x
        if best is None and lst:
            undated = [x for x in lst if not x["s"] and not x["e"]]
            best = next((x for x in undated if x["pref"]), undated[0] if len(undated) == 1 else None)
        return best["q"] if best else None

    for k, r in res.items():
        lanes = {}
        for lane in ("hs", "hg"):
            ts = r[lane]
            rows = []
            for i, x in enumerate(ts):
                e = x["e"] or (ts[i + 1]["s"] if i + 1 < len(ts) else None)
                if e and e[:4] < str(START):
                    continue
                rows.append({"p": x["q"], "s": x["s"], "e": e, "pa": party_at(x["q"], x["s"], e)})
            lanes[lane] = rows
        out["countries"][k] = {"q": r["q"], "off": r["off"], **lanes}
    (HERE / "frise.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print("écrit frise.json")


if __name__ == "__main__":
    main()
