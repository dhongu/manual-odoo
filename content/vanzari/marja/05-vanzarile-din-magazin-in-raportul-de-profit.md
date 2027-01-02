# Vânzările din magazin în raportul de profit

Raportul de profit citește facturile, deci nu vede bonurile fără factură. Această funcție adaugă bonurile de casă nefacturate.

## Înainte de a începe

- Funcția se instalează la cerere, pentru că schimbă cifrele raportului.
- Pentru raport, aveți nevoie de rolul **Administrator** pe Vânzări.

## 1. Vindeți la casă

- Vindeți și încasați ca de obicei.

Bonul plătit, fără factură, intră singur în raport, câte o linie pentru fiecare produs. Un bon facturat apare doar prin factura lui, deci nu se numără de două ori.

![Bon de casă plătit, fără factură, cu marja în totaluri](../images/mrj_pos_01_bon_pos_nefacturat.png)

## 2. Citiți raportul

- Deschideți **Vânzări → Raportare → Raport analiză profit**.
- Dacă produsele nu au stoc urmărit, scoateți filtrul **Produse stocabile**.
- Grupați pe **Jurnal**, apoi pe produs.

Bonurile apar sub jurnalul de închidere al casei. Facturile apar sub jurnalul lor.

![Raport de profit grupat pe jurnal și produs, cu facturile și casa separate](../images/mrj_pos_02_raport_profit_pe_jurnal.png)

:::{note}
La produsele cu FIFO sau cost mediu, costul bonului este provizoriu cât sesiunea de casă este deschisă. Raportul arată costul curent al produsului. După închidere, Odoo pune costul calculat de casă.
:::

## 3. Vedeți doar vânzările de la casă

- Treceți pe listă.
- Scoateți gruparea, filtrul de dată și filtrul **Produse stocabile**.
- Selectați filtrul **Vânzări POS**.

Coloana **Comandă POS** arată bonul fiecărui rând. Retururile au cantitate și valori negative. Filtrul **Facturi** arată doar liniile de factură.

![Lista raportului cu filtrul Vânzări POS și bonurile în coloana Comandă POS](../images/mrj_pos_03_vanzari_pos_in_raport.png)

## 4. Facturați un retur de bon

:::{important}
Nu înregistrați returul pe casa de marcat fiscală. Verificați cu administratorul că Odoo nu trimite bonul de retur la aparat. Acest articol descrie doar returul făcut în Odoo.
:::

La returul mărfii vândute cu bon fiscal, întocmiți dosarul de retur:

- nota de recepție, pe baza bonului inițial;
- dispoziția de plată către casierie;
- factura de retur pe numele clientului.

Pentru nota de credit, faceți pașii următori:

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și deschideți bonul inițial.
- Apăsați **Returnare produse** și alegeți clientul pe retur.
- Încasați returul cu **Plată**, apoi apăsați **Factură**.

Odoo creează o notă de credit fără factură de stornat. Funcția îi dă costul vânzării inițiale, din retur. Astfel, returul nu apare ca pierdere egală cu toată valoarea lui.

![Lista raportului cu filtrul Facturi: nota de credit a returului, cu cost negativ](../images/mrj_pos_04_nota_credit_retur_pos.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul nu apare în raport | Verificați că este plătit și fără factură. |
| Retur facturat cu cost 0 | Închideți sesiunea. Apoi rulați **Actualizare preț achiziție** cu **Preț din livrare**. |
| Retur facturat înainte de această funcție | Recalculați liniile cu același asistent. |
| Vânzare după miezul nopții apare în altă zi | Setați fusul orar în preferințele casierului. |
| Încercați să modificați un rând de bon | Odoo refuză. Rândurile sunt doar pentru citire. |
