# Manual Odoo

Manualele Terrabit Solutions pentru Odoo, în limba română, cu traducere în engleză. Fiecare versiune Odoo are ramura ei; aceasta este `20.0`.

Repo-ul este în lucru: conține capitolul Casierie și primele articole din capitolul Vânzări.

Site-ul: <https://dhongu.github.io/manual-odoo/20.0/>. Versiunea în engleză este în subfolderul [`en/`](https://dhongu.github.io/manual-odoo/20.0/en/). Ambele se actualizează automat după fiecare merge în `20.0`.

## Cum corectați un articol

1. Deschideți articolul din `content/` și modificați textul (Markdown).
2. Puneți capturile în folderul `images/` al capitolului, numai cu date demonstrative.
3. Deschideți un pull request către ramura `20.0`. Verificarea automată generează site-ul și semnalează linkurile sau imaginile lipsă.

## Paginile de proces

`content/procese.md` și folderul `content/procese/` sunt generate din catalogul intern de procese. Nu le modificați aici: la următoarea generare, modificarea se pierde. Codul de la finalul unui articol, de exemplu `**Proces:** VZ001`, devine automat link dacă procesul are pagină.

## Cum traduceți un articol

Articolele se scriu în română. Traducerea în engleză este în `locale/en/LC_MESSAGES/`, câte un fișier `.po` pentru fiecare articol.

1. După ce modificați un articol, rulați `.venv/bin/python tools/traduceri.py actualizeaza`. Textele schimbate sunt marcate `fuzzy`.
2. Completați `msgstr`, apoi ștergeți marcajul `fuzzy`. Pentru butoane, câmpuri și meniuri folosiți termenul exact din Odoo în engleză.
3. La titlurile numerotate, scrieți `1\\. Titlu`. Altfel, titlul rămâne în română.
4. Rulați `.venv/bin/python tools/traduceri.py verifica`.

Textele netraduse sau marcate `fuzzy` apar în română și nu opresc publicarea.

## Cum generați site-ul local

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/sphinx-build -c . -d _build/doctrees -W --keep-going -n -b html content _build/html
MANUAL_LIMBA=en .venv/bin/sphinx-build -c . -d _build/doctrees-en -W --keep-going -n -b html content _build/html/en
python3 -m http.server 8123 --bind 127.0.0.1 --directory _build/html
```

Este nevoie de Python 3.11 sau mai nou.
