# Livrare parțială fără comandă restantă

Uneori livrați mai puțin decât a comandat clientul, iar restul nu se mai trimite. În acest caz, închideți livrarea fără comandă restantă și facturați numai ce a plecat.

Dacă restul se livrează mai târziu, urmați [Livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md).

## Înainte de a începe

- Comanda de vânzare este confirmată și are o livrare în lucru.
- Clientul a acceptat că nu mai primește restul cantității.
- Produsul are politica de facturare **Cantități livrate**. Cu politica **Cantități comandate**, Odoo propune la facturare toată cantitatea din comandă.

## 1. Introduceți cantitatea livrată

- Pe comanda de vânzare, apăsați butonul inteligent **Livrare** pentru a deschide transferul.
- Comparați **Necesar** ① cu marfa pe care o trimiteți.
- În **Cantitate** ②, introduceți cât livrați efectiv, apoi apăsați **Validează** ③.

![Livrarea cu 100 de bucăți cerute și 70 pregătite](images/nrs_01_livrare.png)

## 2. Renunțați la rest

Odoo observă diferența și întreabă ce faceți cu produsele rămase.

- Apăsați **Fără comandă restantă** ①, deoarece restul cantității nu se mai livrează.

![Fereastra de comandă restantă, cu butonul Fără comandă restantă](images/nrs_02_fereastra.png)

:::{important}
După această alegere, Odoo nu mai urmărește restul cantității, deci creați o comandă nouă dacă vă răzgândiți.
:::

Livrarea trece în starea **Efectuat**, cu 70 de bucăți livrate din 100.

![Livrarea efectuată, cu 70 de bucăți](images/nrs_03_efectuat.png)

## 3. Verificați comanda

Comanda păstrează cantitatea cerută inițial ① și arată separat cantitatea livrată ②, astfel încât diferența rămâne vizibilă.

![Comanda de vânzare, cu 100 de bucăți comandate și 70 livrate](images/nrs_04_comanda.png)

## 4. Facturați ce ați livrat

- Apăsați **Crează factura**, selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați că factura are cantitatea livrată ①, apoi apăsați **Confirmă**.

![Factura cu cele 70 de bucăți livrate](images/nrs_05_factura.png)

După facturare, comanda nu mai are nimic de facturat.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați apăsat din greșeală **Crearea comenzii restante**. | Deschideți livrarea rămasă și apăsați **Anulează**, ca restul să nu mai apară în lucru. |
| Factura propune toată cantitatea comandată. | Produsul are politica **Cantități comandate**, deci corectați cantitatea pe factura în ciornă. Reduceți apoi cantitatea din comandă la cea livrată, ca restul să nu fie facturat ulterior. |
| Clientul a plătit un avans mai mare decât valoarea livrată. | Odoo poate propune o notă de credit în locul facturii. Nu o confirmați și nu restituiți banii înainte de verificarea contabilului. |
| Clientul dorește totuși restul. | Creați o comandă nouă pentru diferență, deoarece livrarea inițială este închisă. |

## Articole conexe

- [Livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md)
- [Livrare integrală](comanda-de-vanzare-livrare-integrala.md)

**Proces:** VZ021
