# Leasing operațional

La leasingul operațional, bunul nu intră în patrimoniul firmei. Rata este o chirie, iar în bilanț nu apare o datorie de leasing.

## Înainte de a începe

- Stabiliți cu contabilul felul contractului, înainte de a-l introduce în Odoo. Contează condițiile reale, nu numai titlul contractului.
- Verificați tipul **Leasing operațional** în **Contabilitate → Configurare → Contabilitate → Tipuri de împrumut / leasing**.
- Tipul folosește contul de chirie 612, TVA deductibilă 4426 și furnizorul 401.

## 1. Creați contractul

- Deschideți **Contabilitate → Contabilitate → Împrumuturi și leasing** și apăsați **Nou(ă)**.
- La **Tip contract**, selectați **Leasing operațional**.
- Completați **Finanțator / societate de leasing**, **Denumire bun**, **Dată start** și **Număr rate lunare**.
- Introduceți **Sumă finanțată (fără TVA)**.
- Dacă există comision separat, completați **Comision lunar** în pagina **Preluare și comisioane**.

![Contract de leasing operațional activ, cu datele principale](images/lea_08_operational_contract.png)

## 2. Generați graficul și activați

- Apăsați **Generează grafic** și comparați ratele cu contractul.
- Apăsați **Activează contractul**.

Activarea nu creează nicio notă contabilă. Bunul și chiriile viitoare se urmăresc în afara bilanțului (8031, 8036). Stabiliți cu contabilul această evidență.

Exemplu: 48.000 lei în 24 de rate dau 2.000 lei pe rată, plus comision 30 lei și TVA.

## 3. Înregistrați factura ratei

- Pe rândul ratei din **Grafic de rambursare**, apăsați **Creează factură furnizor**.

![Graficul contractului operațional, cu butonul Creează factură furnizor](images/lea_09_operational_grafic.png)

- Completați **Referință factură** și apăsați **Confirmă**.

Nota facturii de rată:

| Cont | Debit | Credit |
|---|---:|---:|
| 612000 Chirii și redevențe | 2.000,00 | |
| 628000 Comision de administrare | 30,00 | |
| 442600 TVA deductibilă | 426,30 | |
| 401100 Furnizori | | 2.456,30 |

Dacă factura vine din SPV, selectați rata la **Rate leasing** și modificați contul liniei pe 612000.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comisionul este inclus în chirie. | Nu completați **Comision lunar**; toată suma rămâne pe 612. |
| Firma folosește contul analitic 6123 pentru chirii. | Alegeți-l pe tipul de contract. |
| O rată nu se mai facturează. | Apăsați **Omite** pe rată. |
| Leasingul este de fapt financiar. | Vedeți articolul [Leasing financiar și operațional](leasing-financiar-si-operational.md) și cereți contabilului corecția. |
