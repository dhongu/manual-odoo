"""Ține la zi și verifică traducerile articolelor (locale/<limbă>/LC_MESSAGES/*.po).

    python tools/traduceri.py actualizeaza   extrage textele din articole și actualizează fișierele .po
    python tools/traduceri.py verifica       oprește la traduceri care s-ar pierde sau ar strica pagina

Textele netraduse sau de revăzut nu opresc verificarea: pe site apar în română.
"""

import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from babel.messages.catalog import Catalog
from babel.messages.pofile import read_po, write_po

RADACINA = Path(__file__).resolve().parent.parent
LIMBI = ["en"]


def extrage():
    tinta = RADACINA / "_build" / "gettext"
    subprocess.run(
        [sys.executable, "-m", "sphinx", "-q", "-E", "-c", ".", "-b", "gettext", "content", str(tinta)],
        cwd=RADACINA,
        check=True,
        env={**os.environ, "MANUAL_LIMBA": "ro"},
    )
    texte = {}
    for articol in sorted((RADACINA / "content").rglob("*.md")):
        nume = articol.relative_to(RADACINA / "content").with_suffix(".pot")
        with open(tinta / nume, "rb") as f:
            texte[nume.with_suffix(".po")] = read_po(f)
    return texte


def citeste(cale, limba):
    if not cale.exists():
        return Catalog(locale=limba)
    with open(cale, "rb") as f:
        return read_po(f, locale=limba)


def cu_traduceri(sursa, vechi, limba):
    """Catalogul nou: textele din articol, cu traducerile existente; cele schimbate sunt „fuzzy”."""
    vechi.update(sursa)
    nou = Catalog(locale=limba, project="Manual Odoo", version="20.0", fuzzy=False)
    nou.header_comment = "# Traducerea manualului Odoo Terrabit."
    nou.creation_date = nou.revision_date = datetime(2026, 1, 1, tzinfo=timezone.utc)  # fix, ca fișierul să nu se schimbe degeaba
    nou.msgid_bugs_address = "https://github.com/dhongu/manual-odoo/issues"
    nou.last_translator = nou.language_team = "Terrabit Solutions"
    for m in vechi:
        if m.id:
            nou.add(m.id, m.string, flags=m.flags)
    return nou


def probleme(id_, text):
    """Greșelile pe care Sphinx le trece cu vederea sau care strică pagina."""
    if re.match(r"\d+[.)]\s", text):
        yield r"numărul de la început se scrie cu „\\.” în .po (1\\. Titlu), altfel titlul rămâne în română"
    if re.match(r"([-+*#>]\s)", text) and not re.match(r"([-+*#>]\s)", id_):
        yield "textul începe cu un semn Markdown"
    if id_.count("**") != text.count("**"):
        yield "alt număr de termeni îngroșați"
    if re.findall(r"\]\(([^)]+)\)", id_) != re.findall(r"\]\(([^)]+)\)", text):
        yield "alte linkuri sau alte imagini"
    if id_.count("`") != text.count("`"):
        yield "alt număr de fragmente de cod"


def actualizeaza():
    for limba in LIMBI:
        for nume, sursa in extrage().items():
            cale = RADACINA / "locale" / limba / "LC_MESSAGES" / nume
            cale.parent.mkdir(parents=True, exist_ok=True)
            nou = cu_traduceri(sursa, citeste(cale, limba), limba)
            with open(cale, "wb") as f:
                write_po(f, nou, width=0, ignore_obsolete=True)


def verifica():
    erori = 0
    for limba in LIMBI:
        for nume, sursa in extrage().items():
            cale = RADACINA / "locale" / limba / "LC_MESSAGES" / nume
            catalog = citeste(cale, limba)
            lipsa = []
            for m in sursa:
                if not m.id:
                    continue
                t = catalog.get(m.id)
                if not t or not t.string or t.fuzzy:
                    lipsa.append(m.id)
                    continue
                for p in probleme(m.id, t.string):
                    erori += 1
                    print(f"::error file={cale.relative_to(RADACINA)}::{p}: {t.string[:80]}")
            if lipsa:
                print(f"::warning file={cale.relative_to(RADACINA)}::{len(lipsa)} texte apar în română ({limba}): {lipsa[0][:80]}")
    return 1 if erori else 0


if __name__ == "__main__":
    comenzi = {"actualizeaza": actualizeaza, "verifica": verifica}
    if len(sys.argv) != 2 or sys.argv[1] not in comenzi:
        sys.exit(__doc__)
    sys.exit(comenzi[sys.argv[1]]())
