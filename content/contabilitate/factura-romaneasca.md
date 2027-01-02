# Factura și chitanța în format românesc

Factura tipărită din Odoo poate fi adusă la forma obișnuită în România: furnizorul și clientul față în față, cu codul fiscal și numărul din registrul comerțului, prețul fără TVA și valoarea TVA pe fiecare linie, delegatul și mențiunea că factura este valabilă fără semnătură și ștampilă. Din încasarea în numerar tipăriți chitanța, cu suma în litere.

Articolul arată de unde vin datele tipărite și cum obțineți factura, factura în valută, factura de stornare și chitanța. Transmiterea în SPV este descrisă în [E-factura clienți](e-factura-clienti.md): între firme din România, factura este numai cea transmisă prin RO e-Factura, iar originalul este fișierul XML cu sigiliul electronic al Ministerului Finanțelor. Pe acesta îl arhivați. Documentul tipărit este o copie pentru citire. Persoanei fizice îi dați și factura, tipărită sau în PDF, pe lângă transmiterea în sistem.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

În exemplu, Compania Demo SRL vinde firmei Client Demo SRL patru filtre de apă la 100 lei și un montaj la 200 lei. Factura are 600 lei fără TVA, 126 lei TVA (21%) și 726 lei în total.

## Înainte de a începe

- Aveți dreptul de a emite facturi. Pentru setări aveți nevoie de drept de administrator.
- Pentru încasarea în numerar există un jurnal de tip **Numerar**, cu un nume potrivit pentru tipărire: el apare pe chitanță la rubrica **Casieria**.
- Taxele au la eticheta de pe factură textul pe care vreți să îl vadă clientul, de exemplu „TVA 21%”. Eticheta se tipărește așa cum este configurată, chiar dacă este în engleză.

## 1. Completați datele firmei și ale clientului

- Deschideți contactul firmei dumneavoastră în **Contacte**. Completați adresa, **TVA** ① (codul fiscal) și **NRC** ② (numărul din registrul comerțului).
- Capitalul social se completează separat, în **Setări → Utilizatori & Companii → Companii**, în câmpul **Capital Social**. Este obligatoriu pe facturile unui SRL. La o societate pe acțiuni se trec capitalul subscris și cel vărsat.
- Pentru contul bancar, deschideți pe contactul firmei tabul **Facturare**, apoi contul din **Conturi bancare**, și bifați **Tipărit în raport**. Factura arată cel mult trei conturi bifate, numai în moneda facturii.
- Pe contactul clientului completați adresa, **TVA** și **NRC**.

![Contactul firmei, cu codul fiscal și numărul din registrul comerțului](images/frm_01_firma.png)

## 2. Alegeți ce arată factura

Deschideți **Contabilitate → Configurare → Setări**, secțiunea de facturare. Opțiunile sunt separate pentru fiecare companie. După modificare apăsați **Salvează**.

- **Afișează delegatul pe factură** ① tipărește rândurile **Întocmit**, **Delegat** și **Mijloc de transport**. Opțiunea este activă de la început. Legea nu cere delegatul și mijlocul de transport pe factură, deci o puteți debifa.
- **Arată nr. crt.** ② numerotează liniile.
- Celelalte opțiuni adaugă e-mailul sau telefonul în adrese, totalul cu TVA pe linie ori prețul fără reducere, sau ascund comunicarea de plată și livrările.

![Opțiunile de tipărire a facturii din setări](images/frm_02_setari.png)

## 3. Completați delegatul și confirmați factura

- Deschideți **Contabilitate → Clienți → Facturi** și creați factura.
- Alegeți mai întâi **Delegat** ①, apoi scrieți **Mijloc transport** ②. La alegerea delegatului, Odoo rescrie mijlocul de transport.
- Dacă ați livrat înainte de data facturii, completați **Data livrării** în tabul **Alte informații**: data este obligatorie pe factură. La fel, data încasării este obligatorie pe o factură de avans, dacă diferă de data facturii.
- Apăsați **Confirmă**. Cât timp factura este ciornă, documentul tipărit are titlul **Proformă** și nu are mențiunea despre semnătură și ștampilă.

![Factura confirmată, cu delegatul și mijlocul de transport](images/frm_03_factura.png)

## 4. Tipăriți factura

- Apăsați pictograma ⋮ de lângă numărul facturii ① și alegeți **Tipăriți → Facturi în limba companiei** ②.

Acest document folosește limba setată pe contactul firmei dumneavoastră, chiar dacă clientul are altă limbă. **Factură PDF** și **PDF fără plată** folosesc limba clientului. În plus, **Factură PDF** adaugă sub factura încasată în numerar un chenar cu chitanța.

![Meniul de tipărire al facturii](images/frm_04_meniu.png)

Verificați pe document datele celor două firme, liniile, cota și totalurile: în exemplu 600 lei, 126 lei și 726 lei, ca pe ecran. Antetul coloanei de preț apare parțial în engleză, **(without taxes)**, și înseamnă „fără TVA”.

![Factura tipărită în limba companiei](images/frm_05_factura_tiparita.png)

## 5. Factura în valută

Alegeți moneda în câmpul **Moneda** înainte de confirmare. Odoo ia ultimul curs cu dată anterioară documentului (vedeți [Monede și cursuri](monede-si-cursuri.md)). Pentru TVA, cursul corect este ultimul comunicat de BNR, adică cel din ziua bancară anterioară, valabil la data exigibilității: ziua livrării, dacă ați livrat înainte de factură, sau ziua încasării, la avans. Contractul poate prevedea cursul unei bănci. Verificați cursul înainte de a confirma.

În exemplu, o factură de 100 EUR plus 21 EUR TVA, la un curs de 5 lei, primește sub totaluri un tabel **Taxe RON** cu 500 lei, 105 lei TVA și 605 lei în total. Cursul în sine nu se tipărește; legea cere TVA în lei, iar tabelul o arată. Verificați și contul de la **Comunicație plată**, din josul facturii, care poate fi cel în lei.

![Factura în euro, cu sumele și în lei](images/frm_06_factura_valuta.png)

## 6. Încasați în numerar și tipăriți chitanța

:::{warning}
La vânzarea cu amănuntul încasată în numerar sau cu cardul emiteți bon fiscal, chiar dacă plătește o firmă. Nu dați chitanță în locul bonului. Folosiți chitanța când nu aveți obligația de bon; dacă nu sunteți sigur, întrebați contabilul.
:::

Chitanța o emite cel care primește banii, în momentul încasării. Se tipărește din încasare. Înainte de a primi numerarul, verificați [plafoanele de numerar](../casierie/02-plafoane-de-numerar.md).

- Pe factura confirmată apăsați **Plătește**.
- La **Jurnal** ① alegeți casa, verificați **Valoare** ② și **Data plății** ③, apoi apăsați **Crează plata** ④.

![Încasarea facturii prin casă](images/frm_07_plata.png)

- Deschideți încasarea (butonul **Plăți** de pe factură).
- Apăsați pictograma ⋮ ① și alegeți **Tipăriți → Chitanță** ②. Opțiunea **Încasare** din același meniu este documentul standard Odoo, nu chitanța românească.

![Meniul de tipărire al încasării](images/frm_08_meniu_chitanta.png)

Chitanța poartă codul 14-4-1 și numărul încasării. Firma dumneavoastră apare ca **Beneficiar**, clientul ca **Plătitor**. Verificați casieria, suma (726,00 lei) și suma în cuvinte („șapte sute douăzeci și șase de lei”). Documentul nu are rubrici de semnătură preimprimate: casierul semnează pe exemplarul tipărit.

![Chitanța pentru încasarea în numerar](images/frm_09_chitanta.png)

Nota contabilă vine din încasare, nu din tipărire: 5311 = 4111. Zilnic, mișcarea apare în [registrul de casă](../casierie/01-registrul-de-casa.md).

## 7. Stornați factura

O factură confirmată se corectează printr-o notă de credit. În exemplu, clientul returnează un filtru.

- Pe factură apăsați **Notă credit**.
- Completați **Motiv afișat pe nota de credit** ① și **Dată Inversare** ②, adică data emiterii notei de credit, nu data facturii inițiale. Apoi apăsați **Inversare** ③.
- În ciorna creată ștergeți linia de montaj, puneți cantitatea 1 la filtru și apăsați **Confirmă**.

![Fereastra pentru nota de credit](images/frm_10_nota_credit.png)

Documentul tipărit arată **Factura corectată**, cu numărul și data facturii inițiale, și sume cu minus: -100 lei, -21 lei TVA, -121 lei. TVA se reduce în luna returului. Înregistrați și reintrarea filtrului în stoc. Nota de credit nu tipărește rândurile **Întocmit** și **Delegat**. Transmiterea ei în SPV este descrisă în [corectarea e-Facturii](e-factura-clienti-corectare-si-trimitere-automata.md).

![Nota de credit tipărită](images/frm_11_storno_tiparit.png)

Dacă restituiți banii din casă, apăsați **Plătește** pe nota de credit și alegeți casa. Aceeași opțiune **Chitanță** tipărește atunci o **Dispoziție de plată**, cod 14-4-4, cu un rând pentru actul de identitate. Puteți restitui în numerar cel mult 5.000 lei către o firmă și 10.000 lei către o persoană fizică. Dacă vânzarea a avut bon fiscal, urmați procedura de retur pentru bonuri. Nu mai întocmiți pentru aceeași sumă încă o [dispoziție de casă](../casierie/04-dispozitia-de-casa.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Chitanță sau plată în valută | Tipărirea se oprește cu eroare. La fel **Factură PDF** pentru o factură în valută încasată în numerar: tipăriți factura cu **Facturi în limba companiei**. |
| Contul bancar nu apare în antetul facturii în valută | Adăugați un cont în moneda facturii și bifați **Tipărit în raport**. |
| Text propriu pentru un client | Completați **Informații suplimentare în factură**, în tabul **Facturare** al contactului. |
| TVA la încasare | Verificați că mențiunea apare pe factură, ca în [TVA la încasare](tva-incasare.md). |
| Factură de avans | Vedeți [facturile de avans](facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md). |
| Aviz de însoțire a mărfii | Avizul se tipărește din livrare, nu din factură: [NIR, aviz și alte documente](../inventar/documente-gestiune.md). |
| Bază Odoo Online | Există o variantă fără cod a aceleiași funcții. Opțiunile de la pasul 2 sunt atunci pe fișa companiei, în tabul **Factură România**. |

## Articole conexe

- [E-factura clienți](e-factura-clienti.md)
- [Registrul de casă](../casierie/01-registrul-de-casa.md)
- [Facturi de avans cu TVA](facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md)
- [TVA la încasare](tva-incasare.md)
