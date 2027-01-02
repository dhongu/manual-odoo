# Comandă de vânzare cu factură de avans

Avansul este o parte din valoarea comenzii, pe care clientul o plătește înainte de livrare.

În acest flux emiteți o factură de avans, livrați produsele și emiteți factura finală. Odoo scade avansul din factura finală.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**.

## Înainte de a începe

- Produsul are tipul **Bunuri**, opțiunea **Urmărește stocul** bifată și stoc suficient.
- În exemplu, produsul are **Politică de facturare** pe **Cantități livrate**.
- Câmpul **Cont plată în avans** din setările de contabilitate conține contul avansurilor de la clienți, de exemplu 419.
- Alegeți contul împreună cu contabilul. Fără cont setat, avansul poate ajunge greșit în venituri.

:::{warning}
Dacă avansul ține de o comandă de vânzare, emiteți factura din comandă. Nu emiteți avansul și din meniul de contabilitate, ca să nu îl dublați.
:::

## 1. Creați și confirmați comanda

- În aplicația **Vânzări**, apăsați **Nou(ă)**, selectați clientul și adăugați produsele.
- Apăsați **Confirmă**.

Odoo creează livrarea și afișează butonul **Livrare**.

## 2. Emiteți avansul

- În comandă, apăsați **Crează factura**.
- Selectați **Plată în avans (procent)** și completați câmpul **Avans**, de exemplu 30.
- Apăsați **Creează ciornă**.

![Fereastra de creare a facturii, cu Plată în avans (procent), 30% și Creează ciornă încadrate](images/vz007_01_fereastra.png)

Pentru o sumă fixă, selectați **Plată în avans (valoare fixă)** și completați suma, cu TVA inclus.

TVA se datorează de la prima dintre cele două date: factura sau încasarea. Dacă ați încasat deja avansul, emiteți factura cel târziu în 15 ale lunii următoare.

Dacă firma aplică TVA la încasare, taxa devine exigibilă la încasare.

## 3. Confirmați factura de avans

- Verificați clientul, suma, taxa și contul de pe linie.
- Apăsați **Confirmă**.

![Factura de avans ciornă, cu linia de avans pe contul 419 și butonul Confirmă încadrate](images/vz007_02_ciorna.png)

Factura trece în starea **Postat**. În exemplu, avansul de 30% dintr-o comandă de 1.936 lei este de 580,80 lei.

![Factura de avans confirmată, în starea Postat](images/vz007_03_avans.png)

![Pagina Elemente jurnal a facturii de avans, cu liniile notei încadrate](images/vz007_04_nota_avans.png)

| Cont | Debit | Credit |
|---|---|---|
| 411100 Clienți | 580,80 | |
| 419000 Clienți - creditori | | 480,00 |
| 442700 TVA colectată | | 100,80 |

## 4. Livrați produsele

Comanda are acum secțiunea **Avansuri**, cu linia avansului și numărul facturii.

![Comanda cu linia de avans și butonul Facturi încadrate](images/vz007_05_comanda.png)

- Apăsați **Livrare**, verificați cantitățile și apăsați **Validează**.

:::{tip}
Dacă firma livrează numai după încasare, verificați plata avansului înainte de livrare.
:::

## 5. Creați factura finală

:::{important}
Creați factura finală după livrare. Înainte de livrare, **Factură normală** generează aici o notă de credit pentru avans. Nu confirmați acel document.
:::

- În comandă, apăsați **Crează factura** și selectați **Factură normală**.
- Verificați câmpul **Deja facturat**, care arată avansurile confirmate.
- Apăsați **Creează ciornă**.

![Fereastra de creare a facturii finale, cu Factură normală și Creează ciornă încadrate](images/vz007_06_final.png)

## 6. Confirmați factura finală

- Verificați că linia din secțiunea **Avansuri** are valoare negativă.
- Dacă s-a schimbat cota de TVA după avans, cereți verificarea contabilului.
- Apăsați **Confirmă**.

![Factura finală, cu linia de avans negativă încadrată](images/vz007_07_factura_finala.png)

În exemplu, clientul mai are de plătit 1.355,20 lei.

![Pagina Elemente jurnal a facturii finale, cu liniile notei încadrate](images/vz007_08_nota_finala.png)

| Cont | Debit | Credit |
|---|---|---|
| 411100 Clienți | 1.355,20 | |
| 707000 Venituri din vânzarea mărfurilor | | 1.600,00 |
| 419000 Clienți - creditori | | -480,00 |
| 442700 TVA colectată | | 235,20 |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul se facturează pe **Cantități comandate**. | Selectați întâi opțiunea de avans, apoi factura finală. |
| Factura de avans este încă în **Ciornă**. | Confirmați factura. Numai avansurile confirmate se scad. |
| Stocul nu ajunge pentru toată comanda. | Urmați articolul [Comandă de vânzare - livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md). |
| Avansul nu ține de o comandă de vânzare. | Urmați [Facturi de avans cu TVA](../contabilitate/facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md). |

**Proces:** VZ007
