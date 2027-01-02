# Reevaluare valutară lunară (OMFP 1802, fără stornare)

La sfârșitul fiecărei luni, evaluați soldurile în valută la cursul BNR. Odoo calculează diferențele și le înregistrează în conturile 665 (pierderi) și 765 (câștiguri).

Reevaluarea se face separat pentru fiecare partener, deci fișa lui în lei rămâne la zi. Băncile și casa se reevaluează pe cont.

Diferențele rămân definitive: Odoo nu le stornează în luna următoare. Ecranul apare numai dacă funcția de reevaluare pentru România este instalată.

## Înainte de a începe

- În **Contabilitate → Configurare → Setări**, la **Revaluation Provision Accounts**, sunt completate **Loss (665)**, **Gain (765)** și **Journal**. Etichetele apar în engleză. Fără conturi, nota nu poate fi postată.
- La **Revaluation Standard** este selectat **OMFP 1802/2014 (no automatic reversal)**.
- Cursul BNR din ultima zi bancară a lunii este în **Contabilitate → Configurare → Valute**. BNR îl publică în jurul orei 13. Cursul preluat automat are în listă data zilei următoare publicării.
- Facturile, plățile și extrasele lunii sunt înregistrate.

:::{warning}
Dacă lipsește cursul din ultima zi bancară, Odoo folosește un curs mai vechi și nu vă avertizează.
:::

În exemplu, reevaluarea este la 30.11.2026. Ziua este sărbătoare legală, deci se folosește cursul din 27.11.2026: 5,10 lei pentru 1 EUR și 4,50 lei pentru 1 USD. Soldurile sunt:

- un furnizor cu 500 USD de plătit, la cursul 4,40;
- un client cu 1.000 EUR de încasat, la cursul 5,00;
- 600 EUR în banca în valută, la cursul 5,00.

## 1. Deschideți lista reevaluărilor

- Deschideți **Contabilitate → Contabilitate → Reevaluare valutară RO**.

Lista pornește cu filtrul **Postată**. Ștergeți filtrul dacă vreți să vedeți ciornele și reevaluările anulate.

![Lista reevaluărilor, cu butonul Nou(ă) și filtrul Postată](images/rvl_01_lista.png)

## 2. Creați reevaluarea

- Apăsați **Nou(ă)**.
- În **Dată**, selectați ultima zi a lunii încheiate.
- Verificați **Jurnal**. Odoo îl completează din setări.
- Salvați.

Numele se generează din lună și an, de exemplu „Reevaluare valutară 11/2026”.

:::{important}
Pentru o companie există o singură reevaluare pe aceeași dată, chiar dacă este anulată. Mesajul este „Există deja o reevaluare pentru această dată și companie.”
:::

![Reevaluarea nouă, cu data, jurnalul și butonul Calculează](images/rvl_02_reevaluare_noua.png)

## 3. Calculați diferențele

- Apăsați **Calculează**.

Odoo afișează o linie pentru fiecare cont, partener și valută. Băncile și casa apar fără partener. Verificați:

- **Sold rezidual (val.)**: suma în valută;
- **Sold contabil RON**: suma în lei din contabilitate;
- **Curs BNR**: comparați-l cu cursul publicat de BNR în ultima zi bancară a lunii. Dacă diferă, nu postați;
- **Diferență (Δ)** și **Tip diferență**: **Câștig 765** sau **Pierdere 665**.

![Liniile calculate, pe partener și valută, cu soldurile, cursul BNR, diferențele și butonul Postează nota](images/rvl_03_linii_calculate.png)

## 4. Postați nota contabilă

:::{warning}
**Postează nota** înregistrează direct nota contabilă. Pentru corecție folosiți **Anulează**, nu modificați nota.
:::

- Apăsați **Postează nota**.

Odoo creează nota în jurnalul de reevaluare, o postează și o deschide. Faceți reevaluarea numai pentru o lună încheiată.

În exemplu, nota este:

| Cont | Partener | Debit | Credit |
|---|---|---|---|
| 665100 Diferențe nefavorabile de curs valutar | furnizor | 50 lei | |
| 401100 Furnizori | furnizor | | 50 lei |
| 411100 Clienți | client | 100 lei | |
| 765100 Diferențe favorabile de curs valutar | client | | 100 lei |
| 512104 Bancă EUR | | 60 lei | |
| 765100 Diferențe favorabile de curs valutar | | | 60 lei |

![Nota contabilă de reevaluare, cu data de 30 noiembrie, conturile, partenerii și totalul de 210 lei](images/rvl_04_nota_contabila.png)

Reveniți la reevaluare din calea de sus a paginii. Reevaluarea este în starea **Postată**. Butonul **Vezi nota contabilă** deschide din nou nota.

![Reevaluarea postată, cu butoanele Vezi nota contabilă și Raport audit (PDF) și cu starea Postată](images/rvl_05_postata.png)

## 5. Generați raportul de audit

- Apăsați **Raport audit (PDF)**. Fișierul se descarcă în browser.

Raportul conține data, compania, jurnalul, nota și tabelul cu diferențele. Verificați că totalurile coincid cu nota și păstrați raportul la dosarul lunii.

![Raportul de audit, cu liniile și totalurile 665 și 765](images/rvl_06_raport_audit.png)

## 6. Anulați o reevaluare greșită

- Pe reevaluarea postată, apăsați **Anulează**.
- În fereastra de confirmare, apăsați **Ok**.

![Confirmarea stornării](images/rvl_07_confirmare_anulare.png)

Reevaluarea trece în starea **Anulată**. Odoo creează o notă nouă în același jurnal, cu referința „Stornare: Reevaluare valutară 11/2026”. Nota inițială rămâne neschimbată.

Nota de stornare folosește aceleași conturi, cu sume negative (stornare în roșu). O găsiți în **Contabilitate → Contabilitate → Note contabile**, după referință.

![Reevaluarea anulată](images/rvl_08_anulata.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Trebuie să refaceți reevaluarea pe aceeași dată. | Anulați-o, ștergeți reevaluarea anulată și creați alta. |
| Compania aplică IFRS. | Folosiți reevaluarea standard din Odoo; ecranul pentru România refuză calculul. |
| Există avansuri în valută (409, 419). | Nu se reevaluează (OMFP 1802/2014, pct. 316). Odoo le exclude automat. |
| Ați încasat sau plătit un sold reevaluat. | Un rest în lei poate rămâne pe partener. Faceți reevaluarea și în luna încasării sau plății: ea închide restul. |
| Există solduri în valută pe 5124, 5314, 408, 413, 418, 451, 453, 4558, 456, 457, 267, 508, 541 sau 542. | Odoo le omite, dacă pe cont nu este setată valuta. Setați valuta pe cont, apoi calculați din nou. |
| Odoo refuză valuta, deoarece contul are și note în lei sau în altă valută. | Creați un cont analitic pentru fiecare valută și setați valuta pe el. Mutați acolo soldul în valută, apoi calculați din nou. |
| Factura este în lei, dar se plătește la cursul valutei. | Nu intră în acest ecran. Evaluați lunar și înregistrați manual diferența pe 668 sau 768 (OMFP 1802, pct. 325 alin. (3)). |
| Introduceți cursul manual. | Puneți data zilei următoare publicării, ca la preluarea automată. Pentru cursul publicat pe 30 aprilie, data este 1 mai. |
| Ați schimbat cursul după **Calculează**. | Apăsați din nou **Calculează**, înainte de postare. |

**Proces:** CB024
