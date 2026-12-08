# Archè

La vie politique du monde expliquée simplement, en français et en anglais : [archepedia.eu](https://archepedia.eu). Une création Nova Civic.

- Les pages sont générées par `python3 _build/build.py` à partir des fiches `_build/c_*.py` et de `_build/countries.py`. Les fiches France (`france/` et `fr/france/`) sont écrites à la main.
- Le site est publié par GitHub Pages depuis la branche `main`.
- Les automatisations sont dans `.github/workflows/` :
  - `arche-updates.yml` relève les dates de modification ;
  - `arche-elus.yml` met à jour les élus français chaque lundi ;
  - `arche-notify.yml` envoie les notifications ntfy et a besoin du secret `NTFY_TOPIC`.
