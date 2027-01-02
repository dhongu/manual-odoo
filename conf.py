"""Manualul Terrabit pentru Odoo: configurarea Sphinx.

Limba se alege cu variabila de mediu MANUAL_LIMBA: „ro” (implicit) sau „en”.
"""

import os

LIMBA = os.environ.get("MANUAL_LIMBA", "ro")
ADRESA = "https://dhongu.github.io/manual-odoo/20.0/"
# Limba sursă este la rădăcina versiunii, celelalte într-un subfolder: 20.0/ și 20.0/en/.
LIMBI = {"ro": ("Română", ""), "en": ("English", "en/")}

project = "Manual Odoo"
author = "Terrabit Solutions"
copyright = "2026, Terrabit Solutions"
release = version = "20.0"
language = LIMBA
locale_dirs = ["../locale"]
gettext_compact = False

extensions = ["myst_parser", "sphinx_copybutton"]
source_suffix = {".md": "markdown"}
root_doc = "index"
myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3

html_theme = "furo"
html_title = {"ro": "Manual Odoo 20", "en": "Odoo 20 Manual"}[LIMBA]
html_baseurl = ADRESA + LIMBI[LIMBA][1]
html_static_path = ["static"]
html_css_files = ["terrabit.css"]
html_js_files = [("versiuni.js", {"defer": "defer"})]
templates_path = ["templates"]
html_copy_source = False
html_show_sourcelink = False
html_show_sphinx = False
html_theme_options = {
    "source_repository": "https://github.com/dhongu/manual-odoo/",
    "source_branch": "20.0",
    "source_directory": "content/",
    # Butonul deschide articolul în română, deci pe paginile traduse nu apare.
    "top_of_page_buttons": ["edit"] if LIMBA == "ro" else [],
    "light_logo": "terrabit_logo.svg",
    "dark_logo": "terrabit_logo_dark.svg",
    "light_css_variables": {
        "color-brand-primary": "#006F42",
        "color-brand-content": "#006F42",
        "font-stack": "Arial, Helvetica, sans-serif",
    },
    "dark_css_variables": {
        "color-brand-primary": "#9CCB8E",
        "color-brand-content": "#9CCB8E",
        "font-stack": "Arial, Helvetica, sans-serif",
    },
}
html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "versiuni.html",
        "limbi.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/scroll-end.html",
    ]
}

# Căutarea găsește cuvintele și când sunt scrise fără diacritice („inchidere” → „închidere”).
import json  # noqa: E402
import re  # noqa: E402
import unicodedata  # noqa: E402
from pathlib import Path  # noqa: E402

from docutils import nodes  # noqa: E402
from sphinx.locale import admonitionlabels  # noqa: E402
from sphinx.search import languages  # noqa: E402
from sphinx.search.ro import SearchRomanian  # noqa: E402


class SearchRomanianFaraDiacritice(SearchRomanian):
    def split(self, input):
        words = super().split(input)
        folded = [
            "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c))
            for w in words
        ]
        return words + [f for w, f in zip(words, folded) if f != w]


languages["ro"] = SearchRomanianFaraDiacritice


# Furo are câteva etichete pentru cititoarele de ecran scrise direct în șablon, fără traducere.
ETICHETE = {
    "Toggle site navigation sidebar": "Afișează sau ascunde meniul",
    "Toggle table of contents sidebar": "Afișează sau ascunde cuprinsul paginii",
    "Toggle Light / Dark / Auto color theme": "Schimbă tema: luminoasă, întunecată sau automată",
}


def traduce_etichetele(app, exception):
    if exception or app.builder.format != "html" or LIMBA != "ro":
        return
    for pagina in app.outdir.rglob("*.html"):
        if pagina.relative_to(app.outdir).parts[0] in LIMBI:  # paginile traduse, construite separat
            continue
        text = pagina.read_text(encoding="utf-8")
        nou = text
        for en, ro in ETICHETE.items():
            nou = nou.replace(f'aria-label="{en}"', f'aria-label="{ro}"')
        nou = nou.replace("Toggle navigation of ", "Afișează sau ascunde capitolul ")
        if nou != text:
            pagina.write_text(nou, encoding="utf-8")


def adauga_limbile(app, pagename, templatename, context, doctree):
    """Datele pentru selectorul de limbă și legăturile hreflang, pentru aceeași pagină."""
    radacina = context["content_root"] + ("" if LIMBA == "ro" else "../")
    context["limbi"] = [
        {"cod": cod, "nume": nume, "activa": cod == LIMBA, "url": f"{radacina}{folder}{pagename}.html"}
        for cod, (nume, folder) in LIMBI.items()
    ]
    context["folder_limba"] = LIMBI[LIMBA][1]
    if pagename.split("/")[0] == "procese":  # pagini generate: nu se modifică în acest repo
        context["theme_top_of_page_buttons"] = []
    if doctree is not None:
        context["metatags"] = context.get("metatags", "") + "".join(
            f'\n<link rel="alternate" hreflang="{cod}" href="{ADRESA}{folder}{pagename}.html">'
            for cod, (_nume, folder) in LIMBI.items()
        )


ETICHETE_PROCES = ("Proces:", "Procese:", "Process:", "Processes:")
# {codul procesului: pagina lui}; o pagină poate acoperi mai multe coduri. Fișierul este generat, ca paginile.
_pagini = Path(__file__).parent / "content" / "procese" / "pagini.json"
PAGINI_PROCES = json.loads(_pagini.read_text(encoding="utf-8")) if _pagini.is_file() else {}


def documentatia_odoo(app, doctree, docname):
    """Linkurile spre documentația Odoo în română duc, pe paginile în engleză, la aceeași pagină în engleză."""
    if LIMBA != "en":
        return
    for link in doctree.findall(nodes.reference):
        adresa = link.get("refuri", "")
        if adresa.startswith("https://www.odoo.com/documentation/"):
            link["refuri"] = adresa.replace("/ro/", "/", 1)


COD_PROCES = re.compile(r"[A-Za-z]+\d+")


def leaga_codurile(app, doctree, docname):
    """Codurile din „**Proces:** VZ001”, la finalul articolului, duc la pagina procesului, dacă există."""
    if docname.split("/")[0] == "procese":
        return
    for paragraf in doctree.findall(nodes.paragraph):
        copii = [n for n in paragraf.children if n.astext()]  # MyST pune un text gol înaintea îngroșării
        inceput = copii[0] if copii else None
        if not isinstance(inceput, nodes.strong) or inceput.astext() not in ETICHETE_PROCES:
            continue
        for text in [n for n in copii[1:] if isinstance(n, nodes.Text)]:
            noi, pozitie, sir = [], 0, text.astext()
            for m in COD_PROCES.finditer(sir):
                pagina = PAGINI_PROCES.get(m[0])
                if not pagina or pagina not in app.env.found_docs:
                    continue
                noi += [nodes.Text(sir[pozitie : m.start()])]
                noi += [nodes.reference("", m[0], internal=True, refuri=app.builder.get_relative_uri(docname, pagina))]
                pozitie = m.end()
            if noi:
                paragraf.replace(text, [*noi, nodes.Text(sir[pozitie:])])


def setup(app):
    if LIMBA == "ro":  # Sphinx traduce „warning” prin „Atenționare”
        admonitionlabels["warning"] = "Atenție"
    app.connect("doctree-resolved", leaga_codurile)
    app.connect("doctree-resolved", documentatia_odoo)
    app.connect("html-page-context", adauga_limbile)
    app.connect("build-finished", traduce_etichetele)
