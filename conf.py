"""Manualul Terrabit pentru Odoo: configurarea Sphinx."""

project = "Manual Odoo"
author = "Terrabit Solutions"
copyright = "2026, Terrabit Solutions"
release = version = "20.0"
language = "ro"
locale_dirs = ["../locale"]

extensions = ["myst_parser", "sphinx_copybutton"]
source_suffix = {".md": "markdown"}
root_doc = "index"
myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3

html_theme = "furo"
html_title = "Manual Odoo 20"
html_baseurl = "https://dhongu.github.io/manual-odoo/20.0/"
html_static_path = ["static"]
html_css_files = ["terrabit.css"]
templates_path = ["templates"]
html_copy_source = False
html_show_sourcelink = False
html_show_sphinx = False
html_theme_options = {
    "source_repository": "https://github.com/dhongu/manual-odoo/",
    "source_branch": "20.0",
    "source_directory": "content/",
    "top_of_page_buttons": ["edit"],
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
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/scroll-end.html",
    ]
}

# Căutarea găsește cuvintele și când sunt scrise fără diacritice („inchidere” → „închidere”).
import unicodedata  # noqa: E402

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
    if exception or app.builder.format != "html":
        return
    for pagina in app.outdir.rglob("*.html"):
        text = pagina.read_text(encoding="utf-8")
        nou = text
        for en, ro in ETICHETE.items():
            nou = nou.replace(f'aria-label="{en}"', f'aria-label="{ro}"')
        nou = nou.replace("Toggle navigation of ", "Afișează sau ascunde capitolul ")
        if nou != text:
            pagina.write_text(nou, encoding="utf-8")


def setup(app):
    app.connect("build-finished", traduce_etichetele)
