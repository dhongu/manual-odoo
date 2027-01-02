# Înregistrare cheltuială nouă

Angajatul înregistrează în aplicația **Cheltuieli** o cheltuială făcută în interes de serviciu și atașează documentul. Apoi aprobatorul o aprobă, iar contabilul o înregistrează și o rambursează.

Dacă angajatul a primit un avans sau diurnă, folosiți [Decont de cheltuieli din avans de trezorerie (542) și diurnă](../contabilitate/decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md).

## Înainte de a începe

- Angajatul are o fișă în aplicația **Angajați**, legată de utilizatorul lui.
- Pe fișa angajatului, în pagina **Setări**, completați la **Aprobatori** câmpul **Cheltuieli**.

![Pagina Setări de pe fișa angajatului, cu aprobatorul în câmpul Cheltuieli](images/ch_14_aprobator.png)

Dacă acest câmp este gol, aprobă managerul departamentului, dacă este aprobator de cheltuieli, apoi managerul angajatului. Dacă nu există nici manager, Odoo aprobă cheltuiala automat la trimitere.

- Deschideți **Cheltuieli → Configurare → Categorii de cheltuieli**.
- Verificați pentru fiecare categorie **Cont de cheltuieli** și **Taxe de achiziție**, împreună cu contabilul.

![Categoria de cheltuieli, cu contul de cheltuieli și taxele de achiziție](images/ch_13_categorie.png)

## 1. Deschideți cheltuielile

- Deschideți **Cheltuieli → Cheltuielile mele → Cheltuielile mele**.

Sus, Odoo afișează totalurile **De Depus**, **Asteapta aprobare** și **În așteptare Rambursare**.

![Lista Cheltuielile mele, cu butoanele Încărcare și Nou(ă) și totalurile pe stări](images/ch_01_lista.png)

## 2. Completați cheltuiala

- Apăsați **Nou(ă)** și completați **Descriere**.
- Selectați **Categorie**, adică tipul cheltuielii.
- Completați **Total** cu suma plătită, cu taxele incluse.
- În **Data Cheltuielii**, completați data de pe document.
- La **Plătit de**, selectați **Angajat (pentru a rambursa)** sau **Companie**.
- Salvați cu pictograma de nor.

:::{important}
Dacă ați primit avans spre decontare, nu folosiți **Angajat (pentru a rambursa)**. Justificați avansul prin decont, împreună cu contabilul.
:::

**Angajat (pentru a rambursa)** înseamnă că ați plătit din banii proprii și firma vă rambursează suma.

![Cheltuiala în ciornă, cu descrierea, produsul, totalul și opțiunea Plătit de](images/ch_02_formular.png)

Unele câmpuri, de exemplu **Cont** și **Manager**, apar numai pentru cine are drepturile potrivite. Dacă firma folosește mai multe valute, puteți selecta valuta lângă **Total**.

Dacă alegeți **Companie** (plată cu cardul sau din banii firmei), verificați **Metodă de plată** și completați **Furnizor**. Este necesar dacă se deduce TVA.

Dacă aveți factură, contabilul înregistrează factura furnizorului și plata ei, nu și cheltuiala. Altfel, aceeași factură ajunge de două ori în contabilitate. Cu **Clienți de Refacturat** legați cheltuiala de clientul căruia i-o facturați.

![Cheltuială plătită de companie, cu metoda de plată și furnizorul](images/ch_04_card_companie.png)

## 3. Atașați documentul justificativ

- Apăsați **Atașați chitanța** și selectați fotografia sau fișierul PDF.

Odoo afișează documentul lângă formular. După aprobare, nu mai puteți adăuga atașamente.

![Cheltuiala cu bonul atașat, afișat în dreapta formularului](images/ch_03_chitanta.png)

:::{tip}
Din listă, butonul **Încărcare** creează câte o cheltuială în ciornă pentru fiecare fișier. Apoi completați **Descriere**, **Categorie** și **Total**.
:::

## 4. Trimiteți cheltuiala spre aprobare

- Deschideți cheltuiala și apăsați **Trimite**.

Pentru mai multe cheltuieli, bifați-le în listă și apăsați **Trimite**. Odoo trimite fiecare cheltuială separat, fără să le grupeze într-un decont. Pentru deplasări, întocmiți separat ordinul de deplasare și, unde este cazul, decontul de cheltuieli.

![Lista cu o cheltuială în ciornă bifată și butonul Trimite](images/ch_05_trimitere_lista.png)

Odoo trece cheltuiala în starea **Trimis**, completează **Manager** (aprobatorul) și creează o activitate pentru aprobator. Dacă ați greșit, apăsați **Resetează**, corectați și trimiteți din nou.

![Cheltuiala în starea Trimis, cu aprobatorul și activitatea de aprobare](images/ch_06_trimisa.png)

Dacă există o cheltuială cu aceeași chitanță sau cu aceleași date, Odoo afișează un avertisment. Deschideți cheltuiala indicată și verificați că nu o înregistrați de două ori.

## Cazuri speciale

**Categorie cu cost stabilit** (de exemplu kilometrajul). Completați **Cantitate**, iar Odoo calculează totalul. Suma pe kilometru o stabiliți împreună cu contabilul.

**Mai multe tipuri de cheltuială pe același document.** Apăsați **Defalcare cheltuieli** și împărțiți suma.

| Situație | Ce faceți |
|---|---|
| Mesaj că lipsește categoria | Completați **Descriere** și **Categorie** |
| Mesaj despre total zero | Completați **Total**, apoi trimiteți |
| Nu puteți adăuga atașamentul | Atașați documentul înainte de aprobare |

După trimitere, urmează [Aprobarea și rambursarea cheltuielilor](aprobare-si-rambursare-cheltuieli.md).

**Proces:** CH001
