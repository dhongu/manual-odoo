# Producția în curs la închiderea lunii

La sfârșitul lunii, unele comenzi de producție sunt începute, dar neterminate. Materialele sunt deja tăiate sau montate și s-au lucrat ore, însă Odoo nu a făcut nicio notă: notele apar abia la finalizarea comenzii. Fără o înregistrare separată, luna suportă salariile, dar nu arată valoarea a ceea ce s-a lucrat.

Această valoare se înregistrează în contul 331, prin 711, la ultima zi a lunii, și se reia la începutul lunii următoare. Odoo calculează suma din comenzile deschise și postează ambele note. Consumul materialelor din aceste comenzi îl înregistrați dumneavoastră, la pasul 3.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Categoriile, conturile și tariful centrelor de lucru sunt configurate ca în [Contabilitatea producției](contabilitate-productie.md).
- Comenzile terminate fizic în lună sunt finalizate și în Odoo.
- Aveți lista producției neterminate, inventariată în secție la sfârșitul lunii. Soldul contului 331 se stabilește pe bază de inventar, iar calculul din Odoo trebuie să corespundă cu el.
- Aveți un jurnal de tip **Diverse** pentru aceste note.

:::{warning}
Faceți calculul înainte de a finaliza în ianuarie comenzile rămase din decembrie. Evaluarea ia numai comenzile deschise în momentul calculului, chiar dacă data ei este 31 decembrie.
:::

În exemplu, la 31 decembrie 2026 este deschisă o comandă de 5 etajere. S-au folosit 10 plăci PAL (500,00 lei) și 5 seturi de feronerie (100,00 lei) și s-a lucrat o oră și jumătate la 60,00 lei pe oră (90,00 lei).

## 1. Verificați comenzile neterminate

- Deschideți **Producție → Operații → Comenzi de producție**. Filtrul **De făcut** arată comenzile nefinalizate.
- Deschideți fiecare comandă începută ①.
- Comparați coloana **Consumat** ② cu ce s-a folosit în secție. Cantitatea preluată apare cu verde.
- În pagina **Comenzi de lucru**, verificați **Durata reală**.

![Comanda de 5 bucăți în desfășurare, cu materialele consumate](images/cpr_22_neterminata.png)

Calculul ia numai materialele preluate pe comandă și timpul înregistrat până la data evaluării. Ce nu este trecut pe comandă lipsește din valoare.

Materialele aflate în secție, dar neprelucrate, nu sunt producție în curs (OMFP 2861/2009, pct. 25). Scoateți valoarea lor din coloana **Componente** a evaluării și din nota de la pasul 3; ele rămân în 301.

## 2. Calculați producția în curs

- Deschideți **Contabilitate → Contabilitate → Închidere → WIP Producție în Curs (OMFP 1802)** și apăsați **Nou(ă)**. WIP înseamnă producție în curs.
- La **Dată evaluare** ①, alegeți ultima zi a lunii. Odoo propune ziua curentă.
- Verificați **Dată stornare** ②. Odoo pune prima zi a lunii următoare.
- Alegeți **Jurnal** ③ și apăsați **Calculează WIP** ④.
- Comparați fiecare rând ⑤ cu lista inventariată.

![Evaluarea la 31 decembrie, cu componente de 600,00 lei și manoperă de 90,00 lei](images/cpr_23_evaluare.png)

Nu apăsați încă **Postează**. Notați totalul coloanei **Componente**, pentru pasul următor.

## 3. Înregistrați consumul materialelor

Materialele din comenzile deschise sunt încă în contul 301, pentru că Odoo le trece pe cheltuială abia la finalizare. Dacă ați posta acum numai nota 331 = 711, aceleași materiale ar fi de două ori în activ, în 301 și în 331, iar profitul ar fi mai mare cu valoarea lor.

- Deschideți **Contabilitate → Contabilitate → Tranzacții → Note contabile** și apăsați **Nou(ă)**.
- La **Dată contabilă** ①, puneți ultima zi a lunii și alegeți jurnalul ②.
- Adăugați liniile 601 în debit și 301 în credit ③, cu valoarea componentelor: 600,00 lei. Dacă aveți și alte feluri de materiale, folosiți perechea lor, de exemplu 602 = 302.
- Atașați la notă bonurile de consum și lista de inventariere.
- Apăsați **Postează**.

![Nota 601 = 301 de 600,00 lei, la 31 decembrie](images/cpr_24_nota_consum.png)

Nota se anulează la începutul lunii următoare, fiindcă Odoo va înregistra singur același consum la finalizarea comenzii.

- Pe nota postată, apăsați **Intrare inversă** (④ în imaginea de mai sus).
- La **Dată Inversare** ①, puneți prima zi a lunii următoare. Apăsați **Inversare** ②.

![Fereastra Inversare, cu data de 1 ianuarie](images/cpr_25_inversare.png)

## 4. Postați producția în curs

- Reveniți la evaluare și apăsați **Postează**, apoi **Ok** în fereastra de confirmare.

Odoo face nota de la sfârșitul lunii ① și stornarea ei ②, ambele postate.

![Evaluarea postată, cu legăturile către cele două note și butonul PV PDF](images/cpr_26_postata.png)

Stornarea este în roșu: aceleași conturi, pe aceleași părți, cu minus ①. Are același efect ca nota 711 = 331.

![Stornarea de la 1 ianuarie, cu 331 și 711 la -690,00 lei](images/cpr_27_storno.png)

- Pentru documentul justificativ, apăsați **PV PDF** (③ în imaginea evaluării). Procesul-verbal are valoarea pe fiecare comandă și loc pentru trei semnături.

:::{important}
Sub titlul procesului-verbal este tipărit „pct. 302–305” din OMFP 1802/2014. Aceste puncte se referă la conturile la bănci și la casierie. Înainte de semnare, corectați trimiterea: temeiul este pct. 288 din OMFP 1802/2014 și pct. 23–25 din OMFP 2861/2009.
:::

## 5. Verificați notele și soldurile

| Data | Operațiune | Debit | Credit | Sumă |
|---|---|---|---|---|
| 31.12.2026 | Consum în comenzile neterminate | 601 | 301 | 600,00 lei |
| 31.12.2026 | Producția în curs | 331 | 711 | 690,00 lei |
| 01.01.2027 | Stornarea consumului | 601 | 301 | -600,00 lei |
| 01.01.2027 | Stornarea producției în curs | 331 | 711 | -690,00 lei |
| 02.01.2027 | Consum la finalizarea comenzii | 601 | 301 | 600,00 lei |
| 02.01.2027 | Obținerea celor 5 bucăți | 345 | 711 | 750,00 lei |

În ianuarie s-a mai lucrat o oră, deci comanda s-a încheiat la 690,00 + 60,00 = 750,00 lei. Contul 711 rămâne în ianuarie cu 60,00 lei, adică exact munca acelei luni.

- Deschideți **Contabilitate → Raportare → Registre → Balanța de verificare** și alegeți luna ①.

![Balanța lunii decembrie, cu soldurile conturilor 301, 331, 345, 601 și 711](images/cpr_28_balanta.png)

| Cont | Sold la 31.12.2026 | Ce verificați |
|---|---|---|
| 301 ② | 310,00 lei | Materialele rămase în depozit: 5 plăci și 3 seturi. |
| 331 ③ | 690,00 lei | Totalul procesului-verbal. |
| 345 ④ | 1.250,00 lei | 8 etajere în stoc: 1.500,00 + 350,00 – 600,00 lei. |
| 601 ⑤ | 2.090,00 lei | 1.200,00 + 290,00 lei la comenzile terminate și 600,00 lei la cea deschisă. |
| 711 ⑥ | 1.940,00 lei, creditor | 345 și 331 la un loc: 1.250,00 + 690,00 lei. |

Ultima egalitate este valabilă când nu aveați stocuri de produse la începutul perioadei. Altfel, 711 arată diferența dintre stocul final și cel inițial.

Rezultatul confirmă înregistrările: venituri de 1.000,00 lei (7015) și 1.940,00 lei (711), minus materiale de 2.090,00 lei și salarii de 450,00 lei, dau 400,00 lei. Atât au adus cele 4 etajere vândute, cu 100,00 lei bucata. Salariile din exemplu sunt egale cu orele × tariful; în practică rămâne o diferență.

După aceste verificări puteți face [închiderea prin contul 121](../contabilitate/inchiderea-veniturilor-si-cheltuielilor-prin-contul-121.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați finalizat deja comanda în ianuarie. | Ea nu mai apare la **Calculează WIP**. Apăsați **Adăugă o linie** în evaluare și completați **Componente** și **Manoperă** cu valorile de la 31 decembrie. Rândul nu arată numărul comenzii, deci păstrați calculul la dosar. |
| Comanda rămâne deschisă mai multe luni. | Repetați evaluarea și nota 601 = 301 la fiecare sfârșit de lună, cu valoarea cumulată, și stornați-le la 1 ale lunii următoare. |
| Ați postat evaluarea cu o valoare greșită. | Apăsați **Anulează**, apoi **Resetează la Ciornă**. Notele vechi rămân cu starea **Anulat**. Corectați și postați din nou. Luna nu trebuie să fie blocată. |
| Valoarea este zero. | Materialele nu sunt preluate pe comandă sau timpul nu este înregistrat. Reluați pasul 1. |
| Valoarea stocului din rapoarte este mai mare decât soldul 301 la 31 decembrie. | Diferența este consumul de la pasul 3 (în exemplu, 600,00 lei). În **Contabilitate → Examinare → Inventar → Evaluarea stocurilor**, nu apăsați **Generează înregistrări** pentru ea: ați pune materialele la loc în 301. |
| Vedeți acțiunea **Postează înregistrare contabilă WIP** în lista comenzilor de producție. | Este altă metodă, cu alte conturi. Nu o folosiți împreună cu evaluarea de aici, fiindcă producția în curs s-ar înregistra de două ori. |
| Vreți **Închidere WIP Automată**, din **Contabilitate → Configurare → Setări**. | Nu o recomandăm la comenzi cu materiale: postează numai 331 = 711, iar nota de la pasul 3 rămâne nefăcută. |

## Articole conexe

- [Contabilitatea producției: manopera și producția în curs](contabilitate-productie.md)
- [Comenzi de producție](comenzi-de-productie.md)
- [Închiderea lunii și a anului](../contabilitate/inchiderea-lunii-si-a-anului.md)
- [Închiderea de lună – checklist de închidere a perioadei](../contabilitate/inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md)
- [Registrul-inventar anual](../contabilitate/registru-inventar.md)
