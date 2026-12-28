# Manual Odoo

Manualele Terrabit Solutions pentru Odoo, în limba română. Fiecare versiune Odoo are ramura ei; aceasta este `20.0`.

Repo-ul este în lucru: conține primele articole din capitolul Casierie.

Site-ul: <https://dhongu.github.io/manual-odoo/20.0/>. Se actualizează automat după fiecare merge în `20.0`.

## Cum corectați un articol

1. Deschideți articolul din `content/` și modificați textul (Markdown).
2. Puneți capturile în folderul `images/` al capitolului, numai cu date demonstrative.
3. Deschideți un pull request către ramura `20.0`. Verificarea automată generează site-ul și semnalează linkurile sau imaginile lipsă.

## Cum generați site-ul local

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/sphinx-build -c . -W --keep-going -n -b html content _build/html
python3 -m http.server 8123 --bind 127.0.0.1 --directory _build/html
```

Este nevoie de Python 3.11 sau mai nou.
