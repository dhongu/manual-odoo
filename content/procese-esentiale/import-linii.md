# Importul liniilor de document din Excel

Clienții trimit comenzi în Excel, furnizorii trimit oferte cu codurile lor, iar depozitul numără pe foi de calcul. Butonul **Import linii** încarcă un astfel de fișier direct în document, fără să introduceți liniile una câte una.

Importul are trei pași: alegeți fișierul, spuneți ce conține fiecare coloană și verificați previzualizarea. Până nu apăsați **Importă**, documentul nu se modifică. Liniile importate se **adaugă** la cele existente: nu le înlocuiesc și nu se adună cu ele pe comanda de vânzare.

Articolul arată pașii comuni pe o ofertă de vânzare. Pentru achiziții, transferuri, inventar, producție și exportul în Excel, vedeți [Import și export de linii pe celelalte documente](import-linii-documente.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Fișierul poate fi XLSX, XLS, ODS, CSV sau TXT. Dintr-un registru de calcul se citește numai prima foaie.
- Preferați XLSX. Într-un CSV, titlurile cu diacritice pot fi citite greșit, iar coloana respectivă rămâne fără destinație.
- Fiecare rând are un cod de produs și o cantitate. Restul coloanelor sunt opționale: preț, reducere, unitate de măsură, descriere.
- Comanda de vânzare este în starea **Ofertă** sau **Ofertă trimisă**. După confirmare, butonul dispare.
- Pentru coloana de unitate de măsură, activați **Unități de măsură și ambalaje** în setările aplicației Vânzări.

În exemplu, Client Demo SRL trimite un fișier cu coloanele **Cod**, **Denumire**, **Cantitate**, **Preț unitar** și **U.M.** Oferta are deja o linie: 2 rafturi a 320 lei.

| Cod | Cantitate | Preț unitar | U.M. |
|---|---|---|---|
| DEMO-SCAUN | 10 | | |
| DEMO-DULAP | 2 | 950,50 | |
| DEMO-MASA | 4 | 580 | |
| DEMO-SCAUN | 2 | 430 | |
| DEMO-LAMPA | 1 | | Pachet de 6 |
| DEMO-XX99 | 1 | 100 | |
| DEMO-FOTOLIU | doi | | |
| DEMO-BIROU | 3 | 800 | kg |

## 1. Deschideți oferta

Mergeți la **Vânzări → Comenzi → Oferte**, deschideți oferta clientului și apăsați **Import linii** ①.

![Oferta cu o linie și butonul Import linii](images/xls_01_buton_import.png)

## 2. Alegeți fișierul

- Încărcați fișierul în câmpul **Fișier** ①.
- La **Caută produsul după** ② alegeți **Referință internă**, **Cod de bare** sau **Nume produs**. Referința trebuie scrisă exact, cu aceleași litere mari și mici.
- Lăsați bifat **Rând de antet** dacă primul rând conține titlurile. Câmpul **Separator** se completează doar dacă separatorul unui CSV nu este recunoscut.
- Apăsați **Următorul** ③.

![Fereastra de import, la alegerea fișierului](images/xls_02_fisier.png)

## 3. Spuneți ce conține fiecare coloană

Titlurile uzuale (Cod, Cantitate, Preț unitar, U.M.) primesc singure o destinație în **Importă ca**. **Produs** și **Cantitate** sunt obligatorii, fiecare pe o singură coloană.

Atenție la coloana **Denumire**: primește destinația **Descriere**, iar textul din fișier înlocuiește descrierea produsului pe linie. Dacă nu doriți asta, faceți clic în **Importă ca**, ștergeți textul selectat cu tasta Delete și faceți clic în altă parte ①.

Pentru fișierele viitoare, completați **Nume mapare**, bifați **Doar pentru acest partener** și apăsați **Salvează maparea** ②. Apoi apăsați **Previzualizare** ③.

![Maparea coloanelor, cu destinația coloanei Denumire ștearsă](images/xls_03_coloane.png)

## 4. Verificați previzualizarea

Rândurile cu probleme apar primele, cu roșu. Coloana **Stare** ① spune ce este greșit, iar **Mesaj** arată valoarea respinsă.

| Stare | Ce înseamnă |
|---|---|
| Produs negăsit | codul nu există sau produsul nu se vinde |
| Mai multe produse | codul sau numele se potrivește cu mai multe produse |
| Cantitate invalidă | text, zero, număr negativ sau celulă goală |
| Număr invalid | prețul sau reducerea nu se pot citi |
| Unitate de măsură invalidă | unitatea nu există sau nu se potrivește cu a produsului |

Puteți corecta fișierul și să îl încărcați din nou. Sau bifați **Omite rândurile cu erori** ② și apăsați **Importă** ③. Rândurile omise nu mai ajung în document, așa că notați-le înainte. Rândurile fără cod (de exemplu un rând de total) sunt ignorate fără mesaj.

![Previzualizarea cu trei rânduri cu erori](images/xls_04_previzualizare.png)

## 5. Verificați oferta

Cele cinci rânduri corecte s-au adăugat sub linia existentă. Același produs de pe două rânduri dă două linii: 10 scaune la 450 lei și 2 scaune la 430 lei. Rândul fără preț ia prețul din lista de prețuri. Un pachet de 6 lămpi primește prețul a șase bucăți, 1.200 lei ①.

Totalul ② este 11.421 lei fără TVA, 2.398,41 lei TVA și 13.819,41 lei cu TVA.

![Oferta după import, cu totalul](images/xls_05_comanda.png)

**Prețul din fișier se pierde dacă modificați apoi cantitatea.** De exemplu, masa importată la 580 lei revine la 600 lei, prețul din lista de prețuri, când cantitatea trece de la 4 la 5. Corectați cantitățile în fișier, înainte de import, sau rescrieți prețul după modificare. Verificați prețurile înainte de a trimite oferta.

## 6. Refolosiți maparea

La următorul fișier al aceluiași client, câmpul **Mapare salvată** este completat singur. O mapare fără partener se aplică tuturor ofertelor. Cu o mapare aleasă, coloanele cu alte titluri nu mai sunt recunoscute automat.

Mapările se văd și se modifică în **Vânzări → Configurare → Mapări import linii**. În exemplu, maparea este legată de partener ① și reține cele patru coloane folosite ②.

![Maparea salvată pentru Client Demo SRL](images/xls_06_mapare.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La **Următorul** apare „Nu aveți permisiunea de a șterge înregistrările 'Import baza'” | Importul nu poate continua. Cereți administratorului actualizarea funcției de import. |
| O cantitate sau un preț de forma `1,234` apare ca invalid | Scrieți `1234` pentru un număr întreg sau `1.234` pentru zecimal. |
| Un CSV are mii scrise cu punct (`1.234`) | Numărul este citit ca 1,234, fără avertisment. Scrieți miile fără punct. |
| Reducerea este formatată în Excel ca procent (10%) | Se importă 0,1%. Scrieți numărul 10, în format general. |
| Prețul sau reducerea din fișier sunt negative ori peste 100% | Se importă așa. Verificați liniile după import. |
| Coloana **Preț unitar** rămâne fără destinație | Titlul nu a fost recunoscut. Alegeți manual **Preț unitar** în **Importă ca**. |
| Mesajul spune că documentul nu folosește o destinație | Ștergeți destinația **Lot/Număr de serie**, care nu există pe comenzi. |
| Ați importat de două ori același fișier | Liniile sunt dublate. Ștergeți-le pe cele în plus. |

## Articole conexe

- [Import și export de linii pe celelalte documente](import-linii-documente.md)
- [Comandă de vânzare cu livrare integrală](../vanzari/comanda-de-vanzare-livrare-integrala.md)
- [Formular de ofertă](../vanzari/formular-de-oferta.md)
