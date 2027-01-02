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

Dacă deduceți TVA, cereți contabilului să verifice furnizorul înregistrat, deoarece Odoo trece angajatul.

![Cheltuiala de aprobat, cu taxa inclusă, angajatul, contul și butoanele Aprobă și Refuzați](images/ch_07_de_aprobat.png)

- Apăsați **Aprobă**.

Odoo trece cheltuiala în starea **Aprobat(a)** și creează documentul contabil în ciornă.

![Cheltuiala aprobată, cu butonul Înregistrare jurnal](images/ch_08_aprobata.png)

Pentru respingere, apăsați **Refuzați**, completați **Motiv** și apăsați din nou **Refuzați**. O cheltuială respinsă poate fi readusă în ciornă numai de aprobator sau de contabil.

![Fereastra Refuzați cheltuielile, cu motivul completat](images/ch_15_refuz.png)

## 2. Înregistrați și rambursați cheltuiala plătită de angajat

Acești pași îi face contabilul.

- Pe cheltuială, apăsați **Înregistrare jurnal**.

Odoo deschide un bon de achiziție în ciornă, cu angajatul la **Furnizor**.

- La **Data facturii**, treceți data de pe document. La **Dată contabilă**, alegeți luna cheltuielii.
- Verificați **Cont**, apoi apăsați **Confirmă**.

Odoo propune data aprobării. Dacă luna cheltuielii este închisă, întrebați contabilul.

Pentru suma de rambursat, Odoo folosește contul de datorii din fișa de contact a angajatului, implicit 401. Cereți contabilului să stabilească alt cont înainte de prima cheltuială.

![Bonul de achiziție în ciornă, generat din cheltuială](images/ch_09_bon_ciorna.png)

- Apăsați **Plătește** și selectați **Jurnal**, dacă nu este completat.
- Verificați **Valoare** și apăsați **Crează plata**.

![Fereastra Plătește, cu jurnalul de bancă, suma și data plății](images/ch_10_plata.png)

Dacă plata acoperă toată suma, cheltuiala trece în starea **Plătit** sau **În plată**, până la reconcilierea cu extrasul bancar.

![Cheltuiala în starea Plătit](images/ch_11_platita.png)

## 3. Înregistrați cheltuiala plătită cu cardul companiei

La aprobare, Odoo creează o plată în ciornă și trece cheltuiala direct în starea **Plătit**.

:::{important}
Starea **Plătit** nu înseamnă că nota contabilă este confirmată.
:::

- Pe cheltuială, contabilul apasă **Plată**, verifică datele și apasă **Confirmă**.

Până la extrasul bancar, suma stă într-un cont de așteptare stabilit de contabil. Plata se reconciliază apoi cu extrasul. Angajatul nu primește nicio rambursare.

![Plata în ciornă creată pentru cheltuiala plătită cu cardul companiei](images/ch_12_plata_card.png)

Pentru decontul cu soldul 542 urmărit pe angajat, vedeți [Decont cu card de firmă și sold 542](../contabilitate/decont-de-cheltuieli-card-de-firma-si-sold-542.md).

## Cazuri speciale

**Factura vine separat de la furnizor.** Înainte de aprobare, bifați **Factura este trimisă separat** și completați **Furnizor**. La aprobare, Odoo mută datoria de la furnizor la angajat și pregătește plata în ciornă. Cheltuiala și TVA le înregistrați pe factura furnizorului. Nu înregistrați cheltuiala încă o dată din bon.

| Mesajul începe cu | Ce faceți |
|---|---|
| „Nu puteți aproba” | Cereți aprobarea altui aprobator |
| „Nu puteți readuce în ciornă o cheltuială asociată unei înregistrări contabile” | Cereți contabilului să facă stornarea |

**Proces:** CH001
