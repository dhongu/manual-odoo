# Import și export de linii pe achiziții, transferuri, inventar și producție

Pașii de bază ai ferestrei **Import linii** sunt descriși în [Importul liniilor de document din Excel](import-linii.md): fișierul, coloanele, previzualizarea și maparea salvată. Aici găsiți ce diferă pe fiecare document și cum exportați liniile în Excel.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

| Document | Buton | Când apare | Coloane opționale |
|---|---|---|---|
| Cerere de ofertă de achiziție | **Import linii** | înainte de confirmare | preț, reducere, unitate, descriere |
| Recepție, livrare, transfer intern | **Import linii** | până la validare | unitate, lot, descriere |
| Inventariere fizică | **Import cantități numărate** | utilizatorii de stoc | unitate, lot |
| Comandă de producție | **Import componente** | ciornă sau confirmată | unitate |

## 1. Achiziții, după codul furnizorului

Mergeți la **Achiziții → Comenzi → Cereri de ofertă** și deschideți cererea furnizorului. La **Caută produsul după** alegeți **Cod produs furnizor**. Codurile se caută numai la furnizorul de pe comandă, iar coloana **Produs din fișier** ① arată ce s-a citit.

În acest mod nu se mai caută după referința internă: în exemplu, `DEMO-LAMPA` apare ca **Produs negăsit** ②, la fel ca un cod inexistent. Un rând fără preț ia prețul și reducerea din lista de prețuri a furnizorului.

![Previzualizarea pe cererea de ofertă](images/xls_07_achizitie_cod_furnizor.png)

În exemplu rezultă 10 scaune a 300 lei, 4 dulapuri a 700 lei cu reducere 5% și 5 mese a 390 lei. Totalul este 7.610 lei fără TVA și 9.208,10 lei cu TVA. Ca la vânzare, un preț din fișier se pierde dacă modificați apoi cantitatea.

## 2. Recepții, livrări și transferuri

Deschideți transferul din **Inventar → Operații** și apăsați **Import linii** ①. Pentru loturi, coloana din fișier primește destinația **Lot/Număr de serie**.

- Pe recepții, un lot nou este acceptat, dacă tipul de operațiune permite crearea de loturi.
- Pe livrări și transferuri interne, lotul trebuie să existe deja.
- Un număr de serie are cantitatea 1 și apare pe un singur rând.
- Un lot pe un produs fără urmărire este respins.

Pe un transfer deja pregătit, cantitatea importată se adună la linia existentă. În exemplu, recepția avea 3 scaune, iar fișierul aduce încă 5: linia are acum 8 ②. Cele două loturi de vopsea, de 20 și 10, formează o linie de 30 ③, cu loturile în **Detalii**. Validați recepția ca de obicei, după ce numărați marfa.

![Recepția după import](images/xls_08_receptie.png)

## 3. Inventariere fizică

Mergeți la **Inventar → Operații → Inventariere fizică** și apăsați **Import cantități numărate** ①. În primul pas alegeți și **Locație inventariată**.

Importul completează numai coloana **Faptic**. Rândurile aceluiași produs și lot se adună: 30 și 5 scaune dau 35 ②. Un produs urmărit cere un lot care există ③. Cantitatea zero este acceptată. Produsele care lipsesc din fișier nu se modifică.

![Inventarul fizic cu cantitățile numărate](images/xls_09_inventar.png)

Un import nou **înlocuiește** cantitatea numărată, nu o adună. Verificați coloana **Diferență**, apoi apăsați **Aplică** pe rând sau **Aplică tot**. Abia atunci se modifică stocul.

## 4. Componentele unei comenzi de producție

Deschideți comanda din **Producție → Operații → Comenzi de producție** și apăsați **Import componente** ①. În exemplu se adaugă 2 rafturi ② și 1 scaun ③. Pe o comandă confirmată, componentele noi se confirmă imediat. Produsul fabricat nu poate fi importat drept componentă. Nu importați același fișier de două ori: cantitățile se dublează.

![Comanda de producție cu componentele importate](images/xls_10_productie.png)

## 5. Exportul și actualizarea liniilor de vânzare

Pe comanda de vânzare, butonul **Order lines** deschide lista liniilor. Bifați liniile și alegeți **Acțiuni → Exportă**. În fereastra de export, ștergeți coloanele care încep cu **Linii analitice**, dacă nu aveți nevoie de ele.

Pentru a încărca fișierul înapoi, deschideți meniul ⋮ de lângă titlul listei și alegeți **Importă** ①. Încărcați fișierul, apăsați **Test**, apoi **Importă**.

![Lista liniilor, cu opțiunea Importă](images/xls_11_linii_comanda.png)

Acest import nu adaugă linii pe o comandă care are deja linii: le **actualizează** după produs. Un produs care nu este pe comandă este sărit, cu un avertisment. Pe o comandă fără linii, rândurile devin linii noi.

**Nu reimportați un fișier în care același produs apare de două ori.** Toate rândurile lui se scriu peste prima linie, fără avertisment. În exemplu, comanda are 10 scaune a 450 lei, 2 dulapuri și încă 2 scaune a 430 lei. După reimportul fișierului nemodificat, totalul fără TVA scade de la 7.261 lei la 3.621 lei. Lista apare și pe comenzile confirmate, unde o cantitate importată modifică și livrarea.

## 6. Exportul și importul liniilor de achiziție în Excel

Pentru export, deschideți meniul ⋮ al comenzii, apoi **Tipăriți → Export linii achizitie**. Apăsați **Aplica** și descărcați fișierul. Are coloanele `Code` (codul furnizorului), `Internal Code`, `Name`, `Qty`, `Price` și `Unit of Measure`.

Fișierul se poate încărca într-o cerere de ofertă în ciornă, netrimisă. Alegeți **Import linie achizitie** din meniul ⋮:

- încărcați fișierul XLSX ①;
- bifați **Rand antet** ②, altfel apare eroarea „cantitatea «Qty» nu este un număr”;
- apăsați **Aplica** ③.

![Fereastra de import a liniilor de achiziție](images/xls_12_import_achizitie.png)

Liniile se adaugă la cele existente. Dacă reimportați fișierul în aceeași comandă, totalul se dublează.

**Numărați liniile după import.** Un rând fără preț, sau cu prețul scris ca text (de exemplu `390,50` într-o celulă text), este sărit fără mesaj. Reducerea nu se exportă: se ia din nou din lista de prețuri a furnizorului.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Un cod necunoscut oprește importul liniilor de achiziție | Nu se importă nimic. Corectați codul în fișier. Nu bifați **Creare produs lipsa** dacă nu doriți produse noi. |
| Unitatea din fișier diferă de a produsului, la **Import linie achizitie** | Importul se oprește. Exprimați cantitatea în unitatea produsului. |
| Coloana de preț conține valoarea liniei, nu prețul unitar | Bifați **Is amount**: prețul unitar se calculează din valoare și cantitate. |
| „Lotul … nu există, iar această operațiune nu poate crea loturi” | Verificați numele lotului sau faceți mai întâi recepția lui. |
| Un produs urmărit apare cu **Eroare lot/serie** la inventar | Completați coloana de lot cu un lot existent. |

## Articole conexe

- [Importul liniilor de document din Excel](import-linii.md)
- [Importul facturii de furnizor din XML](../achizitii/import-factura.md)
- [Inventariere fizică](../inventar/inventariere-fizica.md)
- [Comenzi de producție](../productie/comenzi-de-productie.md)
