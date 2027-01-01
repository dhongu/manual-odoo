# Regularizarea anuală a pro-ratei TVA

În cursul anului deduceți achizițiile comune cu o pro-rata provizorie. După încheierea anului calculați pro-rata definitivă, din operațiunile realizate efectiv. Diferența de TVA se regularizează printr-o notă contabilă datată în decembrie, care intră în ultimul decont al anului.

Faceți regularizarea înainte de a depune și de a închide decontul pe decembrie sau pe trimestrul IV. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Toate facturile de furnizor ale anului sunt confirmate și [pre-verificate](deductibilitate-tva.md).
- Pro-rata provizorie a anului este confirmată.
- Aveți procentul definitiv. Odoo nu îl calculează din vânzări.
- Contul 635 folosit pentru pro-rata nu este și contul impozitului suplimentar pe sectoare (6351). Vedeți [configurarea](deductibilitate-tva.md).
- Verificați în jurnalul de operațiuni diverse că nu există deja o regularizare pentru același an. Ecranul nu verifică acest lucru.

## 1. Introduceți pro-rata definitivă

- Deschideți **Contabilitate → Configurare → Configurare TVA deductibil → TVA pro-rata** și apăsați **Nou(ă)**.
- Completați anul, alegeți **Tip pro-rata**: **Definitivă**, scrieți procentul și apăsați **Confirmă**.

Rotunjiți procentul definitiv în sus, la număr întreg: 69,2% devine 70%. Odoo nu îl rotunjește. Metoda de calcul se anexează la decont.

În exemplu, provizoria este 80%, iar definitiva 70%. Lista păstrează ambele pro-rate confirmate.

După această confirmare, pre-verificarea pe anul încheiat semnalează liniile deduse cu 80%. Este normal. Nu modificați acele facturi, deoarece diferența se corectează prin nota de mai jos.

## 2. Calculați diferența

Ecranul **Regularizare Anuală Pro-rata TVA** nu are intrare în meniu. Cereți consultantului sau administratorului linkul direct și salvați-l la favorite.

- Verificați **Anul fiscal** ①. Odoo propune anul anterior.
- Alegeți **Pro-rata provizorie** ② și **Pro-rata definitivă** ③.
- Apăsați **Calculează** ④.

![Fereastra de regularizare cu anul 2026 și cele două pro-rate alese](images/ded_09_regularizare.png)

Calculul pornește de la tot TVA-ul liniilor marcate **Pro-rata** din facturile de furnizor postate, după data contabilă. Notele de credit îl scad. Liniile cu afectare directă nu intră.

**Atenție la TVA la încasare:** calculul include și TVA de pe facturile încă neplătite, care nu este dedusă. Dacă aveți astfel de facturi în pro-rata, calculați diferența separat și faceți nota manual.

În exemplu, TVA-ul comun este 315 lei: 210 din chirie și 105 din curățenie. S-au dedus 252 lei (80%). Cu 70% trebuiau deduși 220,50 lei ①. Diferența este de 31,50 lei dedusă în plus.

## 3. Generați nota

- Alegeți **Jurnal ajustare** ②, un jurnal de operațiuni diverse.
- Verificați **Data ajustare**: trebuie să fie în decembrie. Odoo propune 31 decembrie.
- Verificați **Cont TVA deductibilă (4426)** ③ și **Cont TVA nedeductibilă (635x)** ④. Al doilea este contul 635 din jurnalul de achiziții.
- Apăsați **Generează notă contabilă** ⑤.

![Rezultatul calculului, cu 31,50 lei dedus în plus și datele notei](images/ded_10_rezultat.png)

Odoo postează nota și o deschide. Sensul ei depinde de rezultat:

| Rezultat | Nota |
|---|---|
| Definitiva este mai mare: ați dedus prea puțin. | 4426 = 635 |
| Definitiva este mai mică: ați dedus prea mult. | 635 = 4426 |
| Nu există diferență. | Nu se generează notă. |

![Nota de regularizare: 31,50 lei în debitul 635100 și în creditul 442600](images/ded_11_nota.png)

## 4. Verificați decontul

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 300** și alegeți decembrie ①.
- Verificați rd. 31 ②, rd. 34 ③ și rd. 35 ④.

![Declarația 300 pe decembrie 2026: rd. 31 este 934,50, rd. 34 este -31,50, rd. 35 este 903,00](images/ded_12_d300.png)

Linia 4426 a notei ajunge singură la rd. 34 **Ajustări pro-rata / ajustări de taxă**. Rândul 35 devine 903 lei, adică 934,50 minus 31,50. După această verificare, [închideți luna](inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare cererea de a data ajustarea în decembrie. | Puneți în **Data ajustare** o zi din decembrie a anului regularizat. |
| Decontul pe decembrie este deja depus sau perioada blocată. | Înscrieți diferența la regularizări, în decontul perioadei în care constatați eroarea. Ecranul acceptă numai o dată din decembrie, deci faceți nota manual. |
| Ați generat nota cu un procent greșit. | Stornați nota, corectați pro-rata, apoi calculați din nou și verificați suma. |
| Diferența este zero, deși procentele diferă. | Facturile au deja procentul definitiv. Nu înregistrați nimic. |
| Aveți imobilizări sau investiții cu destinație mixtă. | După primul an, ajustați anual o cincime din TVA la bunurile mobile și o douăzecime la imobile. Odoo nu face acest calcul. |

## Articole conexe

- [TVA deductibil integral, parțial sau nedeductibil](deductibilitate-tva.md)
- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Închiderea lunii și a anului](inchiderea-lunii-si-a-anului.md)
