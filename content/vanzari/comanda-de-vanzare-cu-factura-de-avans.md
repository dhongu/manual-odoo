# Comandă de vânzare cu factură de avans

Avansul este o parte din valoarea comenzii, pe care clientul o plătește înainte de livrare. Avansul reduce riscul comercial al vânzării.

În acest flux emiteți o factură de avans, livrați produsele și emiteți factura finală. Odoo scade avansul din factura finală.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**.

## Înainte de a începe

- Produsul are tipul **Bunuri** și opțiunea **Urmărește stocul** bifată.
- Produsul are stoc suficient în depozit.
- În exemplu, produsul are **Politica de facturare** setată pe **Cantități livrate**.
- Înainte de prima factură de avans, completați **Cont plată în avans** în **Contabilitate → Configurare → Setări**, blocul **Conturi implicite**.
- Alegeți împreună cu contabilul contul pentru avansurile de la clienți. Dacă lăsați câmpul gol, avansul apare greșit ca venit.

## 1. Creați și confirmați comanda

- Deschideți aplicația **Vânzări** și apăsați **Nou(ă)**.
- Selectați clientul și adăugați produsele cu **Adaugă linie**.
- Apăsați **Confirmă**.

Oferta trece în starea **Comandă de vânzare**. Odoo creează livrarea și afișează butonul **Livrare**.

Pașii pentru ofertă sunt descriși în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

![Comanda de vânzare confirmată, cu două produse de 1.000 lei și butonul Crează factura](images/vz007_02_creare_si_confirmare_comanda_de_vanzare.png)

## 2. Deschideți fereastra de facturare

- În comandă, apăsați **Crează factura**.

Odoo deschide fereastra cu trei opțiuni:

- **Factură normală**: facturează produsele din comandă.
- **Plată în avans (procent)**: facturează un procent din totalul comenzii.
- **Plată în avans (valoare fixă)**: facturează o sumă stabilită de dumneavoastră.

## 3. Completați avansul

- Pentru un procent, selectați **Plată în avans (procent)**.
- Completați procentul în câmpul **Avans**, de exemplu 30.
- Pentru o sumă, selectați **Plată în avans (valoare fixă)**.
- Completați suma, cu TVA inclus, în câmpul **Suma avansului (fix)**.

Puteți emite factura înainte de plată. Dacă ați încasat deja avansul, emiteți factura cel târziu în ziua de 15 a lunii următoare încasării.

TVA se datorează de la prima dintre cele două date: factura sau încasarea.

![Fereastra de creare a facturii, cu Plată în avans (procent) selectată și avansul de 30%](images/vz007_04_selectare_optiune_de_avans_si_introducere_avans.png)

- Apăsați **Creează ciornă**.

Odoo creează factura de avans în starea **Ciornă**.

## 4. Confirmați factura de avans

- Verificați clientul, suma și taxele.
- Apăsați **Confirmă**.

Factura trece în starea **Postat** și primește numărul definitiv. Factura are o singură linie, pentru avans.

În exemplu, avansul de 30% dintr-o comandă de 2.420 lei este de 726 lei, cu TVA.

![Factura de avans în starea Postat, cu linia Plată în avans a 30%](images/vz007_05_confirmare_factura_de_avans.png)

Pentru a trimite factura clientului, apăsați **Trimite**.

## 5. Livrați produsele

- Reveniți la comanda de vânzare.

Comanda are acum secțiunea **Avansuri**, cu linia avansului și numărul facturii. Comanda afișează și butonul **Facturi**.

![Comanda de vânzare cu secțiunea Avansuri și butoanele Livrare și Facturi](images/vz007_06_livrare_produse.png)

:::{tip}
Dacă firma livrează numai după încasare, verificați plata avansului înainte de livrare.
:::

- Apăsați butonul **Livrare**.
- Verificați cantitățile și apăsați **Validează**.

Livrarea trece în starea **Efectuat**.

## 6. Creați factura finală

:::{important}
Creați factura finală după livrare. Înainte de livrare, **Factură normală** generează în acest exemplu o notă de credit pentru avans. Nu confirmați acest document dacă vânzarea continuă.
:::

- Reveniți la comanda de vânzare.
- Apăsați **Crează factura**.
- Selectați **Factură normală**.

Câmpul **Deja facturat** arată valoarea facturilor de avans confirmate.

![Fereastra de creare a facturii, cu Factură normală selectată și 726 lei în câmpul Deja facturat](images/vz007_08_creare_factura_client_cu_deducere_avans.png)

- Apăsați **Creează ciornă**.

## 7. Confirmați factura finală

- Verificați linia produsului și linia din secțiunea **Avansuri**.
- Verificați că linia avansului are valoare negativă.
- Avansul se scade cu taxa de pe factura de avans. Dacă s-a schimbat cota de TVA între timp, cereți verificarea contabilului.
- Apăsați **Confirmă**.

Factura trece în starea **Postat**. Totalul este valoarea comenzii minus avansul. În exemplu, clientul mai are de plătit 1.694 lei.

![Factura finală în starea Postat, cu produsele și avansul scăzut în secțiunea Avansuri](images/vz007_09_confirmare_factura_client.png)

Pentru a vedea nota contabilă a unei facturi, deschideți pagina **Elemente jurnal**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul se facturează pe **Cantități comandate**. | Fereastra propune **Factură normală**. Selectați întâi opțiunea de avans. |
| Factura de avans este încă în **Ciornă**. | Confirmați factura. Câmpul **Deja facturat** numără numai avansurile confirmate. |
| Fereastra afișează un avertisment despre **Facturi ciornă**. | Deschideți facturile ciornă și verificați-le înainte de a crea altă factură. |
| Stocul nu ajunge pentru toată comanda. | Urmați articolul [Comandă de vânzare - livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md). |

**Proces:** VZ007
