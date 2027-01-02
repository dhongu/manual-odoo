# Închiderea veniturilor și cheltuielilor prin contul 121

La sfârșitul lunii, aduceți la zero conturile de venituri (clasa 7) și de cheltuieli (clasa 6). Odoo mută rezultatul în contul **121 Profit sau pierdere**.

Ecranul apare numai dacă funcția de închidere este instalată.

## Înainte de a începe

- Aveți localizarea contabilă românească.
- Aveți un jurnal de tip **Diverse** pentru închidere, de exemplu **Închidere lunară P&L**.
- Aveți contul 121 și drept de **Contabil**.

### Configurarea tipului de închidere

Faceți acest pas o singură dată.

- Deschideți **Contabilitate → Configurare → Contabilitate → Tipuri de returnare**.
- Deschideți **RO – Închidere P&L (Venituri/Cheltuieli)**.
- Completați **Jurnal de închidere P&L** și **Cont rezultat P&L (121)**.
- În **Conturi pentru care se evită verificarea părții la închidere**, adăugați conturile care pot avea sold invers, de exemplu 609, 709, 711 și 712.

![Tipul de închidere, cu jurnalul, contul 121 și conturile speciale](images/i121_01_configurare_tip.png)

Un cont din această listă este închis cu soldul lui, pe partea corectă. Stabiliți lista cu contabilul.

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
- Selectați **Tip returnare → RO – Închidere P&L (Venituri/Cheltuieli)**.
- Completați **Date**, de la prima la ultima zi a lunii.
- Apăsați **Generează retur**.

:::{important}
În fereastră este preselectat alt tip. Verificați că ați selectat închiderea P&L.
:::

![Fereastra Începe un audit, cu tipul de închidere P&L, perioada și butonul Generează retur](images/i121_02_inchidere_noua.png)

## 3. Verificați soldurile

- Pe verificarea **Revizuiți soldurile P&L**, deschideți linkul **Element jurnal**.
- Verificați că toate documentele lunii sunt în listă.
- Reveniți. Apăsați starea **Anomalie** și selectați **Revizuit**.

![Verificările închiderii, cu linkul Element jurnal, starea Anomalie și butonul Validează](images/i121_03_verificari.png)

![Liniile de venituri și cheltuieli ale perioadei, grupate pe clasele 6 și 7](images/i121_04_elemente_jurnal.png)

## 4. Validați închiderea

:::{warning}
**Validează** generează și postează direct nota de închidere.
:::

Odoo permite validarea chiar dacă verificarea nu este revizuită, deci revizuiți soldurile înainte.

- Apăsați **Validează**.

![Verificarea marcată Revizuit și butonul Validează](images/i121_05_validare.png)

Închiderea trece în **Finalizat**. Cardul lunii arată rezultatul **Profit / Pierdere**.

![Cardul închiderii, cu starea Finalizat și rezultatul](images/i121_08_lista_inchideri.png)

## 5. Verificați nota de închidere

- Deschideți închiderea și apăsați meniul cu trei puncte din antet.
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
| Cheltuieli 625, 641, 646 | 121000 | 625000, 641000, 646100 | 11.152,50 |
| Venituri 704, 707 | 704000, 707000 | 121000 | 81.540,00 |

Profitul perioadei este de 70.387,50 lei. Nota nu are distribuție analitică.

## 6. Corectați și reluați

Dacă apar documente după închidere, iar luna nu este blocată sau raportată:

- În meniul cu trei puncte, apăsați **Resetare**. Odoo șterge nota de închidere.
- Postați documentele.
- Refaceți pașii 3–5.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ștergeți o închidere cu notă. | Odoo afișează **Resetați închiderea înainte de ștergere.** Apăsați **Resetare**, apoi ștergeți. |
| Mesajul despre jurnalul și contul 121 neconfigurate. | Completați tipul de închidere. |
| **Nu există solduri de închis pe conturile de venit/cheltuieli pentru perioada selectată.** | Verificați perioada și dacă documentele sunt postate. |
| Un cont cu sold invers apare cu minus în nota de închidere. | Adăugați-l în lista conturilor speciale, resetați și validați din nou. |
| Luna este deja blocată. | Ridicați blocarea cu drept de contabil șef, înainte de închidere. |

**Procese:** CB013, CB041
