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

- În **Furnizor**, selectați magazinul. Puteți căuta după nume sau după codul fiscal de pe bon.
- În **Data facturii**, completați data de pe bon.
- Dacă există mai multe jurnale de achiziții, selectați **Jurnal**.
- Apăsați **Adăugă o linie** și selectați produsul.
- Bonul arată prețul cu TVA, deci apăsați **Cu taxe** și completați **Preț** cu suma de pe bon.
- Verificați **Taxe** și totalul cu bonul.

![Bonul completat, cu furnizorul, data, jurnalul, linia și butonul Cu taxe încadrate](images/bfc_03_completare.png)

În exemplu, suma de 121 lei se împarte în 100 lei bază și 21 lei TVA.

## 4. Confirmați bonul

- Apăsați **Confirmă**.

:::{warning}
Confirmarea postează nota contabilă. Verificați suma, data și contul înainte de confirmare.
:::

## 5. Plătiți bonul

- Apăsați **Plătește**.

![Bonul confirmat, cu butonul Plătește încadrat](images/bfc_04_bon_confirmat.png)

- În **Jurnal**, selectați **Casă**.
- Verificați **Valoare** și **Data plății**.
- Apăsați **Crează plata**.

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
| Plata în numerar | 401100 | 531100 | 121 lei |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul nu are CUI-ul firmei sau CUI-ul este scris de mână. | Nu deduceți TVA pe baza lui. Cereți factură sau întrebați contabilul cum înregistrați cheltuiala. |
| Firma nu este plătitoare de TVA. | Înregistrați bonul fără TVA deductibilă. |
| Plătiți în numerar sume mari. | Limita este de 5.000 lei pe zi către un furnizor și 10.000 lei pe zi în total. La magazinele cash and carry, limita este de 10.000 lei pe zi. Restul se plătește prin bancă sau cu cardul. |
| Bonul este pentru combustibil sau protocol. | Deducerea poate fi limitată. De exemplu, la vehiculele folosite și personal se deduce 50% din TVA. Stabiliți contul și taxa cu contabilul. |
| Ați plătit cu cardul firmei. | La plată, selectați jurnalul de bancă. |
| Un angajat a plătit din avans de trezorerie. | Urmați articolul despre decontul din avans de trezorerie. |
| Bonul rămâne **În plată**. | Verificați **Cont Plată** din jurnalul folosit. |

**Proces:** CB011
