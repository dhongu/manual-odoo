# Leasing financiar și operațional

Contractele de leasing se țin în **Împrumuturi și leasing**. Odoo calculează graficul de rate, face notele de la activare și pregătește factura fiecărei rate. Acest articol arată leasingul financiar.

| Fel de leasing | Ce se înregistrează |
|---|---|
| Financiar | Bunul intră în patrimoniu (21x), datoria pe 1671 / 1672, rata se împarte în principal, dobândă (666) și comision (628). |
| Operațional | Rata este chirie (612), fără bun și fără datorie de leasing în bilanț. |

Pentru leasingul operațional vedeți articolul [Leasing operațional](leasing-operational.md). Pentru dobândă, valută, închidere și contracte preluate vedeți [Leasing: dobândă, valută, închidere și preluare](leasing-operatiuni.md).

## Înainte de a începe

- Ecranele apar numai dacă funcția de leasing este instalată la dumneavoastră.
- Aveți contractul, graficul societății de leasing și firma de leasing creată ca partener.
- Verificați tipul **Leasing financiar** în **Contabilitate → Configurare → Contabilitate → Tipuri de împrumut / leasing**.
- Tipul folosește conturile 1672, 1671, 666, 628, 4426 și furnizorul 404100.
- În planul de conturi, verificați că 167200 are tipul **Pasivele Imobilizate**. Planul standard îl creează ca **Datorii Curente**.
- Contul de imobilizare (21x) depinde de bun: 2133 pentru mijloace de transport, 2131 pentru echipamente.

## 1. Creați contractul

- Deschideți **Contabilitate → Contabilitate → Împrumuturi și leasing** și apăsați **Nou(ă)**.
- La **Tip contract**, selectați **Leasing financiar**. Odoo completează felul contractului și conturile din tip.
- La **Finanțator / societate de leasing**, selectați firma de pe facturi. Alt partener blochează legarea facturii.
- Lăsați la **Înregistrare rate** varianta **Factura de furnizor a locatorului**.
- Completați **Denumire bun** și **Monedă**.

În **Parametri financiari**:

- **Dată start**: data de la care curg ratele și la care Odoo înregistrează bunul. Dacă bunul se predă la altă dată decât cea din contract, întrebați contabilul;
- **Număr rate lunare**;
- **Sumă finanțată (fără TVA)**, care include valoarea reziduală, și **Avans (fără TVA)**;
- **Tip valoare reziduală**: **Sumă** sau **Procent din valoarea bunului**, apoi valoarea;
- **Dobândă anuală (%)**, **Metodă de rambursare** și **Calcul zile**;
- **Regim TVA** și **Cotă TVA (%)**.

În pagina **Contabilitate**, verificați **Cont imobilizare (21x)** și **Cont comision**.

Exemplu: autoutilitară, finanțat 120.000 lei, avans 20.000 lei, reziduală 10%, 36 de rate, dobândă 8%.

![Contract de leasing financiar în ciornă, cu parametrii completați și butonul Generează grafic](images/lea_01_contract.png)

## 2. Adăugați comisionul lunar

Facturile de leasing au de obicei principal, dobândă și comision. Completați comisionul înainte de grafic, ca rata din grafic să fie egală cu factura.

- Deschideți pagina **Preluare și comisioane**.
- La **Comision lunar**, introduceți suma fără TVA.

![Comisionul lunar de 50 lei în pagina Preluare și comisioane](images/lea_02_comision.png)

Dacă TVA nu se deduce integral, de exemplu la autoturismele folosite și în scop personal, alegeți **Taxă achiziție** în pagina **Contabilitate**.

## 3. Generați graficul și activați contractul

- Apăsați **Generează grafic**.
- Comparați ratele și totalurile cu graficul societății de leasing.
- Dacă diferă, corectați datele și apăsați din nou **Generează grafic**.

În exemplu, rata 1 are principal 2.614,99, dobândă 800,00, comision 50,00 și TVA 727,65: total 4.192,64 lei.

:::{warning}
După activare, parametrii financiari și ratele nu se mai pot modifica. Verificați graficul înainte.
:::

- Apăsați **Activează contractul**.

Odoo trece contractul în **Activ** și postează două note, la data de start:

| Notă | Debit | Credit | Suma |
|---|---|---|---:|
| Activare leasing | 213300 Mijloace de transport | 167200 (peste un an) | 140.000,00 |
| Reclasificare sub un an | 167200 | 167100 (sub un an) | 52.556,43 |

Activarea nu creează mijlocul fix pentru amortizare. Creați-l separat, după articolul **Mijloace Fixe**.

## 4. Înregistrați facturile ratelor

Fiecare rată se înregistrează prin factura societății de leasing. Nu faceți o notă separată.

Dacă factura nu a venit din SPV:

- În pagina **Grafic de rambursare**, pe rândul ratei, apăsați **Creează factură furnizor**.

![Graficul contractului activ, cu butonul Creează factură furnizor pe fiecare rată](images/lea_03_grafic.png)

- Completați **Referință factură** și data scadenței de pe factura primită.
- Verificați **Rate leasing** și liniile: principal pe 167100, dobândă pe 666000, comision pe 628000.
- Apăsați **Confirmă**.

![Factura ratei 1 în ciornă, cu rata legată și liniile de principal și dobândă](images/lea_04_factura_rata.png)

Nota facturii de rata 1:

| Cont | Debit | Credit |
|---|---:|---:|
| 167100 Datoria de leasing, sub un an | 2.614,99 | |
| 666000 Cheltuieli cu dobânzile | 800,00 | |
| 628000 Comision de administrare | 50,00 | |
| 442600 TVA deductibilă | 727,65 | |
| 404100 Furnizori de imobilizări | | 4.192,64 |

Avansul are numai linia de principal (20.000 lei plus TVA 4.200 lei). După confirmare, rata devine **Înregistrată**.

Dacă factura vine din SPV:

- Deschideți factura ciornă din **Contabilitate → Furnizori → Facturi**.
- La **Rate leasing**, selectați rata. Lista arată ratele în așteptare ale aceluiași furnizor.
- Modificați conturile liniilor: principal 167100, dobândă 666000, comision 628000.
- Apăsați **Confirmă**.

Odoo compară principalul, dobânda și comisionul de pe factură cu rata aleasă. Dacă diferă, blochează confirmarea și arată diferența.

Corectați factura sau apăsați **Omite** pe rată. Dacă diferența este reală, bifați **Acceptă diferențele față de grafic** și completați **Motivul diferențelor**.

:::{important}
O diferență acceptată la principal rămâne pe contul de datorie. Cereți contabilului nota de corecție, altfel contractul nu se poate finaliza.
:::

## 5. Rulați notele de sfârșit de lună

O parte din datoria pe termen lung trece lunar pe termen scurt.

- Deschideți contractul și apăsați **Note de sfârșit de lună**.
- Verificați pagina **Note de sfârșit de lună**.

![Notele de reclasificare sub un an, cu nota de la 31 octombrie](images/lea_05_note_luna.png)

:::{warning}
Notele se postează direct. În exemplu, la 31 octombrie: 167200 debit 2.832,03 lei, 167100 credit 2.832,03 lei.
:::

Odoo face notele numai pentru lunile încheiate. Dobânda dintre ultima scadență și sfârșitul perioadei nu se calculează automat. Contabilul o înregistrează manual (666000 = 168710) și stornează nota la începutul lunii următoare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Activarea afișează că graficul nu corespunde parametrilor. | Ați schimbat un parametru. Apăsați din nou **Generează grafic**. |
| Ați greșit o dată la un contract fără facturi. | Anulați nota de activare, apăsați **Resetează la ciornă** și regenerați graficul. |
| Rata nu apare în **Rate leasing**. | Verificați starea ratei, furnizorul și dacă rata este pe altă factură ciornă. |
| Factura cuprinde asigurarea bunului. | Asigurarea refacturată la costul exact este fără TVA. Treceți-o pe 613000, separat de rată și de comision. |
| Un bun în leasing se recepționează. | Stabiliți cu contabilul fluxul recepției, ca bunul să nu intre de două ori. |
