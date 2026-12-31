# Gestionare contacte

În Odoo, un contact poate fi client, furnizor, angajat sau o adresă a unei firme. Acest articol arată cum creați un contact și cum îi adăugați adrese și persoane.

## Înainte de a începe

- Aveți nevoie de aplicația **Contacte** și de dreptul de a crea contacte.
- Verificați mai întâi în listă dacă firma există deja, ca să nu o creați de două ori.

## 1. Creați contactul

- Deschideți **Contacte → Contacte** și apăsați **Nou(ă)**.
- Selectați **Persoană** sau **Companie**.
- Completați numele. Numele este obligatoriu.
- Completați **Email** și **Telefon**.
- Dacă este nevoie, completați **Pagină web** și **Etichete**.

![Formular de contact nou, cu opțiunile Persoană și Companie, numele, câmpul TVA, adresa și pagina Contacte](images/con1_nou.png)

Pentru o persoană angajată a unei firme, selectați firma în câmpul **Companie**. La **Funcție** scrieți rolul persoanei.

## 2. Completați codul fiscal și adresa

- În **TVA**, introduceți codul fiscal. La o firmă plătitoare de TVA, scrieți codul cu prefixul **RO**. La o firmă neplătitoare, scrieți doar cifrele.
- În **NRC**, introduceți numărul de la registrul comerțului.
- Completați strada, **Localitate**, **Județ**, **Cod poștal** și **Țară**.

Pentru e-Factura, adresa are nevoie de stradă, localitate, județ și țară. La București, alegeți județul București și scrieți la **Localitate** sectorul, în forma **Sector 3**.

![Fișa unei firme cu codul fiscal, numărul de registru, adresa și două contacte asociate](images/con2_firma.png)

### Preluarea datelor din ANAF

Dacă baza are modulul de completare din ANAF, scrieți CUI-ul în **TVA** sau în nume și alegeți sugestia. Odoo completează denumirea, adresa și numărul de la registrul comerțului.

La o firmă din România care are deja cod fiscal, pictograma **Actualizează din ANAF** de lângă **TVA** citește din nou datele.

Verificați datele preluate înainte de a emite documente.

## 3. Adăugați adrese și persoane

- În fișa firmei, pagina **Contacte**, apăsați **Adaugăți Contact**.
- Selectați tipul: **Contact**, **Factură**, **Livrare** sau **Altul**.
- Completați datele și apăsați **Salvează & Închide**.

| Tip | Când îl folosiți |
|---|---|
| **Contact** | O persoană din firmă. |
| **Factură** | Adresa pe care o folosiți pentru facturi. |
| **Livrare** | Adresa unde livrați marfa. |
| **Altul** | Orice altă adresă. |

![Fereastra de adresă nouă, cu tipul Livrare selectat și adresa preluată de la firmă](images/con3_adresa.png)

O adresă nouă pornește cu adresa firmei. Modificați adresa înainte de salvare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați creat contactul de două ori. | Vedeți articolul [Îmbinare contacte](imbinare-contacte.md). |
| Contactul nu mai este folosit. | Vedeți articolul [Arhivare contacte](arhivare-contacte.md). |
| Nu vedeți pagina **Contabilitate**. | Aveți nevoie de drept în facturare sau în contabilitate. |

Vedeți și [Datele comerciale și de facturare ale contactului](date-comerciale-contact.md) și [Datele personale și partenerul generic](date-personale-si-partener-generic.md).

**Proces:** CT001
