# Decont cu card de firmă și sold 542

Acest articol completează [Decont de cheltuieli din avans de trezorerie (542) și diurnă](decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md). El descrie cardul de firmă și urmărirea soldului 542 pe angajat.

Cheltuielile plătite cu cardul companiei se pot înregistra și în aplicația **Cheltuieli**. Vedeți [Aprobarea și rambursarea cheltuielilor](../cheltuieli/aprobare-si-rambursare-cheltuieli.md).

## Înainte de a începe

- Aveți un jurnal de bancă pentru cardul firmei, cu contul 5125 pe metodele de plată.
- Îl puteți pune pe fișa angajatului, în **Jurnal card firmă**.

## 1. Creați și validați decontul cu card

- Selectați **Mod de decontare → Card de firmă** și **Jurnal card firmă**.
- Apăsați **Avans**, fără sumă. Decontul primește numărul.
- Introduceți cheltuielile și apăsați **Validează**.

:::{warning}
**Validează** postează direct notele.
:::

![Elementele de jurnal ale unui decont cu card de firmă](images/dct_11_card_firma_note.png)

În exemplu, chitanța este 625 și 4426 = 401. Plata cu cardul este 401 = 5125, fără 542. Angajatului i se datorează doar diurna de 42,50 lei, plătită din jurnalul de plată.

:::{important}
Nota fără 542 se potrivește plăților făcute direct din contul firmei către furnizor. Sumele date angajatului pe card ca avans se înregistrează pe 542, într-un analitic distinct. Stabiliți varianta cu contabilul.
:::

O retragere de numerar cu cardul firmei se decontează separat, prin virament.

## 2. Activați varianta fără note de plată

Folosiți această variantă când banii se înregistrează din casă sau din extras, iar soldul pe 542 se urmărește pe angajat.

:::{important}
În această variantă, Odoo nu calculează termenul de justificare. Urmăriți-l separat. Un avans nejustificat la timp nu se reportează de la o lună la alta.
:::

- Deschideți jurnalul de casă, de bancă sau al cardului.
- În pagina **Note contabile**, bifați **Avansul și lichidarea prin extras de bancă / registru de casă**.

![Jurnalul de casă, cu pagina Note contabile și bifa variantei fără note de plată](images/dct_08_bifa_jurnal_casa.png)

Bifa este pe jurnal. Deconturile în **Ciornă** o preiau imediat.

## 3. Validați un decont fără note de plată

Decontul nu are pasul **Avans** și nici câmpurile **Avans** și **Diferență**.

- Completați cheltuielile în **Ciornă**.
- Verificați **Sold 542**. O valoare pozitivă înseamnă că angajatul mai are de justificat.
- Apăsați **Validează**.

![Decontul în Ciornă, cu butoanele Sold 542 și Validează](images/dct_09_decont_sold_542.png)

Odoo înregistrează numai cheltuielile, pe 542 cu angajatul. Nu apar note de avans sau de diferență.

## 4. Înregistrați avansul și verificați soldul

Banii dați și restituiți se înregistrează din registrul de casă sau din extrasul de bancă.

- La tranzacție, selectați partenerul: contactul de lucru al angajatului.
- Selectați contul 542. În exemplu, ridicarea de 500 lei este 542 = 5311.
- Apăsați **Sold 542** pe decont.

Butonul deschide notele contului 542 pentru angajat. Verificați **Debit**, **Credit** și **Sold cumulat**.

![Fișa contului 542 a angajatului, cu debit, credit și sold cumulat](images/dct_10_fisa_542.png)

În exemplu, soldul final este 379 lei.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Folosiți ambele variante la același angajat. | Stabiliți cu contabilul un cont 542 analitic separat pentru card. |
| Ați completat un avans pe un jurnal cu bifa. | Ștergeți avansul. Înregistrați banii din casă sau din extras. |
| La 31.12 rămâne sold pe 542. | Treceți avansurile nedecontate ale angajaților în 4282, cu contabilul. |
| Card de firmă cu avans. | Goliți **Avans**. |
| Folosiți și aplicația **Cheltuieli**. | Cu legătura instalată, apăsați **Preia cheltuieli HR** pe decont. |

**Proces:** CB022
