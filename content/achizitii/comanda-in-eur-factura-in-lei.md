# Comandă în EUR, factură în lei

Această variantă apare numai dacă funcția este instalată la dumneavoastră. O folosiți când furnizorul stabilește prețul în EUR, dar facturează în lei.

## Înainte de a începe

- Moneda EUR este activă și are cursuri în **Valute**.
- Comanda de achiziție și recepția se fac ca în articolul [Achiziție produse în altă monedă](achizitie-produse-in-alta-moneda.md).

## 1. Alegeți jurnalul de facturare

- Pe comandă, deschideți **Alte informații** și selectați **Jurnal de facturare** un jurnal de achiziții fără monedă.
- Confirmați comanda și creați factura.

![Comanda în EUR cu jurnalul de facturare în pagina Alte informații](images/ac004_08_jurnal_de_facturare.png)

## 2. Verificați și confirmați factura

- Completați **Data facturii**. Odoo convertește prețurile în lei la cursul acelei date.
- Comparați **Curs furnizor** cu cursul de pe factura primită. Dacă diferă, scrieți cursul furnizorului.
- Verificați **Preț** pe fiecare linie, apoi apăsați **Confirmă**.

În exemplu, 20 EUR la cursul 5,10 înseamnă 102 lei. Pentru 50 de bucăți, nota facturii este: **371** debit 5.100 lei, **4426** debit 1.071 lei și **401** credit 6.171 lei.

:::{important}
Dacă schimbați **Data facturii**, Odoo readuce cursul din sistem. Scrieți cursul furnizorului după ce ați completat data.
:::

Totalul și TVA-ul din Odoo trebuie să fie identice cu factura primită. Dacă prin contract plătiți la cursul din ziua plății, anunțați contabilul (668 sau 768).

![Factura în lei, cu data facturii, cursul furnizorului și prețul convertit](images/ac004_09_factura_in_lei.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comandă în EUR recepționată pe aviz, factură în lei. | Cereți contabilului să verifice contul 408. Dacă s-a schimbat cursul între recepție și factură, pe 408 poate rămâne un sold. |
| Un preț din factura în lei este modificat manual. | La schimbarea datei, Odoo pornește de la prețul comenzii. Modificați prețul la final. |
| Unitatea de pe factură diferă de cea din comandă. | Modificați întâi unitatea, apoi completați din nou **Data facturii**. |

**Proces:** AC016
