"""Archè · sexe (P21) et date de naissance (P569) des dirigeants de la frise, pour la page « Records et repères ».

Usage : python3 _build/people_fetch.py [dossier_cache]  → écrit _build/people_extra.json
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cat_fetch as F  # noqa: E402

def main():
    fr = json.loads((HERE / "frise.json").read_text(encoding="utf-8"))
    qs = sorted(fr["people"])
    out = {}
    for i in range(0, len(qs), 200):
        vals = " ".join("wd:" + q for q in qs[i:i + 200])
        for b in F.sparql(f"SELECT ?p ?g ?b ?d WHERE {{ VALUES ?p {{{vals}}} OPTIONAL {{ ?p wdt:P21 ?g }} OPTIONAL {{ ?p wdt:P569 ?b }} OPTIONAL {{ ?p wdt:P570 ?d }} }}"):
            q = b["p"]["value"].rsplit("/", 1)[1]
            x = out.setdefault(q, {})
            g = b.get("g", {}).get("value", "").rsplit("/", 1)[-1]
            if g:
                x["f"] = g in ("Q6581072", "Q1052281")
            if b.get("b") and "b" not in x:
                x["b"] = b["b"]["value"][:10]
            if b.get("d") and "d" not in x:
                x["d"] = b["d"]["value"][:10]
    (HERE / "people_extra.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(qs), "personnes,", sum(1 for x in out.values() if x.get("f")), "femmes")

if __name__ == "__main__":
    main()
