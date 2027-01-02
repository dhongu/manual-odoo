# Rapoarte standard Odoo

Rapoartele contabile arată situația financiară a firmei pe o perioadă aleasă. Alegeți raportul după întrebarea la care căutați răspuns.

## Înainte de a începe

- Aveți un drept de acces la contabilitate.
- Documentele sunt confirmate. Rapoartele arată implicit numai notele postate.

## 1. Deschideți meniul Raportare

- Deschideți aplicația **Contabilitate**. Dacă firma folosește numai facturarea, aplicația se numește **Facturare**.
- Apăsați **Raportare** și selectați raportul.

![Meniul Raportare deschis, cu raportul Cartea mare încadrat](images/rap_01_meniu_raportare.png)

Câteva rapoarte folosite des:

| Raport | La ce folosește |
|---|---|
| **Registre → Cartea mare** | liniile și soldul fiecărui cont |
| **Registre → Fișă de Cont** | un cont, cu contul corespondent (articolul **Fișa de Cont**) |
| **Registre → Balanța de verificare** | solduri și rulaje pe toate conturile |
| **Rapoarte partener → Registru Partener** | soldul fiecărui client sau furnizor |
| **Rapoarte de extras → Profit și Pierdere (PL)** | venituri, cheltuieli și rezultat |
| **Taxe și fiscalitate** | TVA și jurnalele de TVA |

Lista din meniu depinde de funcțiile instalate la firma dumneavoastră.

:::{important}
În grupul **Rapoarte de extras**, intrarea **Balanța de verificare** deschide bilanțul. Pentru balanță, folosiți grupul **Registre**.
:::

## 2. Setați perioada și opțiunile

Filtrele stau în partea de sus a raportului. De exemplu, în **Cartea mare**:

- butonul cu calendarul schimbă perioada;
- butonul **Înregistrări postate** deschide opțiunile;
- butonul **În .lei** schimbă afișarea în lei, în mii (**În klei**) sau în milioane (**În Mlei**).

![Cartea mare, cu butoanele de perioadă, opțiuni și afișare a sumelor încadrate](images/rap_02_carte_mare.png)

- Apăsați butonul cu perioada și selectați **Lună**, **Trimestru**, **An fiscal** sau **Date personalizate**.

![Filtrul de perioadă, cu Lună, Trimestru, An fiscal și Date personalizate](images/rap_03_perioada.png)

- Dacă vreți să vedeți și ciornele, bifați **Înregistrări provizorii** în opțiuni.
- Pentru toate conturile desfășurate, bifați **Expandează tot**.

Unele rapoarte, de exemplu balanța, au și butonul **Comparație** pentru o altă perioadă. Butonul **Raport:** schimbă varianta raportului.

## 3. Deschideți detaliile unui cont

- În **Cartea mare**, apăsați rândul contului.
- Odoo afișează liniile contului, cu data, partenerul, contul corespondent și soldul.

Pe rândul contului, **Debit** și **Credit** includ și soldul inițial. Pentru rulajul lunii, folosiți **Balanța de verificare**.

**Sold** este debit minus credit. Un sold cu minus este creditor, normal la furnizori, TVA colectată sau venituri.

Dacă pe partea opusă a notei sunt mai multe conturi, coloana **Cont Corespondent** arată **Diverși**. Liniile cu minus pot apărea fără cont corespondent.

![Contul 401100 desfășurat în Cartea mare, cu trei linii și conturile corespondente](images/rap_04_cont_desfasurat.png)

Pictograma **⋮** de lângă o linie permite deschiderea documentului.

## 4. Exportați raportul

- Pentru PDF, apăsați **Tipăriți**.
- Pentru Excel, apăsați pictograma roții de lângă titlu și selectați **XLSX**.

![Balanța de verificare, cu butonul Tipăriți, pictograma roții și opțiunea XLSX încadrate](images/rap_05_export.png)

Exportul păstrează perioada și opțiunile de pe ecran. Verificați sumele pe ecran înainte de export.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Raportul este gol. | Verificați perioada. Documentele pot fi încă în **Ciornă**. |
| Un document nu apare. | Verificați data contabilă și starea documentului. |
| Raportul cerut lipsește din meniu. | Funcția nu este instalată sau nu aveți dreptul de acces. Întrebați administratorul. |
| Butonul **Parteneri** afișează **Ups!** în rapoarte. | Apăsați **Închide**. Anunțați administratorul, deoarece filtrul are nevoie de o corecție. |
| Vreți declarațiile D300 sau D390. | Urmați articolele despre fiecare declarație. |

**Proces:** CB012
