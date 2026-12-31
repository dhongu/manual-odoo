# Rapoarte standard Odoo

Rapoartele contabile arată situația financiară a firmei pe o perioadă aleasă. Alegeți raportul după întrebarea la care căutați răspuns.

## Înainte de a începe

- Aveți un drept de acces la contabilitate.
- Documentele sunt confirmate. Rapoartele arată implicit numai notele postate.

## 1. Deschideți meniul Raportare

- Deschideți aplicația **Contabilitate**. Dacă firma folosește numai facturarea, aplicația se numește **Facturare**.
- Apăsați **Raportare** și selectați raportul.

![Meniul Raportare deschis, cu raportul Carte Mare încadrat](images/rap_01_meniu_raportare.png)

Câteva rapoarte folosite des:

| Raport | La ce folosește |
|---|---|
| **Registre → Carte Mare** | liniile și soldul fiecărui cont |
| **Registre → Fișă de Cont** | un cont, cu contul corespondent ([Fișa de Cont](fisa-de-cont.md)) |
| **Registre → Balanța de verificare** | solduri și rulaje pe toate conturile |
| **Rapoarte partener → Registru Partener** | soldul fiecărui client sau furnizor |
| **Rapoarte de extras → Profit și Pierdere** | venituri, cheltuieli și rezultat |
| **Rapoarte de extras → Bilanț** | active, datorii și capitaluri |
| **Taxe și fiscalitate** | TVA și jurnalele de TVA |

Lista din meniu depinde de funcțiile instalate la firma dumneavoastră.

## 2. Setați perioada și opțiunile

Filtrele stau în partea de sus a raportului. De exemplu, în **Carte Mare**:

- butonul cu calendarul schimbă perioada;
- butonul **Înregistrări postate** deschide opțiunile;
- butonul **În .lei** schimbă afișarea în lei, în mii (**În Klei**) sau în milioane (**În Mlei**).

![Raportul Carte Mare, cu butoanele de perioadă, opțiuni și afișare a sumelor încadrate](images/rap_02_carte_mare.png)

- Apăsați butonul cu perioada și selectați **Lună**, **Trimestru**, **An** sau **Date personalizate**.

![Filtrul de perioadă, cu Lună, Trimestru, An și Date personalizate](images/rap_03_perioada.png)

- Dacă vreți să vedeți și ciornele, bifați **Înregistrări provizorii** în opțiuni.
- Pentru toate conturile desfășurate, bifați **Expandează tot**.

Unele rapoarte, de exemplu balanța, au și butonul **Comparație** pentru o altă perioadă. Butonul **Raport:** schimbă varianta raportului, de exemplu balanța cu 4 sau cu 5 coloane.

## 3. Deschideți detaliile unui cont

- În **Carte Mare**, apăsați rândul contului.
- Odoo afișează liniile contului, cu data, partenerul, suma în valută și soldul.

Pe rândul contului, **Debit** și **Credit** includ și soldul inițial. Pentru rulajul lunii, folosiți **Balanța de verificare**.

**Sold** este debit minus credit. Un sold cu minus este creditor, normal la furnizori, TVA colectată sau venituri.

Pentru contul corespondent, folosiți [Fișa de Cont](fisa-de-cont.md).

![Contul 401100 desfășurat în Carte Mare, cu soldul inițial și liniile lunii](images/rap_04_cont_desfasurat.png)

Pictograma **⋮** de lângă o linie permite deschiderea documentului.

## 4. Exportați raportul

- Pentru PDF, apăsați **PDF**.
- Pentru Excel, apăsați **XLSX**.

![Balanța de verificare, cu butoanele PDF, XLSX, Comparație și Raport încadrate](images/rap_05_export.png)

Exportul păstrează perioada și opțiunile de pe ecran. Verificați sumele pe ecran înainte de export.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Raportul este gol. | Verificați perioada. Documentele pot fi încă în **Ciornă**. |
| Un document nu apare. | Verificați data contabilă și starea documentului. |
| Raportul cerut lipsește din meniu. | Funcția nu este instalată sau nu aveți dreptul de acces. Întrebați administratorul. |
| Apare mesajul despre **Elemente Jurnal nepostate**. | Aveți documente în ciornă în perioadă. Verificați fiecare ciornă. Confirmați documentele reale și ștergeți numai ciornele greșite. |
| Vreți declarațiile D300 sau D390. | Urmați articolele despre fiecare declarație. |

**Proces:** CB012
