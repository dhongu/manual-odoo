# Înregistrare cheltuială nouă

Angajatul înregistrează în aplicația **Cheltuieli** o cheltuială făcută în interes de serviciu și atașează documentul. Apoi aprobatorul o aprobă, iar contabilul o înregistrează și o rambursează.

Dacă angajatul a primit un avans sau diurnă, folosiți [Decont de cheltuieli din avans de trezorerie (542) și diurnă](../contabilitate/decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md).

## Înainte de a începe

- Angajatul are o fișă în aplicația **Angajați**, legată de utilizatorul lui.
- Pe fișa angajatului, în pagina **Setări**, completați la **Aprobatori** câmpul **Cheltuieli**.

![Pagina Setări de pe fișa angajatului, cu aprobatorul în câmpul Cheltuieli](images/ch_14_aprobator.png)

Dacă acest câmp este gol, aprobă managerul departamentului, dacă este aprobator de cheltuieli, apoi managerul angajatului. Dacă nu există nici manager, Odoo aprobă cheltuiala automat la trimitere.

- Deschideți **Cheltuieli → Configurare → Produse pentru cheltuieli**.
- Verificați pentru fiecare produs **Cont de cheltuieli** și **Taxe de achiziție**, împreună cu contabilul.

Un produs creat în altă aplicație apare în cheltuieli numai dacă are bifată opțiunea **Cheltuieli**.

![Produsul de cheltuieli, cu cost, referință, cont de cheltuieli și taxe de achiziție](images/ch_13_categorie.png)

## 1. Deschideți cheltuielile

- Deschideți **Cheltuieli → Cheltuielile mele → Cheltuielile mele**.

Sus, Odoo afișează totalurile **De Depus**, **Asteapta aprobare** și **În așteptare Rambursare**.

![Lista Cheltuielile mele, cu butoanele Încărcare și Nou(ă) și totalurile pe stări](images/ch_01_lista.png)

## 2. Completați cheltuiala

- Apăsați **Nou(ă)** și completați **Descriere**.
- Selectați **Produs**, adică tipul cheltuielii.
- Completați **Total** cu suma plătită, cu taxele incluse.
- Verificați **Dată** și completați data de pe document.
- La **Plătit de**, selectați **Angajat** sau **Cardul companiei**.

:::{important}
Dacă ați primit avans spre decontare, nu folosiți **Angajat**. Justificați avansul prin decont, împreună cu contabilul.
:::

**Angajat** înseamnă că ați plătit din banii proprii și firma vă rambursează suma.

![Cheltuiala în ciornă, cu descrierea, produsul, totalul și opțiunea Plătit de](images/ch_02_formular.png)

Câmpurile **Taxe incluse** și **Angajat** apar numai aprobatorului și contabilului, iar **Cont** numai contabilului. Dacă firma folosește mai multe valute, puteți selecta valuta lângă **Total**.

Dacă plătiți cu **Cardul companiei**, verificați **Metodă de plată** și completați **Furnizor**, dacă îl cunoașteți. Câmpul **Refacturați către** apare pentru produsele care se refacturează clientului.

![Cheltuială plătită cu cardul companiei, cu metoda de plată, furnizorul și chitanța atașată](images/ch_04_card_companie.png)

## 3. Atașați documentul justificativ

- Apăsați **Atașați chitanța** și selectați fotografia sau fișierul PDF.

Odoo afișează documentul lângă formular. După aprobare, nu mai puteți adăuga atașamente.

![Cheltuiala cu bonul atașat, afișat în dreapta formularului](images/ch_03_chitanta.png)

:::{tip}
Din listă, butonul **Încărcare** creează câte o cheltuială în ciornă pentru fiecare fișier. Apoi completați **Descriere**, **Produs** și **Total**.
:::

## 4. Trimiteți cheltuiala spre aprobare

- Deschideți cheltuiala și apăsați **Trimite**.

Pentru mai multe cheltuieli, bifați-le în listă și apăsați **Trimite**. Odoo trimite fiecare cheltuială separat, fără să le grupeze într-un decont. Pentru deplasări, întocmiți separat ordinul de deplasare și, unde este cazul, decontul de cheltuieli.

![Lista cu o cheltuială în ciornă bifată și butonul Trimite](images/ch_05_trimitere_lista.png)

Odoo trece cheltuiala în starea **Trimis**, completează **Aprobator** și creează o activitate pentru aprobator. Dacă ați greșit, apăsați **Resetează**, corectați și trimiteți din nou.

![Cheltuiala în starea Trimis, cu aprobatorul și activitatea de aprobare](images/ch_06_trimisa.png)

Dacă există o cheltuială cu aceeași chitanță sau cu aceleași date, Odoo afișează un avertisment. Deschideți cheltuiala indicată și verificați că nu o înregistrați de două ori.

## Cazuri speciale

**Produs cu cost stabilit** (de exemplu kilometrajul). Completați **Cantitate**, iar Odoo calculează totalul. Suma pe kilometru o stabiliți împreună cu contabilul.

**Limită pe funcție.** Dacă produsul are limite pe pozițiile de funcție, Odoo avertizează când cheltuiala depășește limita. Aprobatorul poate apăsa **Limitează rambursarea conform politicii**.

**Mai multe produse pe același document.** Apăsați **Separă** și împărțiți suma.

| Mesajul începe cu | Ce faceți |
|---|---|
| „Introduceți o descriere și selectați un produs pentru a continua” | Completați **Descriere** și **Produs** |
| „Numai cheltuielile din schiță pot avea un total de 0” | Completați **Total**, apoi trimiteți |
| „Nu puteți adăuga un atașament la o cheltuială” | Atașați documentul înainte de aprobare |

După trimitere, urmează [Aprobarea și rambursarea cheltuielilor](aprobare-si-rambursare-cheltuieli.md).

**Proces:** CH001
