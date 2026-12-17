"""Archè · rassemble les données des rubriques « Constitution », « Mode de scrutin », « Référendums » et la participation.

Sources (Wikipédia en anglais, texte brut des pages, et le service de requêtes Wikidata pour les titres français) :
- « List of electoral systems by country » : mode de scrutin de chaque fonction et chambre ;
- « List of national constitutions » : date d'entrée en vigueur et nombre de mots (Comparative Constitutions Project) ;
- les palettes « X elections » de chaque pays : dernières élections nationales et référendums, puis l'encadré
  de chaque article (participation, résultat du référendum).

Usage : python3 _build/cat_fetch.py [dossier_cache]   → écrit _build/categories.json
"""
import hashlib, json, os, re, sys, time
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import countries as C  # noqa: E402

CACHE = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/cat-cache")
CACHE.mkdir(parents=True, exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "ArcheBuild/1.0 (static site build; non-commercial)"
YEAR = 2026
ORGS = {"un", "eu", "nato", "coe", "osce", "icc", "icj", "unga", "unsc", "unsg", "ecosoc", "g7", "g20", "imf", "wb", "wto", "oecd",
        "euco", "council", "commission", "ep", "african-union", "asean", "arab-league", "mercosur", "ecowas", "aes", "western-sahara"}
# Nom anglais quand il diffère du nom de la fiche
EN = {"czechia": "Czech Republic", "ivory-coast": "Ivory Coast", "georgia": "Georgia", "ireland": "Ireland", "turkey": "Turkey",
      "bahamas": "the Bahamas", "gambia": "the Gambia", "netherlands": "the Netherlands", "philippines": "the Philippines",
      "usa": "the United States", "uk": "the United Kingdom", "uae": "the United Arab Emirates", "drc": "the Democratic Republic of the Congo",
      "congo": "the Republic of the Congo", "central-african-republic": "the Central African Republic", "dominican-republic": "the Dominican Republic",
      "maldives": "the Maldives", "comoros": "the Comoros", "vatican": "Vatican City"}


def raw(title):
    k = CACHE / ("w" + hashlib.md5(title.encode()).hexdigest())
    if k.exists():
        return k.read_text()
    x = ""
    for _ in range(5):
        try:
            r = S.get("https://en.wikipedia.org/w/index.php", params={"title": title, "action": "raw"}, timeout=60)
        except requests.RequestException:
            time.sleep(5)
            continue
        if r.status_code == 404:
            break
        if r.ok:
            x = r.text
            break
        time.sleep(5)
    m = re.match(r"#REDIRECT\s*\[\[([^\]|#]+)", x, re.I)
    if m:
        x = raw(m.group(1).strip())
    k.write_text(x)
    return x


def sparql(q):
    k = CACHE / ("s" + hashlib.md5(q.encode()).hexdigest())
    if k.exists():
        return json.loads(k.read_text())
    for _ in range(6):
        try:
            r = S.post("https://query.wikidata.org/sparql", data={"query": q, "format": "json"}, timeout=120)
        except requests.RequestException:
            time.sleep(10)
            continue
        if r.status_code in (429, 502, 503, 504):
            time.sleep(20)
            continue
        r.raise_for_status()
        d = r.json()["results"]["bindings"]
        k.write_text(json.dumps(d))
        return d
    return []


def clean(s):
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"'''?", "", s)
    return s.strip()


def en_name(k):
    return EN.get(k, C.COUNTRIES[k]["name"][1] if k in C.COUNTRIES else k)


# --- Modes de scrutin -------------------------------------------------------------------------------
def electoral_systems():
    t = raw("List of electoral systems by country").split("=== Countries ===")[1].split("\n|}")[0]
    out, cur = {}, None
    for r in t.split("\n|-")[1:]:
        cells, buf = [], None
        for ln in r.strip("\n").split("\n"):
            if ln.startswith("!"):
                m = re.search(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", ln)
                cur = m.group(1) if m else clean(ln.split("|")[-1])
                out.setdefault(cur, [])
                continue
            if ln.startswith("|"):
                if buf is not None:
                    cells.append(buf)
                body = ln[1:]
                if re.match(r"\s*(colspan|rowspan|align|style)[^|]*\|", body):
                    body = body.split("|", 1)[1]
                buf = body
            else:
                buf = (buf or "") + "\n" + ln
        if buf is not None:
            cells.append(buf)
        if cur and cells:
            out[cur].append([clean(c) for c in cells])
    return out


# --- Constitutions ----------------------------------------------------------------------------------
def constitutions():
    t = raw("List of national constitutions")
    out = {}
    for m in re.finditer(r"\{\{[Ss]ort\|([^|]+)\|\{\{flagicon\|[^}]*\}\}\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\][^}]*\}\}\s*\|\|\s*\{\{dts\|([^}]*)\}\}\s*\n\|\s*([^\n]*)", t):
        name, art, date, words = m.group(1).strip(), m.group(2).strip(), m.group(3).strip(), clean(m.group(4))
        out[name] = {"art": art, "date": iso(date), "words": re.sub(r"[^\d]", "", words) or None}
    unc = t.split("Uncodified")[1] if "Uncodified" in t else ""
    for m in re.finditer(r"\{\{flagicon\|([^}|]+)\}\}\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", unc[:20000]):
        out.setdefault(m.group(1).strip(), {"art": m.group(2).strip(), "date": None, "words": None, "uncodified": True})
    return out


MONTHS = {m: i + 1 for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])}


def iso(d):
    d = (d or "").strip()
    m = re.match(r"(\w+) (\d+), (\d{4})", d)
    if m and m.group(1) in MONTHS:
        return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"
    m = re.match(r"(\d+) (\w+) (\d{4})", d)
    if m and m.group(2) in MONTHS:
        return f"{m.group(3)}-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"
    m = re.match(r"(\d{4})", d)
    return m.group(1) if m else None


# --- Palettes d'élections ---------------------------------------------------------------------------
NAVBOX = {"poland": "Polish elections", "denmark": "Danish elections", "finland": "Finnish elections", "ireland": "Irish elections",
          "hungary": "Hungarian elections", "norway": "Norwegian elections", "ukraine": "Ukrainian elections", "georgia": "Georgian elections",
          "canada": "Canadian elections", "ethiopia": "Ethiopian elections", "sweden": "Swedish elections"}
# Dernières élections nationales fixées à la main quand la palette ne les classe pas
MANUAL = {"usa": {"pres": (2024, "2024 United States presidential election"), "leg": (2024, "2024 United States House of Representatives elections")},
          "canada": {"leg": (2025, "2025 Canadian federal election")}}
REF_SKIP = re.compile(r"Region|regional|Oromia|zone|Wondo|local|North Kosovo|Cameroons|Togoland|Batavian|autonomy", re.I)


def navbox(k):
    if k in NAVBOX:
        return NAVBOX[k], raw("Template:" + NAVBOX[k])
    for t in ([f"Elections in {en_name(k)}", f"Elections in {en_name(k).replace('the ', '')}"]):
        x = raw(t)
        if x:
            names = re.findall(r"\{\{([^{}|\n]*?elections)\s*(?:\||\}\})", x)
            names = [n.strip() for n in names if "by-election" not in n and "presidential elections" not in n.lower() or n == names[0]]
            for n in names:
                nb = raw("Template:" + n)
                if "group1" in nb or "list1" in nb:
                    return n, nb
    return None, ""


def groups(nb):
    g = {}
    for m in re.finditer(r"\|\s*group(\d+)\s*=\s*([^\n]*)\n\s*\|\s*list\1\s*=(.*?)(?=\n\s*\|\s*(?:group|list|below|above)\d*\s*=|\n\}\}\s*$)", nb, re.S):
        lab = clean(m.group(2)).replace("<br>", " ").replace("<br />", " ")
        links = re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", m.group(3))
        g[lab] = [(a.strip(), clean(b or a)) for a, b in links]
    return g


def infobox_field(t, f):
    m = re.search(r"\|\s*" + f + r"\s*=\s*([^\n]*)", t)
    return clean(m.group(1)) if m else ""


def pct(s):
    m = re.search(r"(\d{1,3}(?:[.,]\d+)?)\s*%", s or "")
    if m:
        v = float(m.group(1).replace(",", "."))
        return v if 0 < v <= 100 else None
    return None


def num(s):
    s = re.sub(r"[,\s]", "", clean(s or ""))
    m = re.match(r"(\d+)", s)
    return int(m.group(1)) if m else None


def election_info(title):
    t = raw(title)
    if not t:
        return None
    turnout = pct(infobox_field(t, "turnout")) or pct(infobox_field(t, "turnout1"))
    date = iso(infobox_field(t, "election_date") or infobox_field(t, "date"))
    return {"t": title, "turnout": turnout, "date": date}


def referendum_info(title):
    t = raw(title)
    if not t:
        return None
    n_box = len(re.findall(r"\{\{\s*Infobox referendum", t, re.I))
    date = iso(infobox_field(t, "date"))
    res = {"t": title, "date": date}
    if n_box == 1:
        y, n = num(infobox_field(t, "yes")), num(infobox_field(t, "no"))
        tot, el = num(infobox_field(t, "total")), num(infobox_field(t, "electorate"))
        if y and n:
            res["yes"] = round(100 * y / (y + n), 1)
            yt, nt = infobox_field(t, "yes_text"), infobox_field(t, "no_text")
            if yt or nt:
                res["yes_text"], res["no_text"] = yt, nt
        tp = pct(infobox_field(t, "turnout"))
        if not tp and tot and el and el > tot:
            tp = round(100 * tot / el, 1)
        if tp:
            res["turnout"] = tp
    else:
        res["multi"] = n_box > 1
    return res


def fallback_refs(nb):
    """Référendums cités n'importe où dans la palette (sous-groupes compris), depuis 1945."""
    r = []
    for a, b in re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", nb):
        a = a.strip()
        if not re.search(r"referend|plebiscite", a, re.I) or a.startswith(("Category:", "File:", "Template:")) or re.match(r"(Referendums? in|List of)", a, re.I):
            continue
        if REF_SKIP.search(a):
            continue
        y = year_of(b, a)
        if y and 1945 <= y <= YEAR:
            r.append((y, a))
    return sorted(set(r))


def year_of(text, title):
    m = re.search(r"(1[89]\d\d|20\d\d)", text or "") or re.search(r"(1[89]\d\d|20\d\d)", title)
    return int(m.group(1)) if m else None


def main():
    keys = [k for k in C.ORDER if k not in ORGS]
    es = electoral_systems()
    esl = {k.lower(): k for k in es}
    co = constitutions()
    col = {k.lower(): k for k in co}
    out = {}
    for k in keys:
        en = en_name(k)
        bare = en.replace("the ", "")
        cands = [bare, en, C.COUNTRIES.get(k, {}).get("name", ("", ""))[1] if k in C.COUNTRIES else ""]
        d = {}
        h = next((esl[c.lower()] for c in cands if c and c.lower() in esl), None)
        if h:
            d["sys"] = es[h]
        h = next((col[c.lower()] for c in cands if c and c.lower() in col), None)
        if h:
            d["const"] = co[h]
        nbname, nb = navbox(k)
        if nb:
            d["navbox"] = nbname
            g = groups(nb)
            last = {}
            for lab, links in g.items():
                low = lab.lower()
                kind = "ref" if "referend" in low or "plebiscite" in low else "pres" if "presiden" in low else \
                       "leg" if any(w in low for w in ("parliament", "legislat", "general", "national assembly", "federal", "house", "chamber", "duma", "congress", "lok sabha", "bundestag", "knesset", "riksdag", "storting", "sejm", "folketing", "dáil", "assembly elections", "majlis")) and not any(w in low for w in ("local", "municipal", "regional", "european", "landsting", "seanad", "senate", "council")) else None
                if not kind:
                    continue
                for a, b in links:
                    if "''" in b or a.startswith(("Category:", "File:")):
                        continue
                    y = year_of(b, a)
                    if not y or y > YEAR or (kind == "ref" and (y < 1945 or REF_SKIP.search(a))):
                        continue
                    last.setdefault(kind, []).append((y, a))
            for kind, (y, a) in MANUAL.get(k, {}).items():
                last[kind] = [(y, a)]
            for kind in ("pres", "leg"):
                if last.get(kind):
                    y, a = max(last[kind])
                    info = election_info(a)
                    if info:
                        info["y"] = y
                        d[kind] = info
            if not last.get("ref"):
                last["ref"] = fallback_refs(nb)
            if last.get("ref"):
                refs = sorted(set(last["ref"]))[-5:]
                d["refs"] = [dict(referendum_info(a) or {"t": a}, y=y) for y, a in refs]
        out[k] = d
        print(k, nbname, len(d.get("refs", [])), d.get("leg", {}).get("turnout"), d.get("pres", {}).get("turnout"), flush=True)
    # titres français des articles (Wikidata)
    titles = sorted({x["t"] for d in out.values() for x in d.get("refs", []) + [d.get("leg") or {}, d.get("pres") or {}] if x.get("t")} |
                    {d["const"]["art"] for d in out.values() if d.get("const")})
    fr = {}
    for i in range(0, len(titles), 80):
        vals = " ".join("<https://en.wikipedia.org/wiki/" + requests.utils.quote(t.replace(" ", "_"), safe="()',-_.!:") + ">" for t in titles[i:i + 80])
        for x in sparql(f"""SELECT ?en ?fr ?lab WHERE {{ VALUES ?en {{{vals}}} ?en schema:about ?it.
            OPTIONAL {{ ?fr schema:about ?it; schema:isPartOf <https://fr.wikipedia.org/> }} OPTIONAL {{ ?it rdfs:label ?lab FILTER(lang(?lab)="fr") }} }}"""):
            t = requests.utils.unquote(x["en"]["value"].split("/wiki/", 1)[1]).replace("_", " ")
            fr[t] = {"url": x.get("fr", {}).get("value"), "lab": x.get("lab", {}).get("value")}
    for d in out.values():
        for x in d.get("refs", []) + [d.get("leg") or {}, d.get("pres") or {}, d.get("const") or {}]:
            t = x.get("t") or x.get("art")
            if t and t in fr:
                x["fr"] = fr[t]
    (HERE / "categories.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(out), "fiches")


if __name__ == "__main__":
    main()
