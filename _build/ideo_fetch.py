"""Archè · idéologies des partis, d'après la rubrique « ideology » de l'infobox Wikipédia de chaque parti.

Écrit ideologies.json : {"<pays>|<nom anglais du parti>": {"en": [...], "fr": [...], "wp": "<titre de l'article>"}}.
Les intitulés français et anglais viennent du dictionnaire ideo_fr.py.
Usage : python3 _build/ideo_fetch.py [dossier_cache]
"""
import hashlib, json, urllib.error, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import countries as C

CACHE = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/arche-ideo")
CACHE.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "ArcheBuild/1.0 (archepedia.eu)"}
API = "https://en.wikipedia.org/w/api.php?"


def api(params):
    url = API + urllib.parse.urlencode({**params, "format": "json", "formatversion": "2"})
    f = CACHE / (hashlib.md5(url.encode()).hexdigest() + ".json")
    if f.exists():
        return json.loads(f.read_text())
    for i in range(8):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                d = json.load(r)
            f.write_text(json.dumps(d))
            time.sleep(1.5)
            return d
        except Exception as ex:
            print("retry", i, ex, flush=True)
            time.sleep(10 * (i + 1))
    raise SystemExit("API injoignable")


def raw(title):
    """Wikitext brut d'un article (redirections suivies), ou None."""
    for _ in range(3):
        f = CACHE / ("raw_" + hashlib.md5(title.encode()).hexdigest() + ".txt")
        if f.exists():
            t = f.read_text()
        else:
            url = "https://en.wikipedia.org/w/index.php?" + urllib.parse.urlencode({"title": title, "action": "raw"})
            t = ""
            for i in range(6):
                try:
                    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                        t = r.read().decode("utf-8")
                    break
                except urllib.error.HTTPError as ex:
                    if ex.code == 404:
                        break
                    print("retry", i, ex, flush=True)
                    time.sleep(15 * (i + 1))
            f.write_text(t)
            time.sleep(0.4)
        m = re.match(r"\s*#REDIRECT\s*\[\[([^\]#|]+)", t, re.I)
        if not m:
            return (title, t) if t else None
        title = m.group(1).strip()
    return None


def pages(titles):
    out = {}
    for t in titles:
        x = raw(t)
        if x:
            out[t] = x
    return out


def ideology(text):
    m = re.search(r"\{\{\s*Infobox (?:political party|political organization|parliamentary group)", text, re.I)
    if not m:
        return None
    box = text[m.start():m.start() + 20000]
    m = re.search(r"\n\s*\|\s*ideology\s*=(.*?)(?=\n\s*\|\s*[a-z_ ]+\d*\s*=)", box, re.S | re.I)
    if not m:
        return []
    v = m.group(1)
    v = re.split(r"[Ff]actions?\s*[:<'|]|title\s*=\s*'*Factions|'''[^']*[Ff]action", v)[0]
    v = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", v, flags=re.S)
    v = re.sub(r"<!--.*?-->", "", v, flags=re.S)
    links = re.findall(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]+))?\]\]", v)
    res = []
    for t, lab in links:
        t = t.strip()
        if t.lower().startswith(("file:", "image:")) or t in [x[0] for x in res]:
            continue
        res.append((t, (lab or t).strip()))
    return res[:8]


# 1. partis du site
parties = []
for k, d in C.COUNTRIES.items():
    pa = d.get("parties")
    if not pa or (d.get("region") or ("", ""))[1].startswith(("International", "Institutions", "Regional", "UN organs", "EU institutions")):
        continue
    country = d["name"][1]
    for x in pa["list"]:
        parties.append((k, country, x[0][1], x[1]))
FRANCE = {"Parti communiste français": "French Communist Party", "La France insoumise": "La France Insoumise", "Les Écologistes": "The Ecologists",
          "Parti socialiste": "Socialist Party (France)", "Place publique": "Place Publique", "Renaissance": "Renaissance (French political party)",
          "Mouvement démocrate": "Democratic Movement (France)", "Horizons": "Horizons (political party)", "Les Républicains": "The Republicans (France)",
          "Union des droites pour la République": "Union of the Right for the Republic", "Rassemblement national": "National Rally", "Reconquête": "Reconquête"}
print(len(parties), "partis")

# 2. articles : nom anglais, puis « nom (pays) », puis le sigle
cands = {}
for k, country, en, ab in parties:
    base = re.sub(r"\s*\(.*?\)\s*$", "", en).strip()
    cands[(k, en)] = [base, f"{base} ({country})", f"{base} ({country} party)"] + ([ab, f"{ab} ({country})"] if ab and len(ab) > 1 else [])
# correspondances vérifiées à la main et écartées (redirection vers un autre parti)
SKIP = {("madagascar", "Firaisankina")}
for x_ in SKIP:
    cands.pop(x_, None)
for fr_, t_ in FRANCE.items():
    cands[("france", fr_)] = [t_]
found = {}
for n_, ((k, en), ts) in enumerate(cands.items()):
    if n_ % 50 == 0:
        print(n_, flush=True)
    country = "France" if k == "france" else C.COUNTRIES[k]["name"][1]
    for t in ts:
        x = raw(t) if t else None
        if x:
            title, text = x
            ide = ideology(text)
            # l'article doit être celui d'un parti et parler du bon pays
            if ide is None or (country.split()[0] not in text[:6000] and k not in ("usa", "uk")):
                continue
            found[(k, en)] = (title, ide)
            break
print(len(found), "partis trouvés sur Wikipédia")

# 3. intitulés français et anglais (dictionnaire ideo_fr.py ; les liens qui ne sont pas des idéologies sont écartés)
from ideo_fr import label

out = {}
for (k, en), (title, ide) in found.items():
    pairs = []
    for t, _ in ide:
        lab = label(t)
        if lab and lab not in pairs:
            pairs.append(lab)
    if pairs:
        out[f"{k}|{en}"] = {"fr": [a for a, _ in pairs][:4], "en": [b for _, b in pairs][:4], "wp": title}
(HERE / "ideologies.json").write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
print(len(out), "partis avec idéologies")
