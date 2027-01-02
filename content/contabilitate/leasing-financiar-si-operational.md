# Leasing financiar și operațional

Contractele de leasing se țin în **Împrumuturi și leasing**. Odoo calculează graficul de rate, face notele de la activare și pregătește factura fiecărei rate. Acest articol arată leasingul financiar.

| Fel de leasing | Ce se înregistrează |
|---|---|
| Financiar | Bunul intră în patrimoniu (21x), datoria pe 1671 / 1672, rata se împarte în principal, dobândă (666) și comision (628). |
| Operațional | Rata este chirie (612), fără bun și fără datorie de leasing în bilanț. |

Pentru leasingul operațional vedeți articolul [Leasing operațional](leasing-operational.md). Pentru dobândă, valută, închidere și contracte preluate vedeți [Leasing: dobândă, valută, închidere și preluare](leasing-operatiuni.md).

## Înainte de a începe

- Ecranele apar numai dacă funcția de leasing este instalată.
- Aveți contractul, graficul societății de leasing și firma de leasing creată ca partener.
- Verificați tipul **Leasing financiar** în **Contabilitate → Configurare → Contabilitate → Tipuri de împrumut / leasing**.
- Tipul folosește conturile 1672, 1671, 666, 628, 4426 și furnizorul 404100.
- Conturile 1671 și 1672 sunt analitice din Odoo. Contul legal este 167.
- În planul de conturi, verificați că 167200 are tipul **Pasivele Imobilizate**. Planul standard îl creează ca **Datorii Curente**.
- Contul de imobilizare (21x) depinde de bun: 2133 pentru mijloace de transport, 2131 pentru echipamente.

## 1. Creați contractul

- Deschideți **Contabilitate → Contabilitate → Împrumuturi și leasing** și apăsați **Nou(ă)**.
- Completați numărul contractului.
- La **Tip contract** ①, selectați **Leasing financiar**. Odoo completează felul contractului și conturile din tip.
- La **Finanțator / societate de leasing** ②, selectați firma de pe facturi. Alt partener blochează legarea facturii.
- Lăsați la **Înregistrare rate** ③ varianta **Factura de furnizor a locatorului**.
- Completați **Denumire bun** ④ și **Monedă**.

În **Parametri financiari**:

- **Dată start** ⑤: data de la care curg ratele și la care Odoo înregistrează bunul. Dacă bunul se predă la altă dată, stabiliți data prin politica contabilă;
- **Număr rate lunare** ⑥;
- **Sumă finanțată (fără TVA)** ⑦, care include valoarea reziduală, și **Avans (fără TVA)** ⑧;
- **Tip valoare reziduală**: sumă sau **Procent din valoarea bunului**, apoi valoarea;
- **Dobândă anuală (%)** ⑨, **Metodă de rambursare** și **Calcul zile**;
- **Regim TVA** ⑩ și **Cotă TVA (%)**.

![Contract de leasing financiar în ciornă, cu parametrii completați](images/lef_01_contract.png)

Exemplu: autoutilitară, finanțat 120.000 lei, avans 20.000 lei, reziduală 10%, 36 de rate, dobândă 8%. Autoutilitara este folosită exclusiv în scop economic.

- În pagina **Contabilitate** a contractului, completați **Cont imobilizare (21x)**, de exemplu 213300. Odoo nu îl completează singur.
- Verificați **Cont comision** și **Cont furnizor**.

## 2. Adăugați comisionul lunar

Facturile de leasing au de obicei principal, dobândă și comision. Completați comisionul înainte de grafic, ca rata din grafic să fie egală cu factura.

- Deschideți pagina **Preluare și comisioane** ①.
- La **Comision lunar** ②, introduceți suma fără TVA.

![Comisionul lunar de 50 lei în pagina Preluare și comisioane](images/lef_02_comision.png)

La vehicule de cel mult 3.500 kg și 9 scaune, folosite și personal, TVA se deduce 50%. Alegeți **Taxă achiziție** potrivită, în pagina **Contabilitate**.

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

Activarea nu creează mijlocul fix pentru amortizare.

- Creați bunul din lista **Active**, cu valoarea din nota de activare (140.000 lei).
- Completați-l și confirmați-l după articolul [Mijloace fixe](mijloace-fixe.md), de la pasul 5.

:::{important}
Nu faceți altă factură sau notă pe 213300. Valoarea este deja înregistrată la activare.
:::

## 4. Înregistrați facturile ratelor

Fiecare rată se înregistrează prin factura societății de leasing. Nu faceți o notă separată.

### Factura nu a venit din SPV

- Deschideți pagina **Grafic de rambursare**.
- Începeți cu avansul ①. Avansul are numai linia de principal.
- Pe rândul ratei, apăsați **Creează factură furnizor** ②. Pe un ecran îngust, butonul apare scurtat.

![Graficul contractului activ, cu butonul Creează factură furnizor pe fiecare rată](images/lef_03_grafic.png)

- Completați **Referință factură** ① și **Data scadenței** ② de pe factura primită.
- Verificați **Rate leasing** ③.
- Verificați liniile ④: principal pe 167100, dobândă pe 666000, comision pe 628000.
- Apăsați **Confirmă** ⑤.

![Factura ratei 1 în ciornă, cu rata legată și liniile de principal, dobândă și comision](images/lef_04_factura.png)

Nota facturii de rata 1:

| Cont | Debit | Credit |
|---|---:|---:|
| 167100 Datoria de leasing, sub un an | 2.614,99 | |
| 666000 Cheltuieli cu dobânzile | 800,00 | |
| 628000 Comision de administrare | 50,00 | |
| 442600 TVA deductibilă | 727,65 | |
| 404100 Furnizori de imobilizări | | 4.192,64 |

Factura de avans din exemplu are 20.000 lei pe 167100, plus TVA 4.200 lei. După confirmare, rata devine **Înregistrată**.

### Factura a venit din SPV

- Deschideți factura ciornă din **Contabilitate → Furnizori → Facturi**.
- La **Rate leasing**, selectați rata. Lista arată ratele în așteptare ale aceluiași furnizor.
- Modificați conturile liniilor: principal 167100, dobândă 666000, comision 628000.
- Apăsați **Confirmă**.

Odoo compară principalul, dobânda și comisionul de pe factură cu rata aleasă. Dacă diferă, blochează confirmarea și arată diferența.

Corectați factura. Dacă diferența este reală, bifați **Acceptă diferențele față de grafic** și completați motivul.

:::{warning}
O diferență acceptată la principal rămâne pe contul de datorie. Stabiliți nota de corecție prin politica contabilă, altfel contractul nu se poate finaliza.
:::

## 5. Rulați notele de sfârșit de lună

O parte din datoria pe termen lung trece lunar pe termen scurt.

- Deschideți contractul și apăsați **Note de sfârșit de lună** ①.
- Deschideți pagina **Note de sfârșit de lună** ② și verificați notele ③.

![Notele de reclasificare sub un an, cu nota de la 31 octombrie](images/lef_05_note_luna.png)

:::{warning}
Notele se postează direct. În exemplu, la 31 octombrie: 167200 debit 2.832,03 lei, 167100 credit 2.832,03 lei.
:::

Odoo face notele numai pentru lunile încheiate. Dobânda dintre ultima scadență și sfârșitul perioadei nu se calculează automat. Înregistrați-o manual (666000 = 168710) și stornați nota la începutul lunii următoare.

Dobânda viitoare se ține în afara bilanțului, în contul 8051. Odoo nu face această notă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Activarea afișează că graficul nu corespunde parametrilor. | Ați schimbat un parametru. Apăsați din nou **Generează grafic**. |
| Ați greșit o dată la un contract fără facturi. | Anulați notele contractului, apăsați **Resetează la ciornă** și regenerați graficul. |
| Rata nu apare în **Rate leasing**. | Verificați starea ratei, furnizorul și dacă rata este pe altă factură ciornă. |
| Factura cuprinde asigurarea bunului. | Asigurarea refacturată la costul exact este fără TVA. Treceți-o pe 613000, separat de rată și de comision. |
| Un bun în leasing se recepționează. | Stabiliți prin politica contabilă fluxul recepției, ca bunul să nu intre de două ori. |
