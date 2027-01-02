# Reconcilieri extrase standard Odoo

La reconciliere legați fiecare tranzacție din bancă de factura, plata sau contul ei. Faceți reconcilierea ori de câte ori primiți un extras de cont.

## Înainte de a începe

- Aveți un jurnal de bancă și facturile sunt confirmate.
- Aveți extrasul descărcat de la bancă sau introduceți tranzacțiile manual.

## 1. Importați extrasul din fișier

- Deschideți **Contabilitate → Tablou de bord**.
- Pe cardul jurnalului de bancă, apăsați pictograma cu trei puncte.
- Sub **Nou**, apăsați **Importă fișier** și selectați fișierul.

![Meniul cardului de bancă, cu opțiunea Importă fișier](images/rec_00_meniu_jurnal.png)

Pentru un fișier CSV sau Excel, Odoo afișează potrivirea coloanelor.

- La fiecare coloană din fișier, selectați **Câmp Odoo**:
  - **Dată**, pentru data tranzacției;
  - **Eticheta**, pentru descriere;
  - **Nume partener**, pentru numele clientului sau al furnizorului;
  - **Valoare**, pentru sumă (plus la încasare, minus la plată).

Verificați fiecare coloană. Odoo poate propune singur alt câmp, de exemplu **Partener** în loc de **Nume partener**.

- Dacă numele este în două coloane, selectați **Nume partener** la ambele.

:::{warning}
Verificați **Separator zecimale** și **Separator mii**, ca să corespundă cu fișierul. Altfel, Odoo poate importa 1210.00 ca 121.000 lei, iar **Test** nu vă avertizează.
:::

- Apăsați **Test**. Dacă apare **Totul pare valabil.**, apăsați **Importă**.

![Potrivirea coloanelor din fișier cu câmpurile Odoo și mesajul Totul pare valabil](images/rec_02_potrivire_coloane.png)

## 2. Verificați ecranul de potrivire

- În tabloul de bord, apăsați **de reconciliat** pe cardul băncii. Odoo arată doar tranzacțiile deschise.
- Pentru toate tranzacțiile, apăsați **Tranzacții**.

![Cardul jurnalului de bancă, cu butonul 3 de reconciliat](images/rec_01_card_banca.png)

Se deschide ecranul **Potrivire bancă**. Odoo reconciliază singur tranzacțiile pe care le potrivește după numărul documentului, partener și sumă. Acestea au o bifă verde și numărul facturii.

![Ecranul Potrivire bancă, cu trei tranzacții deschise și trei reconciliate](images/rec_03_potrivire_banca.png)

Verificați soldul din extras cu soldul băncii.

## 3. Adăugați o tranzacție manuală

- În ecranul **Potrivire bancă**, apăsați **Nou(ă)**.
- Completați data, eticheta, **Partener** și suma.
- Apăsați **Adaugă și închide** sau **Adaugă și nou**.

![Rândul de tranzacție manuală, cu etichetă, partener și sumă](images/rec_04_tranzactie_manuala.png)

## 4. Reconciliați cu o factură

Dacă tranzacția nu are partener, apăsați **Setează partenerul**. Odoo încearcă apoi să găsească singur factura.

- Dacă tranzacția rămâne deschisă, apăsați **Reconciliază**.
- Selectați factura. Dacă plata acoperă mai multe facturi, selectați-le pe toate.
- Apăsați **Selectează**.

![Fereastra cu factura deschisă a clientului](images/rec_05_alegere_factura.png)

Dacă plata este mai mică decât factura, factura rămâne cu rest de plată.

## 5. Tratați suma care rămâne

Dacă plata este mai mare decât factura, Odoo afișează suma rămasă sub linii. Tranzacția nu este încă reconciliată.

![O încasare de 1.500 lei, cu 1.420 lei pe factură și 80 lei rămași](images/rec_06_suma_ramasa.png)

- Dacă restul aparține altei facturi, apăsați **⋮ → Reconciliază** și selectați factura.
- Dacă restul este un avans de la client, apăsați **De încasat** și anunțați contabilul. Pentru avans, firma emite o factură până în ziua 15 a lunii următoare.
- Dacă clientul a plătit din greșeală mai mult, apăsați **De încasat**. Suma rămâne pe contul clientului până o restituiți sau o folosiți la altă factură. Dacă suma rămâne pentru o livrare viitoare, ea devine avans și cere factură.

![Restul de 80 lei trecut pe contul de client](images/rec_13_rest_in_avans.png)

La o plată către furnizor, butonul are numele **Datorat**.

## 6. Alocați pe conturi

Folosiți un cont pentru tranzacțiile fără factură, de exemplu comisioane și dobânzi.

Contul 666 este pentru dobânda plătită. Pentru dobânda încasată, folosiți 766. Dacă dobânda este deja înregistrată ca datorie, întrebați contabilul.

- Apăsați **Setează contul**.
- Căutați contul și apăsați pe el.

![Căutarea contului 666000](images/rec_09_alegere_cont.png)

Ca să împărțiți o tranzacție de 250 lei pe două conturi:

- Alocați întâi toată suma pe primul cont, de exemplu 666000.
- Deschideți tranzacția cu săgeata din dreapta și apăsați creionul de pe linie.
- În **Sold**, introduceți 200 și apăsați **Salvează**.

![Fereastra Editează linia, cu suma 200 lei](images/rec_10_editare_linie.png)

- Apăsați **Setează contul** și selectați al doilea cont, de exemplu 627000.

![Tranzacția reconciliată pe conturile 666000 și 627000](images/rec_11_doua_conturi.png)

Pentru comisioane care se repetă, vedeți [Modele de reconciliere](modele-de-reconciliere.md).

## 7. Anulați o reconciliere

- Pentru toate liniile, apăsați săgeata **Anulează reconcilierea**, de lângă bifa verde.
- Pentru o singură linie, deschideți tranzacția cu săgeata din dreapta și apăsați **X** pe linie.

![Tranzacție reconciliată, cu butoanele de anulare și de modificare](images/rec_07_linie_reconciliata.png)

Factura redevine neplătită sau plătită parțial. Partenerul rămâne pe tranzacție. Dacă butonul **Reconciliază** nu apare imediat, reîncărcați pagina.

## 8. Verificați factura

- Apăsați pe numărul facturii din linia tranzacției.

Factura are panglica **Plătit** sau **Parțial**. Sub total, apăsați pictograma **i** de la plată. Fereastra arată nota din bancă și butoanele **Anulare reconciliere** și **Afișare**.

![Factură plătită parțial, cu detaliile plății din bancă](images/rec_12_factura_partiala.png)

Tranzacțiile neînchise rămân pe contul 512500 **Sume în curs de decontare**. La sfârșitul lunii, verificați să nu rămână tranzacții deschise.

Dacă nu știți ce reprezintă o sumă, apăsați **Setează contul** și selectați contul 473000. Clarificați suma în cel mult trei luni.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Sumele importate sunt de 100 de ori mai mari. | Ștergeți extrasul și importați din nou, cu separatorii corecți. |
| Apare **Nu puteți șterge o tranzacție dintr-un extras de cont valid.** | Ștergeți întâi extrasul (meniul cardului → **Extrase**), apoi tranzacția din **⋮ → Șterge tranzacția**. |

**Proces:** CB004
