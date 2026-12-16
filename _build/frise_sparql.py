"""Archè · complète la frise des dirigeants avec le service de requêtes Wikidata.

Les éléments « pays » de Wikidata ne listent souvent que les derniers dirigeants. On repart donc des
fonctions (P1906 : fonction de chef de l'État, P1313 : fonction de chef du gouvernement) et on cherche
toutes les personnes qui les ont occupées (P39, avec dates), puis leur parti (P102, avec dates) et la
couleur du parti (P465). Les dirigeants trouvés sur l'élément pays (frise_fetch.py) sont conservés.

Usage : python3 _build/frise_sparql.py [dossier_cache]   (après frise_fetch.py)
"""
import hashlib, json, sys, time
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
CACHE = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/frise-cache") / "sparql"
CACHE.mkdir(parents=True, exist_ok=True)
sys.argv = sys.argv[:1] + [str(CACHE.parent)]
import frise_fetch as F  # noqa: E402

S = requests.Session()
S.headers["User-Agent"] = "ArcheBuild/1.0 (static site build; non-commercial)"
TODAY = "2026-12-16"


def sparql(q):
    key = CACHE / (hashlib.md5(q.encode()).hexdigest() + ".json")
    if key.exists():
        return json.loads(key.read_text())
    for i in range(6):
        try:
            r = S.post("https://query.wikidata.org/sparql", data={"query": q, "format": "json"}, timeout=120)
        except requests.RequestException:
            time.sleep(10)
            continue
        if r.status_code in (429, 503, 502, 504):
            time.sleep(int(r.headers.get("retry-after", "20")) + 3)
            continue
        r.raise_for_status()
        d = r.json()["results"]["bindings"]
        key.write_text(json.dumps(d))
        time.sleep(1)
        return d
    raise RuntimeError("sparql indisponible")


def qid(u):
    return u.rsplit("/", 1)[-1]


def day(v):
    return v[:10] if v and not v.startswith("http") else None


def main():
    old = json.loads((HERE / "frise.json").read_text(encoding="utf-8"))
    cq = {k: c["q"] for k, c in old["countries"].items()}
    vals = " ".join(f"wd:{q}" for q in cq.values())
    offs = sparql(f"""SELECT ?c ?role ?o WHERE {{ VALUES ?c {{{vals}}}
      {{ ?c wdt:P1906 ?o. BIND("hs" AS ?role) }} UNION {{ ?c wdt:P1313 ?o. BIND("hg" AS ?role) }} }}""")
    office = {}
    for b in offs:
        office.setdefault(qid(b["c"]["value"]), {}).setdefault(b["role"]["value"], set()).add(qid(b["o"]["value"]))
    allo = sorted({o for d in office.values() for s in d.values() for o in s})
    print(len(office), "pays avec fonctions,", len(allo), "fonctions")
    hold = []
    for i in range(0, len(allo), 60):
        v = " ".join(f"wd:{o}" for o in allo[i:i + 60])
        hold += sparql(f"""SELECT ?o ?p ?s ?e WHERE {{ VALUES ?o {{{v}}}
          ?p p:P39 ?st. ?st ps:P39 ?o; pq:P580 ?s. OPTIONAL {{ ?st pq:P582 ?e }}
          FILTER NOT EXISTS {{ ?st wikibase:rank wikibase:DeprecatedRank }}
          FILTER(YEAR(?s) >= 1900) }}""")
    by_off = {}
    for b in hold:
        by_off.setdefault(qid(b["o"]["value"]), []).append({"q": qid(b["p"]["value"]), "s": day(b["s"]["value"]), "e": day(b.get("e", {}).get("value"))})
    # fusion par pays et par rôle
    lanes = {}
    for k, q in cq.items():
        for role in ("hs", "hg"):
            rows = [dict(p=x["p"], s=x["s"], e=x["e"]) for x in old["countries"][k][role]]
            for o in office.get(q, {}).get(role, ()):
                for x in by_off.get(o, []):
                    if not x["s"]:
                        continue
                    if any(r["p"] == x["q"] and abs(int(r["s"][:4]) - int(x["s"][:4])) <= 1 for r in rows):
                        continue
                    rows.append({"p": x["q"], "s": x["s"], "e": x["e"]})
            rows.sort(key=lambda r: r["s"])
            lanes[(k, role)] = rows
    people = sorted({r["p"] for rows in lanes.values() for r in rows})
    print(len(people), "personnes")
    lab, pp = {}, {}
    for i in range(0, len(people), 250):
        v = " ".join(f"wd:{p}" for p in people[i:i + 250])
        for b in sparql(f"""SELECT ?p ?fr ?en WHERE {{ VALUES ?p {{{v}}}
            OPTIONAL {{ ?p rdfs:label ?fr FILTER(LANG(?fr)="fr") }} OPTIONAL {{ ?p rdfs:label ?en FILTER(LANG(?en)="en") }} OPTIONAL {{ ?p rdfs:label ?mul FILTER(LANG(?mul)="mul") }} }}"""):
            m = b.get("mul", {}).get("value", "")
            lab[qid(b["p"]["value"])] = {"fr": b.get("fr", {}).get("value", "") or m, "en": b.get("en", {}).get("value", "") or m}
        for b in sparql(f"""SELECT ?p ?pa ?s ?e ?rk WHERE {{ VALUES ?p {{{v}}}
            ?p p:P102 ?st. ?st ps:P102 ?pa; wikibase:rank ?rk. OPTIONAL {{ ?st pq:P580 ?s }} OPTIONAL {{ ?st pq:P582 ?e }}
            FILTER(?rk != wikibase:DeprecatedRank) }}"""):
            pp.setdefault(qid(b["p"]["value"]), []).append({"q": qid(b["pa"]["value"]), "s": day(b.get("s", {}).get("value")), "e": day(b.get("e", {}).get("value")),
                                                            "pref": b["rk"]["value"].endswith("PreferredRank")})
    parties = sorted({x["q"] for v in pp.values() for x in v})
    pal = {}
    for i in range(0, len(parties), 250):
        v = " ".join(f"wd:{p}" for p in parties[i:i + 250])
        for b in sparql(f"""SELECT ?pa ?fr ?en ?c WHERE {{ VALUES ?pa {{{v}}}
            OPTIONAL {{ ?pa rdfs:label ?fr FILTER(LANG(?fr)="fr") }} OPTIONAL {{ ?pa rdfs:label ?en FILTER(LANG(?en)="en") }} OPTIONAL {{ ?pa rdfs:label ?mul FILTER(LANG(?mul)="mul") }} OPTIONAL {{ ?pa wdt:P465 ?c }} }}"""):
            q = qid(b["pa"]["value"])
            if q not in pal or (not pal[q]["c"] and b.get("c")):
                c = b.get("c", {}).get("value")
                m = b.get("mul", {}).get("value", "")
                pal[q] = {"fr": b.get("fr", {}).get("value", "") or m, "en": b.get("en", {}).get("value", "") or m, "c": ("#" + c.lstrip("#")) if c else None}
    ofl = {}
    if allo:
        v = " ".join(f"wd:{o}" for o in allo)
        for b in sparql(f"""SELECT ?o ?fr ?en WHERE {{ VALUES ?o {{{v}}}
            OPTIONAL {{ ?o rdfs:label ?fr FILTER(LANG(?fr)="fr") }} OPTIONAL {{ ?o rdfs:label ?en FILTER(LANG(?en)="en") }} }}"""):
            ofl[qid(b["o"]["value"])] = {"fr": b.get("fr", {}).get("value", ""), "en": b.get("en", {}).get("value", "")}

    def party_at(person, s, e):
        lst = pp.get(person, [])
        best = None
        for x in lst:
            if (not x["s"] or x["s"] <= (e or "9999")) and (not x["e"] or x["e"] >= s):
                if x["s"] or x["e"]:
                    if best is None or (x["s"] or "") > (best["s"] or ""):
                        best = x
        if best is None:
            und = [x for x in lst if not x["s"] and not x["e"]]
            best = next((x for x in und if x["pref"]), und[0] if len({x["q"] for x in und}) == 1 else None)
        return best["q"] if best else None

    out = {"people": lab, "parties": pal, "offices": ofl, "countries": {}}
    for k, q in cq.items():
        c = {"q": q, "off": {}}
        for role, prop in (("hs", "P1906"), ("hg", "P1313")):
            os_ = sorted(office.get(q, {}).get(role, ()))
            c["off"][prop] = os_[0] if len(os_) == 1 else None
            ts, rows = lanes[(k, role)], []
            for i, x in enumerate(ts):
                nxt = next((y["s"] for y in ts[i + 1:] if y["s"] > x["s"]), None)
                e = x["e"] or nxt
                if e and e[:4] < "1945":
                    continue
                if not x["e"] and not nxt and x is not ts[-1]:
                    continue
                rows.append({"p": x["p"], "s": x["s"], "e": e, "pa": party_at(x["p"], x["s"], e or TODAY)})
            c[role] = rows
        out["countries"][k] = c
    (HERE / "frise.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print("écrit frise.json")


if __name__ == "__main__":
    main()
