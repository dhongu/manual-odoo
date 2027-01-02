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

- Completați **Număr instrument** ① și **Tip instrument** ②: **Bilet la ordin de primit (413)**, **Cambie de primit (413)** sau **Cec primit (5112)**.
- Completați întâi **Emitent / Beneficiar** ③, apoi **Valoare nominală** ④ și **Data scadenței** ⑤.
- Completați **Data emisiunii** ⑥ și **Data operației** ⑦ (data primirii).
- În **Facturi acoperite** ⑧, adăugați facturile plătite. Apăsați **Înregistrează** ⑨.

![BO primit în ciornă, cu factura acoperită](images/ipl_02_bo_ciorna.png)

Instrumentul trece în starea **În portofoliu** ①. Butonul **Note** ② deschide notele contabile ale instrumentului.

![Instrumentul în portofoliu, cu butonul Note și starea](images/ipl_03_in_portofoliu.png)

Factura apare **Plătit** din acest moment, deși banii nu au intrat încă.

## 2. Depuneți instrumentul la bancă

- Completați **Data operației** ① cu data borderoului de depunere.
- Apăsați **Remite la bancă** ②.

![Data operației și butonul Remite la bancă](images/ipl_04_remitere.png)

Pentru BO și cambie, suma trece în contul 5113 „Efecte de încasat”. La cec nu se face nicio notă: cecul rămâne în 5112.

## 3. Marcați încasarea

Faceți pasul numai după ce încasarea apare în extrasul de cont.

- Completați **Data operației** ① cu data extrasului.
- Deschideți pagina **Conturi contabile** ②.
- Dacă extrasele se importă în Odoo, la **Cont bancă (5121)** ③ selectați **512102 Încasări restante**.
- Dacă extrasele nu se importă, la **Cont bancă (5121)** selectați contul băncii dumneavoastră, de exemplu 512101.
- Apăsați **Marchează Onorat** ④.

![Data operației, contul de încasare și butonul Marchează Onorat](images/ipl_05_incasare.png)

Contul propus de Odoo poate fi altul decât cel al băncii dumneavoastră, deci verificați-l de fiecare dată.

Când importați extrasele și nu alegeți 512102, încasarea apare de două ori în bancă. După import, potriviți linia din extras cu această notă.

:::{warning}
**Onorat** este o stare finală. Instrumentul nu mai poate fi refuzat sau modificat.
:::

## 4. Înregistrați o decontare parțială

Faceți pasul dacă banca plătește numai o parte din sumă. Odoo face împreună încasarea și refuzul restului.

- Pe instrument, apăsați **Decontare parțială**.
- Completați **Suma decontată** ① și **Data extrasului** ②.
- Verificați **Suma refuzată** ③. Odoo o calculează.
- Apăsați **Decontează** ④.

![Fereastra de decontare parțială, cu suma decontată, data extrasului și suma refuzată](images/ipl_12_decontare_partiala.png)

În exemplu, din 4.840 lei banca plătește 3.000 lei. Restul de 1.840 lei revine în contul 4111, iar factura se redeschide cu această sumă.

:::{warning}
**Onorat parțial** este o stare finală. Nu puteți face a doua decontare pe același instrument. Restul îl încasați ca plată pe factură. Puteți folosi și **Protest**.
:::

## 5. Marcați refuzul

Faceți pasul dacă banca returnează instrumentul neplătit. Un instrument este fie onorat, fie refuzat.

- Completați **Data operației** ① cu data refuzului.
- Apăsați **Marchează Refuzat** ②.

![Cec remis la bancă, cu data refuzului și butonul Marchează Refuzat](images/ipl_06_refuz.png)

Odoo reface creanța în contul 4111 și redeschide factura acoperită. Pe instrument apare activitatea **Instrument refuzat** (② în imaginea următoare).

## 6. Marcați protestul

- Când porniți procedura legală, apăsați **Protest** ①.

![Cec refuzat, cu butonul Protest și activitatea de avertizare](images/ipl_07_refuzat_protest.png)

Protestul nu face notă contabilă. Cheltuielile de protest se înregistrează separat. Termenele de protest sunt scurte, deci verificați-le cu juristul.

## 7. Andosați un BO sau o cambie

Puteți da unui furnizor un BO sau o cambie aflată **În portofoliu**. Cecurile și instrumentele remise la bancă nu se andosează din Odoo. Păstrați o copie a instrumentului, pe care se vede cui l-ați cedat.

- Completați **Data operației** ① cu data cedării.
- În pagina **Andosare** ②, selectați furnizorul la **Andosat către** ③.
- Apăsați **Andosează** ④.

![Furnizorul ales în Andosat către și butonul Andosează](images/ipl_08_andosare.png)

## 8. Stingeți factura furnizorului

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
| Decontare parțială BO: partea plătită | 512102 | 5113 |
| Decontare parțială BO: partea refuzată | 4111 | 5113 |
| Refuz cec | 4111 | 5112 |
| Andosare | 401 (furnizorul) | 413 (clientul) |

Fără extrase importate, în loc de 512102 folosiți contul băncii dumneavoastră, de exemplu 512101.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Încasați un cec din extras. | Nota este 512102 = 5112. |
| Încasați un BO nedepus. | Nota este 512102 = 413. |
| Refuzul unui BO sau al unei cambii. | Creanța revine în 4111, din 5113 sau 413. |
| Factură cu TVA la încasare. | TVA devine exigibilă la data din extras sau la data andosării, nu la primirea instrumentului. La o decontare parțială devine exigibilă numai partea plătită. Restul devine exigibil când îl încasați. Verificați data notei de TVA. |
| Instrumentul andosat nu este plătit la scadență. | Furnizorul se poate întoarce către dumneavoastră. În Odoo, **Andosat** este stare finală, deci stabiliți prin politica contabilă nota pentru sumele datorate. |
| Vindeți un BO băncii înainte de scadență (scontare). | Operația nu este descrisă aici. Înregistrați-o prin note manuale. La TVA la încasare, scontarea face exigibilă TVA pentru toată valoarea instrumentului. |
| Politica contabilă cere andosarea prin 403. | Se activează în setări, la **Andosare prin 403**. |

Pentru instrumentele emise, scadențar și corectare, continuați cu [Instrumente de plată: cecuri și bilete la ordin emise, scadențar și corectare](instrumente-de-plata-emise-scadentar-si-corectare.md).
