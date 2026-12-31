# Comandă de vânzare - servicii

Acest articol descrie vânzarea unui serviciu printr-o comandă de vânzare, la preț stabilit. Serviciul nu are stoc, deci comanda nu are livrare.

Fluxul folosește aplicațiile **Vânzări** și **Contabilitate**. Pașii comuni cu produsele sunt descriși în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

- Serviciul are **Tip produs** setat pe **Service**.
- Serviciul are **Politică de facturare** setată pe **Cantități comandate** sau pe **Cantități livrate**.
- Câmpul **Taxe pe vânzări** conține taxa pentru servicii.
- Câmpul **Categorie** conține categoria de servicii.

## 1. Configurați serviciul

- Deschideți **Vânzări → Produse → Produse**.
- Apăsați **Nou(ă)** sau deschideți serviciul existent.
- În pagina **Informații generale**, selectați **Service** la **Tip produs**.
- Selectați **Cantități comandate** în câmpul **Politică de facturare**.
- Completați **Preț vânzare**, **Taxe pe vânzări** și **Categorie**.

Taxa propusă la un produs nou poate fi cea pentru bunuri, de exemplu **21% G**. Înlocuiți-o cu taxa pentru servicii, de exemplu **21% S**.

Câmpul **Creează la comandă** rămâne pe **Nimic**. Celelalte valori ale câmpului au nevoie de aplicația **Proiect**.

![Fișa serviciului Consultanță implementare, cu tipul Service, politica Cantități comandate și taxa 21% S](images/vz003_01_configurare_produs_de_tip_serviciu.png)

### Ce politică de facturare alegeți

| Politică | Când o folosiți | Ce se întâmplă |
|---|---|---|
| **Cantități comandate** | Preț fix sau plată înainte de prestare. | Puteți factura imediat după confirmarea comenzii. |
| **Cantități livrate** | Prestare în etape, facturată pe măsură ce lucrați. | Completați manual coloana **Livrat**, apoi facturați. |

Dacă facturați înainte de prestare, TVA se datorează de la data facturii. Anunțați contabilul, deoarece venitul se înregistrează la prestare.

Pașii de mai jos folosesc politica **Cantități comandate**.

Cu aplicația **Proiect** instalată, câmpul se numește **Politica de facturare** și are alte valori:

- **Preplătit/Preț fix**, în loc de **Cantități comandate**;
- **Bazat pe livrare (manual)**, în loc de **Cantități livrate**;
- **Bazat pe fișe de pontaj**, dacă este instalată și aplicația **Foi de pontaj**.

## 2. Deschideți lista de oferte

- Deschideți aplicația **Vânzări**.
- Apăsați **Nou(ă)**.

![Lista de oferte din aplicația Vânzări, cu butonul Nou(ă)](images/vz003_02_accesare_modul_vanzari.png)

## 3. Creați oferta

- Selectați clientul în câmpul **Client**.
- Apăsați **Adaugă linie**.
- Scrieți codul sau numele serviciului în coloana **Descriere** și selectați serviciul.
- Completați coloana **Cantitate**, de exemplu 10.

Odoo completează prețul și taxa din fișa serviciului.

![Oferta cu 10 unități de Consultanță implementare și taxa 21% S](images/vz003_03_creare_oferta_de_vanzare.png)

Puteți trimite oferta clientului cu butonul **Trimite**, ca la produse. Pasul este opțional.

## 4. Confirmați comanda

- Apăsați **Confirmă** după ce clientul acceptă oferta.

Oferta trece în starea **Comandă de vânzare**. Odoo nu creează livrare, deci butonul **Livrare** nu apare.

Pe linie apar coloanele **Livrat** și **Facturat**, ambele cu valoarea 0.

![Comanda confirmată, fără butonul Livrare, cu coloanele Livrat și Facturat](images/vz003_04_confirmare_comanda_de_vanzare.png)

## 5. Creați factura

- Apăsați **Crează factura**.
- Selectați **Factură normală**.
- Apăsați **Creează ciornă**.

![Fereastra de creare a facturii, cu opțiunea Factură normală selectată](images/vz003_05_creare_factura_de_servicii.png)

Odoo creează factura în starea **Ciornă**, cu toată cantitatea comandată.

## 6. Confirmați factura

- Verificați clientul, serviciul, cantitatea și taxa.
- Verificați coloana **Cont** de pe linie: trebuie să fie contul de venituri din servicii, nu cel de mărfuri.

Contul se stabilește pe categoria serviciului sau pe produs.

- Apăsați **Confirmă**.

Factura trece în starea **Postat** și primește numărul definitiv.

![Factura de client pentru serviciu, în starea Postat](images/vz003_06_confirmare_factura_client.png)

## 7. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din factură.
- Verificați conturile și sumele împreună cu contabilul.

![Pagina Elemente jurnal a facturii de servicii](images/vz003_07_verificare_note_contabile.png)

## Dacă facturați pe cantități livrate

După confirmarea comenzii, butonul **Crează factura** nu este evidențiat. În acest moment el servește pentru o factură de avans.

- Completați coloana **Livrat** cu cantitatea prestată, de exemplu 4 din 10.
- Salvați comanda. Odoo evidențiază butonul **Crează factura**.
- Apăsați **Crează factura** și selectați **Factură normală**.

Odoo facturează doar cantitatea livrată și nefacturată. Repetați pașii la fiecare etapă de prestare.

## Factură fără comandă de vânzare

Puteți factura un serviciu și fără comandă.

- Deschideți aplicația de facturare, numită **Facturare** sau **Contabilitate**.
- Deschideți **Clienți → Facturi** și apăsați **Nou(ă)**.
- Completați factura și apăsați **Confirmă**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comanda are și bunuri, și servicii. | Livrați bunurile ca în articolul de livrare. Serviciile nu apar în livrare. |
| Factura normală nu se poate crea după confirmare. | Serviciul se facturează pe **Cantități livrate**. Completați coloana **Livrat**. |
| Factura propune taxa pentru bunuri. | Corectați **Taxe pe vânzări** în fișa serviciului și verificați comenzile deschise. |
| Vreți facturare pe orele pontate. | Aveți nevoie de aplicațiile **Proiect** și **Foi de pontaj**. În fișa serviciului, selectați **Bazat pe fișe de pontaj**. Orele pontate completează singure coloana **Livrat**, apoi creați factura. |

**Proces:** VZ003
