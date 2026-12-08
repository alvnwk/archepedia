"""Share images (Open Graph) for every fiche: img/og/fr/<slug>.jpg and img/og/en/<slug>.jpg.

Run after build.py when a fiche changes:  python3 _build/og.py [key ...]
Portraits are downloaded once from Wikimedia Commons into _build/.og_cache (not committed).
Rendering uses the pre-installed Playwright (Node).
"""
import hashlib
import html
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import countries as C  # noqa: E402
import build as B  # noqa: E402

CACHE = HERE / ".og_cache"
OUT = ROOT / "img" / "og"
UA = {"User-Agent": "ArcheBuild/1.0 (encyclopedia build script)"}
SKIP_LABELS = {"Constitution", "Traités", "Texte fondateur", "Loi fondamentale", "Traité fondateur", "Charte"}
SUB_LABELS = {"Régime", "Nature", "Statut"}


def t(x, lang):
    if isinstance(x, (list, tuple)):
        return x[0] if lang == "fr" else x[1]
    return x


def esc(x):
    return html.escape(str(x), quote=True)


def fetch(url, dest):
    url = url.replace("thumb.wikimedia.org", "upload.wikimedia.org")
    for _ in range(25):
        try:
            time.sleep(0.6)
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
            dest.write_bytes(data)
            return True
        except urllib.error.HTTPError as ex:
            if ex.code == 429:
                time.sleep(20)
                continue
            print("  photo introuvable", url, ex.code)
            return False
        except OSError as ex:
            print("  erreur réseau", url, ex)
            time.sleep(10)
    return False


def portrait(d):
    for p in (d.get("gov") or {}).get("people", []):
        ph = B.PHOTOS.get(p.get("photo")) if p.get("photo") else None
        if ph and ph.get("thumb"):
            f = CACHE / (hashlib.sha1(ph["thumb"].encode()).hexdigest()[:16] + ".jpg")
            if f.exists() or fetch(ph["thumb"], f):
                return p, ph, f
    return None, None, None


CSS = """*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;font-family:"Inter Display",Inter,sans-serif;-webkit-font-smoothing:antialiased}
.c{position:relative;width:1200px;height:630px;background:#101e35;color:#f3efe6;overflow:hidden}
.ph{position:absolute;right:0;top:0;width:470px;height:630px;background-position:50% 18%;background-size:cover}
.ph.flag{width:560px;background-position:center;opacity:.9}
.ph.mark{display:flex;align-items:center;justify-content:center}.ph.mark svg{width:360px;opacity:.95}
.fade{position:absolute;right:0;top:0;width:560px;height:630px;background:linear-gradient(90deg,#101e35 0,rgba(16,30,53,.6) 24%,rgba(16,30,53,0) 52%),linear-gradient(0deg,rgba(16,30,53,.92) 0,rgba(16,30,53,0) 32%)}
.fade.f2{background:linear-gradient(90deg,#101e35 0,rgba(16,30,53,.75) 30%,rgba(16,30,53,.35) 100%)}
.cap{position:absolute;right:28px;bottom:26px;text-align:right;max-width:400px}
.cap b{display:block;font-size:22px;font-weight:700;line-height:1.15}.cap span{display:block;font-size:16px;color:#C9A96E;font-weight:600;margin-top:2px}
.cap small{display:block;font-size:11px;opacity:.55;margin-top:6px}
.l{position:absolute;left:64px;top:52px;width:640px}
.brand{display:flex;align-items:center;gap:12px;font-size:26px;font-weight:700;letter-spacing:-.02em}.brand svg{width:48px}.brand em{font-style:normal;color:#C9A96E}
.kick{display:flex;align-items:center;gap:16px;margin-top:56px;font-size:19px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#C9A96E}
.kick .fl{width:54px;height:36px;border-radius:4px;box-shadow:0 0 0 1px rgba(255,255,255,.2);object-fit:cover;display:flex;overflow:hidden}
.kick .fl span{flex:1}
h1{font-size:120px;font-weight:800;letter-spacing:-.045em;line-height:.95;margin-top:14px;white-space:nowrap}
.sub{font-size:27px;opacity:.85;margin-top:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.facts{display:flex;width:640px;overflow:hidden;margin-top:40px;border-top:1px solid rgba(243,239,230,.18)}
.facts div{padding:18px 22px 0 0;margin-right:22px;border-right:1px solid rgba(243,239,230,.18);max-width:230px;min-width:0;flex:0 1 auto}.facts div:last-child{border:0;margin-right:0}
.facts dt{font-size:14px;color:#C9A96E;font-weight:600;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.facts dd{font-size:22px;font-weight:700;margin-top:4px;line-height:1.2;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.url{position:absolute;left:64px;bottom:40px;font-size:18px;opacity:.7}
"""

FIT = """<script>
const h=document.querySelector('h1');let s=120;while(h.scrollWidth>640&&s>56){s-=4;h.style.fontSize=s+'px'}
if(h.scrollWidth>640){h.style.whiteSpace='normal';h.style.fontSize='56px'}
document.querySelectorAll('.facts dd').forEach(d=>{let z=22;while(d.scrollHeight>d.clientHeight+1&&z>16){z--;d.style.fontSize=z+'px'}});
</script>"""


def mark(color="#F3EFE6"):
    return B.ARCHE_MARK.replace('class="mk" ', "").replace("#F3EFE6", color)


def card(k, d, lang, url_path, person=None, ph=None, pfile=None):
    name = t(d["name"], lang)
    region = t(d.get("region") or ("Europe", "Europe"), lang)
    facts = d["facts"]
    sub = ""
    rest = list(facts)
    if rest and t(rest[0][0], "fr") in SUB_LABELS:
        sub = t(rest[0][1], lang)
        rest = rest[1:]
    rest = [f for f in rest if t(f[0], "fr") not in SKIP_LABELS][:3]
    iso = B.FLAG_ISO.get(k)
    if iso:
        fl = f'<img class="fl" src="{(ROOT / "img" / "flags" / (iso + ".svg")).as_uri()}" alt="">'
    else:
        fl = '<span class="fl">' + "".join(f'<span style="background:{c}"></span>' for c in d.get("flag", [])) + "</span>"
    if pfile:
        right = f'<div class="ph" style="background-image:url({pfile.as_uri()})"></div><div class="fade"></div>'
        artist = re.sub(r"\s*https?://\S+", "", ph.get("artist") or "Wikimedia Commons").split("|")[0].strip() or "Wikimedia Commons"
        lic = ph.get("lic", "")
        lic = {"Public domain": "domaine public"}.get(lic, lic) if lang == "fr" else lic
        right += (f'<div class="cap"><b>{esc(t(person["name"], lang))}</b><span>{esc(t(person["role"], lang))}</span>'
                  f'<small>{"Photo" if lang == "en" else "Photo"} : {esc(artist)}, {esc(lic)}</small></div>').replace(" : ", ": " if lang == "en" else " : ")
    elif iso:
        right = f'<div class="ph flag" style="background-image:url({(ROOT / "img" / "flags" / (iso + ".svg")).as_uri()})"></div><div class="fade f2"></div>'
    else:
        right = f'<div class="ph mark">{mark()}</div><div class="fade f2"></div>'
    fx = "".join(f"<div><dt>{esc(t(a, lang))}</dt><dd>{esc(t(b, lang))}</dd></div>" for a, b, *_ in rest)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{right}
<div class="l"><div class="brand">{mark()}<span>Arch<em>è</em></span></div>
<div class="kick">{fl}{esc(region)}</div>
<h1>{esc(name)}</h1>{f'<p class="sub">{esc(sub)}</p>' if sub else ''}
<dl class="facts">{fx}</dl></div>
<div class="url">archepedia.eu{esc(url_path.rstrip("/"))}</div></div>{FIT}</body></html>"""


FRANCE = {
    "name": ("France", "France"),
    "region": ("Europe", "Europe"),
    "flag": ["#002395", "#ffffff", "#ed2939"],
    "facts": [
        (("Régime", "System"), ("République semi-présidentielle", "Semi-presidential republic"), ""),
        (("Président", "President"), ("Emmanuel Macron", "Emmanuel Macron"), ""),
        (("Premier ministre", "Prime Minister"), ("Sébastien Lecornu", "Sébastien Lecornu"), ""),
        (("Assemblée nationale", "National Assembly"), ("577 députés", "577 MPs"), ""),
    ],
    "gov": {"people": [{"name": "Emmanuel Macron", "role": ("Président de la République", "President of the Republic"), "photo": "_macron"}]},
}


def jobs(only=None):
    items = [("france", FRANCE)] + list(C.COUNTRIES.items())
    for k, d in items:
        if only and k not in only:
            continue
        fr_slug, en_slug = C.SLUGS.get(k, (k, k))
        person, ph, pfile = portrait(d)
        for lang, slug in (("fr", fr_slug), ("en", en_slug)):
            url_path = f"/fr/{slug}/" if lang == "fr" else f"/{slug}/"
            yield OUT / lang / f"{slug}.jpg", card(k, d, lang, url_path, person, ph, pfile)


JS = """const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const list=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [html,out] of list){await p.goto('file://'+html);await p.waitForLoadState('load');await p.waitForTimeout(80);
await p.screenshot({path:out,type:'jpeg',quality:84});}await b.close();})();"""


def main():
    only = set(sys.argv[1:]) or None
    CACHE.mkdir(exist_ok=True)
    (OUT / "fr").mkdir(parents=True, exist_ok=True)
    (OUT / "en").mkdir(parents=True, exist_ok=True)
    work = CACHE / "html"
    work.mkdir(exist_ok=True)
    lst = []
    for i, (out, doc) in enumerate(jobs(only)):
        h = work / f"{i}.html"
        h.write_text(doc, encoding="utf-8")
        lst.append([str(h), str(out)])
    (CACHE / "list.json").write_text(json.dumps(lst))
    (CACHE / "render.js").write_text(JS)
    subprocess.run(["node", str(CACHE / "render.js"), str(CACHE / "list.json")], check=True, cwd="/tmp")
    print(len(lst), "images")


if __name__ == "__main__":
    main()
