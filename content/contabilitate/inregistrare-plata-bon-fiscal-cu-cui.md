# Înregistrare plată bon fiscal cu CUI

Înregistrați un bon fiscal pe care este trecut CUI-ul firmei ca **Bon** în facturile de furnizor. Apoi îl plătiți din casă.

Bonul permite deducerea TVA dacă are cel mult 100 euro, cu TVA inclus, și codul de TVA al firmei tipărit de casa de marcat. Achiziția trebuie să fie pentru activitatea firmei. Peste 100 euro, cereți factură.

Bonul care îndeplinește aceste condiții nu se transmite în RO e-Factura.

## Înainte de a începe

- Există un furnizor pentru magazinul de pe bon.
- Există un produs care nu se urmărește în stoc, de exemplu **Consumabile de birou**, cu contul de cheltuială corect.
- Există un jurnal de tip **Numerar**, de exemplu **Casă**.
- În jurnalul de casă, pagina **Plăți Efectuate**, coloana **Cont Plată** are contul de casă. Fără el, plata nu are notă contabilă și bonul rămâne **În plată**.
- Dacă doriți o evidență separată, creați un jurnal de achiziții pentru bonuri, de exemplu **Bonuri fiscale**.

## 1. Deschideți lista de facturi

- Deschideți **Contabilitate → Furnizori → Facturi**. Dacă folosiți numai facturarea, aplicația se numește **Facturare**.
- Apăsați **Nou(ă)**.

![Lista facturilor de furnizor, cu butonul Nou(ă) încadrat](images/bfc_01_lista_facturi.png)

## 2. Selectați opțiunea Bon

- În partea de sus, selectați **Bon**.

Implicit este selectată **Factură achiziție**. Schimbați opțiunea înainte de a completa restul.

![Formularul nou, cu opțiunea Bon selectată](images/bfc_02_optiunea_bon.png)

Odoo setează **Tip document D394** la **Bon fiscal**.

## 3. Completați bonul

- În **Furnizor** ①, selectați magazinul. Puteți căuta după nume sau după codul fiscal de pe bon.
- În **Data facturii** ②, completați data de pe bon.
- Dacă există mai multe jurnale de achiziții, selectați **Jurnal** ③.
- Dacă lipsește coloana **Produs**, apăsați pictograma de la capătul antetului ④ și bifați **Produs**.
- Apăsați **Adăugă o linie** și selectați produsul ⑤.
- În **Preț**, completați suma **fără TVA**. Bonul arată prețul cu TVA, deci scădeți TVA-ul din total.
- Verificați **Taxe** și comparați totalul ⑥ cu bonul.

![Bonul completat, cu furnizorul, data, jurnalul, coloanele, linia și totalurile încadrate](images/bfc_03_completare.png)

În exemplu, bonul este de 121 lei: completați prețul 100 lei, iar Odoo adaugă TVA de 21 lei.

## 4. Confirmați bonul

- Apăsați **Confirmă**.

:::{warning}
Confirmarea postează nota contabilă. Verificați suma, data și contul înainte de confirmare.
:::

## 5. Plătiți bonul

- Apăsați **Plătește**.

![Bonul confirmat, cu butonul Plătește încadrat](images/bfc_04_bon_confirmat.png)

- În **Jurnal** ①, selectați **Casă**.
- Verificați **Valoare** ②.
- La **Data plății** ③, completați data la care ați plătit, de regulă data bonului.
- Apăsați **Crează plata** ④.

![Fereastra de plată, cu jurnalul Casă, valoarea și butonul Crează plata](images/bfc_05_plata.png)

Bonul trece în starea **Plătit**.

## 6. Verificați notele contabile

- Deschideți pagina **Elemente jurnal** a bonului.
- Pentru nota plății, apăsați butonul **Plăți**.

![Elementele de jurnal ale bonului, cu butonul Plăți încadrat](images/bfc_06_elemente_jurnal.png)

În exemplu:

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Bonul | 604000 | 401100 | 100 lei |
| TVA de pe bon | 442600 | 401100 | 21 lei |
| Plata în numerar | 401100 | 531101 | 121 lei |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul nu are CUI-ul firmei sau CUI-ul este scris de mână. | Cereți factură. Dacă nu o obțineți, ștergeți taxa de pe linie. În **Preț**, completați totalul bonului, cu TVA. |
| Firma nu este plătitoare de TVA. | Ștergeți taxa de pe linie. În **Preț**, completați totalul bonului, cu TVA. |
| Plătiți în numerar sume mari. | Limita este de 5.000 lei pe zi către un furnizor și 10.000 lei pe zi în total. La magazinele cash and carry, limita este de 10.000 lei pe zi. Restul se plătește prin bancă sau cu cardul. Nu împărțiți plata unei facturi mai mari în mai multe zile. |
| Bonul este pentru combustibil sau protocol. | Deducerea poate fi limitată. De exemplu, la vehiculele folosite și personal se deduce 50% din TVA. Alegeți contul și taxa după politica contabilă. |
| Totalul diferă cu un ban de bon. | Comparați și TVA cu cea de pe bon. Corectați **Preț**. Dacă diferența rămâne, stabiliți tratamentul prin politica contabilă. |
| Ați plătit cu cardul firmei. | La plată, selectați jurnalul de bancă. |
| Un angajat a plătit din avans de trezorerie. | Urmați [Decont de cheltuieli din avans de trezorerie (542) și diurnă](decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md). |
| Bonul rămâne **În plată**. | Verificați **Cont Plată** din jurnalul folosit. |

**Proces:** CB011
