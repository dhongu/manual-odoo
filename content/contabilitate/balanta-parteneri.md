# Balanța analitică pe parteneri

Balanța de verificare arată fiecare cont de terți cu un singur total. **Balanța analitică pe parteneri** desface același cont pe clienți și furnizori, cu solduri inițiale, rulaje și solduri finale. O folosiți la închiderea lunii și a anului, la pregătirea confirmărilor de sold și când banca cere situația creanțelor și a datoriilor.

Raportul nu face note contabile. El conține numai conturile de terți, fără bancă, venituri sau cheltuieli, deci totalul debit nu este egal cu totalul credit. Ecranele apar numai dacă funcția este instalată în baza dumneavoastră.

## Înainte de a începe

- Documentele perioadei sunt confirmate, iar plățile sunt reconciliate.
- Notele manuale pe conturile de terți au partenerul completat.
- Firma are România ca țară și aveți drepturi de contabil.

## 1. Alegeți raportul și perioada

- Deschideți **Contabilitate → Raportare → Registre → Balanța de verificare**.
- Apăsați **Raport:** și alegeți **Balanță analitică pe parteneri (5 coloane) (RO)** ①.
- Alegeți perioada cu butonul de dată. În exemplu, decembrie 2026.

![Lista de variante a balanței, cu balanța pe parteneri cu 5 coloane încadrată](images/blp_01_alegere.png)

Varianta cu 5 coloane arată soldul inițial al anului, sumele precedente, rulajul perioadei, suma totală și soldul final. Varianta cu 4 coloane cuprinde sumele precedente în soldul inițial al perioadei.

## 2. Verificați conturile incluse

Butonul **Cont** ② arată ce intră în raport. Implicit sunt bifate **Creanță**, **Datorie**, **Avansuri (409, 419)** și **Alte conturi de terți (405, 408, 413, 418, 451-456)** ①.

![Filtrul Cont, cu avansurile și alte conturi de terți bifate](images/blp_02_conturi.png)

Variantele **necomerciale** rămân nebifate. Astfel, salariile de pe 421 nu apar pe fiecare angajat într-un document trimis în afara firmei. Dacă banca cere numai clienți și furnizori, debifați **Alte conturi de terți**.

## 3. Citiți balanța

![Balanța pe parteneri pe decembrie 2026, cu rândul contului 401 și rândul Fără partener](images/blp_03_balanta.png)

Sub fiecare cont apar partenerii, cu codul fiscal. Rândul contului 401 ① arată la sold final 295 lei debit și 7.228 lei credit:

- Carburanți Demo a primit 900 lei pentru o factură de 605 lei, deci are 295 lei pe debit;
- ceilalți furnizori au de primit 7.228 lei, pe credit.

Soldurile debitoare și creditoare nu se compensează între parteneri. Un furnizor cu sold debitor este de regulă un avans sau o plată în plus, pe care trebuie să o lămuriți.

Rândul **Fără partener** ② adună notele fără partener. În exemplu, 250 lei pe 462 sunt o sumă încasată și neidentificată. Apăsați pe suma de pe rând, deschideți nota și completați partenerul înainte de a trimite balanța.

Pentru PDF, apăsați **Tipăriți** ③. Pentru Excel, apăsați pictograma roții de lângă titlu și alegeți **XLSX**.

## 4. Filtrați un partener

Apăsați **Parteneri** ① și alegeți furnizorul. Rămân numai rândurile lui, pe toate conturile.

![Balanța filtrată pe Distribuție Demo SRL: datorie pe 401 și avans pe 409](images/blp_04_partener.png)

Distribuție Demo are o datorie de 2.630 lei pe 401 ② și un avans de 500 lei pe 409 ③. Cele două rămân distincte. Scoateți filtrul înainte de a exporta balanța completă.

## 5. Comparați cu balanța de verificare

Alegeți la **Raport:** varianta **Balanța de verificare (5 coloane) (RO)**, pe aceeași perioadă. Comparați conturile 401 ①, 409 ②, 411 ③ și 462 ④.

![Balanța de verificare pe decembrie 2026, cu conturile de terți încadrate](images/blp_05_verificare.png)

| Ce comparați | Rezultatul în exemplu |
|---|---|
| Sume precedente și rulaj | Identice. La 401: 1.000 și 2.420, apoi 900 și 6.413. |
| Sold final net | La 401, 7.228 credit minus 295 debit dă 6.933 credit, ca în balanța de verificare. |
| Total credit al raportului | Nu se compară: balanța pe parteneri are numai terți. |

Soldurile de pe rândul contului pot arăta diferit, deoarece balanța de verificare le prezintă net. Dacă rulajele sau soldul net diferă, verificați filtrul **Cont** și perioada.

## 6. Legați balanța de fișa partenerului și de confirmări

**Contabilitate → Raportare → Rapoarte partener → Registru Partener** arată un sold net pe partener. Bifați **Avansuri (409, 419)** la butonul **Cont** ①, deoarece aici intrarea este nebifată implicit.

![Registrul Partener cu avansurile bifate](images/blp_06_registru.png)

La Distribuție Demo ② soldul este -2.130 lei: avansul de 500 minus datoria de 2.630. La Carburanți Demo ③ este 295 lei. Săgeata din stânga partenerului arată liniile, cu contul fiecăreia. În bilanț, datoria și avansul rămân separate.

Pentru inventarierea anuală, folosiți balanța ca listă de parteneri cu sold, apoi trimiteți [extrasele de cont](confirmarea-soldurilor-cu-partenerii-extras-de-cont.md). În extras, avansurile apar pe un rând separat și nu intră în sold.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Lipsesc avansurile. | Bifați **Avansuri (409, 419)** la **Cont**. |
| Țineți sumele neclarificate pe 473. | Contul nu apare în raport. Verificați-l în [fișa de cont](fisa-de-cont.md). |
| Apar conturile de salarii. | Debifați variantele necomerciale. Dacă un cont de personal tot apare, marcați-l **Necomercial** în planul de conturi. |
| Un cont cu parteneri arată numai zerouri. | Avansul sau stornarea s-a închis complet în perioadă. |
| Un client are sold creditor pe 411. | Alocați încasarea pe factură. Dacă este un avans, emiteți factura de avans până la 15 a lunii următoare încasării; TVA este exigibilă la încasare. |
| Banca cere un cont care lipsește, de exemplu un împrumut. | Anexați balanța de verificare analitică pentru acel cont. |

## Articole conexe

- [Confirmarea soldurilor cu partenerii](confirmarea-soldurilor-cu-partenerii-extras-de-cont.md)
- [Fișa partenerului în valută](fisa-partenerului-in-valuta.md)
- [Rapoarte standard Odoo](rapoarte-standard-odoo.md)
- [Închiderea lunii și a anului](inchiderea-lunii-si-a-anului.md)
