# Aprobarea și rambursarea cheltuielilor

Aprobatorul aprobă cheltuiala trimisă de angajat, apoi contabilul o înregistrează și o rambursează.

Pentru avansuri și diurnă, vedeți [Decont de cheltuieli din avans de trezorerie (542) și diurnă](../contabilitate/decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md).

## Înainte de a începe

- Cheltuiala este în starea **Trimis**, cu documentul atașat. Vedeți [Înregistrare cheltuială nouă](inregistrare-cheltuiala-noua.md).
- Aprobarea o face aprobatorul cheltuielii, iar înregistrarea și plata le face contabilul.

## 1. Aprobați cheltuiala

Acest pas îl face aprobatorul.

- Deschideți **Cheltuieli → Cheltuielile mele → Cheltuieli de proces**.

Lista afișează cheltuielile în starea **Trimis**.

- Deschideți cheltuiala și verificați documentul, suma și **Taxe incluse**.

:::{important}
Odoo completează taxa implicită a produsului. Deduceți TVA de pe un bon fiscal numai dacă:

- codul de TVA al firmei este tipărit pe bon de casa de marcat, nu scris de mână;
- bonul are cel mult 100 euro, cu TVA;
- cheltuiala este pentru activitatea taxabilă a firmei.
:::

Altfel, ștergeți taxa înainte de aprobare. Peste 100 euro, cereți factură. La cheltuielile cu mașini folosite și în interes personal, TVA se deduce de regulă 50%.

Dacă deduceți TVA, documentul trebuie înregistrat pe furnizorul de pe bon, cu codul lui de TVA. Odoo trece angajatul, deci cereți contabilului corecția înainte de declarații.

![Cheltuiala de aprobat, cu taxa inclusă, angajatul, contul și butoanele Aprobă și Refuzați](images/ch_07_de_aprobat.png)

- Apăsați **Aprobă**.

Odoo trece cheltuiala în starea **Aprobat(a)**. Documentul contabil nu există încă.

![Cheltuiala aprobată, cu butonul Postare note contabile](images/ch_08_aprobata.png)

Pentru respingere, apăsați **Refuzați**, completați **Motiv** și apăsați din nou **Refuzați**. O cheltuială respinsă poate fi readusă în ciornă numai de aprobator sau de contabil.

![Fereastra Refuzați cheltuielile, cu motivul completat](images/ch_15_refuz.png)

## 2. Înregistrați și rambursați cheltuiala plătită de angajat

Acești pași îi face contabilul. Lista **Cheltuieli de proces** arată implicit starea **Trimis**, deci selectați în stânga **Aprobat(a)**.

- Deschideți cheltuiala și apăsați **Postare note contabile**.
- În fereastra **Postați cheltuielile**, verificați **Jurnal**.
- În **Accounting date** (data contabilă), completați data din luna cheltuielii. Odoo propune data de azi.
- Apăsați **Cheltuieli poștale**. Butonul postează cheltuiala, în ciuda traducerii.

![Fereastra Postați cheltuielile, cu jurnalul, data contabilă și butonul de postare](images/ch_09_postare.png)

Dacă luna cheltuielii este închisă, întrebați contabilul.

Odoo creează o chitanță de cumpărare confirmată, cu angajatul la **Furnizor**. Pentru suma de rambursat, Odoo folosește contul de datorii din fișa de contact a angajatului.

:::{important}
Contul implicit este 401, pentru furnizori. Datoria față de angajat se ține pe 4281. Înainte de prima cheltuială, contabilul face această setare, o dată pentru fiecare angajat:

- creează un analitic 4281 de tip **De plătit**, cu reconciliere;
- îl pune pe contactul angajatului, la contul de datorii.
:::

- Apăsați **Plătește**.

![Chitanța de cumpărare confirmată, cu butonul Plătește](images/ch_10_bon.png)

- Verificați **Jurnal** și **Valoare**, apoi apăsați **Crează plata**.

![Fereastra Plătește, cu jurnalul de bancă, suma și data plății](images/ch_11_plata.png)

Dacă plata acoperă toată suma, cheltuiala trece în starea **Plătit** sau **În plată**, până la reconcilierea cu extrasul bancar.

![Cheltuiala în starea În plată](images/ch_12_platita.png)

## 3. Înregistrați cheltuiala plătită de companie

La aprobare, cheltuiala rămâne în starea **Aprobat(a)**.

- Pe cheltuială, contabilul apasă **Postare note contabile**.

![Cheltuiala plătită de companie, aprobată, cu butonul Postare note contabile](images/ch_12_card_aprobata.png)

Odoo creează plata cu nota contabilă și trece cheltuiala în starea **Plătit**. Butonul **Înregistrare jurnal** deschide nota.

![Cheltuiala în starea Plătit, cu butonul Înregistrare jurnal](images/ch_12_plata_card.png)

Până la extrasul bancar, suma trebuie să stea în 5125 „Sume în curs de decontare”. Contabilul activează reconcilierea pe cont și îl pune pe metoda de plată, în locul celui implicit. Plata se reconciliază apoi cu extrasul. Angajatul nu primește nicio rambursare.

Pentru decontul cu soldul 542 urmărit pe angajat, vedeți [Decont cu card de firmă și sold 542](../contabilitate/decont-de-cheltuieli-card-de-firma-si-sold-542.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți butonul **Aprobă** | Cereți aprobarea altui aprobator |
| Trebuie corectată o cheltuială deja înregistrată | Cereți contabilului să facă stornarea |

**Proces:** CH001
