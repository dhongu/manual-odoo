# Leasing: dobândă, valută, închidere și preluare

Acest articol continuă [Leasing financiar și operațional](leasing-financiar-si-operational.md), pentru un contract deja activ sau un contract început înainte de Odoo.

## Înainte de a începe

- Ecranele apar numai dacă funcția de leasing este instalată.
- Aveți actul adițional, factura de închidere sau situația soldurilor de la societatea de leasing.

## 1. Schimbați dobânda

Folosiți acest pas la contractele cu dobândă variabilă (ROBOR, IRCC, EURIBOR plus marjă).

- Deschideți contractul și apăsați **Schimbă dobânda**.
- Completați **Data aplicării** ①, **Dobânda anuală nouă (%)** ② și **Motiv** ③.
- Apăsați **Aplică** ④.

![Fereastra de schimbare a dobânzii la 9,5% de la 15 ianuarie 2027](images/leg_01_dobanda.png)

Odoo recalculează numai ratele în așteptare de la data aplicării. Nu creează nicio notă contabilă. În exemplu, rata 4 trece de la 4.192,64 lei la 4.296,15 lei.

## 2. Înregistrați ratele unui contract în EUR

Alegeți EUR la **Monedă**, înainte de a genera graficul. Factura ratei poate fi în EUR sau în lei.

Dacă societatea de leasing facturează în lei:

- Verificați că în Odoo există cursul BNR pentru data facturii.
- Introduceți factura în lei și selectați rata la **Rate leasing**.
- Treceți principalul pe 167100. Fără această linie, Odoo refuză factura.
- Apăsați **Confirmă**.

Odoo compară factura cu rata din grafic, la cursul din data facturii. Acceptă o diferență de cel mult 2%. Datoria contractului scade cu suma în EUR din grafic.

Peste 2%, Odoo oprește confirmarea. Verificați cursul din contract, apoi bifați **Acceptă diferențele față de grafic** și scrieți motivul.

### Diferențele de curs la sfârșitul lunii

La sfârșitul fiecărei luni, datoria în valută se reevaluează la cursul BNR din ultima zi bancară. Diferența merge pe 665 sau 765.

Contractul de leasing nu face această notă. O face o funcție separată: **Contabilitate → Contabilitate → Reevaluare valutară RO**. Meniul apare numai dacă funcția este instalată.

:::{important}
Reevaluarea din Odoo nu scade principalul facturat în lei. Nu postați nota ei pentru 1671 și 1672 fără verificare.
:::

Dacă ratele sunt facturate în lei, verificați datoria lunar:

- Pe contract, citiți **Principal rămas**, în EUR.
- Înmulțiți suma cu cursul BNR din ultima zi bancară a lunii.
- Comparați rezultatul cu soldul în lei al conturilor 1671 și 1672 pentru acest contract.
- Dacă soldul în lei este mai mic, diferența este pierdere: 665 = 167.
- Dacă soldul în lei este mai mare, diferența este câștig: 167 = 765.

Exemplu, după prima rată facturată în lei, la cursul de 5,10 lei:

| Calcul | Suma |
|---|---:|
| Principal rămas | 23.074,55 EUR |
| Datoria corectă în lei | 117.680,20 |
| Soldul 1671 și 1672 înainte de reevaluare | 115.326,48 |
| Diferența corectă, pe 665 | 2.353,72 |
| Diferența propusă de Odoo | 2.400,00 |

La un contract în lei legat de cursul unei valute, Odoo nu calculează diferențele. Înregistrați-le manual, lunar: 668 = 167 sau 167 = 768.

## 3. Finalizați contractul la termen

După ce toate ratele, inclusiv valoarea reziduală, sunt **Înregistrate** sau omise:

- Apăsați **Finalizează**.

Contractul trece în **Finalizat**, fără notă contabilă. Dacă mai sunt rate sau sold pe 1671 / 1672, Odoo blochează acțiunea.

## 4. Închideți contractul înainte de termen

Societatea de leasing emite o factură de închidere cu principalul rămas, eventual dobândă și comision.

Pașii se aplică dacă firma cumpără bunul. Dacă îl restituie, stabiliți notele prin politica contabilă. Pentru comisionul de închidere, stabiliți la fel contul și TVA.

:::{warning}
Cumpărarea în primele 12 luni se tratează la TVA ca livrare de la data predării. Verificați TVA înainte de închidere.
:::

- Introduceți factura în **Contabilitate → Furnizori → Facturi**, cu principalul pe 167100.
- În pagina **Elemente jurnal**, schimbați contul furnizorului pe 404100 și confirmați factura.
- Pe contract, apăsați **Închidere anticipată**.
- Completați **Data închiderii** ① și **Factura de închidere a locatorului** ②.
- Verificați **Principal sub un an** ③ și **Principal peste un an** ④. Suma lor este principalul de pe factură.
- Apăsați **Închide contractul** ⑤, apoi **Ok**.

![Fereastra de închidere anticipată, cu factura și principalul rămas](images/leg_02_inchidere.png)

:::{important}
Ratele rămase se anulează. Contractul devine **Finalizat**, cu **Rest de plată** zero.
:::

Exemplu: contractul din secțiunea 5, început la 01.01.2025, este închis la 31.12.2026, după 24 de luni. Factura are principal 53.804,14 lei și TVA 11.298,87 lei. Odoo trece 29.091,70 lei de pe 167200 pe 167100.

Dacă aduceți factura de închidere la ciornă sau o anulați, contractul se redeschide.

## 5. Preluați un contract în derulare

Folosiți acest pas pentru un leasing început înainte de Odoo. Soldurile 1671, 1672, 404 și valoarea bunului vin din balanța de deschidere.

- Creați contractul cu datele din contractul semnat. **Dată start** este data de început, nu data preluării.
- Deschideți pagina **Preluare și comisioane** ①.
- Bifați **Contract aflat în derulare** ②.
- Completați **Data preluării** ③ și **Rate deja înregistrate** ④, fără avans.
- Completați **Principal rămas la preluare** ⑤ și **Din care sub un an** ⑥, din balanță.

![Pagina de preluare cu 23 de rate deja înregistrate și principalul rămas](images/leg_03_preluare.png)

- Apăsați **Generează grafic** și verificați că prima rată este prima de după preluare.
- Apăsați **Activează contractul**.

Exemplu: contract din 01.01.2025, cu 48 de rate, preluat la 31.12.2026 cu 23 de rate înregistrate. Graficul începe cu rata 24, iar avansul nu mai apare.

Odoo nu face nota de activare. Face doar o reclasificare sub un an, dacă soldul declarat diferă de calculul lui. În exemplu: 167200 debit 2.135,46 lei, 167100 credit 2.135,46 lei.

Graficul recalculat poate diferi cu 1–2 bani de cel al societății de leasing. Acceptați diferența cu motivul „rotunjire”. Stabiliți contul diferenței prin politica contabilă, înainte de **Finalizează**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura în lei la un contract în EUR depășește 2%. | Verificați cursul și sumele. Acceptați diferența numai cu motiv. |
| Factura de închidere este în lei, iar contractul în EUR. | Nu este acceptată. Folosiți factura în EUR. |
| Contract finalizat din greșeală. | Apăsați **Redeschide**. La închidere anticipată, anulați întâi factura sau nota de închidere. |
