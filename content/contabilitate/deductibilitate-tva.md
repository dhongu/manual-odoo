# TVA deductibil integral, parțial sau nedeductibil

Nu tot TVA-ul de pe o factură de furnizor se poate deduce. O cheltuială folosită pentru activitatea taxabilă se deduce integral. Cheltuielile cu unele vehicule se deduc 50%, iar altele nu dau drept de deducere. O firmă cu activitate mixtă, taxabilă și scutită fără drept de deducere, deduce achizițiile comune în proporția dată de **pro-rata**.

Odoo aplică procentul pe factura de furnizor și împarte TVA-ul între contul 4426 și un cont de cheltuială. Baza facturii rămâne întreagă pe contul ei. În decont, rd. 30 arată TVA integral, iar rd. 31 numai partea dedusă. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Alegeți tratamentul corect

| Achiziția | Ce folosiți | În exemplu, la TVA 21% |
|---|---|---|
| Numai pentru activitatea taxabilă | Taxa obișnuită de achiziție | Marfă 1.000: TVA 210 în 4426 |
| Vehicul cu deducere limitată | Taxa **21% ND 50%** | Motorină 500: 52,50 în 4426, 52,50 în 6352 |
| Fără drept de deducere | Taxa **21% ND 100%** | Serviciu 300: 63 în 6352 |
| Comună, la activitate mixtă | Taxă cu regim de pro-rata | Curățenie 500, pro-rata 80%: 84 în 4426, 21 în 635 |

Limita de 50% se aplică vehiculelor de cel mult 3.500 kg și cel mult 9 scaune, inclusiv scaunul șoferului. Nu se aplică vehiculelor folosite exclusiv în scop economic, dovedit cu foaia de parcurs, și nici celor exceptate de lege: curierat, pază, taxi, agenți de vânzări, închiriere, școli de șoferi sau vehicule cumpărate ca marfă.

La stocuri și mijloace fixe, TVA-ul nededus intră în costul bunului, nu pe 6352. Corectați contul pe factură.

![Nota unei facturi cu taxa 21% ND 50%: 52,50 lei în 442600 și 52,50 lei în 635200](images/ded_07_taxa50.png)

![Nota unei facturi cu taxa 21% ND 100%: tot TVA-ul, 63 lei, în 635200](images/ded_08_nededuc.png)

Contul 6352 vine din planul de conturi din Odoo, nu din reglementările contabile. La vehicule, limita de 50% de la impozitul pe profit se aplică și TVA-ului nededus, deci nu tratați tot soldul 6352 ca nedeductibil.

Pentru taxele 50% și 100% nedeductibile nu aveți altceva de configurat. Restul articolului descrie pro-rata.

## Înainte de a începe

- Stabiliți cu contabilul ce taxe de achiziție intră în pro-rata și procentul provizoriu al anului.
- Pe jurnalul de achiziții (**Contabilitate → Configurare → Contabilitate → Jurnale**), completați **Cont acțiuni private** cu contul 635 pentru TVA-ul nededus prin pro-rata. În exemplu, contul este 635100. Din 2024, contul 6351 este destinat impozitului suplimentar pentru anumite sectoare; dacă îl folosiți așa, creați alt analitic al contului 635 pentru pro-rata. Fără un cont completat, TVA-ul nededus rămâne pe contul cheltuielii.
- Aveți drepturi de administrator pe contabilitate, pentru meniul de configurare.

Numele **Cont acțiuni private** este o traducere nepotrivită. Aici el ține TVA-ul nededus.

## 1. Setați regimul taxei

- Deschideți **Contabilitate → Configurare → Contabilitate → Taxe** și alegeți taxa de achiziție pentru cheltuieli comune.
- Treceți la **Opțiuni Avansate**.
- La **Deductibilitate TVA România** ① alegeți **TVA deductibil parțial / pro-rata**.
- Verificați **Procent TVA deductibil implicit %** ②. Odoo îl folosește numai când nu există o pro-rata confirmată.

![Fila Opțiuni Avansate a taxei 21% S, cu regimul pro-rata și procentul implicit](images/ded_01_taxa.png)

Regimul se aplică tuturor facturilor de furnizor cu această taxă. Celelalte valori sunt **Standard** (Odoo nu schimbă nimic), **TVA deductibil integral** și **TVA nedeductibil**. La ultima, și la afectarea directă 0% de la pasul 3, TVA-ul intră pe contul cheltuielii sau al bunului, nu în 635.

## 2. Introduceți pro-rata anului

Deschideți **Contabilitate → Configurare → Configurare TVA deductibil → TVA pro-rata**.

![Meniul Configurare, cu secțiunea Configurare TVA deductibil](images/ded_00_meniu.png)

- Apăsați **Nou(ă)** și completați **Data de început** și **Data de sfârșit**.
- La **Tip pro-rata** ① alegeți **Provizorie**.
- Completați **Procent TVA deductibil %** ②. În exemplu, 80. În pagina **Note** păstrați calculul.
- Apăsați **Confirmă** ③. Numai o pro-rata confirmată se aplică.
- Comunicați la ANAF pro-rata provizorie până la 25 ianuarie inclusiv.

![Pro-rata provizorie de 80% pentru anul 2026, înainte de confirmare](images/ded_02_prorata.png)

## 3. Înregistrați factura de furnizor

Pe fiecare linie alegeți taxa, apoi verificați **Afectare deductibilitate TVA** ①:

- **Pro-rata (achiziție cu destinație mixtă)**: valoarea implicită, pentru cheltuieli comune;
- **Afectare directă - activitate taxabilă (100%)**: deducere integrală, indiferent de pro-rata;
- **Afectare directă - activitate scutită (0%)**: fără deducere.

Folosiți afectarea directă ori de câte ori știți sigur pentru ce activitate este achiziția. Coloana **Profesional** ② arată procentul deductibil al liniei.

![Factura de chirie, cu o linie pe pro-rata la 80% și una afectată direct la 100%](images/ded_05_factura.png)

După **Confirmă**, verificați pagina **Elemente jurnal**. Din TVA de 630 lei, 588 merg în 4426 (168 din linia comună și 420 din linia afectată direct), iar 42 în 635100.

![Nota facturii de chirie: 588 lei în 4426 și 42 lei în 635100](images/ded_06_nota.png)

Odoo stabilește procentul definitiv al liniilor la confirmare. O ciornă creată prin import poate arăta 100% până atunci.

## 4. Recalculați ciornele

O ciornă creată înainte de confirmarea pro-ratei păstrează procentul vechi. Deschideți pro-rata confirmată și apăsați **Recalcul facturi draft**. Puteți folosi și meniul cu același nume.

- Verificați **De la** ① și **Până la** ②. Perioada se referă la data contabilă.
- Apăsați **Recalculează** ③.

![Fereastra de recalcul al ciornelor pentru anul 2026](images/ded_03_recalcul.png)

Un mesaj arată câte ciorne au fost recalculate. Facturile postate și liniile cu afectare directă nu se schimbă.

## 5. Verificați înainte de D300 și D394

- Deschideți **Contabilitate → Configurare → Configurare TVA deductibil → Pre-verificare deductibilitate TVA**.
- Completați **De la** ① și **Până la** ② și apăsați **Verifică** ④.
- Citiți lista ③: procentul așteptat și cel aplicat.

![Pre-verificarea pe decembrie, cu factura de chirie semnalată: așteptat 80, aplicat 100](images/ded_04_preverificare.png)

În exemplu, factura de chirie fusese confirmată înainte de pro-rata. Corectați-o așa: **Resetare la Ciornă**, apoi **Confirmă**. Dacă perioada este depusă sau blocată, nu modificați factura, ci corectați prin regularizare.

- **Deductibilitate incoerentă** (roșu): procentul de pe linie diferă de cel cerut.
- **Fără pro-rata confirmată (fallback)** (galben): s-a folosit procentul implicit al taxei.

Apoi generați [decontul D300](decontul-de-tva-d300-generare-verificare-si-depunere.md). La rd. 30 apare TVA-ul întreg, iar la rd. 31 numai partea dedusă. Verificați și [D394](declaratia-394-d394-generare-verificare-si-depunere.md). La sfârșitul anului, faceți [regularizarea pro-ratei](regularizare-pro-rata.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| TVA-ul nededus prin pro-rata a ajuns pe contul cheltuielii. | Completați contul pe jurnalul de achiziții. Ciornele se corectează la următoarea modificare. |
| O factură are și pro-rata, și afectare directă 0%. | Verificați nota. Odoo face o singură linie de TVA nededus, pe contul părții mai mari. Cereți facturi separate sau corectați linia. |
| Factura din decembrie se înregistrează în ianuarie. | Odoo aplică pro-rata noului an, după data contabilă. Verificați dacă este tratamentul potrivit. |
| Apare eroare la a doua pro-rata a anului. | Pentru același interval se admite o singură provizorie și o singură definitivă confirmată. |
| Firma folosea vechiul grup „TVA 21% (50% Nedeductibil)”. | Folosiți taxa **21% ND 50%**. Verificați produsele și pozițiile fiscale. |

## Articole conexe

- [Regularizarea anuală a pro-ratei](regularizare-pro-rata.md)
- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Jurnale de TVA: vânzări și cumpărări](jurnale-de-tva-vanzari-si-cumparari.md)
- [Impozitul pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md)
