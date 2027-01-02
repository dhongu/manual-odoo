# Datele personale și partenerul generic

Două module opționale ajută la lucrul cu persoane fizice și cu clienți neidentificați.

## Date personale

### Înainte de a începe

- Aveți nevoie de modulul cu datele personale ale contactelor.
- CNP-ul și datele din buletin sunt date personale. Le vede oricine vede contactul.

### 1. Completați datele

- Deschideți contactul și apoi pagina **Date personale**.
- La **CI**, completați seria și numărul. La **CI Eliberat**, emitentul și data.
- Completați **CNP**.

Odoo completează **Dată naștere** și **Gen** din CNP.

![Pagina Date personale, cu grupele Carte de identitate și Alte informații](images/con_date_personale.png)

Pagina lipsește la firmele cu cod fiscal și la adresele de livrare sau de facturare.

Câmpul **Mijloc transport**, de exemplu numărul mașinii delegatului, este în pagina **Vânzări & Achiziții**.

Dacă CNP-ul este greșit, Odoo nu salvează contactul și afișează **CNP invalid**.

:::{important}
CNP-ul se trece în câmpul **CNP**, nu în **TVA**. Un contact cu CNP în **TVA** este considerat firmă.
:::

În e-Factura standard, CNP-ul din pagina **Date personale** nu se transmite. Pentru un PFA, completați codul fiscal în **TVA**. Dacă un client cere CNP-ul pe factură, întrebați contabilul.

## Partenerul generic

Partenerul generic este un singur contact pentru clienții neidentificați, de exemplu la vânzările din magazin. O factură de client nu se poate confirma cu el drept client sau drept adresă de livrare.

Partenerul generic nu înlocuiește bonul fiscal. Dacă un client cere factură, folosiți datele lui reale.

### Înainte de a începe

- Aveți nevoie de modulul partenerului generic și de aplicația **Vânzări**.

### 1. Alegeți partenerul generic

- Deschideți **Vânzări → Configurare → Setări**, secțiunea **Facturare**.
- Selectați contactul în **Partener generic**.
- Dacă doriți, bifați **Protejează partenerul generic**. Apăsați **Salvează**.

![Secțiunea Facturare din setări, cu partenerul generic selectat și protecția bifată](images/con_partener_generic_setari.png)

Cu protecția bifată, contactul poate fi modificat, arhivat sau șters doar de cine are dreptul **Partener generic: Editor**.

### 2. Înlocuiți clientul înainte de confirmare

La confirmare, Odoo refuză factura de client sau factura storno cu mesajul:

**„Factură ciornă nu poate fi validată: „Generic” este partenerul generic, folosit pentru clienții anonimi, și este setat ca Partener. Setați clientul real pe factură înainte de a o valida.”**

- Selectați clientul real pe factură.
- Apăsați din nou **Confirmă**.

### 3. Restricționați jurnalele de plată

- În jurnalul de bancă sau de casă, bifați **Restricție generică**.

Jurnalul nu mai apare la plățile partenerului generic.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura rămâne ciornă | Este normal: ciornele pe partenerul generic sunt permise. |
| Factură de furnizor pe partenerul generic | Odoo nu blochează confirmarea. Selectați totuși furnizorul real. |
