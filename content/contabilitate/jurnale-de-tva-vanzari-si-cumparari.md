# Jurnale de TVA – vânzări și cumpărări

Jurnalele de TVA arată, document cu document, baza și TVA-ul unei luni sau ale unui trimestru. Din ele verificați decontul de TVA (D300) și declarația 394. Conform art. 321 din Codul fiscal și pct. 101 din Norme (titlul VII), firma ține evidența operațiunilor de TVA pe fiecare perioadă fiscală.

## Înainte de a începe

- Toate facturile perioadei sunt confirmate.
- Fiecare regim de TVA are taxa lui, cu rândurile D300 configurate. Dacă o taxă lipsește din rânduri, cereți contabilului să o corecteze.
- Ecranele apar numai dacă funcția de jurnale de TVA este instalată.

## 1. Deschideți jurnalul

- Deschideți **Contabilitate → Raportare**, grupul **Taxe și fiscalitate**.
- Apăsați **Jurnal TVA Cumpărări (RO)** ① sau **Jurnal TVA Vânzări (RO)** ②.

![Meniul Raportare cu cele două jurnale de TVA](images/jtv_01_meniu.png)

## 2. Alegeți perioada

- Apăsați butonul cu data ① și selectați luna sau trimestrul. Implicit este luna trecută.
- Perioada se stabilește după data contabilă. Folosiți aceeași perioadă ca în D300.

Coloana **Rând D300** ② arată rândurile decontului pentru fiecare document.

![Jurnalul de vânzări pe noiembrie 2026, cu coloana Rând D300](images/jtv_02_vanzari.png)

Pentru fiecare taxă folosită în perioadă apar coloanele **Bază** și **TVA**. Stornările apar cu minus.

## 3. Verificați totalurile

- Derulați tabelul spre dreapta.
- Verificați coloana **TVA** ① și coloana **Total document (cu TVA)** ②.

![Totalurile jurnalului de vânzări: TVA 2.215,00 lei și total 23.215,00 lei](images/jtv_03_vanzari_totaluri.png)

Coloana **TVA fără grile D300** trebuie să fie goală. O sumă în ea lipsește din decont, deci verificați documentul cu contabilul.

## 4. Verificați jurnalul de cumpărări

- Deschideți **Jurnal TVA Cumpărări (RO)**.
- Comparați **Nr. document furnizor** ① cu numărul de pe factura primită.
- Verificați rândul din **Rând D300** ②.

![Jurnalul de cumpărări cu șase facturi de furnizor](images/jtv_04_cumparari.png)

La achizițiile cu taxare inversă, coloana **TVA colectată (taxare inversă)** arată TVA-ul colectat. TVA-ul deductibil este în coloana **TVA**.

## 5. Comparați recapitulația cu D300

Sub rândul **Total** este blocul **Recapitulație pe rânduri D300**.

- Comparați coloanele **Bază D300** ① și **TVA D300** ② cu raportul D300 al aceleiași perioade.

![Recapitulația pe rânduri D300 din jurnalul de cumpărări; coloanele dintre denumiri și sume nu apar în imagine](images/jtv_05_recapitulatie.png)

În exemplul din capturi, sumele sunt:

| Ce comparați | Suma |
|---|---|
| Jurnal de vânzări, **TVA** | 2.215,00 lei |
| Jurnal de cumpărări, **TVA colectată (taxare inversă)** | 1.218,00 lei |
| D300, rd. 19 (TVA colectată) și rulajul creditor 4427 | 3.433,00 lei |
| Jurnal de cumpărări, **TVA**; D300, rd. 35; rulajul debitor 4426 | 2.168,00 lei |

Rulajele conturilor se compară fără nota de închidere a TVA. TVA nededusă apare la rd. 30, dar nu în 4426. Ajustările de la rd. 32 și 34 se verifică separat.

## 6. Exportați jurnalul

- Pentru PDF, apăsați **Tipăriți** ①.
- Pentru Excel, apăsați rotița de lângă titlu, apoi **XLSX** ②.

![Butonul Tipăriți și opțiunea XLSX din meniul raportului](images/jtv_06_export.png)

PDF-ul are recapitulația D300 ca tabel separat și locurile **Întocmit** și **Verificat**. Numele pentru semnături se completează în **Setări → Contabilitate → Declarații ANAF România**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factură primită cu întârziere. | Apăsați **Documente → Documente datate înaintea perioadei**. Pentru rândul din decont, vedeți [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md). |
| TVA la încasare. | Factura apare în jurnalul lunii ei și în lunile următoare, cât mai are TVA neexigibil. Verificați coloana **TVA neexigibilă (TVA la încasare)** și comparați-o cu soldul contului 4428, separat la vânzări și la cumpărări. |
| Vreți coloane fixe pe regimuri. | Deschideți **Jurnal TVA Vânzări pe regimuri (RO)** sau varianta de cumpărări. Coloana **Alte operațiuni** trebuie să fie goală. |
| Firma deduce TVA pe bază de pro-rata. | Dacă pro-rata este configurată în Odoo, jurnalul de cumpărări arată TVA dedusă după aplicarea procentului, iar restul în coloana **TVA nededusă**. Nota de regularizare anuală nu apare în jurnal. Vedeți [TVA deductibil integral, parțial sau nedeductibil](deductibilitate-tva.md). Fără această configurare, țineți calculul separat. |
| O factură lipsește din jurnal. | Liniile ei nu au nicio taxă. Dacă perioada nu este declarată și factura nu a fost transmisă în e-Factura, puneți taxa corectă. Altfel, stabiliți corecția cu contabilul. Operațiunile scutite sau neimpozabile au nevoie de taxa 0% potrivită. |
| Coloanele pe taxe dispar. | Dezactivați butonul **Comparație**. |
| Vreți TVA colectată din taxarea inversă și în jurnalul de vânzări. | Cereți administratorului bifa **Jurnale TVA - TVA colectată prin taxare inversă în jurnalul de vânzări**. |

Lista coloanelor pe regimuri se modifică din **Contabilitate → Configurare → Contabilitate → Coloane jurnale de TVA (RO)**, de către administratorul contabil.

Mai departe: [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md) și [Declarația 394 (D394)](declaratia-394-d394-generare-verificare-si-depunere.md).

**Proces:** CB043
