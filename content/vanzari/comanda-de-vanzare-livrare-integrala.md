# Comandă de vânzare - livrare integrală

Acest articol descrie vânzarea unor produse care sunt toate în stoc. Clientul primește întreaga comandă într-o singură livrare, fără restanță.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**.

## Înainte de a începe

- Produsul are tipul **Bunuri** și opțiunea **Urmărește stocul** bifată.
- Produsul are stoc suficient în depozit.
- Produsul are o **Politică de facturare**:
  - **Cantități comandate**: puteți factura imediat după confirmarea comenzii.
  - **Cantități livrate**: puteți factura doar după livrare.

## 1. Creați oferta

- Deschideți aplicația **Vânzări**. Odoo afișează lista de oferte.
- Apăsați **Nou(ă)**.

![Lista de oferte din aplicația Vânzări, cu butonul Nou(ă)](images/vz001_01_accesare_modul_vanzari.png)

Odoo deschide o ofertă goală, în starea **Ofertă**.

## 2. Completați oferta

- Selectați clientul în câmpul **Client**. Câmpul este obligatoriu.
- Verificați adresa afișată sub client. Odoo o completează din fișa clientului.
- Verificați câmpul **Expirare**. Odoo propune o dată până la care oferta este valabilă.
- În pagina **Linii comandă**, apăsați **Adaugă linie**.
- Scrieți codul sau numele produsului în coloana **Descriere** și selectați produsul din listă.
- Completați coloana **Cantitate**.

Pentru a alege produsele dintr-o listă cu imagini, apăsați **Catalog**.

Odoo completează prețul și taxele din fișa produsului.

![Oferta completată, cu clientul, data de expirare și o linie de produs](images/vz001_03_introducere_detalii_oferta.png)

## 3. Trimiteți oferta clientului

- Apăsați **Trimite**. Odoo deschide un mesaj cu oferta atașată ca PDF.
- Verificați destinatarul și textul.
- Apăsați **Trimite**.

![Fereastra de trimitere a ofertei prin e-mail, cu oferta atașată ca PDF](images/vz001_04_trimitere_oferta_la_client.png)

Oferta trece în starea **Ofertă trimisă**.

Acest pas este opțional. Puteți confirma oferta fără să o trimiteți.

## 4. Confirmați comanda

- Apăsați **Confirmă** după ce clientul acceptă oferta.

Oferta trece în starea **Comandă de vânzare**. Odoo creează automat livrarea și afișează butonul **Livrare** în partea de sus a comenzii.

![Comanda de vânzare confirmată, cu butonul Livrare](images/vz001_05_confirmare_comanda_de_vanzare.png)

## 5. Validați livrarea

- Apăsați butonul **Livrare**. Odoo deschide livrarea, cu produsele comenzii.
- Verificați cantitățile.

![Livrarea creată din comandă, în starea Pregătit, cu butonul Validează](images/vz001_06_accesare_livrare.png)

- Apăsați **Validează**.

Livrarea trece în starea **Efectuat**. Odoo scade produsele din stoc.

![Livrarea validată, în starea Efectuat, cu butonul Tipărește](images/vz001_07_validare_livrare.png)

Pentru a tipări avizul, apăsați **Tipărește** pe livrarea validată.

Pentru a vedea din ce locație a plecat produsul, apăsați butonul **Mișcări**.

## 6. Creați factura

- Reveniți la comanda de vânzare.
- Apăsați **Crează factura**.
- Selectați **Factură normală**.

![Fereastra de creare a facturii, cu opțiunea Factură normală selectată](images/vz001_09_creare_factura_client.png)

- Apăsați **Creează ciornă**.

Odoo creează factura în starea **Ciornă**, cu liniile preluate din comandă.

## 7. Confirmați factura

- Verificați clientul, liniile și taxele.
- Apăsați **Confirmă**.

Factura trece în starea **Postat** și primește numărul definitiv.

![Factura de client confirmată, în starea Postat](images/vz001_10_confirmare_factura_client.png)

Pentru a vedea nota contabilă, deschideți pagina **Elemente jurnal** din factură.

![Pagina Elemente jurnal a facturii, cu liniile notei contabile](images/vz001_11_verificare_note_contabile.png)

## După confirmare

- **Trimite**: trimite factura clientului prin e-mail.
- **Tipăriți**: descarcă factura ca PDF.
- **Previzualizare**: arată factura așa cum o vede clientul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Crează factura** nu este evidențiat după confirmarea comenzii. | Produsul se facturează pe **Cantități livrate**. Validați întâi livrarea. |
| Stocul nu ajunge pentru toată comanda. | Urmați articolul [Comandă de vânzare - livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md). |
| Pagina **Elemente jurnal** nu apare în factură. | Cereți administratorului drepturi de contabilitate. |

**Proces:** VZ001
