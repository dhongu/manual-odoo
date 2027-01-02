# Reevaluare valutară lunară (OMFP 1802, fără stornare)

La sfârșitul fiecărei luni, evaluați soldurile în valută la cursul BNR. Odoo calculează diferențele și le înregistrează în conturile 665 (pierderi) și 765 (câștiguri).

Diferențele rămân definitive: Odoo nu le stornează în luna următoare. Ecranul apare numai dacă funcția de reevaluare pentru România este instalată.

## Înainte de a începe

- În **Configurare → Setări**, la **Revaluation Provision Accounts** (eticheta apare în engleză), sunt completate contul de pierderi, contul de câștiguri și jurnalul.
- La **Revaluation Standard** este selectat **OMFP 1802/2014 (no automatic reversal)**.
- Cursul BNR din ultima zi bancară a lunii este în **Valute**. BNR îl publică în jurul orei 13.
- Facturile, plățile și extrasele lunii sunt înregistrate.

:::{warning}
Dacă lipsește cursul din ultima zi bancară, Odoo folosește un curs mai vechi și nu vă avertizează.
:::

În exemplu, reevaluarea este la 30.11.2026. Ziua este sărbătoare legală, deci se folosește cursul din 27.11.2026: 5,10 lei pentru 1 EUR. Soldurile sunt:

- un furnizor cu 2.000 EUR de plătit, la cursul 5,00;
- un client cu 600 EUR de încasat, la cursul 5,00;
- 400 EUR în banca în valută, la cursul 5,05.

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

![Liniile calculate, cu cursul 5,10 și butonul Postează nota](images/rvl_03_linii_calculate.png)

## 4. Postați nota contabilă

:::{warning}
**Postează nota** înregistrează direct nota contabilă. Pentru corecție folosiți **Anulează**, nu modificați nota.
:::

- Apăsați **Postează nota**.

Odoo creează nota în jurnalul de reevaluare și o deschide. Cu o dată trecută, nota este postată imediat. Cu o dată viitoare, nota rămâne în ciornă și se postează la acea dată.

În exemplu, nota este:

| Cont | Partener | Debit | Credit |
|---|---|---|---|
| 665100 Diferențe nefavorabile de curs valutar | furnizor | 200 lei | |
| 401100 Furnizori | furnizor | | 200 lei |
| 411100 Clienți | client | 60 lei | |
| 765100 Diferențe favorabile de curs valutar | client | | 60 lei |
| 512400 Conturi la bănci în valută | | 20 lei | |
| 765100 Diferențe favorabile de curs valutar | | | 20 lei |

![Nota contabilă de reevaluare](images/rvl_04_nota_contabila.png)

Reveniți la reevaluare din calea de sus a paginii. Reevaluarea este în starea **Postată**. Butonul **Vezi nota contabilă** deschide din nou nota.

![Reevaluarea postată, cu butoanele Vezi nota contabilă, Raport audit (PDF) și Anulează](images/rvl_05_postata.png)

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
| Există avansuri în valută (409, 419). | Nu se reevaluează. Stabiliți excepțiile cu contabilul. |
| Ați încasat sau plătit un sold reevaluat. | Un rest în lei poate rămâne pe partener. Faceți reevaluarea și în luna încasării sau plății: ea închide restul. |
| Există solduri în valută pe 408, 418, 413, 451, 453, 267, 508, 541 sau 542. | Odoo le poate omite, dacă pe cont nu este setată valuta. Comparați lista cu balanța și anunțați contabilul. |
| Factura este în lei, dar se plătește la cursul valutei. | Nu intră în acest ecran. Contabilul înregistrează diferența pe 668 sau 768. |
| Cursul a fost introdus manual. | Păstrați data publicării. Calculați reevaluarea înainte de a introduce cursul din prima zi a lunii următoare. |

**Proces:** CB024
