# Adăugare și publicare produse

Adăugați produse direct de pe site sau din lista de produse a magazinului. Un produs apare pentru clienți numai după publicare.

Documentația Odoo: [produse în magazinul online](https://www.odoo.com/documentation/19.0/ro/applications/websites/ecommerce/products.html).

## Înainte de a începe

- Aplicațiile **Pagină web** și **eCommerce** sunt instalate.
- Aveți drepturi de administrator de site și de produse.

## 1. Creați un produs de pe site

- Deschideți magazinul în aplicația **Pagină web**.
- Apăsați **Nou(ă)** și selectați **Produs**.

![Meniul Nou(ă) deschis în magazin, cu opțiunea Produs](images/pub1_nou_produs.png)

## 2. Completați detaliile

- La **Nume produs**, completați numele.
- La **Preț vânzare**, introduceți prețul.
- Verificați **Taxe pe vânzări**.
- Opțional, adăugați o imagine și selectați **Categorie website**.
- Apăsați **Salvează**.

![Fereastra Produs nou, cu numele, prețul, taxa și butonul Salvează](images/pub2_detalii.png)

Odoo deschide pagina produsului.

## 3. Publicați produsul

Produsul nou este nepublicat.

- Apăsați comutatorul de lângă **Nepublicat**. Eticheta devine **Publicat**.

![Pagina produsului, cu comutatorul de publicare din bara de sus](images/pub3_publicare.png)

Verificați pe site cum apare prețul. Setarea **Afișează prețurile produselor** din **Pagină web → Configurare → Setări** are două valori:

- **Fără taxe**: un preț de 180 lei apare ca 180,00 lei;
- **Taxe incluse**: același preț apare cu TVA.

:::{important}
Pentru vânzările către persoane fizice, afișați prețurile cu toate taxele incluse. Afișați și costul livrării înainte de trimiterea comenzii.
:::

## 4. Adăugați imagini

- Pe pagina produsului, apăsați **Produs** din bara de sus. Odoo deschide fișa produsului.
- Prima imagine se încarcă din pictograma cu aparat foto a fișei.
- Pentru imagini suplimentare, deschideți pagina **Vânzări**.
- La **Media eCommerce**, apăsați **Adăugați media**.

![Fișa produsului, pagina Vânzări, cu butonul Adăugați media](images/pub4_media.png)

- Apăsați **Încarcă o imagine** și alegeți fișierul.
- Apăsați **Adaugă**.

![Fereastra de selectare media, cu butoanele Încarcă o imagine și Adaugă](images/pub5_alege_imagine.png)

- Verificați pe site că imaginile apar lângă cea principală.

![Pagina publicată a produsului, cu două imagini](images/pub6_pe_site.png)

## 5. Creați un produs din lista magazinului

- Deschideți **Pagină web → eCommerce → Produse**.
- Apăsați **Nou(ă)**, completați fișa și salvați.

![Lista de produse a magazinului, cu butonul Nou(ă) și filtrul Publicat](images/pub7_backend.png)

Lista se deschide cu filtrul **Publicat**, deci un produs nepublicat nu apare în ea. Ștergeți filtrul ca să vedeți toate produsele.

## 6. Publicați produsul creat din listă

- Pe fișa produsului, apăsați **Mergi la Pagină web**.

![Fișa produsului nepublicat, cu butonul Mergi la Pagină web](images/pub8_nepublicat.png)

- Pe pagina de site, apăsați comutatorul de lângă **Nepublicat**.

Puteți publica și din fișă: în pagina **Vânzări**, activați **Este Publicat**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul nu vede produsul. | Verificați că eticheta din bara de sus arată **Publicat**. |
| Vreți să ascundeți un produs. | Apăsați din nou comutatorul de publicare. |

**Proces:** WB002
