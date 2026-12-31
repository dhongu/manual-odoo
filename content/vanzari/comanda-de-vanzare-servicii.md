# Comandă de vânzare - servicii

Acest articol descrie vânzarea unui serviciu printr-o comandă de vânzare, la preț stabilit. Serviciul nu are stoc, deci comanda nu are livrare.

Fluxul folosește aplicațiile **Vânzări** și **Contabilitate**. Pașii comuni cu produsele sunt în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

- Serviciul are **Tip produs** pe **Serviciu**.
- Serviciul are **Politică de facturare** pe **Cantități comandate** sau pe **Cantități livrate**.
- Câmpul **Taxe pe vânzări** conține taxa pentru servicii.
- Contul de venit al serviciului este cel de servicii, de exemplu 704. Contul se stabilește pe categorie sau pe produs.

## 1. Configurați serviciul

- Deschideți **Vânzări → Produse → Produse**.
- Apăsați **Nou(ă)** sau deschideți serviciul existent.
- În pagina **Informații generale**, selectați **Serviciu** la **Tip produs**.
- Selectați **Politică de facturare**.
- Completați **Preț vânzare**, **Taxe pe vânzări** și **Categorie**.

Taxa propusă la un produs nou poate fi cea pentru bunuri, **21% G**. Înlocuiți-o cu taxa pentru servicii, **21% S**.

![Fișa serviciului, cu tipul Serviciu, politica de facturare, taxa 21% S și categoria încadrate](images/vz003_01_produs.png)

| Politică | Când o folosiți | Ce se întâmplă |
|---|---|---|
| **Cantități comandate** | Preț fix sau plată înainte de prestare. | Puteți factura imediat după confirmarea comenzii. |
| **Cantități livrate** | Prestare în etape. | Completați coloana **Livrat**, apoi facturați. |

Dacă facturați înainte de prestare, TVA se datorează de la data facturii, iar venitul se înregistrează la prestare. Contabilul folosește contul 472 sau 419, nu direct 704.

Dacă firma aplică TVA la încasare, taxa devine exigibilă la încasare.

Cu aplicația **Proiect** instalată, câmpul oferă și alte variante, de exemplu facturarea pe fișele de pontaj.

## 2. Creați oferta și confirmați comanda

- În aplicația **Vânzări**, apăsați **Nou(ă)** și selectați clientul.
- Apăsați **Adăugați un produs**, selectați serviciul și completați **Cantitate**, de exemplu 10.
- Apăsați **Confirmă** după ce clientul acceptă oferta.

Odoo completează prețul și taxa din fișa serviciului. Puteți trimite oferta cu **Trimite** înainte de confirmare.

![Oferta cu 10 unități de consultanță, cu linia și butonul Confirmă încadrate](images/vz003_02_oferta.png)

Oferta trece în starea **Comandă de vânzare**. Odoo nu creează livrare. Pe linie apar coloanele **Livrat** și **Facturat**.

![Comanda confirmată, fără butonul Livrare, cu butonul Crează factura încadrat](images/vz003_03_confirmata.png)

## 3. Creați și confirmați factura

- Apăsați **Crează factura**, selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați serviciul, cantitatea, taxa și coloana **Cont**.
- Apăsați **Confirmă**.

![Factura de client pentru serviciu, în starea Postat, cu linia încadrată](images/vz003_04_factura.png)

Factura trece în starea **Postat** și primește numărul definitiv.

## 4. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din factură.

![Pagina Elemente jurnal a facturii de servicii, cu liniile notei încadrate](images/vz003_05_nota.png)

| Cont | Debit | Credit |
|---|---|---|
| 411100 Clienți | 3.630,00 | |
| 704000 Venituri din servicii prestate | | 3.000,00 |
| 442700 TVA colectată | | 630,00 |

Nota din exemplu este corectă dacă serviciul este prestat la data facturii.

## Dacă facturați pe cantități livrate

După confirmare, coloana **Livrat** are valoarea 0.

- Completați coloana **Livrat** cu cantitatea prestată, de exemplu 4 din 10.
- Salvați comanda. Apoi apăsați **Crează factura** și selectați **Factură normală**.

![Comanda cu 4 unități în coloana Livrat și butonul Crează factura încadrate](images/vz003_06_livrat.png)

Odoo facturează doar cantitatea livrată și nefacturată. Repetați pașii la fiecare etapă de prestare.

## Factură fără comandă de vânzare

Puteți factura un serviciu și fără comandă. În **Contabilitate**, deschideți **Clienți → Facturi**, apăsați **Nou(ă)**, completați factura și apăsați **Confirmă**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comanda are și bunuri, și servicii. | Livrați bunurile. Serviciile nu apar în livrare. |
| Factura normală nu se poate crea după confirmare. | Serviciul se facturează pe **Cantități livrate**. Completați coloana **Livrat**. |
| Factura propune taxa pentru bunuri. | Corectați **Taxe pe vânzări** în fișa serviciului și verificați comenzile deschise. |

**Proces:** VZ003
