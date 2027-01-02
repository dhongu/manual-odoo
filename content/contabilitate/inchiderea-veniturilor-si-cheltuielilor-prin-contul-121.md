# Închiderea veniturilor și cheltuielilor prin contul 121

La sfârșitul lunii, aduceți la zero conturile de venituri (clasa 7) și de cheltuieli (clasa 6). Odoo mută rezultatul în contul **121 Profit sau pierdere**.

Ecranul apare numai dacă funcția de închidere este instalată.

## Înainte de a începe

- Aveți localizarea contabilă românească.
- Aveți un jurnal de tip **Diverse** pentru închidere, de exemplu **Închidere lunară P&L**.
- Aveți contul 121 și drept de **Contabil**.

### Configurarea tipului de închidere

Faceți acest pas o singură dată.

- Deschideți **Contabilitate → Configurare → Contabilitate → Tipuri de declarație**.
- Deschideți **RO – Închidere P&L (Venituri/Cheltuieli)**.
- Completați **Jurnal de închidere P&L** și **Cont rezultat P&L (121)**.
- În **Conturi pentru care se evită verificarea părții la închidere**, adăugați conturile care pot avea sold invers, de exemplu 609, 709, 711 și 712.

![Tipul de închidere, cu jurnalul, contul 121 și conturile speciale](images/i121_01_configurare_tip.png)

Un cont din această listă este închis cu soldul lui, pe partea corectă. Stabiliți lista prin politica contabilă.

:::{important}
Verificați în **Plan de Conturi** tipul conturilor 475 și 478. Planul standard le creează ca **Alte venituri**. Tipul corect este **Datorii Curente** sau **Pasivele Imobilizate**, după termen.
:::

Nu validați închiderea înainte de această verificare. Altfel, subvențiile și veniturile în avans din aceste conturi ajung pe 121.

## 1. Pregătiți luna

- Confirmați sau anulați facturile și notele rămase în ciornă.
- Reconciliați extrasele de bancă și de casă.
- Verificați soldurile de clienți (4111) și furnizori (401) în balanța de verificare.
- Faceți reevaluarea valutară, dacă aveți solduri în valută.
- Postați salariile, amortizarea și celelalte note ale lunii.
- La sfârșit de trimestru și de an, postați și impozitul (691, 697 sau 698) înainte de închidere.

## 2. Creați închiderea lunii

- Deschideți **Contabilitate → Contabilitate → Închidere → Rulați închiderea P&L**.
- Apăsați **Nou(ă)**.
- La **Tip declarație**, selectați **RO – Închidere P&L (Venituri/Cheltuieli)**.
- Completați **Date**, de la prima la ultima zi a lunii.
- Apăsați **Generează declarație**.

:::{important}
Fereastra propune alt tip și luna precedentă. Verificați tipul și datele.
:::

![Fereastra Începe un audit, cu tipul de închidere P&L, perioada și butonul Generează declarație](images/i121_02_inchidere_noua.png)

## 3. Verificați soldurile

- Pe verificarea **Revizuiți soldurile P&L**, deschideți linkul **Element jurnal**.
- Verificați că toate documentele lunii sunt în listă.
- Verificați că lista conține numai conturi din clasele 6 și 7.
- Reveniți. Apăsați starea **Anomalie** și selectați **Revizuit**.
- Marcați **Revizuit** și la **Reconcilierea conturilor intercompany**, după ce ați verificat-o.
- Comparați **Profit / Pierdere estimată** cu balanța.

![Verificările închiderii, cu stările, linkul Element jurnal și profitul estimat](images/i121_03_verificari.png)

![Liniile de venituri și cheltuieli ale perioadei, cu filtrul pe clasele 6 și 7 în stânga](images/i121_04_elemente_jurnal.png)

## 4. Validați închiderea

:::{warning}
**Validează** generează și postează direct nota de închidere.
:::

Butonul apare numai după ce toate verificările sunt **Revizuit**.

- Apăsați **Validează**.

![Verificarea marcată Revizuit și butonul Validează](images/i121_05_validare.png)

Închiderea trece în **Finalizat**. Cardul lunii arată rezultatul **Profit / Pierdere**.

![Cardul închiderii, cu starea Finalizat și rezultatul de 16.510 lei](images/i121_08_lista_inchideri.png)

## 5. Verificați nota de închidere

- Deschideți închiderea și apăsați meniul cu trei puncte (**⋮**) din antet.
- Apăsați **Vizualizare înregistrare**.

![Meniul închiderii, cu Vizualizare înregistrare și Resetare](images/i121_06_meniu_nota_resetare.png)

Verificați în notă:

- **Dată contabilă** este ultima zi a lunii;
- conturile 6xx sunt închise prin credit, iar conturile 7xx prin debit;
- fiecare cont are o linie corespondentă pe 121;
- totalul debit este egal cu totalul credit.

![Nota de închidere, cu data, jurnalul și liniile pe conturile 6, 7 și 121](images/i121_07_nota_inchidere.png)

În exemplu, închiderea are aceste rulaje:

| Conturi închise | Debit | Credit | Sumă (lei) |
|---|---|---|---|
| Cheltuieli 607, 628, 665 | 121000 | 607000, 628000, 665100 | 13.650,00 |
| Venituri 704, 707, 765 | 704000, 707000, 765100 | 121000 | 30.160,00 |

Profitul perioadei este de 16.510,00 lei. Nota nu are distribuție analitică.

## 6. Corectați și reluați

Dacă apar documente după închidere, iar luna nu este blocată sau raportată:

- În meniul cu trei puncte, apăsați **Resetare**. Odoo șterge nota de închidere.
- Postați documentele.
- Refaceți pașii 3–5.

## 7. Preluați rezultatul la 1 ianuarie

Odoo nu face automat această notă. Înregistrați-o manual în anul nou:

| Situație | Debit | Credit |
|---|---|---|
| Profit repartizat la rezerve | 121 | 129 |
| Profit rămas | 121 | 1171 |
| Pierdere | 1171 | 121 |

:::{important}
În anul nou, **Balanța de verificare** arată soldul inițial al contului 121 pe rândul **Rezultat reportat**. După notă, 121 și acest rând au sume egale, cu semn opus.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ștergeți o închidere cu notă. | Odoo afișează **Resetați închiderea înainte de ștergere.** Apăsați **Resetare**, apoi ștergeți. |
| Mesajul despre jurnalul și contul 121 neconfigurate. | Completați tipul de închidere. |
| **Nu există solduri de închis pe conturile de venit/cheltuieli pentru perioada selectată.** | Verificați perioada și dacă documentele sunt postate. |
| Un cont cu sold invers apare cu minus în nota de închidere. | Adăugați-l în lista conturilor speciale, resetați și validați din nou. |
| Luna este deja blocată. | Ridicați blocarea cu drept de contabil șef, înainte de închidere sau de resetare. |
| Resetați închiderea unei luni blocate. | Odoo nu șterge nota, ci o stornează în prima zi deschisă. Ridicați întâi blocarea. |
| Butonul **Validează** lipsește. | Marcați **Revizuit** toate verificările. |

**Procese:** CB013, CB041
