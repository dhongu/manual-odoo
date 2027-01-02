# Foaia de parcurs a vehiculului

Foaia de parcurs adună, pentru un vehicul și o perioadă, cursele făcute, alimentările și kilometrii de la bord. Din ele Odoo calculează consumul normat, adică litrii pe care vehiculul ar fi trebuit să îi consume pentru distanța parcursă. Comparând acest număr cu alimentările, vedeți dacă consumul real se abate de la normă.

Puteți ține o foaie pe zi sau o foaie pe lună. Perioada o stabiliți dumneavoastră, prin data de început și de sfârșit. În exemplu, vehiculul B 101 DEM are o foaie pentru decembrie 2026, cu patru curse și o alimentare. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

Foaia are și un rol fiscal. Pentru un vehicul de cel mult 3.500 kg și cel mult 9 scaune, folosit exclusiv în activitatea economică, foaia de parcurs este obligatorie ca să deduceți integral TVA și cheltuielile. Ea cuprinde cel puțin categoria vehiculului, scopul și locul deplasării, kilometrii parcurși și norma proprie de consum. Dacă deduceți 50% din TVA, foaia nu este cerută pentru TVA (HG 1/2016, titlul VII, pct. 68, și titlul II, pct. 16).

## Înainte de a începe

- Vehiculul există în **Flotă**. Vedeți [Crearea unui nou vehicul](crearea-unui-nou-vehicul.md).
- Foile de parcurs, traseele parcurse și datele de bază pot fi completate doar de un utilizator **administrator** al aplicației **Flotă**.
- Vehiculul are cel puțin o citire de kilometraj de la începutul perioadei sau dinainte. În exemplu, ea vine de la un plin din 30 noiembrie, la 45.000 km.

## 1. Completați norma de consum

Deschideți vehiculul, fila **Consum**. Completați **Consum mediu** ①, în litri la 100 km, și **Capacitate rezervor** ②. Foaia de parcurs folosește **Consum mediu** ca normă. Odoo propune 8 l/100 km; corectați valoarea, altfel consumul normat este greșit. Câmpurile **Consum mediu urban** și **Consum mediu extraurban** sunt informative și nu intră în calculul foii.

![Fila Consum a vehiculului B 101 DEM: consum mediu 9 și capacitate rezervor 70](images/fpc_01_consum_vehicul.png)

Completați pe aceeași fișă și **Categorie vehicul**: este obligatorie pe foaia de parcurs și apare pe documentul tipărit. **Serie motor** este opțională.

## 2. Definiți locațiile și traseele

- Deschideți **Flotă → Flotă → Date de bază → Locații** și creați locurile între care circulă vehiculele.
- Deschideți **Flotă → Flotă → Date de bază → Trasee**. Completați **De la**, **Către**, **Distanță** și **Durată**.
- Apăsați butonul de creare de lângă **Traseu invers**, ca să obțineți și drumul de întoarcere.
- În **Date de bază → Scop** definiți motivele deplasărilor, de exemplu „Livrare marfă”.

## 3. Înregistrați cursele

Fiecare cursă este un rând de traseu parcurs. Deschideți **Flotă → Flotă → Traseu parcurs**, apăsați **Nou(ă)** și completați **Vehicul** ①, **Dată început** ② și **Traseu** ③. Alegeți traseul din lista derulantă, fără să scrieți în câmp: căutarea după text afișează în prezent o eroare. Odoo completează **Dată sfârșit** din durată și **Distanță** ④ din traseu, apoi calculează **Consum normat**.

![Formularul unei curse: vehicul, dată de început, traseu și distanță](images/fpc_02_traseu.png)

## 4. Creați foaia de parcurs

Deschideți **Flotă → Flotă → Foi de parcurs** și apăsați **Nou(ă)**. Aveți și butonul **Foi de parcurs** pe fișa vehiculului.

1. Alegeți **Vehicul** ①. Odoo completează șoferul, categoria și consumul mediu.
2. Completați **Dată început** ② și **Dată sfârșit**. Pentru o foaie zilnică, ambele sunt în aceeași zi.
3. Verificați **Km bord plecare** ③. El vine din ultima citire de kilometraj de la începutul perioadei sau dinainte.
4. Scrieți **Km bord sosire** cu valoarea citită la bord. Dacă nu există o citire de la sfârșitul perioadei sau de după ea, Odoo afișează plecarea plus distanța curselor. Această cifră nu arată curse uitate.
5. Salvați.

**Distanță totală** ④ și **Consum normat** ⑤ se completează după ce aduceți cursele, la pasul 5. Câmpul **Dată** de sus este data creării foii și nu se modifică.

![Foaia MS/00010 completată: vehicul, dată de început, kilometri la plecare, distanță totală și consum normat](images/fpc_03_foaie.png)

## 5. Aduceți cursele și alimentările

În fila **Traseu parcurs**, apăsați **Preluare trasee parcurse** ①. Odoo aduce cursele vehiculului din perioada foii care nu sunt deja pe altă foaie. Verificați coloana **Distanță** ②, apoi alegeți **Scop** ③ la fiecare cursă, inclusiv la întoarcere. Odoo nu îl cere, dar foaia trebuie să îl conțină.

![Fila Traseu parcurs cu patru curse și butonul Preluare trasee parcurse](images/fpc_04_trasee.png)

Pe o foaie deja salvată, care are curse, nu adăugați rânduri din **Adăugă o linie**: Odoo afișează în prezent o eroare. Înregistrați cursa ca la pasul 3 și reluați preluarea.

În fila **Alimentări combustibil**, apăsați **Preluare alimentări** ①. Alimentarea din perioadă ② apare cu litrii, prețul și costul. Cum ajung alimentările în Flotă aflați în [Alimentări și carduri de combustibil](alimentari-combustibil.md).

![Fila Alimentări combustibil cu plinul din 16 decembrie](images/fpc_05_alimentari.png)

## 6. Verificați consumul

Antetul foii arată, în exemplu:

| Indicator | Calcul | Valoare |
|---|---|---|
| Distanță totală | 60 + 60 + 115 + 115 | 350 km |
| Consum normat | 350 × 9 / 100 | 31,5 l |
| Total litri | plinul din 16 decembrie | 34 l |
| Km bord | 45.350 − 45.000 | 350 km |
| Nivel rezervor la sosire | 50 + 34 − 31,5 | 52,5 l |

Diferența dintre kilometrii de la bord și **Distanță totală** trebuie să fie zero. Dacă nu este, lipsește o cursă sau un kilometraj este greșit.

Consumul real se citește între două plinuri: 34 l la 350 km înseamnă 9,71 l/100 km, adică 2,5 l (aproximativ 7,9%) peste normă. Odoo afișează această cifră în coloana **Consum** din lista alimentărilor, dacă folosiți controlul carburantului.

**Nivel rezervor** este calculat, nu măsurat: alimentările minus consumul normat al curselor. O alimentare sau o cursă lipsă îl deformează.

## 7. Confirmați și închideți foaia

Apăsați **Confirmare**. Foaia trece în **În desfășurare** ②. Apoi apăsați **Efectuat** ①. Odoo închide foaia și marchează alimentările ei ca terminate. O foaie cu distanța zero nu se poate închide.

![Foaia în starea În desfășurare, cu butonul Efectuat](images/fpc_06_confirmare.png)

## 8. Tipăriți foaia

Documentul tipărit conține antetul, tabelul **Trasee parcurse** și tabelul **Alimentări combustibil**, fiecare cu totaluri. **Consum mediu** este norma de consum, în litri la 100 km. Documentul nu conține rubrici de semnătură și nu afișează consumul real. Păstrați PDF-ul foii închise: o retipărire arată norma actuală a vehiculului.

![Foaia de parcurs tipărită, cu traseele, consumul normat și alimentarea](images/fpc_07_tiparit.png)

Dacă meniul ⋮ al foii nu are comanda **Foaie de parcurs**, un administrator o adaugă o singură dată: activează modul dezvoltator, deschide **Setări → Tehnic → Raportare → Rapoarte**, alege raportul **Foaie de parcurs** și apasă **Adăugare în meniul „Tipărire”**.

## Costul pe kilometru

**Flotă → Raportare → Raport distanțe** arată, pe perioada aleasă, costul, distanța și prețul pe kilometru al fiecărui vehicul. În exemplu, pentru decembrie: 204,00 lei la 350 km, adică 0,58 lei pe kilometru. Costul cuprinde toate costurile vehiculului din **Flotă**, nu doar carburantul.

## Legătura cu ordinul de deplasare (opțional)

Dacă firma folosește ordine de deplasare, alegeți **Vehicul** pe ordin. Pe un ordin aprobat apare butonul **Creează foaia de parcurs**, iar foaia preia vehiculul, șoferul și perioada deplasării.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți sau nu puteți deschide foile. | Aveți nevoie de rolul de administrator al aplicației **Flotă**. |
| Ați schimbat **Consum mediu** după închiderea unor foi. | Consumul normat al curselor deja calculate rămâne. Antetul și tipărirea arată noul consum mediu. |
| Schimbați **Dată început** pe o foaie. | Cursele neefectuate se mută cu aceeași diferență. Verificați datele lor. |
| Aveți nevoie de foaia pentru ziua următoare. | Folosiți **Duplicare** din meniul ⋮: datele avansează cu o zi, fără alimentări. |
| Livrați cu flota proprie. | Planificarea curselor de livrare este descrisă în [Livrări cu flota proprie](../livrari-flota-proprie.md). |

## Articole conexe

- [Alimentări și carduri de combustibil](alimentari-combustibil.md)
- [Crearea unui nou vehicul](crearea-unui-nou-vehicul.md)
- [Creare formular de service](creare-formular-de-service.md)
