# TVA la încasare: achiziții, ieșirea din sistem și verificare

La cumpărături, TVA la încasare înseamnă că deduceți TVA numai pentru ce ați plătit. Regula se aplică în două situații: furnizorul aplică sistemul, sau firma dumneavoastră îl aplică. După ieșirea din sistem, facturile emise sau primite cât l-ați aplicat rămân la încasare, așa că soldul contului 4428 trebuie urmărit până se închide.

Acest articol continuă [TVA la încasare](tva-incasare.md), unde se află configurarea și vânzările. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Configurarea din primul articol este făcută și verificată.
- Pentru furnizorii în sistem, regimul lor este actualizat de la ANAF sau pus pe partener.
- Extrasul de bancă este disponibil pentru reconciliere.

## 1. Înregistrați achiziția de la un furnizor în sistem

Exemplul: firma obișnuită primește de la Furnizor Beta Demo SRL factura BETA-0045 din 12 noiembrie 2026, de 1.000 lei plus TVA 21% de 210 lei.

- Creați factura de furnizor, cu **Data facturii** egală cu data emiterii, și apăsați **Confirmă**. Odoo pune singur poziția **Sistem de colectare TVA** și taxa la încasare.
- În fila **Elemente jurnal**, verificați TVA pe 442820 ①.
- După plată, deschideți **Înregistrări pe bază de numerar** ②.

![Factura de furnizor cu TVA pe 442820](images/tva2_01.png)

Reconciliați apoi plata din extras cu factura, ca la vânzare. La plata a 605 lei pe 27 noiembrie, nota mută TVA în 4426 ① din 442820 ②, adică 105 lei. Baza de 500 lei apare pe ambele părți ale contului de cheltuieli ③. Restul de 105 lei rămâne în 442820 până la plata restului.

![Nota de TVA la plata parțială a furnizorului](images/tva2_02.png)

Dacă furnizorul nu aplică sistemul la data facturii, Odoo nu lasă confirmarea unei facturi cu taxă la încasare și afișează „Partenerul … nu aplică TVA la încasare la data facturii.” Alegeți taxa obișnuită sau actualizați regimul furnizorului.

## 2. Cumpărați când firma dumneavoastră este în sistem

Dacă ați bifat **Compania aplică TVA la încasare**, toate achizițiile interne sunt la încasare, și de la furnizorii obișnuiți. Odoo pune poziția singur.

Exemplul: pe 5 decembrie 2026, Furnizor Gama Demo SRL facturează 400 lei plus TVA 84 lei. Factura pune 84 lei în 442820. La plata a 484 lei pe 18 decembrie, nota trece 84 lei în 4426, iar baza de 400 lei apare în decontul pe decembrie.

## 3. Ieșiți din sistem

Data de la care ieșirea produce efecte depinde de motiv:

- **La cerere:** din prima zi a perioadei fiscale următoare celei în care ați depus notificarea. Notificarea se depune între 1 și 20 ale lunii. În primul an de aplicare nu puteți renunța.
- **La depășirea plafonului** (5.500.000 lei din 2027): aplicați sistemul și în perioada fiscală următoare celei a depășirii, apoi ieșiți. Notificarea se depune până la 20 a lunii următoare perioadei în care ați depășit plafonul.

În Odoo, faceți schimbarea așa:

- Confirmați mai întâi facturile în ciornă.
- La data stabilită, deschideți **Contabilitate → Configurare → Setări**, debifați **Compania aplică TVA la încasare** și apăsați **Salvează**.

De la această dată, vânzările noi au TVA obișnuit, pe 4427. Facturile confirmate înainte nu se modifică și soldul 4428 nu se mută singur.

În exemplu, ieșirea este la 1 ianuarie 2027. Factura de 2.000 lei plus TVA 420 lei din 15 decembrie 2026 rămâne la încasare. La încasarea a 1.210 lei pe 1 ianuarie 2027 ①, nota trece 210 lei din 442810 ② în 4427 ③. O factură nouă de 500 lei din 1 ianuarie are TVA de 105 lei direct pe 4427.

![Încasare după ieșirea din sistem](images/tva2_03.png)

Pentru un storno la o factură emisă în sistem, deschideți factura și apăsați **Notă credit**. Nota păstrează taxa la încasare și 442810. Dacă factura este deja încasată, parțial sau total, verificați de mână contul de TVA.

## 4. Urmăriți ce rămâne neexigibil

- Deschideți **Contabilitate → Raportare → Registre → Cartea mare**.
- Alegeți perioada și căutați 442810 ① și 442820 ②.

![Soldurile de TVA neexigibilă în cartea mare](images/tva2_04.png)

În exemplu, în 442810 rămân 210 lei în credit, din factura din decembrie. În 442820 rămân 105 lei în debit, din factura Beta. Deschideți fiecare cont și verificați că soldul se explică prin facturi neîncasate sau neplătite. [Jurnalele de TVA](jurnale-de-tva-vanzari-si-cumparari.md) au coloana **TVA neexigibilă (TVA la încasare)** pentru aceeași comparație.

Soldul nu devine exigibil singur după un termen. Devine însă exigibil și la compensare sau la cesiunea creanței. La falimentul clientului, TVA neexigibilă se anulează. Analizați separat facturile vechi rămase neîncasate.

## 5. Verificați în D300

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 300** și alegeți luna încasării sau a plății.
- Deschideți grupele de livrări și achiziții interne.
- Verificați rândul 9 ① și rândul 24 ②.

![Decontul de TVA cu suma proporțională la încasare și la plată](images/tva2_05.png)

În noiembrie, rd. 9 are baza 500 și TVA 105 din încasarea de la client, iar rd. 24 are baza 500 și TVA 105 din plata furnizorului. Nu există rânduri principale separate pentru TVA la încasare. Pentru rândurile de TVA neexigibilă din fișierul ANAF, vedeți [D300](decontul-de-tva-d300-generare-verificare-si-depunere.md).

## 6. Desfaceți o reconciliere dintr-o lună declarată

Se întâmplă când o încasare a fost pusă pe factura greșită, iar decontul lunii este deja depus. Nu deblocați perioada.

- Deschideți factura. În zona plăților, apăsați butonul **ⓘ** de lângă „Plătit pe …”, apoi **Anulare reconciliere**.

Odoo face o notă inversă în prima zi de după data de blocare a TVA. Nota declarată rămâne neschimbată. Factura primește o notă internă ① care spune ce notă declarată se regularizează, prin care notă și la ce dată.

![Nota internă de regularizare de pe factură](images/tva2_06.png)

În exemplu, data de blocare este 30 noiembrie 2026, iar nota inversă are data 1 decembrie 2026. Data de blocare o puneți după depunerea decontului, din [Blocarea perioadei](situatii-lunare-validare-si-blocarea-perioadei.md).

Nota inversă păstrează rândul cotei: suma apare cu minus la rd. 9 al perioadei curente, nu la un rând de regularizări. Dacă decontul depus a fost greșit, corecția se declară la regularizări: rd. 16 la vânzări, rd. 33 la achiziții. Totalul TVA este același, dar rândul diferă, deci verificați decontul înainte de depunere. Dacă mutați încasarea pe altă factură la încasare, cu aceeași cotă și aceeași sumă, totalul TVA nu se schimbă.

Folosiți butonul de pe factură. Desfacerea din ecranul de reconciliere bancară poate fi refuzată, cu mesajul că operațiunea ar afecta o declarație fiscală deja emisă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bon fiscal de la un furnizor în sistem, la o firmă obișnuită. | Odoo pune TVA obișnuit, pe 4426, la data bonului. Este corect numai dacă bonul este achitat la acea dată. Cu o taxă la încasare aleasă de mână, confirmarea se oprește. |
| Cheltuială cu TVA deductibil 50%, la încasare, cota 21%. | Folosiți **21% ND 50% la încasare**. Partea nedeductibilă merge pe 6352 la factură, restul așteaptă plata. La un mijloc fix sau un stoc, corectați contul părții nedeductibile. |
| Aceeași situație la 11%. | Nu există taxă pereche. Banda galbenă de pe factură avertizează. Stabiliți cu contabilul înregistrarea. |
| Furnizorul iese din sistem. | Sincronizați-l cu ANAF. Dacă i-ați pus poziția de mână, scoateți-o. |

## Articole conexe

- [TVA la încasare](tva-incasare.md)
- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Declarația 394](declaratia-394-d394-generare-verificare-si-depunere.md)
- [Blocarea perioadei și validarea situațiilor lunare](situatii-lunare-validare-si-blocarea-perioadei.md)
