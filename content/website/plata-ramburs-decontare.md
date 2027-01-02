# Plata ramburs: livrare și decontare cu curierul

După confirmarea comenzii, coletul pleacă fără ca banii să fi intrat în firmă. Curierul îi încasează de la client și îi virează după câteva zile, de obicei într-o singură sumă pentru mai multe colete.

Acest articol arată cum urmăriți banii până în contul bancar: la livrare, la facturare, la primirea situației de la curier și la virament. Configurarea magazinului și confirmarea comenzii sunt în articolul [Plata ramburs în magazinul online](plata-ramburs.md). Exemplul continuă cu aceeași comandă, de 1.119,25 lei.

Traseul banilor în contabilitate este:

| Moment | Debit | Credit | Suma din exemplu |
|---|---|---|---|
| Factura este confirmată | 4111 Clienți | 707 și 4427 | 1.119,25 (925,00 și 194,25) |
| Validați situația curierului | 512501 Sume în curs de decontare - ramburs curier | 4111 Clienți | 1.119,25 |
| Banii intră în bancă | 5121 Bancă | 512501 | 1.119,25 |

Cei 925,00 lei sunt 900,00 lei scaunele și 25,00 lei livrarea. Livrarea este un serviciu: pentru a o urmări separat, puneți contul 704 pe produsul de livrare.

Soldul contului 512501 arată banii raportați de curier și încă nevirați. Coletele încasate de curier, dar neraportate încă, rămân în 4111.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Comanda este confirmată și livrarea este creată.
- Importul situației de la curier cere dreptul de administrator în contabilitate.
- Aveți situația curierului (borderoul de decontare) și extrasul bancar.

## 1. Pregătiți contul și jurnalul rambursului

Configurarea se face o singură dată.

- Deschideți **Facturare → Configurare → Contabilitate → Plan de Conturi** (în unele baze, aplicația se numește **Contabilitate**) și creați contul 512501, cu tipul **Banca și Numerar** și cu reconcilierea permisă (câmpul **Reconciliere plată**).
- Odoo creează odată cu contul un jurnal de tip **Bancă**. Deschideți **Facturare → Configurare → Contabilitate → Jurnale** și redenumiți-l **Ramburs curier**.
- Încasarea din ramburs intră în primul jurnal de bancă al companiei. Trageți **Ramburs curier** înaintea celorlalte jurnale de bancă.
- În fila **Plăți de Primit**, pe linia **Plată manuală**, completați contul 512501 la **Conturi de încasări restante** (①).

![Jurnalul Ramburs curier, cu contul 512501 la Conturi de încasări restante](images/rbs_08_jurnal.png)

Fiind primul jurnal de bancă, **Ramburs curier** poate fi propus și în alte documente. Verificați jurnalul ales când înregistrați alte plăți.

## 2. Livrați comanda

- Din comandă, apăsați **Livrare** și completați, în fila **Informații suplimentare**, **Referință de urmărire** cu numărul AWB. Dacă generați AWB din Odoo, vedeți [Generare AWB curieri](../vanzari/generare-awb-curieri.md).
- Apăsați **Validează**.
- Odoo poate cere întâi confirmarea unui SMS către client. Apăsați **Confirmă** doar dacă vreți să îl trimiteți.
- În fereastra **Încasează plata**, verificați suma de încasat și apăsați **Confirmă plata** (①).

![Fereastra Încasează plata, cu suma de 1.119,25 lei de încasat](images/rbs_09_incaseaza.png)

:::{warning}
Această fereastră este doar un memento. Butonul **Confirmă plata** nu înregistrează niciun ban. Comanda rămâne neîncasată până validați situația curierului.
:::

## 3. Emiteți factura

- Din comandă, apăsați **Crează factura**, verificați factura și apăsați **Confirmă**.
- În fila **Alte informații**, verificați **Referință plată** (①). La comanda ramburs, Odoo pune numărul AWB, iar pe factura tipărită apare la **Comunicație plată**.

Completați AWB-ul pe livrare înainte de a confirma factura. Altfel, referința rămâne numărul comenzii sau al facturii.

![Factura comenzii, cu numărul AWB la Referință plată](images/rbs_10_factura.png)

Emiteți factură pentru fiecare comandă și trimiteți-o în RO e-Factura, și pentru persoane fizice. În acest flux, Odoo nu emite bon fiscal.

:::{important}
Dacă livrați cu mașina firmei sau clientul plătește la sediu, în numerar sau cu cardul, emiteți bon fiscal. Pentru livrarea prin curier, confirmați cu contabilul că vi se aplică excepția pentru vânzarea prin corespondență.
:::

## 4. Înregistrați situația curierului

- Deschideți **Facturare → Contabilitate → Importă tranzacție COD**.
- Apăsați **Importă** (①), alegeți fișierul curierului și **Transportator**, apoi **Aplică**. Importul din fișier funcționează numai pentru curierii a căror situație Odoo o poate citi, de exemplu GLS.
- Pentru ceilalți curieri, apăsați **Nou(ă)** și introduceți câte un rând pentru fiecare colet: numărul comenzii la **Referință acceptator plată**, AWB-ul la **Referință de urmărire**, **Valoare** și **Dată**.
- Verificați că totalul rândurilor este egal cu totalul din situația curierului.
- Bifați rândurile și apăsați **Validare** (②).
- Urmăriți coloana **Stare** (③).

![Lista Importă tranzacție COD, cu rândul comenzii în starea Efectuat](images/rbs_11_decont.png)

Starea **Efectuat** înseamnă că valoarea rândului este egală cu suma comenzii, factura este achitată și plata este creată. Data plății este data înregistrată la validare, deci validați situația în luna în care ați primit-o.

Starea **Eroare** înseamnă că suma diferă, fie și cu un ban, sau că referința nu a fost găsită. Nu se înregistrează nimic. Lămuriți diferența cu curierul.

Rândurile din această listă sunt temporare. Validați-le în aceeași sesiune și păstrați fișierul curierului ca document justificativ.

:::{warning}
Dacă introduceți doar numărul unei comenzi care nu are o tranzacție de ramburs, Odoo creează una cu valoarea din rând, fără să o compare cu totalul comenzii. Verificați mai întâi că acea comandă este ramburs și că nu a fost deja încasată altfel.
:::

Nu marcați manual plata ramburs ca efectuată. Odoo refuză acest lucru, ca suma să nu fie înregistrată de două ori.

## 5. Verificați nota plății

Din factură, apăsați **Plăți** și deschideți nota contabilă a plății. Trebuie să fie Dr 512501 = Cr 4111, cu suma rambursului și clientul corect (①).

![Nota contabilă a plății: 512501 Sume în curs de decontare și 411100 Clienți, 1.119,25 lei](images/rbs_12_nota.png)

## 6. Reconciliați viramentul curierului

Când banii intră în bancă, deschideți reconcilierea jurnalului bancar, ca în [Importul extraselor bancare](../contabilitate/importul-extraselor-bancare.md). Potriviți linia viramentului cu liniile deschise din contul 512501. Nota liniei de extras devine Dr 5121 = Cr 512501.

Dacă curierul virează o sumă mai mică, pentru că și-a reținut comisionul, potriviți plățile la valoarea brută. Diferența se închide pe factura curierului: nota este 5121 (suma virată) + 401 (comisionul reținut) = 512501 (suma brută). Comisionul este cheltuiala firmei (de regulă contul 628), cu TVA deductibilă dacă factura are TVA.

Dacă firma folosește jurnalul de decontare al curierului, în care viramentul se potrivește direct cu facturile, nu aplicați și pașii 4–6 pentru aceleași colete. Altfel, aceeași încasare se înregistrează de două ori.

## 7. Colet refuzat

Dacă clientul nu primește coletul, curierul îl returnează și nu încasează nimic.

- Din livrare, apăsați **Retur**, apoi **Retur toate** și validați recepția, după ce coletul ajunge în depozit.
- Din factură, apăsați **Notă credit**, completați motivul, apăsați **Stornare** și confirmați nota de credit. Factura apare stornată, iar în 4111 nu mai rămâne nimic de încasat. Trimiteți și nota de credit în RO e-Factura.
- Anulați comanda.
- Nu validați niciun rând de ramburs pentru această comandă. Tranzacția rămâne în așteptare și după anulare.

În exemplu, nota de credit stornează 925,00 lei din 707, 194,25 lei din 4427 și 1.119,25 lei din 4111. Transportul facturat de curier pentru un colet refuzat rămâne cheltuiala firmei.

Dacă clientul anulează înainte de expediere, din link sau la telefon, este suficient să anulați oferta sau comanda: nu există factură.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La validarea situației apare un mesaj despre contul de încasări restante (**outstanding receipts account**). | Completați contul 512501 pe linia **Plată manuală** a jurnalului. |
| Plata nu se poate potrivi cu extrasul. | Permiteți reconcilierea pe contul 512501. |
| Curierul scrie doar AWB-ul, iar rândul rămâne în **Eroare**. | Completați numărul comenzii la **Referință acceptator plată**. |
| Rândul este **Eroare** pentru o comandă plătită cu cardul. | Lăsați-l. Situația de ramburs nu decontează alte plăți. |
| Suma din factură diferă de cea cerută de curier. | Lămuriți diferența înainte de validare. Rândul cu altă sumă nu se înregistrează. |

La firmele cu TVA la încasare, Odoo trece TVA la exigibilă la data plății, adică data la care validați situația. La virament, data fiscală este cea din extrasul de cont. Dacă cele două date cad în luni diferite, corectați data plății înainte de decontul de TVA.

## Articole conexe

- [Plata ramburs în magazinul online](plata-ramburs.md)
- [Generare AWB curieri](../vanzari/generare-awb-curieri.md)
- [Încasarea comenzilor de vânzare](../vanzari/incasarea-comenzilor.md)
- [Importul extraselor bancare](../contabilitate/importul-extraselor-bancare.md)
