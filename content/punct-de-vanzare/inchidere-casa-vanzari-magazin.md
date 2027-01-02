# Închiderea casei: vânzările din magazin

Dacă magazinul vinde prin comenzi de vânzare, fără punct de vânzare, folosiți **Raport Z vânzări magazin**. Raportul adună documentele cu bon tipărit din Odoo, pentru comparația cu raportul Z al casei.

:::{note}
Comenzile din **Punct de vânzare** nu au locul aici. Pentru ele, vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md).
:::

## Înainte de a începe

- Jurnalul de vânzări al magazinului are bifa **Jurnal bon fiscal**.
- Jurnalele de plată ale magazinului au **Cod ECR** completat, după programarea casei.
- Aveți dreptul **Facturare** în Odoo.
- Vânzările sunt făcute conform [Vânzarea din magazin cu factură și bon fiscal](vanzarea-din-magazin-cu-factura-si-bon-fiscal.md).

## 1. Generați raportul

- Deschideți **Facturare → Contabilitate → Raport Z vânzări magazin**.
- Alegeți **Data de început**, **Data de sfârșit** și **Jurnale bonuri fiscale** ale casei.
- Apăsați **Afișează**.

Odoo afișează documentele și totalurile. Selecția se face după data facturii.

![Raportul Z al vânzărilor din magazin cu documentele, totalurile și diferența zero](images/z_07_raport_magazin.png)

## 2. Comparați cu raportul Z al casei

- Verificați că **Diferență** este 0.
- Comparați **Total** și filele **Totaluri pe cote TVA** și **Totaluri pe plăți** cu raportul casei.
- Dacă totalul nu se potrivește, comparați fila **Bonuri** cu banda casei.
- Apăsați **Tipărește** și păstrați raportul lângă raportul Z.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Raportul este gol | Verificați bifa de pe jurnal, data și starea documentelor. |
| **Diferență** nu este 0 | Verificați că fiecare document este încasat și plata este legată de el. |
| Factură încasată în altă zi | Bonul se emite în ziua încasării. Raportul folosește data facturii, deci notați diferența lângă raportul Z. |
| Bon transformat în factură | Bonul rămâne în raportul Z al casei, dar lipsește din raportul Odoo. Adăugați-l manual la comparație. |
| Raportul arată retururi | Retururile nu apar pe raportul Z al casei. |
