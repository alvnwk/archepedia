"""Archè · récupère les indicateurs de la section « Données et statistiques » et écrit stats.json.

Sources : listes Wikipédia (qui reprennent les publications officielles) et API de la Banque mondiale.
Usage : python3 _build/stats_fetch.py [dossier_cache]
"""
import ast, json, os, re, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import countries as C

CACHE = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/arche-stats")
CACHE.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "ArcheBuild/1.0 (archepedia.eu)"}


def get(url, name):
    f = CACHE / name
    if not f.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            f.write_bytes(r.read())
        time.sleep(2)
    return f.read_text(encoding="utf-8")


def wiki(title):
    return get(f"https://en.wikipedia.org/w/index.php?title={title}&action=raw", title + ".txt")


# --- clés des fiches -----------------------------------------------------------
src = (HERE / "build.py").read_text(encoding="utf-8")
lit = lambda name: ast.literal_eval(re.search(rf"^{name} = (\{{.*?\}})\n", src, re.M | re.S).group(1))
MAP_NAMES, FLAG_ISO = lit("MAP_NAMES"), lit("FLAG_ISO")
KEYS = [k for k in C.COUNTRIES if not (C.COUNTRIES[k].get("region") or ("", ""))[1].startswith(("International", "Institutions", "Regional", "UN organs", "EU institutions"))] + ["france"]
KEYS = sorted(set(KEYS) - {"eu", "un", "euco", "council", "commission", "ep"})
NAME = {}
for k in KEYS:
    d = C.COUNTRIES.get(k)
    if d:
        NAME[d["name"][1].lower()] = k
for n, k in MAP_NAMES.items():
    NAME.setdefault(n.lower(), k)
ALIAS = {"united states": "usa", "democratic republic of the congo": "drc", "dr congo": "drc", "republic of the congo": "congo",
         "congo": "congo", "ivory coast": "ivory-coast", "côte d'ivoire": "ivory-coast", "cote d'ivoire": "ivory-coast",
         "czech republic": "czechia", "north korea": "north-korea", "south korea": "south-korea", "korea, south": "south-korea",
         "bosnia and herzegovina": "bosnia", "vatican city": "vatican", "holy see": "vatican", "turkey": "turkey", "türkiye": "turkey",
         "united kingdom": "uk", "russia": "russia", "palestine": "palestine", "state of palestine": "palestine", "myanmar": "myanmar",
         "burma": "myanmar", "east timor": "timor-leste", "the bahamas": "bahamas", "bahamas": "bahamas", "eswatini": "eswatini",
         "united arab emirates": "uae", "saudi arabia": "saudi-arabia", "taiwan": "taiwan", "macedonia": "north-macedonia",
         "north macedonia": "north-macedonia", "new zealand": "new-zealand", "south africa": "south-africa", "sri lanka": "sri-lanka",
         "dominican republic": "dominican-republic", "el salvador": "el-salvador", "costa rica": "costa-rica", "saint lucia": "saint-lucia",
         "trinidad and tobago": "trinidad-and-tobago", "papua new guinea": "papua-new-guinea", "burkina faso": "burkina-faso",
         "san marino": "san-marino", "western sahara": "western-sahara", "kyrgyzstan": "kyrgyzstan", "gambia": "gambia", "congo-brazzaville": "congo", "bosnia-herzegovina": "bosnia", "syria": "syria", "republic of moldova": "moldova",
         "the gambia": "gambia", "republic of ireland": "ireland", "ireland": "ireland", "georgia": "georgia", "greenland": "greenland"}
for n, k in ALIAS.items():
    if k in KEYS:
        NAME[n] = k


def key(name):
    n = re.sub(r"\s+", " ", name.split("|")[0]).strip().lower()
    return NAME.get(n)


FLAG = re.compile(r"\{\{\s*(?:flag|flagcountry|flagu|flag icon)\s*\|([^}|]+)[^}]*\}\}(?:\s*\[\[[^\]]*\]\])?|\{\{flagicon image\|[^}]*\}\}\s*\[\[([^\]|]+)[^\]]*\]\]", re.I)


def rows(text):
    """Découpe un tableau wikitext en lignes : (nom, cellules avant, cellules après le drapeau)."""
    for row in re.split(r"\n\|-", text):
        m = FLAG.search(row)
        if not m:
            continue
        before, after = row[:m.start()], re.sub(r"^\s*\}+", "", row[m.end():])
        cells = lambda s: [c.strip() for c in re.split(r"\n[|!]|\|\|", s) if c.strip()]
        yield (m.group(1) or m.group(2)), cells(before), cells(after)


def rk(cells):
    for c in reversed(cells):
        v = num(c)
        if v is not None:
            return int(v)
    return None


def num(cell):
    cell = re.sub(r"<span[^>]*display:\s*none[^>]*>.*?</span>", "", cell)
    cell = cell.split("|")[-1] if re.search(r"style=|rowspan|colspan|data-sort", cell) else cell
    m = re.search(r"-?\d+(?:\.\d+)?", cell.replace("'''", ""))
    return float(m.group()) if m else None


OUT = {k: {} for k in KEYS}
ALL = {}


def put(k, field, val):
    if isinstance(val, dict) and val.get("v") is None:
        return
    if isinstance(val, dict) and "y" not in val:
        ALL.setdefault(field, []).append(val["v"])
    if k and val is not None and k in OUT:
        OUT[k].setdefault(field, val)


def section(text, start, end=None):
    i = text.index(start)
    j = text.index(end, i) if end else len(text)
    return text[i:j]


# 1. Indice de fragilité des États 2024 (Fund for Peace)
t = section(wiki("List_of_countries_by_Fragile_States_Index"), "==Fragile States Index (2024)==", "|}")
for n, b, a in rows(t):
    if a:
        put(key(n), "fsi", {"v": num(a[0]), "rank": rk(b)})
# 2. Indice mondial de la paix 2026 (Institute for Economics and Peace)
t = section(wiki("Global_Peace_Index"), "2026 Global Peace Index Ranking", "|}")
for n, b, a in rows(t):
    if a and b:
        put(key(n), "gpi", {"v": num(a[0]), "rank": rk(b)})
# 3. Freedom House 2026, RSF 2025 et indice de démocratie : liste des indices de liberté
t = section(wiki("List_of_freedom_indices"), "! Country/territory", "\n|}")
for n, b, a in rows(t):
    if a:
        st = "free" if "#99f" in a[0] else "partly" if "#ff9" in a[0] else "not" if "#f99" in a[0] else None
        put(key(n), "fh", {"v": num(a[0]), "status": st})
# 4. Classement RSF 2026
t = section(wiki("World_Press_Freedom_Index"), "==Rankings and scores by country or places==", "== Analysis ==")
for n, b, a in rows(t):
    if a:
        m = re.search(r"\((\d+)\)<br>\s*([\d.]+)", a[0])
        if m:
            put(key(n), "rsf", {"v": float(m.group(2)), "rank": int(m.group(1))})
# 5. Indice de perception de la corruption 2025 (Transparency International)
t = section(wiki("Corruption_Perceptions_Index"), "Scores in the Corruption Perceptions Index for 2025", "|}")
for n, b, a in rows(t):
    if a and b:
        put(key(n), "cpi", {"v": num(a[0]), "rank": rk(b)})
# 6. Indice de développement humain (PNUD, rapport 2026, données 2025)
t = section(wiki("List_of_countries_by_Human_Development_Index"), "Human Development Index by country or territory (2025 data)", "\n|}")
last = None
for n, b, a in rows(t):
    if a:
        v = last if "%" in a[0] else num(a[0])
        last = v
        put(key(n), "hdi", {"v": v})

# 7. Banque mondiale
WB = {"wpar": "SG.GEN.PARL.ZS", "pop": "SP.POP.TOTL", "gdp": "NY.GDP.PCAP.CD", "flab": "SL.TLF.CACT.FE.ZS",
      "life": "SP.DYN.LE00.IN", "net": "IT.NET.USER.ZS", "urb": "SP.URB.TOTL.IN.ZS"}
ISO = {v.upper(): k for k, v in FLAG_ISO.items() if k in KEYS}
ISO.update({x.upper(): k for k, x in {"thailand": "th", "new-zealand": "nz", "vietnam": "vn", "philippines": "ph", "malaysia": "my",
            "jordan": "jo", "qatar": "qa", "uae": "ae", "ethiopia": "et", "kenya": "ke", "nigeria": "ng", "ecuador": "ec", "bolivia": "bo",
            "kazakhstan": "kz", "usa": "us", "mexico": "mx", "israel": "il", "ukraine": "ua", "russia": "ru", "kosovo": "xk"}.items() if k in KEYS})
for f, ind in WB.items():
    d = json.loads(get(f"https://api.worldbank.org/v2/country/all/indicator/{ind}?format=json&per_page=20000&mrnev=1", f"wb_{ind}.json"))[1]
    for x in d:
        k = ISO.get(x["country"]["id"])
        if k and x["value"] is not None and int(x["date"]) >= 2022:
            put(k, f, {"v": round(x["value"], 2), "y": int(x["date"])})

# Rangs recalculés à partir des scores (ex aequo au même rang), sur l'ensemble des pays classés.
# FSI : 1 = le plus fragile ; paix : 1 = le plus paisible ; corruption et IDH : 1 = le meilleur score.
for f, high_first in {"fsi": True, "gpi": False, "cpi": True, "hdi": True}.items():
    vals = ALL[f]
    for k in KEYS:
        x = OUT[k].get(f)
        if x:
            x["rank"] = 1 + sum(1 for y in vals if (y > x["v"] if high_first else y < x["v"]))
            x["n"] = len(vals)
for k in KEYS:
    if OUT[k].get("rsf"):
        OUT[k]["rsf"]["n"] = len(ALL["rsf"])
miss = {f: [k for k in KEYS if f not in OUT[k]] for f in ["fsi", "gpi", "fh", "rsf", "cpi", "hdi", "wpar", "pop", "gdp"]}
for f, m in miss.items():
    print(f, len(KEYS) - len(m), "/", len(KEYS), "manquants :", " ".join(m))
(HERE / "stats.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
