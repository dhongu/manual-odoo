# Gestionare produse tehnicieni

Tehnicienii adaugă produsele folosite direct din sarcină. Odoo le ia din depozitul tehnicianului și le adaugă pe comanda de vânzare.

## Înainte de a începe

- Aplicațiile **Munca de teren**, **Inventar** și **Vânzări** sunt instalate.
- Produsele sunt de tip **Bunuri**, cu urmărirea stocului activată.
- Fiecare vehicul are un depozit propriu, creat în **Inventar → Configurare → Depozite**.
- Depozitul vehiculului are stoc, adus prin transfer din depozitul central. Pentru transport, întocmiți avizul de însoțire a mărfii, cu mențiunea „Fără factură”.

## 1. Activați produsele în sarcini

- Deschideți **Munca de teren → Configurare → Setări**.
- Bifați **Facturare timp și materiale** și salvați.

![Setările Munca de teren, cu opțiunea Facturare timp și materiale încadrată](images/tpr_01_setari.png)

## 2. Stabiliți depozitul tehnicianului

Tehnicianul face acest pas din contul lui.

- Apăsați pe inițiala numelui, din dreapta sus, și selectați **Preferințele mele**.
- La **Depozit implicit**, alegeți depozitul vehiculului.
- Apăsați **Actualizați preferințele**.

![Fereastra de preferințe, cu depozitul implicit și butonul de actualizare încadrate](images/tpr_02_preferinte_depozit.png)

Câmpul apare numai dacă există cel puțin două depozite.

## 3. Adăugați produsele în sarcină

- Deschideți sarcina și apăsați **Produse**.

![Sarcina de teren, cu butonul Produse încadrat](images/tpr_03_buton_produse.png)

La **În stoc**, catalogul arată cantitatea din depozit.

- Căutați produsul și apăsați **Adăugare**.

![Catalogul de produse, cu stocul și butonul Adăugare încadrat](images/tpr_04_catalog.png)

- Stabiliți cantitatea cu **-**, **+** sau scrieți numărul.
- Apăsați **Înapoi la sarcină**.

![Produs cu cantitatea 2 și butonul Înapoi la sarcină încadrate](images/tpr_05_cantitate.png)

:::{warning}
Produsele le adaugă tehnicianul, din contul lui. Altfel Odoo poate lua stocul din alt depozit.
:::

## 4. Verificați scăderea stocului

La **Marchează ca efectuat**, Odoo validează livrarea din depozit. Până atunci, produsul nu este scăzut din stoc.

- Pe comanda de vânzare, apăsați **Livrare**.

![Comanda de vânzare, cu butonul Livrare încadrat](images/tpr_06_comanda_livrare.png)

- Verificați **Locația sursă** și starea **Efectuat**.

![Livrarea efectuată, cu locația sursă și starea încadrate](images/tpr_07_livrare_efectuata.png)

La descărcarea mărfurilor, Odoo generează nota contabilă **607 = 371**, la cost. Nota apare și când piesa nu se facturează. Dacă piesa este ținută la materiale (302), nota este **602 = 302**. Stabiliți conturile cu contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Tehnicianul nu are depozit implicit. | Stabiliți-l înainte de a adăuga produse. |
| Produsul nu trebuie livrat. | Reduceți cantitatea la 0 înainte de **Marchează ca efectuat**. |
| Ați finalizat cu o cantitate greșită. | Faceți un retur din livrare. Dacă factura este deja emisă, este necesară și o factură de corecție. |

**Proces:** FS002
