# Mijloace fixe: operațiuni și rapoarte

Acest articol arată ieșirea, reevaluarea și urmărirea mijloacelor fixe. Creați și confirmați mijlocul fix după articolul [Mijloace fixe](mijloace-fixe.md).

## Înainte de a începe

- Mijlocul fix este în starea **În execuție**.
- Aveți drept de contabil. Pentru blocarea perioadei aveți nevoie de drept de manager contabil.
- Funcțiile românești apar numai dacă localizarea pentru mijloace fixe este instalată.

## 1. Casați un mijloc fix

- Deschideți mijlocul fix și tipăriți **Decizie de casare**, dacă folosiți acest document (vedeți secțiunea 8).
- Apăsați **Modifică amortizarea**.
- La **Acțiune** ①, selectați **Casează**.
- Completați **Dată** ②.
- La **Cont Pierderi** ③, selectați 658300.
- La **Notă** ④, scrieți motivul.
- Apăsați **Casează** ⑤.

![Fereastra de casare cu acțiunea, data, contul de pierderi și nota](images/mfo_01_casare.png)

Odoo creează nota de cedare în ciornă și o deschide.

- Verificați suma de pe 658300 ①, adică valoarea neamortizată.
- Apăsați **Postează** ②.

![Nota de casare în ciornă, cu valoarea neamortizată pe 658300](images/mfo_02_nota_casare.png)

Nota din exemplu, pentru un utilaj de 9.600 lei, amortizat cu 500 lei și casat pe 15 decembrie:

| Cont | Debit | Credit |
|---|---:|---:|
| 281300 Amortizarea instalațiilor și mijloacelor de transport | 500,00 | |
| 658300 Cheltuieli privind activele cedate | 9.100,00 | |
| 213100 Echipamente tehnologice | | 9.600,00 |

Mijlocul fix trece în starea **Închis**, iar amortizările viitoare nepostate dispar. Implicit, luna casării nu se amortizează. Dacă nota acelei luni era deja postată, Odoo o elimină.

Dacă bunul a fost reevaluat, Odoo trece rezerva rămasă din 105 pe 117500.

:::{warning}
Această notă se postează direct, chiar la **Casează**.
:::

După casare, deschideți pagina **Informații RO**. În grupul **Casare**, completați numărul deciziei, motivul și comisia.

La casarea unui bun de capital nu se ajustează TVA dedusă. Pentru bunuri lipsă, ajustați TVA dedusă. Excepție: pierderea, distrugerea sau furtul dovedite. La vânzarea fără TVA, verificați ajustarea. Piesele recuperate se înregistrează separat.

## 2. Vindeți un mijloc fix

- Creați factura client, cu linia pe contul **758300 Venituri din vânzarea activelor**, și confirmați-o.
- Deschideți mijlocul fix și apăsați **Modifică amortizarea**.
- La **Acțiune** ①, selectați **Vinde**.
- Completați **Dată** ②.
- La **Factură client** ③, selectați factura. Odoo completează linia, dacă factura are o singură linie.
- Verificați **Cont Pierderi** ④ (658300).
- Apăsați **Vinde** ⑤.

![Fereastra de vânzare cu factura client selectată](images/mfo_03_vanzare.png)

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

Creanța clientului merge automat pe contul 461.

:::{warning}
Dacă firma folosește **Contabilitate Storno**, nota diferă de tabel. Odoo pune 213 la **Debit** și 281 la **Credit**, ambele cu minus. Soldurile sunt corecte, dar rulajele nu.
:::

Dacă modificați numai sumele, Odoo pune semnul minus la loc după salvare. Refaceți liniile înainte de **Postează**:

- Ștergeți cele trei linii ale notei.
- Adăugați prima linie: 213100, cu 24.000 la **Credit**.
- Adăugați a doua linie: 281300, cu 1.250 la **Debit**.
- Adăugați a treia linie: 658300, cu 22.750 la **Debit**.
- Salvați și verificați sumele, apoi apăsați **Postează**.

:::{warning}
Păstrați ordinea liniilor. În altă ordine, registrul arată o valoare rămasă pentru bunul vândut.
:::

La vânzarea cu câștig, câmpul **Cont Pierderi** nu apare. Odoo folosește atunci contul salvat la o casare sau o vânzare anterioară. Dacă firma nu are încă acest cont, Odoo oprește operațiunea cu un mesaj. Cereți consultantului să îl completeze.

## 3. Reevaluați un mijloc fix

Reevaluarea se face la sfârșitul exercițiului financiar, pentru toată categoria din care face parte bunul. Cereți raportul evaluatorului.

:::{important}
Postați mai întâi amortizarea lunii.
:::

- Deschideți mijlocul fix și pagina **Informații RO**.
- Apăsați **Reevaluează mijlocul fix**.
- La **Date** ①, completați ultima zi a exercițiului.
- La **Evaluator / Baza evaluării** ②, scrieți raportul folosit.
- Verificați **Metodă** ③ și completați **Valoare justă** ④.
- Completați conturile: 105 ⑤ pentru creștere, 655 pentru scădere, 755 pentru reluarea unei scăderi.
- Apăsați **Confirmă reevaluarea** ⑥.

![Fereastra de reevaluare cu data, metoda, valoarea justă și contul de rezervă](images/mfo_04_reevaluare.png)

:::{warning}
Notele de reevaluare se postează direct.
:::

Exemplu, metoda **Netă**: un mobilier de 7.500 lei, amortizat cu 416,67 lei, este reevaluat la 8.000 lei. Odoo postează două note, la sfârșitul lunii:

| Notă | Cont | Debit | Credit |
|---|---|---:|---:|
| Eliminarea amortizării | 281400 Amortizarea altor imobilizări | 416,67 | |
| Eliminarea amortizării | 214000 Mobilier | | 416,67 |
| Diferența | 214000 Mobilier | 916,67 | |
| Diferența | 105000 Rezerve din reevaluare | | 916,67 |

Valoarea justă se amortizează pe durata rămasă. În exemplu, amortizarea lunară trece de la 69,44 lei la 78,43 lei, din ianuarie. Butonul **Rezervă 105**, din partea de sus, arată rezerva.

Rezerva a cărei amortizare a fost dedusă fiscal se impozitează la casare sau la vânzare.

- Dacă valoarea scade, Odoo consumă întâi rezerva bunului, apoi înregistrează restul pe 655.
- Dacă valoarea crește după o scădere trecută pe 655, creșterea merge întâi pe 755, apoi pe 105.

La metoda **Brută**, introduceți **Cost de înlocuire brut** și deprecierea din raportul evaluatorului. Odoo recalculează valoarea de intrare și amortizarea cumulată.

### Modernizarea

- Apăsați **Modifică amortizarea** și selectați **Reevaluează**.
- La **Tipul modificării**, selectați **Modernizare (21x = 404 / 231)**.
- Completați **Dată** cu ziua dinaintea datei dorite pentru notă.
- La **Sumă amortizabilă**, adăugați costul lucrării la suma afișată.
- Completați **Cont creștere brută** (contul bunului) și **Cont corespondent activ** (404 sau 231).

Alegeți contul 231 dacă factura lucrării este deja înregistrată pe 231. Cu 404, datoria ar apărea de două ori. Costul se amortizează pe durata rămasă a bunului.

:::{important}
Nota are data zilei următoare. Dacă alegeți 31 decembrie, nota intră pe 1 ianuarie. Pentru anul curent, completați 30 decembrie.
:::

## 4. Puneți în funcțiune din 231

Folosiți acest pas când ați strâns costurile unei investiții în contul 231.

- Deschideți **Contabilitate → Contabilitate → Active și pasive → Punere în funcțiune din 231**.
- Completați **Denumire mijloc fix** ①, **Cont mijloc fix** ② și **Data punerii în funcțiune** ③.
- La **Journal** ④, selectați jurnalul de mijloace fixe. Odoo propune **Diverse operații**.
- Apăsați **Adăugă o linie** ⑤, bifați costurile investiției și apăsați **Selectează**.
- Apăsați **Pune în funcțiune** ⑥.

![Fereastra de punere în funcțiune cu două facturi din contul 231](images/mfo_05_punere_functiune.png)

:::{warning}
Nota contabilă se postează direct. În exemplu: 213100 debit 35.000 lei, 231000 credit 35.000 lei.
:::

Mijlocul fix apare în ciornă, cu modelul de pe cont. Verificați modelul, durata și jurnalul. Generați numărul de inventar, apoi confirmați-l.

## 5. Lucrați cu grila, transferul și inventarul

Toate se găsesc în **Contabilitate → Contabilitate → Active și pasive**. **Grila mijloacelor fixe** arată pe un singur ecran valorile, locația și starea tuturor bunurilor.

### Transferul

- Deschideți mijlocul fix, pagina **Informații RO**, și apăsați **Transfer**.
- Completați **Date** ① și **Motiv / temei** ②.
- La **În gestiunea** ③, selectați locația nouă.
- La **La responsabilul** ④, selectați responsabilul. Un câmp gol șterge responsabilul de pe bun.
- Apăsați **Confirmă** ⑤.

![Transferul unui mijloc fix în altă locație și la alt responsabil](images/mfo_06_transfer.png)

- Pentru document, apăsați **Tipărește bonul de mișcare** (cod 14-2-3A).

Valoarea și amortizarea nu se schimbă.

### Listele de inventariere

- Deschideți **Liste de inventariere mijloace fixe**.
- Completați **Data inventarierii** ① și **Gestiuni** ②.
- Completați **Decizia de numire** ③ și **Președintele comisiei** ④.
- Apăsați **Tipărește (PDF)** ⑤ sau **Export (XLSX)**.

![Pregătirea listelor de inventariere pe locații](images/mfo_08_inventariere.png)

## 6. Închideți luna mijloacelor fixe

- Deschideți **Închiderea lunii — mijloace fixe** și apăsați **Nou(ă)**.
- La **Sfârșitul lunii** ①, completați ultima zi a lunii.
- Apăsați **Verifică**. La o verificare nouă, butonul este **Verifică din nou** ②.
- Citiți mesajele ③ și rezolvați problemele. Butonul **Deschide** arată bunurile în cauză.
- În pagina **Reconciliere** ④, comparați registrul cu balanța.
- Apăsați **Postează amortizarea și închide** ⑤, apoi **Ok**.

![Închiderea lunii cu un bun neconfirmat și diferență de reconciliere](images/mfo_07_inchidere.png)

În exemplu, un compresor de 8.000 lei este încă în ciornă. De aceea, registrul diferă de balanță cu 8.000 lei. După confirmarea bunului, diferența este zero.

:::{important}
Avertizările nu opresc închiderea, iar amortizarea se postează direct. Verificați luna înainte. O lună neterminată nu se poate închide. Managerul contabil poate apoi apăsa **Blochează perioada**.
:::

## 7. Verificați registrul imobilizărilor

- Deschideți **Contabilitate → Raportare → Rapoarte de extras → Registrul imobilizărilor (RO)**.
- Selectați data de referință ①.
- Desfaceți grupurile pe conturi ②.
- Apăsați **PDF** ③ sau **XLSX**.

![Registrul imobilizărilor la 31.12.2026, grupat pe conturi](images/mfo_09_registru.png)

Registrul arată numai mijloacele fixe confirmate. Pentru fiecare bun vedeți numărul de inventar, documentul, valorile, durata, amortizarea, valoarea netă, locația și data ieșirii.

## 8. Tipăriți documentele

- Deschideți mijlocul fix, apăsați roata dințată de lângă nume și deschideți **Tipăriți**.
- Selectați documentul.

| Document | Când îl tipăriți |
|---|---|
| **Decizie de casare** | Înainte de casare. După casare, documentul arată valoarea rămasă zero. |
| **Fișa mijlocului fix (14-2-2)** | Oricând. |
| **PV de recepție (14-2-5)** | După confirmare. |
| **PV de scoatere din funcțiune (14-2-3/aA)** | După casare. |
| **Registrul numerelor de inventar (14-2-1)** | Oricând. |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Preluați registrul din alt program. | Folosiți **Contabilitate → Configurare → Active și venituri → Import din SAGA**, cu ajutorul consultantului. |
| Casați un bun în luna în care l-ați reevaluat. | Verificați nota înainte de **Postează**. Creditul pe 21x trebuie să fie egal cu soldul bunului pe acel cont. |
| Bunul casat are o subvenție nerecunoscută. | În contractul de finanțare, recunoașteți suma rămasă: 475120 = 758400. Dacă finanțatorul cere restituirea, înregistrați 475120 = 462. |
| Ați casat un bun din greșeală. | Nu ștergeți notele postate. Stabiliți corecția prin politica contabilă. |
| Cumpărătorul primește factura înainte de predare. | Stabiliți momentul cedării prin politica contabilă. |

**Proces:** CB028
