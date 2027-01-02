# Instrumente de plată: cecuri, bilete la ordin și cambii

Odoo ține evidența cecurilor, biletelor la ordin (BO) și cambiilor, de la primire până la încasare, refuz sau andosare. La fiecare operație face nota contabilă și leagă instrumentul de facturi.

Acest articol descrie instrumentele primite de la clienți. Ecranul apare numai dacă funcția este instalată.

## Înainte de a începe

- Există un jurnal de tip **Diverse** și conturile de efecte din planul de conturi.
- Facturile plătite cu instrumentul sunt confirmate.
- **Data operației** este data notei contabile. Completați-o înainte de fiecare buton, cu data documentului.

:::{warning}
Butoanele de operație postează direct nota. După fiecare operație, **Data operației** revine la ziua curentă.
:::

## 1. Înregistrați instrumentul primit

- Deschideți **Contabilitate → Contabilitate → Instrumente de Plată** și apăsați **Nou(ă)**.

![Lista instrumentelor, cu butonul Nou(ă)](images/ipl_01_lista.png)

- Completați **Număr instrument** și **Tip instrument**: **Bilet la ordin de primit (413)**, **Cambie de primit (413)** sau **Cec primit (5112)**.
- Completați întâi **Emitent / Beneficiar**, apoi **Valoare nominală** și **Data scadenței**.
- Completați **Data emisiunii** și **Data operației** (data primirii).
- În **Facturi acoperite**, adăugați facturile plătite. Apăsați **Înregistrează**.

![BO primit în ciornă, cu factura acoperită](images/ipl_02_bo_ciorna.png)

Instrumentul trece în starea **În portofoliu**. Butonul **Note** deschide notele contabile ale instrumentului.

![Instrumentul în portofoliu, cu butonul Note și starea](images/ipl_03_in_portofoliu.png)

Factura apare **Plătit** din acest moment, deși banii nu au intrat încă.

## 2. Depuneți instrumentul la bancă

- Completați **Data operației** cu data borderoului de depunere.
- Apăsați **Remite la bancă**.

![Data operației și butonul Remite la bancă](images/ipl_04_remitere.png)

Pentru BO și cambie, suma trece în contul 5113 „Efecte de încasat”. La cec nu se face nicio notă: cecul rămâne în 5112.

## 3. Marcați încasarea

Faceți pasul numai după ce încasarea apare în extrasul de cont.

- Completați **Data operației** cu data extrasului.
- Dacă extrasele se importă în Odoo, în **Conturi contabile**, la **Cont bancă (5121)**, selectați **512102 Încasări restante**.
- Apăsați **Marchează Onorat**.

![Data operației, contul de încasare și butonul Marchează Onorat](images/ipl_05_incasare.png)

Fără contul 512102, încasarea apare de două ori în bancă. Apoi potriviți linia din extras cu această notă.

:::{warning}
**Onorat** este o stare finală. Instrumentul nu mai poate fi refuzat sau modificat.
:::

## 4. Marcați refuzul

Faceți pasul dacă banca returnează instrumentul neplătit. Un instrument este fie onorat, fie refuzat.

- Completați **Data operației** cu data refuzului.
- Apăsați **Marchează Refuzat**.

![Cec remis la bancă, cu data refuzului și butonul Marchează Refuzat](images/ipl_06_refuz.png)

Odoo reface creanța în contul 4111 și redeschide factura acoperită. Pe instrument apare activitatea **Instrument refuzat**.

## 5. Marcați protestul

- Când porniți procedura legală, apăsați **Protest**.

![Cec refuzat, cu butonul Protest și activitatea de avertizare](images/ipl_07_refuzat_protest.png)

Protestul nu face notă contabilă. Cheltuielile de protest se înregistrează separat. Termenele de protest sunt scurte, deci verificați-le cu juristul.

## 6. Andosați un BO sau o cambie

Puteți da unui furnizor un BO sau o cambie aflată **În portofoliu**. Cecurile și instrumentele remise la bancă nu se andosează din Odoo. Păstrați o copie a instrumentului, pe care se vede cui l-ați cedat.

- Completați **Data operației** cu data cedării.
- În pagina **Andosare**, selectați furnizorul la **Andosat către**.
- Apăsați **Andosează**.

![Furnizorul ales în Andosat către și butonul Andosează](images/ipl_08_andosare.png)

## 7. Stingeți factura furnizorului

:::{important}
Andosarea nu stinge singură factura furnizorului.
:::

- Deschideți factura furnizorului.
- Sub totaluri, la **Debit nealocat**, apăsați **Adaugă** pe linia andosării.

![Caseta Debit nealocat, cu butonul Adaugă](images/ipl_09_debit_nealocat.png)

Factura trece pe **Plătit**. Dacă omiteți pasul, factura poate fi plătită a doua oară.

## Notele contabile

| Operație | Debit | Credit |
|---|---|---|
| Înregistrare BO sau cambie | 413 | 4111 |
| Înregistrare cec | 5112 | 4111 |
| Depunere BO sau cambie | 5113 | 413 |
| Încasare BO sau cambie depusă | 512102 | 5113 |
| Refuz cec | 4111 | 5112 |
| Andosare | 401 (furnizorul) | 413 (clientul) |

Fără extrase importate, în loc de 512102 rămâne contul 5121 propus de Odoo.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Încasați un cec din extras. | Nota este 512102 = 5112. |
| Încasați un BO nedepus. | Nota este 512102 = 413. |
| Refuzul unui BO sau al unei cambii. | Creanța revine în 4111, din 5113 sau 413. |
| Factură cu TVA la încasare. | TVA devine exigibilă la data din extras sau la data andosării, nu la primirea instrumentului. Verificați data notei de TVA. |
| Instrumentul andosat nu este plătit la scadență. | Furnizorul se poate întoarce către dumneavoastră. Anunțați contabilul: în Odoo, **Andosat** este stare finală. |
| Vindeți un BO băncii înainte de scadență (scontare). | Operația nu este descrisă aici. O înregistrează contabilul. |
| Contabilul cere andosarea prin 403. | Se activează în setări, la **Andosare prin 403**. |

Pentru instrumentele emise, scadențar și corectare, continuați cu [Instrumente de plată: cecuri și bilete la ordin emise, scadențar și corectare](instrumente-de-plata-emise-scadentar-si-corectare.md).
