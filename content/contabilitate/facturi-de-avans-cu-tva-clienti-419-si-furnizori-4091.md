# Facturi de avans cu TVA – Clienți (419) și Furnizori (4091)

Pentru avansul de la client, emiteți o factură de avans. Pentru avansul plătit unui furnizor, înregistrați factura de avans primită de la el. Fără factura lui nu deduceți TVA. Pe factura finală, Odoo scade avansul cu aceeași taxă, iar partenerul plătește diferența.

TVA pentru avans devine exigibilă la încasare sau la data facturii, dacă factura este anterioară. Factura se emite cel târziu în ziua de 15 a lunii următoare încasării.

Ecranele apar numai dacă funcția este instalată la firma dumneavoastră.

## Înainte de a începe

- Planul de conturi românesc are conturile 419 și 4091.
- În setări sunt alese taxele implicite de vânzare și de cumpărare, cu 21%.
- Aveți un drept de facturare.

:::{important}
Dacă avansul ține de o comandă de vânzare, emiteți factura din comandă. Vedeți [Înregistrare avans client pe pro-formă](inregistrare-avans-client-pe-pro-forma.md). Acele facturi nu apar în ecranele de mai jos. Nu emiteți avansul de două ori.
:::

## 1. Deschideți asistentul

- Deschideți **Contabilitate → Clienți → Factură de avans**. Meniul este în **Clienți**, dar îl folosiți și pentru furnizori.

![Meniul Clienți, cu intrarea Factură de avans încadrată](images/av4_01_meniu.png)

## 2. Completați avansul

- La **Tip avans**, selectați **Client (419)** sau **Furnizor (4091)**.
- Selectați **Partener**.
- La furnizor, completați **Referință / Comandă** cu numărul facturii lui.
- Completați **Sumă avans (fără TVA)**.
- Verificați **TVA**, **Jurnal** și **Data facturii**. Cota este cea a bunurilor sau serviciilor pentru care este avansul, de exemplu 21% sau 11%.

Dacă știți numai suma încasată, scoateți TVA din ea. De exemplu, 1.210 lei cu 21% înseamnă 1.000 lei fără TVA.

Dacă ați încasat avansul înainte de data facturii, treceți pe factură și data încasării.

:::{warning}
Odoo înregistrează TVA la data facturii. Dacă factura este din luna următoare încasării, anunțați contabilul înainte de confirmare.
:::

Dacă schimbați tipul avansului, verificați din nou **Jurnal** și **TVA**.

![Asistentul completat cu un avans de 1.000 lei de la un client](images/av4_02_asistent.png)

- Apăsați **Creează factură avans**.

## 3. Verificați și confirmați factura de avans

Factura se deschide în starea **Ciornă**. Are un mesaj galben, opțiunea **Factură de avans** activă și o singură linie.

- Verificați contul liniei, taxa și totalul.

![Factura de avans în ciornă, cu mesajul galben, linia pe 419000 și butonul Confirmă](images/av4_03_factura_avans.png)

- Apăsați **Confirmă**.

:::{warning}
Confirmarea postează nota contabilă.
:::

Transmiteți factura emisă clientului în RO e-Factura în cel mult 5 zile lucrătoare.

În exemplu, avansul de 1.000 lei are TVA 210 lei și total 1.210 lei. Încasarea sau plata o reconciliați din tranzacțiile bancare.

## 4. Adăugați avansul pe factura finală

- Creați factura finală obișnuită pentru același partener, cu liniile livrării.
- Cât factura este în **Ciornă**, deschideți pagina **Avansuri**.
- Selectați factura de avans în câmpul de sub **TVA avans stornat**.
- Apăsați **Aplică avansuri selectate**.

![Pagina Avansuri, cu factura de avans selectată și butonul Aplică avansuri selectate](images/av4_04_tab_avansuri.png)

Lista arată numai avansurile confirmate ale partenerului, care nu sunt scăzute pe altă factură.

## 5. Verificați și confirmați factura finală

Odoo adaugă linia **Regularizare avans**, cu contul avansului, taxa lui și cantitatea -1. Dacă apăsați butonul din nou, linia se înlocuiește, nu se dublează.

![Factura finală cu linia de regularizare cu minus, totalul de 4.840 lei și butonul Confirmă](images/av4_05_regularizare.png)

- Verificați totalul. În exemplu: 4.000 lei bază, 840 lei TVA și 4.840 lei de plată.
- Apăsați **Confirmă**.

La confirmare, Odoo reconciliază linia de regularizare cu factura de avans, pe contul 419 sau 4091.

![Elementele de jurnal ale facturii finale, cu 419000 cu minus](images/av4_06_note.png)

## 6. Urmăriți avansurile rămase

- Deschideți **Contabilitate → Clienți → Avansuri neregularizate**.

Lista are facturile de avans confirmate, de client și de furnizor, care nu sunt scăzute pe o factură finală confirmată.

![Lista Avansuri neregularizate, cu un avans de furnizor de 363 lei](images/av4_07_neregularizate.png)

Dacă anulați factura finală sau o readuceți în **Ciornă**, avansul reapare în listă.

## Note contabile din exemple

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Avans client | 4111 | 419 | 1.000 lei |
| Avans client, TVA | 4111 | 4427 | 210 lei |
| Factura finală client | 4111 | 707 | 5.000 lei |
| Factura finală client, avans | 4111 | 419 | -1.000 lei |
| Factura finală client, TVA | 4111 | 4427 | 840 lei |
| Avans furnizor | 4091 | 401 | 500 lei |
| Avans furnizor, TVA | 4426 | 401 | 105 lei |
| Factura finală furnizor | 302 | 401 | 2.000 lei |
| Factura finală furnizor, avans | 4091 | 401 | -500 lei |
| Factura finală furnizor, TVA | 4426 | 401 | 315 lei |

În exemplu, furnizorul livrează materiale consumabile, pe contul 302. Mărfurile se înregistrează pe 371.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul de aplicare spune că factura trebuie să fie în ciornă. | Aplicați avansurile înainte de confirmare. |
| Avansul este mai mare decât factura finală. | Odoo refuză aplicarea. Cereți contabilului regularizarea parțială. |
| Avansul către furnizor este pentru servicii sau imobilizări. | Pe factura de avans în ciornă, schimbați contul liniei: 4092 pentru servicii, 4093 pentru imobilizări corporale, 4094 pentru necorporale. La imobilizări, contul furnizorului este 404. Verificați cu contabilul. |
| Avansul nu apare în pagina **Avansuri**. | Verificați că este confirmat, al aceluiași partener și de același tip. |
| Între avans și livrare s-a schimbat cota de TVA. | Avansul se scade cu cota de pe factura de avans. Livrarea se facturează integral cu cota de la data livrării. Verificați factura cu contabilul. |
| Dumneavoastră sau furnizorul aplicați TVA la încasare. | TVA poate sta pe 4428 până la plată. Verificați taxa cu contabilul. |
| Factura de avans a furnizorului a venit deja din RO e-Factura. | Nu o creați a doua oară. Întrebați consultantul cum o marcați ca factură de avans. |
| Furnizorul este din străinătate sau se aplică taxare inversă. | Regularizarea are alte reguli. Întrebați contabilul. |

**Proces:** CB029
