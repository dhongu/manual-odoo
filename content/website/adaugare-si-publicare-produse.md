# Adăugare și publicare produse

Adăugați produse direct de pe site sau din lista de produse a magazinului. Un produs apare pentru clienți numai după publicare.

Documentația Odoo: [produse în magazinul online](https://www.odoo.com/documentation/20.0/ro/applications/websites/ecommerce/products.html).

## Înainte de a începe

- Aplicațiile **Pagină web** și **eCommerce** sunt instalate.
- Aveți drepturi de administrator de site și de produse.

## 1. Creați un produs de pe site

- Deschideți magazinul în aplicația **Pagină web**.
- Apăsați **Nou(ă)** și selectați **Produs**.

![Meniul Nou(ă) deschis în magazin, cu opțiunea Produs](images/pub_01_nou_produs.png)

## 2. Completați detaliile

- Completați numele produsului.
- La **Preț vânzare**, introduceți prețul.
- Verificați **Taxe pe vânzări**.
- Opțional, adăugați o imagine și selectați **Categorie website**.
- Apăsați **Salvează**.

![Fereastra Produs nou, cu numele, prețul, taxa și butonul Salvează](images/pub_02_detalii.png)

Odoo deschide pagina produsului în editor. Apăsați **Salvează** în editor, chiar dacă nu modificați pagina.

## 3. Publicați produsul

Produsul nou este nepublicat.

- Apăsați comutatorul de lângă **Nepublicat**. Eticheta devine **Publicat**.

![Pagina produsului, cu comutatorul de publicare din bara de sus](images/pub_03_publicare.png)

Pe site, prețul poate include TVA, după configurarea magazinului. În exemplu, 180 lei plus TVA 21% apar ca 217,80 lei.

## 4. Adăugați imagini

- Pe pagina produsului, apăsați **Produs** din bara de sus. Odoo deschide fișa produsului.
- Deschideți pagina **eCommerce**.
- La **Media**, apăsați **Adăugați media**.

![Fișa produsului, pagina eCommerce, cu butonul Adăugați media](images/pub_04_media.png)

- Apăsați **Încarcă o imagine** și alegeți fișierul.
- Apăsați **Adaugă**.

![Fereastra de selectare media, cu butoanele Încarcă o imagine și Adaugă](images/pub_05_alege_imagine.png)

- Verificați pe site că imaginile apar lângă cea principală.

![Pagina publicată a produsului, cu două imagini](images/pub_06_pe_site.png)

## 5. Creați un produs din lista magazinului

- Deschideți **Pagină web → eCommerce → Produse**.
- Apăsați **Nou(ă)**, completați fișa și salvați.

![Lista de produse a magazinului, cu butonul Nou(ă)](images/pub_07_backend.png)

Lista se deschide cu filtrul **Publicat**, deci un produs nepublicat nu apare în ea. Ștergeți filtrul ca să vedeți toate produsele.

## 6. Publicați produsul creat din listă

- Pe fișa produsului, apăsați **Mergi la Pagină web**.

Puteți publica și din fișă: în pagina **eCommerce**, activați comutatorul **Publicat**.

![Fișa produsului nepublicat, cu butonul Mergi la Pagină web și comutatorul Publicat](images/pub_08_nepublicat.png)

- Pe pagina de site, apăsați comutatorul de lângă **Nepublicat**.

![Pagina de site a produsului nepublicat, cu comutatorul de publicare](images/pub_09_comutator.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul nu vede produsul. | Verificați că eticheta din bara de sus arată **Publicat**. |
| Vreți să publicați produsul mai târziu. | În pagina **eCommerce** a fișei, completați **Publică la**. |
| Vreți să ascundeți un produs. | Apăsați din nou comutatorul de publicare. |

**Proces:** WB002
