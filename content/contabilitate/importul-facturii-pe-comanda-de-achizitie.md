# Importul facturii pe comanda de achiziție

Dacă firma folosește această funcție, Odoo completează comanda de achiziție din fișierul XML al facturii. Citiți întâi [Facturi din SPV și comanda de achiziție](facturi-furnizori-spv-comanda-de-achizitie.md).

## Înainte de a începe

- Mesajul are completat câmpul **Partener**.
- Deschideți mesajul în formularul complet.

## 1. Porniți importul

- Apăsați **Găsește Comanda** sau **Creează Comanda**.

Dacă identifică toate liniile după cod sau cod de bare și totalul corespunde, Odoo importă direct. Afișează notificarea **Factură importată**. Altfel deschide fereastra **Import factură**.

Pe o comandă care are deja linii, Odoo caută produsele numai între liniile comenzii. Un produs din factură care lipsește din comandă apare **Negăsit**, chiar dacă există în Odoo.

:::{warning}
Importul schimbă cantitatea și prețul din comandă după factură, chiar și pe o comandă confirmată. Totalul corespunde după schimbare, deci importul direct nu vă întreabă. Comparați comanda cu factura și citiți istoricul comenzii.
:::

## 2. Verificați previzualizarea

- Apăsați **Previzualizare**, dacă fereastra nu arată încă liniile.

| Culoare | Coloana **Tip potrivire** | Ce faceți |
|---|---|---|
| Verde | **După cod furnizor** sau **După cod de bare** | Verificați cantitatea și prețul. |
| Galben | **După nume** | Verificați produsul. |
| Roșu | **Negăsit** | Selectați un produs sau o acțiune. |

![Previzualizarea importului, cu linii verzi, galbene și roșii](images/fsp_16_import_factura.png)

- Pentru o linie roșie, căutați produsul în Odoo și selectați-l în **Produs**.
- Dacă produsul nu există, selectați în **Acțiune** **Creează produs nou** sau **Ignoră**.
- Apăsați **Importă**.

Produsele care lipseau din comandă se adaugă ca linii noi, chiar dacă avertismentul din fereastră spune altceva. Linia cu **Ignoră** nu ajunge pe comandă. Fereastra arată rezultatul: diferențele de total, produsele create și liniile neasociate.

:::{important}
Linia ignorată lipsește și din factura furnizor creată prin import. Adăugați-o pe factura ciornă, cu contul și taxa potrivite.
:::

Un produs nou nu are categorie și nici cod intern. Completați-le și verificați politica de facturare.

## 3. Factura furnizor

Importul creează factura furnizor dacă există ceva de facturat. Dacă fișierul are numărul facturii, Odoo creează factura și fără bifa **Creează o factură de furnizor**.

| Starea comenzii | Rezultat |
|---|---|
| Neconfirmată | Liniile se completează. Factura nu se creează. |
| Confirmată, marfă nerecepționată | Pentru produsele facturate la cantitatea primită, factura nu se creează. |
| Confirmată, marfă recepționată | Odoo creează factura ciornă. |

- Pentru o comandă nouă, apăsați **Confirmă comanda**, apoi **Primire** și **Validează**.
- Creați factura din mesaj sau, pe comandă, cu **Import factură**, apoi **Previzualizare** și **Importă**.
- Pe factura ciornă, comparați totalul și TVA-ul cu factura furnizorului.
- Verificați **Cont**, **Taxe** și **Dată contabilă**, apoi apăsați **Confirmă**.
- După confirmarea facturii, apăsați **Găsește factură** pe mesaj.

Factura creată prin import nu apare pe mesaj până nu o confirmați sau nu apăsați **Găsește factură**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați închis fereastra fără import. | Deschideți comanda și apăsați **Import factură**. |
| Factura creată din mesaj înainte de recepție nu are butonul **Achiziții**. | Validați recepția, apoi legați factura cu **Potrivire achiziții**. Vedeți [Facturi din SPV și comanda de achiziție](facturi-furnizori-spv-comanda-de-achizitie.md). |
| Factura are altă cantitate decât documentul furnizorului. | Nu confirmați factura până nu lămuriți diferența. Cantitatea vine din recepție. Dacă recepția este greșită, corectați-o. Dacă ați primit altă cantitate decât cea facturată, anunțați furnizorul și contabilul. |
| Comanda are activitatea **Import SPV necesită verificare**. | Verificați liniile și totalul, apoi marcați activitatea ca efectuată. Nu se închide singură. |

**Proces:** CB003
