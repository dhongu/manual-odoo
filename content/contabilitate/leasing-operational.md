# Leasing operațional

La leasingul operațional, bunul nu intră în patrimoniul firmei. Rata este o chirie, iar în bilanț nu apare o datorie de leasing.

## Înainte de a începe

- Ecranele apar numai dacă funcția de leasing este instalată.
- Stabiliți prin politica contabilă felul contractului. Contează condițiile reale, nu numai titlul contractului.
- Verificați tipul **Leasing operațional** în **Contabilitate → Configurare → Contabilitate → Tipuri de împrumut / leasing**.
- Tipul folosește contul de chirie 612, TVA deductibilă 4426 și furnizorul 401.

## 1. Creați contractul

- Deschideți **Contabilitate → Contabilitate → Împrumuturi și leasing** și apăsați **Nou(ă)**.
- La **Tip contract** ①, selectați **Leasing operațional**.
- Completați **Finanțator / societate de leasing** ② și **Denumire bun** ③.
- Completați **Dată start** ④ și **Număr rate lunare** ⑤.
- La **Sumă finanțată (fără TVA)** ⑥, introduceți totalul chiriilor, fără comision.
- Dacă există comision separat, completați **Comision lunar** în pagina **Preluare și comisioane** ⑦.

![Contract de leasing operațional în ciornă, cu datele principale](images/leo_01_contract.png)

La vehicule de cel mult 3.500 kg și 9 scaune, folosite și personal, TVA se deduce 50%. Alegeți **Taxă achiziție** potrivită, în pagina **Contabilitate**.

## 2. Generați graficul și activați

- Apăsați **Generează grafic** ⑧ și comparați ratele cu contractul.
- Apăsați **Activează contractul**.

Activarea nu creează nicio notă contabilă. Bunul și chiriile viitoare se urmăresc în afara bilanțului (8031, 8036). Odoo nu face aceste note. Înregistrați-le manual.

Exemplu: 48.000 lei în 24 de rate dau 2.000 lei pe rată, plus comision 30 lei și TVA. Bunul este folosit exclusiv în scop economic.

## 3. Înregistrați factura ratei

- Deschideți pagina **Grafic de rambursare**.
- Pe rândul ratei, apăsați **Creează factură furnizor** ①.

![Graficul contractului operațional, cu butonul Creează factură furnizor](images/leo_02_grafic.png)

- Completați **Referință factură** și data scadenței, apoi apăsați **Confirmă**.

Nota facturii de rată:

| Cont | Debit | Credit |
|---|---:|---:|
| 612000 Chirii și redevențe | 2.000,00 | |
| 628000 Comision de administrare | 30,00 | |
| 442600 TVA deductibilă | 426,30 | |
| 401100 Furnizori | | 2.456,30 |

Exemplul folosește contul 612000 din planul standard Odoo. Pentru contul 6123, vedeți cazurile speciale.

Dacă factura vine din SPV, selectați rata la **Rate leasing** și modificați contul liniei pe 612000.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comisionul este inclus în chirie. | Nu completați **Comision lunar**; toată suma rămâne pe 612. |
| Planul de conturi legal are 6123 Cheltuieli cu chiriile. | Creați contul 612300 și alegeți-l pe tipul de contract. |
| O rată nu se mai facturează. | Apăsați **Omite** ② pe rândul ratei. |
| Contractul se oprește înainte de termen. | Apăsați **Închidere anticipată**. Ratele rămase se anulează, fără notă contabilă. |
| Leasingul este de fapt financiar. | Vedeți [Leasing financiar și operațional](leasing-financiar-si-operational.md) și stabiliți corecția prin politica contabilă. |
