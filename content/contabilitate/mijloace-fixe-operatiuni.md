# Mijloace Fixe: operațiuni și rapoarte

Acest articol arată ieșirea, reevaluarea și urmărirea mijloacelor fixe. Creați și confirmați mijlocul fix după articolul **Mijloace Fixe**.

## Înainte de a începe

- Mijlocul fix este în starea **În execuție**.
- Aveți drept de contabil, iar pentru reevaluare în lot, de manager contabil.
- Funcțiile românești apar numai dacă localizarea pentru mijloace fixe este instalată la dumneavoastră.

## 1. Casați un mijloc fix

- Deschideți mijlocul fix și apăsați **Modifică amortizarea**.
- La **Acțiune**, selectați **Casează**.
- Completați **Dată**, **Cont Pierderi** (658300) și **Notă**, cu motivul.
- Apăsați **Casează**.

![Asistentul de casare cu acțiunea, data, contul de pierderi și nota](images/mfx_06_casare.png)

Odoo creează nota de cedare în ciornă și o deschide. Verificați liniile, apoi apăsați **Postează**.

![Nota de casare în ciornă, cu valoarea neamortizată pe 658300](images/mfx_07_nota_casare.png)

Nota din exemplu, pentru un utilaj de 9.600 lei amortizat cu 500 lei:

| Cont | Debit | Credit |
|---|---:|---:|
| 281300 Amortizarea instalațiilor și mijloacelor de transport | 500,00 | |
| 658300 Cheltuieli privind activele cedate | 9.100,00 | |
| 213100 Echipamente tehnologice | | 9.600,00 |

Mijlocul fix trece în starea închisă, iar amortizările viitoare nepostate dispar. Implicit, luna casării nu se amortizează.

Dacă bunul a fost reevaluat, Odoo trece rezerva rămasă din 105 pe 117500.

:::{warning}
Această notă se postează direct.
:::

După casare, deschideți pagina **Informații RO**. Completați numărul deciziei de casare și motivul.

La casarea unui bun de capital nu se ajustează TVA dedusă. Pentru lipsă din gestiune sau vânzare fără TVA, cereți contabilului să verifice ajustarea. Piesele recuperate se înregistrează separat.

## 2. Vindeți un mijloc fix

Vânzarea unui mijloc fix este ocazională, deoarece bunul nu a fost cumpărat pentru vânzare.

- Creați factura client, cu linia pe contul **758300 Venituri din vânzarea activelor**, și confirmați-o.
- Deschideți mijlocul fix și apăsați **Modifică amortizarea**.
- La **Acțiune**, selectați **Vinde**.
- La **Factură client**, selectați factura. Odoo completează linia facturii.
- Verificați **Cont Pierderi** și apăsați **Vinde**.

![Asistentul de vânzare cu factura client selectată](images/mfx_08_vanzare.png)

Odoo creează nota de cedare în ciornă. Verificați-o și apăsați **Postează**.

Exemplu: un transpalet de 24.000 lei, amortizat cu 1.250 lei, vândut cu 20.000 lei plus TVA 21%.

| Document | Cont | Debit | Credit |
|---|---|---:|---:|
| Factura | 461000 Debitori diverși | 24.200,00 | |
| Factura | 758300 Venituri din vânzarea activelor | | 20.000,00 |
| Factura | 442700 TVA colectată | | 4.200,00 |
| Cedare | 281300 Amortizare | 1.250,00 | |
| Cedare | 658300 Cheltuieli privind activele cedate | 22.750,00 | |
| Cedare | 213100 Echipamente tehnologice | | 24.000,00 |

Creanța clientului merge automat pe contul 461. Dacă firma folosește **Contabilitate Storno**, Odoo poate afișa la vânzare liniile 213 și 281 cu semn negativ, pe partea opusă. Soldurile sunt corecte, dar rulajele diferă. Verificați nota cu contabilul înainte de **Postează**.

## 3. Reevaluați un mijloc fix

Reevaluarea se face la sfârșitul exercițiului financiar, pentru toată categoria din care face parte bunul. Cereți raportul evaluatorului.

:::{important}
Postați mai întâi amortizarea lunii. Altfel, registrul poate arăta temporar o amortizare negativă.
:::

- Deschideți mijlocul fix și pagina **Informații RO**.
- Apăsați **Reevaluează mijlocul fix**.
- Completați **Date** (ultima zi a exercițiului), **Evaluator / Baza evaluării**, **Metodă** și **Valoare justă**.
- Verificați conturile 105, 655 și 755.
- Apăsați **Confirmă reevaluarea**.

![Asistentul de reevaluare cu data, metoda, valoarea justă și contul de rezervă](images/mfx_09_reevaluare.png)

:::{warning}
Notele de reevaluare se postează direct.
:::

Exemplu, metoda **Netă**: un mobilier de 7.500 lei, amortizat cu 416,67 lei, este reevaluat la 8.000 lei. Odoo postează două note, la sfârșitul lunii:

| Cont | Debit | Credit |
|---|---:|---:|
| 281400 Amortizarea altor imobilizări | 416,67 | |
| 214000 Mobilier | | 416,67 |
| 214000 Mobilier | 916,67 | |
| 105000 Rezerve din reevaluare | | 916,67 |

Valoarea justă se amortizează pe durata rămasă, din exercițiul financiar următor. De aceea folosiți data de 31 decembrie. Butonul **Rezervă 105**, din partea de sus, arată rezerva. Dacă valoarea scade, Odoo consumă întâi rezerva bunului, apoi înregistrează restul pe 655. Dacă valoarea crește după o scădere trecută pe 655, creșterea merge întâi pe 755, apoi pe 105.

La metoda **Brută**, introduceți **Cost de înlocuire brut** și **Depreciere (%)**. Odoo calculează **Valoare justă**. Luați deprecierea din raportul evaluatorului.

Din **Modifică amortizarea → Reevaluează** puteți alege și **Modernizare (21x = 404 / 231)**. Completați data, durata în luni, valoarea și conturile cerute. Dacă factura este deja înregistrată pe 231, alegeți 231, nu 404. Altfel, datoria apare de două ori.

## 4. Puneți în funcțiune din 231

Folosiți acest pas când ați strâns costurile unei investiții în contul 231.

- Deschideți **Contabilitate → Contabilitate → Active și pasive → Punere în funcțiune din 231**.
- Completați **Denumire mijloc fix**, **Cont mijloc fix** și **Data punerii în funcțiune**.
- Verificați **Journal** și selectați jurnalul de mijloace fixe.
- Apăsați **Adăugă o linie**, bifați facturile sau notele de investiție și apăsați **Selectează**.
- Apăsați **Pune în funcțiune**.

![Asistentul de punere în funcțiune cu două facturi din contul 231](images/mfx_10_punere_in_functiune.png)

:::{warning}
Nota contabilă se postează direct. În exemplu: 213100 debit 35.000 lei, 231000 credit 35.000 lei.
:::

Mijlocul fix apare în ciornă. Selectați modelul de amortizare românesc, verificați durata și jurnalul, apoi confirmați-l.

## 5. Lucrați cu grila, transferul și inventarul

Toate se găsesc în **Contabilitate → Contabilitate → Active și pasive**.

- **Grila mijloacelor fixe**: completați rapid mai multe active în ciornă și vedeți situația celor în funcțiune.
- **Transferuri mijloace fixe**: mutați un bun în altă locație sau la alt responsabil. Puteți porni și din pagina **Informații RO**, cu butonul **Transfer**. Valoarea și amortizarea nu se schimbă.
- **Liste de inventariere mijloace fixe**: liste pe locații, pentru verificarea fizică.

Verificați la transfer **Responsabilul** nou, deoarece un câmp gol șterge responsabilul de pe activ.

## 6. Închideți luna mijloacelor fixe

- Deschideți **Închiderea lunii — mijloace fixe** și apăsați **Nou(ă)**.
- Apăsați **Verifică** și rezolvați problemele din pagina **Verificări**.
- Verificați **Diferență de reconciliere** dintre registru și balanță.
- Apăsați **Postează amortizarea și închide**.

![Închiderea lunii verificată, cu diferență de reconciliere zero](images/mfx_12_inchidere_luna.png)

:::{warning}
Butonul **Postează amortizarea și închide** postează notele direct. Verificați luna înainte. Managerul contabil poate apoi bloca perioada.
:::

## 7. Verificați registrul imobilizărilor

- Deschideți **Contabilitate → Raportare → Rapoarte de extras → Registrul imobilizărilor (RO)**.
- Alegeți data de referință, în butonul **La data de**.
- Desfaceți grupurile pe conturi.
- Apăsați **Tipăriți** pentru PDF sau XLSX.

![Registrul imobilizărilor la 31.12.2026, grupat pe conturi](images/mfx_11_registru.png)

Registrul arată numai mijloacele fixe confirmate. Pentru fiecare bun vedeți numărul de inventar, documentul, valorile, durata, amortizarea, valoarea netă, locația și data ieșirii.

## 8. Tipăriți documentele

- Deschideți mijlocul fix, apăsați pictograma cu trei puncte și deschideți **Tipăriți**.
- Documentele sunt: **Decizie de casare**, **Fișa mijlocului fix (14-2-2)**, **PV de recepție (14-2-5)**, **PV de scoatere din funcțiune (14-2-3/aA)** și **Registrul numerelor de inventar (14-2-1)**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Preluați registrul din alt program. | Folosiți **Contabilitate → Configurare → Active și venituri → Import din SAGA**, cu ajutorul consultantului. |
| Bunul casat are o subvenție nerecunoscută. | Cereți contabilului să treacă pe venituri suma rămasă pe 475. |
| Ați casat un bun din greșeală. | Nu modificați singur notele. Cereți contabilului corecția. |
| Cumpărătorul primește factura înainte de predare. | Stabiliți cu contabilul momentul cedării. |

**Proces:** CB028
