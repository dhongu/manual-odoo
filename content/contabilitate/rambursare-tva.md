# Cererile de rambursare a TVA

Într-o lună cu investiții sau cu stocuri mari, TVA deductibilă poate depăși TVA colectată. Diferența este o sumă negativă de TVA: o creanță față de buget, ținută în contul 4424 „TVA de recuperat”. Aveți două variante. O **reportați** și ea scade TVA de plată din decontul următor sau cereți **rambursarea** ei.

Cererea de rambursare este chiar decontul D300 depus cu opțiunea bifată. Nu există un formular separat. În Odoo, cererea este o fișă de urmărire: ține termenul, decizia ANAF, dobânda și notele contabile. Ea nu trimite nimic la ANAF.

Contează soldul cumulat de la rd. 45 al decontului: suma negativă a lunii plus cea reportată din lunile anterioare. Aceeași sumă nu poate fi și reportată, și cerută la rambursare. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Reportare sau rambursare

| | Reportare | Rambursare |
|---|---|---|
| Când | La orice sold de la rd. 45. Este obligatorie până la 5.000 lei inclusiv. | Numai dacă soldul de la rd. 45 trece de 5.000 lei. |
| În decont | Suma trece la rd. 41 al decontului următor. | Decontul are opțiunea de rambursare și contul bancar. Suma nu se mai reportează. |
| Ce faceți în Odoo | Numai **Validează** pe declarația lunii. | Pașii de mai jos. |
| Cum se stinge 4424 | Prin nota manuală 4423 = 4424, cu cel mai mic dintre cele două solduri, la sfârșitul lunii cu TVA de plată. Închiderea TVA nu o face singură. | Prin încasare sau prin compensarea făcută de ANAF. |

**La reportare nu folosiți fereastra de la pasul 1**, deși ea conține și varianta **Reportez soldul în D300 luna viitoare**. Nota de închidere a TVA înregistrează deja soldul în 4424, iar fereastra l-ar înregistra a doua oară.

## Înainte de a începe

- Facturile lunii sunt confirmate și [decontul D300](decontul-de-tva-d300-generare-verificare-si-depunere.md) este verificat.
- Compania are un cont bancar cu IBAN. Odoo îl scrie în decont.
- Nu ați depus încă decontul. Opțiunea trebuie aleasă înainte de generarea fișierului.
- Depuneți decontul în termenul legal. Dacă îl depuneți după termen, suma nu se rambursează și se preia în decontul următor.

Exemplul: în septembrie 2026, firma are TVA deductibilă de 10.500 lei și TVA colectată de 4.200 lei. Nu are sume reportate, deci soldul de la rd. 45 este de 6.300 lei.

## 1. Alegeți rambursarea

- Deschideți **Contabilitate → Contabilitate → Închidere → Declarații fiscale** și apăsați **Revizuire** pe cardul D300 al lunii.
- Apăsați pe titlul verificării **TVA de recuperat — alegere opțiune**.
- Alegeți decontul ① și scrieți tot soldul de la rd. 45 ②, inclusiv suma reportată din lunile anterioare. Odoo nu le completează singur și nu verifică nici suma, nici limita de 5.000 lei.
- Alegeți **Solicit rambursarea de la ANAF** ③ și apăsați **Confirmă** ④.

![Fereastra de alegere, cu decontul pe septembrie, suma de 6.300 lei și opțiunea de rambursare](images/rbt_01_optiune.png)

Odoo marchează decontul cu cerere de rambursare, alege primul cont bancar al companiei și deschide cererea creată. Confirmați o singură dată: fiecare confirmare creează altă cerere.

## 2. Anulați nota provizorie

La confirmare, Odoo postează și nota 4424 = 4426 cu suma cerută ①. O găsiți în câmpul **Notă 4424** ②. Când validați declarația, nota de închidere a TVA înregistrează aceeași creanță. Dacă rămân ambele, 4424 arată 12.600 lei în loc de 6.300, iar 4426 rămâne cu sold creditor de 6.300 lei.

- Apăsați pe nota din câmpul **Notă 4424** ②.
- Apăsați **Resetare la Ciornă**, apoi **Anulează înregistrarea**.
- Lăsați butonul **Depune la ANAF** ③ pentru pasul 4.

![Cererea în starea Draft, cu suma solicitată și nota 4424](images/rbt_02_cerere.png)

Păstrați nota numai dacă închideți TVA manual, fără butonul **Validează**. Atunci mai înregistrați 4427 = 4426 cu TVA colectată.

## 3. Generați decontul și închideți TVA

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 300** și alegeți luna. Verificați luna și când intrați din verificarea **Generează D300 (TVA)**, fiindcă raportul se poate deschide pe altă perioadă.
- Generați fișierul și verificați în el opțiunea de rambursare, banca, IBAN-ul și rd. 45: 6.300 lei.
- Depuneți decontul. Vedeți [Depunerea declarațiilor](depunere-declaratii.md).
- Apăsați **Validează** pe declarația lunii.

Nota de închidere stinge 4427 ① și 4426 ②, iar diferența intră în debitul 4424 ③.

![Nota de închidere a TVA pe septembrie: 4.200 lei în 442700, 10.500 lei în 442600 și 6.300 lei în 442400](images/rbt_03_inchidere.png)

Verificați în [fișa contului](fisa-de-cont.md) 4424 că luna are o singură înregistrare, de 6.300 lei, și că 4426 și 4427 nu au sold.

## 4. Urmăriți termenul

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Rambursare TVA** și cererea.
- Completați **Data depunere** ① cu data din recipisa decontului, apoi apăsați **Depune la ANAF**. Butonul schimbă numai starea. Dacă data este goală, Odoo pune data de azi.

Odoo calculează **Termen ANAF (45 zile)** ②. După termen arată zilele de depășire ③ și dobânda estimată ④, de 0,02% pe zi: 6.300 × 0,02% × 26 zile = 32,76 lei. În listă, cererea depășită apare cu roșu.

![Cererea depusă pe 23 octombrie, cu termenul 7 decembrie depășit cu 26 de zile](images/rbt_04_termen.png)

Dacă rambursarea cere inspecție fiscală, apăsați **În inspecție fiscală**. Termenul este atunci de cel mult 90 de zile de la înregistrare, fără perioadele de suspendare. Se poate prelungi și când ANAF cere probe. Odoo calculează în continuare de la 45 de zile, deci termenul și dobânda afișate nu mai sunt corecte.

Dobânda estimată nu se înregistrează în contabilitate; ea se acordă la cererea dumneavoastră.

## 5. Înregistrați aprobarea și încasarea

ANAF aprobă toată suma, iar banii intră pe 17 decembrie, la 10 zile după termen, cu o dobândă de 12,60 lei.

- Apăsați **Aprobat integral**. Odoo completează suma aprobată.
- Completați **Data soluționare** ① cu data din extras, nu cu data deciziei. Ea oprește calculul dobânzii și dă data notei.
- Completați **Sumă virată / compensată** ② și, numai dacă decizia o prevede, **Dobândă acordată de ANAF** ③.
- Apăsați **Înregistrează virat ANAF** ④.

![Cererea aprobată, cu data soluționării, suma virată și dobânda acordată](images/rbt_05_aprobata.png)

Nota stinge creanța ① și trece dobânda la venituri ②.

![Nota de încasare: 6.300 lei din 442400 și 12,60 lei în 758800, prin 512100](images/rbt_06_nota_incasare.png)

Aceeași sumă vine și în extrasul de bancă. Nota de mai sus folosește contul 512100, iar jurnalul de bancă are contul lui, de exemplu 512101. Ca încasarea să nu apară de două ori:

- În [extrasul băncii](reconcilieri-extrase-standard-odoo.md), la linia de 6.312,60 lei, apăsați **Setează contul** ①.
- Alegeți 512100, contul din nota de încasare.

![Linia din extras, cu butonul Setează contul](images/rbt_07_extras.png)

La final, 512100 nu mai are sold, banii sunt în 512101, iar 4424 este zero.

## 6. Aprobare parțială și compensare

ANAF poate aproba mai puțin și poate stinge cu suma aprobată alte obligații. În octombrie, firma cere 7.350 lei. ANAF aprobă 7.000 și îi compensează cu TVA de plată pe noiembrie, de 8.400 lei, scadentă pe 21 decembrie. Compensarea are loc numai când ambele sume sunt exigibile, deci nu înainte de această dată.

- Completați **Sumă aprobată de ANAF** ①, apoi apăsați **Aprobat parțial**.
- Completați **Data soluționare** cu data compensării din decizia ANAF, nu cu data comunicării.
- Completați **Sumă virată / compensată** ②. Odoo nu verifică dacă suma depășește ce s-a aprobat.
- Alegeți **Cont datorie compensată** ③. Odoo propune 4423. Pentru alt impozit sau pentru contribuții, alegeți contul datoriei.
- Apăsați **Înregistrează compensare** ④.

![Cererea aprobată parțial, cu 7.000 lei compensați în contul 442310](images/rbt_08_partial.png)

Nota este 4423 ① = 4424 ②, cu 7.000 lei. Diferența de 1.400 lei din TVA pe noiembrie se plătește prin bancă până la aceeași dată.

![Nota de compensare: 7.000 lei în debitul 442310 și în creditul 442400](images/rbt_09_compensare.png)

**Suma respinsă**, aici 350 lei, rămâne în 4424. Odoo nu face nicio notă pentru ea, nici la **Aprobat parțial**, nici la **Respins**. Citiți motivul din decizie:

- dacă o contestați, depuneți contestația în 45 de zile de la comunicarea deciziei. Lăsați suma în 4424 până la soluționare, dar nu o reportați în decont;
- dacă acceptați că TVA este nedeductibilă și ea se leagă de o achiziție anume, înregistrați contul cheltuielii sau al bunului = 4424. Altfel, înregistrați 635 = 4424;
- dacă suma vine dintr-o eroare dintr-un an încheiat, înregistrați 1174 = 4424. Erorile nesemnificative pot merge pe cheltuieli, dacă politica contabilă permite.

Confirmați nota cu contabilul firmei. După ea, 4424 are sold zero.

## 7. Evitați folosirea sumei de două ori

Odoo completează rd. 41 al decontului cu soldul contului 4424 de la sfârșitul perioadei precedente. Îl lasă gol numai în decontul **imediat următor** celui cu cerere de rambursare. Sumele cerute și nesoluționate la începutul perioadei reapar în deconturile de după. Cu cererile din exemplul de mai sus:

| Decont | Rd. 41 în fișier | Corect |
|---|---|---|
| Septembrie, cu cerere de 6.300 lei | 0 | 0 |
| Octombrie, cu cerere de 7.350 lei | 0 | 0 |
| Noiembrie, cu TVA de plată | 0 | 0 |
| Decembrie | **6.650** | 0 |

La 30 noiembrie, 4424 avea 13.650 lei, din ambele cereri. Odoo a scăzut din ei 7.000 lei: TVA pe noiembrie stinsă prin compensare, pe care nu o consideră plătită.

Validatorul ANAF nu semnalează eroarea, iar TVA de plată iese mai mică decât cea datorată. Raportul de pe ecran nu arată rd. 41, deci verificați fișierul generat. Cât timp aveți o cerere nesoluționată la începutul perioadei:

- comparați rd. 41 cu soldul 4424 **fără** sumele cerute la rambursare și fără cele respinse;
- verificați și rd. 38: aici intră numai TVA de plată din decontul precedent, neachitată până la depunere. Odoo o poate afișa prea mare, dacă ați stins-o prin compensare sau ați plătit-o după sfârșitul perioadei. O poate afișa prea mică, fiindcă scade din ea soldul 4424, chiar dacă l-ați cerut la rambursare;
- dacă rândurile nu corespund, nu depuneți fișierul XML generat. Corectați rândurile în formularul PDF ANAF și verificați totalurile înainte de semnare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Cardul **Opțiuni decont D300** nu se deschide. | Folosiți fereastra de la pasul 1. Ea bifează cererea de rambursare în decont. |
| Ați folosit fereastra pentru reportare. | Anulați nota 4424 = 4426 din jurnalul de operațiuni diverse. |
| ANAF compensează o parte și virează restul. | O cerere se închide cu o singură înregistrare. Înregistrați compensarea pe cerere, iar în extras puneți virarea direct pe 442400, cu **Setează contul**. |
| ANAF compensează și dobânda. | Lăsați gol câmpul dobânzii, altfel compensarea se oprește. Înregistrați manual contul datoriei = 7588. |
| Ați înregistrat greșit încasarea. | Anulați nota din **Notă încasare** și înregistrați manual nota corectă. Starea cererii nu revine singură. |
| Renunțați la rambursare. | Depuneți o notificare la ANAF înainte de comunicarea deciziei. Suma se preia în decontul perioadei următoare notificării. |
| Ați creat cererea cu **Nou(ă)**, din listă. | Cererea nu bifează opțiunea în decont. Folosiți această cale numai pentru deconturi deja depuse cu rambursare. |

## Articole conexe

- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Regularizarea anuală a pro-ratei](regularizare-pro-rata.md)
- [TVA deductibil integral, parțial sau nedeductibil](deductibilitate-tva.md)
- [Rambursarea TVA plătite în alt stat UE (D318)](rambursare-tva-ue.md)
