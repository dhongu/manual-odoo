# Comandă de vânzare - livrare integrală

Acest articol descrie vânzarea unor produse care sunt toate în stoc. Clientul primește întreaga comandă într-o singură livrare, fără restanță.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**.

## Înainte de a începe

- Produsul are tipul **Bunuri** și opțiunea **Urmărește stocul** bifată.
- Produsul are stoc suficient în depozit.
- Produsul are o **Politică de facturare**:
  - **Cantități comandate**: puteți factura imediat după confirmarea comenzii.
  - **Cantități livrate**: puteți factura doar după livrare.
- Clientul din România are completate țara și județul. Fără județ, Odoo nu confirmă factura.

## 1. Creați oferta

- Deschideți aplicația **Vânzări**. Odoo afișează lista de oferte.
- Apăsați **Nou(ă)**.

![Lista de oferte din aplicația Vânzări, cu butonul Nou(ă) încadrat](images/vz001_01_lista.png)

Odoo deschide o ofertă goală, în starea **Ofertă**.

## 2. Completați oferta

- Selectați clientul în câmpul **Client**.
- Verificați adresa afișată sub client și câmpul **Expirare**.
- În pagina **Linii comandă**, apăsați **Adăugați un produs**.
- Selectați produsul și completați coloana **Cantitate**.

Pentru a alege produsele dintr-o listă cu imagini, apăsați **Catalog**. Odoo completează prețul și taxele din fișa produsului.

![Oferta cu clientul, linia de produs și butonul Confirmă încadrate](images/vz001_02_oferta.png)

## 3. Trimiteți oferta clientului

- Apăsați **Trimite**. Odoo deschide un mesaj cu oferta atașată ca PDF.
- Verificați destinatarul și textul. Apoi apăsați **Trimite**.

![Fereastra de trimitere a ofertei prin e-mail, cu oferta atașată ca PDF](images/vz001_03_trimite.png)

Oferta trece în starea **Ofertă trimisă**. Pasul este opțional: puteți confirma oferta fără să o trimiteți.

## 4. Confirmați comanda

- Apăsați **Confirmă** după ce clientul acceptă oferta.

Oferta trece în starea **Comandă de vânzare**. Odoo creează livrarea și afișează butonul **Livrare** în partea de sus.

![Comanda de vânzare confirmată, cu butonul Livrare încadrat](images/vz001_04_confirmata.png)

## 5. Validați livrarea

- Apăsați butonul **Livrare**. Odoo deschide livrarea, cu produsele comenzii.
- Verificați cantitățile. Apoi apăsați **Validează**.

![Livrarea în starea Pregătit, cu linia de produs și butonul Validează încadrate](images/vz001_05_livrare.png)

Livrarea trece în starea **Efectuat**. Odoo scade produsele din stoc.

![Livrarea validată, în starea Efectuat, cu butoanele Tipăriți și Mișcări încadrate](images/vz001_06_livrat.png)

Pentru avizul tipărit, apăsați **Tipăriți**. Pentru a vedea din ce locație a plecat produsul, apăsați **Mișcări**.

## 6. Creați factura

- Reveniți la comanda de vânzare și apăsați **Crează factura**.
- Selectați **Factură normală**. Apoi apăsați **Creează ciornă**.

![Fereastra de creare a facturii, cu Factură normală și Creează ciornă încadrate](images/vz001_07_fereastra.png)

Odoo creează factura în starea **Ciornă**, cu liniile din comandă.

## 7. Confirmați factura

- Verificați clientul, liniile și taxele.
- Apăsați **Confirmă**.

![Factura ciornă, cu butonul Confirmă încadrat](images/vz001_08_ciorna.png)

Factura trece în starea **Postat** și primește numărul definitiv.

![Factura de client confirmată, în starea Postat](images/vz001_09_factura.png)

## 8. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din factură.

![Pagina Elemente jurnal a facturii, cu liniile notei contabile încadrate](images/vz001_10_nota.png)

În exemplu, un produs marfă de 1.500 lei are TVA de 315 lei:

| Cont | Debit | Credit |
|---|---|---|
| 411100 Clienți | 1.815,00 | |
| 707000 Venituri din vânzarea mărfurilor | | 1.500,00 |
| 442700 TVA colectată | | 315,00 |

Ieșirea mărfii din gestiune se înregistrează separat. Venitul din marfă se recunoaște la predare, deci anunțați contabilul dacă facturați înainte de livrare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Crează factura** nu este evidențiat după confirmare. | Produsul se facturează pe **Cantități livrate**. Validați întâi livrarea. |
| Stocul nu ajunge pentru toată comanda. | Urmați articolul [Comandă de vânzare - livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md). |
| La confirmarea facturii apare „Nu puteți posta factura fără județ pentru partenerul”. | Completați județul în fișa clientului. Apoi confirmați din nou. |
| Pagina **Elemente jurnal** nu apare în factură. | Cereți administratorului drepturi de contabilitate. |

**Proces:** VZ001
