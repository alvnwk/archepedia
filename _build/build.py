#!/usr/bin/env python3
"""Archè : génère les fiches pays (français et anglais), la page « Comparer » et les accueils.

Le contenu est dans countries.py (un dictionnaire par pays, chaque texte en (français, anglais)).
La fiche France est générée comme les autres : en-tête, dates et actualité dans c_france.py (FRANCE),
le reste de la fiche dans _build/france/corps.fr.html et corps.en.html (Parlement interactif, etc.).
Usage : python3 _build/build.py
"""
import html, json, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://archepedia.eu"
NOVA = "https://novacorporate.eu"
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import countries as C  # noqa: E402

V = "119"


def norm(t):
    import unicodedata
    t = unicodedata.normalize("NFD", t)
    return "".join(c for c in t if unicodedata.category(c) != "Mn").lower()


HOME_JS = ("(function(){var N=4,q=document.getElementById('q'),gs=[].slice.call(document.querySelectorAll('.grp')),em=document.querySelector('.empty'),box=document.getElementById('q-res'),IX=null,sel=-1,res=[];"
           "function nz(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}"
           "function lab(g){var n=g.querySelectorAll('.country').length-N,b=g.querySelector('.more');b.textContent=g.classList.contains('open')?b.dataset.less:b.dataset.more.replace('%n',n)}"
           "gs.forEach(function(g){var b=g.querySelector('.more');b.addEventListener('click',function(){g.classList.toggle('open');lab(g);u()});lab(g)});"
           "function load(){if(IX)return;IX=[];fetch(box.dataset.src).then(function(r){return r.json()}).then(function(d){IX=d.map(function(x){var l=nz(x[0]);return{x:x,l:l,w:l.split(/[^a-z0-9.]+/),a:(x[4]||'').split(/[^a-z0-9.]+/).filter(Boolean)}});s()}).catch(function(){})}"
           "function esc(t){return t.replace(/[&<>\"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c]})}"
           "function s(){var v=nz(q.value.trim());res=[];sel=-1;if(v.length<2||!IX||!IX.length){box.hidden=true;q.setAttribute('aria-expanded','false');return}"
           "IX.forEach(function(e){var sc=e.l.indexOf(v)===0?0:e.w.some(function(w){return w.indexOf(v)===0})?1:e.a.some(function(w){return w.indexOf(v)===0})?2:(v.length>3&&e.l.indexOf(v)>-1)?3:-1;if(sc>-1)res.push([sc,e.x[3],e.x[0],e.x])});"
           "res.sort(function(a,b){return a[0]-b[0]||a[1]-b[1]||a[2].localeCompare(b[2])});res=res.slice(0,8);"
           "if(!res.length){box.hidden=true;q.setAttribute('aria-expanded','false');return}"
           "box.innerHTML=res.map(function(r,i){var x=r[3];return '<li role=\"option\" id=\"qr'+i+'\" class=\"t'+x[3]+'\"><a href=\"'+x[2]+'\"><b>'+esc(x[0])+'</b><span>'+esc(x[1])+'</span></a></li>'}).join('');box.hidden=false;q.setAttribute('aria-expanded','true')}"
           "function hi(){[].forEach.call(box.children,function(li,i){li.classList.toggle('on',i===sel)});if(sel>-1)q.setAttribute('aria-activedescendant','qr'+sel);else q.removeAttribute('aria-activedescendant')}"
           "function u(){var v=nz(q.value.trim()),any=0;gs.forEach(function(g){var t=[].slice.call(g.querySelectorAll('.country')),c=0;"
           "t.forEach(function(x,i){var m=v?x.dataset.q.indexOf(v)>-1:(g.classList.contains('open')||i<N);x.hidden=!m;if(m)c++});"
           "g.hidden=!!v&&!c;g.querySelector('.more').hidden=!!v||t.length<=N;any+=c});em.hidden=any>0||!box.hidden}"
           "q.addEventListener('focus',load);q.addEventListener('input',function(){load();s();u()});"
           "q.addEventListener('keydown',function(ev){if(!box.hidden&&(ev.key==='ArrowDown'||ev.key==='ArrowUp')){ev.preventDefault();sel=(sel+(ev.key==='ArrowDown'?1:-1)+res.length+1)%(res.length+1)-(0);if(sel===res.length)sel=-1;hi();return}"
           "if(ev.key==='Escape'){box.hidden=true;return}"
           "if(ev.key==='Enter'){if(!box.hidden&&res.length){location.href=res[sel>-1?sel:0][3][2];return}var t=[].filter.call(document.querySelectorAll('.grp .country'),function(x){return !x.hidden});if(t.length===1)location.href=t[0].href}});"
           "document.addEventListener('click',function(ev){if(!ev.target.closest('.seek'))box.hidden=true});u()})()")
PHOTOS = json.loads((HERE / "photos.json").read_text(encoding="utf-8"))


def e(x):
    return html.escape(str(x), quote=True)


class R:
    """Rendu dans une langue donnée."""

    def __init__(self, lang):
        self.lang = lang
        self.i = 0 if lang == "fr" else 1

    def t(self, x):
        if isinstance(x, tuple):
            return x[self.i]
        return x

    def url(self, slug):
        if slug == "france":
            return "/fr/france/" if self.lang == "fr" else "/france/"
        s = C.SLUGS[slug][self.i]
        return f"/fr/{s}/" if self.lang == "fr" else f"/{s}/"

    def other(self, slug):
        r = R("en" if self.lang == "fr" else "fr")
        return r.url(slug)


UI = {
    "notice": ("<b>La vie politique change vite.</b> Informations vérifiées le {d} ; chaque bloc indique sa source. Un doute ? Vérifiez la source avant de vous y fier.",
               "<b>Politics moves fast.</b> Information checked on {d}; each section names its source. In doubt? Check the source before relying on it."),
    "back": ("Retour sur Nova", "Back to Nova"),
    "nova": (NOVA + "/fr/", NOVA + "/"),
    "agenda": ("Prochaines dates et actualités", "Upcoming dates and news"),
    "agenda_i": ("Ce qui arrive, et ce qui s'est passé ces derniers mois.", "What is coming up, and what happened in recent months."),
    "next": ("À venir", "Coming up"), "next_h": ("Les prochaines échéances", "Key dates ahead"),
    "regime": ("Le régime en clair", "The system, plainly"),
    "gov": ("Qui gouverne", "Who governs"),
    "parl": ("Le Parlement", "Parliament"),
    "parl_i": ("Chaque point est un siège. Survolez-le (ou touchez-le sur téléphone) pour voir le groupe et son nombre de sièges. Les groupes sont placés de gauche à droite à titre indicatif.",
               "Each dot is a seat. Hover over it (or tap it on a phone) to see the group and its number of seats. Groups are placed from left to right as a rough guide."),
    "parties": ("Les partis politiques", "Political parties"),
    "elections": ("Les dernières élections", "Recent elections"),
    "issues": ("Les enjeux et tensions", "Issues and tensions"),
    "history": ("Repères historiques", "Historical landmarks"),
    "sources": ("Sources", "Sources"),
    "sources_i": ("Toutes consultées le {d}. Une erreur ou un changement ? Utilisez le bouton « Proposer une modification » en bas de chaque section, ou écrivez à contact@archepedia.eu.",
                  "All checked on {d}. Spotted an error or a change? Use the “Suggest an edit” button at the end of each section, or write to contact@archepedia.eu."),
    "photos": ("Photos : Wikimedia Commons, sous licences libres (crédits sous chaque photo).", "Photos: Wikimedia Commons, under free licences (credits under each photo)."),
    "photo": ("Photo", "Photo"),
    "print": ("Imprimer ou enregistrer en PDF", "Print or save as PDF"),
    "compare": ("Comparer avec d'autres pays", "Compare with other countries"),
    "print_note": ("Version imprimée de archepedia.eu{u}, vérifiée le {d}. La vie politique change vite : consultez la version en ligne pour les dernières informations.",
                   "Printed from archepedia.eu{u}, checked on {d}. Politics moves fast: see the online version for the latest information."),
    "all": ("Tous les pays", "All countries"),
    "ft": ("Archè, une création Stoicism, le pôle droit et diplomatie de Nova Corporate.", "Archè, a Stoicism creation, the law and diplomacy arm of Nova Corporate."),
    "projects": ("Projets", "Ventures"), "home": ("Accueil", "Home"), "top": ("Haut de page", "Back to top"),
    "seats": ("sièges", "seats"),
    "maj": ("Majorité absolue : {n} sièges.", "Absolute majority: {n} seats."),
    "hint": ("Survolez un siège pour voir le groupe et son nombre de sièges.", "Hover over a seat to see the group and its number of seats."),
    "ministers": ("Le gouvernement", "The government"),
    "europe": ("Europe", "Europe"),
}


def ui(r, k, **kw):
    s = r.t(UI[k])
    return s.format(**kw) if kw else s


def upd_btn(r, anchor):
    """Bouton de la barre d'outils, à côté d'« Imprimer » : la page « Dernières modifications », ouverte sur la fiche."""
    return f'<a class="btn" href="{r.url("updates")}#{anchor}">{r.t(("Dernières modifications", "Latest changes"))}</a>'

def upd_link(r, anchor):
    """Lien du bandeau vers la page « Dernières modifications », ouverte sur la page en cours."""
    return f' <a href="{r.url("updates")}#{anchor}">{r.t(("Voir les dernières modifications", "See the latest changes"))}</a>'


HAND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3v10.5l-1.8-1.8a1.6 1.6 0 0 0-2.3 2.3l4.6 4.6c.9.9 2 1.4 3.3 1.4H15a5 5 0 0 0 5-5v-3.5a1.5 1.5 0 0 0-3 0V11a1.5 1.5 0 0 0-3 0v-.5a1.5 1.5 0 0 0-3 0V3a1 1 0 0 0-2 0z"/></svg>'
ARCHE_MARK = '<svg class="mk" viewBox="291 415 498 250" aria-hidden="true"><path fill="#F3EFE6" d="M291 665H443.239C443.239 665 443.125 650.38 448.313 633.853C453.502 617.326 461 608.426 461 608.426L352.53 501C352.53 501 321.448 536.637 306.224 577.279C291 617.921 291 665 291 665Z"/><path fill="#C9A96E" d="M789 665H636.761C636.761 665 636.875 650.38 631.687 633.853C626.498 617.326 619 608.426 619 608.426L727.47 501C727.47 501 758.552 536.637 773.776 577.279C789 617.921 789 665 789 665Z"/><path fill="#F3EFE6" d="M557 418.007C557 418.007 591.154 417.099 636.06 435.768C680.966 454.436 705 479.534 705 479.534L598.744 588C598.744 588 589.889 580.792 578.504 575.949C567.12 571.105 557 570.24 557 570.24V418.007Z"/><path fill="#F3EFE6" d="M525 415.007C525 415.007 490.615 414.099 445.406 432.768C400.197 451.436 376 476.534 376 476.534L482.974 585C482.974 585 491.889 577.792 503.35 572.949C514.812 568.105 525 567.24 525 567.24V415.007Z"/></svg>'
LOGO = '<svg viewBox="-196 0 392 281" aria-hidden="true"><path d="M0 0 196 196 111 281 0 170-111 281-196 196Z"/></svg>'


def head(r, title, desc, path, alt_path, og=None, ld=None):
    og = og or ("arche-og-en.jpg" if r.lang == "en" else "arche-og.jpg")
    fr, en = (path, alt_path) if r.lang == "fr" else (alt_path, path)
    return f"""<!DOCTYPE html>
<html lang="{r.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="fr" href="{SITE}{fr}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en}">
<link rel="alternate" type="application/rss+xml" title="{"Archè · actualités" if r.lang == "fr" else "Archè · news"}" href="{"/fr/rss.xml" if r.lang == "fr" else "/rss.xml"}">
<script src="/js/lang.js?v={V}"></script>
<script src="/js/stats.js?v={V}" defer></script>
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/img/og/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/arche.css?v={V}">{jsonld(ld)}
</head>
<body>
"""


PUBLISHER = {"@type": "Organization", "name": "Stoicism · Nova Corporate", "url": NOVA, "email": "contact@archepedia.eu"}


def jsonld(ld):
    """Données structurées schema.org (lues par Google) ; ld est un dict ou une liste de dicts."""
    if not ld:
        return ""
    body = json.dumps({"@context": "https://schema.org", "@graph": ld if isinstance(ld, list) else [ld]}, ensure_ascii=False, separators=(",", ":"))
    return f'\n<script type="application/ld+json">{body.replace("</", "<\\/")}</script>'


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def iso_of(label):
    """« 8 décembre 2026 » -> « 2026-12-08 » (None si illisible)."""
    k = date_key(label)
    if not k or not k[2] or k[1] > 12:
        return None
    return f"{k[0]:04d}-{k[1]:02d}-{k[2]:02d}"


def header(r, crumbs_current, alt_path, here_label):
    home = "/fr/" if r.lang == "fr" else "/"
    other = "EN" if r.lang == "fr" else "FR"
    olang = "en" if r.lang == "fr" else "fr"
    cur = f'\n    <a href="./" aria-current="page">{e(here_label)}</a>' if here_label else ""
    return f"""<header class="hd">
  <a class="hd-brand" href="{home}" aria-label="{r.t(('Archè, accueil', 'Archè, home'))}">{ARCHE_MARK}<span>Archè <i>/ Stoicism</i></span></a>
  <nav class="hd-nav" aria-label="Archè">{cur}
    <a href="{alt_path}" class="lang" hreflang="{olang}" lang="{olang}" data-lang="{olang}">{other}</a>
{menu_html(r)}
  </nav>
  <button class="hd-theme" type="button" data-theme-toggle aria-pressed="false" aria-label="{r.t(('Mode sombre', 'Dark mode'))}" title="{r.t(('Mode sombre', 'Dark mode'))}"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
</header>
"""


MENU_JS = ("(function(){var m=document.querySelector('.hd-menu');if(!m)return;var p=location.pathname.replace(/index\\.html$/,'');"
           "[].forEach.call(m.querySelectorAll('a'),function(a){if(a.getAttribute('href')===p)a.setAttribute('aria-current','page')});"
           "document.addEventListener('click',function(e){if(m.open&&!m.contains(e.target))m.open=false});"
           "document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.open){m.open=false;m.querySelector('summary').focus()}})})()")


def nav_groups(r):
    """Les liens du site, rangés en trois groupes : menu, pied de page et boutons de l'accueil s'en servent."""
    home = "/fr/" if r.lang == "fr" else "/"
    return [
        (("Explorer", "Explore"), [
            (home + "#pays", ("Choisir un pays", "Choose a country")),
            (r.url("compare"), ("Comparer les pays", "Compare countries")),
            (r.url("leaders"), ("Dirigeants du monde", "World leaders")),
            (r.url("cities"), ("Les grandes villes du monde", "Major world cities")),
            (r.url("france") + "#trouver", ("Trouver mes élus (France)", "Find my representatives (France)")),
        ]),
        (("Suivre", "Follow"), [
            (r.url("articles"), ("Articles", "Articles")),
            (r.url("elections"), ("Prochaines élections", "Upcoming elections")),
            (r.url("calendar"), ("Calendrier politique", "Political calendar"), "nomenu"),
            (r.url("maps"), ("Vu sur les cartes", "Seen on the map")),
            (r.url("alerts"), ("Alertes en cours et passées", "Current and past alerts")),
            (r.url("warrants"), ("Mandats d'arrêt internationaux", "International arrest warrants")),
            (r.url("updates"), ("Dernières modifications", "Latest changes")),
        ]),
        (("Comprendre", "Understand"), [
            (r.url("understand"), ("Les notions expliquées", "Key notions explained")),
            (r.url("courses"), ("Cours de droit constitutionnel", "Constitutional law courses")),
            (r.url("method"), ("Méthode et neutralité", "Method and neutrality")),
        ]),
    ]


def menu_html(r):
    home = "/fr/" if r.lang == "fr" else "/"
    li = f'<li><a href="{home}">{r.t(("Accueil", "Home"))}</a></li>'
    for g, links in nav_groups(r):
        li += f'<li class="mh" aria-hidden="true">{r.t(g)}</li>' + "".join(f'<li><a href="{h}">{r.t(t)}</a></li>' for h, t, *fl in links if not fl)
    return (f'    <details class="hd-menu"><summary aria-label="{r.t(("Ouvrir le menu", "Open the menu"))}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 4h12M2 8h12M2 12h12"/></svg><span>Menu</span></summary>'
            f'<ul>{li}</ul></details><script>{MENU_JS}</script>')


def footer(r, extra_links=""):
    nova = ui(r, "nova")
    ventures = NOVA + ("/fr/ventures.html" if r.lang == "fr" else "/ventures.html")
    arche_nova = NOVA + ("/fr/stoicism/arche/" if r.lang == "fr" else "/stoicism/arche/")
    nova_legal = NOVA + ("/fr/mentions-legales.html" if r.lang == "fr" else "/legal-notice.html")
    cols = []
    for g, links in nav_groups(r):
        if g[0] == "Comprendre":
            links = links + [(r.url("legal"), ("Mentions légales", "Legal notice"))]
            g = ("Comprendre Archè", "About Archè")
        cols.append(f'<div class="ft-col"><p class="eyebrow">{r.t(g)}</p>' + "".join(f'<a href="{h}">{r.t(t)}</a>' for h, t, *_fl in links)
                    + ('<a href="mailto:contact@archepedia.eu">contact@archepedia.eu</a>' if g[0] == "Comprendre Archè" else "") + "</div>")
    return f"""<footer class="ft">
  <div class="ft-top">
    <div class="ft-brand">{ARCHE_MARK}<p>{ui(r, 'ft')}</p></div>
    {"".join(cols)}
    <div class="ft-col"><p class="eyebrow">Nova</p><a href="{nova}">Nova Corporate</a><a href="{arche_nova}">{r.t(('Le projet Archè', 'About the project'))}</a><a href="{ventures}">{ui(r, 'projects')}</a><a href="{NOVA}{'/fr/escld.html' if r.lang == 'fr' else '/escld.html'}">ESCLD</a><a href="{nova_legal}">{r.t(('Mentions légales de Nova', 'Nova legal notice'))}</a></div>
  </div>
  <div class="ft-bottom"><span>© 2026 Nova Corporate</span><a href="{nova}">novacorporate.eu</a><a href="#top">{ui(r, 'top')}</a></div>
</footer>
"""


def src(r, items):
    if not items:
        return ""
    parts = []
    for it in items:
        if isinstance(it, (list, tuple)) and len(it) == 2 and isinstance(it[1], str) and it[1].startswith("http"):
            parts.append(f'<a href="{e(it[1])}" target="_blank" rel="noopener">{e(r.t(it[0]))}</a>')
        else:
            parts.append(e(r.t(it)))
    return f'<p class="src">{r.t(("Sources", "Sources"))} : {", ".join(parts)}.</p>' if r.lang == "fr" else f'<p class="src">Sources: {", ".join(parts)}.</p>'


def person(r, p, lead=False):
    ph = PHOTOS.get(p["photo"]) if p.get("photo") else None
    fig = ""
    cr = ""
    if ph and ph.get("thumb"):
        thumb = ph["thumb"].split("?")[0]
        fig = f'<figure><img src="{e(thumb)}" alt="{e(r.t(("Portrait de ", "Portrait of ")) + r.t(p["name"]))}" loading="lazy" width="{ph.get("w", 400)}" height="{ph.get("h", 500)}"></figure>'
        cr = f'<small class="cr">{ui(r, "photo")} : <a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph.get("artist") or "Wikimedia Commons")}</a>, {e(ph.get("lic", ""))}, via Wikimedia Commons.</small>' if r.lang == "fr" else f'<small class="cr">{ui(r, "photo")}: <a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph.get("artist") or "Wikimedia Commons")}</a>, {e(ph.get("lic", ""))}, via Wikimedia Commons.</small>'
    dl = ""
    if p.get("facts"):
        dl = "<dl>" + "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}</dd></div>" for k, v in p["facts"]) + "</dl>"
    return f"""    <article class="person{' lead2' if lead else ''}">
      {fig.replace('</figure>', _aw_flag(r, p, 'on-fig') + '</figure>') if fig else ''}
      <div class="b">{_aw_flag(r, p, 'on-txt' if fig else '')}<span class="k">{e(r.t(p['role']))}</span><h3>{e(r.t(p['name']))}</h3>
        <p>{e(r.t(p['text']))}</p>{dl}
        {cr}</div>
    </article>
"""


IDEO = json.loads((HERE / "ideologies.json").read_text(encoding="utf-8")) if (HERE / "ideologies.json").exists() else {}


def ideo_id(label_fr):
    """Ancre de l'idéologie dans la page Comprendre."""
    return "ideo-" + _re.sub(r"[^a-z0-9]+", "-", norm(label_fr)).strip("-")[:48]


def ideo_html(r, slug, p):
    """Idéologies principales d'un parti (infobox Wikipédia), en étiquettes."""
    x = IDEO.get(f"{slug}|{p[0][1]}")
    if not x:
        return ""
    u = r.url("understand")
    tags = "".join(f'<li><a href="{u}#{ideo_id(f)}">{e(t)}</a></li>' for f, t in zip(x["fr"], x[r.lang]))

    return f'<ul class="clean ideo" aria-label="{r.t(("Idéologies", "Ideologies"))}">{tags}</ul>'


def ideo_note(r, slug, pa):
    if not any(f"{slug}|{x[0][1]}" in IDEO for x in pa["list"]):
        return ""
    return ('<p class="src">' + r.t(("Idéologies : celles que retient l'encadré de l'article Wikipédia (en anglais) de chaque parti, traduites par Archè. Ce sont des repères, pas un jugement d'Archè. Touchez une étiquette pour lire sa définition.",
                                     "Ideologies: those listed in the infobox of each party's English Wikipedia article. They are reference points, not a judgement by Archè. Tap a label to read its definition.")) + "</p>")


def home_courses(r):
    import c_cours as CO
    return '<div class="grid3">' + "".join(f'<a class="card co-c co-cc" href="{_co_url(r, c_)}"><p class="eyebrow">{r.t(("Cours", "Course"))} {c_["num"]} · {e(r.t(c_["time"]))}</p><h3>{e(r.t(c_["title"]))}</h3><p>{e(r.t(c_["summary"]))}</p><span class="co-l">{r.t(("Lire le cours", "Read the course"))}</span></a>' for c_ in CO.COURSES) + "</div>"


def cards(r, items, cls="grid3", card_cls="card"):
    out = []
    for c in items:
        k = f'<span class="k">{e(r.t(c["k"]))}</span>' if c.get("k") else ""
        out.append(f'<div class="{card_cls}">{k}<h3>{e(r.t(c["h"]))}</h3><p>{e(r.t(c["p"]))}</p></div>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def bars(r, items):
    mx = max(v for _, v in items)
    scale = 100 / mx if mx > 60 else 1.0
    out = []
    for label, v in items:
        txt = (f"{v:.2f}".replace(".", ",") if r.lang == "fr" else f"{v:.2f}") + " %"
        if r.lang == "en":
            txt = txt.replace(" %", "%")
        out.append(f'<div class="bar"><span>{e(r.t(label))}</span><div class="track"><span style="width:{min(100, v * scale):.2f}%"></span></div><b>{txt}</b></div>')
    return "".join(out)


def stack(r, items, aria):
    a = ", ".join(f"{r.t(l)} {n}" for l, n, _ in items)
    s = "".join(f'<span style="flex:{n};background:{c}" title="{e(r.t(l))} : {n}">{n}</span>' for l, n, c in items)
    lg = "".join(f'<span><i style="background:{c}"></i>{e(r.t(l))} : {n}</span>' if r.lang == "fr" else f'<span><i style="background:{c}"></i>{e(r.t(l))}: {n}</span>' for l, n, c in items)
    return f'<div class="stack" role="img" aria-label="{e(r.t(aria))} : {e(a)}">{s}</div><div class="stack-l">{lg}</div>'


def chamber(r, ch, idx):
    hid = f"h{idx}"
    groups = [[g[0], r.t(g[1]), g[2], g[3]] + ([r.t(g[4])] if len(g) > 4 and g[4] else []) for g in ch["groups"]]
    data = json.dumps({"groups": groups, "rows": ch.get("rows", 8)}, ensure_ascii=False)
    total = sum(g[2] for g in ch["groups"])
    maj = e(r.t(ch["maj_t"])) if ch.get("maj_t") else ui(r, "maj", n=ch.get("maj", total // 2 + 1))
    note = f" {e(r.t(ch['note']))}" if ch.get("note") else ""
    return f"""  <div class="card" style="padding:24px{';margin-top:16px' if idx else ''}">
    <h3>{e(r.t(ch['name']))} <span style="font-weight:400;color:var(--mute)">· {total} {ui(r, 'seats')} · {e(r.t(ch['meta']))}</span></h3>
    <p class="seat-hint">{HAND}{ui(r, 'hint')}</p>
    <div class="hemi"><div id="{hid}" role="img" aria-label="{e(r.t(ch['name']))}" data-hemi='{e(data)}'></div><ul class="clean legend" id="{hid}-l"></ul></div>
    <span class="maj">{maj}{note}</span>
    {cards(r, ch['blocks'], 'grid3') if ch.get('blocks') else ''}
    {src(r, ch.get('src'))}
  </div>
"""


def election(r, el):
    body = ""
    if el.get("bars"):
        body += bars(r, el["bars"])
    if el.get("stack"):
        body += stack(r, el["stack"], el.get("aria", ("Sièges", "Seats")))
    after = f'<p style="margin-top:14px">{e(r.t(el["after"]))}</p>' if el.get("after") else ""
    return f"""<div class="card" style="padding:24px">
      <span class="k">{e(r.t(el['k']))}</span>
      <h3>{e(r.t(el['h']))}</h3>
      <p>{e(r.t(el['p']))}</p>
      {body}{after}
      {src(r, el.get('src'))}
    </div>"""


# ---------------------------------------------------------------------------
# Liens entre institutions de l'UE, tableaux, et pages « about » (/<fiche>/about/)
# ---------------------------------------------------------------------------
EU_FAMILY = ["eu", "euco", "council", "commission", "ep"]
ABOUT_LABEL = ("À propos : histoire et rôle réel", "About: history and real role")


def about_url(r, slug):
    return r.url(slug) + "about/"


WHO = {
    "euco": (("Les 27 chefs d'État ou de gouvernement", "The 27 heads of state or government"), ("Fixe le cap et tranche les crises. Ne vote pas les lois.", "Sets the course and settles crises. Does not pass laws.")),
    "council": (("Un ministre par pays, selon le sujet", "One minister per country, by subject"), ("Vote les lois et le budget avec le Parlement.", "Passes laws and the budget with Parliament.")),
    "commission": (("27 commissaires indépendants des États", "27 commissioners independent of the states"), ("Propose les lois, gère le budget, fait respecter le droit.", "Proposes laws, runs the budget, enforces the law.")),
    "ep": (("720 députés élus par les citoyens", "720 members elected by citizens"), ("Vote les lois et le budget avec le Conseil, contrôle la Commission.", "Passes laws and the budget with the Council, oversees the Commission.")),
}


INNER_NOTE = ("Une organisation, comme l'ONU ou l'Union européenne, est l'ensemble créé par des États qui s'associent par un traité. Ses institutions sont les piliers que ce traité nomme lui-même : les sept institutions de l'UE (article 13 du traité sur l'UE) ou les organes principaux de la Charte des Nations unies. Les autres organes sont créés ensuite pour une mission précise, comme le Parquet européen, chargé des fraudes au budget de l'Union.",
              "An organisation, such as the UN or the European Union, is the whole created by states that join together through a treaty. Its institutions are the pillars that treaty names itself: the EU's seven institutions (Article 13 of the Treaty on EU) or the principal organs of the UN Charter. Other bodies are created later for a specific task, such as the European Public Prosecutor's Office, which handles fraud against the Union budget.")


UN_FAMILY = ["un", "unga", "unsc", "unsg", "ecosoc", "icj"]
WHO_UN = {
    "unga": (("193 États, une voix chacun", "193 states, one vote each"), ("Débat de tout, vote le budget, élit les autres organes. Recommande.", "Debates everything, adopts the budget, elects the other organs. Recommends.")),
    "unsc": (("15 membres, dont 5 avec veto", "15 members, 5 with a veto"), ("Seul organe aux décisions obligatoires : sanctions, missions, force.", "The only organ with binding decisions: sanctions, missions, force.")),
    "unsg": (("Le Secrétaire général et l'administration", "The Secretary-General and staff"), ("Fait tourner l'organisation, alerte, négocie.", "Runs the organisation, raises the alarm, mediates.")),
    "ecosoc": (("54 États élus pour trois ans", "54 states elected for three years"), ("Coordonne les agences, l'économie, le social, les ONG.", "Coordinates agencies, economy, social affairs, NGOs.")),
    "icj": (("15 juges indépendants", "15 independent judges"), ("Tranche les différends entre États, donne des avis.", "Settles disputes between states, gives opinions.")),
}


def related(r, slug):
    """Bloc « Qui fait quoi dans l'UE ? » (ou « à l'ONU ? ») : les institutions côte à côte, la page en cours signalée."""
    if slug in UN_FAMILY:
        return related_un(r, slug)
    if slug not in EU_FAMILY:
        return ""
    out = []
    for k, (who, does) in WHO.items():
        here = k == slug
        tag = f'<span class="here">{r.t(("Vous êtes ici", "You are here"))}</span>' if here else ""
        inner = f'{tag}<b>{e(r.t(C.COUNTRIES[k]["name"]))}</b><span class="w1">{e(r.t(who))}</span><span class="w2">{e(r.t(does))}</span>'
        out.append(f'<div class="cmp4i on">{inner}</div>' if here else f'<a class="cmp4i" href="{r.url(k)}">{inner}</a>')
    eu = f'<a href="{r.url("eu")}">{r.t(("Voir la fiche Union européenne", "See the European Union profile"))}</a>' if slug != "eu" else ""
    return (f'<div class="cmp4w"><h3 class="sub">{r.t(("Qui fait quoi dans l'UE ?", "Who does what in the EU?"))}</h3>'
            f'<p class="cmp4n">{r.t(("Quatre institutions aux noms proches, quatre rôles différents.", "Four institutions with similar names, four different roles."))} {eu}</p>'
            f'<div class="cmp4">{"".join(out)}</div></div>')


def related_un(r, slug):
    out = []
    for k, (who, does) in WHO_UN.items():
        here = k == slug
        tag = f'<span class="here">{r.t(("Vous êtes ici", "You are here"))}</span>' if here else ""
        inner = f'{tag}<b>{e(r.t(C.COUNTRIES[k]["name"]))}</b><span class="w1">{e(r.t(who))}</span><span class="w2">{e(r.t(does))}</span>'
        out.append(f'<div class="cmp4i on">{inner}</div>' if here else f'<a class="cmp4i" href="{r.url(k)}">{inner}</a>')
    un = f'<a href="{r.url("un")}">{r.t(("Voir la fiche ONU", "See the United Nations profile"))}</a>' if slug != "un" else ""
    return (f'<div class="cmp4w"><h3 class="sub">{r.t(("Qui fait quoi à l\'ONU ?", "Who does what at the UN?"))}</h3>'
            f'<p class="cmp4n">{r.t(("Cinq organes principaux, cinq rôles différents. Le sixième, le Conseil de tutelle, est en sommeil depuis 1994.", "Five principal organs, five different roles. The sixth, the Trusteeship Council, has been dormant since 1994."))} {un}</p>'
            f'<div class="cmp4 cmp5">{"".join(out)}</div></div>')


def table_html(r, t):
    if not t:
        return ""
    th = "".join(f"<th>{e(r.t(x))}</th>" for x in t["head"])
    rows = "".join("<tr>" + "".join(f"<td>{e(r.t(c))}</td>" for c in row) + "</tr>" for row in t["rows"])
    return f'<h3 class="sub">{e(r.t(t["h"]))}</h3><div class="tblw"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'


def about_page(slug, lang):
    r = R(lang)
    a = C.ABOUT[slug]
    d = C.COUNTRIES[slug]
    path = about_url(r, slug)
    alt = about_url(R("en" if lang == "fr" else "fr"), slug)
    name = r.t(d["name"])
    date = r.t(a.get("date", C.DATE))
    title = r.t(("{n} : histoire et rôle réel · Archè", "{n}: history and real role · Archè")).format(n=name)
    desc = r.t(a["lead"])
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=date)}{upd_link(r, slug + "-about")}</p>\n\n')
    o.append(header(r, name, alt, r.t(("À propos", "About"))))
    home = "/fr/" if lang == "fr" else "/"
    flag = "".join(f'<span style="background:{c}"></span>' for c in d["flag"])
    facts = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}<small>{e(r.t(s))}</small></dd></div>" for k, v, s in a["facts"])
    secs = [(s["id"], s["t"]) for s in a["sections"]] + [("idees-recues", ("Idées reçues", "Misconceptions")), ("sources", ("Sources", "Sources"))]
    nav = "".join(f'<a href="#{k}">{e(r.t(v))}</a>' for k, v in secs)
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(r.t(d.get('region', UI['europe'])))} / <a href="{r.url(slug)}">{e(name)}</a> / {r.t(('À propos', 'About'))}</p>
    <div class="flag" aria-hidden="true">{flag}</div>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{e(r.t(a['lead']))}</p>
    <dl class="facts">{facts}</dl>
    <div class="tools"><a class="btn w" href="{r.url(slug)}">{r.t(('La fiche : fonctionnement et membres', 'The profile: how it works and who sits'))}</a>{upd_btn(r, slug + "-about")}<button class="btn" type="button" data-print data-goatcounter-click="imprimer">{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=date)}</p>
  </div>
</div>

<nav class="secnav" aria-label="Sections">
  <div class="wrap">{nav}</div>
</nav>

<main>
""")
    for s in a["sections"]:
        body = ""
        if s.get("intro"):
            body += f'<p class="intro">{e(r.t(s["intro"]))}</p>'
        prose = '<div class="prose">' + "".join(f"<p>{e(r.t(x))}</p>" for x in s["prose"]) + "</div>" if s.get("prose") else ""
        tl = (f'<div><h3 class="sub">{r.t(("Les dates", "Key dates"))}</h3><ul class="tl">' + "".join(f'<li><b>{e(r.t(y))}</b><span>{e(r.t(t))}</span></li>' for y, t in s["tl"]) + "</ul></div>") if s.get("tl") else ""
        if prose and tl:
            # sur ordinateur : les dates à gauche, le récit à droite
            body += f'<div class="split dates">{tl}{prose}</div>'
        elif prose and s.get("cards"):
            # sur ordinateur : le texte à gauche, les encadrés à droite
            body += f'<div class="split side">{prose}{cards(r, s["cards"], "stackc")}</div>'
        else:
            body += prose + tl
            if s.get("cards"):
                body += cards(r, s["cards"])
        if s.get("treaties"):
            body += '<div class="trt">' + "".join(f'<div class="card"><span class="k">{e(r.t(y))}</span><h3>{e(r.t(n))}</h3><p>{e(r.t(t))}</p></div>' for y, n, t in s["treaties"]) + "</div>"
        if s.get("issues"):
            body += '<div class="grid2">' + "".join(f'<div class="card issue"><h3>{e(r.t(x[0]))}</h3><p>{e(r.t(x[1]))}</p></div>' for x in s["issues"]) + "</div>"
        if s.get("callout"):
            body += f'<div class="callout"><b>{r.t(("À retenir.", "Key point."))}</b> {e(r.t(s["callout"]))}</div>'
        body += src(r, s.get("src"))
        o.append(f'<section class="s" id="{s["id"]}"><div class="wrap">\n  <h2 class="t">{e(r.t(s["t"]))}</h2>\n  {body}\n</div></section>\n')
    myths = "".join(f'<div class="card myth"><span class="k">{r.t(("Idée reçue", "Misconception"))}</span><h3>{e(r.t(m))}</h3><p><b>{r.t(("En réalité.", "In fact."))}</b> {e(r.t(t))}</p></div>' for m, t in a["myths"])
    o.append(f'<section class="s" id="idees-recues"><div class="wrap">\n  <h2 class="t">{r.t(("Idées reçues", "Misconceptions"))}</h2>\n  <div class="grid3">{myths}</div>\n  {related(r, slug)}\n</div></section>\n')
    sl = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a></li>' for t, u in a["sources"])
    o.append(f"""<section class="s" id="sources"><div class="wrap">
  <h2 class="t">{ui(r, 'sources')}</h2>
  <p class="intro">{ui(r, 'sources_i', d=date)}</p>
  <ul class="clean sources">{sl}</ul>
</div></section>
</main>

""")
    o.append(footer(r, f'<a href="{r.url(slug)}">{e(name)}</a>'))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


def country_page(slug, d, lang):
    r = R(lang)
    path = r.url(slug)
    alt = r.other(slug)
    name = r.t(d["name"])
    date = r.t(d.get("date", C.DATE))
    title = r.t(("{n} : la vie politique expliquée · Archè", "{n}: politics explained · Archè")).format(n=name)
    ogf = f'{lang}/france.jpg' if slug == "france" else f'{lang}/{C.SLUGS[slug][0 if lang == "fr" else 1]}.jpg'
    home_u = "/fr/" if lang == "fr" else "/"
    is_org = _is_org(slug)
    ld = [{"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "description": r.t(d["desc"]), "inLanguage": lang,
           "dateModified": iso_of(date), "isPartOf": {"@type": "WebSite", "name": "Archè", "url": SITE + home_u}, "publisher": PUBLISHER,
           "about": {"@type": "Organization" if is_org else "Country", "name": name}},
          crumbs_ld([("Archè", home_u), (name, path)])] + election_events(r, slug, d, path)
    o = [head(r, title, r.t(d["desc"]), path, alt, og=ogf if (ROOT / "img" / "og" / ogf).exists() else None, ld=ld)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=date)}{upd_link(r, slug)}</p>\n\n')
    if slug in C.ALERTS:
        al = C.ALERTS[slug]
        o.append(f'<p class="alert{" orange" if alert_level(slug) == "orange" else ""}" role="note"><span aria-hidden="true">{alert_emoji(slug)}</span> {r.t(al["t"])} <span class="ad">{r.t(("Avertissement vérifié le ", "Warning checked on "))}{r.t(al["d"])}. <a href="{r.url("alerts")}" data-goatcounter-click="bandeau-toutes-les-alertes">{r.t(("Toutes les alertes", "All alerts"))}</a></span></p>\n\n')
    o.append(header(r, name, alt, name))
    flag = "".join(f'<span style="background:{c}"></span>' for c in d["flag"])
    facts = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}<small>{e(r.t(s))}</small></dd></div>" for k, v, s in d["facts"])
    home = "/fr/" if lang == "fr" else "/"
    secs = [x for x in d["sections"] if x[0] != "donnees"]
    if slug in STATS and stats_section(r, slug):
        ids = [x[0] for x in secs]
        at = next((ids.index(x) for x in ("histoire", "lexique", "sources") if x in ids), len(ids))
        secs.insert(at, ("donnees", ("Données et statistiques", "Data and statistics")))
    if _fz_rows(slug):
        ids = [x[0] for x in secs]
        at = next((ids.index(x) for x in ("histoire", "lexique", "sources") if x in ids), len(ids))
        secs.insert(at, ("dirigeants", (f"Dirigeants depuis {_fz_since(slug)}", f"Leaders since {_fz_since(slug)}")))
    SL = dict(secs)
    def L(key, uik):
        return e(r.t(SL[key])) if key in SL and d.get("own_titles") else ui(r, uik)
    nav = "".join(f'<a href="#{k}">{e(r.t(v))}</a>' for k, v in secs)
    extra_tools = ""
    cmp_btn = f'<a class="btn" href="{r.url("compare")}" data-goatcounter-click="fiche-comparer">{ui(r, "compare")}</a>' if slug in C.CMP or slug == "france" else ""
    if d.get("interactive"):
        extra_tools = f'<a class="btn" href="#trouver">{r.t(("Trouver mes élus", "Find my representatives"))}</a><a class="btn" href="#grands-votes">{r.t(("Les grands votes", "Key votes"))}</a>'
    about_btn = f'<a class="btn w" href="{about_url(r, slug)}">{r.t(ABOUT_LABEL)}</a>' if slug in C.ABOUT else ""
    loc = loc_map(r, slug, name)
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(r.t(d.get('region', UI['europe'])))} / {e(name)}</p>
    <div class="hero{' has-loc' if loc else ''}"><div class="hero-t">
    <div class="flag" aria-hidden="true">{flag}</div>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{e(r.t(d['lead']))}</p>
    </div>{loc or ''}</div>
    <dl class="facts">{facts}</dl>
    <div class="tools">{extra_tools}{cmp_btn}{about_btn}{upd_btn(r, slug)}<button class="btn" type="button" data-print data-goatcounter-click="imprimer">{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=date)}</p>
  </div>
</div>

<nav class="secnav" aria-label="Sections">
  <div class="wrap">@@NAV@@</div>
</nav>

<main>
""")
    imain = len(o)

    def finish_nav(ids):
        lab = dict(secs)
        lab.update({k: v for k, v in SEC_LAB.items() if k not in lab})
        if "dirigeants" not in lab:
            lab["dirigeants"] = (f"Dirigeants depuis {_fz_since(slug)}", f"Leaders since {_fz_since(slug)}")
        return "".join(f'<a href="#{k}">{e(r.t(lab[k]))}</a>' for k in ids if k in lab)
    new_secs = ("" if is_org else constitution_section(r, slug) + referendums_section(r, slug) + monde_section(r, slug))
    # Agenda
    a = d["agenda"]
    nxt = "".join(f'<li{" class=\"hot\"" if x.get("hot") else ""}><b>{e(r.t(x["d"]))}</b><span>{countdown(r, x)}<strong>{e(r.t(x["h"]))}</strong>{e(r.t(x["p"]))}</span></li>' for x in upcoming(a["next"])) or f'<li><span>{r.t(("Aucune échéance datée pour le moment.", "No dated event for now."))}</span></li>'
    news = "".join(f'<div class="card"><time>{e(r.t(x["d"]))}</time><h3>{e(r.t(x["h"]))}</h3><p>{e(r.t(x["p"]))}</p></div>' for x in by_recent(a["news"]))
    o.append(f"""<section class="s" id="agenda"><div class="wrap">
  <h2 class="t">{L('agenda', 'agenda')}</h2>
  <p class="intro">{ui(r, 'agenda_i')}</p>
  <div class="now">
    <div class="next">
      <span class="k">{ui(r, 'next')}</span>
      <h3>{ui(r, 'next_h')}</h3>
      <ol>{nxt}</ol>
      {(f'<p class="src" style="color:#9aa6b8">{r.t(a["next_src_html"])}</p>' if a.get("next_src_html") else src(r, a.get('next_src')).replace('class="src"', 'class="src" style="color:#9aa6b8"'))}
    </div>
    <div class="news">{news}</div>
  </div>
  {(f'<p class="src">{r.t(a["src_html"])}</p>' if a.get("src_html") else src(r, a.get('src')))}
</div></section>
""")
    if d.get("body"):
        # Fiche dont le corps est écrit en HTML (France) : le générateur s'occupe du reste.
        fdir = HERE / d["body"]
        body = (fdir / f"corps.{lang}.html").read_text(encoding="utf-8")
        body = body + stats_section(r, slug) + frise_section(r, slug) + new_secs + ("" if is_org else scrutin_section(r, slug))
        main_html, ids = reorder_sections("".join(o[imain:]) + body)
        o[imain:] = [main_html]
        o[0:imain] = [x.replace("@@NAV@@", finish_nav(ids)) for x in o[0:imain]]
        o.append("</main>\n\n")
        o.append(footer(r, f'<a href="./">{e(name)}</a>'))
        o.append(f'<script src="/arche.js?v={V}"></script>\n')
        o.append('<script src="/france/elus.js?v=3"></script>\n<script src="/france/votes.js?v=2"></script>\n<script src="/france/france.js?v=3"></script>\n')
        sf = fdir / f"script.{lang}.html"
        if sf.exists():
            o.append(sf.read_text(encoding="utf-8"))
        fr_parties = [k_.split("|", 1)[1] for k_ in IDEO if k_.startswith("france|")]
        order = ["Parti communiste français", "La France insoumise", "Les Écologistes", "Parti socialiste", "Place publique", "Renaissance", "Mouvement démocrate",
                 "Horizons", "Les Républicains", "Union des droites pour la République", "Rassemblement national", "Reconquête"]
        if fr_parties:
            I = json.dumps([[[t, ideo_id(f)] for f, t in zip(IDEO.get(f"france|{n}", {}).get("fr", []), IDEO.get(f"france|{n}", {}).get(lang, []))] for n in order], ensure_ascii=False)
            o.append("<script>(function(){var I=" + I + ",U=" + json.dumps(r.url("understand")) + ";[].forEach.call(document.querySelectorAll('#parties .party'),function(c,i){var l=I[i];if(!l||!l.length)return;"
                     "var u=document.createElement('ul');u.className='clean ideo';u.setAttribute('aria-label'," + json.dumps(r.t(("Idéologies", "Ideologies"))) + ");l.forEach(function(t){var li=document.createElement('li'),a=document.createElement('a');a.href=U+'#'+t[1];a.textContent=t[0];li.appendChild(a);u.appendChild(li)});c.appendChild(u)})})()</script>\n")
        o.append("</body>\n</html>\n")
        return path, "".join(o)
    # Regime
    g = d["regime"]
    o.append(f"""<section class="s" id="regime"><div class="wrap">
  <h2 class="t">{L('regime', 'regime')}</h2>
  <p class="intro">{e(r.t(g['intro']))}</p>
  {cards(r, g['cards'])}
  {f'<div class="callout"><b>{r.t(("À retenir.", "Key point."))}</b> {e(r.t(g["callout"]))}</div>' if g.get('callout') else ''}
  {pouvoirs_fig(r, slug, d)}
  {related(r, slug)}
  {src(r, g.get('src'))}
</div></section>
""")
    # Who governs
    w = d["gov"]
    people = "".join(person(r, p, lead=i < 2) for i, p in enumerate(w.get("people", [])))
    extra = "".join(f'<div class="card{" wide" if x.get("wide") else ""}"><span class="k">{e(r.t(x["k"]))}</span><b style="font-size:20px;letter-spacing:-.025em">{e(r.t(x["name"]))}</b><p style="margin-top:6px">{e(r.t(x["p"]))}</p></div>' for x in w.get("extra", []))
    govlist = ""
    if w.get("list"):
        items = "".join(f'<div class="g"><b>{e(r.t(n))}</b><span>{e(r.t(role))}{(" · " + e(r.t(pt))) if pt else ""}</span></div>' for n, role, pt in w["list"])
        govlist = f'<h3 class="sub">{e(r.t(w.get("list_h", UI["ministers"])))}</h3><p style="color:var(--soft);margin:-6px 0 8px">{e(r.t(w.get("list_i", "")))}</p><div class="gov">{items}</div>'
    tbl = table_html(r, w.get("table"))
    o.append(f"""<section class="s" id="gouvernent"><div class="wrap">
  <h2 class="t">{L('gouvernent', 'gov')}</h2>
  <p class="intro">{e(r.t(w['intro']))}</p>
  <div class="people">
{people}{extra}
  </div>
  {f'<div class="callout"><b>{r.t(("À retenir.", "Key point."))}</b> {e(r.t(w["callout"]))}</div>' if w.get('callout') else ''}
  {govlist}
  {tbl}
  {src(r, w.get('src'))}
</div></section>
""")
    # Parliament
    p = d.get("parl")
    if not p:
        pass
    elif d.get("interactive"):
        o.append(france_parl_en(r))
    else:
        chs = "".join(chamber(r, ch, i) for i, ch in enumerate(p["chambers"]))
        o.append(f"""<section class="s" id="parlement"><div class="wrap">
  <h2 class="t">{L('parlement', 'parl')}</h2>
  <p class="intro">{e(r.t(p.get('intro', UI['parl_i'])))}</p>
{chs}
  {table_html(r, p.get('table'))}
  {cards(r, p['cards']) if p.get('cards') else ''}
</div></section>
""")
    # Parties
    pa = d.get("parties")
    if pa:
      pc = "".join(f'<div class="card party"><span class="pos">{e(r.t(x[2]))}</span><h3>{e(r.t(x[0]))} <span style="font-weight:400;color:var(--mute)">{e(r.t(x[1]))}</span></h3><p>{e(r.t(x[3]))}</p>{ideo_html(r, slug, x)}</div>' for x in pa["list"])
      o.append(f"""<section class="s" id="partis"><div class="wrap">
  <h2 class="t">{L('partis', 'parties')}</h2>
  <p class="intro">{e(r.t(pa['intro']))}</p>
  <div class="parties">{pc}</div>
  {src(r, pa.get('src'))}{ideo_note(r, slug, pa)}
</div></section>
""")
    # Elections
    moved_sys = ""
    el = d.get("elections")
    if el:
      blocks = "".join(f'<div style="margin-top:{0 if i == 0 else 16}px">{election(r, x)}</div>' for i, x in enumerate(el["list"]))
      sys_ = f'<h3 class="sub">{r.t(("Les modes de scrutin", "Voting systems"))}</h3>' + cards(r, el["systems"]) if el.get("systems") else ""
      if sys_ and not is_org and _scrutin_rows(r, slug)[0]:
          moved_sys = f'<h3 class="sub">{r.t(("En détail", "In detail"))}</h3>' + cards(r, el["systems"])
          sys_ = ""
      pw = C.POUVOIR.get(slug)
      if pw and not sys_:
          sys_ = (f'<h3 class="sub">{r.t(("Comment le pouvoir se transmet", "How power changes hands"))}</h3>'
                  f'<p class="intro">{e(r.t(pw["intro"]))}</p>' + cards(r, pw["cards"]) + src(r, d["regime"].get("src")))
      o.append(f"""<section class="s" id="elections"><div class="wrap">
  <h2 class="t">{L('elections', 'elections')}</h2>
  <p class="intro">{e(r.t(el['intro']))}</p>
  {blocks}
  {sys_}
</div></section>
""")
    # Issues
    iss = d["issues"]
    ic = "".join(f'<div class="iss"><h3>{e(r.t(x[0]))}</h3><p>{e(r.t(x[1]))}</p></div>' for x in iss["list"])
    o.append(f"""<section class="s" id="enjeux"><div class="wrap">
  <h2 class="t">{L('enjeux', 'issues')}</h2>
  <p class="intro">{e(r.t(iss['intro']))}</p>
  <div class="issues">{ic}</div>
  {src(r, iss.get('src'))}
</div></section>
""")
    o.append(stats_section(r, slug))
    o.append(frise_section(r, slug))
    if not is_org:
        o.append(scrutin_section(r, slug, extra=moved_sys))
    o.append(new_secs)
    # History
    tl = "".join(f'<li><b>{e(r.t(y))}</b><span>{e(r.t(t))}</span></li>' for y, t in d["history"])
    o.append(f"""<section class="s" id="histoire"><div class="wrap">
  <h2 class="t">{L('histoire', 'history')}</h2>
  <ul class="tl">{tl}</ul>
</div></section>
""")
    # Lexicon
    if d.get("lexicon"):
        lx = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}</dd></div>" for k, v in d["lexicon"])
        o.append(f"""<section class="s" id="lexique"><div class="wrap">
  <h2 class="t">{r.t(('Lexique', 'Glossary'))}</h2>
  <dl class="lex">{lx}</dl>
  <p class="src">{r.t(("D'autres notions qui concernent ce pays sont expliquées dans la page ", "More notions relevant to this country are explained on the "))}<a href="{r.url('understand')}?p={slug}">{r.t(("Comprendre", "Understand page"))}</a>.</p>
</div></section>
""")
    # Sources
    sl = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a></li>' for t, u in d["sources"])
    o.append(f"""<section class="s" id="sources"><div class="wrap">
  <h2 class="t">{L('sources', 'sources')}</h2>
  <p class="intro">{ui(r, 'sources_i', d=date)}</p>
  <ul class="clean sources">{sl}<li>{ui(r, 'photos')}</li></ul>
</div></section>
""")
    main_html, ids = reorder_sections("".join(o[imain:]))
    o[imain:] = [main_html, "</main>\n\n"]
    o[0:imain] = [x.replace("@@NAV@@", finish_nav(ids)) for x in o[0:imain]]
    o.append(footer(r, f'<a href="./">{e(name)}</a>'))
    o.append(f'<script src="/arche.js?v={V}"></script>\n')
    if d.get("interactive"):
        o.append('<script src="/france/elus.js?v=3"></script>\n<script src="/france/votes.js?v=2"></script>\n<script src="/france/france.js?v=3"></script>\n')
    o.append("</body>\n</html>\n")
    return path, "".join(o)


def france_parl_en(r):
    return f"""<section class="s" id="parlement"><div class="wrap">
  <h2 class="t">Parliament</h2>
  <p class="intro">Each dot is a member. Hover over it to see their name, group and party; click to open their official page. On a phone, tap once to see the member, then tap the button to open their page. Groups are placed from left to right as a rough guide.</p>
  <div class="finder" id="trouver">
    <span class="k">Find my representatives</span>
    <h3>Who are your deputy and your senators?</h3>
    <p style="color:#c9d0db;margin:0;font-size:15px">Enter your French postcode or town. The search uses the official French towns API (geo.api.gouv.fr) and the constituency map published by the Ministry of the Interior.</p>
    <div id="finder"></div>
  </div>
  <div class="card" style="padding:24px;margin-top:16px">
    <h3>National Assembly <span style="font-weight:400;color:var(--mute)">· 577 seats · 17th legislature, elected in July 2024</span></h3>
    <p class="seat-hint">{HAND}Hover over a seat to see the member, click to open their page on assemblee-nationale.fr</p>
    <div class="hctl" id="an-ctl"></div>
    <p class="vnote" id="an-vnote" hidden>Only current deputies are shown; those who have since left the Assembly are not. For an older vote, “not yet in office” marks deputies who arrived after the vote.</p>
    <div class="hemi"><div id="an" role="img" aria-label="National Assembly hemicycle"></div><ul class="clean legend" id="an-l"></ul></div>
    <span class="maj">Absolute majority: 289 seats. The largest group, the National Rally, has <span data-count="an:RN">120</span>.</span>
    <p class="src">Sources: <a href="https://data.assemblee-nationale.fr/" target="_blank" rel="noopener">National Assembly open data</a>, updated every week.</p>
  </div>
  <div class="card" style="padding:24px;margin-top:16px">
    <h3>Senate <span style="font-weight:400;color:var(--mute)">· 348 seats · half renewed on 27 September 2026</span></h3>
    <p class="seat-hint">{HAND}Hover over a seat to see the senator, click to open their page on senat.fr</p>
    <div class="hctl" id="se-ctl"></div>
    <div class="hemi"><div id="se" role="img" aria-label="Senate hemicycle"></div><ul class="clean legend" id="se-l"></ul></div>
    <span class="maj">Absolute majority: 175 seats. The Republicans and the Centrist Union hold 187 between them.</span>
    <p class="src">Sources: <a href="https://data.senat.fr/" target="_blank" rel="noopener">Senate open data</a>; parties from the senators' affiliation declarations (senat.fr).</p>
  </div>
  <h3 class="sub" id="grands-votes">Key votes of this legislature</h3>
  <p style="color:var(--soft);margin:-6px 0 12px">The votes that brought down, or nearly brought down, a government, and the vote on suspending the pension reform. Click “Show on the hemicycle” to colour each deputy by how they voted.</p>
  <div class="votes" id="votes"></div>
  <p class="src">Source: <a href="https://data.assemblee-nationale.fr/travaux-parlementaires/votes" target="_blank" rel="noopener">National Assembly, public votes (open data)</a>. For a censure motion, only votes in favour are counted.</p>
  <div class="grid3" style="margin-top:16px">
    <div class="card"><span class="k">Deputies</span><h3>Elected for 5 years</h3><p>By two-round majority vote in 577 constituencies, including 27 overseas and 11 for French citizens living abroad.</p></div>
    <div class="card"><span class="k">Senators</span><h3>Elected for 6 years</h3><p>By about 160,000 local elected officials; half the Senate is renewed every three years (2023, 2026, 2029).</p></div>
    <div class="card"><span class="k">Congress</span><h3>Both houses together</h3><p>Meets in Versailles to amend the Constitution or hear a statement by the President.</p></div>
  </div>
</div></section>
"""


def compare_page(lang):
    r = R(lang)
    path = r.url("compare")
    alt = r.other("compare")
    title = r.t(("Comparer les pays · Archè", "Compare countries · Archè"))
    desc = r.t(("Régime, chef de l'État, gouvernement, parlement et prochaines élections, côte à côte, pour tous les pays d'Archè.",
                "System, head of state, government, parliament and next elections, side by side, for every country in Archè."))
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=r.t(C.DATE))}{upd_link(r, "compare")}</p>\n\n')
    o.append(header(r, "", alt, r.t(("Comparer", "Compare"))))
    keys = [k for k in C.ORDER if k in C.CMP]
    home = "/fr/" if lang == "fr" else "/"
    th = "".join(f'<th data-k="{k}"><a href="{r.url(k)}">{e(r.t(C.CMP[k]["name"]))}</a></th>' for k in keys)
    def chip(k):
        return f'<button type="button" class="chip" data-k="{k}" data-q="{e(norm(C.CMP[k]["name"][0] + " " + C.CMP[k]["name"][1]))}" aria-pressed="{"true" if k in C.CMP_DEFAULT else "false"}">{e(r.t(C.CMP[k]["name"]))}</button>'
    seen, chips = set(), ""
    groups = [(g, [k for k in ks if k in C.CMP]) for g, ks in C.GROUPS]
    groups.append((("Autres", "Others"), [k for k in keys if not any(k in ks for _, ks in groups)]))
    for g, ks in groups:
        ks = [k for k in ks if k not in seen]
        if not ks:
            continue
        seen.update(ks)
        ks.sort(key=lambda k: norm(r.t(C.CMP[k]["name"])))
        op = " open" if any(k in C.CMP_DEFAULT for k in ks) else ""
        chips += (f'<details class="chip-g"{op}><summary>{e(r.t(g))} <small>{len(ks)}</small><span class="chip-sel"></span></summary>'
                  f'<div class="chips" role="group" aria-label="{e(r.t(g))}">{"".join(chip(k) for k in ks)}</div></details>')
    rows = ""
    for rk, rl in C.CMP_ROWS:
        cells = ""
        for k in keys:
            v = C.CMP[k].get(rk, ("", ""))
            main, sub = (v if isinstance(v, list) else [v, ""])
            cells += f"<td data-k=\"{k}\">{e(r.t(main))}{f'<small>{e(r.t(sub))}</small>' if sub else ''}</td>"
        rows += f"<tr><th scope=\"row\">{e(r.t(rl))}</th>{cells}</tr>"
    minis = ""
    for k in keys:
        m = C.CMP[k].get("stack")
        if not m:
            continue
        tot = sum(n for _, n, _ in m["items"])
        s = "".join(f'<span style="flex:{n};background:{c}" title="{e(r.t(l))} {n}"></span>' for l, n, c in m["items"])
        lg = ", ".join(f"{r.t(l)} {n}" for l, n, _ in m["items"][:4])
        minis += f'<div class="mini" data-k="{k}"><h4><a href="{r.url(k)}" style="color:inherit">{e(r.t(C.CMP[k]["name"]))}</a></h4><p>{e(r.t(m["h"]))} · {tot} {ui(r, "seats")}</p><div class="stack" role="img" aria-label="{e(lg)}">{s}</div><p>{e(lg)}…</p></div>'
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Comparer', 'Compare'))}</p>
    <h1 class="t">{r.t(('Comparer les pays', 'Compare countries'))}</h1>
    <p class="lead">{r.t(("Les mêmes questions, posées à chaque pays : qui est le chef de l'État, qui gouverne, comment le parlement est composé, quand on vote. Cliquez sur un pays pour lire sa fiche complète.", "The same questions, asked of each country: who is head of state, who governs, how parliament is made up, when people vote next. Click a country to read its full profile."))}</p>
    <div class="tools"><button class="btn" type="button" data-print data-goatcounter-click="imprimer">{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=r.t(C.DATE))}</p>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  <h2 class="t">{r.t(('Côte à côte', 'Side by side'))}</h2>
  <p class="intro">{r.t(("Choisissez les pays à afficher. Faites défiler le tableau horizontalement sur téléphone. Un tiret (—) signale une information que la fiche ne résume pas encore : la fiche complète du pays la détaille souvent.", "Pick the countries to show. Scroll the table sideways on a phone. A dash (—) marks information the profile does not yet summarise: the full country profile often covers it."))}</p>
  <div class="seek"><label for="cq" class="vh">{r.t(("Filtrer la liste des pays", "Filter the list of countries"))}</label><input type="search" id="cq" autocomplete="off" placeholder="{r.t(("Filtrer les pays…", "Filter countries…"))}"></div>
  <div class="chip-gs">{chips}</div>
  <div class="tblw"><table class="cmp"><thead><tr><th></th>{th}</tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section class="s"><div class="wrap">
  <h2 class="t">{r.t(('La chambre basse en un coup d’œil', 'The lower house at a glance'))}</h2>
  <p class="intro">{r.t(("Composition actuelle de la chambre élue directement (pour l'UE : le Parlement européen), par groupe, de gauche à droite à titre indicatif, pour les pays choisis plus haut.", "Current make-up of the directly elected chamber (for the EU: the European Parliament), by group, from left to right as a rough guide, for the countries picked above."))}</p>
  <div class="minis">{minis}</div>
  <p class="src">{r.t(("Sources : les fiches de chaque pays, où chaque chiffre est sourcé.", "Sources: each country profile, where every figure is sourced."))}</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>(function(){{var b=[].slice.call(document.querySelectorAll(".chip"));function u(){{var on={{}};b.forEach(function(x){{on[x.dataset.k]=x.getAttribute("aria-pressed")==="true"}});[].forEach.call(document.querySelectorAll(".cmp [data-k],.minis [data-k]"),function(c){{c.hidden=!on[c.dataset.k]}});[].forEach.call(document.querySelectorAll(".chip-g"),function(g){{var n=g.querySelectorAll(".chip[aria-pressed=true]").length;g.querySelector(".chip-sel").textContent=n?" · "+n+(document.documentElement.lang==="fr"?(n>1?" choisis":" choisi"):" selected"):""}})}}b.forEach(function(x){{x.addEventListener("click",function(){{x.setAttribute("aria-pressed",x.getAttribute("aria-pressed")==="true"?"false":"true");u()}})}});var cq=document.getElementById("cq");function f(){{var v=cq.value.trim().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();b.forEach(function(x){{x.hidden=!!v&&x.dataset.q.indexOf(v)<0&&x.getAttribute("aria-pressed")!=="true"}});[].forEach.call(document.querySelectorAll(".chip-g"),function(g){{var any=g.querySelector(".chip:not([hidden])");g.hidden=!any;if(v&&any)g.open=true}})}}cq.addEventListener("input",f);u()}})()</script>\n</body>\n</html>\n')
    return path, "".join(o)


def _cd(k):
    """Données d'une fiche, France comprise."""
    return C.FRANCE if k == "france" else C.COUNTRIES.get(k)


def news_block(r):
    """Accueil : actualités récentes et à venir, reprises des fiches (C.HOME_NEWS)."""
    N = getattr(C, "HOME_NEWS", None)
    if not N:
        return ""
    def item(key, title, kind):
        d = _cd(key) or {}
        lst = (d.get("agenda") or {}).get("news" if kind == "recent" else "next", [])
        it = next((x for x in lst if x["h"][1] == title), None)
        if not it:
            raise SystemExit(f"HOME_NEWS : introuvable dans {key} : {title}")
        txt = r.t(it.get("p", ("", "")))
        first = txt.split(". ")[0].rstrip(".") + "." if txt else ""
        return (f'<li><a href="{r.url(key)}#agenda"><span class="nd">{e(r.t(it["d"]))}</span>'
                f'<span class="nc">{e(r.t(d["name"]))}</span><b>{e(r.t(it["h"]))}</b>'
                f'{f"<small>{e(first)}</small>" if first else ""}</a></li>')
    def recent_key(kt):
        d = _cd(kt[0])["agenda"]["news"]
        it = next((x for x in d if x["h"][1] == kt[1]), None)
        return news_key(it["d"]) if it else (0, 0, 0)
    rec = "".join(item(k, t, "recent") for k, t in sorted(N["recent"], key=recent_key, reverse=True))
    # À venir : les échéances choisies qui ne sont pas encore passées, complétées par les prochaines
    # échéances majeures du calendrier, pour en afficher toujours autant.
    want = len(N["next"])
    picked = []
    for k, t in N["next"]:
        it = next((x for x in (_cd(k) or {}).get("agenda", {}).get("next", []) if x["h"][1] == t), None)
        if it and not is_past(end_key(it["d"])):
            picked.append((k, t))
    seen = {k for k, _ in picked}
    for x in calendar_items(r):
        if len(picked) >= want:
            break
        if x["k"] in seen or not (x["hot"] or x["el"]) or not x["key"][2]:
            continue
        it = next((y for y in _cd(x["k"])["agenda"]["next"] if r.t(y["h"]) == x["h"]), None)
        if it:
            picked.append((x["k"], it["h"][1])); seen.add(x["k"])
    picked.sort(key=lambda kt: end_key(next(y for y in _cd(kt[0])["agenda"]["next"] if y["h"][1] == kt[1])["d"]) or (9999, 0, 0))
    nxt = "".join(item(k, t, "next") for k, t in picked)
    return f"""<section class="s home" id="actualites"><div class="wrap">
  <h2 class="t">{r.t(('Actualités récentes et à venir', 'Recent and upcoming news'))}</h2>
  <p class="intro">{r.t(('Une sélection tirée des fiches, où chaque fait est sourcé. Mise à jour le ', 'A selection from the profiles, where every fact is sourced. Updated on '))}{e(r.t(N['updated']))}.</p>
  <div class="news">
    <div><h3 class="sub">{r.t(('Récemment', 'Recently'))}</h3><ul class="clean nl">{rec}</ul></div>
    <div><h3 class="sub">{r.t(('À venir', 'Coming up'))}</h3><ul class="clean nl">{nxt}</ul></div>
  </div>
</div></section>"""


def home_page(lang):
    r = R(lang)
    path = "/fr/" if lang == "fr" else "/"
    alt = "/" if lang == "fr" else "/fr/"
    title = r.t(("Archè : la vie politique de chaque pays, expliquée · Stoicism", "Archè: every country's politics, explained · Stoicism"))
    desc = r.t(("Archè explique la vie politique de chaque pays : régime, institutions, partis, élections et enjeux, avec des sources officielles. Une création Stoicism.",
                "Archè explains each country's politics: system, institutions, parties, elections and issues, with official sources. A Stoicism creation."))
    o = [head(r, title, desc, path, alt, ld=[
        {"@type": "WebSite", "@id": SITE + path + "#site", "name": "Archè", "alternateName": "Archepedia", "url": SITE + path, "description": desc, "inLanguage": lang, "publisher": PUBLISHER},
        {"@type": "Organization", "name": "Archè", "url": SITE + "/", "logo": SITE + "/img/favicon.svg", "parentOrganization": PUBLISHER, "email": "contact@archepedia.eu"}])]
    o.append(f'<p class="notice" role="note">{r.t(C.HOME["notice"])}{upd_link(r, "home")}</p>\n\n')
    o.append(header(r, "", alt, ""))
    def dname(k):
        return r.t(C.CMP[k]["name"]) if k in C.CMP else r.t(C.COUNTRIES[k]["name"])
    def bothnames(k):
        n = C.CMP[k]["name"] if k in C.CMP else C.COUNTRIES[k]["name"]
        extra = C.SEARCH_ALIASES.get(k, "")
        return norm(" ".join([n[0], n[1], extra]))
    def otag(k, g):
        if g[1] != "Internal institutions and organs" or k not in C.INNER_TAG:
            return ""
        c, t = C.INNER_TAG[k]
        return f' <em class="otag otag-{c}">{e(r.t(t))}</em>'
    def tile(k, g=("", "")):
        return f'<a class="country on" href="{r.url(k)}" data-q="{e(bothnames(k))}"><b>{e(dname(k))}{otag(k, g)}</b><span>{'<i class="warn" title="' + e(r.t(("Situation de crise ou en évolution rapide", "Crisis or fast-moving situation"))) + '">' + alert_emoji(k) + '</i> ' if k in C.ALERTS else ''}{r.t(("Lire la fiche", "Read the profile"))}</span></a>'
    groups = []
    for gname, keys in C.GROUPS:
        ks = sorted(keys, key=lambda k: norm(dname(k)))
        lead = [k for k in C.GROUP_LEAD.get(gname[1], []) if k in ks]
        ks = lead + [k for k in ks if k not in lead]
        more = r.t(("Voir les %n autres", "Show the %n others"))
        less = r.t(("Réduire la liste", "Show fewer"))
        note = f'<p class="grp-note">{r.t(INNER_NOTE)}</p>' if gname[1] == "Internal institutions and organs" else ""
        groups.append(f'<div class="grp"><h3 class="sub">{e(r.t(gname))} <span style="font-weight:400;color:var(--mute)">· {len(ks)}</span></h3>{note}<div class="countries">{"".join(tile(k, gname) for k in ks)}</div>'
                      f'<button type="button" class="more" hidden data-more="{e(more)}" data-less="{e(less)}"></button></div>')
    facts = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}<small>{e(r.t(s))}</small></dd></div>" for k, v, s in C.HOME["facts"])
    feats = cards(r, C.HOME["features"])
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="logo"><span class="brand">{ARCHE_MARK}<b>Arch<em>è</em></b></span> {r.t(('une création Stoicism', 'a Stoicism creation'))}</p>
    <h1 class="t">{r.t(('Comprendre qui gouverne, et comment.', 'Understand who governs, and how.'))}</h1>
    <p class="lead">{r.t(C.HOME['lead'])}</p>
    <p class="lead">{r.t(("Nous vérifions au moins une fois par semaine qu'aucune information ne soit dépassée. Pour savoir ce qui a changé, reportez-vous à la page des ", "We check at least once a week that no information is out of date. To see what has changed, look at the "))}<a href="{r.url('updates')}">{r.t(("dernières modifications", "latest changes"))}</a>{r.t((" ou au bandeau en haut de chaque fiche.", " page or the banner at the top of each profile."))}</p>
    <dl class="facts">{facts}</dl>
    <div class="tools">{"".join(f'<a class="btn" href="{h}">{r.t(t)}</a>' for _g, ls in nav_groups(r) for h, t, *fl in ls if not fl)}</div>
    <p class="ai-note">{r.t(('Notre position est transparente : voir ', 'Our position is transparent: see '))}<a href="{r.t(('https://novacorporate.eu/fr/ia.html', 'https://novacorporate.eu/ai.html'))}" target="_blank" rel="noopener">{r.t(('notre notice sur l\'IA', 'our notice on AI'))}</a>.</p>
  </div>
</div>

<main>
<section class="s home" id="pays"><div class="wrap">
  <h2 class="t">{r.t(('Les pays', 'Countries'))}</h2>
  <p class="intro full">{r.t(C.HOME['countries_i'])}</p>
  {map_block(r)}
  <div class="seek"><label for="q" class="vh">{r.t(('Rechercher un pays, une organisation, un dirigeant, un parti ou une notion', 'Search for a country, an organisation, a leader, a party or a notion'))}</label><input type="search" id="q" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="q-res" placeholder="{r.t(('Pays, organisation, dirigeant, parti, notion…', 'Country, organisation, leader, party, notion…'))}"><ul id="q-res" class="seek-res" role="listbox" hidden data-src="/search-{lang}.json?v={V}"></ul></div>
  {''.join(groups)}
  <p class="empty" hidden>{r.t(('Aucune fiche ne correspond. Essayez un autre nom, en français ou en anglais.', 'No profile matches. Try another name, in English or French.'))}</p>
</div></section>

{news_block(r)}

<section class="s home"><div class="wrap">
  <h2 class="t">{r.t(('Ce que contient chaque fiche', 'What each profile contains'))}</h2>
  {feats}
</div></section>

<section class="s home" id="villes"><div class="wrap">
  <h2 class="t">{r.t(('Les grandes villes du monde', 'Major world cities'))}</h2>
  <p class="intro full">{r.t((f"Un globe à faire tourner : cliquez sur une ville pour ouvrir sa page, avec son histoire et sa situation actuelle. {len(VL.CITIES)} villes présentées, d'Alep à Tokyo.", f"A globe to spin: click a city to open its page, with its history and current situation. {len(VL.CITIES)} cities covered, from Aleppo to Tokyo."))}</p>
  <p><a class="btn" href="{r.url("cities")}">{r.t(("Ouvrir le globe", "Open the globe"))}</a></p>
</div></section>

<section class="s home" id="cours"><div class="wrap">
  <h2 class="t">{r.t(('Apprendre le droit constitutionnel', 'Learn constitutional law'))}</h2>
  <p class="intro full">{r.t(("Des cours courts pour comprendre comment les États s'organisent, avec les textes fondamentaux, les grandes décisions de justice et l'histoire constitutionnelle de plusieurs pays.", "Short courses to understand how states are organised, with founding texts, landmark court rulings and the constitutional history of several countries."))}</p>
  {home_courses(r)}
  <p><a class="btn" href="{r.url("courses")}">{r.t(("Voir tous les cours", "See all courses"))}</a></p>
</div></section>

<section class="s home"><div class="wrap">
  <h2 class="t">{r.t(('Notre méthode', 'Our method'))}</h2>
  {cards(r, C.HOME['method'])}
</div></section>

<section class="s home escld" aria-labelledby="escld-h"><div class="wrap">
  <div class="escld-b">
    <picture><source srcset="/img/escld.webp" type="image/webp"><img src="/img/escld.png" alt="{r.t(('Logo de l’ESCLD', 'ESCLD logo'))}" width="120" height="120" loading="lazy"></picture>
    <div>
      <h2 id="escld-h">{r.t(("Rejoignez l'association European Student Council for Law and Diplomacy", "Join the European Student Council for Law and Diplomacy"))}</h2>
      <p>{r.t(("L'association rassemble des étudiants et des jeunes qui souhaitent approfondir leur compréhension du droit, de la diplomatie, des relations internationales et des affaires européennes.", "The association brings together students and young people who want to deepen their understanding of law, diplomacy, international relations and European affairs."))}</p>
      <p class="escld-m"{'' if r.lang == 'fr' else ' lang="fr"'}>Du droit naissent les voix qui rapprochent les nations.</p>
      <a class="escld-btn" href="https://escld.eu" target="_blank" rel="noopener">{r.t(("Découvrir l'association", "Discover the association"))}</a>
    </div>
  </div>
</div></section>
</main>

""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{HOME_JS}</script>\n<script>{MAP_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Calendrier politique : élections et grandes échéances (/calendar/, /fr/calendrier/)
# Il reprend les « Prochaines échéances » de chaque fiche : rien n'est saisi deux fois.
# ---------------------------------------------------------------------------
import re as _re

def _today():
    """Date du jour à Paris (ou ARCHE_TODAY=AAAA-MM-JJ pour tester) : les échéances passées disparaissent toutes seules."""
    import datetime as _dt, os as _os
    from zoneinfo import ZoneInfo as _ZI
    s = _os.environ.get("ARCHE_TODAY")
    d = _dt.date.fromisoformat(s) if s else _dt.datetime.now(_ZI("Europe/Paris")).date()
    return (d.year, d.month, d.day)


TODAY = _today()
_MONTHS = {m: i + 1 for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"])}
_MONTHS.update({m: i + 1 for i, m in enumerate(["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"])})
_SEASON = {"early": (2, 0), "début": (2, 0), "spring": (4, 0), "printemps": (4, 0), "mid": (6, 30), "summer": (7, 0), "été": (7, 0), "second half": (9, 0),
           "second semestre": (9, 0), "autumn": (10, 0), "automne": (10, 0), "late": (11, 0), "fin": (11, 0)}
_ELEC = _re.compile(r"election|élection|referendum|référendum|primar|run-off|\bround\b|\btour\b|caucus|présidentielle|législatives|européennes|sénatoriales|régionales|municipales|départementales|\bpolls\b|scrutin|vote populaire|votation|popular vote", _re.I)


def date_key(s):
    """Clé de tri (année, mois, jour) d'une date écrite en toutes lettres ; None si elle n'est pas datée."""
    t = _re.sub(r"^(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|monday|tuesday|wednesday|thursday|friday|saturday|sunday),?\s+", "", s.lower().strip())
    if _re.match(r"^(until|every|ongoing|not set|then|to come|chaque|tous les|en cours|non fixée|ensuite|à venir|jusqu)", t):
        return None
    after = t.startswith(("après ", "after "))
    t = _re.sub(r"^(by|au plus tard (le |en )?|avant (le )?|d'ici (le |à )?|après |after )", "", t).strip()
    years = _re.findall(r"\b(20\d\d)\b", t)
    if not years:
        return None
    if "winter" in t or "hiver" in t:
        return (int(years[0]), 12, 22)
    y = int(years[0])
    day = _re.match(r"^(\d{1,2})(er)?\b", t)
    month = next((v for k, v in sorted(_MONTHS.items(), key=lambda kv: -len(kv[0])) if _re.search(r"\b" + k + r"\b", t)), None)
    if month:
        if day:
            return (y, month, int(day.group(1)))
        for k, (_, dd) in _SEASON.items():
            if t.startswith(k):
                return (y, month, 5 if k in ("early", "début") else 25 if k in ("late", "fin") else 15)
        return (y, month, 29 if after else 0)
    for k, (m, dd) in _SEASON.items():
        if t.startswith(k):
            return (y, m, dd)
    return (y, 13, 0)


def _france_items(lang):
    """Échéances de la fiche France (c_france.py)."""
    return C.FRANCE["agenda"]["next"]


def news_key(d):
    """Clé de tri d'une actualité passée : pour une période, c'est le dernier jour qui compte."""
    s = d[1] if isinstance(d, tuple) else d
    s = _re.sub(r"(\d{1,2})(?:st|nd|rd|th|er)?(?:\s*[-–]\s*|\s+(?:to|and|à|au|et)\s+)(\d{1,2})", r"\2", s)
    s = _re.sub(r"\b([A-Za-zéû]+)(?:\s*[-–]\s*|\s+(?:to|and|et|à)\s+)([A-Za-zéû]+)(\s+\d{4})", r"\2\3", s)
    return date_key(s) or (0, 0, 0)


def by_recent(items):
    return sorted(items, key=lambda x: news_key(x["d"]), reverse=True)


def end_key(d):
    """Dernier jour d'une échéance (pour une période, le dernier jour) ; None si elle n'est pas datée."""
    k = news_key(d)
    if k == (0, 0, 0) and isinstance(d, tuple):
        k = news_key(d[0])
    return None if k == (0, 0, 0) else k


def is_past(key, today=None):
    """Vrai si l'échéance est terminée : jour passé, mois passé (date au mois près) ou année passée."""
    today = today or TODAY
    if not key:
        return False
    if key[2] and key[1] <= 12:
        return key < today
    if key[1] <= 12:
        return key[:2] < today[:2]
    return key[0] < today[0]


def upcoming(lst):
    """Les « Prochaines échéances » d'une fiche, sans celles qui sont déjà passées."""
    return [x for x in lst if not is_past(end_key(x["d"]))]


def calendar_items(r, include_past=False):
    group_of = {k: g for g, ks in C.GROUPS for k in ks}
    src = [("france", C.FRANCE, _france_items(r.lang))]
    src += [(k, d, (d.get("agenda") or {}).get("next", [])) for k, d in C.COUNTRIES.items() if not d.get("no_cal")]
    items = []
    for k, d, lst in src:
        for it in lst:
            # même clé de date dans les deux langues : le français d'abord, l'anglais en secours
            key = date_key(it["d"][0] if isinstance(it["d"], tuple) else it["d"]) or date_key(it["d"][1] if isinstance(it["d"], tuple) else it["d"])
            if not key:
                continue
            end = end_key(it["d"]) or key
            if not include_past and is_past(end):
                continue
            txt = r.t(it.get("p", ("", ""))) or ""
            items.append({"k": k, "key": key, "end": end, "d": r.t(it["d"]), "h": r.t(it["h"]), "p": txt, "hot": it.get("hot", False),
                          "el": bool(_ELEC.search(" ".join(it["h"]) if isinstance(it["h"], tuple) else it["h"])),
                          "g": group_of.get(k, C.GROUPS[0][0]), "name": r.t(d["name"]), "flag": d.get("flag", [])})
    items.sort(key=lambda x: (x["key"], x["name"]))
    return items


CAL_JS = ("(function(){var f=document.querySelectorAll('[data-f]'),it=[].slice.call(document.querySelectorAll('.evc li')),ys=[].slice.call(document.querySelectorAll('.cal-y')),"
          "em=document.querySelector('.cal-empty'),st={t:'all',g:'all'};function u(){var n=0;it.forEach(function(x){var ok=(st.t==='all'||x.dataset.el==='1')&&(st.g==='all'||x.dataset.g===st.g);x.hidden=!ok;if(ok)n++});"
          "ys.forEach(function(y){y.hidden=!y.querySelector('li:not([hidden])')});em.hidden=n>0;document.getElementById('cal-n').textContent=n}"
          "[].forEach.call(f,function(b){b.addEventListener('click',function(){var g=b.dataset.f;[].forEach.call(document.querySelectorAll('[data-f=\"'+g+'\"]'),function(o){o.setAttribute('aria-pressed','false')});"
          "b.setAttribute('aria-pressed','true');st[g]=b.dataset.v;u()})});u()})()")


def calendar_page(lang):
    r = R(lang)
    path = r.url("calendar")
    alt = r.other("calendar")
    title = r.t(("Calendrier politique : élections et grandes échéances · Archè", "Political calendar: elections and key dates · Archè"))
    desc = r.t(("Toutes les élections et les grandes échéances politiques à venir dans les pays et les organisations d'Archè, par date, avec leur source.",
                "Every upcoming election and key political date in the countries and organisations covered by Archè, by date, with its source."))
    items = calendar_items(r)
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=r.t(C.HOME_NEWS["updated"]))}{upd_link(r, "calendar")}</p>\n\n')
    o.append(header(r, "", alt, r.t(("Calendrier", "Calendar"))))
    home = "/fr/" if lang == "fr" else "/"
    years = {}
    for x in items:
        years.setdefault(x["key"][0], []).append(x)
    blocks = []
    for y, xs in years.items():
        lis = []
        for x in xs:
            flag = (f'<img src="/img/flags/{FLAG_ISO[x["k"]]}.svg" alt="" width="18" height="13" loading="lazy">' if x["k"] in FLAG_ISO
                    else "".join(f'<span style="background:{c}"></span>' for c in x["flag"][:3]))
            first = x["p"].split(". ")[0].rstrip(".") + "." if x["p"] else ""
            tag = f'<em class="tg">{r.t(("Élection", "Election"))}</em>' if x["el"] else ""
            href = r.url(x["k"]) + "#agenda"
            lis.append(f'<li data-el="{1 if x["el"] else 0}" data-g="{e(x["g"][1])}"{" class=hot" if x["hot"] else ""}><a href="{href}">'
                       f'<span class="cd">{e(x["d"])}</span><span class="cc"><i class="fl" aria-hidden="true">{flag}</i>{e(x["name"])}</span>'
                       f'<span class="ch"><b>{e(x["h"])}</b>{tag}{f"<small>{e(first)}</small>" if first else ""}</span></a></li>')
        blocks.append(f'<div class="cal-y"><h3 class="sub">{y}</h3><ul class="clean evc">{"".join(lis)}</ul></div>')
    gbtn = "".join(f'<button type="button" class="pill" data-f="g" data-v="{e(g[1])}" aria-pressed="false">{e(r.t(g))}</button>' for g, ks in C.GROUPS)
    n_el = sum(1 for x in items if x["el"])
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Calendrier', 'Calendar'))}</p>
    <h1 class="t">{r.t(('Calendrier politique', 'Political calendar'))}</h1>
    <p class="lead">{r.t((f"{len(items)} échéances à venir, dont {n_el} élections ou référendums, réunies à partir des fiches de chaque pays et organisation. Chaque date renvoie à la fiche, où elle est sourcée.", f"{len(items)} upcoming dates, including {n_el} elections or referendums, gathered from each country and organisation profile. Each date links to the profile, where it is sourced."))}</p>
    <div class="tools"><a class="btn" href="{r.url('elections')}">{r.t(("Seulement les élections nationales, avec compte à rebours", "National elections only, with countdown"))}</a><button class="btn" type="button" data-print data-goatcounter-click="imprimer">{ui(r, 'print')}</button></div>
    <div class="tools">{ics_tools(r, 0)}</div>
    {ics_note(r)}
    <p class="print-note">{ui(r, 'print_note', u=path, d=r.t(C.HOME_NEWS['updated']))}</p>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  <div class="filters" role="group" aria-label="{r.t(('Filtrer le calendrier', 'Filter the calendar'))}">
    <div><button type="button" class="pill" data-f="t" data-v="all" aria-pressed="true">{r.t(('Toutes les échéances', 'All dates'))}</button><button type="button" class="pill" data-f="t" data-v="el" aria-pressed="false">{r.t(('Élections et référendums', 'Elections and referendums'))}</button></div>
    <div><button type="button" class="pill" data-f="g" data-v="all" aria-pressed="true">{r.t(('Toutes les régions', 'All regions'))}</button>{gbtn}</div>
  </div>
  <p class="cal-n" aria-live="polite"><b id="cal-n">{len(items)}</b> {r.t(('échéances affichées', 'dates shown'))}</p>
  <ul class="clean cal-lg">
    <li><i class="lg-hot" aria-hidden="true"></i>{r.t(('Liseré doré : échéance majeure, signalée comme telle dans la fiche du pays.', 'Gold edge: a major date, flagged as such in the country profile.'))}</li>
    <li><i class="lg-el" aria-hidden="true">{r.t(('Élection', 'Election'))}</i>{r.t(('Élection ou référendum.', 'Election or referendum.'))}</li>
    <li>{r.t(('Les dates approximatives (\u00ab\u00a0printemps\u00a0\u00bb, \u00ab\u00a0au plus tard\u00a0\u00bb…) sont reprises telles quelles et placées au mieux.', 'Approximate dates (“spring”, “by”…) are kept as written and placed as closely as possible.'))}</li>
  </ul>
  {''.join(blocks)}
  <p class="empty cal-empty" hidden>{r.t(('Aucune échéance pour ce filtre.', 'No date for this filter.'))}</p>
  <p class="src">{r.t(("Sources : la section « Dates et actualités » de chaque fiche, où chaque date est sourcée. Mis à jour le ", "Sources: the “Dates and news” section of each profile, where every date is sourced. Updated on "))}{e(r.t(C.HOME_NEWS['updated']))}.</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{CAL_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Dernières modifications (/updates/, /fr/modifications/)
# Les dates viennent de updates.json (voir updates.py et le workflow arche-updates.yml).
# Mêmes groupes que l'accueil, chaque groupe par ordre alphabétique.
# ---------------------------------------------------------------------------
C.SLUGS.setdefault("updates", ("modifications", "updates"))
_UJOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
_UMOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
_UDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
_UMONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# Le script de la page est dans updates.js (dates, menus déroulants et diffs).


def _upd_load():
    f = ROOT / "updates.json"
    return json.loads(f.read_text(encoding="utf-8")).get("pages", {}) if f.exists() else {}


def _upd_fmt(r, iso):
    """Date et heure de Paris, comme le fera le navigateur (texte de secours sans JavaScript)."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    d = datetime.fromisoformat(iso).astimezone(ZoneInfo("Europe/Paris"))
    if r.lang == "fr":
        return f"{_UJOURS[d.weekday()].capitalize()} {d.day}{'er' if d.day == 1 else ''} {_UMOIS[d.month - 1]} {d.year}", f"{d.hour:02d} h {d.minute:02d}"
    return f"{_UDAYS[d.weekday()]} {d.day} {_UMONTHS_EN[d.month - 1]} {d.year}", f"{d.hour:02d}:{d.minute:02d}"


def updates_page(lang):
    r = R(lang)
    fr, en = R("fr"), R("en")
    path = r.url("updates")
    alt = r.other("updates")
    title = r.t(("Dernières modifications · Archè", "Latest changes · Archè"))
    desc = r.t(("La date et l'heure de la dernière modification de chaque page d'Archè, classées comme sur l'accueil.",
                "The date and time each Archè page was last changed, grouped as on the home page."))
    P = _upd_load()
    home = "/fr/" if lang == "fr" else "/"

    def stamp(paths):
        isos = [P[p] for p in paths if p in P]
        if not isos:
            return "", "—", ""
        from datetime import datetime
        iso = max(isos, key=lambda x: datetime.fromisoformat(x))
        return (iso,) + _upd_fmt(r, iso)

    def tile(name, href, paths, note="", anchor="", tag="", vd=None):
        iso, d, h = stamp(paths)
        n = f'<i class="un">{e(note)}</i>' if note else ""
        if vd:
            n += f'<i class="uv">{e(r.t(("Vérifiée le ", "Checked on ")) + r.t(vd))}</i>'
        return (f'<details class="upd"{f' id="{anchor}"' if anchor else ""} data-p="{" ".join(paths)}"><summary><span class="un-w"><b>{e(name)}{tag}</b>{n}</span>'
                f'<time datetime="{e(iso)}"><span class="ud">{e(d)}</span><span class="uh">{e(h)}</span></time><i class="chev" aria-hidden="true"></i></summary>'
                f'<div class="upd-b"><p class="upd-open"><a href="{href}">{r.t(("Ouvrir la page", "Open the page"))}</a></p><div class="upd-d"></div></div></details>')

    def dname(k):
        return r.t(C.CMP[k]["name"]) if k in C.CMP else r.t(C.COUNTRIES[k]["name"])

    about_note = r.t(("À propos : histoire et rôle réel", "About: history and real role"))
    groups = []

    def grp(gid, label, n, inner):
        """Un groupe de la page, repéré par une ancre pour le menu des sections."""
        return (gid, label, f'<div class="grp upd-g" id="{gid}"><h3 class="sub">{e(label)} <span style="font-weight:400;color:var(--mute)">· {n}</span></h3>'
                            f'<div class="updl">{inner}</div></div>')
    for gname, keys in C.GROUPS:
        items = []
        for k in keys:
            tg = ""
            if gname[1] == "Internal institutions and organs" and k in C.INNER_TAG:
                c, t = C.INNER_TAG[k]
                tg = f' <em class="otag otag-{c}">{e(r.t(t))}</em>'
            vd = C.FRANCE.get("date", C.DATE) if k == "france" else C.COUNTRIES.get(k, {}).get("date", C.DATE)
            items.append((dname(k), tile(dname(k), r.url(k), [fr.url(k), en.url(k)], anchor=k, tag=tg, vd=vd)))
            if k in C.ABOUT:
                items.append((dname(k) + " 2", tile(dname(k), about_url(r, k), [about_url(fr, k), about_url(en, k)], about_note, k + "-about", tag=tg, vd=C.ABOUT[k].get("date", C.DATE))))
        items.sort(key=lambda x: norm(x[0]))
        groups.append(grp("g-" + norm(gname[0]).replace(" ", "-").replace("'", "-"), r.t(gname), len(items), "".join(t for _, t in items)))
    gen = [(r.t(("Accueil", "Home")), home, ["/fr/", "/"], "", "home"),
           (r.t(("Calendrier politique", "Political calendar")), r.url("calendar"), [fr.url("calendar"), en.url("calendar")], "", "calendar", "", C.DATE),
           (r.t(("Comparer les pays", "Compare countries")), r.url("compare"), [fr.url("compare"), en.url("compare")], "", "compare", "", C.DATE)]
    gen.append((r.t(("Articles", "Articles")), r.url("articles"), [fr.url("articles"), en.url("articles")], "", "articles", "", AR.DATE))
    gen.append((r.t(("Les grandes villes du monde", "Major world cities")), r.url("cities"), [fr.url("cities"), en.url("cities")], "", "cities", "", VL.CITIES_DATE))
    gen.sort(key=lambda x: norm(x[0]))
    groups.insert(0, grp("g-generales", r.t(("Pages générales", "General pages")), len(gen), "".join(tile(*g) for g in gen)))
    arts = sorted([(r.t(x["title"]), _art_url(r, x), [_art_url(fr, x), _art_url(en, x)], "", "article-" + x["id"], "", x.get("date")) for x in AR.ARTICLES], key=lambda x: norm(x[0]))
    if arts:
        groups.append(grp("g-articles", r.t(("Articles", "Articles")), len(arts), "".join(tile(*g) for g in arts)))
    vls = sorted([(r.t(c["name"]), r.url("city-" + c["id"]), [fr.url("city-" + c["id"]), en.url("city-" + c["id"])],
                   r.t(c["region"][1]) + " · " + r.t(c["facts"][0][1]), "city-" + c["id"], "", VL.CITIES_DATE) for c in VL.CITIES], key=lambda x: norm(x[0]))
    if vls:
        groups.append(grp("g-villes", r.t(("Villes du monde", "World cities")), len(vls), "".join(tile(*g) for g in vls)))
    last = ""
    if P:
        from datetime import datetime
        iso = max(P.values(), key=lambda x: datetime.fromisoformat(x))
        d, h = _upd_fmt(r, iso)
        last = f"{d[0].lower() + d[1:] if lang == 'fr' else d}{r.t((' à ', ' at '))}{h}"
    o = [head(r, title, desc, path, alt)]
    o.append(header(r, "", alt, r.t(("Modifications", "Changes"))))
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Dernières modifications', 'Latest changes'))}</p>
    <h1 class="t">{r.t(('Dernières modifications', 'Latest changes'))}</h1>
    <p class="lead">{r.t(("La date et l'heure (heure de Paris) de la dernière modification de chaque page, classées comme sur l'accueil et par ordre alphabétique. Ouvrez une page pour voir ce qui a changé : en rouge ce qui a été retiré, en vert ce qui a été ajouté. Une fiche compte ses versions française et anglaise : la date est celle de la plus récente.", "The date and time (Paris time) each page was last changed, grouped as on the home page and in alphabetical order. Open a page to see what changed: removed lines in red, added lines in green. A profile covers its French and English versions: the date is that of the most recent one."))}</p>
    <div class="tools rss-t"><button class="btn" type="button" data-rss="{SITE}{"/fr/rss.xml" if r.lang == "fr" else "/rss.xml"}">{r.t(("Copier l'adresse du flux RSS", "Copy the RSS feed address"))}</button><a class="btn" href="https://feedly.com/i/subscription/feed/{SITE}{"/fr/rss.xml" if r.lang == "fr" else "/rss.xml"}" target="_blank" rel="noopener">{r.t(("S'abonner avec Feedly", "Subscribe with Feedly"))}</a></div>
    <p class="rss-m" id="rss-m" role="status" aria-live="polite" hidden></p>
    <script>document.addEventListener('click',function(ev){{var b=ev.target.closest('[data-rss]');if(!b)return;var u=b.dataset.rss,m=document.getElementById('rss-m');function ok(){{m.textContent={json.dumps(r.t(("Adresse copiée : collez-la dans votre lecteur de flux RSS. ", "Address copied: paste it into your RSS reader. ")))}+u;m.hidden=false}}(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(ok,function(){{prompt({json.dumps(r.t(("Copiez cette adresse dans votre lecteur de flux RSS :", "Copy this address into your RSS reader:")))},u)}})}})</script>
    <dl class="facts"><div><dt>{r.t(('Dernière modification du site', 'Latest change to the site'))}</dt><dd id="upd-last">{e(last) or '—'}</dd></div></dl>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(("Catégories de la page", "Page categories"))}"><div class="wrap">{"".join(f'<a href="#{gid}">{e(label)}</a>' for gid, label, _ in groups)}</div></nav>
<main>
<section class="s"><div class="wrap">
  {''.join(h for _, _, h in groups)}
  <p class="src">{r.t(("Source : l'historique des modifications du site. Une simple mise à jour technique des feuilles de style ne compte pas comme une modification.", "Source: the site's change history. A purely technical stylesheet update does not count as a change."))}</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script src="/updates.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Carte du monde cliquable (accueil). Fond : worldmap.json (voir mapgen.py).
# ---------------------------------------------------------------------------
MAP_NAMES = {"France": "france", "Germany": "germany", "United Kingdom": "uk", "Spain": "spain", "Italy": "italy", "United States of America": "usa", "Israel": "israel",
             "Russia": "russia", "Netherlands": "netherlands", "Belgium": "belgium", "Poland": "poland", "Portugal": "portugal", "Sweden": "sweden", "Austria": "austria",
             "Greece": "greece", "Denmark": "denmark", "Finland": "finland", "Ireland": "ireland", "Czechia": "czechia", "Hungary": "hungary", "Romania": "romania",
             "Switzerland": "switzerland", "Norway": "norway", "Bulgaria": "bulgaria", "Croatia": "croatia", "Cyprus": "cyprus", "Estonia": "estonia", "Latvia": "latvia",
             "Lithuania": "lithuania", "Luxembourg": "luxembourg", "Slovakia": "slovakia", "Slovenia": "slovenia", "Iceland": "iceland", "Ukraine": "ukraine",
             "Moldova": "moldova", "Belarus": "belarus", "Serbia": "serbia", "Bosnia and Herz.": "bosnia", "Montenegro": "montenegro", "Macedonia": "north-macedonia",
             "Albania": "albania", "Kosovo": "kosovo", "Turkey": "turkey", "Georgia": "georgia", "Armenia": "armenia", "Azerbaijan": "azerbaijan", "Canada": "canada",
             "Mexico": "mexico", "China": "china", "Tanzania": "tanzania", "Uganda": "uganda", "Angola": "angola", "Mozambique": "mozambique", "Zambia": "zambia", "Zimbabwe": "zimbabwe", "Chad": "chad", "Somalia": "somalia", "S. Sudan": "south-sudan", "Benin": "benin", "Bhutan": "bhutan", "Cambodia": "cambodia", "Laos": "laos", "Nepal": "nepal", "Sri Lanka": "sri-lanka", "Timor-Leste": "east-timor", "Japan": "japan", "Algeria": "algeria", "Morocco": "morocco", "Madagascar": "madagascar", "Iran": "iran", "Iraq": "iraq", "Lebanon": "lebanon", "Senegal": "senegal", "Congo": "congo", "Dem. Rep. Congo": "drc", "Burkina Faso": "burkina-faso", "Australia": "australia", "Brunei": "brunei", "India": "india", "Brazil": "brazil", "Saudi Arabia": "saudi-arabia", "South Africa": "south-africa", "South Korea": "south-korea", "Argentina": "argentina", "Indonesia": "indonesia", "Syria": "syria", "Palestine": "palestine", "Sudan": "sudan", "Venezuela": "venezuela", "Mali": "mali", "Niger": "niger", "Afghanistan": "afghanistan", "Pakistan": "pakistan", "Tunisia": "tunisia", "Egypt": "egypt", "Colombia": "colombia", "Chile": "chile", "Peru": "peru", "Cuba": "cuba", "Thailand": "thailand", "New Zealand": "new-zealand", "Kazakhstan": "kazakhstan", "Uzbekistan": "uzbekistan", "Turkmenistan": "turkmenistan", "Kyrgyzstan": "kyrgyzstan", "Tajikistan": "tajikistan", "Vietnam": "vietnam", "Ethiopia": "ethiopia", "United Arab Emirates": "uae", "Qatar": "qatar", "Nigeria": "nigeria", "Kenya": "kenya", "Philippines": "philippines", "Malaysia": "malaysia", "Jordan": "jordan", "Ecuador": "ecuador", "Bolivia": "bolivia", "Bangladesh": "bangladesh", "Taiwan": "taiwan", "Côte d'Ivoire": "ivory-coast", "Ghana": "ghana", "Uruguay": "uruguay", "Yemen": "yemen", "Kuwait": "kuwait", "Oman": "oman", "Bahrain": "bahrain", "Rwanda": "rwanda", "Paraguay": "paraguay", "North Korea": "north-korea", "Mongolia": "mongolia", "Myanmar": "myanmar", "Libya": "libya", "Haiti": "haiti", "Cameroon": "cameroon", "Guatemala": "guatemala", "Belize": "belize", "Honduras": "honduras", "El Salvador": "el-salvador", "Nicaragua": "nicaragua", "Costa Rica": "costa-rica", "Panama": "panama", "Dominican Rep.": "dominican-republic", "Jamaica": "jamaica", "Bahamas": "bahamas", "Trinidad and Tobago": "trinidad-and-tobago", "Dominica": "dominica", "Saint Lucia": "saint-lucia", "Guyana": "guyana", "Suriname": "suriname", "Greenland": "greenland", "Papua New Guinea": "papua-new-guinea", "W. Sahara": "western-sahara"}
# Drapeaux réels (flag-icons, licence MIT) : clé de fiche -> code du fichier img/flags/<code>.svg
FLAG_ISO = {"tanzania": "tz", "uganda": "ug", "angola": "ao", "mozambique": "mz", "zambia": "zm", "zimbabwe": "zw", "chad": "td", "somalia": "so", "south-sudan": "ss", "benin": "bj", "bhutan": "bt", "cambodia": "kh", "laos": "la", "maldives": "mv", "nepal": "np", "sri-lanka": "lk", "east-timor": "tl", "uzbekistan": "uz", "turkmenistan": "tm", "kyrgyzstan": "kg", "tajikistan": "tj", "france": "fr", "germany": "de", "uk": "gb", "spain": "es", "italy": "it", "usa": "us", "israel": "il", "russia": "ru", "netherlands": "nl", "belgium": "be", "poland": "pl", "portugal": "pt", "sweden": "se", "austria": "at", "greece": "gr", "denmark": "dk", "finland": "fi", "ireland": "ie", "czechia": "cz", "hungary": "hu", "romania": "ro", "switzerland": "ch", "norway": "no", "bulgaria": "bg", "croatia": "hr", "cyprus": "cy", "estonia": "ee", "latvia": "lv", "lithuania": "lt", "luxembourg": "lu", "malta": "mt", "slovakia": "sk", "slovenia": "si", "iceland": "is", "ukraine": "ua", "moldova": "md", "belarus": "by", "serbia": "rs", "bosnia": "ba", "montenegro": "me", "north-macedonia": "mk", "albania": "al", "kosovo": "xk", "andorra": "ad", "monaco": "mc", "san-marino": "sm", "liechtenstein": "li", "vatican": "va", "turkey": "tr", "georgia": "ge", "armenia": "am", "azerbaijan": "az", "canada": "ca", "mexico": "mx", "china": "cn", "japan": "jp", "algeria": "dz", "morocco": "ma", "madagascar": "mg", "burkina-faso": "bf", "congo": "cg", "senegal": "sn", "drc": "cd", "iran": "ir", "iraq": "iq", "lebanon": "lb", "australia": "au", "brunei": "bn", "india": "in", "brazil": "br", "saudi-arabia": "sa", "south-africa": "za", "south-korea": "kr", "argentina": "ar", "indonesia": "id", "syria": "sy", "palestine": "ps", "sudan": "sd", "venezuela": "ve", "mali": "ml", "niger": "ne", "afghanistan": "af", "pakistan": "pk", "tunisia": "tn", "egypt": "eg", "colombia": "co", "chile": "cl", "peru": "pe", "cuba": "cu", "bangladesh": "bd", "taiwan": "tw", "singapore": "sg", "ivory-coast": "ci", "ghana": "gh", "uruguay": "uy", "yemen": "ye", "kuwait": "kw", "oman": "om", "bahrain": "bh", "rwanda": "rw", "paraguay": "py", "north-korea": "kp", "mongolia": "mn", "myanmar": "mm", "libya": "ly", "haiti": "ht", "cameroon": "cm", "guatemala": "gt", "belize": "bz", "honduras": "hn", "el-salvador": "sv", "nicaragua": "ni", "costa-rica": "cr", "panama": "pa", "dominican-republic": "do", "jamaica": "jm", "bahamas": "bs", "trinidad-and-tobago": "tt", "dominica": "dm", "saint-lucia": "lc", "guyana": "gy", "suriname": "sr", "greenland": "gl", "papua-new-guinea": "pg", "eu": "eu", "un": "un", "euco": "eu", "council": "eu", "commission": "eu", "ep": "eu"}

MAP_MICRO = {"andorra": (1.52, 42.51), "monaco": (7.42, 43.74), "san-marino": (12.46, 43.94), "liechtenstein": (9.55, 47.14), "vatican": (12.45, 41.90), "malta": (14.40, 35.92), "singapore": (103.82, 1.35), "maldives": (73.51, 4.18)}


# Zooms régionaux des cartes du monde, en plus de « Monde » et « Europe » : régions où les pays sont trop petits
# pour être survolés à l'échelle du monde. (identifiant, (FR, EN), (longitude min, longitude max, latitude min, latitude max))
MAP_ZOOMS = [
    ("balkans", ("Balkans", "Balkans"), (13, 30.5, 39, 47)),
    ("caucasus", ("Caucase", "Caucasus"), (34.5, 55, 36, 46)),
    ("mideast", ("Moyen-Orient", "Middle East"), (32, 58, 20, 38)),
    ("wafrica", ("Afrique de l'Ouest", "West Africa"), (-18, 16, 3, 25)),
    ("seasia", ("Asie du Sud-Est", "Southeast Asia"), (92, 128, -9, 24)),
]


def _zoom_box(point, bb, ratio):
    """Cadre (viewBox) couvrant la zone, élargi aux proportions de la carte."""
    lo0, lo1, la0, la1 = bb
    pts = [point(lo, la) for lo in (lo0, (lo0 + lo1) / 2, lo1) for la in (la0, (la0 + la1) / 2, la1)]
    x0, x1 = min(x for x, _ in pts), max(x for x, _ in pts)
    y0, y1 = min(y for _, y in pts), max(y for _, y in pts)
    w, h = x1 - x0, y1 - y0
    if w / h < ratio:
        x0 -= (h * ratio - w) / 2; w = h * ratio
    else:
        y0 -= (w / ratio - h) / 2; h = w / ratio
    return f"{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}"


def map_views(r):
    """Boutons de vue des cartes du monde : Monde, Europe, puis les zooms régionaux."""
    b = [("world", r.t(("Monde", "World"))), ("europe", "Europe")] + [(k, r.t(n)) for k, n, _ in MAP_ZOOMS]
    return '<span class="wmap-v">' + "".join(f'<button type="button" class="pill" data-view="{k}" aria-pressed="{"true" if k == "world" else "false"}">{e(n)}</button>' for k, n in b) + "</span>"


def map_svg():
    from mapgen import point
    M = json.loads((HERE / "worldmap.json").read_text(encoding="utf-8"))
    keys = set(MAP_NAMES.values()) | set(MAP_MICRO)
    missing = [k for k in C.ORDER if k in C.COUNTRIES or k == "france"]
    missing = [k for k in missing if not (C.COUNTRIES.get(k, {}).get("region") or ("", ""))[1].startswith(("International", "Institutions", "Regional", "UN organs", "EU institutions"))]
    missing = [k for k in missing if k not in keys]
    if missing:
        raise SystemExit(f"Carte : pays sans forme : {missing}")
    paths = []
    for c in M["countries"]:
        k = MAP_NAMES.get(c["n"])
        if k:
            paths.append(f'<path class="on" data-k="{k}" d="{c["d"]}"/>')
        else:
            paths.append(f'<path d="{c["d"]}"/>')
    dots = "".join(f'<circle class="on" data-k="{k}" cx="{point(*ll)[0]:.1f}" cy="{point(*ll)[1]:.1f}" r="2.2"/>' for k, ll in MAP_MICRO.items())
    x0, y1 = point(-25, 34); x1, _ = point(46, 34); _, y0 = point(10, 71.5)
    x0 = point(-25, 71.5)[0]
    eu = f"{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}"
    zooms = "".join(f' data-{k}="{_zoom_box(point, bb, M["w"] / M["h"])}"' for k, _, bb in MAP_ZOOMS)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {M["w"]:.0f} {M["h"]}" data-world="0 0 {M["w"]:.0f} {M["h"]}" data-europe="{eu}"{zooms}>'
           f'<g class="land">{"".join(paths)}</g><g class="micro">{dots}</g></svg>')
    (ROOT / "map.svg").write_text(svg + "\n", encoding="utf-8")
    print("écrit map.svg", round(len(svg) / 1024), "Ko")



# ---------------------------------------------------------------------------
# Carte de situation en haut des fiches pays (même fond que la carte du monde).
# ---------------------------------------------------------------------------
_LOC = {}


def _loc_world():
    if not _LOC:
        M = json.loads((HERE / "worldmap.json").read_text(encoding="utf-8"))
        rows = []
        for c in M["countries"]:
            subs = []
            for sp in re.findall(r"M[^M]*", c["d"]):
                n = list(map(float, re.findall(r"-?\d+(?:\.\d+)?", sp)))
                xs, ys = n[0::2], n[1::2]
                if xs:
                    subs.append((min(xs), min(ys), max(xs), max(ys)))
            rows.append((c, subs))
        _LOC["rows"] = rows
        _LOC["by"] = {MAP_NAMES[c["n"]]: (c, subs) for c, subs in rows if c["n"] in MAP_NAMES}
    return _LOC


def loc_map(r, slug, name):
    """SVG en ligne : le pays en couleur, ses voisins en gris. None si le pays n'a pas de forme (organisations)."""
    W = _loc_world()
    if slug in W["by"]:
        c, subs = W["by"][slug]
        # le plus grand morceau (évite que l'outre-mer ou une île lointaine élargisse le cadrage)
        x0, y0, x1, y1 = max(subs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
        dot = None
    elif slug in MAP_MICRO:
        from mapgen import point
        cx, cy = point(*MAP_MICRO[slug])
        x0, y0, x1, y1 = cx, cy, cx, cy
        c, dot = None, (cx, cy)
    else:
        return None
    dim = max(x1 - x0, (y1 - y0) * 1.25)
    span = max(dim * 1.7, dim + 46)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = span, span / 1.25
    vx, vy = cx - w / 2, cy - h / 2
    keep = []
    for cc, ss in W["rows"]:
        if cc is c:
            continue
        if any(b[2] >= vx and b[0] <= vx + w and b[3] >= vy and b[1] <= vy + h for b in ss):
            keep.append(f'<path d="{cc["d"]}"/>')
    sw = w / 400
    me = (f'<path class="me" d="{c["d"]}"/>' if c else
          f'<circle class="me" cx="{dot[0]:.1f}" cy="{dot[1]:.1f}" r="{w / 60:.2f}"/><circle class="ring" cx="{dot[0]:.1f}" cy="{dot[1]:.1f}" r="{w / 22:.2f}"/>')
    label = r.t(("Carte : situation de {n}", "Map: where {n} is")).format(n=name)
    return (f'<figure class="loc"><svg viewBox="{vx:.1f} {vy:.1f} {w:.1f} {h:.1f}" role="img" aria-label="{e(label)}" style="--sw:{sw:.3f}">'
            f'<g class="nb">{"".join(keep)}</g>{me}</svg></figure>')

MAP_JS = ("(function(){var b=document.querySelector('.wmap'),box=b.querySelector('.wmap-c'),tip=b.querySelector('.wmap-tip'),D=JSON.parse(document.getElementById('mapdata').textContent);"
          "fetch(box.dataset.src).then(function(r){return r.text()}).then(function(t){box.innerHTML=t;var s=box.querySelector('svg');s.setAttribute('role','img');s.setAttribute('aria-label',b.dataset.label);"
          "[].forEach.call(s.querySelectorAll('[data-k]'),function(p){if(!D[p.dataset.k]){p.removeAttribute('class');return}});"
          "function hide(){tip.hidden=true;[].forEach.call(s.querySelectorAll('.hv'),function(x){x.classList.remove('hv')})}"
          "function show(ev,k){hide();var d=D[k];if(!d)return;[].forEach.call(s.querySelectorAll('[data-k=\"'+k+'\"]'),function(x){x.classList.add('hv')});"
          "tip.innerHTML='<b></b><span></span>';tip.firstChild.textContent=d[0];tip.lastChild.textContent=b.dataset.read;tip.hidden=false;var R=b.getBoundingClientRect();"
          "tip.style.left=Math.min(ev.clientX-R.left+14,R.width-tip.offsetWidth-6)+'px';tip.style.top=(ev.clientY-R.top+14)+'px'}"
          "s.addEventListener('mousemove',function(ev){var k=ev.target.dataset&&ev.target.dataset.k;if(k)show(ev,k);else hide()});s.addEventListener('mouseleave',hide);"
          "s.addEventListener('click',function(ev){var k=ev.target.dataset&&ev.target.dataset.k;if(k&&D[k])location.href=D[k][1]});"
          "[].forEach.call(b.querySelectorAll('[data-view]'),function(v){v.addEventListener('click',function(){s.setAttribute('viewBox',s.dataset[v.dataset.view]);"
          "b.classList.toggle('eu',v.dataset.view!=='world');b.classList.toggle('zm',v.dataset.view!=='world'&&v.dataset.view!=='europe');var w=+s.dataset[v.dataset.view].split(' ')[2];[].forEach.call(s.querySelectorAll('.micro circle'),function(c){c.setAttribute('r',(2.2*Math.sqrt(w/1000)).toFixed(2))});[].forEach.call(b.querySelectorAll('[data-view]'),function(o){o.setAttribute('aria-pressed',o===v?'true':'false')})})})})})()")


def map_block(r):
    keys = set(MAP_NAMES.values()) | set(MAP_MICRO)
    def nm(k):
        return r.t(C.CMP[k]["name"]) if k in C.CMP else r.t(C.COUNTRIES[k]["name"])
    data = json.dumps({k: [nm(k), r.url(k)] for k in sorted(keys)}, ensure_ascii=False).replace("</", "<\\/")
    return f"""<div class="wmap" data-label="{e(r.t(('Carte du monde des pays couverts par Archè', 'World map of the countries covered by Archè')))}" data-read="{e(r.t(('Lire la fiche', 'Read the profile')))}">
    <div class="wmap-bar"><span class="wmap-lg"><i></i>{r.t(('Pays couverts : cliquez pour ouvrir la fiche', 'Countries covered: click to open the profile'))}</span>
      {map_views(r)}</div>
    <div class="wmap-c" data-src="/map.svg?v={V}"></div>
    <div class="wmap-tip" hidden></div>
    <p class="src">{r.t(("Fond de carte : Natural Earth (domaine public), frontières internationalement reconnues par l'ONU. Le Sahara occidental, territoire au statut non réglé, est représenté à part. Les micro-États sont figurés par un point.", "Base map: Natural Earth (public domain), borders as recognised by the UN. Western Sahara, a territory whose status is unresolved, is shown separately. Microstates are shown as dots."))}</p>
    <p class="wmap-more"><a href="{r.url('maps')}">{r.t(('Vu sur les cartes : régimes, élections, démocratie, peine de mort, vote des femmes et plus…', 'Seen on the map: systems, elections, democracy, death penalty, women’s vote and more…'))}</a></p>
    <script type="application/json" id="mapdata">{data}</script>
  </div>"""


# ---------------------------------------------------------------------------
# Vu sur les cartes (/fr/cartes/, /maps/) : plusieurs cartes thématiques, données dans c_cartes.py
# ---------------------------------------------------------------------------
import re  # noqa: E402
import c_cartes as K  # noqa: E402
C.SLUGS.setdefault("maps", ("cartes", "maps"))

MAPS_JS = ("(function(){var bs=[].slice.call(document.querySelectorAll('.tm'));if(!bs.length)return;fetch(bs[0].dataset.src).then(function(r){return r.text()}).then(function(t){"
           "bs.forEach(function(b){var box=b.querySelector('.wmap-c'),tip=b.querySelector('.wmap-tip'),D=JSON.parse(b.querySelector('script').textContent),col=JSON.parse(b.dataset.col);"
           "box.innerHTML=t;var s=box.querySelector('svg');s.setAttribute('role','img');s.setAttribute('aria-label',b.dataset.label);"
           "[].forEach.call(s.querySelectorAll('[data-k]'),function(p){var d=D[p.dataset.k];if(!d){p.removeAttribute('class');p.removeAttribute('data-k');return}p.style.setProperty('fill',col[d[2]],'important')});"
           "function hide(){tip.hidden=true;[].forEach.call(s.querySelectorAll('.hv'),function(x){x.classList.remove('hv')})}"
           "function show(ev,k){hide();var d=D[k];if(!d)return;[].forEach.call(s.querySelectorAll('[data-k=\"'+k+'\"]'),function(x){x.classList.add('hv')});"
           "tip.innerHTML='<b></b><span></span><em></em>';tip.children[0].textContent=d[0];tip.children[1].textContent=d[3];tip.children[2].textContent=d[4]||'';tip.hidden=false;var R=b.getBoundingClientRect();"
           "tip.style.left=Math.max(6,Math.min(ev.clientX-R.left+14,R.width-tip.offsetWidth-6))+'px';tip.style.top=(ev.clientY-R.top+14)+'px'}"
           "s.addEventListener('mousemove',function(ev){var k=ev.target.dataset&&ev.target.dataset.k;if(k)show(ev,k);else hide()});s.addEventListener('mouseleave',hide);"
           "s.addEventListener('click',function(ev){var k=ev.target.dataset&&ev.target.dataset.k;if(k&&D[k])location.href=D[k][1]});"
           "[].forEach.call(b.querySelectorAll('[data-view]'),function(v){v.addEventListener('click',function(){s.setAttribute('viewBox',s.dataset[v.dataset.view]);"
           "b.classList.toggle('eu',v.dataset.view!=='world');b.classList.toggle('zm',v.dataset.view!=='world'&&v.dataset.view!=='europe');var w=+s.dataset[v.dataset.view].split(' ')[2];[].forEach.call(s.querySelectorAll('.micro circle'),function(c){c.setAttribute('r',(2.2*Math.sqrt(w/1000)).toFixed(2))});[].forEach.call(b.querySelectorAll('[data-view]'),function(o){o.setAttribute('aria-pressed',o===v?'true':'false')})})})})})})()")


def _map_keys():
    return sorted(set(MAP_NAMES.values()) | set(MAP_MICRO))


def _orient_en(txt):
    for a, b in sorted(K.ORIENT_EN.items(), key=lambda x: -len(x[0])):
        txt = txt.replace(a, b)
    return txt


def _regime_label(r, k):
    if k == "france":
        return r.t(("République semi-présidentielle", "Semi-presidential republic"))
    return r.t(C.COUNTRIES[k]["facts"][0][1])


_LEAD_RE = re.compile(r"^(Chefs? |Cheffe|Président|Présidente|Premier|Première|Roi|Reine|Empereur|Sultan|Guide|Chancelier|Taoiseach|Pape|Prince|Gouvernement|Présidence)")
_LEAD_NO = re.compile(r"Chambre|Parlement|Assemblée|Vice|Sénat|Conseil des|2027|2026|Congrès")


def _leaders(r, k):
    if k == "france":
        return r.t(("Président : Emmanuel Macron · Premier ministre : Sébastien Lecornu", "President: Emmanuel Macron · Prime Minister: Sébastien Lecornu"))
    out = []
    for a, b, *_ in C.COUNTRIES[k]["facts"][1:]:
        fa = a[0] if isinstance(a, tuple) else a
        if _LEAD_RE.search(fa) and not _LEAD_NO.search(fa):
            v = r.t(b)
            if v.startswith(("Le ", "La ", "The ")):
                v = v[0].lower() + v[1:]
            out.append(f"{r.t(a)}{' : ' if r.lang == 'fr' else ': '}{v}")
        if len(out) == 2:
            break
    return " · ".join(out)


def maps_data(r):
    keys = _map_keys()
    def nm(k):
        return r.t(C.COUNTRIES[k]["name"]) if k in C.COUNTRIES else "France"
    maps = []
    # 1. régime
    cat = {k: c for c, ks in K.REGIME.items() for k in ks}
    maps.append(("regime", ("Comment le pouvoir est organisé", "How power is organised"),
                 ("La forme du régime telle que la décrit chaque fiche : qui détient le pouvoir exécutif, et devant qui il est responsable. Survolez un pays pour lire la description exacte.",
                  "The form of government as described in each profile: who holds executive power, and to whom it answers. Hover over a country to read the exact description."),
                 K.REGIME_CATS, {k: (cat[k], _leaders(r, k), _regime_label(r, k)) for k in keys if k in cat},
                 ("Source : la section « Régime » de chaque fiche, elle-même sourcée (constitutions, sites officiels). Classement en sept familles par Archè.",
                  "Source: the “System” section of each profile, itself sourced (constitutions, official websites). Grouped into seven families by Archè.")))
    # 2. orientation
    od = {}
    for k in keys:
        if k in K.ORIENT:
            c, txt = K.ORIENT[k]
            od[k] = (c, txt if r.lang == "fr" else _orient_en(txt))
    maps.append(("orientation", ("Qui gouverne : gauche, centre ou droite ?", "Who governs: left, centre or right?"),
                 ("La famille politique du parti qui dirige l'exécutif : le gouvernement dans les régimes parlementaires, le président dans les régimes présidentiels. Les indépendants, les exécutifs collégiaux et les partis dominants sans position claire sont regroupés à part.",
                  "The political family of the party that leads the executive: the government in parliamentary systems, the president in presidential ones. Independents, collegial executives and dominant parties without a clear position are grouped separately."),
                 K.ORIENT_CATS, od,
                 ("Classement indicatif : il reprend la position principale que l'encyclopédie Wikipédia attribue au parti du dirigeant, et ne juge pas sa politique. Couleurs selon l'usage européen (rouge à gauche, bleu à droite).",
                  "Indicative grouping: it uses the main position that Wikipedia gives the leader's party, and does not judge its policies. Colours follow European usage (red on the left, blue on the right).")))
    # 3. alertes
    ad = {}
    for k in keys:
        al = C.ALERTS.get(k)
        if al:
            head_ = re.sub(r"<[^>]+>", "", r.t(al["t"])).split(".")[0]
            c = "war" if re.search(r"guerre|en conflit|\bwar\b|in conflict", head_, re.I) else "crisis"
            ad[k] = (c, head_)
        else:
            ad[k] = ("none", r.t(("Pas d'avertissement dans la fiche", "No warning in the profile")))
    maps.append(("alertes", ("Pays en tension", "Countries under strain"),
                 ("Les pays dont la fiche porte un avertissement : guerre, conflit armé, crise politique ou transition. Il ne s'agit pas d'un conseil aux voyageurs : pour voyager, consultez les conseils du ministère des Affaires étrangères.",
                  "Countries whose profile carries a warning: war, armed conflict, political crisis or transition. This is not travel advice: before travelling, check your foreign ministry's advice."),
                 K.ALERT_CATS, ad,
                 ("Source : les avertissements affichés en tête des fiches Archè, vérifiés à la date indiquée sur chaque fiche.",
                  "Source: the warnings shown at the top of Archè profiles, checked on the date given in each profile.")))
    # 4. femmes
    wd = {}
    for k in keys:
        for c, dct in K.WOMEN.items():
            if k in dct:
                wd[k] = (c, dct[k].replace("(intérim)", "(interim)") if r.lang == "en" else dct[k])
        wd.setdefault(k, ("men", ""))
    maps.append(("femmes", ("Les femmes au pouvoir", "Women in power"),
                 ("Les pays où une femme est cheffe de l'État, dirige le gouvernement, ou les deux.",
                  "Countries where a woman is head of state, leads the government, or both."),
                 K.WOMEN_CATS, wd,
                 ("Source : les dirigeants indiqués dans chaque fiche. Dans les régimes présidentiels, le président dirige à la fois l'État et le gouvernement.",
                  "Source: the leaders listed in each profile. In presidential systems, the president leads both state and government.")))
    # 5. alliances
    ald = {}
    for k in keys:
        n, eu_, b = k in K.NATO32, k in K.EU27, k in K.BRICS
        c = "natoeu" if n and eu_ else "nato" if n else "eu" if eu_ else "brics" if b else "other"
        lab = {"natoeu": ("OTAN et UE", "NATO and EU"), "nato": ("OTAN", "NATO"), "eu": ("Union européenne", "European Union"),
               "brics": ("BRICS", "BRICS"), "other": ("", "")}[c]
        ald[k] = (c, r.t(lab))
    maps.append(("alliances", ("Les grandes alliances", "The major alliances"),
                 ("Qui appartient à l'OTAN, à l'Union européenne et aux BRICS. Aucun pays n'est à la fois membre de l'OTAN et des BRICS.",
                  "Who belongs to NATO, the European Union and BRICS. No country is a member of both NATO and BRICS."),
                 K.ALLY_CATS, ald,
                 ("Sources : listes officielles des membres de l'OTAN (32), de l'UE (27) et des BRICS. L'Arabie saoudite, invitée aux BRICS en 2023, n'a pas confirmé son adhésion.",
                  "Sources: official member lists of NATO (32), the EU (27) and BRICS. Saudi Arabia, invited to BRICS in 2023, has not confirmed its membership.")))
    # 6. élections à venir
    ed = {}
    for k in keys:
        v = K.ELEC.get(k)
        if not v:
            continue
        if v[0] in ("unset", "none"):
            ed[k] = (v[0], r.t(v[1:3]))
        else:
            ed[k] = (K.elec_cat(v[0]), r.t(v[2]), r.t(v[:2]))
    maps.insert(1, ("elections", ("Les prochaines élections nationales", "The next national elections"),
                 ("Quand chaque pays élit-il à nouveau son parlement ou son président ? On retient le prochain scrutin national au suffrage direct ; les élections locales et européennes, les référendums et les présidents élus par le parlement ne sont pas comptés.",
                  "When does each country next elect its parliament or president? The map shows the next direct national vote; local and European elections, referendums and presidents chosen by parliament are not counted."),
                 K.ELEC_CATS, ed,
                 ("Source : les échéances indiquées dans chaque fiche Archè et le calendrier politique. Une élection anticipée peut avancer ces dates.",
                  "Source: the dates given in each Archè profile and the political calendar. A snap election can bring these dates forward.")))
    # 7. indice de démocratie
    dd = {}
    for k in keys:
        s = K.DEMO.get(k)
        c = K.demo_cat(s)
        dd[k] = (c, r.t(("Non classé par l'EIU", "Not ranked by the EIU")) if s is None else r.t(("Note : ", "Score: ")) + (f"{s:.2f}".replace(".", ",") if r.lang == "fr" else f"{s:.2f}") + " / 10")
    maps.append(("democratie", ("L'indice de démocratie", "The Democracy Index"),
                 ("L'indice publié chaque année par The Economist Intelligence Unit note 167 pays de 0 à 10 selon cinq critères : processus électoral et pluralisme, fonctionnement du gouvernement, participation politique, culture politique et libertés civiles. C'est un indice reconnu, mais il reste l'évaluation d'un organisme privé.",
                  "The index published each year by the Economist Intelligence Unit scores 167 countries from 0 to 10 on five criteria: electoral process and pluralism, functioning of government, political participation, political culture and civil liberties. It is widely cited, but it remains the assessment of a private organisation."),
                 K.DEMO_CATS, dd,
                 ("Source : The Economist Intelligence Unit, Democracy Index 2025 (publié en 2026), tel que repris par Wikipédia. Les micro-États (Andorre, Liechtenstein, Monaco, Saint-Marin, Vatican), Brunei et le Kosovo ne sont pas classés.",
                  "Source: The Economist Intelligence Unit, Democracy Index 2025 (published in 2026), as reported by Wikipedia. Microstates (Andorra, Liechtenstein, Monaco, San Marino, Vatican City), Brunei and Kosovo are not ranked.")))
    # 8. peine de mort
    pd_ = {}
    for k in keys:
        if k not in K.DEATH:
            continue
        c, ab, last = K.DEATH[k]
        bits = []
        if k in K.DEATH_NOTE:
            bits.append(r.t(K.DEATH_NOTE[k]))
        if ab and c == "A":
            bits.append(r.t((f"Abolie en {ab}", f"Abolished in {ab}")))
        elif ab:
            bits.append(r.t((f"Abolie pour les crimes ordinaires en {ab}", f"Abolished for ordinary crimes in {ab}")))
        if last and k != "russia":
            bits.append(r.t((f"Dernière exécution : {last}", f"Last execution: {last}")))
        elif not last:
            bits.append(r.t(("Aucune exécution depuis l'indépendance", "No execution since independence")))
        pd_[k] = (c, " · ".join(bits))
    maps.append(("peine-de-mort", ("La peine de mort", "The death penalty"),
                 ("Où la peine capitale est abolie, où elle reste inscrite dans la loi sans être appliquée, et où elle est encore prononcée et exécutée. Les « crimes exceptionnels » sont en général les crimes commis en temps de guerre.",
                  "Where capital punishment is abolished, where it stays in law without being carried out, and where it is still handed down and carried out. “Exceptional crimes” are usually crimes committed in wartime."),
                 K.DEATH_CATS, pd_,
                 ("Source : classement d'Amnesty International, tel que repris par l'article de Wikipédia « Capital punishment by country ». Un pays est « abolitionniste en pratique » quand il n'a exécuté personne depuis au moins dix ans.",
                  "Source: Amnesty International's classification, as reported by Wikipedia's “Capital punishment by country” article. A country is “abolitionist in practice” when it has carried out no execution for at least ten years.")))
    # 9. vote des femmes
    sd = {}
    for k in keys:
        v = K.SUFF.get(k)
        if not v:
            continue
        y = v[0]
        note = r.t(v[1:3]) if len(v) > 1 else ""
        sd[k] = (K.suff_cat(y), note, str(y) if y else r.t(("Pas de vote", "No vote")))
    maps.append(("vote-des-femmes", ("Le droit de vote des femmes", "Women's right to vote"),
                 ("L'année où les femmes ont pu voter pour la première fois à une élection nationale, même sous conditions (âge, instruction, fortune). Quand l'égalité avec les hommes est venue plus tard, le survol l'indique. Pour les pays nés après 1945, c'est souvent l'année de l'indépendance ou celle de l'État dont ils faisaient partie.",
                  "The year women could first vote in a national election, even with conditions (age, education, property). When equality with men came later, hovering shows it. For countries born after 1945, this is often the year of independence or that of the state they were part of."),
                 K.SUFF_CATS, sd,
                 ("Source : article de Wikipédia « Women's suffrage » (tableau par pays), complété par les articles nationaux.",
                  "Source: Wikipedia's “Women's suffrage” article (table by country), supplemented by national articles.")))
    # 10. modes de scrutin (chambre basse ou unique)
    scd = {}
    for k in keys:
        f = scrutin_fam(k)
        if not f:
            continue
        rows, _ = _scrutin_rows(r, k)
        low = next((m for nm_, rl, m in rows if rl in (r.t(SC.ROLE["Lower chamber of legislature"]), r.t(SC.ROLE["Unicameral legislature"]))), None)
        scd[k] = (f, " ; ".join(low) if low else "")
    maps.append(("scrutins", ("Les modes de scrutin", "Voting systems"),
                 ("Comment sont élus les députés de la chambre basse (ou de la chambre unique). Le survol précise le mode de scrutin ; chaque fiche pays détaille aussi l'élection du chef de l'État et de la chambre haute.",
                  "How members of the lower (or only) house are elected. Hovering gives the voting system; each country profile also covers the election of the head of state and of the upper house."),
                 [(c, SC.FAM[c][:2], SC.FAM[c][2]) for c in ("prop", "prime", "mixte", "deux", "un", "alt", "aucune")], scd,
                 ("Source : article de Wikipédia « List of electoral systems by country », consulté le 16 décembre 2026.",
                  "Source: Wikipedia's “List of electoral systems by country” article, retrieved on 16 December 2026.")))
    out = []
    for mid, title, intro, cats, data, srcs in maps:
        counts = {c: 0 for c, *_ in cats}
        for v in data.values():
            counts[v[0]] += 1
        D = {k: [nm(k), r.url(k), v[0], v[2] if len(v) > 2 else r.t(next(lab for cc, lab, _ in cats if cc == v[0])), v[1]] for k, v in data.items()}
        out.append((mid, title, intro, cats, counts, D, srcs))
    return out


# ---------------------------------------------------------------------------
# Section « Données et statistiques » des fiches pays (données : stats.json, voir stats_fetch.py)
# ---------------------------------------------------------------------------
STATS = json.loads((HERE / "stats.json").read_text(encoding="utf-8")) if (HERE / "stats.json").exists() else {}
_MAPS_CACHE = {}


def _maps_by_lang(r):
    if r.lang not in _MAPS_CACHE:
        _MAPS_CACHE[r.lang] = {m[0]: m for m in maps_data(r)}
    return _MAPS_CACHE[r.lang]


def _nf(r, v, dec=0):
    s = f"{v:,.{dec}f}"
    return s.replace(",", " ").replace(".", ",") if r.lang == "fr" else s


def _rank(r, n, tot):
    if r.lang == "fr":
        return f"{n}{'er' if n == 1 else 'e'} sur {tot}"
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf} of {tot}"


STAT_SRC = {
    "demo": (("The Economist Intelligence Unit, Democracy Index 2025", "The Economist Intelligence Unit, Democracy Index 2025"), "https://en.wikipedia.org/wiki/Democracy_Index"),
    "fh": (("Freedom House, Freedom in the World 2026", "Freedom House, Freedom in the World 2026"), "https://freedomhouse.org/countries/freedom-world/scores"),
    "rsf": (("Reporters sans frontières, classement 2026", "Reporters Without Borders, 2026 Index"), "https://rsf.org/fr/classement"),
    "cpi": (("Transparency International, IPC 2025", "Transparency International, CPI 2025"), "https://www.transparency.org/en/cpi/2025"),
    "fsi": (("Fund for Peace, Fragile States Index 2024", "Fund for Peace, Fragile States Index 2024"), "https://fragilestatesindex.org/global-data/"),
    "gpi": (("Institute for Economics and Peace, Global Peace Index 2026", "Institute for Economics and Peace, Global Peace Index 2026"), "https://www.visionofhumanity.org/maps/"),
    "hdi": (("PNUD, Rapport sur le développement humain 2026", "UNDP, Human Development Report 2026"), "https://hdr.undp.org/data-center/human-development-index"),
    "wpar": (("Banque mondiale, d'après l'Union interparlementaire", "World Bank, from the Inter-Parliamentary Union"), "https://data.worldbank.org/indicator/SG.GEN.PARL.ZS"),
    "flab": (("Banque mondiale, d'après l'OIT", "World Bank, from the ILO"), "https://data.worldbank.org/indicator/SL.TLF.CACT.FE.ZS"),
    "pop": (("Banque mondiale", "World Bank"), "https://data.worldbank.org/indicator/SP.POP.TOTL"),
    "gdp": (("Banque mondiale", "World Bank"), "https://data.worldbank.org/indicator/NY.GDP.PCAP.CD"),
    "life": (("Banque mondiale", "World Bank"), "https://data.worldbank.org/indicator/SP.DYN.LE00.IN"),
    "net": (("Banque mondiale, d'après l'UIT", "World Bank, from the ITU"), "https://data.worldbank.org/indicator/IT.NET.USER.ZS"),
    "urb": (("Banque mondiale", "World Bank"), "https://data.worldbank.org/indicator/SP.URB.TOTL.IN.ZS"),
}


def _stat_cards(r, slug):
    """Renvoie {groupe: [cartes]} ; chaque carte : (titre, valeur, unité, part de la barre ou None, explication, clé source, ancre de carte)."""
    S = STATS.get(slug, {})
    g = {"lib": [], "stab": [], "fem": [], "soc": []}
    dec = lambda v, d=1: _nf(r, v, d)
    # Démocratie et libertés
    dv = K.DEMO.get(slug)
    if dv is not None:
        cat = next(lab for c, lab, _ in K.DEMO_CATS if c == K.demo_cat(dv))
        g["lib"].append((("Indice de démocratie", "Democracy Index"), dec(dv, 2), "/ 10", dv / 10, r.t(cat), "demo", "democratie"))
    if "fh" in S:
        st = {"free": ("Pays « libre »", "Rated \"free\""), "partly": ("Pays « partiellement libre »", "Rated \"partly free\""), "not": ("Pays « non libre »", "Rated \"not free\"")}.get(S["fh"].get("status"))
        g["lib"].append((("Droits politiques et libertés civiles", "Political rights and civil liberties"), dec(S["fh"]["v"], 0), "/ 100", S["fh"]["v"] / 100,
                         r.t(st) if st else "", "fh", None))
    if "rsf" in S:
        g["lib"].append((("Liberté de la presse", "Press freedom"), dec(S["rsf"]["v"]), "/ 100", S["rsf"]["v"] / 100,
                         _rank(r, S["rsf"]["rank"], 180), "rsf", None))
    if "cpi" in S:
        g["lib"].append((("Perception de la corruption", "Perceived corruption"), dec(S["cpi"]["v"], 0), "/ 100", S["cpi"]["v"] / 100,
                         r.t(("100 = perçu comme très intègre · ", "100 = seen as very clean · ")) + _rank(r, S["cpi"]["rank"], S["cpi"]["n"]), "cpi", None))
    # Stabilité et paix
    if "fsi" in S:
        v = S["fsi"]["v"]
        g["stab"].append((("Indice de fragilité des États", "Fragile States Index"), dec(v), "/ 120", max(0, 120 - v) / 120,
                          r.t(("Plus la note est basse, plus l'État est stable · ", "The lower the score, the more stable the state · ")) +
                          r.t((f"{_rank(r, S['fsi']['rank'], S['fsi']['n'])} des plus fragiles", f"{_rank(r, S['fsi']['rank'], S['fsi']['n'])} most fragile")), "fsi", "alertes"))
    if "gpi" in S:
        v = S["gpi"]["v"]
        g["stab"].append((("Indice mondial de la paix", "Global Peace Index"), dec(v, 2), r.t(("de 1 à 5", "from 1 to 5")), max(0, 5 - v) / 4,
                          r.t(("1 = très paisible · ", "1 = very peaceful · ")) + r.t((f"{_rank(r, S['gpi']['rank'], S['gpi']['n'])} des plus paisibles", f"{_rank(r, S['gpi']['rank'], S['gpi']['n'])} most peaceful")),
                          "gpi", "alertes"))
    # Les femmes et le pouvoir
    if "wpar" in S:
        g["fem"].append((("Femmes au Parlement", "Women in parliament"), dec(S["wpar"]["v"]), "%", S["wpar"]["v"] / 100,
                         r.t((f"Chambre basse ou unique, {S['wpar']['y']}", f"Lower or single chamber, {S['wpar']['y']}")), "wpar", "femmes"))
    M = _maps_by_lang(r)
    w = M["femmes"][5].get(slug)
    if w:
        g["fem"].append((("Femme à la tête de l'État ou du gouvernement", "A woman leading the state or government"),
                         r.t(("Oui", "Yes")) if w[2] != "men" else r.t(("Non", "No")), "", None, f"{w[3]} : {w[4]}" if w[2] != "men" else w[3], None, "femmes"))
    v = M["vote-des-femmes"][5].get(slug)
    if v:
        g["fem"].append((("Droit de vote des femmes", "Women's right to vote"), v[3], "", None, v[4] or r.t(("Première élection nationale ouverte aux femmes", "First national election open to women")), None, "vote-des-femmes"))
    if "flab" in S:
        g["fem"].append((("Femmes actives", "Women in the labour force"), dec(S["flab"]["v"]), "%", S["flab"]["v"] / 100,
                         r.t((f"Part des femmes de 15 ans et plus qui travaillent ou cherchent un emploi, estimation {S['flab']['y']}", f"Share of women aged 15+ working or looking for work, {S['flab']['y']} estimate")), "flab", None))
    # Population et développement
    if "pop" in S:
        p = S["pop"]["v"]
        val, unit = (dec(p / 1e6, 1 if p < 1e8 else 0), r.t(("millions", "million"))) if p >= 1e6 else (_nf(r, p), r.t(("habitants", "people")))
        g["soc"].append((("Population", "Population"), val, unit, None, str(S["pop"]["y"]), "pop", None))
    if "gdp" in S:
        g["soc"].append((("PIB par habitant", "GDP per person"), _nf(r, S["gdp"]["v"]), r.t(("dollars", "US dollars")), None,
                         r.t((f"Dollars courants, {S['gdp']['y']}", f"Current dollars, {S['gdp']['y']}")), "gdp", None))
    if "hdi" in S:
        g["soc"].append((("Indice de développement humain", "Human Development Index"), _nf(r, S["hdi"]["v"], 3), r.t(("de 0 à 1", "from 0 to 1")), S["hdi"]["v"],
                         r.t(("Santé, éducation et revenu · ", "Health, education and income · ")) + _rank(r, S["hdi"]["rank"], S["hdi"]["n"]), "hdi", None))
    if "life" in S:
        g["soc"].append((("Espérance de vie à la naissance", "Life expectancy at birth"), dec(S["life"]["v"]), r.t(("ans", "years")), None, str(S["life"]["y"]), "life", None))
    if "urb" in S:
        g["soc"].append((("Population urbaine", "Urban population"), dec(S["urb"]["v"]), "%", S["urb"]["v"] / 100, str(S["urb"]["y"]), "urb", None))
    if "net" in S:
        g["soc"].append((("Utilisateurs d'Internet", "Internet users"), dec(S["net"]["v"]), "%", S["net"]["v"] / 100,
                         r.t((f"Part de la population, {S['net']['y']}", f"Share of the population, {S['net']['y']}")), "net", None))
    return g


# ---------------------------------------------------------------------------
# Frise des dirigeants depuis 1945 (chef de l'État, chef du gouvernement), d'après Wikidata (frise_fetch.py).
FRISE = json.loads((HERE / "frise.json").read_text(encoding="utf-8")) if (HERE / "frise.json").exists() else {}
FZ_TODAY = "2026-12-16"
# Suisse : P1906 désigne les membres du Conseil fédéral (7 à la fois), pas un chef de l'État ; Saint-Marin : deux capitaines-régents tous les six mois.
FZ_SKIP = {("switzerland", "hs"), ("san-marino", "hs"), ("libya", "hg")}  # Libye : gouvernements rivaux depuis 2022
# Fonctions exercées à plusieurs en même temps (présidence collégiale, coprinces) : plusieurs pistes ; ailleurs une seule.
FZ_CO = {"bosnia", "andorra"}
FZ_PAL = ["#6d8fb3", "#b5835a", "#7a9e7e", "#a07aa8", "#c2a14d", "#5f9ea0", "#b86b77", "#8a8f5a", "#7f7fb8", "#a8876a"]


def _fz_y(d):
    y, m, dd = (int(x) for x in d[:10].split("-"))
    return y + (m - 1) / 12 + (dd - 1) / 365


def _fz_lum(c):
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(x * 2 for x in c)
    try:
        r_, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return 0.5
    return (0.299 * r_ + 0.587 * g + 0.114 * b) / 255


def _fz_rows(k):
    c = FRISE.get("countries", {}).get(k)
    if not c:
        return None
    lanes = []
    for ln in ("hs", "hg"):
        rows = [x for x in c.get(ln, []) if x["s"] <= FZ_TODAY]
        if (k, ln) in FZ_SKIP or len(rows) > 150:
            continue
        if rows:
            lanes.append((ln, rows))
    if not lanes or sum(len(r_) for _, r_ in lanes) < 3:
        return None
    if len(lanes) == 2:
        a, b = ({x["p"] for x in r_} for _, r_ in lanes)
        if len(a & b) >= 0.7 * len(b):
            lanes = [("both", lanes[0][1])]
    return c, lanes


_FZ_PART = {"de", "du", "des", "la", "le", "les", "von", "van", "der", "den", "d'", "bin", "ben", "ibn", "al", "el", "y", "e", "da", "do", "dos", "das", "di", "del", "of", "af", "zu", "et"}
_FZ_ROMAN = _re.compile(r"^[IVXL]+$") if "_re" in globals() else None


def _fz_initials(name):
    import re as _r
    nm = name.split(",")[0].strip()
    words = [w for w in _r.split(r"[\s‑-]+", nm) if w]
    rom = next((i for i, w in enumerate(words) if _r.fullmatch(r"[IVXL]+", w)), None)
    if rom is not None:
        base = [w for w in words[:rom] if w.lower() not in _FZ_PART]
        return "".join(w[0].upper() for w in base) + " " + words[rom]
    sig = [w for w in words if w.lower().strip("'’") not in _FZ_PART and not w.lower().startswith(("d'", "d’")) or len(words) == 1]
    sig = [w.split("'")[-1].split("’")[-1] or w for w in sig] or words
    ini = "".join(w[0].upper() for w in sig if w[0].isalpha())
    return ini[:4] or nm[:2]


def _fz_since(k):
    got = _fz_rows(k)
    return int(max(1945.0, min(_fz_y(x["s"]) for _, rows in got[1] for x in rows))) if got else 1945


def frise_section(r, k):
    got = _fz_rows(k)
    if not got:
        return ""
    c, lanes = got
    P, PA, OF = FRISE["people"], FRISE["parties"], FRISE["offices"]
    t0 = max(1945.0, min(_fz_y(x["s"]) for _, rows in lanes for x in rows))
    t0 = float(int(t0))
    t1 = _fz_y(FZ_TODAY)
    span = t1 - t0
    used, pal = {}, {}

    def color(pq):
        if not pq:
            return "#cfc9bc"
        if PA.get(pq, {}).get("c"):
            return PA[pq]["c"]
        if pq not in pal:
            pal[pq] = FZ_PAL[len(pal) % len(FZ_PAL)]
        return pal[pq]

    def yr(d):
        return d[:4] if d else ""

    def pname(q):
        return P.get(q, {}).get(r.lang) or P.get(q, {}).get("en") or "?"

    def paname(q):
        return (PA.get(q, {}).get(r.lang) or PA.get(q, {}).get("en")) if q else r.t(("Sans parti ou non renseigné", "No party or not recorded"))

    lane_lab = {"hs": c["off"].get("P1906"), "hg": c["off"].get("P1313")}
    default = {"hs": ("Chef de l'État", "Head of state"), "hg": ("Chef du gouvernement", "Head of government"), "both": ("Chef de l'État et du gouvernement", "Head of state and government")}
    html_l, lists, all_segs, shown = [], [], [], []
    same_off = lane_lab["hs"] and lane_lab["hs"] == lane_lab["hg"]
    for ln, rows in lanes:
        oq = lane_lab.get("hs" if ln == "both" else ln)
        olab = (OF.get(oq, {}).get(r.lang) or OF.get(oq, {}).get("en") or "") if oq and (ln == "both" or not same_off) else ""
        if olab.lower().startswith(("liste", "list ", "premiers ministres", "prime ministers")):
            olab = ""
        lab = (olab[:1].upper() + olab[1:]) if olab else r.t(default[ln])
        tracks = []
        segs = []
        hs_rows = lanes[0][1] if ln == "hg" and lanes[0][0] == "hs" else []
        for x in rows:
            if not pname(x["p"]).strip() or pname(x["p"]) == "?":
                continue
            if any(y["p"] == x["p"] and y["s"] < (x["e"] or FZ_TODAY) and (y["e"] or FZ_TODAY) > x["s"] for y in hs_rows):
                continue  # un président inscrit par erreur comme chef du gouvernement
            if x["pa"] and not (PA.get(x["pa"], {}).get("fr") or PA.get(x["pa"], {}).get("en")):
                x = dict(x, pa=None)
            s_ = max(_fz_y(x["s"]), t0)
            e_ = min(_fz_y(x["e"]) if x["e"] else t1, t1)
            if e_ <= t0 or e_ - s_ <= 0 or (_fz_y(x["s"]) < t0 and e_ - t0 < 1):
                continue  # fin d'un mandat commencé avant la frise : simple trait au bord
            ti = next((i for i, last in enumerate(tracks) if s_ >= last - 0.08), None)
            if ti is None:
                if len(tracks) >= (3 if k in FZ_CO else 1):
                    continue
                tracks.append(0)
                ti = len(tracks) - 1
            tracks[ti] = e_
            segs.append((x, s_, e_, ti))
            shown.append(x)
        all_segs.append((ln, lab, rows, segs, len(tracks)))
    # initiales : uniques dans la frise
    ini = {}
    for x in sorted(shown, key=lambda y: y["s"]):
        q = x["p"]
        if q in ini:
            continue
        base = _fz_initials(pname(q))
        cand, n = base, 1
        last = [w for w in pname(q).split() if w.lower() not in _FZ_PART]
        while cand in ini.values():
            n += 1
            ext = last[-1][1:n] if last and len(last[-1]) >= n else ""
            cand = base + ext if ext and base + ext not in ini.values() else f"{base}{n}"
        ini[q] = cand
    nums, cnt = {}, 0

    def fzk(ln, q):
        return f"fzk-{ln}-{q}"

    for ln, lab, rows, segs, ntr in all_segs:
        if not segs:
            continue
        sh, lastnum, alt_prev = [], -9.0, 0
        for x, s_, e_, ti in segs:
            col = color(x["pa"])
            used[x["pa"]] = col
            fg = "#111" if _fz_lum(col) > 0.6 else "#fff"
            nm = pname(x["p"])
            tip = f'{nm} · {paname(x["pa"])} · {yr(x["s"])}–{yr(x["e"]) or r.t(("auj.", "now"))}'
            left = (s_ - t0) / span * 100
            w = min(max((e_ - s_) / span * 100, .25), 100 - left)
            txt = ini[x["p"]]
            if w / 100 * 760 < len(txt) * 7.5 + 6:
                # trop étroit pour les initiales : petit numéro sous le bloc, repris après le nom
                cnt += 1
                nums.setdefault((ln, x["p"]), []).append(cnt)
                mid = left + w / 2
                alt = 1 if mid - lastnum < 1.6 and not alt_prev else 0
                alt_prev, lastnum = alt, mid
                sh.append(f'<li class="fz-seg" style="left:{left:.3f}%;width:{w:.3f}%;top:{ti * 34}px;background:{col}" title="{e(tip)}"><a href="#{fzk(ln, x["p"])}" aria-label="{e(tip)}"></a></li>')
                sh.append(f'<li class="fz-num" style="left:{mid:.3f}%;top:{ntr * 34 + alt * 12}px"><a href="#{fzk(ln, x["p"])}" tabindex="-1" aria-hidden="true">{cnt}</a></li>')
                continue
            alt_prev = 0
            sh.append(f'<li class="fz-seg" style="left:{left:.3f}%;width:{w:.3f}%;top:{ti * 34}px;background:{col};color:{fg}" title="{e(tip)}"><a href="#{fzk(ln, x["p"])}" aria-label="{e(tip)}"><span>{e(txt)}</span></a></li>')
        has_num = any('class="fz-num"' in x for x in sh)
        segs = sh
        tracks = [0] * ntr
        h = 34 * len(tracks) + (26 if has_num else 0)
        html_l.append(f'<div class="fz-lane"><p class="fz-lab">{e(lab)}</p><ul class="clean fz-bar" style="height:{h}px">{"".join(segs)}</ul></div>')
        li = "".join(f'<li><b>{e(pname(x["p"]))}</b> <span>{yr(x["s"])}–{yr(x["e"]) or r.t(("aujourd’hui", "today"))} · {e(paname(x["pa"]))}</span></li>' for x in rows if (x["e"] or FZ_TODAY) >= f"{int(t0)}")
        lists.append(f'<div><h4>{e(lab)}</h4><ol class="fz-list">{li}</ol></div>')
    if not html_l:
        return ""
    step = 10 if span > 30 else 5
    first = int(t0) + (-int(t0)) % step
    ticks = "".join(f'<span style="left:{(y - t0) / span * 100:.2f}%">{y}</span>' for y in range(first, int(t1) + 1, step))
    grid = "".join(f'<i class="fz-tk" style="left:{(y - t0) / span * 100:.2f}%"></i>' for y in range(first, int(t1) + 1, step))
    leg = "".join(f'<li><i style="background:{col}"></i>{e(paname(q))}</li>' for q, col in sorted(used.items(), key=lambda kv: (kv[0] is None, norm(paname(kv[0]) or ""))))
    key = ""
    for ln, lab, rows, segs, ntr in all_segs:
        seen = list(dict.fromkeys(x["p"] for x, *_ in sorted(segs, key=lambda t: (t[1], t[0]["s"]))))
        if seen:
            key += f'<div class="fz-kg"><h4>{e(lab)}</h4><ul class="clean fz-key">' + "".join(f'<li id="{fzk(ln, q)}"><b>{e(ini[q])}</b> : {e(pname(q))}{"".join(f" <sup class=fz-n>{n}</sup>" for n in nums.get((ln, q), []))}</li>' for q in seen) + "</ul></div>"
    since = int(t0)
    intro = r.t((f"Qui a dirigé le pays depuis {since}{'' if since == 1945 else ' (création de la fonction ou premières données disponibles)'} : chaque barre est un mandat, marquée des initiales du dirigeant et colorée selon son parti. Les noms complets sont sous la frise : cliquez sur un bloc pour y aller.",
                 f"Who has led the country since {since}{'' if since == 1945 else ' (creation of the office or earliest data available)'}: each bar is a term, marked with the leader's initials and coloured by their party. Full names are listed below the timeline: click a bar to jump to them."))
    wd = f'https://www.wikidata.org/wiki/{c["q"]}'
    return f"""<section class="s" id="dirigeants"><div class="wrap">
  <h2 class="t">{r.t((f"Dirigeants depuis {since}", f"Leaders since {since}"))}</h2>
  <p class="intro">{intro}</p>
  <p class="fz-hint" aria-hidden="true">{r.t(("Faites glisser la frise vers la gauche pour voir les années récentes. Touchez un bloc pour retrouver le nom.", "Swipe the timeline left to see recent years. Tap a bar to find the name."))}</p>
  <div class="fz"><div class="fz-in">{grid}{"".join(html_l)}<div class="fz-ax">{ticks}</div></div></div>
  <ul class="clean fz-leg">{leg}</ul>
  <div class="fz-keys">{key}</div>
  <details class="fz-det"><summary>{r.t(("Voir la liste des dirigeants", "See the list of leaders"))}</summary><div class="fz-cols">{"".join(lists)}</div></details>
  <p class="src">{r.t(("Source : ", "Source: "))}<a href="{wd}" target="_blank" rel="noopener">Wikidata</a>{r.t((" (chefs d'État et de gouvernement, partis et couleurs des partis), relevé du ", " (heads of state and government, parties and party colours), retrieved on "))}{r.t(("16 décembre 2026", "16 December 2026"))}{r.t((". Les intérims très courts peuvent manquer ; le parti est celui du dirigeant pendant son mandat quand Wikidata le précise.", ". Very short interim terms may be missing; the party is the leader's party during the term where Wikidata specifies it."))}</p>
</div></section>
"""


# ---------------------------------------------------------------------------------------------
# Rubriques « Constitution », « Mode de scrutin et participation », « Référendums », « Place dans le monde »
# Données : categories.json (cat_fetch.py, Wikipédia) et c_membres.py (listes officielles des organisations).
import c_scrutin as SC  # noqa: E402
import c_membres as MB  # noqa: E402
CAT = json.loads((HERE / "categories.json").read_text(encoding="utf-8")) if (HERE / "categories.json").exists() else {}
CAT_DATE = ("16 décembre 2026", "16 December 2026")
# Constitutions absentes de l'extraction automatique (noms différents dans la liste Wikipédia), relevées à la main
for _k, _c in {
    "netherlands": {"art": "Constitution of the Netherlands", "date": "1815-08-24", "words": "8739", "fr": {"lab": "Constitution des Pays-Bas"}},
    "bulgaria": {"art": "Constitution of Bulgaria", "date": "1991-07-12", "words": "13641", "fr": {"lab": "Constitution de la Bulgarie"}},
    "bosnia": {"art": "Constitution of Bosnia and Herzegovina", "date": "1995-12-14", "words": "5454", "fr": {"lab": "Constitution de la Bosnie-Herzégovine"}},
    "congo": {"art": "Constitution of the Republic of the Congo", "date": "2015-10-25", "words": "9970", "fr": {"lab": "Constitution de la république du Congo"}},
    "drc": {"art": "Constitution of the Democratic Republic of the Congo", "date": "2006-02-18", "words": "19285", "fr": {"lab": "Constitution de la république démocratique du Congo"}},
    "south-korea": {"art": "Constitution of South Korea", "date": "1948-07-17", "words": "9059", "fr": {"lab": "Constitution de la Corée du Sud"}},
    "north-korea": {"art": "Constitution of North Korea", "date": "1972-12-25", "words": "7364", "fr": {"lab": "Constitution de la Corée du Nord"}},
    "oman": {"art": "Basic Statute of Oman", "date": "1996-11-06", "words": "7233", "fr": {"lab": "Loi fondamentale d'Oman"}},
    "taiwan": {"art": "Constitution of the Republic of China", "date": "1947-12-25", "fr": {"lab": "Constitution de la république de Chine"}},
    "trinidad-and-tobago": {"art": "Politics of Trinidad and Tobago", "date": "1976-03-29", "words": "32567", "fr": {"lab": "Vie politique de Trinité-et-Tobago"}},
    "madagascar": {"art": "Constitution of Madagascar", "date": "2010-12-11", "fr": {"lab": "Constitution de Madagascar"},
                   "note": (("En grande partie suspendue", "Largely suspended"), ("Depuis la prise du pouvoir par l'armée en octobre 2025, la Constitution n'est plus appliquée que partiellement ; un référendum sur un nouveau texte est annoncé pour 2027.", "Since the army took power in October 2025, the constitution has applied only in part; a referendum on a new text is announced for 2027."))},
    "afghanistan": {"art": "Constitution of Afghanistan", "fr": {"lab": "Constitution de l'Afghanistan (histoire)"},
                    "note": (("Aucune depuis 2021", "None since 2021"), ("Les talibans ont abandonné la Constitution de 2004 en prenant le pouvoir ; le pays n'a plus de constitution en vigueur.", "The Taliban set aside the 2004 constitution when they took power; the country has no constitution in force."))},
}.items():
    CAT.setdefault(_k, {}).setdefault("const", _c)
_CM = [("janvier", "January"), ("février", "February"), ("mars", "March"), ("avril", "April"), ("mai", "May"), ("juin", "June"), ("juillet", "July"),
       ("août", "August"), ("septembre", "September"), ("octobre", "October"), ("novembre", "November"), ("décembre", "December")]


def _cdate(r, d):
    if not d:
        return ""
    p = d.split("-")
    if len(p) == 3:
        dd, mm = int(p[2]), int(p[1])
        return f"{dd}{'er' if dd == 1 and r.lang == 'fr' else ''} {r.t(_CM[mm - 1])} {p[0]}" if r.lang == "fr" else f"{r.t(_CM[mm - 1])} {dd}, {p[0]}"
    return p[0]


def _pc(r, v):
    s = (f"{v:.2f}" if 99.9 < v < 100 else f"{v:.1f}").rstrip("0").rstrip(".")
    return (s.replace(".", ",") + " %") if r.lang == "fr" else s + "%"


def _wlink(r, x):
    """Lien vers l'article Wikipédia : français s'il existe (page en français), sinon anglais."""
    t = x.get("t") or x.get("art")
    fr = (x.get("fr") or {})
    if r.lang == "fr" and fr.get("url"):
        return fr["url"]
    return "https://en.wikipedia.org/wiki/" + t.replace(" ", "_")


def _wtitle(r, x):
    t = x.get("t") or x.get("art")
    fr = (x.get("fr") or {})
    if r.lang == "fr":
        lab = fr.get("lab") or (fr.get("url") or "").rsplit("/", 1)[-1].replace("_", " ")
        if lab:
            from urllib.parse import unquote
            lab = unquote(lab)
            return lab[:1].upper() + lab[1:]
    return t


def _wp_src(r, title):
    return f'<a href="https://en.wikipedia.org/wiki/{title.replace(" ", "_")}" target="_blank" rel="noopener">Wikipédia, « {e(title)} »</a>'


def constitution_section(r, slug):
    c = CAT.get(slug, {}).get("const")
    if not c:
        return ""
    cardsh = []
    if c.get("note"):
        nk, nt = c["note"]
        cardsh.append((r.t(("Statut", "Status")), r.t(nk), r.t(nt)))
    if c.get("uncodified"):
        cardsh.append((r.t(("Forme", "Form")), r.t(("Pas de texte unique", "No single text")),
                       r.t(("Les règles du pouvoir viennent de plusieurs lois, de décisions de justice et de coutumes, et non d'un seul document.",
                            "The rules of power come from several laws, court rulings and conventions, not from a single document."))))
    if c.get("date"):
        y = int(c["date"][:4])
        age = 2026 - y
        cardsh.append((r.t(("En vigueur depuis", "In force since")), _cdate(r, c["date"]),
                       r.t((f"Soit {age} ans. Le texte a pu être révisé depuis : la date est celle de son adoption.", f"That is {age} years. It may have been amended since: the date is that of its adoption."))))
    if c.get("words"):
        w = int(c["words"])
        ws = f"{w:,}".replace(",", " " if r.lang == "fr" else ",")
        cardsh.append((r.t(("Longueur", "Length")), r.t((f"Environ {ws} mots", f"About {ws} words")),
                       r.t(("Estimation du Comparative Constitutions Project, en anglais. À titre de repère, la Constitution des États-Unis compte environ 7 800 mots.",
                            "Estimate from the Comparative Constitutions Project, in English. For reference, the US Constitution has about 7,800 words."))))
    cardsh.append((r.t(("Le texte", "The text")), f'<a href="{_wlink(r, c)}" target="_blank" rel="noopener">{e(_wtitle(r, c))}</a>',
                   r.t(("Présentation et histoire du texte sur Wikipédia.", "Overview and history of the text on Wikipedia."))))
    ch = "".join(f'<div class="card"><span class="k">{e(k)}</span><b class="cat-v">{v}</b><p>{e(p)}</p></div>' for k, v, p in cardsh)
    return f"""<section class="s" id="constitution"><div class="wrap">
  <h2 class="t">{r.t(("La Constitution", "The constitution"))}</h2>
  <p class="intro">{r.t(("La Constitution fixe les règles du jeu politique : qui exerce le pouvoir, comment les lois sont votées et quels droits sont garantis.", "The constitution sets the rules of politics: who holds power, how laws are passed and which rights are guaranteed."))}</p>
  <div class="grid3">{ch}</div>
  <p class="src">{r.t(("Source : ", "Source: "))}{_wp_src(r, "List of national constitutions")}{r.t((", consulté le ", ", retrieved on "))}{r.t(CAT_DATE)}.</p>
</div></section>
"""


def _scrutin_rows(r, slug):
    rows, fams = [], []
    for row in CAT.get(slug, {}).get("sys", []):
        if len(row) < 3 or row[0].startswith("Currently"):
            continue
        body, role, txt = row[0], row[1], row[2]
        lines = [x for x in txt.split("\n") if x.strip().strip("*").strip()]
        fr, en, ok = [], [], True
        for ln in lines:
            f, en_, fam = SC.sys_fr(ln)
            if f is None:
                ok = False
            fr.append(f or en_)
            en.append(en_)
            if fam:
                fams.append(fam)
        if r.lang == "fr" and not ok:
            continue
        nm = SC.BODY.get(body, body) if r.lang == "fr" else body
        rl = r.t(SC.ROLE.get(role, (role, role))) if role else ""
        rows.append((nm, rl, fr if r.lang == "fr" else en))
    return rows, fams


def scrutin_fam(slug):
    """Famille du mode de scrutin de la chambre basse (ou unique), pour la carte."""
    d = CAT.get(slug, {})
    if any(row and row[0].startswith("Currently") for row in d.get("sys", [])):
        return "aucune"
    for row in d.get("sys", []):
        if len(row) >= 3 and row[1] in ("Unicameral legislature", "Lower chamber of legislature", "Unicameral of legislature"):
            fams = [SC.sys_fr(ln)[2] for ln in row[2].split("\n") if ln.strip().strip("*").strip()]
            fams = [f for f in fams if f in SC.EXPL]
            if not fams:
                return None
            if "Mixed" in row[2] or "Parallel" in row[2]:
                return "mixte"
            return fams[0]
    return None


def scrutin_section(r, slug, extra=""):
    d = CAT.get(slug, {})
    rows, fams = _scrutin_rows(r, slug)
    none = any(row and row[0].startswith("Currently") for row in d.get("sys", []))
    turn = []
    for kind, lab in (("leg", ("Élections législatives", "Legislative election")), ("pres", ("Élection présidentielle", "Presidential election"))):
        x = d.get(kind)
        if kind == "pres" and slug not in DIRECT_PRES:
            continue
        if x and x.get("turnout") and x.get("y", 0) >= 2010:
            turn.append(f'<div class="card"><span class="k">{r.t(lab)} {x["y"]}</span><b class="cat-v">{_pc(r, x["turnout"])}</b>'
                        f'<p>{r.t(("des inscrits ont voté", "of registered voters voted"))}{r.t(((" (premier tour)", " (first round)"))) if kind == "pres" and slug in TWO_ROUND else ""}. '
                        f'<a href="{_wlink(r, x)}" target="_blank" rel="noopener">{r.t(("Détails du scrutin", "Election details"))}</a></p></div>')
    if not rows and not turn and not none and not extra:
        return ""
    tbl = ""
    if rows:
        tr = "".join(f'<tr><th scope="row">{e(nm)}<small>{e(rl)}</small></th><td>{"<br>".join(e(x) for x in m)}</td></tr>' for nm, rl, m in rows)
        tbl = f'<div class="tblw"><table class="tbl cat-sys"><thead><tr><th scope="col">{r.t(("Fonction ou assemblée", "Office or body"))}</th><th scope="col">{r.t(("Mode de désignation", "How it is chosen"))}</th></tr></thead><tbody>{tr}</tbody></table></div>'
    elif none:
        tbl = f'<div class="callout">{r.t(("Aucune élection nationale n’est organisée actuellement dans ce pays.", "No national elections are currently held in this country."))}</div>'
    seen = list(dict.fromkeys(f for f in fams if f in SC.EXPL))
    expl = ""
    if seen:
        expl = f'<h3 class="sub">{r.t(("Comprendre ces modes de scrutin", "Understanding these voting systems"))}</h3><div class="grid3">' + "".join(
            f'<div class="card"><h3>{e(r.t(SC.FAM[f][:2]))}</h3><p>{e(r.t(SC.EXPL[f]))}</p></div>' for f in seen) + "</div>"
    tsec = ""
    if turn:
        tsec = (f'<h3 class="sub">{r.t(("Participation aux dernières élections", "Turnout at the latest elections"))}</h3>'
                f'<div class="grid3">{"".join(turn)}</div>')
    maps = f' <a href="{r.url("maps")}#scrutins">{r.t(("Voir la carte des modes de scrutin", "See the voting systems map"))}</a>.' if rows else ""
    return f"""<section class="s" id="scrutin"><div class="wrap">
  <h2 class="t">{r.t(("Mode de scrutin et participation", "Voting system and turnout"))}</h2>
  <p class="intro">{r.t(("Comment sont choisis le chef de l'État et les parlementaires, et combien d'électeurs se sont déplacés aux derniers scrutins.", "How the head of state and members of parliament are chosen, and how many voters turned out at the latest elections."))}{maps}</p>
  {tbl}
  {expl}
  {extra}
  {tsec}
  <p class="src">{r.t(("Sources : ", "Sources: "))}{_wp_src(r, "List of electoral systems by country")}{r.t((" et les articles Wikipédia des élections citées (participation indiquée dans leur encadré), consultés le ", " and the Wikipedia articles of the elections cited (turnout from their infobox), retrieved on "))}{r.t(CAT_DATE)}.</p>
</div></section>
"""


DIRECT_PRES = {k for k, v in CAT.items() for row in v.get("sys", []) if len(row) >= 3 and row[0] in ("President", "Presidency") and SC.sys_fr(row[2].split("\n")[0])[2] in ("un", "deux", "alt")}
TWO_ROUND = {k for k, v in CAT.items() for row in v.get("sys", []) if len(row) >= 3 and row[0] == "President" and "Two-round" in row[2]}


REF_OPT = {"Leave": ("Quitter", "Leave"), "Remain": ("Rester", "Remain"), "Yes": ("Oui", "Yes"), "No": ("Non", "No"), "Approve": ("Approuver", "Approve"),
           "Reject": ("Rejeter", "Reject"), "For": ("Pour", "For"), "Against": ("Contre", "Against"), "Republic": ("République", "Republic"),
           "Monarchy": ("Monarchie", "Monarchy"), "In favour": ("Pour", "In favour"),
           "Constitutional&nbsp;monarchy": ("Monarchie constitutionnelle", "Constitutional monarchy"), "Presidential": ("Régime présidentiel", "Presidential system"),
           "Parliamentary": ("Régime parlementaire", "Parliamentary system")}


# Pays sans aucun référendum national : une phrase plutôt qu'une section vide
NOREF = {
    "usa": (("Les États-Unis n'ont jamais organisé de référendum national : la Constitution n'en prévoit pas. Les votes sur des questions précises ont lieu dans les États et les villes, souvent le jour des élections.",
             "The United States has never held a national referendum: the Constitution makes no provision for one. Votes on specific questions take place in states and cities, often on election day."),
            (("Wikipédia : référendums aux États-Unis", "Wikipedia: referendums in the United States"), "https://en.wikipedia.org/wiki/Referendums_in_the_United_States")),
    "germany": (("Aucun référendum national n'a eu lieu depuis 1949. La Loi fondamentale ne prévoit de vote populaire à l'échelle fédérale que pour redessiner les frontières des Länder (article 29) ; les référendums existent en revanche dans les Länder et les communes.",
                 "No national referendum has been held since 1949. The Basic Law provides for a popular vote at federal level only to redraw the borders of the states (Article 29); referendums do exist in the states and municipalities."),
                (("Loi fondamentale, article 29", "Basic Law, Article 29"), "https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html#p0161")),
    "israel": (("Israël n'a jamais organisé de référendum national. Une loi fondamentale de 2014 en impose un avant de céder un territoire sous souveraineté israélienne, sauf si 80 des 120 députés approuvent la décision.",
                "Israel has never held a national referendum. A 2014 Basic Law requires one before ceding territory under Israeli sovereignty, unless 80 of the 120 members of the Knesset approve the decision."),
               (("Knesset : loi fondamentale sur le référendum", "Knesset: Basic Law: Referendum"), "https://main.knesset.gov.il/en/activity/pages/basiclaws.aspx")),
    "japan": (("Le Japon n'a jamais organisé de référendum national. La Constitution de 1947 en exige un pour toute révision, mais elle n'a jamais été modifiée.",
               "Japan has never held a national referendum. The 1947 constitution requires one for any amendment, but it has never been amended."),
              (("Constitution du Japon, article 96", "Constitution of Japan, Article 96"), "https://japan.kantei.go.jp/constitution_and_government_of_japan/constitution_e.html")),
    "india": (("L'Inde n'a jamais organisé de référendum national : la Constitution n'en prévoit pas, et c'est le Parlement qui l'amende.",
               "India has never held a national referendum: the constitution makes no provision for one, and it is Parliament that amends it."),
              (("Wikipédia : Constitution de l'Inde", "Wikipedia: Constitution of India"), "https://en.wikipedia.org/wiki/Constitution_of_India")),
}


def referendums_section(r, slug):
    refs = [x for x in CAT.get(slug, {}).get("refs", []) if x.get("y")]
    if slug == "switzerland":
        return f"""<section class="s" id="referendums"><div class="wrap">
  <h2 class="t">{r.t(("Votations", "Referendums"))}</h2>
  <p class="intro">{r.t(("La Suisse est le pays où l’on vote le plus souvent sur des questions précises : quatre dimanches de votation fédérale par an en général, avec souvent plusieurs objets à chaque fois. De 1848 à juin 2023, 664 objets ont été soumis au peuple ; 323 ont été acceptés et 357 rejetés.", "Switzerland is the country where people most often vote on specific questions: usually four federal voting Sundays a year, often with several items each time. From 1848 to June 2023, 664 items were put to the people; 323 were accepted and 357 rejected."))}</p>
  <div class="grid3">
    <div class="card"><h3>{r.t(("Initiative populaire", "Popular initiative"))}</h3><p>{r.t(("100 000 signatures en 18 mois permettent de proposer une modification de la Constitution. Elle doit obtenir la majorité du peuple et des cantons.", "100,000 signatures in 18 months can propose a change to the constitution. It needs a majority of both the people and the cantons."))}</p></div>
    <div class="card"><h3>{r.t(("Référendum facultatif", "Optional referendum"))}</h3><p>{r.t(("50 000 signatures en 100 jours suffisent pour soumettre au vote une loi adoptée par le Parlement. La majorité du peuple suffit.", "50,000 signatures in 100 days are enough to put a law passed by parliament to a vote. A majority of the people is enough."))}</p></div>
    <div class="card"><h3>{r.t(("Référendum obligatoire", "Mandatory referendum"))}</h3><p>{r.t(("Toute modification de la Constitution et l’adhésion à certaines organisations internationales passent automatiquement par le vote du peuple et des cantons.", "Any change to the constitution and joining certain international organisations automatically go to a vote of the people and the cantons."))}</p></div>
  </div>
  <p class="src">{r.t(("Sources : ", "Sources: "))}<a href="https://www.bk.admin.ch/ch/f/pore/va/vab_2_2_4_1.html" target="_blank" rel="noopener">{r.t(("Chancellerie fédérale, liste chronologique des votations", "Federal Chancellery, chronological list of votes"))}</a>, <a href="https://www.bfs.admin.ch/bfs/fr/home/statistiques/politique/votations.html" target="_blank" rel="noopener">{r.t(("Office fédéral de la statistique", "Federal Statistical Office"))}</a>.</p>
</div></section>
"""
    if not refs and slug in NOREF:
        txt, src = NOREF[slug]
        return f"""<section class="s" id="referendums"><div class="wrap">
  <h2 class="t">{r.t(("Référendums", "Referendums"))}</h2>
  <p class="intro">{r.t(txt)}</p>
  <p class="src">{r.t(("Source : ", "Source: "))}<a href="{src[1]}" target="_blank" rel="noopener">{e(r.t(src[0]))}</a>.</p>
</div></section>
"""
    if not refs:
        return ""
    li = []
    for x in sorted(refs, key=lambda x: (x.get("date") or str(x["y"])), reverse=True):
        bits = []
        if x.get("yes") is not None:
            yt, nt = x.get("yes_text"), x.get("no_text")
            if not yt and not nt:
                bits.append(r.t((f"Oui : {_pc(r, x['yes'])} des suffrages exprimés", f"Yes: {_pc(r, x['yes'])} of valid votes")))
            elif yt in REF_OPT and nt in REF_OPT:
                bits.append(r.t((f"{REF_OPT[yt][0]} : {_pc(r, x['yes'])}, {REF_OPT[nt][0].lower()} : {_pc(r, 100 - x['yes'])}",
                                 f"{REF_OPT[yt][1]}: {_pc(r, x['yes'])}, {REF_OPT[nt][1].lower()}: {_pc(r, 100 - x['yes'])}")))
        if x.get("turnout"):
            bits.append(r.t((f"Participation : {_pc(r, x['turnout'])}", f"Turnout: {_pc(r, x['turnout'])}")))
        if x.get("multi"):
            bits.append(r.t(("Plusieurs questions posées le même jour", "Several questions on the same day")))
        when = _cdate(r, x["date"]) if x.get("date") and len(x["date"]) == 10 else str(x["y"])
        li.append(f'<li><time>{e(when)}</time><div><a href="{_wlink(r, x)}" target="_blank" rel="noopener">{e(_wtitle(r, x))}</a>'
                  f'{"<span>" + " · ".join(e(b) for b in bits) + "</span>" if bits else ""}</div></li>')
    return f"""<section class="s" id="referendums"><div class="wrap">
  <h2 class="t">{r.t(("Référendums", "Referendums"))}</h2>
  <p class="intro">{r.t(("Les derniers référendums nationaux, quand les citoyens ont été appelés à trancher eux-mêmes une question. Du plus récent au plus ancien.", "The latest national referendums, when citizens were asked to decide a question themselves. Most recent first."))}</p>
  <ul class="clean cat-ref">{"".join(li)}</ul>
  <p class="src">{r.t(("Sources : palette « ", "Sources: “"))}{e(CAT[slug].get("navbox", ""))}{r.t((" » de Wikipédia et l'encadré de chaque article (résultat et participation quand ils sont indiqués), consultés le ", "” navigation box on Wikipedia and each article's infobox (result and turnout where given), retrieved on "))}{r.t(CAT_DATE)}.</p>
</div></section>
"""


def monde_section(r, slug):
    ms = MB.memberships(slug)
    if not ms and slug not in MB.UN_OBS:
        return ""
    chips = []
    for key, name, page, url, susp in ms:
        href = r.url(page) if page and page in C.SLUGS else url
        ext = '' if page and page in C.SLUGS else ' target="_blank" rel="noopener"'
        chips.append(f'<li><a href="{e(href)}"{ext}>{e(r.t(name))}</a>{"<small>" + r.t(("suspendu", "suspended")) + "</small>" if susp else ""}</li>')
    if slug in MB.UN_OBS:
        chips.insert(0, f'<li><a href="{r.url("un")}">{e(r.t(MB.UN_OBS[slug]))}</a></li>')
    note = ""
    if slug in MB.NOT_UN and slug not in MB.UN_OBS:
        note = f'<p class="intro" style="margin-top:12px">{r.t(("Ce territoire n’est pas membre de l’ONU.", "This territory is not a UN member."))}</p>'
    srcs = ", ".join(f'<a href="{e(url)}" target="_blank" rel="noopener">{e(r.t(name))}</a>' for key, name, page, url, susp in ms if "wikipedia" not in url)
    return f"""<section class="s" id="monde"><div class="wrap">
  <h2 class="t">{r.t(("Place dans le monde", "Place in the world"))}</h2>
  <p class="intro">{r.t(("Les principales organisations internationales dont le pays est membre de plein droit, hors observateurs et pays candidats. Une organisation qui a sa fiche sur Archè y renvoie.", "The main international organisations the country is a full member of, excluding observers and candidates. Organisations with an Archè profile link to it."))}</p>
  <ul class="clean cat-orgs">{"".join(chips)}</ul>
  {note}
  <p class="src">{r.t(("Listes des membres vérifiées le ", "Member lists checked on "))}{r.t(CAT_DATE)}{r.t((" sur les sites officiels : ", " on the official websites: "))}{srcs}.</p>
</div></section>
"""


SEC_ORDER = ["agenda", "regime", "constitution", "gouvernent", "dirigeants", "parlement", "partis", "scrutin", "elections", "y2027",
             "referendums", "enjeux", "territoires", "contrepouvoirs", "monde", "donnees", "histoire", "lexique", "sources"]
SEC_LAB = {"constitution": ("Constitution", "Constitution"), "scrutin": ("Mode de scrutin", "Voting system"), "referendums": ("Référendums", "Referendums"),
           "monde": ("Place dans le monde", "Place in the world"), "donnees": ("Données et statistiques", "Data and statistics")}


def reorder_sections(html_main):
    """Range les rubriques dans l'ordre de lecture (SEC_ORDER) ; une rubrique inconnue reste derrière celle qui la précède."""
    parts = re.split(r'(?=<section class="s[^"]*" id=")', html_main)
    head, secs = parts[0], parts[1:]
    tail = ""
    if secs:
        last = secs[-1]
        i = last.rfind("</section>")
        if i >= 0:
            secs[-1], tail = last[:i + len("</section>") + 1], last[i + len("</section>") + 1:]
    keyed, prev = [], -1.0
    for n, s in enumerate(secs):
        sid = re.match(r'<section class="s[^"]*" id="([^"]+)"', s).group(1)
        k = float(SEC_ORDER.index(sid)) if sid in SEC_ORDER else prev + 0.001 * (n + 1)
        prev = k
        keyed.append((k, n, sid, s))
    keyed.sort()
    return head + "".join(s for *_, s in keyed) + tail, [sid for _, _, sid, _ in keyed]


def stats_section(r, slug):
    g = _stat_cards(r, slug)
    if sum(len(x) for x in g.values()) < 3:
        return ""
    maps_url = r.url("maps")
    M = _maps_by_lang(r)
    see = r.t(("Voir la carte", "See the map"))

    def card(t, val, unit, part, note, sk, anchor):
        bar = f'<span class="st-bar" aria-hidden="true"><i style="width:{max(2, min(100, part * 100)):.0f}%"></i></span>' if part is not None else ""
        links = []
        if sk:
            lab, url = STAT_SRC[sk]
            links.append(f'<a href="{e(url)}" target="_blank" rel="noopener">{e(r.t(lab))}</a>')
        if anchor:
            links.append(f'<a class="st-map" href="{maps_url}#{anchor}">{see}</a>')
        return (f'<div class="card st"><span class="k">{e(r.t(t))}</span><p class="st-v"><b>{e(val)}</b> <span>{e(unit)}</span></p>{bar}'
                f'<p class="st-n">{e(note)}</p><p class="st-s">{" · ".join(links)}</p></div>')

    heads = {"lib": ("Démocratie et libertés", "Democracy and freedoms"), "stab": ("Stabilité et paix", "Stability and peace"),
             "fem": ("Les femmes et le pouvoir", "Women and power"), "soc": ("Population et développement", "Population and development")}
    body = ""
    for gk, items in g.items():
        if items:
            body += f'<h3 class="sub">{e(r.t(heads[gk]))}</h3><div class="st-grid">' + "".join(card(*x) for x in items) + "</div>"
    # Ce que montrent les cartes d'Archè pour ce pays
    rows = ""
    for mid in ("regime", "orientation", "elections", "alliances", "peine-de-mort", "alertes"):
        m = M.get(mid)
        if not m or slug not in m[5]:
            continue
        _, title, _, cats, _, D, _ = m
        d = D[slug]
        col = next(c[2] for c in cats if c[0] == d[2])
        detail = d[4] if mid == "alertes" and d[4] else d[3] + (f" · {d[4]}" if d[4] and d[4] != d[3] else "")
        rows += (f'<li><span class="sw" style="background:{col}" aria-hidden="true"></span><span><b>{e(r.t(title))}</b>'
                 f'<em>{e(detail)}</em></span><a href="{maps_url}#{mid}">{see}</a></li>')
    if rows:
        body += f'<h3 class="sub">{r.t(("Ce pays sur les cartes d’Archè", "This country on Archè’s maps"))}</h3><ul class="clean st-maps">{rows}</ul>'
    return f"""<section class="s" id="donnees"><div class="wrap">
  <h2 class="t">{r.t(("Données et statistiques", "Data and statistics"))}</h2>
  <p class="intro">{r.t(("Les principaux indicateurs internationaux. Les indices sont des évaluations d’organismes indépendants, chacun avec sa méthode : Archè les reproduit sans les commenter. Les barres se lisent toujours de la même façon : plus elles sont longues, plus la situation est favorable selon l’indice.",
                        "The main international indicators. The indices are assessments by independent organisations, each with its own method: Archè reproduces them without comment. The bars always read the same way: the longer the bar, the better the situation according to the index."))}</p>
  {body}
  <p class="src">{r.t(("Données extraites le 16 décembre 2026 des publications citées, directement ou par les tableaux de Wikipédia qui les reprennent. Les rangs sont calculés sur l’ensemble des pays classés par chaque indice.",
                       "Data taken on 16 December 2026 from the publications cited, directly or through the Wikipedia tables that reproduce them. Ranks are computed over all the countries covered by each index."))}</p>
</div></section>
"""


def maps_page(lang):
    r = R(lang)
    path = r.url("maps")
    alt = r.other("maps")
    title = r.t(("Vu sur les cartes : régimes, élections, démocratie, peine de mort, vote des femmes · Archè", "Seen on the map: systems, elections, democracy, death penalty, women's vote · Archè"))
    desc = r.t(("Neuf cartes du monde politique : comment le pouvoir est organisé, les prochaines élections, qui gouverne à gauche ou à droite, les pays en tension, les femmes au pouvoir, les grandes alliances, l'indice de démocratie, la peine de mort et le droit de vote des femmes.",
                "Nine maps of the political world: how power is organised, the next elections, who governs on the left or right, countries under strain, women in power, the major alliances, the Democracy Index, the death penalty and women's right to vote."))
    maps = maps_data(r)
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=r.t(K.DATE))}</p>\n\n')
    o.append(header(r, "", alt, r.t(("Cartes", "Maps"))))
    home = "/fr/" if lang == "fr" else "/"
    toc = "".join(f'<a href="#{mid}">{e(r.t(t_))}</a>' for mid, t_, *_ in maps)
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Cartes', 'Maps'))}</p>
    <h1 class="t">{r.t(('Vu sur les cartes', 'Seen on the map'))}</h1>
    <p class="lead">{r.t((f"{len(maps)} cartes pour voir le monde politique d'un coup d'œil, à partir des {len(_map_keys())} pays couverts par Archè. Survolez un pays pour le détail, cliquez pour ouvrir sa fiche.", f"{len(maps)} maps to see the political world at a glance, built from the {len(_map_keys())} countries covered by Archè. Hover over a country for details, click to open its profile."))}</p>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(('Cartes de la page', 'Maps on this page'))}"><div class="wrap">{toc}</div></nav>
<main>
""")
    lab = r.t(("Carte", "Map"))
    for i, (mid, title_, intro, cats, counts, D, srcs) in enumerate(maps):
        col = {c: colr for c, _, colr in cats}
        lg = "".join(f'<li><i style="background:{colr}"></i>{e(r.t(name))} <b>{counts[c]}</b></li>' for c, name, colr in cats)
        data = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")
        o.append(f"""<section class="s{' alt' if i % 2 else ''}" id="{mid}"><div class="wrap">
  <h2 class="t">{e(r.t(title_))}</h2>
  <p class="intro">{e(r.t(intro))}</p>
  <div class="wmap tm" data-src="/map.svg?v={V}" data-label="{e(lab + ' : ' + r.t(title_))}" data-col='{e(json.dumps(col))}'>
    <div class="wmap-bar"><span class="wmap-lg">{r.t(('Gris clair : pays sans fiche', 'Light grey: no profile yet'))}</span>
      {map_views(r)}</div>
    <div class="wmap-c"></div>
    <div class="wmap-tip" hidden></div>
    <script type="application/json">{data}</script>
  </div>
  <ul class="clean tm-lg">{lg}</ul>
  <div class="sugg-row"><p class="src">{e(r.t(srcs))}</p><button type="button" class="sugg-btn share-btn" data-share="{mid}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg><span>{r.t(("Partager", "Share"))}</span></button></div>
</div></section>
""")
    o.append(f"""<section class="s"><div class="wrap">
  <p class="src">{r.t(("Fond de carte : Natural Earth (domaine public), frontières internationalement reconnues par l'ONU. Les micro-États sont figurés par un point. Mis à jour le ", "Base map: Natural Earth (public domain), borders as recognised by the UN. Microstates are shown as dots. Updated on "))}{e(r.t(K.DATE))}.</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{MAPS_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)




# ---------------------------------------------------------------------------
# Comprendre (/fr/comprendre/, /understand/) : notions générales et lexiques des fiches,
# rangés par thème et par pays (balises), avec filtre par pays, par thème et recherche.
# ---------------------------------------------------------------------------
import c_comprendre as X
C.SLUGS.setdefault("understand", ("comprendre", "understand"))
_LX_ALIAS = {"semi-presidentiel": "regime-semi-presidentiel", "semi-presidential": "regime-semi-presidentiel",
             "regime parlementaire": "regime-parlementaire", "parliamentary system": "regime-parlementaire",
             "regime presidentiel": "regime-presidentiel", "presidential system": "regime-presidentiel",
             "motion de censure": "motion-de-censure", "censure motion": "motion-de-censure", "motion of no confidence": "motion-de-censure",
             "vote de confiance": "question-de-confiance", "question de confiance": "question-de-confiance", "confidence vote": "question-de-confiance",
             "dissolution": "dissolution", "49.3": "49-3", "cohabitation": "cohabitation", "coalition": "coalition",
             "destitution": "destitution", "impeachment": "destitution", "referendum": "referendum",
             "proportionnelle": "proportionnelle", "federalisme": "federalisme", "etat federal": "federalisme", "federalism": "federalisme",
             "bicamerisme": "bicamerisme", "bicameralisme": "bicamerisme", "bicameralism": "bicamerisme", "loi martiale": "etat-urgence", "martial law": "etat-urgence",
             "droit de veto": "droit-de-veto", "veto": "droit-de-veto", "article 5": "article-5", "majorite qualifiee": "majorite-qualifiee", "qualified majority": "majorite-qualifiee"}


def _slugify(t):
    return _re.sub(r"[^a-z0-9]+", "-", norm(t)).strip("-")[:48]


def _france_lexicon():
    """Lexique de la fiche France : FR lu dans la page écrite à la main, EN dans FRANCE_EN."""
    page = (ROOT / "fr" / "france" / "index.html").read_text(encoding="utf-8")
    sec = page.split('id="lexique"', 1)[1].split("</dl>", 1)[0]
    fr = [(html.unescape(_re.sub(r"<[^>]+>", "", a)), html.unescape(_re.sub(r"<[^>]+>", "", b))) for a, b in _re.findall(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", sec, _re.S)]
    en = C.FRANCE_EN.get("lexicon", [])
    return [((a, en[i][0] if i < len(en) else a), (b, en[i][1] if i < len(en) else b)) for i, (a, b) in enumerate(fr)]


def understand_data():
    """Notions (avec balises développées) et lexiques des fiches. Renvoie (notions, lexiques par pays)."""
    known = set(C.COUNTRIES) | {"france"}
    notions = []
    for n in X.NOTIONS:
        ks = []
        for t in n["tags"]:
            for k in (K.REGIME.get(t[2:], []) if t.startswith("R:") else [t]):
                if k in known and k not in ks:
                    ks.append(k)
        notions.append(dict(n, keys=ks))
    by_id = {n["id"]: n for n in notions}
    lex = {}
    srcs = [("france", _france_lexicon())] + [(k, d.get("lexicon") or []) for k, d in C.COUNTRIES.items()]
    for k, items in srcs:
        keep = []
        for term, dfn in items:
            hit = next((_LX_ALIAS[norm(x)] for x in term if norm(x) in _LX_ALIAS), None)
            if hit and hit in by_id:
                if k not in by_id[hit]["keys"]:
                    by_id[hit]["keys"].append(k)
                continue
            keep.append((term, dfn))
        if keep:
            lex[k] = keep
    return notions, lex


def ideo_notions():
    """Idéologies affichées sous les partis : une notion par étiquette, rattachée aux pays de ces partis."""
    import c_ideo_def as ID
    import ideo_fr as IF
    known = set(C.COUNTRIES) | {"france"}
    keys, en, wp = {}, {}, {}
    for k_, v in IDEO.items():
        c = k_.split("|", 1)[0]
        for f, t in zip(v["fr"], v["en"]):
            en.setdefault(f, t)
            lst = keys.setdefault(f, [])
            if c in known and c not in lst:
                lst.append(c)
    for title, lab in IF.FR.items():
        wp.setdefault(lab, title)
    out = []
    for f, (fam, dfr, den) in ID.D.items():
        if f not in en:
            continue
        w = wp.get(f, en[f])
        out.append({"id": ideo_id(f), "fam": fam, "t": (f, en[f]), "d": (dfr, den), "keys": keys[f],
                    "src": [(("Wikipédia (en anglais)", "Wikipedia"), "https://en.wikipedia.org/wiki/" + w.replace(" ", "_"))]})
    return out, ID.FAM


def _first_src(k):
    """La première source citée par la fiche (en général l'institution officielle)."""
    if k == "france":
        return [X._CONST]
    lst = C.COUNTRIES[k].get("sources") or []
    return [(lab, url) for lab, url in lst[:1]]


def _kname(r, k):
    if k == "world":
        return r.t(("Monde", "World"))
    return r.t(C.COUNTRIES[k]["name"]) if k in C.COUNTRIES else "France"


def _is_org(k):
    return k != "france" and k not in set(_map_keys())


CX_SHARE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg>'
UND_JS = ("(function(){var q=document.getElementById('cxq'),sel=document.getElementById('cxp'),th=[].slice.call(document.querySelectorAll('[data-th-btn]')),"
          "it=[].slice.call(document.querySelectorAll('.cx')),gs=[].slice.call(document.querySelectorAll('.cx-sec,.cx-grp')),n=document.getElementById('cx-n'),em=document.querySelector('.cx-empty'),cur='all';"
          "function nz(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}"
          "function u(){var v=nz(q.value.trim()),p=sel.value,c=0;it.forEach(function(x){var ok=(!v||x.dataset.q.indexOf(v)>-1)&&(p==='all'||(' '+x.dataset.k+' ').indexOf(' '+p+' ')>-1||(x.dataset.k===''&&x.dataset.g==='1'))&&(cur==='all'||x.dataset.th===cur);x.hidden=!ok;if(ok)c++});"
          "gs.slice().reverse().forEach(function(g){g.hidden=!g.querySelector('.cx:not([hidden])')});n.textContent=c;em.hidden=c>0;"
          "var u2=new URL(location.href);if(p==='all')u2.searchParams.delete('p');else u2.searchParams.set('p',p);history.replaceState(null,'',u2.pathname+u2.search+location.hash)}"
          "q.addEventListener('input',u);sel.addEventListener('change',u);th.forEach(function(b){b.addEventListener('click',function(){cur=b.dataset.thBtn;th.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false')});u()})});"
          "document.addEventListener('click',function(ev){var b=ev.target.closest('.cx-more');if(b){b.parentNode.classList.add('open');b.remove()}});"
          "var fr=document.querySelector('.cx-from'),p0=new URLSearchParams(location.search).get('p'),o0=p0&&sel.querySelector('option[value=\"'+p0+'\"]');"
          "function sf(){fr.hidden=!(o0&&sel.value===p0)}"
          "if(o0){sel.value=p0;var a=document.createElement('a');a.href=o0.dataset.u;a.textContent=o0.textContent;var pt=fr.dataset.t.split('{f}');var sp=fr.querySelector('span');sp.append(pt[0],a,pt[1]||'')}"
          "sel.addEventListener('change',sf);fr.querySelector('.cx-all').addEventListener('click',function(){sel.value='all';u();sf()});u();sf();"
          "document.addEventListener('click',function(ev){var b=ev.target.closest('[data-cxs]');if(!b)return;var t=document.getElementById(b.dataset.cxs),url=location.origin+location.pathname+'#'+b.dataset.cxs,"
          "tx=(t.querySelector('h3,h4')||{}).textContent||document.title;"
          "if(navigator.share&&matchMedia('(pointer: coarse)').matches){navigator.share({title:tx,url:url}).catch(function(){});return}"
          "(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(function(){b.classList.add('done');b.dataset.msg=document.documentElement.lang==='en'?'Link copied':'Lien copié';setTimeout(function(){b.classList.remove('done')},2000)},function(){prompt(document.documentElement.lang==='en'?'Copy this link:':'Copiez ce lien :',url)})});"
          "if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t){if(t.hidden){sel.value='all';q.value='';u()}sf();t.classList.add('hl');setTimeout(function(){t.scrollIntoView({block:'center'})},50)}}})()")


def understand_page(lang):
    r = R(lang)
    path = r.url("understand")
    alt = r.other("understand")
    title = r.t(("Comprendre : les mots de la politique, expliqués · Archè", "Understand: the words of politics, explained · Archè"))
    desc = r.t(("Régime parlementaire, motion de censure, 49.3, proportionnelle, droit de veto… Les notions de la vie politique expliquées simplement, rangées par thème et par pays.",
                "Parliamentary system, censure motion, proportional representation, veto power… The notions of political life explained simply, grouped by theme and by country."))
    home = "/fr/" if lang == "fr" else "/"
    notions, lex = understand_data()

    def tags(keys, ex, general):
        if general:
            return f'<p class="cx-tags"><span>{r.t(("Notion générale, valable dans la plupart des pays", "General notion, relevant in most countries"))}</span></p>'
        lab = r.t(("Exemples :", "Examples:")) if ex else r.t(("Concerne :", "Applies to:"))
        ks = sorted(keys, key=lambda k: (_is_org(k), norm(_kname(r, k))))
        a = [f'<a class="tag{" x" if i >= 10 else ""}" href="{r.url(k)}">{e(_kname(r, k))}</a>' for i, k in enumerate(ks)]
        more = f'<button type="button" class="tag cx-more">+ {len(ks) - 10}</button>' if len(ks) > 10 else ""
        return f'<p class="cx-tags"><span>{lab}</span> {"".join(a[:10])}{more}{"".join(a[10:])}</p>'

    def srcs(lst, fiche=None):
        """Sources en petit sous le paragraphe : liste [(libellé, url)], et pour les lexiques la fiche d'origine."""
        a = []
        if fiche:
            a.append(f'<a href="{r.url(fiche)}#sources">{e(r.t(("Fiche ", "")))}{e(_kname(r, fiche))}{e(r.t((" et ses sources", " profile and its sources")))}</a>')
        for lab, url in lst or []:
            a.append(f'<a href="{e(url)}" rel="noopener" target="_blank">{e(r.t(lab) if isinstance(lab, tuple) else lab)}</a>')
        if not a:
            return ""
        w = r.t(("Sources", "Sources")) if len(a) > 1 else r.t(("Source", "Source"))
        return f'<p class="cx-src">{w} : {" · ".join(a)}</p>' if r.lang == "fr" else f'<p class="cx-src">{w}: {" · ".join(a)}</p>'

    def art(aid, th, keys, term, dfn, tg, hl="h3", general=False, sr=""):
        q = norm(" ".join([term[0], term[1], dfn[0], dfn[1]] + [_kname(R("fr"), k) + " " + _kname(R("en"), k) for k in keys]))
        return (f'<article class="cx" id="{aid}" data-th="{th}" data-k="{" ".join(keys)}" data-g="{1 if general else 0}" data-q="{e(q)}">'
                f'<{hl}>{e(r.t(term))}</{hl}><button type="button" class="cx-sh" data-cxs="{aid}" aria-label="{r.t(("Partager cette notion", "Share this notion"))}" title="{r.t(("Partager", "Share"))}">{CX_SHARE}</button><p>{e(r.t(dfn))}</p>{sr}{tg}</article>')

    secs = []
    for tid, tname in X.THEMES:
        if tid == "pays":
            continue
        if tid == "ideologies":
            ino, fams = ideo_notions()
            grp = []
            for fid, fname in fams:
                its = sorted([n for n in ino if n["fam"] == fid], key=lambda n: norm(r.t(n["t"])))
                if not its:
                    continue
                items = "".join(art(n["id"], tid, n["keys"], n["t"], n["d"], tags(n["keys"], False, False), hl="h4", sr=srcs(n["src"])) for n in its)
                grp.append(f'<div class="cx-grp" data-k=""><h3 class="sub">{e(r.t(fname))}</h3><div class="cx-list">{items}</div></div>')
            secs.append(f'<section class="s cx-sec" id="t-{tid}"><div class="wrap"><h2 class="t">{e(r.t(tname))}</h2>'
                        f'<p class="intro">{r.t(("Les étiquettes affichées sous les partis politiques des fiches. Elles reprennent l’encadré de l’article Wikipédia (en anglais) de chaque parti ; les définitions sont rédigées par Archè, sans jugement. « Concerne » renvoie aux pays où au moins un parti porte cette étiquette.", "The labels shown under political parties in the profiles. They follow the infobox of each party’s English Wikipedia article; definitions are written by Archè, without judgement. “Applies to” lists the countries where at least one party carries the label."))}</p>{"".join(grp)}</div></section>')
            continue
        items = "".join(art(n["id"], tid, n["keys"], n["t"], n["d"], tags(n["keys"], n.get("ex"), not n["keys"]), general=not n["keys"], sr=srcs(n.get("src"))) for n in notions if n["th"] == tid)
        secs.append(f'<section class="s cx-sec" id="t-{tid}"><div class="wrap"><h2 class="t">{e(r.t(tname))}</h2><div class="cx-list">{items}</div></div></section>')
    order = sorted(lex, key=lambda k: (_is_org(k), norm(_kname(r, k))))
    grps = []
    for k in order:
        items = "".join(art(f"lx-{k}-{_slugify(t[0])}", "pays", [k], t, d_, "", hl="h4", sr=srcs(_first_src(k) if k == "france" else [], fiche=k)) for t, d_ in lex[k])
        grps.append(f'<div class="cx-grp" data-k="{k}"><h3 class="sub"><a href="{r.url(k)}#lexique">{e(_kname(r, k))}</a></h3><div class="cx-list">{items}</div></div>')
    pname = dict(X.THEMES)["pays"]
    secs.append(f'<section class="s cx-sec alt" id="t-pays"><div class="wrap"><h2 class="t">{e(r.t(pname))}</h2>'
                f'<p class="intro">{r.t(("Les mots propres à chaque pays ou organisation, repris du lexique de sa fiche.", "Terms specific to each country or organisation, taken from its profile glossary."))}</p>{"".join(grps)}</div></section>')
    ctry = sorted([k for k in set(_map_keys()) | {"france"}], key=lambda k: norm(_kname(r, k)))
    orgs = sorted([k for k in C.COUNTRIES if _is_org(k)], key=lambda k: norm(_kname(r, k)))
    opts = (f'<option value="all">{r.t(("Tous les pays et organisations", "All countries and organisations"))}</option>'
            f'<optgroup label="{r.t(("Pays", "Countries"))}">' + "".join(f'<option value="{k}" data-u="{r.url(k)}">{e(_kname(r, k))}</option>' for k in ctry) + "</optgroup>"
            f'<optgroup label="{r.t(("Organisations", "Organisations"))}">' + "".join(f'<option value="{k}" data-u="{r.url(k)}">{e(_kname(r, k))}</option>' for k in orgs) + "</optgroup>")
    pills = f'<button type="button" class="pill" data-th-btn="all" aria-pressed="true">{r.t(("Tout", "All"))}</button>' + "".join(
        f'<button type="button" class="pill" data-th-btn="{tid}" aria-pressed="false">{e(r.t(tn))}</button>' for tid, tn in X.THEMES)
    total = len(notions) + sum(len(v) for v in lex.values()) + len(ideo_notions()[0])
    o = [head(r, title, desc, path, alt), header(r, "", alt, r.t(("Comprendre", "Understand")))]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Comprendre', 'Understand'))}</p>
    <h1 class="t">{r.t(('Comprendre', 'Understand'))}</h1>
    <p class="lead">{r.t((f"Les mots de la vie politique, expliqués simplement : {total} notions, rangées par thème et rattachées aux pays qu'elles concernent. Choisissez un pays pour ne voir que ce qui le concerne.", f"The words of political life, explained simply: {total} notions, grouped by theme and linked to the countries they concern. Choose a country to see only what applies to it."))}</p>
  </div>
</div>
<main>
<section class="s cx-top"><div class="wrap">
  <div class="cx-ctl">
    <label class="vh" for="cxq">{r.t(('Rechercher une notion', 'Search for a notion'))}</label><input type="search" id="cxq" autocomplete="off" placeholder="{r.t(('Rechercher une notion…', 'Search for a notion…'))}">
    <label class="vh" for="cxp">{r.t(('Pays ou organisation', 'Country or organisation'))}</label><select id="cxp">{opts}</select>
  </div>
  <div class="cx-th" role="group" aria-label="{r.t(('Thèmes', 'Themes'))}">{pills}</div>
  <p class="cx-from" hidden data-t="{e(r.t(("Vous venez de la fiche {f} : seules les notions qui concernent ce pays (ou cette organisation) et les notions générales sont affichées.", "You came from the {f} profile: only the notions relevant to this country (or organisation) and general notions are shown.")))}"><span></span> <button type="button" class="cx-all">{r.t(("Voir toutes les notions", "Show all notions"))}</button></p>
  <p class="cx-count"><b id="cx-n">{total}</b> {r.t(('notions affichées', 'notions shown'))}</p>
  <p class="cx-empty" hidden>{r.t(('Aucune notion ne correspond. Essayez un autre mot ou un autre pays.', 'No notion matches. Try another word or country.'))}</p>
</div></section>
{"".join(secs)}
<section class="s"><div class="wrap"><p class="src">{r.t(("Notions rédigées par Archè à partir des constitutions et des sites officiels ; les lexiques viennent des fiches, elles-mêmes sourcées. Mis à jour le ", "Notions written by Archè from constitutions and official websites; glossaries come from the profiles, which are themselves sourced. Updated on "))}{e(r.t(X.DATE))}.</p></div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{UND_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Articles (/fr/articles/, /articles/) : une page d'index en « cases » (photo, titre, pays,
# mots-clés), filtrable par mot-clé, par pays et par recherche ; chaque case mène à un article.
# ---------------------------------------------------------------------------
import c_articles as AR
C.SLUGS.setdefault("articles", ("articles", "articles"))


def _art_url(r, a):
    return r.url("articles") + a["slug"][r.i] + "/"


AR_TAGS = dict(AR.TAGS)


def _art_tag_id(t):
    return t


def _art_flag(k):
    if k == "world":
        return '<svg class="ar-flag" viewBox="0 0 24 24" width="20" height="15" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>'
    iso = "fr" if k == "france" else FLAG_ISO.get(k)
    return f'<img class="ar-flag" src="/img/flags/{iso}.svg" alt="" width="20" height="15">' if iso else ""


def _art_img(r, a, cls, sizes):
    ph = a.get("photo") or {}
    if not ph.get("src"):
        return f'<div class="{cls} ar-noimg" aria-hidden="true">{_art_flag(a["country"])}</div>'
    return f'<img class="{cls}" src="{e(ph["src"])}" alt="{e(r.t(ph["alt"]))}" width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async" sizes="{sizes}">'


ART_JS = ("(function(){var q=document.getElementById('arq'),sel=document.getElementById('arp'),tb=[].slice.call(document.querySelectorAll('[data-tag-btn]')),"
          "cs=[].slice.call(document.querySelectorAll('.ar-card')),n=document.getElementById('ar-n'),em=document.querySelector('.ar-empty'),cur='all';"
          "function nz(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}"
          "function u(){var v=nz(q.value.trim()),p=sel.value,c=0;cs.forEach(function(x){var ok=(!v||x.dataset.q.indexOf(v)>-1)&&(p==='all'||x.dataset.k===p)&&(cur==='all'||(' '+x.dataset.tags+' ').indexOf(' '+cur+' ')>-1);x.hidden=!ok;if(ok)c++});"
          "n.textContent=c;em.hidden=c>0;var l=new URL(location.href);if(cur==='all')l.searchParams.delete('tag');else l.searchParams.set('tag',cur);history.replaceState(null,'',l.pathname+l.search)}"
          "function pick(t){cur=t;tb.forEach(function(o){o.setAttribute('aria-pressed',o.dataset.tagBtn===t?'true':'false')});u()}"
          "q.addEventListener('input',u);sel.addEventListener('change',u);tb.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.tagBtn)})});"
          "var t0=new URLSearchParams(location.search).get('tag');if(t0&&tb.some(function(b){return b.dataset.tagBtn===t0}))pick(t0);else u()})()")


def articles_index_page(lang):
    r = R(lang)
    path, alt = r.url("articles"), r.other("articles")
    home = "/fr/" if lang == "fr" else "/"
    title = r.t(("Articles : l'actualité politique expliquée · Archè", "Articles: political news explained · Archè"))
    desc = r.t(("Des articles courts et sourcés pour comprendre l'actualité politique : élections, institutions, crises. Classés par pays et par mot-clé.",
                "Short, sourced articles to understand political news: elections, institutions, crises. Sorted by country and keyword."))
    arts = AR.ARTICLES
    for a in arts:
        bad = [t for t in a["tags"] if t not in AR_TAGS]
        if bad:
            raise SystemExit(f"Article {a['id']} : mots-clés inconnus {bad}")
    count = {t: sum(t in a["tags"] for a in arts) for t, _ in AR.TAGS}
    keys = sorted({a["country"] for a in arts}, key=lambda k: norm(_kname(r, k)))
    cards = []
    for a in arts:
        tg = " ".join(_art_tag_id(t) for t in a["tags"])
        q = norm(" ".join([a["title"][0], a["title"][1], a["summary"][0], a["summary"][1], _kname(R("fr"), a["country"]), _kname(R("en"), a["country"])] + [AR_TAGS[t][0] + " " + AR_TAGS[t][1] for t in a["tags"]]))
        chips = "".join(f'<span class="ar-tag">{e(r.t(AR_TAGS[t]))}</span>' for t in a["tags"])
        cards.append(f'<article class="ar-card" data-k="{a["country"]}" data-tags="{tg}" data-q="{e(q)}">'
                     f'<a class="ar-link" href="{_art_url(r, a)}">{_art_img(r, a, "ar-img", "(max-width: 700px) 100vw, 380px")}'
                     f'<div class="ar-body"><p class="ar-meta"><span class="ar-ctry">{_art_flag(a["country"])}{e(_kname(r, a["country"]))}</span><time datetime="{iso_of(a["date"][0]) or ""}">{e(r.t(a["date"]))}</time></p>'
                     f'<h2>{e(r.t(a["title"]))}</h2><p class="ar-sum">{e(r.t(a["summary"]))}</p><p class="ar-tags">{chips}</p></div></a></article>')
    pills = f'<button type="button" class="pill" data-tag-btn="all" aria-pressed="true">{r.t(("Tout", "All"))}</button>' + "".join(
        f'<button type="button" class="pill{" ar-zero" if not count[t] else ""}" data-tag-btn="{t}" aria-pressed="false">{e(r.t(lab))} <span class="ar-n">{count[t]}</span></button>' for t, lab in AR.TAGS)
    opts = f'<option value="all">{r.t(("Tous les pays", "All countries"))}</option>' + "".join(f'<option value="{k}">{e(_kname(r, k))}</option>' for k in keys)
    ld = [crumbs_ld([("Archè", home), (r.t(("Articles", "Articles")), path)]),
          {"@type": "CollectionPage", "name": title, "url": SITE + path, "inLanguage": lang, "publisher": PUBLISHER}]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, r.t(("Articles", "Articles")))]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / Articles</p>
    <h1 class="t">Articles</h1>
    <p class="lead">{r.t(("L'actualité politique expliquée en quelques minutes : chaque article est court, neutre et sourcé, et renvoie aux fiches pour aller plus loin.", "Political news explained in a few minutes: each article is short, neutral and sourced, and links to the profiles to find out more."))}</p>
  </div>
</div>
<main>
<section class="s cx-top"><div class="wrap">
  <div class="cx-ctl">
    <label class="vh" for="arq">{r.t(("Rechercher un article", "Search for an article"))}</label><input type="search" id="arq" autocomplete="off" placeholder="{r.t(("Rechercher : élection, présidentielle, vote…", "Search: election, president, voting…"))}">
    <label class="vh" for="arp">{r.t(("Pays", "Country"))}</label><select id="arp">{opts}</select>
  </div>
  <div class="cx-th" role="group" aria-label="{r.t(("Mots-clés", "Keywords"))}">{pills}</div>
  <p class="cx-count"><b id="ar-n">{len(arts)}</b> {r.t(("articles affichés", "articles shown")) if len(arts) > 1 else r.t(("article affiché", "article shown"))}</p>
  <p class="cx-empty ar-empty" hidden>{r.t(("Pas encore d'article pour ce choix. Essayez un autre mot-clé ou un autre pays.", "No article for this choice yet. Try another keyword or country."))}</p>
  <div class="ar-grid">{"".join(cards)}</div>
</div></section>
<section class="s"><div class="wrap"><p class="src">{r.t(("Articles rédigés par Archè à partir des fiches et des sources officielles citées en bas de chaque article. Archè ne soutient aucun parti et ne publie pas de sondages.", "Articles written by Archè from the profiles and the official sources listed at the end of each article. Archè supports no party and publishes no polls."))}</p></div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{ART_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


def _rich(t):
    """Texte échappé, en gardant seulement le gras <b>…</b> écrit dans les articles."""
    return e(t).replace("&lt;b&gt;", "<strong>").replace("&lt;/b&gt;", "</strong>")


def _art_blocks(r, a, blocks):
    """Blocs d'une section d'article : texte, frise, liste, encadré, photo, candidats, listes courtes."""
    out, lang = [], r.lang
    for b in blocks:
        k = b[0]
        if k == "p":
            out.append(f'<p class="ar-p">{_rich(r.t(b[1]))}</p>')
        elif k == "h3":
            out.append(f'<h3 class="sub">{e(r.t(b[1]))}</h3>')
        elif k == "box":
            out.append(f'<aside class="ar-box"><p class="eyebrow">{e(r.t(b[1]))}</p><p>{_rich(r.t(b[2]))}</p></aside>')
        elif k == "list":
            out.append('<ul class="ar-ul">' + "".join(f"<li>{_rich(r.t(x))}</li>" for x in b[1]) + "</ul>")
        elif k == "steps":
            out.append('<ol class="ar-steps">' + "".join(f'<li><span class="ar-d">{e(r.t(d))}</span><h3>{e(r.t(h))}</h3><p>{e(r.t(p))}</p></li>' for d, h, p in b[1]) + "</ol>")
        elif k == "hero":
            ph = a.get("photo") or {}
            if ph.get("src"):
                out.append(f'<figure class="ar-hero">{_art_img(r, a, "ar-hero-img", "(max-width: 900px) 100vw, 560px")}'
                           f'<figcaption>{e(r.t(ph["alt"]))}. {ui(r, "photo")}{" : " if lang == "fr" else ": "}<a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph["credit"])}</a>, {e(r.t(ph["lic"]) if isinstance(ph["lic"], tuple) else ph["lic"])}, via Wikimedia Commons.</figcaption></figure>')
        elif k == "links":
            out.append('<div class="ar-btns">' + "".join(f'<a class="btn" href="{r.url(kk)}">{e(r.t(lab))}</a>' for kk, lab in a.get("links", [])) + "</div>")
        elif k == "mini":
            out.append('<ul class="ar-mini">' + "".join(f"<li><b>{e(r.t(x[0]) if isinstance(x[0], tuple) else x[0])}</b><span>{e(r.t(x[1]))}</span>"
                                                       + (f'<a href="{e(x[2][1])}" target="_blank" rel="noopener">{e(r.t(x[2][0]))}</a>' if len(x) > 2 else "")
                                                       + "</li>" for x in b[1]) + "</ul>")
        elif k == "cands":
            cards = []
            for c in b[1]:
                ph = AR.CAND_PHOTOS.get(c.get("photo") or "")
                if ph:
                    fig = (f'<figure><img src="{e(ph["thumb"])}" alt="{e(c["name"])}" width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async"></figure>')
                    cr = f'<small class="cr">{ui(r, "photo")}{" : " if lang == "fr" else ": "}<a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph["artist"])}</a>, {e(r.t(ph["lic"]) if isinstance(ph["lic"], tuple) else ph["lic"])}</small>'
                else:
                    ini = "".join(w[0] for w in c["name"].replace("-", " ").split() if w[0].isupper())[:2]
                    fig, cr = f'<figure class="ar-ini" aria-hidden="true"><span>{e(ini)}</span></figure>', ""
                prog = "".join(f"<li>{e(r.t(x))}</li>" for x in c["prog"])
                links = "".join(f'<a class="btn" href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a>' for t, u in c["links"])
                src = ", ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a>' for t, u in c.get("src", []))
                cid = _slugify(c["name"])
                cards.append(f'<article class="cand2" id="{cid}">{fig}<div class="b"><span class="k">{e(r.t(c["party"]))}</span><h3>{e(c["name"])}</h3>'
                             f'<p class="st">{e(r.t(c["status"]))}</p>'
                             f'<div class="cols"><div><p class="ar-lab">{r.t(("Son parcours", "Background"))}</p><p>{e(r.t(c["was"]))}</p></div>'
                             f'<div><p class="ar-lab">{r.t(("Premières propositions", "First proposals"))}</p><ul>{prog}</ul></div></div>'
                             f'<div class="ar-btns">{links}</div>'
                             f'<p class="ar-csrc">Sources : {src}</p>{cr}</div></article>')
            names = "".join(f'<a href="#{_slugify(c["name"])}">{e(c["name"])}</a>' for c in b[1])
            out.append(f'<p class="ar-jump">{names}</p><div class="ar-cands">{"".join(cards)}</div>')
    return "".join(out)


def article_page(a, lang):
    r = R(lang)
    ro = R("en" if lang == "fr" else "fr")
    path, alt = _art_url(r, a), _art_url(ro, a)
    home = "/fr/" if lang == "fr" else "/"
    title = r.t(a["title"]) + " · Archè"
    desc = r.t(a["summary"])
    idx = r.url("articles")
    ph = a.get("photo") or {}
    tags = "".join(f'<a class="ar-tag" href="{idx}?tag={t}">{e(r.t(AR_TAGS[t]))}</a>' for t in a["tags"])
    consult = r.t(("Consultés le ", "Accessed on ")) + r.t(a["date"]) + "."
    secs, allsrc = [], []
    for s in a["sections"]:
        src = s.get("src", [])
        allsrc += [x for x in src if x not in allsrc]
        for blk in s["blocks"]:
            if blk[0] == "cands":
                for c in blk[1]:
                    allsrc += [x for x in c.get("src", []) if x not in allsrc]
        sl = (f'<p class="src">Sources : ' + ", ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a>' for t, u in src) + f". {consult}</p>") if src else ""
        inner = _art_blocks(r, a, s["blocks"])
        if s["id"] == "en-bref":
            inner = f'<div class="ar-intro">{inner}</div>'
        secs.append(f'<section class="s" id="{s["id"]}"><div class="wrap">\n  <h2 class="t">{e(r.t(s["t"]))}</h2>\n  {inner}\n  {sl}\n</div></section>\n')
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(lab))}</a></li>' for lab, u in allsrc)
    secs.append(f"""<section class="s" id="sources"><div class="wrap">
  <h2 class="t">Sources</h2>
  <ul class="ar-srcl">{srcs}</ul>
  <p class="ar-p">{r.t(("Article neutre rédigé par Archè : aucun parti soutenu, aucun sondage publié.", "Neutral article written by Archè: no party backed, no polls published."))}{r.t((" Les candidats sont présentés avec les mêmes rubriques et par ordre alphabétique.", " Candidates are presented under the same headings and in alphabetical order.")) if any(b[0] == "cands" for s_ in a["sections"] for b in s_["blocks"]) else ""}</p>
  <p><a href="{idx}">{r.t(("Tous les articles", "All articles"))}</a></p>
  <p class="src">{consult}</p>
</div></section>
""")
    toc = "".join(f'<a href="#{s["id"]}">{e(r.t(s["t"]))}</a>' for s in a["sections"]) + '<a href="#sources">Sources</a>'
    ld = [crumbs_ld([("Archè", home), ("Articles", idx), (r.t(a["title"]), path)]),
          {"@type": "Article", "headline": r.t(a["title"]), "description": desc, "inLanguage": lang, "dateModified": iso_of(a["date"][0]),
           "url": SITE + path, "publisher": PUBLISHER, **({"image": ph["src"]} if ph.get("src") else {}),
           "keywords": ", ".join(r.t(AR_TAGS[t]) for t in a["tags"])}]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, r.t(("Article", "Article")))]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / <a href="{idx}">Articles</a></p>
    <p class="ar-meta"><a class="ar-ctry" href="{r.url("maps") if a["country"] == "world" else r.url(a["country"])}">{_art_flag(a["country"])}{e(_kname(r, a["country"]))}</a><span>{r.t(("Vérifié le ", "Checked on "))}<time datetime="{iso_of(a["date"][0]) or ""}">{e(r.t(a["date"]))}</time></span></p>
    <h1 class="t ar-h1">{e(r.t(a["title"]))}</h1>
    <p class="lead">{e(desc)}</p>
    <p class="ar-tags">{tags}</p>
    <div class="tools">{upd_btn(r, "article-" + a["id"])}<button class="btn" type="button" data-print data-goatcounter-click="imprimer">{ui(r, 'print')}</button></div>
  </div>
</div>

<nav class="secnav" aria-label="Sections">
  <div class="wrap">{toc}</div>
</nav>

<main>
{"".join(secs)}</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Index de recherche de l'accueil (search-fr.json, search-en.json), chargé à la première frappe :
# pays et organisations, dirigeants, partis et notions de « Comprendre ».
# Format : [libellé, précision, adresse, type (0 fiche, 1 personne, 2 parti, 3 notion), texte de recherche en plus]
# ---------------------------------------------------------------------------
def _france_people_fr():
    page = (ROOT / "fr" / "france" / "index.html").read_text(encoding="utf-8")
    sec = page.split('id="gouvernent"', 1)[1].split("</section>", 1)[0]
    return [(html.unescape(a), html.unescape(b)) for a, b in _re.findall(r'<article class="person[^"]*">.*?<span class="k">(.*?)</span><h3>(.*?)</h3>', sec, _re.S)]


def search_index(lang):
    r = R(lang)
    out = []
    keys = ["france"] + list(C.COUNTRIES)
    for k in keys:
        d = C.FRANCE_EN if k == "france" else C.COUNTRIES[k]
        name = _kname(r, k)
        alias = C.SEARCH_ALIASES.get(k, "")
        other = d["name"][1] if lang == "fr" else d["name"][0]
        out.append([name, r.t(("Organisation", "Organisation")) if _is_org(k) else r.t(("Pays", "Country")), r.url(k), 0, norm(f"{other} {alias}")])
        if k == "france":
            ppl = _france_people_fr() if lang == "fr" else [(p["role"], p["name"]) for p in C.FRANCE_EN["gov"]["people"]]
            parties = [((X.FRANCE_PARTIES_FR.get(ab, n) if lang == "fr" else n), ab) for n, ab, *_ in C.FRANCE_EN["parties"]["list"]]
        else:
            ppl = [(r.t(p["role"]), r.t(p["name"])) for p in (d.get("gov") or {}).get("people", [])]
            parties = [(r.t(x[0]), r.t(x[1]) if isinstance(x[1], tuple) else x[1]) for x in (d.get("parties") or {}).get("list", [])]
        for role, pn in ppl:
            out.append([pn, f"{role} · {name}", r.url(k) + "#gouvernent", 1, ""])
        for pn, ab in parties:
            lab = pn if norm(pn) == norm(ab) else f"{pn} ({ab})"
            out.append([lab, r.t(("Parti", "Party")) + f" · {name}", r.url(k) + "#partis", 2, norm(ab)])
    notions, lex = understand_data()
    u = r.url("understand")
    for n in notions:
        out.append([r.t(n["t"]), r.t(("Comprendre", "Understand")), f"{u}#{n['id']}", 3, ""])
    for k, items in lex.items():
        for t, _ in items:
            out.append([r.t(t), r.t(("Comprendre", "Understand")) + f" · {_kname(r, k)}", f"{u}#lx-{k}-{_slugify(t[0])}", 3, ""])
    for n in ideo_notions()[0]:
        out.append([r.t(n["t"]), r.t(("Comprendre · idéologie", "Understand · ideology")), f"{u}#{n['id']}", 3, norm(n["t"][1] if r.lang == "fr" else n["t"][0])])
    seen, res = set(), []
    for x in out:
        key = (norm(x[0]), x[2])
        if key not in seen:
            seen.add(key)
            res.append(x)
    return res

# ---------------------------------------------------------------------------
# Mentions légales d'Archè (/fr/mentions-legales/, /legal-notice/)
# ---------------------------------------------------------------------------
# Mandats d'arrêt internationaux (/fr/mandats-d-arret/, /arrest-warrants/) : données dans c_mandats.py
# ---------------------------------------------------------------------------
import c_mandats as W  # noqa: E402
C.SLUGS.setdefault("warrants", ("mandats-d-arret", "arrest-warrants"))
_SIT = {s[0]: s for s in W.SITUATIONS}


def _aw_flag(r, p, cls=""):
    """Mention sous le portrait d'une personne visée par un mandat de la CPI encore en cours."""
    nm = p["name"] if isinstance(p["name"], str) else p["name"][1]
    wid = W.BADGE.get(nm)
    if not wid:
        return ""
    return (f'<p class="aw-flag {cls}"><span aria-hidden="true">🚨</span> <a href="{r.url("warrants")}#{wid}">'
            f'{r.t(("Mandat d’arrêt international en cours", "International arrest warrant outstanding"))}</a></p>')


def _aw_photo(r, nm):
    """Vignette et crédit d'une personne de la page Mandats (photos.json, clé = nom anglais)."""
    ph = PHOTOS.get(nm[1] if isinstance(nm, tuple) else nm)
    if not ph or not ph.get("thumb"):
        return "", ""
    alt = r.t(("Portrait de ", "Portrait of ")) + r.t(nm)
    img = f'<img class="aw-ph" src="{e(ph["thumb"].split("?")[0])}" alt="{e(alt)}" loading="lazy" width="{ph.get("w", 400)}" height="{ph.get("h", 500)}">'
    cr = f'<small class="cr aw-cr">{ui(r, "photo")}{" : " if r.lang == "fr" else ": "}<a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph.get("artist") or "Wikimedia Commons")}</a>, {e(ph.get("lic", ""))}, via Wikimedia Commons.</small>'
    return img, cr


def warrants_page(lang):
    r = R(lang)
    path = r.url("warrants")
    alt = r.other("warrants")
    title = r.t(("Mandats d'arrêt internationaux : qui est recherché par la Cour pénale internationale · Archè", "International arrest warrants: who is wanted by the International Criminal Court · Archè"))
    desc = r.t(("Les mandats d'arrêt publics de la Cour pénale internationale : les personnes recherchées, les charges, leur statut, les États tenus de les arrêter et ceux qui ne l'ont pas fait.",
                "The International Criminal Court's public arrest warrants: who is wanted, the charges, their status, the states bound to arrest them and those that did not."))
    home = "/fr/" if lang == "fr" else "/"
    fug = [w for w in W.WANTED if w[6] == "fug"]
    n_fug = len(fug)
    sep = " : " if lang == "fr" else ": "

    def kname(k):
        return _kname(r, k)

    def card(w):
        wid, nm, role, sit, d, ch, st, note, k = w
        stl = (r.t(("Décès signalé, procédure non close", "Reported dead, case not closed")), "dead") if st == "dead" else (r.t(("En fuite", "At large")), "fug")
        links = []
        if k:
            links.append(f'<a href="{r.url(k)}#gouvernent">{r.t(("Fiche ", ""))}{e(kname(k))}{r.t(("", " profile"))}</a>')
        if wid in W.ICC_URL:
            links.append(f'<a href="{e(W.ICC_URL[wid])}" target="_blank" rel="noopener">{r.t(("Le mandat sur le site de la CPI", "The warrant on the ICC website"))}</a>')
        nt = f'<p class="aw-note">{e(r.t(note))}</p>' if note else ""
        lk = f'<p class="aw-links">{" · ".join(links)}</p>' if links else ""
        ph, cr = _aw_photo(r, nm)
        return (f'<article class="card aw" id="{wid}"><div class="aw-top"><span class="aw-st {stl[1]}">{stl[0]}</span><time>{r.t(("Mandat du ", "Warrant of "))}{e(r.t(d))}</time></div>'
                f'<div class="aw-head">{ph}<div><h3>{e(r.t(nm))}</h3><p class="aw-role">{e(r.t(role))}</p></div></div><p><b>{r.t(("Charges", "Charges"))}{sep}</b>{e(r.t(ch))}</p>{nt}{lk}{cr}'
                f'<button type="button" class="cx-sh" data-cxs="{wid}" aria-label="{r.t(("Partager ce mandat", "Share this warrant"))}" title="{r.t(("Partager", "Share"))}">{CX_SHARE}</button></article>')

    groups = []
    for sid, sname, sk, sdesc in W.SITUATIONS:
        ws = [w for w in W.WANTED if w[3] == sid]
        if not ws:
            continue
        sl = f' <a class="aw-sk" href="{r.url(sk)}">{r.t(("Voir la fiche", "See the profile"))}</a>.' if sk else ""
        groups.append(f'<div class="aw-grp"><h3 class="sub">{e(r.t(sname))} <span class="aw-n">{len(ws)}</span></h3><p class="aw-sd">{e(r.t(sdesc))}{sl}</p>'
                      f'<div class="aw-list">{"".join(card(w) for w in ws)}</div></div>')
    def heldc(n, ro, s_, t):
        ph, cr = _aw_photo(r, n)
        u = W.ICC_HELD.get(n[1] if isinstance(n, tuple) else n)
        lk = f'<p class="aw-links"><a href="{e(u)}" target="_blank" rel="noopener">{r.t(("L\'affaire sur le site de la CPI", "The case on the ICC website"))}</a></p>' if u else ""
        return f'<div class="card aw-h"><span class="k">{e(r.t(_SIT[s_][1]))}</span><div class="aw-head">{ph}<div><h3>{e(r.t(n))}</h3><p class="aw-role">{e(r.t(ro))}</p></div></div><p>{e(r.t(t))}</p>{lk}{cr}</div>'
    held = "".join(heldc(*x) for x in W.HELD)
    na = "".join(f'<div class="card"><time>{e(r.t(d))}</time><h3>{(f"<a href={chr(34)}{r.url(k)}{chr(34)}>{e(r.t(c))}</a>") if k else e(r.t(c))}</h3><p>{e(r.t(t))}</p></div>' for d, c, k, t in W.NOT_ARRESTED)
    # carte
    cat = {k: "party" for k in _map_keys()}
    cat.update({k: "out" for k in W.NOT_PARTY})
    cat.update({k: "leaving" for k in W.LEAVING})
    cat.update({k: "withdrew" for k in W.WITHDREW})
    lab = {c: r.t(n) for c, n, _ in W.MAP_CATS}
    D = {k: [kname(k), r.url(k), cat[k], lab[cat[k]], ""] for k in _map_keys()}
    counts = {c: sum(1 for v in cat.values() if v == c) for c, *_ in W.MAP_CATS}
    col = {c: colr for c, _, colr in W.MAP_CATS}
    lg = "".join(f'<li><i style="background:{colr}"></i>{e(r.t(name))} <b>{counts[c]}</b></li>' for c, name, colr in W.MAP_CATS)
    data = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")
    srcs = " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(l))}</a>' for l, u in W.SOURCES)
    info = [
        (("Qu'est-ce qu'un mandat d'arrêt ?", "What is an arrest warrant?"), ("Une décision de juges qui ordonne d'arrêter une personne et de la remettre à la justice. La Cour pénale internationale en délivre quand il existe des « motifs raisonnables de croire » qu'une personne a commis un génocide, un crime contre l'humanité, un crime de guerre ou un crime d'agression.", "A decision by judges ordering that a person be arrested and handed over to justice. The International Criminal Court issues one when there are \"reasonable grounds to believe\" that a person committed genocide, crimes against humanity, war crimes or the crime of aggression.")),
        (("Un mandat n'est pas une condamnation", "A warrant is not a conviction"), ("Toute personne visée est présumée innocente. Les charges doivent encore être confirmées puis prouvées lors d'un procès, et la Cour ne juge personne en son absence.", "Everyone named is presumed innocent. The charges must still be confirmed and then proven at trial, and the Court tries no one in their absence.")),
        (("Qui doit arrêter ?", "Who must make the arrest?"), ("La Cour n'a pas de police. Elle dépend des 125 États parties au Statut de Rome, tenus d'arrêter les personnes visées qui se trouvent sur leur territoire. Les autres États n'y sont pas obligés.", "The Court has no police force. It relies on the 125 states parties to the Rome Statute, which must arrest wanted persons on their territory. Other states are under no such obligation.")),
        (("Une liste incomplète par nature", "An incomplete list by nature"), ("Certains mandats sont délivrés sous scellés, pour ne pas alerter la personne visée. Ils n'apparaissent ici qu'une fois rendus publics par la Cour.", "Some warrants are issued under seal so as not to alert the person concerned. They appear here only once the Court makes them public.")),
    ]
    infos = "".join(f'<div class="card"><h3>{e(r.t(a))}</h3><p>{e(r.t(b))}</p></div>' for a, b in info)
    toc = [("savoir", ("Ce qu'il faut savoir", "Key facts")), ("en-cours", ("Mandats en cours", "Outstanding warrants")), ("arretes", ("Personnes arrêtées", "People in custody")),
           ("carte", ("Qui doit arrêter", "Who must arrest")), ("sans-arrestation", ("Visites sans arrestation", "Visits without arrest")), ("autres", ("Autres mandats", "Other warrants")), ("sources", ("Sources", "Sources"))]
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=r.t(W.DATE))}</p>\n\n')
    o.append(header(r, "", alt, r.t(("Mandats d'arrêt", "Arrest warrants"))))
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(("Mandats d'arrêt internationaux", "International arrest warrants"))}</p>
    <h1 class="t">{r.t(("Mandats d'arrêt internationaux", "International arrest warrants"))}</h1>
    <p class="lead">{r.t((f"Les personnes visées par un mandat d'arrêt public de la Cour pénale internationale : {n_fug} sont aujourd'hui en fuite, dont un chef d'État en exercice et un chef de gouvernement. Pour chacune, les charges retenues par la Cour, son statut et les États tenus de l'arrêter.", f"People named in a public arrest warrant from the International Criminal Court: {n_fug} are currently at large, including a sitting head of state and a head of government. For each, the charges brought by the Court, their status and the states bound to arrest them."))}</p>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(("Sections de la page", "Page sections"))}"><div class="wrap">{"".join(f'<a href="#{a}">{e(r.t(b))}</a>' for a, b in toc)}</div></nav>
<main>
<section class="s" id="savoir"><div class="wrap">
  <h2 class="t">{r.t(("Ce qu'il faut savoir", "Key facts"))}</h2>
  <div class="grid2">{infos}</div>
  <div class="callout"><b>{r.t(("Présomption d'innocence.", "Presumption of innocence."))}</b> {r.t(("Archè reprend les charges telles que formulées par la Cour, sans les commenter. Les personnes visées et leurs gouvernements contestent souvent ces accusations ou la compétence de la Cour.", "Archè reports the charges as worded by the Court, without comment. Those named and their governments often dispute the accusations or the Court's jurisdiction."))}</div>
  <p class="src">{r.t(("Voir aussi la fiche ", "See also the "))}<a href="{r.url("icc")}">{r.t(("Cour pénale internationale", "International Criminal Court profile"))}</a>{r.t((" et la page ", " and the "))}<a href="{r.url("understand")}">{r.t(("Comprendre", "Understand page"))}</a>.</p>
</div></section>
<section class="s alt" id="en-cours"><div class="wrap">
  <h2 class="t">{r.t(("Mandats en cours", "Outstanding warrants"))}</h2>
  <p class="intro">{r.t((f"{n_fug} personnes visées par un mandat public de la Cour n'ont pas été arrêtées, classées par enquête. Les fonctions indiquées sont celles d'aujourd'hui ou, à défaut, celles exercées au moment des faits.", f"{n_fug} people named in a public Court warrant have not been arrested, grouped by investigation. Positions shown are current ones or, failing that, those held at the time."))}</p>
  {"".join(groups)}
</div></section>
<section class="s" id="arretes"><div class="wrap">
  <h2 class="t">{r.t(("Personnes arrêtées dont l'affaire est en cours", "People in custody whose case is ongoing"))}</h2>
  <p class="intro">{r.t(("Depuis 2002, la Cour a inculpé publiquement 76 personnes. Voici celles qui ont été arrêtées et dont le procès ou l'appel n'est pas terminé.", "Since 2002 the Court has publicly indicted 76 people. These are the ones who have been arrested and whose trial or appeal is not over."))}</p>
  <div class="grid3">{held}</div>
</div></section>
<section class="s alt" id="carte"><div class="wrap">
  <h2 class="t">{r.t(("Où ces mandats doivent être exécutés", "Where these warrants must be enforced"))}</h2>
  <p class="intro">{r.t(("Parmi les pays couverts par Archè, ceux qui sont tenus d'arrêter une personne visée si elle entre sur leur territoire.", "Among the countries covered by Archè, those bound to arrest a wanted person who enters their territory."))}</p>
  <div class="wmap tm" data-src="/map.svg?v={V}" data-label="{e(r.t(("Carte : États tenus d'exécuter les mandats de la CPI", "Map: states bound to enforce ICC warrants")))}" data-col='{e(json.dumps(col))}'>
    <div class="wmap-bar"><span class="wmap-lg">{r.t(("Gris clair : pays sans fiche", "Light grey: no profile yet"))}</span>
      {map_views(r)}</div>
    <div class="wmap-c"></div>
    <div class="wmap-tip" hidden></div>
    <script type="application/json">{data}</script>
  </div>
  <ul class="clean tm-lg">{lg}</ul>
  <p class="src">{r.t(("Sources", "Sources"))}{sep}<a href="{W.ICC_STATES}" target="_blank" rel="noopener">{r.t(("Wikipédia, États parties au Statut de Rome", "Wikipedia, states parties to the Rome Statute"))}</a>. {r.t(("Les talibans contestent l'adhésion de l'Afghanistan, qui reste juridiquement membre.", "The Taliban dispute Afghanistan's membership, which legally remains in force."))}</p>
</div></section>
<section class="s" id="sans-arrestation"><div class="wrap">
  <h2 class="t">{r.t(("Visites sans arrestation", "Visits without arrest"))}</h2>
  <p class="intro">{r.t(("Des personnes visées se sont rendues dans des États membres de la Cour sans y être arrêtées. La Cour peut alors constater un manquement et le signaler à l'Assemblée des États parties, mais elle n'a pas de moyen de sanction.", "Wanted persons have travelled to member states of the Court without being arrested. The Court can then find a failure to comply and report it to the Assembly of States Parties, but it has no means of sanction."))}</p>
  <div class="grid3">{na}</div>
  <p class="src">{r.t(("Sources", "Sources"))}{sep}<a href="{W.ICC_STATES}" target="_blank" rel="noopener">{r.t(("Wikipédia, États parties et retraits", "Wikipedia, states parties and withdrawals"))}</a>, <a href="{W.W_LIST}" target="_blank" rel="noopener">{r.t(("Wikipédia, personnes inculpées par la CPI", "Wikipedia, people indicted by the ICC"))}</a>.</p>
</div></section>
<section class="s alt" id="autres"><div class="wrap">
  <h2 class="t">{r.t(("Les autres mandats internationaux", "Other international warrants"))}</h2>
  <div class="grid2">
    <div class="card"><h3>{r.t(("Les mandats nationaux", "National warrants"))}</h3><p>{r.t(("Des juges nationaux peuvent aussi viser des dirigeants étrangers, au nom de la compétence universelle (c'est le cas en France, en Allemagne ou en Argentine). Ces mandats ne s'imposent qu'au pays qui les délivre ; ils ne figurent pas ici, faute de liste officielle complète.", "National judges can also target foreign leaders under universal jurisdiction (as in France, Germany or Argentina). Such warrants bind only the issuing country; they are not listed here, as no complete official list exists."))}</p></div>
    <div class="card"><h3>{r.t(("Les notices rouges d'Interpol", "Interpol red notices"))}</h3><p>{r.t(("Une notice rouge n'est pas un mandat : c'est une demande de localisation diffusée à la police des autres pays, à partir d'un mandat national. La plupart ne sont pas publiques, et Interpol refuse celles qui ont un caractère politique.", "A red notice is not a warrant: it is a request to locate a person, circulated to other countries' police on the basis of a national warrant. Most are not public, and Interpol refuses those of a political nature."))}</p></div>
  </div>
</div></section>
<section class="s" id="sources"><div class="wrap">
  <h2 class="t">{r.t(("Sources", "Sources"))}</h2>
  <p class="cx-src aw-srcs">{srcs}</p>
  <p class="src">{r.t(("Liste établie à partir des mandats publics de la Cour pénale internationale. Mise à jour le ", "List compiled from the International Criminal Court's public warrants. Updated on "))}{e(r.t(W.DATE))}.</p>
</div></section>
</main>
""")
    o.append(footer(r))
    share_js = ("document.addEventListener('click',function(ev){var b=ev.target.closest('[data-cxs]');if(!b)return;var url=location.origin+location.pathname+'#'+b.dataset.cxs;"
                "if(navigator.share&&matchMedia('(pointer: coarse)').matches){navigator.share({url:url}).catch(function(){});return}"
                "(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(function(){b.classList.add('done');b.dataset.msg=document.documentElement.lang==='en'?'Link copied':'Lien copié';setTimeout(function(){b.classList.remove('done')},2000)},function(){prompt(document.documentElement.lang==='en'?'Copy this link:':'Copiez ce lien :',url)})});"
                "if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t&&t.classList.contains('aw'))t.classList.add('hl')}")
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{MAPS_JS}</script>\n<script>{share_js}</script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
C.SLUGS.setdefault("legal", ("mentions-legales", "legal-notice"))
LEGAL_DATE = ("2 janvier 2027", "2 January 2027")
MAIL_A = '<a href="mailto:contact@archepedia.eu">contact@archepedia.eu</a>'


def _ext(href, txt):
    return f'<a href="{href}" target="_blank" rel="noopener">{txt}</a>'


LEGAL_FACTS = {"editeur": [(("Dénomination", "Name"), ("Nova Corporate, pôle Stoicism", "Nova Corporate, Stoicism division")),
                            (("Directeur de la publication", "Publication director"), ("Alvin Nowakowski", "Alvin Nowakowski")),
                            (("E-mail", "Email"), (MAIL_A, MAIL_A))],
               "hebergement": [(("Hébergeur", "Host"), ("GitHub, Inc. (GitHub Pages)", "GitHub, Inc. (GitHub Pages)")),
                               (("Adresse", "Address"), ("88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis", "88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States"))]}


def doc_sections(r, secs, facts=None):
    """Pages de texte (mentions légales, méthode) : un seul bloc, sections numérotées séparées par un filet, comme sur novacorporate.eu."""
    out = []
    for i, (sid, t_, paras) in enumerate(secs, 1):
        body = "".join(f"<p>{r.t(p_)}</p>" for p_ in paras)
        dl = ""
        if facts and facts.get(sid):
            dl = '<dl class="doc-facts">' + "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{r.t(v)}</dd></div>" for k, v in facts[sid]) + "</dl>"
        out.append(f'<section class="doc-s" id="{sid}"><span class="doc-n" aria-hidden="true">{i:02d}</span><div><h2>{e(r.t(t_))}</h2>{body}{dl}</div></section>\n')
    return f'<section class="s doc"><div class="wrap">\n{"".join(out)}</div></section>\n'


def legal_sections():
    nova = _ext("https://novacorporate.eu", "novacorporate.eu")
    return [
        ("editeur", ("Éditeur", "Publisher"), [
            (f"Archè, consultable à l'adresse archepedia.eu, est un site d'information sur la vie politique des pays et des grandes organisations internationales. Il est édité par <b>Nova Corporate</b>, au sein de son pôle Stoicism ({nova}).",
             f"Archè, available at archepedia.eu, is an information site about the political life of countries and major international organisations. It is published by <b>Nova Corporate</b>, through its Stoicism division ({nova})."),
        ]),
        ("hebergement", ("Hébergement", "Hosting"), [
            (f"Le site est hébergé par GitHub, Inc., via le service GitHub Pages ({_ext('https://github.com', 'github.com')}).",
             f"The site is hosted by GitHub, Inc., through GitHub Pages ({_ext('https://github.com', 'github.com')})."),
        ]),
        ("propriete", ("Propriété intellectuelle", "Intellectual property"), [
            ("Le nom Archè, son logo, la structure et la présentation des fiches, les textes rédigés, les hémicycles, cartes, graphiques et comparateurs, ainsi que le code du site, sont la propriété de Nova Corporate. Ils sont protégés par le droit d'auteur et le droit des marques.",
             "The Archè name, its logo, the structure and layout of the profiles, the written texts, the hemicycles, maps, charts and comparison tools, and the site's code are the property of Nova Corporate. They are protected by copyright and trademark law."),
            ("Vous pouvez citer et partager librement un lien vers une page d'Archè. Toute reproduction ou réutilisation d'une partie importante du site demande l'accord écrit préalable de Nova Corporate.",
             "You are free to quote Archè and share links to its pages. Reproducing or reusing a substantial part of the site requires Nova Corporate's prior written consent."),
        ]),
        ("faits", ("Faits, données et sources", "Facts, data and sources"), [
            ("Nova Corporate ne revendique aucun droit sur les faits eux-mêmes ni sur les données publiques réutilisées : résultats électoraux officiels, données ouvertes de l'Assemblée nationale et du Sénat (Licence Ouverte d'Etalab), textes officiels et autres sources. Les sources sont citées en bas de chaque section.",
             "Nova Corporate claims no rights over the facts themselves or the public data it reuses: official election results, open data from the French National Assembly and Senate (Etalab Open Licence), official texts and other sources. Sources are cited at the end of each section."),
            ("Les photographies (portraits et vues des villes) proviennent de Wikimedia Commons et sont utilisées selon leurs licences libres ou de réutilisation ; elles restent la propriété de leurs auteurs, crédités sous chaque photo avec leur licence. Le fond des cartes et du globe vient de Natural Earth (domaine public).",
             "Photographs (portraits and city views) come from Wikimedia Commons and are used under their free or reuse licences; they remain the property of their authors, credited under each photo with its licence. The base maps and the globe come from Natural Earth (public domain)."),
            (f"Les contours des villes utilisés pour comparer leurs superficies proviennent d'OpenStreetMap, © les contributeurs d'OpenStreetMap, sous licence ODbL ({_ext('https://www.openstreetmap.org/copyright', 'openstreetmap.org/copyright')}). Certaines données chiffrées des villes (superficie, population) viennent de Wikidata, publiée sous licence CC0.",
             f"The city outlines used to compare their areas come from OpenStreetMap, © OpenStreetMap contributors, under the ODbL licence ({_ext('https://www.openstreetmap.org/copyright', 'openstreetmap.org/copyright')}). Some city figures (area, population) come from Wikidata, published under the CC0 licence."),
        ]),
        ("neutralite", ("Neutralité et exactitude", "Neutrality and accuracy"), [
            ("Archè a un but uniquement informatif. Il ne soutient aucun parti, aucun candidat ni aucune position, et ne publie pas de sondages. Les fiches sont datées et sourcées, mais la vie politique évolue vite : malgré le soin apporté, une information peut être incomplète ou dépassée. Elle ne remplace pas les sources officielles.",
             "Archè is for information only. It supports no party, candidate or position, and does not publish opinion polls. Profiles are dated and sourced, but politics moves fast: despite our care, some information may be incomplete or out of date. It does not replace official sources."),
            ("Les cartes et classements (familles de régimes, orientation politique, indices) sont indicatifs ; ceux qui viennent d'organismes extérieurs, comme l'indice de démocratie, restent l'évaluation de ces organismes.",
             "Maps and groupings (families of government, political leaning, indices) are indicative; those taken from outside bodies, such as the Democracy Index, remain those bodies' assessments."),
            ("Les alertes (niveau orange, situation préoccupante ; niveau rouge, situation critique) signalent seulement qu'une fiche peut être rapidement dépassée. Elles ne portent aucun jugement sur un pays ou son régime et ne constituent pas un conseil aux voyageurs : avant un déplacement, consultez les conseils officiels de votre pays.",
             "Alerts (orange, concerning situation; red, critical situation) only indicate that a profile may quickly be overtaken by events. They pass no judgement on a country or its government and are not travel advice: before travelling, check your own government's official advice."),
        ]),
        ("propositions", ("Propositions de modification", "Suggested edits"), [
            ("Chaque section des fiches comporte un bouton « Proposer une modification ». Les propositions sont relues par Nova Corporate, qui reste seule juge de leur publication ; rien n'est publié automatiquement. En envoyant une proposition, vous acceptez que Nova Corporate s'en inspire librement pour corriger ou compléter le site, sans contrepartie.",
             "Each section of the profiles has a “Suggest an edit” button. Suggestions are reviewed by Nova Corporate, which alone decides whether to publish them; nothing is published automatically. By sending a suggestion, you agree that Nova Corporate may freely use it to correct or complete the site, without compensation."),
        ]),
        ("donnees", ("Données personnelles", "Personal data"), [
            ("Archè n'utilise aucun outil publicitaire et ne vous demande aucune donnée personnelle, à deux exceptions près, toutes deux facultatives, décrites plus bas.",
             "Archè uses no advertising tools and asks for no personal data, with two exceptions, both optional, described below."),
            (f"<b>Mesure d'audience.</b> Pour savoir combien de personnes consultent Archè et quelles pages les intéressent, Nova Corporate utilise <b>GoatCounter</b>, un service open source de mesure d'audience qui ne dépose aucun cookie et ne vous suit pas d'un site à l'autre. Il n'enregistre que des statistiques anonymes et agrégées : la page vue, les clics sur quelques boutons (par exemple « Imprimer » ou « Toutes les alertes »), le site d'origine, le navigateur, la taille d'écran et un pays approximatif. Votre adresse IP n'est pas conservée. Voir {_ext('https://www.goatcounter.com/help/privacy', 'goatcounter.com/help/privacy')}.",
             f"<b>Audience measurement.</b> To know how many people read Archè and which pages interest them, Nova Corporate uses <b>GoatCounter</b>, an open-source audience-measurement service that sets no cookies and does not track you across websites. It only records anonymous, aggregated statistics: the page viewed, clicks on a few buttons (for example “Print” or “All alerts”), the referring site, the browser, the screen size and an approximate country. Your IP address is not stored. See {_ext('https://www.goatcounter.com/help/privacy', 'goatcounter.com/help/privacy')}."),
            ("<b>Proposition de modification.</b> Si vous envoyez une proposition, nous enregistrons la page et la section concernées, votre texte, la source indiquée et, seulement si vous la donnez, votre adresse e-mail. Ces informations sont conservées chez Supabase et lues uniquement par les administrateurs de Nova Corporate, pour traiter votre proposition et, le cas échéant, vous répondre. Votre adresse n'est jamais publiée ni transmise. Les propositions sont conservées le temps de leur traitement, et au plus un an. Si l'envoi échoue, le formulaire vous propose votre propre messagerie : votre message est alors un e-mail ordinaire adressé à contact@archepedia.eu.",
             "<b>Suggested edits.</b> If you send a suggestion, we record the page and section concerned, your text, the source you give and, only if you provide it, your email address. This information is stored with Supabase and read only by Nova Corporate's administrators, to handle your suggestion and, where needed, reply to you. Your address is never published or passed on. Suggestions are kept while they are handled, and for one year at most. If sending fails, the form offers your own email app: your message is then an ordinary email to contact@archepedia.eu."),
            ("<b>Recherche de vos élus (France).</b> Le nom de commune ou le code postal que vous tapez est envoyé à l'API Découpage administratif de l'État (geo.api.gouv.fr), qui renvoie la commune correspondante. Rien n'est conservé par Nova Corporate.",
             "<b>Finding your representatives (France).</b> The town name or postcode you type is sent to the French government's administrative boundaries API (geo.api.gouv.fr), which returns the matching town. Nothing is kept by Nova Corporate."),
            ("Quand vous chargez une page, des données techniques comme votre adresse IP peuvent être traitées par l'hébergeur (GitHub), par Wikimedia, qui fournit les photographies, et par GoatCounter, pour la mesure d'audience décrite ci-dessus, afin de transmettre les fichiers à votre navigateur.",
             "When you load a page, technical data such as your IP address may be processed by the host (GitHub), by Wikimedia, which serves the photographs, and by GoatCounter, for the audience measurement described above, in order to deliver the files to your browser."),
            (f"Conformément au Règlement général sur la protection des données (UE) 2016/679 et à la loi Informatique et Libertés, vous disposez d'un droit d'accès, de rectification, d'effacement et de portabilité de vos données, ainsi que d'un droit d'opposition et de limitation du traitement. Écrivez à {MAIL_A}. Vous pouvez aussi saisir la CNIL ({_ext('https://www.cnil.fr', 'cnil.fr')}).",
             f"Under the General Data Protection Regulation (EU) 2016/679 and the French Data Protection Act, you have the right to access, correct, erase and port your data, and to object to or restrict its processing. Write to {MAIL_A}. You can also complain to the CNIL, the French data protection authority ({_ext('https://www.cnil.fr', 'cnil.fr')})."),
        ]),
        ("cookies", ("Cookies et stockage local", "Cookies and local storage"), [
            ("Archè ne dépose aucun cookie, y compris pour la mesure d'audience. Il enregistre seulement, dans le stockage local de votre navigateur, deux préférences : la langue que vous avez choisie (français ou anglais) et l'affichage clair ou sombre, si vous l'avez changé. Ces préférences ne quittent jamais votre appareil ; vous pouvez les effacer à tout moment depuis les réglages de votre navigateur.",
             "Archè sets no cookies, including for audience measurement. It only stores two preferences in your browser's local storage: the language you chose (French or English) and light or dark display, if you changed it. These preferences never leave your device; you can clear them at any time in your browser settings."),
        ]),
        ("liens", ("Liens et responsabilité", "Links and liability"), [
            ("Archè renvoie vers de nombreux sites extérieurs (sources officielles, presse, encyclopédies). Nova Corporate n'a aucun contrôle sur ces sites et n'est pas responsable de leur contenu.",
             "Archè links to many outside sites (official sources, press, encyclopedias). Nova Corporate has no control over these sites and is not responsible for their content."),
            ("Nova Corporate veille à fournir des informations exactes et à jour, mais ne peut garantir qu'elles soient complètes, exemptes d'erreurs ou disponibles en permanence, et ne saurait être tenue responsable des dommages résultant de l'utilisation du site.",
             "Nova Corporate takes care to provide accurate and up-to-date information, but cannot guarantee that it is complete, error-free or always available, and cannot be held liable for damage resulting from the use of the site."),
        ]),
        ("droit", ("Droit applicable et contact", "Governing law and contact"), [
            (f"Ces mentions légales sont régies par le droit français. En cas de litige, et à défaut de solution amiable, les tribunaux français sont seuls compétents. Pour toute question : {MAIL_A}.",
             f"This legal notice is governed by French law. In the event of a dispute, and failing an amicable solution, the French courts have sole jurisdiction. For any question: {MAIL_A}."),
        ]),
    ]


# ---------------------------------------------------------------------------
# Dirigeants du monde (/fr/dirigeants-du-monde/, /world-leaders/) : tiré des chiffres clés de chaque fiche pays,
# donc toujours à jour avec les fiches. Seuls quelques cas particuliers sont réglés ici.
# ---------------------------------------------------------------------------
C.SLUGS.setdefault("leaders", ("dirigeants-du-monde", "world-leaders"))
_LKEY = re.compile(r"^(Coprésident|Chef|Cheffe|Chefs|Président|Présidente|Premier ministre|Première ministre|Roi|Reine|Sultan|Empereur|Émir|Guide suprême|Taoiseach|Chancelier|Secrétaire général|Premier secrétaire|Gouvernement|Gouvernorat|Présidence|Vice-président et Premier|Prince héritier)")
_LNOT = re.compile(r"(Vice-président$|Vice-présidente|Vice-présidence|opposition|renversé|Ancien|forces|depuis 2016|Chambre|Assemblée|Parlement)")
_LDROP = {"switzerland": {"Gouvernement"}, "south-africa": {"Gouvernement"}, "brunei": {"Premier ministre"}}
_LFEM = re.compile(r"^(Coprésidente|Cheffe|Présidente|Première|Reine)")
_LPRE = re.compile(r"^(Le roi |La reine |Le prince |Le grand-duc |Le pape |Capitaine |Colonel |Général |Sœur |Sultan )")


def _cdata(k):
    return C.FRANCE if k == "france" else C.COUNTRIES[k]


def leaders_of(k):
    out = []
    for f in _cdata(k).get("facts", []):
        key = f[0][0]
        if not _LKEY.search(key) or _LNOT.search(key) or key in _LDROP.get(k, ()):
            continue
        out.append({"k": f[0], "name": f[1], "d": f[2] if len(f) > 2 else ("", "")})
    return out


def _lclean(n):
    return _LPRE.sub("", re.sub(r"\s*\(.*?\)", "", n)).split(",")[0].strip()


def _lphoto(k, name):
    """Photo d'un dirigeant : celle de sa fiche (rubrique « Qui gouverne »), sinon photos.json par son nom."""
    n = _lclean(name[1])
    for p in (_cdata(k).get("gov") or {}).get("people", []):
        pn = p["name"][1] if isinstance(p["name"], tuple) else p["name"]
        if p.get("photo") and (pn == n or n in pn or pn in n):
            ph = PHOTOS.get(p["photo"])
            if ph and ph.get("thumb"):
                return ph, pn
    if not _LPIDX:
        for kk in list(C.COUNTRIES) + ["france"]:
            for p in (_cdata(kk).get("gov") or {}).get("people", []):
                pn = p["name"][1] if isinstance(p["name"], tuple) else p["name"]
                if p.get("photo"):
                    _LPIDX.setdefault(pn, p["photo"])
        _LPIDX.update({"Emmanuel Macron": "_macron", "Sébastien Lecornu": "_lecornu"})
    key = _LPIDX.get(n) or next((v for pn, v in _LPIDX.items() if len(n) > 6 and (n in pn or pn in n)), n)
    ph = PHOTOS.get(key)
    return (ph, n) if ph and ph.get("thumb") else (None, n)


_LPIDX = {}
import c_dirigeants as DR  # noqa: E402
_LGOV = re.compile(r"^(Premier ministre|Première ministre|Chancelier|Président du gouvernement|Président du Conseil|Présidente du Conseil|Taoiseach|Chef du gouvernement|Cheffe du gouvernement|Gouvernement$|Vice-président et Premier ministre|Prince héritier)")


def _lrole(k, key, reg, has_gov):
    """Rôle et attributions d'une fonction : précision propre au pays, sinon modèle selon le type de fonction et le régime."""
    if (k, key) in DR.OVR:
        return DR.OVR[(k, key)]
    if _LGOV.search(key):
        typ = "gov"
    elif "et du gouvernement" in key or (not has_gov and reg in ("rep_pres", "mil", "mon_abs")):
        typ = "both"
    else:
        typ = "state"
    return DR.ROLE.get((typ, reg)) or DR.ROLE.get((typ, "rep_parl"), ("", ""))


def _lwoman(k, name, key):
    if _LFEM.search(key) or name.startswith("Sœur ") or _lclean(name) in ("Borjana Krišto",):
        return True
    n = _lclean(name)
    return any(n and n in w for ws in K.WOMEN.values() for w in ws.values())


def _ld_card(r, k, credits, regime_of=None, rlabel=None):
    """Carte d'un pays (dirigeants, régime, couleur politique, cohabitation), pour Dirigeants du monde et les pages d'élection."""
    regime_of = regime_of or {kk: cat for cat, ks in K.REGIME.items() for kk in ks}
    rlabel = rlabel or {c: lab for c, lab, _ in K.REGIME_CATS}
    ls = leaders_of(k)
    d = _cdata(k)
    cname = r.t(d["name"])
    flag = "".join(f'<span style="background:{c}"></span>' for c in d["flag"][:3])
    rows, women, seen, words = [], False, set(), [cname]
    n_lead = n_fem = 0
    for x in ls:
        nm = r.t(x["name"])
        w = _lwoman(k, x["name"][0], x["k"][0])
        women = women or w
        key_ = _lclean(x["name"][1])
        if key_ not in seen:
            n_lead += 1
            n_fem += w
            seen.add(key_)
        ph, pn = _lphoto(k, x["name"])
        if ph:
            credits[pn] = ph
            av = f'<img src="{e(ph["thumb"].split("?")[0])}" alt="" loading="lazy" width="44" height="44">'
        else:
            ini = "".join(p[0] for p in _lclean(nm).replace("-", " ").split()[:2] if p[:1].isalpha()).upper() or "·"
            av = f'<span class="ld-ini" aria-hidden="true">{e(ini)}</span>'
        words += [nm, r.t(x["k"])]
        dd = f'<small>{e(r.t(x["d"]))}</small>' if r.t(x["d"]) else ""
        role = _lrole(k, x["k"][0], regime_of.get(k, ""), any(_LGOV.search(y["k"][0]) for y in ls))
        if r.t(role):
            dd += f'<small class="ld-role">{e(r.t(role))}</small>'
        wid = W.BADGE.get(_lclean(x["name"][1]))
        aw = (f'<a class="ld-aw" href="{r.url("warrants")}#{wid}" title="{r.t(("Mandat d’arrêt international en cours", "International arrest warrant outstanding"))}">'
              f'<span aria-hidden="true">🚨</span><span class="vh">{r.t(("Mandat d’arrêt international en cours", "International arrest warrant outstanding"))}</span></a> ') if wid else ""
        rows.append(f'<li>{av}<div><span class="k">{e(r.t(x["k"]))}</span><b>{aw}{e(nm)}</b>{dd}</div></li>')
    reg = regime_of.get(k, "")
    rl = f'<span class="ld-reg">{e(r.t(rlabel[reg]))}</span>' if reg else ""
    oc = K.ORIENT.get(k)
    if oc:
        cat = next(c for c in K.ORIENT_CATS if c[0] == oc[0])
        who = oc[1] if r.lang == "fr" else _orient_en(oc[1])
        rl += (f'<span class="ld-pol"><i style="background:{cat[2]}" aria-hidden="true"></i>{r.t(("Couleur politique", "Political colour"))}{r.t((" : ", ": "))}<b>{e(r.t(cat[1]))}</b> · {e(who)}</span>')
    if k in DR.COHAB:
        yes, cf, ce = DR.COHAB[k]
        rl += f'<span class="ld-coh{" on" if yes else ""}">{r.t(("Cohabitation", "Cohabitation"))}{r.t((" : ", ": "))}<b>{r.t(("oui", "yes") if yes else ("non", "no"))}</b> · {e(r.t((cf, ce)))}</span>'
    elif reg:
        why = DR.NO_COHAB_OVR.get(k) or DR.NO_COHAB.get(reg)
        if why:
            rl += f'<span class="ld-coh">{r.t(("Cohabitation", "Cohabitation"))}{r.t((" : ", ": "))}<b>{r.t(("sans objet", "not applicable"))}</b> · {e(r.t(why))}</span>'
    cid = C.SLUGS[k][0 if r.lang == "fr" else 1] if k in C.SLUGS else k
    shb = f'<button type="button" class="cx-sh" data-cxs="{cid}" aria-label="{r.t(("Partager", "Share"))} : {e(cname)}" title="{r.t(("Partager", "Share"))}">{CX_SHARE}</button>'
    html_ = (f'<article class="ld" id="{cid}" data-g="{reg}" data-w="{int(women)}" data-s="{e(" ".join(words).lower())}">'
                  f'<header><span class="flag" aria-hidden="true">{flag}</span><a href="{r.url(k)}#gouvernent">{e(cname)}</a>{shb}</header>'
                  f'{rl}<ul>{"".join(rows)}</ul></article>')
    return html_, n_lead, n_fem


def leaders_page(lang):
    r = R(lang)
    path = r.url("leaders")
    alt = r.other("leaders")
    name = r.t(("Dirigeants du monde", "World leaders"))
    title = r.t(("Dirigeants du monde : qui dirige chaque pays · Archè", "World leaders: who leads each country · Archè"))
    desc = r.t(("Les chefs d'État et de gouvernement de tous les pays présentés sur Archè : fonction, date d'entrée en fonction, régime. Filtrer par région, régime ou femmes au pouvoir.",
                "The heads of state and government of every country covered by Archè: office, date in office, system. Filter by region, system or women in power."))
    home = "/fr/" if lang == "fr" else "/"
    regime_of = {k: cat for cat, ks in K.REGIME.items() for k in ks}
    rlabel = {c: lab for c, lab, _ in K.REGIME_CATS}
    credits, n_lead, n_fem, sections, opts_reg = {}, 0, 0, [], []
    n_country = 0
    for gi, (gname, ks) in enumerate(C.GROUPS[:5]):
        cards_ = []
        for k in ks:
            if not leaders_of(k):
                continue
            n_country += 1
            h_, nl, nf = _ld_card(r, k, credits, regime_of, rlabel)
            n_lead += nl
            n_fem += nf
            cards_.append(h_)
        if cards_:
            opts_reg.append(f'<option value="{gi}">{e(r.t(gname))}</option>')
            sid = re.sub(r"[^a-z]+", "-", unicodedata.normalize("NFD", r.t(gname).lower()).encode("ascii", "ignore").decode()).strip("-").replace("-et-", "-")
            sections.append(f'<section class="ld-sec" id="{sid}" data-r="{gi}"><h2 class="sub">{e(r.t(gname))} <span class="aw-n">{len(cards_)}</span></h2><div class="ld-grid">{"".join(cards_)}</div></section>')
    n_mon = sum(1 for c in ("mon_parl", "mon_abs") for k in K.REGIME.get(c, []))
    opts_g = "".join(f'<option value="{c}">{e(r.t(lab))}</option>' for c, lab, _ in K.REGIME_CATS)
    cred = "".join(f'<li>{e(n)} : <a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph.get("artist") or "Wikimedia Commons")}</a>, {e(ph.get("lic", ""))}</li>' for n, ph in sorted(credits.items()))
    stat = lambda v, l: f'<div><dt>{e(r.t(l))}</dt><dd>{v}</dd></div>'
    ld = [{"@type": "CollectionPage", "url": SITE + path, "name": name, "description": desc, "inLanguage": lang, "publisher": PUBLISHER},
          crumbs_ld([("Archè", home), (name, path)])]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, name)]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(name)}</p>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{r.t(("Qui dirige chaque pays présenté sur Archè : le chef de l'État, le chef du gouvernement et, quand le pouvoir est ailleurs, celui qui le détient réellement. Les informations viennent des fiches pays, vérifiées et sourcées ; elles se mettent à jour avec elles.",
                          "Who leads each country covered by Archè: the head of state, the head of government and, where power lies elsewhere, whoever actually holds it. The information comes from the country profiles, checked and sourced, and updates with them."))}</p>
    <dl class="facts ld-stats">{stat(n_country, ("Pays", "Countries"))}{stat(n_lead, ("Dirigeants", "Leaders"))}{stat(n_fem, ("Femmes", "Women"))}{stat(n_mon, ("Monarchies", "Monarchies"))}</dl>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  <form class="ld-f" role="search" onsubmit="return false">
    <label class="ld-q"><input type="search" id="ld-q" aria-label="{r.t(("Rechercher un pays ou un dirigeant", "Search for a country or leader"))}" placeholder="{r.t(("Un pays, un nom, une fonction…", "A country, a name, an office…"))}" autocomplete="off"></label>
    <select id="ld-r" aria-label="{r.t(("Région", "Region"))}"><option value="">{r.t(("Toutes les régions", "All regions"))}</option>{"".join(opts_reg)}</select>
    <select id="ld-g" aria-label="{r.t(("Régime", "System"))}"><option value="">{r.t(("Tous les régimes", "All systems"))}</option>{opts_g}</select>
    <label class="ld-w"><input type="checkbox" id="ld-w"> {r.t(("Femmes au pouvoir", "Women in power"))}</label>
  </form>
  <p class="ld-n" id="ld-n" aria-live="polite"></p>
  {"".join(sections)}
  <p class="ld-empty" id="ld-empty" hidden>{r.t(("Aucun pays ne correspond à ces critères.", "No country matches these filters."))}</p>
  <div class="callout"><b>{r.t(("À savoir.", "Good to know."))}</b> {r.t(("Le régime indiqué est le classement indicatif de la page ", "The system shown is the indicative grouping from the "))}<a href="{r.url("maps")}#regime">{r.t(("Vu sur les cartes", "Seen on the map"))}</a>{r.t((". Pour les détails, les dates exactes et les sources, ouvrez la fiche du pays.", " page. For details, exact dates and sources, open the country profile."))}</div>
  {f'<details class="ld-cr"><summary>{r.t(("Crédits photo", "Photo credits"))}</summary><p>{r.t(("Portraits issus de Wikimedia Commons, sous licences libres :", "Portraits from Wikimedia Commons, under free licences:"))}</p><ul>{cred}</ul></details>' if cred else ''}
</div></section>
</main>
""")
    lbl = r.t(("{n} pays affichés sur {t}", "{n} of {t} countries shown"))
    o.append("<script>(function(){var q=document.getElementById('ld-q'),rg=document.getElementById('ld-r'),g=document.getElementById('ld-g'),w=document.getElementById('ld-w'),n=document.getElementById('ld-n'),em=document.getElementById('ld-empty');"
             "var all=[].slice.call(document.querySelectorAll('.ld')),secs=[].slice.call(document.querySelectorAll('.ld-sec'));"
             "function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')}"
             "all.forEach(function(a){a._s=norm(a.dataset.s)});"
             "function run(){var v=norm(q.value.trim()),c=0;secs.forEach(function(s){var sh=0,okR=!rg.value||rg.value===s.dataset.r;"
             "[].forEach.call(s.querySelectorAll('.ld'),function(a){var ok=okR&&(!v||a._s.indexOf(v)>-1)&&(!g.value||a.dataset.g===g.value)&&(!w.checked||a.dataset.w==='1');a.hidden=!ok;if(ok){sh++;c++}});s.hidden=!sh});"
             f"em.hidden=c>0;n.textContent=(q.value||rg.value||g.value||w.checked)?{json.dumps(lbl)}.replace('{{n}}',c).replace('{{t}}',all.length):''}}"
             "[q,rg,g,w].forEach(function(x){x.addEventListener(x===q?'input':'change',run)});"
             "var h=new URLSearchParams(location.search);if(h.get('q')){q.value=h.get('q');run()}})()</script>\n")
    o.append("<script>document.addEventListener('click',function(ev){var b=ev.target.closest('[data-cxs]');if(!b)return;var url=location.origin+location.pathname+'#'+b.dataset.cxs;"
             "if(navigator.share&&matchMedia('(pointer: coarse)').matches){navigator.share({url:url}).catch(function(){});return}"
             "(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(function(){b.classList.add('done');b.dataset.msg=document.documentElement.lang==='en'?'Link copied':'Lien copié';setTimeout(function(){b.classList.remove('done')},2000)},function(){prompt(document.documentElement.lang==='en'?'Copy this link:':'Copiez ce lien :',url)})});"
             "if(location.hash){var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t&&t.classList.contains('ld'))t.classList.add('hl')}</script>\n")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Prochaines élections (/fr/prochaines-elections/, /upcoming-elections/) et une page par pays
# (/fr/prochaines-elections/<pays>/) : tirées des rubriques « À venir » des fiches ; heures dans c_elections.py.
# ---------------------------------------------------------------------------
import c_elections as EL  # noqa: E402
import datetime as _dt  # noqa: E402
C.SLUGS.setdefault("elections", ("prochaines-elections", "upcoming-elections"))
_EL_LOCAL_EN = re.compile(r"(local|municipal|regional|provincial|governor|departmental|inauguration|by-election|partial|primar|Council for|State of|Popular votes|possible|^European elections$)", re.I)
_DAYS = (("lundi", "Monday"), ("mardi", "Tuesday"), ("mercredi", "Wednesday"), ("jeudi", "Thursday"), ("vendredi", "Friday"), ("samedi", "Saturday"), ("dimanche", "Sunday"))
_MOIS = (("janvier", "January"), ("février", "February"), ("mars", "March"), ("avril", "April"), ("mai", "May"), ("juin", "June"), ("juillet", "July"),
         ("août", "August"), ("septembre", "September"), ("octobre", "October"), ("novembre", "November"), ("décembre", "December"))


def election_items(r, years=2):
    """Élections nationales à venir dans les pays d'Archè, des deux prochaines années civiles au plus pour les dates approximatives."""
    countries = {k for _g, ks in C.GROUPS[:5] for k in ks}
    rf = R("fr")
    fr_h = {(x["k"], x["key"]): x["h"] for x in calendar_items(rf)}
    out = []
    for x in calendar_items(r):
        if not x["el"] or x["k"] not in countries:
            continue
        h_fr = fr_h.get((x["k"], x["key"]), x["h"])
        if EL.LOCAL.search(h_fr) or _EL_LOCAL_EN.search(x["h"]):
            continue
        y, m, dd = x["key"]
        exact = 1 <= m <= 12 and dd > 0 and not re.search(r"plus tard|by|au |before|avant", x["d"], re.I)
        if not exact and y > TODAY[0] + years:
            continue
        iso = f"{y:04d}-{m:02d}-{dd:02d}" if exact else ""
        hrs = EL.HOURS.get((x["k"], iso)) if exact else None
        out.append(dict(x, exact=exact, iso=iso, hrs=hrs))
    return out


def _el_when(r, x):
    """Date en toutes lettres, cible du compte à rebours (ISO avec fuseau) et heure de fermeture."""
    if not x["exact"]:
        return x["d"], "", ""
    y, m, dd = x["key"]
    wd = _dt.date(y, m, dd).weekday()
    day = r.t(_DAYS[wd])
    txt = (f"{day.capitalize()} {1 if False else dd}{'er' if dd == 1 else ''} {r.t(_MOIS[m - 1])} {y}" if r.lang == "fr"
           else f"{day}, {dd} {r.t(_MOIS[m - 1])} {y}")
    tz, op, cl = (x["hrs"] or (None, None, None))[:3]
    tz = tz or "+00:00"
    start = f"{x['iso']}T{op or '00:00'}:00{tz}"
    end = f"{x['iso']}T{cl}:00{tz}" if cl else ""
    return txt, start, end


def _el_hours(r, x, long=False):
    if not x["hrs"]:
        return ""
    tz, op, cl, note, _src = x["hrs"]
    utc = "UTC" + (tz[0] + str(int(tz[1:3])) if tz != "+00:00" else "")
    if op and cl:
        hh = lambda t: (f"{int(t[:2])} h" + (f" {t[3:]}" if t[3:] != "00" else "")) if r.lang == "fr" else t
        s_ = r.t((f"Bureaux de vote ouverts de {hh(op)} à {hh(cl)}, heure locale ({utc})", f"Polls open {op}–{cl} local time ({utc})"))
    else:
        s_ = ""
    if long and note:
        s_ = (s_ + ". " if s_ else "") + r.t(note)
    return s_


def _el_flag(x):
    k = x["k"]
    if k in FLAG_ISO:
        return f'<img src="/img/flags/{FLAG_ISO[k]}.svg" alt="" width="28" height="20" loading="lazy">'
    return '<span class="flag">' + "".join(f'<span style="background:{c}"></span>' for c in x["flag"][:3]) + "</span>"


def _el_url(r, k):
    return r.url("elections") + C.SLUGS[k][r.i] + "/" if k != "france" else r.url("elections") + "france/"


def _el_cd(r, start, end, big=False):
    if not start:
        return ""
    if big:
        units = (("j", "days", "jours"), ("h", "hours", "heures"), ("m", "minutes", "minutes"), ("s", "seconds", "secondes"))
        boxes = "".join(f'<div><b data-u="{u}">–</b><span>{r.t((fr, en))}</span></div>' for u, en, fr in units)
        return f'<div class="el-cd big" data-t="{start}" data-e="{end}" aria-live="off"><div class="el-boxes">{boxes}</div><p class="el-st" hidden></p></div>'
    return f'<p class="el-cd" data-t="{start}" data-e="{end}"><span class="el-in">–</span><span class="el-st" hidden></span></p>'


def _el_js(r):
    L = {"fr": ("dans ", " j ", " h ", " min", "Bureaux de vote ouverts", "Scrutin en cours", "Scrutin terminé : résultats à suivre sur la fiche"),
         "en": ("in ", "d ", "h ", "min", "Polls are open", "Voting under way", "Voting has ended: follow the results on the profile")}[r.lang]
    return ("<script>(function(){var L=" + json.dumps(L, ensure_ascii=False) + ";var els=[].slice.call(document.querySelectorAll('.el-cd'));if(!els.length)return;"
            "function tick(){var now=Date.now();els.forEach(function(el){var t=Date.parse(el.dataset.t),e=el.dataset.e?Date.parse(el.dataset.e):t+864e5,d=t-now,st=el.querySelector('.el-st');"
            "if(d<=0){var box=el.querySelector('.el-boxes'),inn=el.querySelector('.el-in');if(box)box.hidden=true;if(inn)inn.hidden=true;st.hidden=false;"
            "st.textContent=now<e?(el.dataset.e?L[4]:L[5]):L[6];el.classList.add(now<e?'live':'over');return}"
            "var s=Math.floor(d/1e3),dd=Math.floor(s/86400),hh=Math.floor(s%86400/3600),mm=Math.floor(s%3600/60),ss=s%60;"
            "if(el.classList.contains('big')){var v={j:dd,h:hh,m:mm,s:ss};[].forEach.call(el.querySelectorAll('[data-u]'),function(b){b.textContent=(b.dataset.u==='j'?v.j:('0'+v[b.dataset.u]).slice(-2))})}"
            "else el.querySelector('.el-in').textContent=L[0]+(dd?dd+L[1]:'')+hh+L[2]+('0'+mm).slice(-2)+L[3]})}"
            "tick();setInterval(tick,1000)})()</script>\n")


def _el_square(r, x, feat=False):
    when, start, end = _el_when(r, x)
    hrs = _el_hours(r, x)
    tag = f'<span class="el-tag">{r.t(("Prochain scrutin", "Next vote"))}</span>' if feat else ""
    return (f'<article class="el-sq{" feat" if feat else ""}{" hot" if x["hot"] else ""}">{tag}'
            f'<header>{_el_flag(x)}<span>{e(x["name"])}</span></header>'
            f'<h3>{e(x["h"])}</h3><p class="el-date">{e(when)}</p>{f"<p class=el-hrs>{e(hrs)}</p>" if hrs else ""}'
            f'{_el_cd(r, start, end) if start else "<p class=el-tbc>" + r.t(("Date à préciser", "Date to be confirmed")) + "</p>"}'
            f'<a class="btn el-more" href="{_el_url(r, x["k"])}">{r.t(("En apprendre plus", "Learn more"))}</a></article>')


def elections_page(lang):
    r = R(lang)
    path = r.url("elections")
    alt = r.other("elections")
    name = r.t(("Prochaines élections", "Upcoming elections"))
    title = r.t(("Prochaines élections dans le monde : dates, horaires et compte à rebours · Archè", "Upcoming elections around the world: dates, polling hours and countdown · Archè"))
    desc = r.t(("Les prochaines élections nationales dans les pays d'Archè : date, heures d'ouverture des bureaux, compte à rebours et, pour chacune, ce qui est en jeu et comment on vote.",
                "The next national elections in the countries covered by Archè: date, polling hours, countdown and, for each one, what is at stake and how the vote works."))
    home = "/fr/" if lang == "fr" else "/"
    items = election_items(r)
    fixed = [x for x in items if x["exact"]]
    approx = [x for x in items if not x["exact"]]
    n_countries = len({x["k"] for x in items})
    first = fixed[0] if fixed else None
    sq_fixed = "".join(_el_square(r, x, feat=(i == 0)) for i, x in enumerate(fixed))
    sq_approx = "".join(_el_square(r, x) for x in approx)
    stat = lambda v, l, s="": f'<div><dt>{e(r.t(l))}</dt><dd>{v}{f"<small>{s}</small>" if s else ""}</dd></div>'
    nxt = stat(e(first["name"]), ("Prochain scrutin", "Next vote"), e(_el_when(r, first)[0])) if first else ""
    ld = [{"@type": "CollectionPage", "url": SITE + path, "name": name, "description": desc, "inLanguage": lang, "publisher": PUBLISHER},
          crumbs_ld([("Archè", home), (name, path)])]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, name)]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="logo"><span class="brand">{ARCHE_MARK}<b>Arch<em>è</em></b></span><span class="by">{r.t(("Prochaines élections", "Upcoming elections"))}</span></p>
    <h1 class="t">{r.t(("Les prochains rendez-vous des électeurs.", "Where voters go next."))}</h1>
    <p class="lead">{r.t(("Les prochaines élections nationales dans les pays présentés sur Archè : la date, les heures d'ouverture des bureaux de vote quand elles sont connues, un compte à rebours et, pour chacune, une page qui explique ce qui est en jeu et comment on vote.",
                          "The next national elections in the countries covered by Archè: the date, polling hours where known, a countdown and, for each one, a page explaining what is at stake and how the vote works."))}</p>
    <dl class="facts">{nxt}{stat(len(fixed), ("Scrutins à date fixée", "Votes with a set date"))}{stat(len(approx), ("Dates encore à préciser", "Dates still to be confirmed"), r.t((f"d'ici fin {TODAY[0] + 2}", f"by the end of {TODAY[0] + 2}")))}{stat(n_countries, ("Pays concernés", "Countries"))}</dl>
    <div class="tools">{ics_tools(r, 1)}</div>
    {ics_note(r)}
  </div>
</div>
<nav class="secnav" aria-label="{r.t(("Sections de la page", "Page sections"))}"><div class="wrap"><a href="#fixees">{r.t(("Dates fixées", "Set dates"))}</a><a href="#a-preciser">{r.t(("Dates à préciser", "Dates to be confirmed"))}</a><a href="{r.url("calendar")}">{r.t(("Calendrier complet", "Full calendar"))}</a><a href="{r.url("maps")}#elections">{r.t(("La carte des élections", "The elections map"))}</a></div></nav>
<main>
<section class="s" id="fixees"><div class="wrap">
  <h2 class="t">{r.t(("Les scrutins à date fixée", "Votes with a set date"))}</h2>
  <p class="intro">{r.t(("Par ordre chronologique. Le compte à rebours vise l'ouverture des bureaux de vote, heure locale ; quand elle n'est pas connue, minuit le jour du scrutin.",
                         "In date order. The countdown is to the opening of the polls, local time; where that is not known, to midnight on election day."))}</p>
  <div class="el-grid">{sq_fixed}</div>
</div></section>
<section class="s alt" id="a-preciser"><div class="wrap">
  <h2 class="t">{r.t(("Les dates encore à préciser", "Dates still to be confirmed"))}</h2>
  <p class="intro">{r.t((f"Élections attendues d'ici fin {TODAY[0] + 2} dont le jour exact n'est pas encore fixé, ou qui doivent avoir lieu au plus tard à une date donnée.",
                         f"Elections expected by the end of {TODAY[0] + 2} whose exact day has not yet been set, or which must take place by a given date."))}</p>
  <div class="el-grid sm">{sq_approx}</div>
  <div class="callout"><b>{r.t(("À savoir.", "Good to know."))}</b> {r.t(("Seules les élections nationales figurent ici. Les scrutins locaux et les autres échéances sont dans le ", "Only national elections are listed here. Local votes and other key dates are in the "))}<a href="{r.url("calendar")}">{r.t(("calendrier complet", "full calendar"))}</a>{r.t((". Archè ne publie pas de sondages.", ". Archè does not publish opinion polls."))}</div>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n{_el_js(r)}</body>\n</html>\n')
    return path, "".join(o)


def election_country_page(lang, k, xs):
    r = R(lang)
    path = _el_url(r, k)
    alt = _el_url(R("en" if lang == "fr" else "fr"), k)
    d = _cdata(k)
    cname = r.t(d["name"])
    x0 = next((x for x in xs if x["exact"]), xs[0])
    home = "/fr/" if lang == "fr" else "/"
    base = r.url("elections")
    title = r.t((f"{x0['h']} : {cname} · Prochaines élections · Archè", f"{x0['h']}: {cname} · Upcoming elections · Archè"))
    when, start, end = _el_when(r, x0)
    desc = r.t((f"{x0['h']} ({cname}), {when} : ce qui est en jeu, comment on vote, qui gouverne aujourd'hui et le résultat de la dernière élection.",
                f"{x0['h']} ({cname}), {when}: what is at stake, how the vote works, who governs today and the result of the last election."))
    hrs = _el_hours(r, x0, long=True)
    ld = [{"@type": "Event", "name": f"{cname} : {x0['h']}" if lang == "fr" else f"{cname}: {x0['h']}", "startDate": start or x0["iso"] or str(x0["key"][0]),
           "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
           "location": {"@type": "Place", "name": cname}, "url": SITE + path, "inLanguage": lang},
          crumbs_ld([("Archè", home), (r.t(("Prochaines élections", "Upcoming elections")), base), (cname, path)])]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, cname)]
    flag = "".join(f'<span style="background:{c}"></span>' for c in d["flag"])
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / <a href="{base}">{r.t(("Prochaines élections", "Upcoming elections"))}</a> / {e(cname)}</p>
    <div class="flag" aria-hidden="true">{flag}</div>
    <p class="el-eyebrow">{e(cname)}</p>
    <h1 class="t">{e(x0['h'])}</h1>
    <p class="lead el-when">{e(when)}{f"<br><small>{e(hrs)}</small>" if hrs else ""}</p>
    {_el_cd(r, start, end, big=True) if start else '<p class="el-tbc big">' + r.t(("Date exacte à préciser", "Exact date to be confirmed")) + '</p>'}
    <div class="tools"><a class="btn" href="{r.url(k)}">{r.t(("Voir la fiche ", "See the "))}{e(cname)}{r.t(("", " profile"))}</a><a class="btn" href="{base}">{r.t(("Toutes les prochaines élections", "All upcoming elections"))}</a></div>
  </div>
</div>
<main>
""")
    # 1. Les scrutins à venir
    sc = "".join(f'<div class="card el-ev{" on" if x is x0 else ""}"><span class="k">{e(_el_when(r, x)[0])}</span><h3>{e(x["h"])}</h3><p>{e(x["p"])}</p></div>' for x in xs)
    last = max(x["key"] for x in xs)
    steps = [y for y in calendar_items(r) if y["k"] == k and y["key"] <= last]
    tl = ""
    if len(steps) > len(xs):
        tl = (f'<h3 class="sub">{r.t(("Les étapes jusqu\'au scrutin", "The steps to the vote"))}</h3><ol class="el-tl">'
              + "".join(f'<li{" class=el" if y["el"] else ""}><span>{e(y["d"])}</span><b>{e(y["h"])}</b>{f"<small>{e(y[chr(112)])}</small>" if y["p"] else ""}</li>' for y in steps) + "</ol>")
    nsrc = (d.get("agenda") or {}).get("next_src") if k != "france" else None
    o.append(f'<section class="s" id="scrutin"><div class="wrap">\n  <h2 class="t">{r.t(("Ce qui est en jeu", "What is at stake"))}</h2>\n  <div class="grid2">{sc}</div>\n  {tl}\n  {src(r, nsrc)}\n</div></section>\n')
    # 2. Comment on vote
    el = d.get("elections") or {}
    syst = EL.FRANCE_SYSTEMS if k == "france" else el.get("systems")
    if syst:
        o.append(f'<section class="s alt" id="mode"><div class="wrap">\n  <h2 class="t">{r.t(("Comment on vote", "How the vote works"))}</h2>\n  {cards(r, syst)}\n  {src(r, EL.FRANCE_SRC) if k == "france" else ""}\n</div></section>\n')
    # 3. Qui gouverne aujourd'hui
    credits = {}
    card, _a, _b = _ld_card(r, k, credits)
    o.append(f'<section class="s" id="pouvoir"><div class="wrap">\n  <h2 class="t">{r.t(("Qui gouverne aujourd\'hui", "Who governs today"))}</h2>\n  <p class="intro">{r.t(("Les dirigeants en place avant le scrutin, leur rôle, la couleur politique de l\'exécutif.", "The leaders in office before the vote, their role and the political colour of the executive."))}</p>\n  <div class="el-ld">{card}</div>\n</div></section>\n')
    # 4. Forces politiques
    pa = d.get("parties")
    if pa and pa.get("list"):
        pc = "".join(f'<div class="card party"><span class="pos">{e(r.t(p_[2]))}</span><h3>{e(r.t(p_[0]))} <span style="font-weight:400;color:var(--mute)">{e(r.t(p_[1]))}</span></h3><p>{e(r.t(p_[3]))}</p>{ideo_html(r, k, p_)}</div>' for p_ in pa["list"])
        o.append(f'<section class="s alt" id="forces"><div class="wrap">\n  <h2 class="t">{r.t(("Les forces politiques", "The political forces"))}</h2>\n  <p class="intro">{e(r.t(pa.get("intro", ("", ""))))}</p>\n  <div class="parties">{pc}</div>\n  {src(r, pa.get("src"))}\n</div></section>\n')
    # 5. Dernière élection
    if el.get("list"):
        o.append(f'<section class="s" id="derniere"><div class="wrap">\n  <h2 class="t">{r.t(("La dernière élection", "The last election"))}</h2>\n  {election(r, el["list"][0])}\n</div></section>\n')
    elif k == "france":
        o.append(f'<section class="s" id="derniere"><div class="wrap">\n  <h2 class="t">{r.t(("Pour aller plus loin", "Find out more"))}</h2>\n  <p class="intro">{r.t(("Les candidats déclarés, les partis et les résultats de 2022 sont détaillés sur la fiche France.", "Declared candidates, parties and the 2022 results are covered in the France profile."))}</p>\n  <div class="tools"><a class="btn" href="{r.url("france")}#y2027">{r.t(("Présidentielle 2027 sur la fiche France", "The 2027 election in the France profile"))}</a></div>\n</div></section>\n')
    o.append(f'<section class="s alt"><div class="wrap"><div class="callout"><b>{r.t(("Neutralité.", "Neutrality."))}</b> {r.t(("Archè ne soutient aucun candidat et ne publie pas de sondages. Les informations viennent de la fiche du pays, vérifiée et sourcée ; voir aussi notre ", "Archè supports no candidate and does not publish opinion polls. The information comes from the country profile, checked and sourced; see also our "))}<a href="{r.url("method")}">{r.t(("méthode", "method"))}</a>.</div></div></section>\n')
    o.append("</main>\n")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n{_el_js(r)}</body>\n</html>\n')
    return path, "".join(o)


def elections_pages(lang):
    r = R(lang)
    yield elections_page(lang)
    by = {}
    for x in election_items(r):
        by.setdefault(x["k"], []).append(x)
    for k, xs in by.items():
        yield election_country_page(lang, k, xs)


# ---------------------------------------------------------------------------
# Cours (/fr/cours/, /courses/) : cours de droit constitutionnel, textes, décisions, histoire constitutionnelle, auteurs.
# ---------------------------------------------------------------------------
C.SLUGS.setdefault("courses", ("cours", "courses"))


def courses_page(lang):
    r = R(lang)
    path = r.url("courses")
    alt = r.other("courses")
    name = r.t(("Cours", "Courses"))
    title = r.t(("Cours de droit constitutionnel · Archè", "Constitutional law courses · Archè"))
    desc = r.t(("Des cours pour comprendre le droit constitutionnel : l'État, la Constitution, la séparation des pouvoirs et les régimes politiques, illustrés par les fiches pays d'Archè.",
                "Courses to understand constitutional law: the state, the constitution, the separation of powers and political systems, illustrated with Archè's country profiles."))
    home = "/fr/" if lang == "fr" else "/"
    ld = [{"@type": "CollectionPage", "url": SITE + path, "name": name, "description": desc, "inLanguage": lang, "publisher": PUBLISHER},
          crumbs_ld([("Archè", home), (name, path)])]
    hd = head(r, title, desc, path, alt, ld=ld)
    import c_cours as CO
    ext = ' target="_blank" rel="noopener"'
    toc = "".join(f'<a href="#{a}">{e(r.t(b))}</a>' for a, b in (("cours", ("Les cours", "Courses")), ("textes", ("Textes fondamentaux", "Founding texts")), ("decisions", ("Grandes décisions", "Landmark decisions")), ("constitutions", ("Histoire constitutionnelle", "Constitutional history")), ("auteurs", ("Grands auteurs", "Key thinkers"))))
    tagn = dict(CO.TAGS)
    tagn.update(dict(CO.THEMES))
    chips = lambda g: "".join(f'<span class="ar-tag">{e(r.t(tagn[k]))}</span>' for k in g.split())
    ctag = lambda c_: CO.COURSE_TAGS.get(c_["num"], "")
    course_cards = "".join(f'<a class="card co-c co-cc" href="{_co_url(r, c_)}" data-tags="{ctag(c_)}"><p class="eyebrow">{r.t(("Cours", "Course"))} {c_["num"]} · {e(r.t(c_["time"]))}</p><h3>{e(r.t(c_["title"]))}</h3><p>{e(r.t(c_["summary"]))}</p><div class="co-tg">{chips(ctag(c_))}</div><span class="co-l">{r.t(("Lire le cours", "Read the course"))}</span></a>' for c_ in CO.COURSES)
    texts = "".join(f'<article class="card co-c" data-tags="{g}"><p class="eyebrow">{e(r.t(d))}</p><h3>{e(r.t(t))}</h3><p>{e(r.t(x))}</p><div class="co-tg">{chips(g)}</div><a class="co-l" href="{e(u)}"{ext}>{r.t(("Lire le texte", "Read the text"))} · {e(r.t(lb))}</a></article>' for t, d, x, (lb, u), g in CO.TEXTS)
    decs = "".join(f'<article class="card co-c" data-tags="{g}"><p class="eyebrow">{e(r.t(j))} · {e(r.t(d))}</p><h3>{e(r.t(n) if isinstance(n, tuple) else n)}</h3><p>{e(r.t(x))}</p><div class="co-tg">{chips(g)}</div><a class="co-l" href="{e(u)}"{ext}>{r.t(("Source", "Source"))}</a></article>' for j, d, n, x, u, g in CO.DECISIONS)
    frise = "".join(f'<div class="co-fr" data-tags="{g}"><h3 class="sub">{e(r.t(cn))}</h3><ol class="ar-steps">' + "".join(f'<li><span class="ar-d">{y}</span><h3>{e(r.t(n))}</h3><p>{e(r.t(x))}</p></li>' for y, n, x in items) + "</ol></div>" for g, cn, items in CO.CONSTITUTIONS)
    empty = f'<p class="empty co-e" hidden>{r.t(("Rien pour cette sélection pour l’instant.", "Nothing for this selection yet."))}</p>'

    def tagbar(tags):
        """Sélecteur d'une section : seulement les pays présents dans la section, avec leur nombre."""
        cnt = {k: sum(1 for g in tags if k in g.split()) for k, _ in CO.TAGS}
        return (f'<div class="cx-th co-f" role="group" aria-label="{r.t(("Choisir les pays à afficher", "Choose the countries to show"))}">'
                f'<button type="button" class="pill" data-co="all" aria-pressed="true">{r.t(("Tous", "All"))} <span class="ar-n">{len(tags)}</span></button>'
                + "".join(f'<button type="button" class="pill" data-co="{k}" aria-pressed="false">{e(r.t(lb))} <span class="ar-n">{cnt[k]}</span></button>' for k, lb in CO.TAGS if cnt[k]) + "</div>")
    bar_a = tagbar([x[5] for x in CO.AUTHORS])
    cgs = [ctag(c_) for c_ in CO.COURSES]
    cpill = lambda k, lb: f'<button type="button" class="pill" data-co="{k}" aria-pressed="false">{e(r.t(lb))} <span class="ar-n">{sum(k in g.split() for g in cgs)}</span></button>'
    bar_co = (f'<div class="cx-th co-f" role="group" aria-label="{r.t(("Choisir les thèmes et les pays", "Choose themes and countries"))}">'
              f'<button type="button" class="pill" data-co="all" aria-pressed="true">{r.t(("Tous", "All"))} <span class="ar-n">{len(cgs)}</span></button>'
              + "".join(cpill(k, lb) for k, lb in CO.THEMES if any(k in g.split() for g in cgs))
              + '<span class="co-sep" aria-hidden="true"></span>'
              + "".join(cpill(k, lb) for k, lb in CO.TAGS if any(k in g.split() for g in cgs)) + "</div>"
              f'<p class="co-hint">{r.t(("Les étiquettes se combinent : « France » et « Constitution » n’affichent que les cours qui portent sur les deux.", "Tags combine: \u201cFrance\u201d and \u201cConstitution\u201d only show courses that cover both."))}</p>')
    bar_t, bar_d, bar_c = tagbar([x[4] for x in CO.TEXTS]), tagbar([x[5] for x in CO.DECISIONS]), tagbar([x[0] for x in CO.CONSTITUTIONS])
    co_js = ("<script>(function(){[].forEach.call(document.querySelectorAll('[data-cosec]'),function(sec){"
             "var bs=[].slice.call(sec.querySelectorAll('[data-co]')),cs=[].slice.call(sec.querySelectorAll('[data-tags]')),em=sec.querySelector('.co-e');"
             "function u(){var on=bs.filter(function(b){return b.dataset.co!=='all'&&b.getAttribute('aria-pressed')==='true'}).map(function(b){return b.dataset.co});"
             "bs[0].setAttribute('aria-pressed',on.length?'false':'true');"
             "var and=sec.dataset.cosec==='and';cs.forEach(function(c){var g=c.dataset.tags.split(' ');c.hidden=on.length>0&&!(and?on.every(function(t){return g.indexOf(t)>-1}):on.some(function(t){return g.indexOf(t)>-1}))});"
             "em.hidden=cs.some(function(c){return !c.hidden})}"
             "bs.forEach(function(b){b.addEventListener('click',function(){if(b.dataset.co==='all')bs.forEach(function(o){o.setAttribute('aria-pressed','false')});"
             "else b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');u()})})})})()</script>")
    frise_src = ", ".join(f'<a href="{e(u)}"{ext}>{e(r.t(lb))}</a>' for lb, u in CO.FRISE_SRC)
    auths = "".join(f'<article class="card co-c" data-tags="{a_[5]}"><p class="eyebrow">{a_[1]}</p><h3>{e(a_[0])}</h3><p class="co-w">{e(r.t(a_[2]))}</p><p>{e(r.t(a_[3]))}</p><div class="co-tg">{chips(a_[5])}</div><a class="co-l" href="{e(a_[4])}"{ext}>{r.t(("Source", "Source"))}</a></article>' for a_ in CO.AUTHORS)
    o = [hd, header(r, "", alt, name)]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(name)}</p>
    <h1 class="t">{r.t(("Comprendre le droit constitutionnel, pas à pas.", "Understanding constitutional law, step by step."))}</h1>
    <p class="lead">{r.t(("Des cours courts, à lire dans l'ordre, pour comprendre comment les États s'organisent : qui fait les lois, qui gouverne, qui contrôle. Chaque notion est illustrée par des exemples tirés des fiches pays d'Archè.",
                          "Short courses, to be read in order, to understand how states are organised: who makes the laws, who governs, who holds them to account. Each idea is illustrated with examples from Archè's country profiles."))}</p>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(("Sections de la page", "Page sections"))}"><div class="wrap">{toc}</div></nav>
<main>
<section class="s" id="cours" data-cosec="and"><div class="wrap">
  <h2 class="t">{r.t(("Les cours", "The courses"))}</h2>
  {bar_co}
  <div class="grid3 co-g">{course_cards}</div>
  {empty}
  <p class="empty">{r.t(("D'autres cours sont en préparation. Les définitions essentielles sont aussi dans ", "More courses are being prepared. Key definitions are also in "))}<a href="{r.url("understand")}">{r.t(("Les notions expliquées", "Key ideas explained"))}</a>.</p>
</div></section>
<section class="s alt" id="textes" data-cosec><div class="wrap">
  <h2 class="t">{r.t(("Les textes fondamentaux", "Founding texts"))}</h2>
  <p class="intro">{r.t(("Les textes qui fondent les droits et organisent les pouvoirs, à lire dans leur version officielle.", "The texts that establish rights and organise power, to read in their official version."))}</p>
  {bar_t}
  <div class="grid3 co-g">{texts}</div>
  {empty}
</div></section>
<section class="s" id="decisions" data-cosec><div class="wrap">
  <h2 class="t">{r.t(("Les grandes décisions", "Landmark decisions"))}</h2>
  <p class="intro">{r.t(("Les décisions de justice qui ont fixé le sens de la constitution : qui la contrôle, jusqu'où, et quels droits elle protège.", "The court rulings that settled what the constitution means: who enforces it, how far, and which rights it protects."))}</p>
  {bar_d}
  <div class="grid2">{decs}</div>
  {empty}
</div></section>
<section class="s alt" id="constitutions" data-cosec><div class="wrap">
  <h2 class="t">{r.t(("L'histoire constitutionnelle", "Constitutional history"))}</h2>
  <p class="intro">{r.t(("Les textes successifs qui ont organisé chaque pays. La France a changé seize fois de texte constitutionnel depuis 1791 ; les États-Unis gardent la même Constitution depuis 1789, modifiée par 27 amendements.", "The successive texts that have organised each country. France has changed its constitutional text sixteen times since 1791; the United States has kept the same Constitution since 1789, changed by 27 amendments."))}</p>
  {bar_c}
  {frise}
  {empty}
  <p class="src-n">{r.t(("Sources : ", "Sources: "))}{frise_src}.</p>
</div></section>
<section class="s" id="auteurs" data-cosec><div class="wrap">
  <h2 class="t">{r.t(("Les grands auteurs", "Key thinkers"))}</h2>
  <p class="intro">{r.t(("Les penseurs dont les idées reviennent dans tout cours de droit constitutionnel, présentés par ce qu'ils ont proposé.", "The thinkers whose ideas come up in every constitutional law course, presented by what they proposed."))}</p>
  {bar_a}
  <div class="grid3">{auths}</div>
  {empty}
</div></section>
{co_js}
<section class="s escld" aria-labelledby="escld-h"><div class="wrap">
  <div class="escld-b">
    <picture><source srcset="/img/escld.webp" type="image/webp"><img src="/img/escld.png" alt="{r.t(('Logo de l’ESCLD', 'ESCLD logo'))}" width="120" height="120" loading="lazy"></picture>
    <div>
      <h2 id="escld-h">{r.t(("Aller plus loin avec l'ESCLD", "Go further with the ESCLD"))}</h2>
      <p>{r.t(("L'European Student Council for Law and Diplomacy rassemble des étudiants et des jeunes qui souhaitent approfondir leur compréhension du droit, de la diplomatie, des relations internationales et des affaires européennes.", "The European Student Council for Law and Diplomacy brings together students and young people who want to deepen their understanding of law, diplomacy, international relations and European affairs."))}</p>
      <a class="escld-btn" href="https://escld.eu" target="_blank" rel="noopener">{r.t(("Découvrir l'association", "Discover the association"))}</a>
    </div>
  </div>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)



def _co_txt(r, t):
    """Texte d'un cours : échappé, gras <b>, et liens {clé:libellé} vers les pages d'Archè."""
    import re as _r
    return _r.sub(r"\{([a-z-]+)(#[a-z-]+)?:([^}]+)\}", lambda m: f'<a href="{r.url(m.group(1)) + (m.group(2) or ("#auteurs" if m.group(1) == "courses" else ""))}">{m.group(3)}</a>', _rich(r.t(t)))


def _co_url(r, c):
    return r.url("courses") + r.t(c["slug"]) + "/"


def course_page(c, lang):
    import c_cours as CO
    r = R(lang)
    ro = R("en" if lang == "fr" else "fr")
    path, alt = _co_url(r, c), _co_url(ro, c)
    home = "/fr/" if lang == "fr" else "/"
    idx = r.url("courses")
    name = r.t(("Cours", "Course")) + f" {c['num']}"
    title = f"{name} : {r.t(c['title'])} · Archè"
    desc = r.t(c["summary"])
    secs, allsrc = [], []
    for sec in c["sections"]:
        src = sec.get("src", [])
        allsrc += [x for x in src if x not in allsrc]
        out = []
        for b in sec["blocks"]:
            if b[0] == "p":
                out.append(f'<p class="ar-p">{_co_txt(r, b[1])}</p>')
            elif b[0] == "list":
                out.append('<ul class="ar-ul">' + "".join(f"<li>{_co_txt(r, x)}</li>" for x in b[1]) + "</ul>")
            elif b[0] == "box":
                out.append(f'<aside class="ar-box"><p class="eyebrow">{e(r.t(b[1]))}</p><p>{_co_txt(r, b[2])}</p></aside>')
            elif b[0] == "steps":
                out.append('<ol class="ar-steps">' + "".join(f'<li><span class="ar-d">{e(r.t(d))}</span><h3>{e(r.t(h))}</h3><p>{_co_txt(r, x)}</p></li>' for d, h, x in b[1]) + "</ol>")
            elif b[0] == "quiz":
                out.append('<div class="co-quiz">' + "".join(f'<details class="co-q"><summary><span>{i}</span>{_co_txt(r, q)}</summary><p>{_co_txt(r, a_)}</p></details>' for i, (q, a_) in enumerate(b[1], 1)) + "</div>")
        sl = (f'<p class="src">Sources : ' + ", ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a>' for t, u in src) + ".</p>") if src else ""
        secs.append(f'<section class="s" id="{sec["id"]}"><div class="wrap">\n  <h2 class="t">{e(r.t(sec["t"]))}</h2>\n  {"".join(out)}\n  {sl}\n</div></section>\n')
    i = CO.COURSES.index(c)
    prv = CO.COURSES[i - 1] if i > 0 else None
    nxt = CO.COURSES[i + 1] if i + 1 < len(CO.COURSES) else None
    nav = '<nav class="co-nav" aria-label="' + r.t(("Cours précédent et suivant", "Previous and next course")) + '">'
    nav += (f'<a href="{_co_url(r, prv)}">{r.t(("Cours", "Course"))} {prv["num"]} : {e(r.t(prv["title"]))}</a>' if prv else f'<a href="{idx}">{r.t(("Tous les cours", "All courses"))}</a>')
    nav += (f'<a href="{_co_url(r, nxt)}">{r.t(("Cours", "Course"))} {nxt["num"]} : {e(r.t(nxt["title"]))}</a>' if nxt else f'<span>{r.t(("Le cours suivant est en préparation.", "The next course is being prepared."))}</span>')
    nav += "</nav>"
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(lab))}</a></li>' for lab, u in allsrc)
    secs.append(f"""<section class="s" id="sources"><div class="wrap">
  <h2 class="t">Sources</h2>
  <ul class="ar-srcl">{srcs}</ul>
  <p class="ar-p">{r.t(("Cours rédigé par Archè à partir de sources publiques. Quand les juristes ne sont pas d'accord, les différentes positions sont présentées sans trancher.", "Course written by Archè from public sources. Where lawyers disagree, the different positions are presented without taking sides."))}</p>
  {nav}
</div></section>
""")
    toc = "".join(f'<a href="#{s_["id"]}">{e(r.t(s_["t"]))}</a>' for s_ in c["sections"]) + '<a href="#sources">Sources</a>'
    ld = [crumbs_ld([("Archè", home), (r.t(("Cours", "Courses")), idx), (r.t(c["title"]), path)]),
          {"@type": "LearningResource", "name": r.t(c["title"]), "description": desc, "inLanguage": lang, "url": SITE + path, "publisher": PUBLISHER, "timeRequired": "PT" + "".join(ch for ch in c["time"][0] if ch.isdigit()) + "M"}]
    hd = head(r, title, desc, path, alt, ld=ld)
    o = [hd, header(r, "", alt, name)]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / <a href="{idx}">{r.t(("Cours", "Courses"))}</a></p>
    <p class="ar-meta"><span>{name} · {r.t(("Lecture", "Reading time"))} : {e(r.t(c["time"]))}</span><span>{r.t(("Mis à jour le ", "Updated on "))}{e(r.t(c["updated"]))}</span></p>
    <h1 class="t ar-h1">{e(r.t(c["title"]))}</h1>
    <p class="lead">{e(desc)}</p>
    <div class="tools"><button class="btn" type="button" data-print data-goatcounter-click="imprimer">{ui(r, 'print')}</button></div>
  </div>
</div>
<nav class="secnav" aria-label="Sections"><div class="wrap">{toc}</div></nav>
<main class="co-pg">
{f'<div class="wrap co-scope"><p>{_co_txt(r, c["scope"])}</p></div>' if c.get("scope") else ""}
{"".join(secs)}</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)

# ---------------------------------------------------------------------------
# Méthode et neutralité (/fr/methode/, /method/) : comment Archè choisit ses sources, vérifie, écrit et corrige.
# ---------------------------------------------------------------------------
C.SLUGS.setdefault("method", ("methode", "method"))
METHOD_DATE = ("9 décembre 2026", "9 December 2026")


def method_sections(r):
    upd = f'<a href="{r.url("updates")}">{r.t(("Dernières modifications", "Latest changes"))}</a>'
    ia = _ext(NOVA + ("/fr/ia.html" if r.lang == "fr" else "/ai.html"), r.t(("notice sur l'intelligence artificielle de Nova", "Nova's artificial intelligence notice")))
    maps = f'<a href="{r.url("maps")}">{r.t(("Vu sur les cartes", "Seen on the map"))}</a>'
    return [
        ("principe", ("Notre principe", "Our principle"), [
            ("Archè explique comment chaque pays est gouverné : le régime, les personnes au pouvoir, le Parlement, les partis, les élections et les enjeux du moment. Notre règle tient en une phrase : <b>des faits, des dates et des sources, sans prise de position</b>.",
             "Archè explains how each country is governed: its system, the people in power, parliament, parties, elections and current issues. Our rule fits in one sentence: <b>facts, dates and sources, without taking sides</b>."),
            ("Archè ne soutient aucun parti, aucun candidat ni aucune cause, et ne publie pas de sondages : ils changent trop vite et se prêtent mal à une présentation neutre.",
             "Archè supports no party, candidate or cause, and does not publish opinion polls: they change too fast and lend themselves poorly to neutral presentation."),
        ]),
        ("provenance", ("D'où viennent les informations", "Where the information comes from"), [
            ("Nous partons d'abord des <b>sources officielles</b> : constitutions, sites des parlements, des gouvernements et des commissions électorales, résultats proclamés, données ouvertes. Viennent ensuite les organisations internationales (ONU, OSCE, Union africaine…), la presse de référence et les encyclopédies, pour le contexte et pour les pays où les sources officielles manquent ou ne sont pas fiables.",
             "We start from <b>official sources</b>: constitutions, the websites of parliaments, governments and electoral commissions, declared results, open data. Then come international organisations (UN, OSCE, African Union…), reference media and encyclopedias, for context and for countries where official sources are missing or unreliable."),
            ("<b>Chaque section cite ses sources</b> à la fin, avec un lien quand il existe. Les portraits viennent de Wikimedia Commons, sous licences libres, avec le crédit sous chaque photo ; le fond des cartes vient de Natural Earth (domaine public).",
             "<b>Every section cites its sources</b> at the end, with a link where one exists. Portraits come from Wikimedia Commons under free licences, credited under each photo; the base maps come from Natural Earth (public domain)."),
        ]),
        ("verification", ("Comment nous vérifions", "How we check"), [
            ("Chaque fiche porte en haut sa <b>date de dernière vérification</b>. Notre objectif est de revérifier chaque fiche au moins une fois par semaine, et dès que possible après un événement important : élection, changement de gouvernement, crise.",
             "Each profile shows its <b>date of last check</b> at the top. Our aim is to re-check every profile at least once a week, and as soon as possible after any major event: an election, a change of government, a crisis."),
            ("Les échéances passées disparaissent d'elles-mêmes de la rubrique « À venir » chaque nuit ; leur résultat est ajouté une fois vérifié dans les sources.",
             "Past dates drop out of the “Coming up” section automatically every night; their outcome is added once checked against the sources."),
            (f"Toutes les modifications sont visibles sur la page {upd}, avec, pour chaque page, ce qui a été retiré et ce qui a été ajouté.",
             f"Every change is visible on the {upd} page, showing for each page what was removed and what was added."),
        ]),
        ("ecriture", ("Comment nous écrivons", "How we write"), [
            ("<b>Décrire plutôt que qualifier.</b> Nous disons ce que prévoient les textes et ce qui se passe en pratique, sans adjectifs de jugement. Quand les deux s'écartent, nous montrons les deux.",
             "<b>Describe rather than judge.</b> We say what the texts provide for and what happens in practice, without judgemental adjectives. When the two diverge, we show both."),
            ("<b>Attribuer ce qui est contesté.</b> Quand un fait est disputé (résultat d'élection, bilan d'un conflit, accusation), nous indiquons qui l'affirme : les autorités, l'opposition, des observateurs indépendants. Quand les chiffres officiels et indépendants diffèrent, nous donnons les deux.",
             "<b>Attribute what is disputed.</b> When a fact is contested (an election result, a conflict's toll, an accusation), we say who claims it: the authorities, the opposition, independent observers. When official and independent figures differ, we give both."),
            ("<b>La même grille pour tous.</b> Chaque pays est présenté avec les mêmes rubriques, qu'il soit une démocratie établie, un régime autoritaire ou un pays en transition. Pour les pays sans élections libres, la section Élections explique comment le pouvoir se transmet.",
             "<b>The same grid for all.</b> Every country is presented with the same sections, whether it is an established democracy, an authoritarian regime or a country in transition. For countries without free elections, the Elections section explains how power changes hands."),
            ("<b>Les frontières reconnues par l'ONU.</b> Les cartes suivent les frontières internationalement reconnues ; les territoires au statut non réglé, comme le Sahara occidental, sont signalés comme tels.",
             "<b>UN-recognised borders.</b> Maps follow internationally recognised borders; territories whose status is unresolved, such as Western Sahara, are marked as such."),
        ]),
        ("avertissements", ("Les fiches à surveiller", "Profiles to watch"), [
            ("Un bandeau signale les pays dont la situation peut changer vite, à deux niveaux : <b>orange et ⚠️ pour une situation préoccupante</b> (crise politique, transition, élection sous tension, gouvernement en formation), <b>rouge et ‼️ pour une situation critique</b> (guerre ou conflit armé, dans le pays ou à ses portes). Le bandeau indique sa propre date de vérification. Il est retiré quand la situation se stabilise.",
             "A banner flags countries whose situation can change quickly, at two levels: <b>orange and ⚠️ for a concerning situation</b> (political crisis, transition, tense election, government being formed), <b>red and ‼️ for a critical situation</b> (war or armed conflict, in the country or on its doorstep). The banner shows its own date of check. It is removed once the situation settles."),
            ("Ce signe n'est pas un jugement sur le pays ou son régime : il invite seulement à vérifier les sources avant de se fier à une information.",
             "This sign is not a judgement on the country or its system: it simply invites you to check the sources before relying on a piece of information."),
        ]),
        ("classements", ("Cartes et classements", "Maps and groupings"), [
            (f"Sur la page {maps}, les familles de régimes et l'orientation politique des gouvernements sont un classement d'Archè, établi à partir des fiches ; il est indicatif. Les indices venant d'organismes extérieurs, comme l'indice de démocratie, restent l'évaluation de leurs auteurs, que nous citons.",
             f"On the {maps} page, the families of government and the political leaning of governments are an Archè grouping, based on the profiles; it is indicative. Indices taken from outside bodies, such as the Democracy Index, remain their authors' assessment, which we cite."),
        ]),
        ("outils", ("Nos outils, dont l'intelligence artificielle", "Our tools, including artificial intelligence"), [
            (f"Suivre la vie politique de plus de cent pays demande beaucoup de travail pour une petite équipe. L'intelligence artificielle nous aide à préparer et à vérifier une partie des contenus, à partir des sources citées sur chaque fiche. Elle reste un outil : ce qui est publié est relu, choisi et validé par nous. Notre position complète est dans la {ia}.",
             f"Following the politics of more than a hundred countries is a lot of work for a small team. Artificial intelligence helps us prepare and check part of the content, based on the sources cited on each profile. It remains a tool: what we publish is reviewed, chosen and approved by us. Our full position is in {ia}."),
        ]),
        ("corrections", ("Erreurs et corrections", "Errors and corrections"), [
            ("Une petite équipe, comme une machine, peut se tromper, et la vie politique change vite. Si une information vous semble fausse ou dépassée, utilisez le bouton <b>« Proposer une modification »</b> en bas de chaque section, ou écrivez-nous à " + MAIL_A + ". Chaque proposition est lue et vérifiée dans les sources avant d'être publiée ; rien n'est publié automatiquement.",
             "A small team, like a machine, can make mistakes, and politics changes fast. If something looks wrong or out of date, use the <b>“Suggest an edit”</b> button at the end of each section, or write to " + MAIL_A + ". Every suggestion is read and checked against the sources before it is published; nothing is published automatically."),
            ("Une erreur corrigée apparaît dans les dernières modifications, comme tout autre changement.",
             "A corrected error appears in the latest changes, like any other change."),
        ]),
    ]


def method_page(lang):
    r = R(lang)
    path = r.url("method")
    alt = r.other("method")
    name = r.t(("Méthode et neutralité", "Method and neutrality"))
    title = r.t(("Méthode et neutralité : comment Archè vérifie ses informations · Archè", "Method and neutrality: how Archè checks its information · Archè"))
    desc = r.t(("D'où viennent les informations d'Archè, comment elles sont vérifiées, écrites et corrigées, et ce que signifient les avertissements ⚠️ et ‼️.",
                "Where Archè's information comes from, how it is checked, written and corrected, and what the ⚠️ and ‼️ warnings mean."))
    home = "/fr/" if lang == "fr" else "/"
    secs = method_sections(r)
    ld = [{"@type": "AboutPage", "url": SITE + path, "name": name, "description": desc, "inLanguage": lang, "publisher": PUBLISHER},
          crumbs_ld([("Archè", home), (name, path)])]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, name)]
    toc = "".join(f'<a href="#{sid}">{i}. {e(r.t(t_))}</a>' for i, (sid, t_, _) in enumerate(secs, 1))
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(name)}</p>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{r.t(("Comment Archè choisit ses sources, vérifie, écrit et corrige ses fiches. Dernière mise à jour le ", "How Archè chooses its sources, and checks, writes and corrects its profiles. Last updated on "))}{r.t(METHOD_DATE)}.</p>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(('Sections de la page', 'Sections of this page'))}"><div class="wrap">{toc}</div></nav>
<main>
""")
    o.append(doc_sections(r, secs))
    o.append("</main>\n")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


# Les grandes villes du monde (/fr/villes-du-monde/, /world-cities/) : un globe en 3D qui tourne ;
# un clic sur une ville ouvre un petit encadré qui mène à la page de la ville (/fr/villes-du-monde/alep/…).
import c_villes as VL  # noqa: E402
C.SLUGS.setdefault("cities", ("villes-du-monde", "world-cities"))
for _c in VL.CITIES:
    C.SLUGS.setdefault("city-" + _c["id"], tuple("/".join((C.SLUGS["cities"][i], _c["region"][0][i], C.SLUGS.get(_c["country"], (_c["country"], _c["country"]))[i], _c["slug"][i])) for i in (0, 1)))


def _city_ui(r):
    return json.dumps({"read": r.t(("Lire la fiche", "Read the profile")), "close": r.t(("Fermer", "Close"))}, ensure_ascii=False)


def _city_data(r, cs):
    return json.dumps([{"id": c["id"], "name": r.t(c["name"]), "lat": c["lat"], "lon": c["lon"], "iso": c["iso"],
                        "country": r.t(c["facts"][0][1]), "short": r.t(c["short"]), "url": r.url("city-" + c["id"]),
                        "img": (c.get("photo") or {}).get("src", ""),
                        "warn": re.sub(r"<[^>]+>", "", r.t(c["alert"]["t"])).split(".")[0] + "." if c.get("alert") else ""} for c in cs], ensure_ascii=False)


def _globe_box(r, focus=""):
    f = f' data-focus="{focus}"' if focus else ""
    return (f'<div id="globe" class="gl-globe" data-src="/js/world-110m.json?v={V}"{f} data-ui="{e(_city_ui(r))}" '
            f'data-label="{r.t(("Globe terrestre avec les villes présentées", "Globe showing the cities covered"))}"></div>')


def _globe_scripts(r, cs):
    return (f'<script type="application/json" id="cities-data">{_city_data(r, cs)}</script>\n'
            f'<script src="/js/globe-lib.js?v={V}"></script>\n<script src="/js/globe.js?v={V}"></script>\n')


def _city_kv(r, rows):
    return '<dl class="gl-facts">' + "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}</dd></div>" for k, v in rows) + "</dl>" if rows else ""


def _num(r, n):
    return f"{n:,}".replace(",", "\u202f" if r.lang == "fr" else ",")


def _city_block(r, b):
    k = b[0]
    if k == "p":
        return f"<p>{e(r.t(b[1]))}</p>"
    if k == "kv":
        return _city_kv(r, b[1])
    if k == "list":
        return '<ul class="ar-ul">' + "".join(f"<li>{e(r.t(x))}</li>" for x in b[1]) + "</ul>"
    if k == "cards":
        return '<div class="gl-known">' + "".join(f'<div><h3>{e(r.t(t))}</h3><p>{e(r.t(x))}</p></div>' for t, x in b[1]) + "</div>"
    if k == "steps":
        return '<ol class="ar-steps">' + "".join(f'<li><span class="ar-d">{e(r.t(d))}</span><h3>{e(r.t(h))}</h3><p>{e(r.t(p))}</p></li>' for d, h, p in b[1]) + "</ol>"
    if k == "bars":
        mx = max(v for _, v in b[2])
        return (f'<figure class="gl-bars"><figcaption>{e(r.t(b[1]))}</figcaption>'
                + "".join(f'<div class="gl-bar"><span class="gl-by">{y}</span><span class="gl-bt"><i style="width:{v / mx * 100:.1f}%"></i></span><span class="gl-bv">{_num(r, v)}</span></div>' for y, v in b[2])
                + "</figure>")
    return ""


# Superficie retenue pour chaque ville (celle de la fiche ; Wikidata pour Londres, Lagos, Téhéran) et son périmètre.
CITY_AREA = {
    "alep": (190, None), "paris": (105, None), "londres": (1572, ("Grand Londres", "Greater London")), "kyiv": (839, None),
    "new-york": (1224, None), "sao-paulo": (1521, None), "tokyo": (2194, ("métropole, îles éloignées comprises mais non dessinées", "metropolis, outlying islands included but not drawn")),
    "pekin": (16411, ("municipalité", "municipality")), "bombay": (603, None), "le-caire": (3085, ("gouvernorat", "governorate")), "lagos": (3577, ("État de Lagos", "Lagos State")),
    "istanbul": (5343, ("province", "province")), "berlin": (891, None), "moscou": (2562, None), "washington": (177, None),
    "mexico": (1485, None), "buenos-aires": (203, None), "delhi": (1484, ("territoire", "territory")), "seoul": (605, None),
    "teheran": (686, None), "kinshasa": (9965, ("ville-province", "city-province")), "sydney": (12145, ("Grand Sydney", "Greater Sydney")),
}
# Habitants de la même zone que la superficie : fiche de la ville, ou Wikidata (Paris, Le Caire, Lagos). (nombre, année)
CITY_POP = {
    "paris": (2089752, "2025"), "londres": (9.8e6, "2025"), "kyiv": (2952301, "2022"), "new-york": (8804190, "2020"),
    "sao-paulo": (11.9e6, "2025"), "pekin": (21893095, "2020"), "bombay": (12.4e6, "2011"), "le-caire": (9539673, "2017"),
    "lagos": (11000598, "2016"), "berlin": (3.70e6, "2025"), "moscou": (13.3e6, "2025"), "washington": (689545, "2020"),
    "mexico": (9.2e6, "2020"), "buenos-aires": (3.12e6, "2022"), "delhi": (16.8e6, "2011"), "seoul": (9.67e6, "2020"),
    "teheran": (8.69e6, "2016"), "kinshasa": (14.6e6, "2020"),
}

AREA_JS = r"""(function(){var b=document.querySelector('.ca');if(!b)return;var D=JSON.parse(document.getElementById('cadata').textContent),me=b.dataset.me,sel=b.querySelector('select'),fr=document.documentElement.lang==='fr';
function n(x){return Math.round(x).toLocaleString(fr?'fr-FR':'en-GB')}
function lab(c){return c.n+(c.s?' ('+c.s+')':'')}
function draw(){var A=D[me],B=D[sel.value],ext=Math.max(A.e,B.e),u=44/ext;
var nice=[0.5,1,2,5,10,20,50,100],L=nice[0];nice.forEach(function(v){if(v*u<=34)L=v});
var bar='<g class="ca-bar"><path d="M6 94h'+(L*u).toFixed(2)+'"/><text x="6" y="90">'+(L<1?String(L).replace('.',fr?',':'.'):L)+' km</text></g>';
function shp(c,cl){return '<path class="'+cl+'" fill-rule="evenodd" vector-effect="non-scaling-stroke" transform="translate(50 48) scale('+u.toFixed(4)+')" d="'+c.d+'"/>'}
function sq(inner){return '<svg viewBox="0 0 100 100" aria-hidden="true">'+inner+bar+'</svg>'}
b.querySelector('[data-p=me]').innerHTML=sq(shp(A,'ca-a'));
b.querySelector('[data-p=other]').innerHTML=sq(shp(B,'ca-b'));
b.querySelector('[data-p=both]').innerHTML=sq(A.a>=B.a?shp(A,'ca-a')+shp(B,'ca-b o'):shp(B,'ca-b')+shp(A,'ca-a o'));
function pop(c){return c.p>=1e6?String(parseFloat((c.p/1e6).toFixed(c.p>=1e7?1:2))).replace('.',fr?',':'.')+(fr?' millions':' million'):n(c.p)}
function card(c){return '<b>'+c.n+' · '+n(c.a)+' km²</b>'+(c.s?'<small>'+c.s+'</small>':'')+(c.p?'<span>'+(fr?'Habitants : ':'Inhabitants: ')+pop(c)+' ('+c.y+')</span><span>'+(fr?'Densité : ':'Density: ')+n(c.p/c.a)+(fr?' hab./km²':' per km²')+'</span>':'')}
function times(x){return (x<10?x.toFixed(1):Math.round(x).toString()).replace('.',fr?',':'.')}
function cmp(a,b,word){var k=a/b;if(k<1.1&&k>1/1.1)return null;return k>=1?[A.n,times(k)]:[B.n,times(1/k)]}
b.querySelector('[data-c=me]').innerHTML=card(A);
b.querySelector('[data-c=other]').innerHTML=card(B)+'<a class="ca-go" href="'+B.u+'">'+(fr?'Lire la page '+(/^Le /.test(B.n)?'du '+B.n.slice(3):/^[AEIOUÉÈÊ]/.test(B.n)?'d\''+B.n:'de '+B.n):'Read the page on '+B.n)+'</a>';
var L1=cmp(A.a,B.a),L2=A.p&&B.p?cmp(A.p,B.p):0,L3=A.p&&B.p?cmp(A.p/A.a,B.p/B.a):0,h=[],t;
t=L1?(fr?L1[0]+' est environ '+L1[1]+' fois plus étendue.':L1[0]+' covers about '+L1[1]+' times the area.'):(fr?'Superficies comparables.':'Similar areas.');
h.push('<b>'+(fr?'Superficie':'Area')+'</b><span>'+t+'</span>');
if(L2!==0)h.push('<b>'+(fr?'Habitants':'Inhabitants')+'</b><span>'+(L2?(fr?L2[0]+' compte environ '+L2[1]+' fois plus d\'habitants.':L2[0]+' has about '+L2[1]+' times as many inhabitants.'):(fr?'Populations comparables.':'Similar populations.'))+'</span>');
if(L3!==0)h.push('<b>'+(fr?'Densité':'Density')+'</b><span>'+(L3?(fr?L3[0]+' est environ '+L3[1]+' fois plus dense.':L3[0]+' is about '+L3[1]+' times as dense.'):(fr?'Densités comparables.':'Similar densities.'))+'</span>');
b.querySelector('[data-c=both]').innerHTML=h.join('');
b.querySelector('[role=img]').setAttribute('aria-label',t)}
sel.addEventListener('change',draw);draw()})()"""


_SHAPES = {}


def city_shapes():
    if not _SHAPES:
        _SHAPES.update(json.loads((HERE / "city_shapes.json").read_text(encoding="utf-8")))
    return _SHAPES


def area_block(r, c):
    """Section « Comparer la superficie » : la ville, une autre ville choisie, puis les deux superposées, à la même échelle."""
    SH = city_shapes()
    others = sorted([x for x in VL.CITIES if x["id"] != c["id"] and x["id"] in SH], key=lambda x: norm(r.t(x["name"])))
    default = "paris" if c["id"] != "paris" else "londres"
    data = {x["id"]: {"n": r.t(x["name"]), "a": CITY_AREA[x["id"]][0], "s": r.t(CITY_AREA[x["id"]][1]) if CITY_AREA[x["id"]][1] else "",
                      "d": SH[x["id"]]["d"], "e": SH[x["id"]]["e"],
                      "p": CITY_POP.get(x["id"], (0, ""))[0], "y": CITY_POP.get(x["id"], (0, ""))[1], "u": r.url("city-" + x["id"])} for x in VL.CITIES if x["id"] in SH}
    opts = "".join(f'<option value="{x["id"]}"{" selected" if x["id"] == default else ""}>{e(r.t(x["name"]))}</option>' for x in others)
    name = r.t(c["name"])
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (f'<section class="gl-sec ca" id="superficie" data-me="{c["id"]}"><h2>{r.t(("Comparer la superficie", "Compare the area"))}</h2>'
            f'<p class="ca-ctl"><label>{r.t(("Comparer {n} avec", "Compare {n} with")).format(n=e(name))} <select>{opts}</select></label></p>'
            f'<div class="ca-grid" role="img">'
            f'<figure><div class="ca-sq" data-p="me"></div><figcaption data-c="me"></figcaption></figure>'
            f'<figure><div class="ca-sq" data-p="other"></div><figcaption data-c="other"></figcaption></figure>'
            f'<figure><div class="ca-sq" data-p="both"></div><figcaption data-c="both"></figcaption></figure></div>'
            f'<p class="gl-note ca-note">{r.t(("Les trois carrés sont à la même échelle, nord en haut. Contours : <a href=\"https://www.openstreetmap.org/copyright\" target=\"_blank\" rel=\"noopener\">© les contributeurs d'OpenStreetMap</a> (licence ODbL), simplifiés. Superficies et habitants : ceux de la fiche, ou Wikidata pour Paris, Londres, Lagos, Le Caire et Téhéran ; pour Bombay, le contour OpenStreetMap est un peu plus petit que la superficie officielle.", "The three squares share the same scale, north at the top. Boundaries: <a href=\"https://www.openstreetmap.org/copyright\" target=\"_blank\" rel=\"noopener\">© OpenStreetMap contributors</a> (ODbL licence), simplified. Areas and inhabitants: those of the profile, or Wikidata for Paris, London, Lagos, Cairo and Tehran; for Mumbai, the OpenStreetMap boundary is slightly smaller than the official area."))}</p>'
            f'<script type="application/json" id="cadata">{js}</script></section>')


def city_page(c, lang):
    r = R(lang)
    key = "city-" + c["id"]
    path, alt = r.url(key), r.other(key)
    name = r.t(c["name"])
    country = r.t(c["facts"][0][1])
    gname = r.t(("Les grandes villes du monde", "Major world cities"))
    title = r.t((f"{name} ({country}) : histoire et situation actuelle · Archè", f"{name} ({country}): history and current situation · Archè"))
    desc = r.t(c["lead"])
    home = "/fr/" if lang == "fr" else "/"
    ph = c.get("photo") or {}
    ld = [{"@type": "City", "name": name, "url": SITE + path, "description": desc, "alternateName": c.get("local") or name,
           "geo": {"@type": "GeoCoordinates", "latitude": c["lat"], "longitude": c["lon"]},
           "containedInPlace": {"@type": "Country", "name": country}},
          crumbs_ld([("Archè", home), (gname, r.url("cities")), (name, path)])]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, name)]
    o = o[:1] + ([f'<p class="alert" role="note"><span aria-hidden="true">⚠️</span> {r.t(c["alert"]["t"])} <span class="ad">{r.t(("Avertissement vérifié le ", "Warning checked on "))}{r.t(c["alert"]["d"])}.</span></p>\n\n'] if c.get("alert") else []) + o[1:]
    toc = "".join(f'<a href="#{sid}">{e(r.t(h))}</a>' for sid, h, _ in c.get("blocks", []))
    if c["id"] in city_shapes():
        toc += f'<a href="#superficie">{r.t(("Superficie", "Area"))}</a>'
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / <a href="{r.url("cities")}">{e(gname)}</a> / {e(r.t(c["region"][1]))} / {f'<a href="{r.url(c["country"])}">{e(country)}</a>' if (c["country"] in C.COUNTRIES or c["country"] == "france") else e(country)} / {e(name)}</p>
    <h1 class="t">{e(name)}{f' <span class="gl-loc" lang="{c.get("local_lang", "")}">{e(c["local"])}</span>' if c.get("local") else ""}</h1>
    <p class="lead">{e(desc)}</p>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(('Sections de la page', 'Sections of this page'))}"><div class="wrap">{toc}</div></nav>
<main>
<section class="s"><div class="wrap gl-city">
<article class="gl-art">""")
    if ph.get("src"):
        o.append(f'<figure class="gl-fig"><img src="{e(ph["src"])}" alt="{e(r.t(ph["alt"]))}" width="{ph["w"]}" height="{ph["h"]}" decoding="async">'
                 f'<figcaption>{e(r.t(ph["alt"]))}. {ui(r, "photo")}{" : " if lang == "fr" else ": "}<a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph["credit"])}</a>, {e(r.t(ph["lic"]) if isinstance(ph["lic"], tuple) else ph["lic"])}, via Wikimedia Commons.</figcaption></figure>')
    o.append('<div class="gl-stats">' + "".join(f'<div><b>{e(r.t(v))}</b><span>{e(r.t(l))}</span></div>' for v, l in c.get("stats", [])) + "</div>")
    o.append(_city_kv(r, c.get("aka", [])))
    for sid, h, blocks in c.get("blocks", []):
        o.append(f'<section class="gl-sec" id="{sid}"><h2>{e(r.t(h))}</h2>' + "".join(_city_block(r, b) for b in blocks) + "</section>")
    if c["id"] in city_shapes():
        o.append(area_block(r, c))
    o.append(f'<div class="gl-src"><h2>{r.t(("Sources", "Sources"))}</h2><ul>'
             + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in c["src"]) + "</ul>"
             + f'<p class="gl-note">{r.t(("Fiche mise à jour le ", "Profile updated on "))}{r.t(VL.CITIES_DATE)}.</p></div>')
    o.append(f"""</article>
<aside class="gl-side">
  {_globe_box(r, c["id"])}
  <p class="gl-coord">{abs(c["lat"]):.2f}° {"N" if c["lat"] >= 0 else "S"}, {abs(c["lon"]):.2f}° {"E" if c["lon"] >= 0 else ("O" if lang == "fr" else "W")}</p>
  <p class="gl-btns"><a class="btn" href="{r.url("cities")}#{c["id"]}">{r.t(("Retour au globe", "Back to the globe"))}</a>""")
    if (c["country"] in C.COUNTRIES or c["country"] == "france"):
        o.append(f' <a class="btn gl-btn2" href="{r.url(c["country"])}">{r.t(("Fiche du pays : ", "Country profile: "))}{e(country)}</a>')
    o.append("</p>\n</aside>\n</div></section>\n</main>\n")
    o.append(footer(r))
    o.append(_globe_scripts(r, [c]) + f'<script src="/arche.js?v={V}"></script>\n<script>{AREA_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


def cities_page(lang):
    r = R(lang)
    path = r.url("cities")
    alt = r.other("cities")
    name = r.t(("Les grandes villes du monde", "Major world cities"))
    title = r.t(("Les grandes villes du monde sur un globe · Archè", "Major world cities on a globe · Archè"))
    desc = r.t(("Un globe à faire tourner : cliquez sur une grande ville pour ouvrir sa fiche, son histoire et sa situation actuelle, avec les sources.",
                "A globe to spin: click a major city to open its profile, its history and its current situation, with sources."))
    home = "/fr/" if lang == "fr" else "/"
    ld = [{"@type": "CollectionPage", "url": SITE + path, "name": name, "description": desc, "inLanguage": lang, "publisher": PUBLISHER,
           "hasPart": [{"@type": "City", "name": r.t(c["name"]), "url": SITE + r.url("city-" + c["id"])} for c in VL.CITIES]},
          crumbs_ld([("Archè", home), (name, path)])]
    o = [head(r, title, desc, path, alt, ld=ld), header(r, "", alt, name)]
    def _cq(c):
        return norm(" ".join([c["name"][0], c["name"][1], c.get("local", ""), c["facts"][0][1][0], c["facts"][0][1][1]]))
    btns = "".join(f'<button type="button" class="ar-tag" data-city-btn="{c["id"]}" data-q="{e(_cq(c))}" aria-pressed="false">{e(r.t(c["name"]))}</button>'
                   for c in sorted(VL.CITIES, key=lambda c: norm(r.t(c["name"]))))
    def tile(c):
        return (
        f'<a class="gl-tile" href="{r.url("city-" + c["id"])}">'
        + (f'<img src="{e(c["photo"]["src"])}" alt="" width="{c["photo"]["w"]}" height="{c["photo"]["h"]}" loading="lazy" decoding="async">' if c.get("photo") else "")
        + f'<span class="gl-eb">{e(r.t(c["facts"][0][1]))}</span><b>{e(r.t(c["name"]))}</b><span class="gl-ps">{e(r.t(c["short"]))}</span></a>')
    order = [g[1] for g, _ in C.GROUPS[:5]]
    regs = sorted({c["region"][1] for c in VL.CITIES}, key=lambda g: order.index(g[1]) if g[1] in order else 99)
    cards = ""
    for g in regs:
        cs = sorted([c for c in VL.CITIES if c["region"][1] == g], key=lambda c: norm(r.t(c["name"])))
        cards += (f'<div class="grp"><h3 class="sub">{e(r.t(g))} <span style="font-weight:400;color:var(--mute)">· {len(cs)}</span></h3>'
                  f'<div class="gl-tiles">{"".join(tile(c) for c in cs)}</div></div>')
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(name)}</p>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{r.t(("Faites tourner le globe et cliquez sur une ville pour ouvrir sa fiche. Mise à jour le ", "Spin the globe and click a city to open its profile. Updated on "))}{r.t(VL.CITIES_DATE)}.</p>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  <div class="gl-find"><label class="vh" for="gq">{r.t(("Rechercher une ville", "Search for a city"))}</label><input id="gq" type="search" autocomplete="off" placeholder="{r.t(("Rechercher une ville ou un pays", "Search for a city or country"))}"><span class="gl-none" hidden>{r.t(("Aucune ville ne correspond.", "No city matches."))}</span></div>
  <div class="gl-tools"><span class="gl-hint">{r.t(("Villes :", "Cities:"))}</span> {btns}</div>
  <div class="gl-stage">
    {_globe_box(r)}
  </div>
  <div class="gl-zoom" role="group" aria-label="{r.t(("Zoom du globe", "Globe zoom"))}">
    <button type="button" data-zoom="in" aria-label="{r.t(("Zoomer", "Zoom in"))}">+</button>
    <button type="button" data-zoom="out" aria-label="{r.t(("Dézoomer", "Zoom out"))}">−</button>
    <button type="button" data-zoom="reset">{r.t(("Vue d'ensemble", "Whole globe"))}</button>
    <button type="button" data-zoom="upright">{r.t(("Redresser le globe", "Straighten the globe"))}</button>
    <button type="button" data-spin hidden>{r.t(("Relancer la rotation", "Resume spinning"))}</button>
  </div>
  <p class="gl-note">{r.t(("Faites glisser pour tourner le globe ; pincez avec deux doigts ou utilisez les boutons pour zoomer. Fond de carte : Natural Earth (domaine public).", "Drag to turn the globe; pinch with two fingers or use the buttons to zoom. Base map: Natural Earth (public domain)."))}</p>
</div></section>
<section class="s"><div class="wrap">
  <h2 class="t">{r.t(("Les villes présentées", "Cities covered"))}</h2>
  <p class="intro full">{r.t(("Une fiche courte par ville : chiffres clés, histoire, situation actuelle et sources. D'autres villes seront ajoutées.", "A short profile for each city: key figures, history, current situation and sources. More cities will be added."))}</p>
  {cards}
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(_globe_scripts(r, VL.CITIES) + f'<script src="/arche.js?v={V}"></script>\n<script>{CITY_FIND_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


CITY_FIND_JS = ("(function(){var q=document.getElementById('gq');if(!q)return;var bs=[].slice.call(document.querySelectorAll('[data-city-btn]')),none=document.querySelector('.gl-none');"
                "function nz(v){return v.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().trim()}"
                "function f(){var v=nz(q.value),n=0;bs.forEach(function(b){var ok=!v||b.dataset.q.indexOf(v)>=0;b.hidden=!ok;if(ok)n++});none.hidden=n>0}"
                "q.addEventListener('input',f);q.addEventListener('keydown',function(ev){if(ev.key==='Enter'){ev.preventDefault();var b=bs.filter(function(x){return !x.hidden})[0];if(b)b.click()}"
                "if(ev.key==='Escape'){q.value='';f()}})})()")


# ---------------------------------------------------------------------------
# Alertes (/fr/alertes/, /alerts/) : bandeaux rouges en cours (C.ALERTS) et alertes retirées.
# _build/alerts_log.json garde la date d'apparition de chaque alerte et, quand une alerte
# disparaît de C.ALERTS, la déplace dans « past » avec sa date de retrait et son dernier texte.
# ---------------------------------------------------------------------------
C.SLUGS.setdefault("alerts", ("alertes", "alerts"))
_ALOG = Path(__file__).parent / "alerts_log.json"
_MFR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
_MEN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def alert_lead(k):
    m = _re.match(r"\s*<b>(.*?)</b>", C.ALERTS[k]["t"][0]) if k in C.ALERTS else None
    return m.group(1) if m else ""


def alert_level(k):
    """Niveau du bandeau de la fiche, fixé dans C.ALERTS ("lv") : rouge (situation critique) ou orange (préoccupante)."""
    return C.ALERTS.get(k, {}).get("lv", "red")


def alert_emoji(k):
    """‼️ pour une alerte rouge (situation critique), ⚠️ pour une alerte orange (préoccupante)."""
    return '<span class="crit">‼️</span>' if alert_level(k) == "red" else "⚠️"


def _iso_label(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return (f"{'1er' if d == 1 else d} {_MFR[m - 1]} {y}", f"{d} {_MEN[m - 1]} {y}")


def alerts_log():
    import datetime as _dt
    today = _dt.date(*TODAY).isoformat()
    try:
        log = json.loads(_ALOG.read_text(encoding="utf-8"))
    except FileNotFoundError:
        log = {"active": {}, "past": []}
    for k in list(log["active"]):
        if k not in C.ALERTS:
            a = log["active"].pop(k)
            d = C.FRANCE if k == "france" else C.COUNTRIES.get(k, {"name": (k, k)})
            log["past"].append({"k": k, "name": list(d["name"]), "start": a["start"], "end": today, "t": a.get("t") or ["", ""], "h": a.get("h", [])})
    import difflib
    def _pl(x):
        return html.unescape(_re.sub(r"<[^>]+>", "", x))
    for k, al in C.ALERTS.items():
        a = log["active"].setdefault(k, {"start": today})
        a["t"] = list(al["t"])
        lv = alert_level(k)
        h = a.setdefault("h", [])
        if h:
            p = h[-1]
            same = difflib.SequenceMatcher(None, _pl(p["t"][0]), _pl(a["t"][0])).ratio() > 0.97
            if same and (p.get("lv") in (None, lv)):
                p["t"], p["lv"] = a["t"], lv  # simple retouche : même version
                continue
            if p["d"] == today:
                p["t"], p["lv"] = a["t"], lv
                continue
        h.append({"d": today, "lv": lv, "t": a["t"]})
    log["past"].sort(key=lambda x: (x["end"], x["start"]), reverse=True)
    _ALOG.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return log


def alerts_page(lang, log):
    import datetime as _dt
    r = R(lang)
    path, alt = r.url("alerts"), r.other("alerts")
    title = r.t(("Alertes : le fil des pays en guerre ou en crise · Archè", "Alerts: the feed of countries at war or in crisis · Archè"))
    desc = r.t(("Le fil daté des avertissements d'Archè : guerres, crises, coups d'État, élections. Les alertes en cours et celles qui ont été levées, jour par jour.",
                "Archè's dated feed of warnings: wars, crises, coups, elections. Current alerts and those that have been lifted, day by day."))
    home = "/fr/" if lang == "fr" else "/"
    DFR = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
    DEN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    def day(iso):
        wd = _dt.date.fromisoformat(iso).weekday()
        a, b = _iso_label(iso)
        return r.t((f"{DFR[wd]} {a}", f"{DEN[wd]} {b}"))
    def nm(k, fb=None):
        d = C.FRANCE if k == "france" else C.COUNTRIES.get(k)
        return r.t(d["name"]) if d else r.t(tuple(fb or (k, k)))
    def both(k, fb=None):
        d = C.FRANCE if k == "france" else C.COUNTRIES.get(k)
        nmv = d["name"] if d else (fb or (k, k))
        return " ".join([nmv[0], nmv[1], C.SEARCH_ALIASES.get(k, "")])
    def split(t):
        m = _re.match(r"\s*<b>(.*?)</b>\s*(.*)", t, flags=_re.S)
        if m:
            return m.group(1).rstrip(" ."), m.group(2)
        m = _re.match(r"(.{3,80}?)\.\s+(.*)", html.unescape(t), flags=_re.S)
        return (e(m.group(1)), e(m.group(2))) if m else ("", t)
    items = []
    for k, al in C.ALERTS.items():
        st = log["active"].get(k, {}).get("start")
        items.append({"date": _vdate(al["d"][0]), "k": k, "live": True, "t": r.t(al["t"]), "st": st})
    for x in log["past"]:
        items.append({"date": x["end"], "k": x["k"], "live": False, "t": r.t(tuple(x["t"])), "st": x["start"], "name": x["name"]})
    # versions précédentes (historique) : chaque changement de texte ou de niveau, à sa date
    _hs = [(k, a.get("h", []), True, None) for k, a in log["active"].items() if k in C.ALERTS] + [(x["k"], x.get("h", []), False, x["name"]) for x in log["past"]]
    for k, h, live, fbn in _hs:
        for i, v in enumerate(h[:-1]):
            nxt = h[i + 1]
            ch = "open" if i == 0 else "up"
            if i > 0 and v.get("lv") and h[i - 1].get("lv") and v["lv"] != h[i - 1]["lv"]:
                ch = "lv"
            items.append({"date": v["d"], "k": k, "live": False, "hist": True, "ch": ch, "lvv": v.get("lv"), "t": r.t(tuple(v["t"])), "st": v["d"], "nx": nxt["d"], "name": fbn})
        if h and len(h) > 1:
            last, prev = h[-1], h[-2]
            if live and last.get("lv") and prev.get("lv") and last["lv"] != prev["lv"]:
                for it in items:
                    if it["k"] == k and it["live"]:
                        it["lvch"] = True
    items.sort(key=lambda x: (0 if x["live"] else 1 if x.get("hist") else 2, norm(nm(x["k"], x.get("name")))))
    items.sort(key=lambda x: x["date"], reverse=True)
    feed, last = [], None
    for x in items:
        if x["date"] != last:
            if last is not None:
                feed.append("</ol></section>")
            feed.append(f'<section class="al-day"><h2 class="al-dh"><time datetime="{x["date"]}">{day(x["date"])}</time></h2><ol class="al-feed">')
            last = x["date"]
        k = x["k"]
        hist = x.get("hist")
        lv = alert_level(k) if x["live"] else (x.get("lvv") or "") if hist else ""
        h, body = split(x["t"])
        link = (k in C.COUNTRIES or k == "france")
        cn = f'<a href="{r.url(k)}">{e(nm(k, x.get("name")))}</a>' if link else e(nm(k, x.get("name")))
        if hist:
            lab = {"open": ("Alerte ouverte", "Alert opened"), "up": ("Mise à jour", "Update"),
                   "lv": ("Passée en rouge", "Raised to red") if lv == "red" else ("Passée en orange", "Lowered to orange")}[x["ch"]]
            tag = f'<span class="al-tag hs">{r.t(lab)}</span>'
            meta = f'{r.t(("Version du ", "Version of "))}{r.t(_iso_label(x["st"]))}{r.t((", remplacée le ", ", replaced on "))}{r.t(_iso_label(x["nx"]))}'
        elif x["live"]:
            tag = f'<span class="al-tag {lv}"><span aria-hidden="true">{alert_emoji(k)}</span> {r.t(("Critique", "Critical") if lv == "red" else ("Préoccupante", "Concerning"))}</span>'
            if x.get("lvch"):
                tag += f' <span class="al-tag hs">{r.t(("Passée en rouge", "Raised to red") if lv == "red" else ("Passée en orange", "Lowered to orange"))}</span>'
            meta = f'{r.t(("Signalée sur Archè depuis le ", "Flagged on Archè since "))}{r.t(_iso_label(x["st"]))}' if x["st"] else ""
        else:
            tag = f'<span class="al-tag off">{r.t(("Levée", "Lifted"))}</span>'
            meta = f'{r.t(("Alerte du ", "Alert from "))}{r.t(_iso_label(x["st"]))}{r.t((" au ", " to "))}{r.t(_iso_label(x["date"]))}'
        feed.append(f'<li class="al-it{" hs" if hist else ""}{" " + lv if lv else " off"}" data-q="{e(norm(both(k, x.get("name"))))}" data-s="{"h" if hist else "on" if x["live"] else "off"}">'
                    f'<p class="al-top">{tag}<b class="al-cn">{cn}</b></p>'
                    + (f'<h3>{h}</h3>' if h else "") + f'<p>{body}</p>' + (f'<p class="al-d">{meta}</p>' if meta else "") + "</li>")
    if last is not None:
        feed.append("</ol></section>")
    def lead(k):
        m = _re.match(r"\s*<b>(.*?)</b>", C.ALERTS[k]["t"][0])
        return m.group(1) if m else ""
    tiers = [(("Pays en guerre", "Countries at war"), lambda l: l.startswith("Pays en guerre"), "war"),
             (("Conflits armés", "Armed conflicts"), lambda l: "en conflit" in l, "cf"),
             (("Touchés par une guerre voisine", "Hit by a nearby war"), lambda l: l.startswith("Région en guerre"), "rg")]
    _t = [t for _, t, _ in tiers]
    tiers.append((("Autres situations critiques", "Other critical situations"), lambda l: not any(t(l) for t in _t), "ot"))
    rows = []
    for lab, test, cls in tiers:
        ks = sorted((k for k in C.ALERTS if alert_level(k) == "red" and test(lead(k))), key=lambda k: norm(nm(k)))
        if ks:
            chips = "".join(f'<a href="{r.url(k)}" data-goatcounter-click="zone-dangereuse-{k}">{e(nm(k))}</a>' for k in ks)
            rows.append(f'<div class="dz-row {cls}"><h3>{r.t(lab)} <span>{len(ks)}</span></h3><div class="dz-chips">{chips}</div></div>')
    danger = (f'<section class="dz" aria-labelledby="dz-t"><div class="wrap"><p class="dz-k" id="dz-t"><span aria-hidden="true">‼️</span> {r.t(("Zones les plus dangereuses", "Most dangerous areas"))}</p>'
              + "".join(rows)
              + f'<p class="dz-n">{r.t(("Classement tiré de l’intitulé de chaque alerte : « Pays en guerre », « en conflit » ou « Région en guerre » ; les autres alertes rouges sont regroupées à la fin. Ce n’est pas un conseil aux voyageurs : pour voyager, consultez les conseils officiels de votre pays.", "Grouping taken from the heading of each alert: country at war, in conflict, or region at war; other red alerts are grouped at the end. This is not travel advice: before travelling, check your own government’s official advice."))}</p></div></section>') if rows else ""
    n_red = sum(1 for k in C.ALERTS if alert_level(k) == "red")
    n_or = len(C.ALERTS) - n_red
    legend = (f'<section class="lv" id="niveaux"><div class="wrap"><p class="lv-h">{r.t(("Deux niveaux d’alerte", "Two alert levels"))}</p><div class="lv-g">'
              f'<div class="lv-i orange"><span class="lv-dot" aria-hidden="true"></span><div><b>⚠️ {r.t(("Orange : situation préoccupante", "Orange: concerning situation"))}</b> <span class="lv-n">{n_or}</span>'
              f'<p>{r.t(("Crise politique ou institutionnelle, transition, élection sous tension, pays divisé : la situation peut évoluer vite, la fiche aussi.", "Political or institutional crisis, transition, tense election, divided country: the situation can change quickly, and so can the profile."))}</p></div></div>'
              f'<div class="lv-i red"><span class="lv-dot" aria-hidden="true"></span><div><b>‼️ {r.t(("Rouge : situation critique", "Red: critical situation"))}</b> <span class="lv-n">{n_red}</span>'
              f'<p>{r.t(("Guerre ou conflit armé, dans le pays ou à ses portes : les informations peuvent être dépassées d’une heure à l’autre.", "War or armed conflict, in the country or on its doorstep: the information may be overtaken from one hour to the next."))}</p></div></div>'
              f'</div></div></section>')
    n_on = sum(1 for x in items if x["live"])
    n_h = sum(1 for x in items if x.get("hist"))
    n_off = len(items) - n_on - n_h
    # carte des alertes
    mk = set(MAP_NAMES.values()) | set(MAP_MICRO)
    MD = {}
    for k in C.ALERTS:
        if k in mk:
            lvk = alert_level(k)
            MD[k] = [nm(k), r.url(k), lvk, r.t(("Rouge : situation critique", "Red: critical situation") if lvk == "red" else ("Orange : situation préoccupante", "Orange: concerning situation")), html.unescape(_re.sub(r"<[^>]+>", "", lead(k)))]
    nomap = [k for k in C.ALERTS if k not in mk]
    amap = (f'<section class="s al-map" id="carte"><div class="wrap">'
            f'<h2 class="t">{r.t(("La carte des alertes", "The alerts map"))}</h2>'
            f'<p class="intro">{r.t(("Les pays en alerte, en rouge ou en orange selon la gravité. Survolez un pays pour voir l’intitulé de son alerte, cliquez pour ouvrir sa fiche.", "Countries under an alert, red or orange depending on how serious it is. Hover over a country to see the heading of its alert, click to open its profile."))}</p>'
            f'<div class="wmap tm" data-src="/map.svg?v={V}" data-label="{e(r.t(("Carte des alertes en cours", "Map of current alerts")))}" data-col=\'{e(json.dumps({"red": "#c62f26", "orange": "#ef8a0c"}))}\'>'
            f'<div class="wmap-bar"><span class="wmap-lg">{r.t(("Gris clair : pas d’alerte", "Light grey: no alert"))}</span>{map_views(r)}</div>'
            f'<div class="wmap-c"></div><div class="wmap-tip" hidden></div>'
            f'<script type="application/json">{json.dumps(MD, ensure_ascii=False).replace("</", "<\\/")}</script></div>'
            f'<ul class="clean tm-lg"><li><i style="background:#c62f26"></i>{r.t(("Rouge : situation critique", "Red: critical situation"))} <b>{sum(1 for v in MD.values() if v[2] == "red")}</b></li>'
            f'<li><i style="background:#ef8a0c"></i>{r.t(("Orange : situation préoccupante", "Orange: concerning situation"))} <b>{sum(1 for v in MD.values() if v[2] == "orange")}</b></li></ul>'
            f'<p class="src">{r.t(("Fond de carte : Natural Earth (domaine public), frontières internationalement reconnues par l’ONU. Les micro-États sont figurés par un point.", "Base map: Natural Earth (public domain), borders as recognised by the UN. Microstates are shown as dots."))}'
            + (f' {r.t(("Absent de la carte : ", "Not on the map: "))}{", ".join(e(nm(k)) for k in nomap)}.' if nomap else "")
            + '</p></div></section>')
    snav = (f'<nav class="secnav" aria-label="{r.t(("Sections de la page", "Page sections"))}"><div class="wrap">'
            + "".join(f'<a href="#{a}">{r.t(b)}</a>' for a, b in [("niveaux", ("Les deux niveaux", "The two levels")), ("dz-t", ("Zones les plus dangereuses", "Most dangerous areas")), ("carte", ("La carte", "The map")), ("fil", ("Le fil des alertes", "The alerts feed"))])
            + '</div></nav>')
    o = [head(r, title, desc, path, alt), header(r, "", alt, r.t(("Alertes", "Alerts")))]
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(("Alertes", "Alerts"))}</p>
    <h1 class="t">{r.t(("Alertes", "Alerts"))}</h1>
    <p class="lead">{r.t(("Quand un pays est en guerre, en crise ou vit un moment qui peut tout changer, sa fiche porte un avertissement, orange ou rouge selon la gravité. Voici le fil de ces alertes, jour par jour : celles en cours, à la date de leur dernière mise à jour, et celles qui ont été levées. La situation peut évoluer très vite : vérifiez toujours la date.", "When a country is at war, in crisis or going through a moment that could change everything, its profile carries a warning, orange or red depending on how serious it is. Here is the feed of those alerts, day by day: current ones, on the date of their latest update, and those that have been lifted. The situation can change very quickly: always check the date."))}</p>
    <p class="al-upd">{r.t(("Dernière mise à jour le ", "Last updated on "))}{r.t(_iso_label(max(_vdate(al['d'][0]) for al in C.ALERTS.values())))}</p>
  </div>
</div>
{snav}
{legend}
{danger}
<main>
{amap}
<section class="s" id="fil"><div class="wrap al-wrap">
  <h2 class="t">{r.t(("Le fil des alertes", "The alerts feed"))}</h2>
  <div class="al-find"><label class="vh" for="alq">{r.t(("Rechercher un pays", "Search for a country"))}</label><input id="alq" type="search" autocomplete="off" placeholder="{r.t(("Rechercher un pays", "Search for a country"))}">
  <div class="al-fl" role="group" aria-label="{r.t(("Filtrer les alertes", "Filter alerts"))}"><button type="button" data-f="" aria-pressed="true">{r.t(("Toutes", "All"))} · {len(items)}</button><button type="button" data-f="on" aria-pressed="false">{r.t(("En cours", "Current"))} · {n_on}</button><button type="button" data-f="h" aria-pressed="false">{r.t(("Historique", "History"))} · {n_h}</button><button type="button" data-f="off" aria-pressed="false">{r.t(("Levées", "Lifted"))} · {n_off}</button></div></div>
  <p class="al-none" hidden>{r.t(("Aucune alerte ne correspond.", "No alert matches."))}</p>
  {"".join(feed)}
  <p class="al-note">{r.t(("Le suivi des alertes commence le 7 décembre 2026 : une situation plus ancienne, comme la guerre en Ukraine, apparaît à partir de cette date. L’historique garde chaque version d’une alerte quand son texte ou son niveau change ; les simples retouches de forme ne sont pas comptées.", "Alert tracking starts on 7 December 2026: an older situation, such as the war in Ukraine, appears from that date. The history keeps each version of an alert when its text or level changes; minor wording fixes are not counted."))}</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n<script>{AL_FIND_JS}</script>\n<script>{MAPS_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


AL_FIND_JS = ("(function(){var q=document.getElementById('alq');if(!q)return;var its=[].slice.call(document.querySelectorAll('.al-it')),days=[].slice.call(document.querySelectorAll('.al-day')),bs=[].slice.call(document.querySelectorAll('[data-f]')),none=document.querySelector('.al-none'),fl='';"
              "function nz(v){return v.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().trim()}"
              "function f(){var v=nz(q.value),n=0;its.forEach(function(c){var ok=(!v||c.dataset.q.indexOf(v)>=0)&&(!fl||c.dataset.s===fl);c.hidden=!ok;if(ok)n++});"
              "days.forEach(function(d){d.hidden=!d.querySelector('.al-it:not([hidden])')});none.hidden=n>0}"
              "bs.forEach(function(b){b.addEventListener('click',function(){fl=b.dataset.f;bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});f()})});"
              "q.addEventListener('input',f);q.addEventListener('keydown',function(ev){if(ev.key==='Escape'){q.value='';f()}})})()")


def legal_page(lang):
    r = R(lang)
    path = r.url("legal")
    alt = r.other("legal")
    title = r.t(("Mentions légales · Archè", "Legal notice · Archè"))
    desc = r.t(("Qui publie et héberge Archè, à qui appartient quoi, et comment vos données sont traitées.",
                "Who publishes and hosts Archè, who owns what, and how your data is handled."))
    home = "/fr/" if lang == "fr" else "/"
    secs = legal_sections()
    o = [head(r, title, desc, path, alt), header(r, "", alt, r.t(("Mentions légales", "Legal notice")))]
    toc = "".join(f'<a href="#{sid}">{i}. {e(r.t(t_))}</a>' for i, (sid, t_, _) in enumerate(secs, 1))
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Mentions légales', 'Legal notice'))}</p>
    <h1 class="t">{r.t(('Mentions légales', 'Legal notice'))}</h1>
    <p class="lead">{r.t(("Qui publie et héberge Archè, à qui appartient quoi, et comment vos données sont traitées. Dernière mise à jour le ", "Who publishes and hosts Archè, who owns what, and how your data is handled. Last updated on "))}{r.t(LEGAL_DATE)}.</p>
  </div>
</div>
<nav class="secnav" aria-label="{r.t(('Sections de la page', 'Sections of this page'))}"><div class="wrap">{toc}</div></nav>
<main>
""")
    o.append(doc_sections(r, secs, facts=LEGAL_FACTS))
    o.append("</main>\n")
    o.append(footer(r))
    o.append(f'<script src="/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)

# ---------------------------------------------------------------------------
# Dates de vérification de chaque fiche (verification.json), lues par l'espace Archè du SaaS
# (/saas-arche/, page « To re-check ») : rien de nouveau n'y est publié, ce sont les dates des bandeaux.
# ---------------------------------------------------------------------------
def _vdate(label):
    m = _re.match(r"(\d{1,2})(?:er)?\s+([a-zéû]+)\s+(\d{4})", label.strip().lower())
    if not m or m.group(2) not in _MONTHS:
        raise SystemExit(f"Date de vérification illisible : {label}")
    return f"{int(m.group(3)):04d}-{_MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"


def verification_json():
    fr, en = R("fr"), R("en")
    group = {k: g for g, ks in C.GROUPS for k in ks}
    out = []
    def add(k, name, d, fu, eu, about=False):
        g = group.get(k, ("", ""))
        out.append({"k": k + ("-about" if about else ""), "name": list(name), "about": about, "group": list(g),
                    "date": _vdate(d[0]), "label": list(d), "fr": fu, "en": eu})
    for k, d in C.COUNTRIES.items():
        add(k, d["name"], d.get("date", C.DATE), fr.url(k), en.url(k))
    for k, a in C.ABOUT.items():
        add(k, C.COUNTRIES[k]["name"], a.get("date", C.DATE), about_url(fr, k), about_url(en, k), True)
    # France : fiche écrite à la main, la date est lue dans son bandeau
    t = (ROOT / "fr" / "france" / "index.html").read_text(encoding="utf-8")
    m = _re.search(r"Informations vérifiées le ([^;<]+)", t)
    lab = m.group(1).strip() if m else C.DATE[0]
    m = _re.search(r"Information checked on ([^;<]+)", (ROOT / "france" / "index.html").read_text(encoding="utf-8"))
    add("france", ("France", "France"), (lab, m.group(1).strip() if m else C.DATE[1]), fr.url("france"), en.url("france"))
    out.sort(key=lambda x: (x["date"], norm(x["name"][0])))
    f = ROOT / "verification.json"
    f.write_text(json.dumps({"pages": out}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print("écrit", f.relative_to(ROOT))


# Alertes de l'espace Archè du SaaS (alerts.json, lu par /saas-arche/ sur novacorporate.eu) :
# bandeaux rouges, échéances des prochains jours et échéances passées à compléter. Tout est déjà public
# sur le site ; le sujet ntfy des notifications, lui, reste un secret GitHub et n'apparaît nulle part ici.
# ---------------------------------------------------------------------------
def alerts_json(days=45):
    import datetime as _dt
    fr, en = R("fr"), R("en")
    plain = lambda x: html.unescape(_re.sub(r"<[^>]+>", "", x)).strip()
    banners = []
    for k, al in C.ALERTS.items():
        d = C.FRANCE if k == "france" else C.COUNTRIES.get(k)
        if not d:
            continue
        banners.append({"k": k, "name": list(d["name"]), "date": _vdate(al["d"][0]), "label": list(al["d"]),
                        "text": [plain(al["t"][0]), plain(al["t"][1])], "fr": fr.url(k), "en": en.url(k)})
    banners.sort(key=lambda x: (x["date"], norm(x["name"][0])))
    # mêmes échéances dans les deux langues : appariées par fiche et par date, dans l'ordre des fiches
    def grouped(r):
        g = {}
        for x in calendar_items(r, include_past=True):
            g.setdefault((x["k"], x["key"], x["end"]), []).append(x)
        return g
    gf, ge = grouped(fr), grouped(en)
    today = _dt.date(*TODAY)
    limit = today + _dt.timedelta(days=days)
    def iso(key):
        return f"{key[0]:04d}-{key[1]:02d}-{key[2]:02d}" if key[2] and key[1] <= 12 else None
    upcoming, done = [], []
    for gk, xs in gf.items():
        ys = ge.get(gk, xs)
        for i, x in enumerate(xs):
            y = ys[i] if i < len(ys) else x
            k, key, end = gk
            row = {"k": k, "name": [x["name"], y["name"]], "d": [x["d"], y["d"]], "h": [x["h"], y["h"]],
                   "date": iso(key), "end": iso(end), "month": f"{key[0]:04d}-{min(key[1], 12):02d}" if key[1] <= 12 else None,
                   "el": x["el"], "hot": bool(x["hot"]), "fr": fr.url(k), "en": en.url(k)}
            if is_past(end):
                done.append(row)
            elif row["date"] and _dt.date.fromisoformat(row["date"]) <= limit:
                upcoming.append(row)
            elif not row["date"] and key[1] <= 12 and (key[0], key[1]) == today.timetuple()[:2]:
                upcoming.append(row)
    upcoming.sort(key=lambda x: (x["date"] or x["month"] + "-32", norm(x["name"][0])))
    done.sort(key=lambda x: (x["end"] or x["month"] or "", norm(x["name"][0])), reverse=True)
    f = ROOT / "alerts.json"
    f.write_text(json.dumps({"today": today.isoformat(), "days": days, "banners": banners, "upcoming": upcoming, "to_complete": done},
                            ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print("écrit", f.relative_to(ROOT))


def is_election(it):
    return bool(_ELEC.search(it["h"][0] + " " + it["h"][1])) if isinstance(it["h"], tuple) else bool(_ELEC.search(it["h"]))


def countdown(r, it):
    """« Dans 18 jours » au-dessus d'une élection ou d'un référendum daté au jour près, à moins d'un an.
    Le site est régénéré chaque nuit (arche-daily.yml) : le compte reste juste."""
    import datetime as _dt
    key = date_key(it["d"][1]) or date_key(it["d"][0])
    if not key or not key[2] or key[1] > 12 or not is_election(it):
        return ""
    n = (_dt.date(*key) - _dt.date(*TODAY)).days
    if n < 0 or n > 365:
        return ""
    lab = r.t(("Aujourd'hui", "Today")) if n == 0 else r.t(("Demain", "Tomorrow")) if n == 1 else r.t((f"Dans {n} jours", f"In {n} days"))
    return f'<em class="cdn">{lab}</em>'


def election_events(r, slug, d, path):
    """Données structurées Event (schema.org) pour les élections et référendums à venir d'une fiche."""
    out = []
    name = r.t(d["name"])
    for it in upcoming((d.get("agenda") or {}).get("next", [])):
        key = date_key(it["d"][1]) or date_key(it["d"][0])
        if not key or key[1] > 12 or not is_election(it):
            continue
        iso = f"{key[0]:04d}-{key[1]:02d}" + (f"-{key[2]:02d}" if key[2] else "")
        out.append({"@type": "Event", "name": r.t((f"{name} : {r.t(it['h'])}", f"{name}: {r.t(it['h'])}")), "startDate": iso,
                    "description": r.t(it.get("p", ("", ""))) or r.t(it["h"]), "eventStatus": "https://schema.org/EventScheduled",
                    "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                    "location": {"@type": "Place", "name": name, "address": {"@type": "PostalAddress", "addressCountry": FLAG_ISO.get(slug, "").upper() or name}},
                    "organizer": {"@type": "Organization", "name": name}, "url": SITE + path + "#agenda", "inLanguage": r.lang})
    return out


# ---------------------------------------------------------------------------------------------
# Flux RSS
def ics_paths(lang):
    return ("/fr/calendrier.ics", "/fr/elections.ics") if lang == "fr" else ("/calendar.ics", "/elections.ics")


def ics_feed(lang):
    """Agendas à importer ou à suivre (Apple Calendrier, Google Agenda, Outlook) : toutes les échéances datées au jour près, et les élections seules."""
    import datetime as _dt
    import hashlib as _hl
    r = R(lang)
    items = [x for x in calendar_items(r) if x["key"][2] and x["key"][1] <= 12 and x["end"][2] and x["end"][1] <= 12]
    stamp = _dt.datetime(*TODAY).strftime("%Y%m%dT000000Z")
    def esc(t):
        return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")
    def fold(line):
        b = line.encode("utf-8")
        out, cur = [], b""
        for ch in line:
            c = ch.encode("utf-8")
            if len(cur) + len(c) > (75 if not out else 74):
                out.append(cur)
                cur = b""
            cur += c
        out.append(cur)
        return b"\r\n ".join(out).decode("utf-8")
    for path, only_el, name in ((ics_paths(lang)[0], False, r.t(("Archè · calendrier politique", "Archè · political calendar"))),
                                (ics_paths(lang)[1], True, r.t(("Archè · élections", "Archè · elections")))):
        ev = []
        for x in items:
            if only_el and not x["el"]:
                continue
            d0 = _dt.date(*x["key"])
            d1 = _dt.date(*x["end"]) + _dt.timedelta(days=1)
            url = SITE + r.url(x["k"]) + "#agenda"
            uid = _hl.md5(f'{x["k"]}|{x["key"]}|{x["h"]}'.encode()).hexdigest() + "@archepedia.eu"
            desc = (x["p"] + "\n\n" if x["p"] else "") + r.t(("Source et contexte : ", "Source and context: ")) + url
            ev += ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{d0:%Y%m%d}", f"DTEND;VALUE=DATE:{d1:%Y%m%d}",
                   "SUMMARY:" + esc(f'{x["name"]} : {x["h"]}' if lang == "fr" else f'{x["name"]}: {x["h"]}'),
                   "DESCRIPTION:" + esc(desc), f"URL:{url}", "TRANSP:TRANSPARENT", "END:VEVENT"]
        lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Archè//archepedia.eu//" + lang.upper(), "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
                 "X-WR-CALNAME:" + esc(name), "X-WR-TIMEZONE:Europe/Paris", "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H"] + ev + ["END:VCALENDAR"]
        f = ROOT / path.lstrip("/")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(("\r\n".join(fold(l) for l in lines) + "\r\n").encode("utf-8"))


def ics_tools(r, which):
    """Boutons : s'abonner (l'agenda se met à jour tout seul) ou télécharger le fichier."""
    path = ics_paths(r.lang)[which]
    host = SITE.split("//", 1)[1]
    return (f'<a class="btn" href="webcal://{host}{path}">{r.t(("Ajouter à mon agenda", "Add to my calendar"))}</a>'
            f'<a class="btn" href="https://calendar.google.com/calendar/render?cid=webcal://{host}{path}" target="_blank" rel="noopener">{r.t(("Google Agenda", "Google Calendar"))}</a>'
            f'<a class="btn" href="{path}" download>{r.t(("Télécharger (.ics)", "Download (.ics)"))}</a>')


def ics_note(r):
    return (f'<p class="ics-n">{r.t(("« Ajouter à mon agenda » abonne votre application de calendrier (Apple, Outlook…) : les dates se mettent à jour d\'elles-mêmes. Seules les échéances fixées au jour près y figurent.", "“Add to my calendar” subscribes your calendar app (Apple, Outlook…): dates update by themselves. Only dates set to the day are included."))}</p>')


def rss_feed(lang):
    """Flux RSS des actualités des fiches et des articles (les 60 plus récents)."""
    r = R(lang)
    items = []
    fiches = list(C.COUNTRIES.items()) + [("france", C.FRANCE)]
    for k, d in fiches:
        for it in (d.get("agenda") or {}).get("news", []):
            dk = date_key(it["d"][0])
            try:
                dd = _dt.date(*dk) if dk and dk[0] > 1000 and dk[1] and dk[2] else None
            except ValueError:
                dd = None
            if not dd or dd > _dt.date(2026, 12, 16):
                continue
            items.append((dd, f'{r.t(d["name"])} : {r.t(it["h"])}' if r.lang == "fr" else f'{r.t(d["name"])}: {r.t(it["h"])}', r.t(it["p"]), SITE + r.url(k) + "#agenda"))
    for a in AR.ARTICLES:
        dk = date_key(a["date"][0])
        try:
            dd = _dt.date(*dk)
        except Exception:
            continue
        items.append((dd, r.t(a["title"]), r.t(a["summary"]), SITE + _art_url(r, a)))
    items.sort(key=lambda x: x[0], reverse=True)
    from email.utils import format_datetime
    rows = []
    for dd, t, p, u in items[:60]:
        pub = format_datetime(_dt.datetime(dd.year, dd.month, dd.day, 12, 0, tzinfo=_dt.timezone.utc))
        rows.append(f"<item><title>{html.escape(t)}</title><link>{html.escape(u)}</link><guid isPermaLink=\"false\">{html.escape(u + '|' + dd.isoformat() + '|' + t[:60])}</guid><pubDate>{pub}</pubDate><description>{html.escape(p)}</description></item>")
    home = SITE + ("/fr/" if lang == "fr" else "/")
    feed = (f'<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/xsl" href="/rss.xsl"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{r.t(("Archè · actualités politiques", "Archè · political news"))}</title>'
            f'<link>{home}</link><atom:link href="{SITE}/{"fr/" if lang == "fr" else ""}rss.xml" rel="self" type="application/rss+xml"/>'
            f'<description>{r.t(("Les dernières actualités des fiches pays et les nouveaux articles d’Archè.", "The latest news from Archè country profiles and new articles."))}</description><language>{lang}</language>'
            + "".join(rows) + "</channel></rss>\n")
    out = ROOT / ("fr/rss.xml" if lang == "fr" else "rss.xml")
    out.write_text(feed, encoding="utf-8")



def sitemap():
    """sitemap.xml généré : toutes les pages publiées (hors redirections), avec leurs versions FR/EN et leur date de modification."""
    try:
        upd = json.loads((ROOT / "updates.json").read_text(encoding="utf-8")).get("pages", {})
    except Exception:
        upd = {}
    rows = []
    for f in sorted(ROOT.rglob("index.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("_build/", "saas/", ".")):
            continue
        t = f.read_text(encoding="utf-8")[:6000]
        if 'name="robots" content="noindex"' in t:
            continue
        m = _re.search(r'<link rel="canonical" href="([^"]+)"', t)
        if not m:
            continue
        alts = _re.findall(r'<link rel="alternate" hreflang="([a-zA-Z-]+)" href="([^"]+)"', t)
        p = "/" + rel[: -len("index.html")]
        mod = (upd.get(p) or "")[:10] or f"{TODAY[0]:04d}-{TODAY[1]:02d}-{TODAY[2]:02d}"
        links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>' for l, h in alts)
        rows.append(f"  <url>\n    <loc>{m.group(1)}</loc>{links}\n    <lastmod>{mod}</lastmod>\n  </url>")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                      + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")
    print("écrit sitemap.xml :", len(rows), "adresses")


WRITTEN = set()


def write(path, text):
    f = ROOT / path.strip("/") / "index.html"
    WRITTEN.add(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")
    print("écrit", f.relative_to(ROOT))


# Schéma « Qui fait quoi » de chaque fiche (modèle : fiche France)
def _chamber_fams(slug):
    out = {"lower": [], "upper": []}
    for row in CAT.get(slug, {}).get("sys", []):
        if len(row) < 3:
            continue
        key = "upper" if "Upper" in row[1] else "lower" if ("Lower" in row[1] or "Unicameral" in row[1]) else None
        if key:
            out[key] = [SC.sys_fr(ln)[2] for ln in row[2].split("\n") if ln.strip().strip("*").strip()]
    return out


def pouvoirs_fig(r, slug, d):
    if slug in ("eu", "un"):
        import c_orgfig
        return c_orgfig.fig(r, slug)
    import c_cartes as _CC
    import c_pouvoirs as PW
    rg = {kk: t for t, ks in _CC.REGIME.items() for kk in ks}
    try:
        m = PW.model(slug, d, rg.get(slug), DIRECT_PRES, _chamber_fams(slug))
    except Exception:
        m = None
    if not m:
        return ""
    return (f'<h3 class="sub" id="pouvoirs">{r.t(("Qui fait quoi", "Who does what"))}</h3>'
            f'<div class="fig" role="img" aria-label="{e(PW.aria(r, m))}">{PW.svg(r, m)}</div>'
            f'<p class="fig-n">{r.t(("Schéma simplifié : il montre qui élit, qui nomme et qui peut renverser qui. Les règles détaillées sont dans les rubriques de la fiche et leurs sources.", "Simplified diagram: it shows who elects, who appoints and who can bring down whom. The detailed rules are in the sections of this profile and their sources."))}</p>')


# Comparer : lignes construites automatiquement à partir des fiches sans entrée écrite à la main
_HOS = ["Guide suprême", "Roi", "Reine", "Empereur", "Émir", "Sultan", "Chef de l'État", "Chef de l'État et du Parti", "Président de l'État",
        "Président de la transition", "Président du Faso", "Président", "Présidente", "Président par intérim", "Présidente par intérim", "Coprésidents", "Coprésident", "Coprésidente"]
_HOG = ["Premier ministre", "Première ministre", "Chef du gouvernement", "Cheffe du gouvernement", "Prince héritier et Premier ministre",
        "Vice-président et Premier ministre", "Président du Conseil des ministres"]
_COAL = ["Coalition", "Majorité", "Gouvernement", "Parti au pouvoir", "Parti dirigeant"]
_NA = ("—", "—")


def _facts(d):
    return {f[0][0]: f for f in d.get("facts", [])}


def _fv(f):
    return [f[1], f[2] if len(f) > 2 and f[2] else ("", "")]


def auto_cmp(k):
    d = C.COUNTRIES[k]
    F = _facts(d)
    out = {"name": d["name"]}
    out["regime"] = _fv(F["Régime"]) if "Régime" in F else (_fv(F["Statut"]) if "Statut" in F else [_NA, ("", "")])
    hos = next((F[l] for l in _HOS if l in F), None)
    if hos:
        out["state"] = [hos[1], (hos[0][0] + (" · " + hos[2][0] if len(hos) > 2 and hos[2] and hos[2][0] else ""),
                                 hos[0][1] + (" · " + hos[2][1] if len(hos) > 2 and hos[2] and hos[2][1] else ""))]
    else:
        out["state"] = [_NA, ("", "")]
    hog = next((F[l] for l in _HOG if l in F), None)
    if hog is None and hos is not None and hos[0][0] == "Guide suprême" and "Président" in F:
        hog = F["Président"]
    if hog is None:
        for pp in (d.get("gov") or {}).get("people", []):
            rl = pp.get("role", ("", ""))
            if any(x in rl[0] for x in ("Premier ministre", "Première ministre", "Chef du gouvernement", "Cheffe du gouvernement")):
                hog = (rl, (pp["name"], pp["name"]), ("", ""))
                break
    if hog:
        out["gov"] = [hog[1], (hog[0][0] + (" · " + hog[2][0] if len(hog) > 2 and hog[2] and hog[2][0] else ""),
                               hog[0][1] + (" · " + hog[2][1] if len(hog) > 2 and hog[2] and hog[2][1] else ""))]
    elif hos:
        out["gov"] = [("Le chef de l'État", "The head of state"), ("Pas de Premier ministre", "No prime minister")]
    else:
        out["gov"] = [_NA, ("", "")]
    coal = next((F[l] for l in _COAL if l in F), None)
    out["coalition"] = _fv(coal) if coal else [_NA, ("", "")]
    ch = (d.get("parl") or {}).get("chambers") or []
    def cham(c):
        tot = sum(g[2] for g in c.get("groups", []))
        nm = c["name"]
        main = (f"{nm[0]}, " + f"{tot:,}".replace(",", " ") + " sièges", f"{nm[1]}, {tot:,} seats") if tot else nm
        sub = (f"Majorité : {c['maj']}", f"Majority: {c['maj']}") if c.get("maj") else ("", "")
        return [main, sub]
    if ch:
        out["lower"] = cham(ch[0])
        out["upper"] = cham(ch[1]) if len(ch) > 1 else [("Aucune", "None"), ("Parlement à une chambre", "Single-chamber parliament")]
    elif "Parlement" in F:
        out["lower"] = _fv(F["Parlement"])
        out["upper"] = [_NA, ("", "")]
    else:
        out["lower"] = [_NA, ("", "")]
        out["upper"] = [_NA, ("", "")]
    fam = scrutin_fam(k)
    out["system"] = [(SC.FAM[fam][0], SC.FAM[fam][1]), ("", "")] if fam in SC.FAM else [_NA, ("", "")]
    import c_cartes as _CC
    import c_fall as _CF
    _rg = {kk: t for t, ks in _CC.REGIME.items() for kk in ks}
    out["fall"] = _CF.fall(k, _rg) or [_NA, ("", "")]
    last = next((F[l] for l in ("Dernière élection", "Dernières législatives", "Dernières élections") if l in F), None)
    leg = CAT.get(k, {}).get("leg")
    def lab(f):
        sub = f[2] if len(f) > 2 and f[2] else ("", "")
        return [f[1], (f[0][0] + (" · " + sub[0] if sub[0] else ""), f[0][1] + (" · " + sub[1] if sub[1] else ""))]
    if last:
        out["last"] = lab(last)
    elif leg and leg.get("y"):
        tn = leg.get("turnout")
        out["last"] = [(f"Législatives, {leg['y']}", f"Legislative, {leg['y']}"),
                       ((f"Participation : {str(round(tn, 1)).replace('.', ',')} %", f"Turnout: {round(tn, 1)}%") if tn else ("", ""))]
    else:
        out["last"] = [_NA, ("", "")]
    nxt = next((f for l, f in F.items() if l.startswith("Prochain")), None)
    out["next"] = lab(nxt) if nxt else [_NA, ("", "")]
    if ch and ch[0].get("groups"):
        out["stack"] = {"h": ch[0]["name"], "items": [(g[1], g[2], g[3]) for g in ch[0]["groups"]]}
    return out


def extend_cmp():
    for k in C.ORDER:
        d = C.COUNTRIES.get(k)
        orgs = {kk for g, ks in C.GROUPS if g[0] in ("Organisations internationales", "Organisations régionales", "Institutions et organes internes") for kk in ks}
        if k in C.CMP or not d or k in orgs or "organisations" in d.get("region", ("", ""))[0].lower():
            continue
        C.CMP[k] = auto_cmp(k)


def main():
    extend_cmp()
    _alog = alerts_log()
    for slug, d in C.COUNTRIES.items():
        for lang in ("fr", "en"):
            write(*country_page(slug, d, lang))
    for slug in C.ABOUT:
        for lang in ("fr", "en"):
            write(*about_page(slug, lang))
    for lang in ("fr", "en"):
        write(*country_page("france", C.FRANCE, lang))
    for lang in ("fr", "en"):
        write(*compare_page(lang))
        write(*home_page(lang))
        write(*calendar_page(lang))
        write(*updates_page(lang))
        write(*maps_page(lang))
        write(*legal_page(lang))
        write(*method_page(lang))
        write(*cities_page(lang))
        for _v in VL.CITIES:
            write(*city_page(_v, lang))
        write(*courses_page(lang))
        import c_cours as _CO
        for _c in _CO.COURSES:
            write(*course_page(_c, lang))
        write(*understand_page(lang))
        write(*articles_index_page(lang))
        for art in AR.ARTICLES:
            write(*article_page(art, lang))
        write(*warrants_page(lang))
        write(*alerts_page(lang, _alog))
        write(*leaders_page(lang))
        rss_feed(lang)
        ics_feed(lang)
        for pg in elections_pages(lang):
            write(*pg)
        (ROOT / f"search-{lang}.json").write_text(json.dumps(search_index(lang), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    map_svg()
    verification_json()
    alerts_json()
    def stub(src, dst, lang="en"):
        f = ROOT / src.strip("/") / "index.html"
        WRITTEN.add(f)
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>Archè</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{dst}"><script>location.replace("{dst}"+location.hash)</script><meta http-equiv="refresh" content="0; url={dst}"></head><body><a href="{dst}">Archè</a></body></html>\n', encoding="utf-8")
    # old addresses (French at the root, English under /en/) now point to the new ones
    for _v in VL.CITIES:  # ancienne adresse des villes : /fr/villes-du-monde/<ville>/
        stub("/fr/" + C.SLUGS["cities"][0] + "/" + _v["slug"][0] + "/", R("fr").url("city-" + _v["id"]), "fr")
        stub("/" + C.SLUGS["cities"][1] + "/" + _v["slug"][1] + "/", R("en").url("city-" + _v["id"]))
    stub("/home/", "/")
    stub("/fr/home/", "/fr/", "fr")
    stub("/en/", "/")
    stub("/en/home/", "/")
    stub("/en/france/", "/france/")
    for k in ("germany", "uk", "spain", "italy", "eu", "compare", "usa", "russia"):
        fr, en = C.SLUGS[k]
        stub(f"/en/{en}/", f"/{en}/")
        if fr != en:
            stub(f"/{fr}/", f"/fr/{fr}/", "fr")
    # article « Élections 2027 » retiré (doublon de la page des prochaines élections)
    stub("/articles/elections-2027/", "/upcoming-elections/")
    stub("/fr/articles/elections-2027/", "/fr/prochaines-elections/", "fr")
    # pages orphelines (plus produites par le build) : signalées pour nettoyage
    _skip = {"_build", ".git", "node_modules"}
    orph = [f for f in ROOT.rglob("index.html") if not (set(f.relative_to(ROOT).parts) & _skip) and f not in WRITTEN]
    # élection passée : sa page n'est plus produite, l'ancienne adresse renvoie vers la fiche du pays
    _by = {}
    for k in list(C.COUNTRIES) + ["france"]:
        fr_, en_ = C.SLUGS.get(k, (k, k))
        _by[("fr", fr_)] = k
        _by[("en", en_)] = k
    for f in list(orph):
        rel = f.relative_to(ROOT).parent.parts
        for lang, base in (("fr", ("fr", C.SLUGS["elections"][0])), ("en", (C.SLUGS["elections"][1],)), ("en", ("en",))):
            if rel[:-1] == base and (lang, rel[-1]) in _by:
                stub("/" + "/".join(rel) + "/", R(lang).url(_by[(lang, rel[-1])]), lang)
                orph.remove(f)
                break
    if orph:
        print("PAGES ORPHELINES :", " ".join(str(f.relative_to(ROOT).parent) for f in sorted(orph)))
    sitemap()


if __name__ == "__main__":
    main()
