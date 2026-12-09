# Archè

La vie politique du monde expliquée simplement, en français et en anglais : [archepedia.eu](https://archepedia.eu). Une création Nova Civic.

- Les pages sont générées par `python3 _build/build.py` à partir des fiches `_build/c_*.py` et de `_build/countries.py`. La fiche France aussi : en-tête, dates et actualité dans `_build/c_france.py`, le reste dans `_build/france/corps.fr.html` et `corps.en.html`. Le générateur écrit aussi une page par élection (`/elections/`, `/fr/elections/`) et `sitemap.xml`.
- Le site est publié par GitHub Pages depuis la branche `main`.
- Les automatisations sont dans `.github/workflows/` :
  - `arche-updates.yml` relève les dates de modification ;
  - `arche-elus.yml` met à jour les élus français chaque lundi ;
  - `arche-daily.yml` régénère le site chaque nuit (échéances passées retirées) ;
  - `arche-notify.yml` envoie les notifications ntfy et a besoin du secret `NTFY_TOPIC`.
