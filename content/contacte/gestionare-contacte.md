# Gestionare contacte

În Odoo, un contact poate fi client, furnizor, angajat sau o adresă a unei firme. Acest articol arată cum creați un contact și cum îi adăugați adrese și persoane.

## Înainte de a începe

- Aveți nevoie de aplicația **Contacte** și de dreptul de a crea contacte.
- Verificați mai întâi în listă dacă firma există deja, ca să nu o creați de două ori.

## 1. Creați contactul

- Deschideți **Contacte → Contacte** și apăsați **Nou(ă)**.
- Completați **Nume (companie sau persoană)**. Numele este obligatoriu.
- Completați **Email** și **Telefon**.
- Dacă este nevoie, completați **Funcție**, **Pagină web** și **Etichete**.

![Formular de contact nou, cu câmpurile pentru nume, adresă, cod fiscal și paginile din partea de jos](images/con_contact_nou.png)

### Firmă sau persoană

Formularul nu are un comutator între firmă și persoană. Odoo consideră firmă un contact care are cod fiscal în **TVA** și nu are **Angajator (companie)**. Restul contactelor sunt persoane.

:::{important}
O firmă fără cod fiscal apare la filtrul **Persoane**, nu la **Companii**. Completați codul fiscal la toate firmele.
:::

Pentru o persoană angajată a unei firme, selectați firma în câmpul **Angajator (companie)**.

## 2. Completați codul fiscal și adresa

- În **TVA**, introduceți codul fiscal. La o firmă plătitoare de TVA, scrieți codul cu prefixul **RO**. La o firmă neplătitoare, scrieți doar cifrele.
- În **NRC**, introduceți numărul de la registrul comerțului.
- Completați strada, **Localitate**, **Județ**, **Cod poștal** și **Țară**.

Pentru e-Factura, adresa are nevoie de stradă, localitate și județ. La București, localitatea este sectorul, de exemplu **Sector 3**.

![Fișa unei firme cu adresă, etichete și două contacte asociate](images/con_fisa_firma.png)

### Preluarea datelor din ANAF

Cu modulele de preluare din ANAF instalate, scrieți CUI-ul în **TVA** sau în nume și alegeți sugestia. Odoo completează denumirea, adresa și numărul de la registrul comerțului. Butonul de actualizare de lângă **TVA** reîncarcă datele unei firme din România.

Verificați datele preluate înainte de a emite documente.

## 3. Adăugați adrese și persoane

- În fișa firmei, pagina **Contacte**, apăsați **Adaugăți Contacte Asociate**.
- Selectați tipul: **Contact**, **Factură**, **Livrare** sau **Altul**.
- Completați datele și apăsați **Salvează & Închide**.

| Tip | Când îl folosiți |
|---|---|
| **Contact** | O persoană din firmă. |
| **Factură** | Adresa pe care o folosiți pentru facturi. |
| **Livrare** | Adresa unde livrați marfa. |
| **Altul** | Orice altă adresă. |

![Fereastra de adresă nouă, cu tipul Livrare selectat și adresa preluată de la firmă](images/con_adresa_noua.png)

O adresă nouă pornește cu adresa firmei. Modificați-o înainte de salvare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați creat deja contactul de două ori | Vedeți articolul [Îmbinare contacte](imbinare-contacte.md). |
| Contactul nu mai este folosit | Vedeți articolul [Arhivare contacte](arhivare-contacte.md). |
| Nu vedeți pagina **Facturare** | Aveți nevoie de drept în aplicația de facturare sau contabilitate. |

Vedeți și articolele [Datele comerciale și de facturare ale contactului](date-comerciale-contact.md) și [Datele personale și partenerul generic](date-personale-si-partener-generic.md).

**Proces:** CT001
