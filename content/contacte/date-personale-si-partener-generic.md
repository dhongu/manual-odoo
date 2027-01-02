# Datele personale și partenerul generic

Două module opționale ajută la lucrul cu persoane fizice și cu clienți neidentificați.

## Date personale

### Înainte de a începe

- Aveți nevoie de modulul cu datele personale ale contactelor.
- CNP-ul și datele din cartea de identitate sunt date personale. Le vede oricine vede contactul.

### 1. Completați datele

- Deschideți contactul și apoi pagina **Date personale**.
- La **CI**, completați seria și numărul. La **CI Eliberat**, emitentul și data.
- Completați **CNP**.

Odoo completează **Dată naștere** și **Gen** din CNP.

![Pagina Date personale, cu grupele Carte de identitate și Alte informații](images/con6_personale.png)

Pagina lipsește la firme și la adresele de livrare sau de facturare.

Câmpul **Mijloc de transport**, de exemplu numărul mașinii delegatului, este în pagina **Vânzări & Achiziții**.

Dacă CNP-ul este greșit, Odoo nu salvează contactul și afișează **CNP invalid**.

:::{warning}
Treceți CNP-ul în câmpul de CNP, nu în **TVA**.
:::

### CNP-ul și e-Factura

Dacă baza are modulul de e-Factura pentru persoane fizice, formularul are sus și câmpul **CNP (Persoană Fizică RO)**. Factura electronică preia CNP-ul din acest câmp, nu din pagina **Date personale**.

Cele două câmpuri nu se copiază unul în altul. Pentru e-Factura, completați câmpul de sus, nu pagina **Date personale**.

CNP-ul este o dată personală. Cereți-l numai dacă clientul îl vrea pe factură sau contabilul confirmă că este necesar. Nu inventați un CNP.

## Partenerul generic

Partenerul generic este un singur contact pentru clienții neidentificați, de exemplu la vânzările din magazin. O factură de client nu se poate confirma cu el drept client sau drept adresă de livrare.

Partenerul generic nu înlocuiește bonul fiscal. Dacă un client cere factură, folosiți datele lui reale. Pentru o vânzare fără bon fiscal, de exemplu plătită prin transfer bancar, emiteți factură cu datele reale ale clientului.

### Înainte de a începe

- Aveți nevoie de modulul partenerului generic.
- Alegerea partenerului o face un administrator al facturării.

### 1. Alegeți partenerul generic

- Deschideți **Contabilitate → Configurare → Setări**, la setarea **Partener generic**.
- Selectați contactul.
- Dacă doriți, bifați **Protejează partenerul generic**. Apăsați **Salvează**.

![Setarea Partener generic, cu partenerul selectat și protecția bifată](images/con7_setari.png)

Cu protecția bifată, contactul poate fi modificat, arhivat sau șters doar de administratori și de cine are dreptul **Partener generic: Editor**.

### 2. Înlocuiți clientul înainte de confirmare

La confirmare, Odoo refuză factura de client sau factura storno cu mesajul:

**„Factură ciornă nu poate fi validată: „Generic” este partenerul generic, folosit pentru clienții anonimi, și este setat ca Partener. Setați clientul real pe factura înainte de a o valida.”**

![Mesajul de refuz la confirmarea unei facturi pe partenerul generic](images/con8_eroare.png)

- Selectați clientul real pe factură.
- Apăsați din nou **Confirmă**.

### 3. Restricționați jurnalele de plată

- În jurnalul de bancă sau de casă, bifați **Restricție generică**.

Jurnalul nu mai apare la plățile partenerului generic.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura rămâne ciornă. | Este normal: ciornele pe partenerul generic sunt permise. |
| Factură de furnizor pe partenerul generic. | Odoo nu blochează confirmarea. Selectați totuși furnizorul real. |
| Apare mesajul **Nu puteți posta factura fără țară** sau **fără județ**. | Este o altă verificare. Completați adresa clientului de pe factură. |

**Proces:** CT001
