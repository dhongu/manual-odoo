# Leasing: dobândă, valută, închidere și preluare

Acest articol continuă [Leasing financiar și operațional](leasing-financiar-si-operational.md), pentru un contract deja activ sau un contract început înainte de Odoo.

## 1. Schimbați dobânda

Folosiți acest pas la contractele cu dobândă variabilă (ROBOR, IRCC, EURIBOR plus marjă).

- Deschideți contractul și apăsați **Schimbă dobânda**.
- Completați **Data aplicării**, **Dobânda anuală nouă (%)** și **Motiv**.
- Apăsați **Aplică**.

![Fereastra de schimbare a dobânzii la 9,5% de la 15 ianuarie 2027](images/lea_06_schimbare_dobanda.png)

Odoo recalculează numai ratele în așteptare de la data aplicării. Nu creează nicio notă contabilă. În exemplu, rata 4 devine 4.296,15 lei.

## 2. Contracte în EUR

Factura trebuie să fie în moneda contractului. Odoo nu leagă o factură în lei de un contract în EUR.

- Dacă societatea de leasing facturează în lei, stabiliți întâi cu contabilul cum introduceți contractul și factura.
- La sfârșitul fiecărei luni, datoria în valută se reevaluează la cursul BNR din ultima zi bancară.

:::{important}
Diferențele de curs merg pe 665 sau 765. La un contract în lei legat de cursul unei valute, ele merg pe 668 sau 768.
:::

## 3. Finalizați contractul la termen

După ce toate ratele, inclusiv valoarea reziduală, sunt **Înregistrate** sau omise:

- Apăsați **Finalizează**.

Contractul trece în **Finalizat**, fără notă contabilă. Dacă mai sunt rate sau sold pe 1671 / 1672, Odoo blochează acțiunea.

## 4. Închideți contractul înainte de termen

Societatea de leasing emite o factură de închidere cu principalul rămas, eventual dobândă și comision.

Pașii se aplică dacă firma cumpără bunul. Dacă îl restituie, cereți contabilului nota de scoatere din evidență. Pentru comision, stabiliți cu contabilul contul (628 sau 658100) și TVA.

- Introduceți factura în **Contabilitate → Furnizori → Facturi**, cu principalul pe 167100.
- În pagina **Elemente jurnal**, schimbați contul furnizorului pe 404100 și confirmați factura.
- Pe contract, apăsați **Închidere anticipată**.
- Completați **Data închiderii** și **Factura de închidere a locatorului**.
- Verificați **Principal sub un an** și **Principal peste un an**.
- Apăsați **Închide contractul**, apoi **Ok**.

![Asistentul de închidere anticipată, cu factura și principalul rămas](images/lea_07_inchidere_anticipata.png)

:::{note}
Ratele rămase se anulează. În exemplu, factura are principal 112.102,62 lei și TVA 23.541,55 lei. Odoo trece 81.760,63 lei de pe 167200 pe 167100. Contractul devine **Finalizat**, cu **Rest de plată** zero.
:::

Dacă anulați factura de închidere, contractul se redeschide.

## 5. Preluați un contract în derulare

Folosiți acest pas pentru un leasing început înainte de Odoo. Soldurile 1671, 1672, 404 și valoarea bunului vin din balanța de deschidere.

- Creați contractul cu datele din contractul semnat: **Dată start** este data de început, nu data preluării.
- În pagina **Preluare și comisioane**, bifați **Contract aflat în derulare**.
- Completați **Data preluării**, **Rate deja înregistrate** (fără avans), **Principal rămas la preluare** și **Din care sub un an**.

![Pagina de preluare cu 23 de rate deja înregistrate și principalul rămas](images/lea_10_preluare.png)

- Apăsați **Generează grafic** și verificați că prima rată este prima de după preluare.
- Apăsați **Activează contractul**.

Exemplu: contract din 01.01.2025, 48 de rate, preluat la 01.01.2027 cu 23 de rate facturate. Graficul începe cu rata 24, iar avansul nu mai apare.

Odoo nu face nota de activare. Face doar o reclasificare sub un an, dacă soldul declarat diferă de calculul lui: aici 167200 debit 1.574,23 lei, 167100 credit 1.574,23 lei.

Graficul recalculat poate diferi cu 1–2 bani de cel al societății de leasing. În acest caz, acceptați diferența cu motivul „rotunjire”. Cereți contabilului nota de corecție înainte de **Finalizează**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura de închidere în lei la un contract în EUR. | Nu este acceptată. Folosiți factura în moneda contractului sau cereți ajutor contabilului. |
| Contract finalizat din greșeală. | Apăsați **Redeschide**. La închidere anticipată, anulați întâi factura sau nota de închidere. |
