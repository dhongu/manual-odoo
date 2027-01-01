# Avans pentru imobilizări

Când plătiți un avans pentru un utilaj, o clădire sau un program informatic, avansul nu se înregistrează pe contul 4091, folosit pentru stocuri. Pentru imobilizări se folosesc conturile 4093 și 4094, iar furnizorul se urmărește pe 404.

Articolul completează [Facturi de avans cu TVA](facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md), unde găsiți fluxul general al avansurilor.

## Înainte de a începe

- Aveți factura de avans primită de la furnizor, cu TVA înscrisă pe ea.
- Știți dacă avansul este pentru o imobilizare corporală sau necorporală.
- Ați verificat că factura nu a fost deja importată din RO e-Factura.

## 1. Creați factura de avans

- Deschideți **Contabilitate → Clienți → Factură de avans**.
- La **Tip avans** ①, selectați **Furnizor (4091)**.
- Selectați furnizorul în **Partener** ②.
- Introduceți valoarea fără TVA în **Sumă avans (fără TVA)** ③ și verificați **TVA** și **Data facturii**.
- Apăsați **Creează factură avans** ④.

![Fereastra Factură avans cu TVA, completată pentru un furnizor](images/avi_01_factura_avans.png)

Odoo deschide factura în **Ciornă**. Completați **Referință factură** cu numărul de pe documentul furnizorului.

## 2. Schimbați contul avansului

Fereastra propune contul 4091 pentru orice furnizor, deci îl corectați cât timp factura este în **Ciornă**.

- În pagina **Linii factură**, schimbați contul liniei ①:
  - 409300, pentru imobilizări corporale, de exemplu utilaje și clădiri;
  - 409400, pentru imobilizări necorporale, de exemplu licențe.

![Linia facturii de avans, cu alegerea contului 409300](images/avi_02_cont_linie.png)

## 3. Schimbați contul furnizorului

- În pagina **Elemente de jurnal**, pe linia cu totalul facturii, schimbați contul furnizorului din 401 în 404100.
- Verificați că nota folosește 4093 și 404, apoi apăsați **Confirmă**.

![Elementele de jurnal ale avansului, cu 409300 pe debit și 404100 pe credit](images/avi_03_elemente.png)

În exemplu, avansul de 9.000 de lei este pe 4093 ①, iar TVA de 1.890 de lei este pe 4426. Totalul de 10.890 de lei este pe 404 ②.

## 4. Plătiți avansul

- Apăsați **Plătește** sau reconciliați plata din extrasul de cont cu factura.

Plata închide contul 404. Avansul rămâne pe 4093 până când primiți factura finală.

## 5. Scădeți avansul din factura finală

- Creați factura finală a aceluiași furnizor, cu imobilizarea pe contul ei, de exemplu 213100.
- Schimbați contul furnizorului în 404100, la fel ca pe factura de avans.
- În pagina **Avansuri**, selectați factura de avans ① și apăsați **Aplică avansuri selectate** ②.

![Pagina Avansuri a facturii finale, cu avansul selectat](images/avi_04_avansuri.png)

Odoo adaugă linia **Regularizare avans** ①, cu minus, pe același cont 409300 și cu taxa de pe avans.

![Factura finală, cu linia de regularizare pe contul 409300](images/avi_05_regularizare.png)

- Verificați totalul, apoi apăsați **Confirmă** ②.

## 6. Verificați notele contabile

![Elementele de jurnal ale facturii finale, cu avansul scăzut](images/avi_06_elemente.png)

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Avans | 4093 | 404 | 9.000 lei |
| Avans, TVA | 4426 | 404 | 1.890 lei |
| Plata avansului | 404 | 5121 | 10.890 lei |
| Factura finală, utilaj | 2131 | 404 | 30.000 lei |
| Factura finală, avans scăzut | 4093 | 404 | -9.000 lei |
| Factura finală, TVA | 4426 | 404 | 4.410 lei |

După confirmare, soldul contului 4093 pentru acest avans este zero, iar restul de plată este 25.410 lei.

Avansurile care nu au încă o factură finală apar în **Contabilitate → Clienți → Avansuri neregularizate**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați confirmat avansul pe contul 4091. | Apăsați **Resetare la Ciornă**, dacă perioada nu este blocată, și corectați conturile. Altfel, cereți contabilului o notă de corecție. |
| Ați plătit avansul fără factură. | Cereți factura de avans furnizorului. Nu deduceți TVA fără factură. |
| Imobilizarea se construiește în mai multe etape. | Facturile de lucrări se înregistrează pe contul 231 până la recepția finală, iar avansul rămâne pe 4093 până la regularizare. Verificați cu contabilul. |
| Cumpărați o clădire sau un teren. | Între firme înregistrate în scopuri de TVA, vânzarea este de regulă fie scutită, fie cu taxare inversă, deci nota din exemplu nu se potrivește. Întrebați contabilul. |
| Furnizorul sau firma dumneavoastră aplică TVA la încasare. | TVA se deduce la plată și trece întâi prin 4428. Verificați taxa cu contabilul. |
| Furnizorul este din străinătate. | Taxarea inversă și cursul valutar au reguli separate. Verificați factura cu contabilul. |

## Articole conexe

- [Facturi de avans cu TVA (clienți 419 și furnizori 4091)](facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md)
- [Mijloace fixe](mijloace-fixe.md)

**Proces:** CB034
