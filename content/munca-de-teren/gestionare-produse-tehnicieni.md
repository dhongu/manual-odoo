# Gestionare produse tehnicieni

Pe Odoo 20, munca de teren se face din aplicația **Planificare** (setarea **Munca de teren**). Tehnicienii adaugă produsele folosite direct din intervenție.

Odoo ia produsele din depozitul tehnicianului și le adaugă pe comanda de vânzare, deci și pe factură.

## Înainte de a începe

- Aplicațiile **Planificare**, **Inventar** și **Vânzări** sunt instalate.
- Produsele sunt de tip **Bunuri**, cu **Urmărește stocul** activat.
- Fiecare vehicul are un depozit propriu, creat în **Inventar → Configurare → Depozite**, cu nume unic și nume scurt.
- Depozitul vehiculului are stoc, adus prin transfer din depozitul central. Pentru transport, întocmiți avizul de însoțire a mărfii, cu mențiunea „Fără factură”.

## 1. Atribuiți depozitul tehnicianului

- Deschideți **Planificare → Configurare → Setări**.
- La **Stoc pe vehicul**, apăsați **Configurează depozitele vehiculelor**.

![Setările Planificare, cu legătura spre depozitele vehiculelor](images/tpr_01_setari_stoc_pe_vehicul.png)

- Apăsați **Nou(ă)**.
- În **Depozit (vehicul)**, selectați depozitul. În **Atribuit lui**, selectați tehnicianul.

Un tehnician poate avea un singur vehicul în aceeași firmă.

![Lista Depozite vehicule cu vehiculul și tehnicianul atribuit](images/tpr_02_depozite_vehicule.png)

Odoo completează automat **Depozit implicit** în preferințele tehnicianului. Tehnicianul îl vede în **Preferințele mele**.

![Preferințele tehnicianului, cu depozitul implicit](images/tpr_09_preferinte_depozit.png)

## 2. Adăugați produsele în intervenție

Butonul apare după ce intervenția a fost pornită (starea **În desfășurare**) sau finalizată.

- Deschideți intervenția și apăsați **Produse**.

![Intervenție în desfășurare cu butonul Produse](images/tpr_03_buton_produse.png)

Catalogul arată toate produsele, cu cantitatea disponibilă în depozitul dumneavoastră la **În stoc**.

- Apăsați **Adaugă** pe produs.

![Catalogul de produse, cu stocul din vehicul și butonul Adaugă](images/tpr_04_catalog.png)

- Stabiliți cantitatea cu **-**, **+** sau scrieți numărul.
- Apăsați **Înapoi la schimb**.

![Produs cu cantitatea 3 și butonul Înapoi la schimb](images/tpr_05_cantitate.png)

:::{important}
Odoo ia stocul din depozitul utilizatorului care adaugă produsul. Produsele se adaugă de către tehnician, nu de altă persoană.
:::

## 3. Verificați scăderea stocului

La **Completat**, Odoo validează livrarea din depozitul vehiculului. Până atunci, produsul este doar rezervat.

- Pe comanda de vânzare, apăsați **Livrare**.

![Comanda de vânzare cu butonul Livrare](images/tpr_06_comanda_livrare.png)

- Verificați **Locația sursă** (depozitul vehiculului) și starea **Efectuat**.

![Livrarea efectuată din locația vehiculului](images/tpr_07_livrare_efectuata.png)

- Deschideți fișa produsului și apăsați cantitatea în stoc.

![Stocul produsului pe locații, cu 12 bucăți în vehicul](images/tpr_08_stoc_pe_locatie.png)

La descărcarea mărfurilor, Odoo generează nota contabilă **607 = 371**, la cost. Nota apare și când piesa nu se facturează. Stabiliți conturile cu contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Tehnicianul nu are vehicul atribuit. | Odoo folosește depozitul implicit al utilizatorului. Atribuiți un depozit vehicul. |
| Produsul nu trebuie livrat. | Reduceți cantitatea la 0 înainte de **Completat**. |
| Ați finalizat cu o cantitate greșită. | Faceți un retur din livrare. |

**Proces:** FS002
