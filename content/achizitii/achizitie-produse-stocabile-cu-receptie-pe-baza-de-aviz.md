# Achiziție produse stocabile cu recepție pe bază de aviz

Uneori marfa ajunge doar cu aviz de însoțire, iar factura vine mai târziu. Recepționați marfa cu bifa de aviz, apoi înregistrați factura când o primiți.

La recepție, Odoo înregistrează marfa în contul de stoc și datoria în **408 Furnizori - facturi nesosite**. La factură, datoria trece din 408 în **Furnizori**.

## Înainte de a începe

- Firma folosește localizarea contabilă românească cu recepție pe bază de aviz.
- Contul 408 este completat în setări, de către contabil.
- Produsele sunt stocabile și au o categorie cu evaluare perpetuă.
- Comanda de achiziție este confirmată. Pașii sunt în articolul [Achiziție integrală produse stocabile](achizitie-integrala-produse-stocabile.md).

## 1. Deschideți recepția

- Pe comanda de achiziție, apăsați **Primire** sau butonul inteligent **Recepție**.

## 2. Bifați recepția pe aviz

- Bifați **Recepție pe aviz**. La unele instalări, bifa se numește **Aviz**.
- În câmpul **Document sursă**, scrieți numărul avizului furnizorului.

![Recepția cu bifa Recepție pe aviz și numărul avizului](images/ac003_01_receptie_pe_aviz.png)

## 3. Validați recepția

- Verificați cantitățile primite față de aviz.
- Apăsați **Validează**.

Odoo adaugă marfa în stoc și generează nota contabilă de recepție: stoc (de exemplu **371 Mărfuri**) = **408**. Nota apare în jurnalul de stoc, cu numărul recepției în **Referință**.

În exemplu, 8 scaune și 4 mese dau două note: 1.600 lei și 1.800 lei.

![Nota recepției pe aviz, cu 371 debit și 408 credit](images/ac003_04_nota_receptie.png)

## 4. Tipăriți NIR-ul

- Pe recepție, deschideți meniul de acțiuni (rotița) și selectați **Tipăriți → Recepție (NIR)**.

![Meniul de acțiuni al recepției, cu rapoartele de tipărit](images/ac003_02_meniu_tiparire.png)

Documentul arată furnizorul, numărul avizului, produsele, cantitățile și valorile. Semnează comisia de recepție și gestionarul.

![NIR cu produsele recepționate pe aviz](images/ac003_03_nir.png)

## 5. Creați factura când o primiți

- Creați factura din comandă, ca în articolul [Achiziție integrală produse stocabile](achizitie-integrala-produse-stocabile.md).
- Completați **Data facturii** și **Referință factură**.
- Apăsați **Confirmă**.

## 6. Verificați nota contabilă a facturii

- Deschideți pagina **Elemente jurnal**.

Contul **408** se închide pentru marfa facturată, TVA-ul intră pe **TVA deductibilă**, iar totalul intră pe **Furnizori**. Marfa nu mai intră a doua oară în stoc.

În exemplu: **408** debit 3.400 lei, **4426** debit 714 lei și **401** credit 4.114 lei.

![Elementele de jurnal ale facturii, cu linii pe contul 408](images/ac003_05_factura_408.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Prețul din factură diferă de cel din comandă. | Corectați **Preț** în factură. Odoo închide 408 și pune diferența pe contul de stoc. Dacă marfa este deja vândută, anunțați contabilul. |
| Ați validat recepția fără bifă. | Nu apare nota pe 408. Dacă factura nu vine în aceeași lună, contabilul înregistrează marfa pe 408. Spuneți-i numărul recepției și valoarea. |
| Toate recepțiile vin pe aviz. | Cereți administratorului să activeze recepția fără factură pe companie sau pe tipul de operație. |
| Factura vine după închiderea lunii recepției. | Nu modificați recepția. TVA-ul se deduce pe baza facturii, nu a avizului. Contabilul stabilește luna deducerii. |
| Returnați marfa primită pe aviz. | Porniți returul din recepție, cu butonul **Retur**. Odoo stornează singur nota pe **408**, fără bifă pe retur. Vedeți articolul [Retur de produse stocabile](retur-de-produse-stocabile.md). |

**Proces:** AC003
