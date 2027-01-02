# Bon de consum

Bonul de consum înregistrează scoaterea materialelor din stoc pentru activitatea firmei. Nu este o vânzare, ci un consum intern.

Bonul arată ce ați consumat, în ce cantitate, din ce gestiune, la ce dată și în ce scop. După caz, notează și persoanele responsabile.

Fluxul folosește aplicația **Inventar**. Nota contabilă, câmpul **Destinație consum** și raportul de consumuri apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Produsul este de tip **Bunuri**, are opțiunea **Urmărește stocul** și are cantitate în stoc.
- Firma folosește contabilitatea de stoc românească.
- Categoria produsului are **Evaluarea stocurilor** **Perpetuă (la facturare)**, **Cont stoc** și **Cont de cheltuieli**, de exemplu 301 și 601.
- Contabilul a verificat și câmpul **Variație stoc** de pe categorie. Pentru contul 301, Odoo propune 603; contul potrivit este de regulă 601. Bonul folosește **Cont de cheltuieli**, dar închiderea de stoc folosește **Variație stoc**.
- Există tipul de operație **Consum**, cu o locație sursă și o locație destinație de consum.
- Echipa de implementare configurează tipul de operație și locațiile.
- În **Inventar → Configurare → Setări** este selectată opțiunea **Locații de stocare**.
- Destinațiile de consum sunt completate în **Inventar → Configurare → Gestiunea depozitului → Destinații consum**.

## 1. Deschideți aplicația Inventar

- Deschideți aplicația **Inventar**.

## 2. Deschideți transferurile interne

- Deschideți **Operații → Transferuri → Intern**.

## 3. Creați transferul

- Apăsați **Nou(ă)**.

![Lista transferurilor interne cu butonul Nou(ă)](images/bcs_01_transferuri_interne.png)

## 4. Selectați tipul de operație

- În **Tip operație**, selectați **Consum**.
- Verificați **Locația sursă**: este gestiunea din care ies materialele.
- Verificați **Locația destinație**: este locația de consum.
- Completați **Destinație consum**, de exemplu **Consum propriu**. Câmpul este obligatoriu.

![Transfer nou cu tipul de operație Consum, locațiile și destinația consumului](images/bcs_02_tip_operatie.png)

## 5. Adăugați produsele și cantitățile

- Apăsați **Adaugă un produs** și selectați materialul.
- În coloana **Necesar**, introduceți cantitatea, de exemplu 5.

![Linia bonului de consum cu produsul, cantitatea și butonul Marchează de efectuat](images/bcs_03_produs_cantitate.png)

## 6. Marcați transferul

- Apăsați **Marchează de efectuat**.

Odoo verifică stocul din locația sursă. Dacă există marfă, starea devine **Pregătit** și apare coloana **Cantitate**.

## 7. Validați bonul de consum

- Verificați **Cantitate**.
- Apăsați **Validează**.

![Bon de consum în starea Pregătit, cu cantitatea și butonul Validează](images/bcs_04_valideaza.png)

Starea devine **Efectuat**, iar stocul scade.

![Bon de consum efectuat, cu butonul Elemente jurnal](images/bcs_05_efectuat.png)

## 8. Verificați nota contabilă

- Pe bonul efectuat, apăsați **Elemente jurnal**.

O găsiți și în aplicația de contabilitate, la **Contabilitate → Note contabile**. Căutați după referința bonului.

![Nota contabilă a bonului de consum cu debit 601000 și credit 301000](images/bcs_06_nota.png)

În exemplu, produsul face parte din categoria cu contul 301 Materii prime. Pentru 5 bucăți la 40 lei, nota are:

| Debit | Credit | Suma |
|---|---|---|
| 601000 Cheltuieli cu materiile prime | 301000 Materii prime | 200 lei |

Conturile depind de categoria produsului; stabiliți-le cu contabilul. De exemplu, materialele consumabile folosesc de regulă conturile 302 și 602.

## Raportul de consumuri

Folosiți raportul la închiderea lunii. Aveți nevoie de dreptul de administrator în **Inventar**.

- Deschideți **Inventar → Raportare → Raport consumuri**.
- Verificați perioada și **Tipuri de operațiune**.
- Apăsați **Vizualizare** pentru ecran sau **Exportă în XLSX** pentru fișier.

![Fereastra Raport consumuri cu butoanele Vizualizare și Exportă în XLSX](images/bcs_07_raport.png)

Raportul adună bonurile validate pe depozit, destinație și produs. Valoarea provine din nota contabilă a bonului.

![Raportul de consumuri cu cantitate și valoare pe destinații](images/bcs_08_pivot.png)

## Returul materialelor nefolosite

- Pe bonul efectuat, apăsați **Retur**.
- În coloana **Cantitate**, introduceți cantitatea returnată.
- Apăsați **Retur**, apoi **Validează** pe transferul creat.

![Fereastra Retur, cu cantitatea returnată](images/bcs_09_retur.png)

Materialele revin în stoc la costul cu care au ieșit. Odoo stornează consumul în roșu: 601000 și 301000 cu minus, de exemplu −80 lei pentru 2 bucăți.

Dacă returnați materiale consumate într-un an deja închis, întrebați contabilul înainte de validare.

:::{important}
Raportul de consumuri nu scade retururile. Scădeți-le separat când comparați totalurile.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul nu are notă contabilă. | Echipa de implementare și contabilul verifică configurarea contabilității de stoc și a categoriei. |
| Nu aveți stoc suficient. | Verificați recepțiile sau reduceți cantitatea. |
| Lipsește tipul de operație **Consum**. | Cereți echipei de implementare să îl configureze. |
| Bonul nu se salvează fără destinație. | Completați **Destinație consum**. Destinațiile se definesc de un administrator. |
| Consumați o marfă destinată vânzării. | Întrebați contabilul înainte. Poate fi nevoie să o mutați întâi într-o gestiune de materiale. |
| Consumați materiale înainte să sosească factura. | Anunțați contabilul. Recepția obișnuită nu are notă contabilă, deci contul de stoc poate avea temporar sold creditor. |
| Consumul depășește norma firmei sau materialele lipsesc. | Nu acoperiți lipsa cu un bon de consum. Întrebați contabilul; poate fi nevoie de ajustarea TVA-ului dedus. |

**Proces:** ST012
