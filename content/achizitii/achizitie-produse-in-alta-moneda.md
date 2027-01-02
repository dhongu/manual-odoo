# Achiziție produse în altă monedă

Acest articol descrie cumpărarea de produse într-o altă monedă decât leul, de exemplu în EUR. Odoo convertește valorile în lei la cursul din sistem.

Fluxul folosește aplicațiile **Achiziții**, **Inventar** și **Facturare** (sau **Contabilitate**).

## Înainte de a începe

- Moneda este activă și are cursuri în **Contabilitate → Configurare → Contabilitate → Valute**.
- Odoo folosește cursul din ziua documentului. Dacă lipsește, folosește ultimul curs anterior.
- Pentru facturi, recepții și plăți se aplică ultimul curs BNR publicat înainte de ziua documentului.
- Verificați în **Valute** că fiecare curs are data zilei următoare publicării.
- Pe furnizor, în pagina **Vânzări & Achiziții**, puteți completa **Monedă furnizor**. Cererile noi preiau moneda automat.
- Categoria produsului stabilește conturile de stoc.

În exemplu, cursul este 5,10 lei la data facturii și 5,12 lei la plată.

## 1. Creați cererea de ofertă în EUR

- Deschideți **Achiziții → Comenzi → Cereri de ofertă** și apăsați **Nou(ă)**.
- Selectați **Furnizor**. Verificați **Moneda** și modificați-o, dacă este necesar.
- Adăugați produsele, apoi completați **Cantitate** și **Preț unitar** în moneda aleasă.
- Pentru a trimite cererea la furnizor, apăsați **Trimiteți CdO**.
- Apăsați **Confirmă comanda**.

Totalul comenzii apare în moneda comenzii. Dedesubt, între paranteze, apare totalul în lei la cursul zilei.

![Cerere de ofertă în EUR, cu furnizorul, moneda, prețul unitar și butoanele de trimitere și confirmare](images/ac004_01_cerere_de_oferta.png)

## 2. Primiți produsele

- Pe comanda confirmată, apăsați **Primire** sau butonul inteligent **Recepție**.

![Comanda de achiziție în EUR confirmată, cu butonul Primire](images/ac004_02_comanda_confirmata.png)

- Verificați cantitățile și apăsați **Validează**.

![Recepția pregătită, cu butonul Validează](images/ac004_03_receptie.png)

Fără bifa **Recepție pe aviz**, recepția nu are notă contabilă.

Dacă marfa sosește înaintea facturii, bifați **Recepție pe aviz**: marfa se înregistrează la cursul recepției. Dacă factura nu sosește până la sfârșitul lunii, anunțați contabilul.

## 3. Creați și confirmați factura

- Pe comandă, apăsați **Încarcă factură** și alegeți fișierul primit. Alternativ, folosiți **Creați facturi** din lista comenzilor.
- Completați **Data facturii** și **Referință factură**.
- Verificați **Moneda** și cursul afișat sub monedă.
- Apăsați **Confirmă**.

:::{warning}
Odoo folosește cursul de la **Data facturii**. Pentru marfă, regula contabilă cere cursul BNR de la data recepției.
:::

Dacă cele două cursuri diferă, anunțați contabilul înainte de confirmare. Nu modificați singur cursul: se schimbă și TVA-ul.

![Factura furnizorului în EUR, cu data facturii, referința, moneda și butonul Confirmă](images/ac004_04_factura_in_eur.png)

## 4. Verificați poziția fiscală

Regimul de TVA depinde de:

- locul din care pleacă marfa;
- codul de TVA al furnizorului;
- înregistrarea firmei dumneavoastră în scopuri de TVA.

- Pe factură, deschideți pagina **Alte informații**.
- Verificați câmpul **Poziție fiscală**.

În exemplu, furnizorul nu facturează TVA, iar poziția este **Schema intracomunitară (TVA)**. Firma înregistrează aceeași sumă ca TVA colectată și deductibilă. Cereți contabilului poziția corectă.

![Pagina Alte informații a facturii, cu poziția fiscală](images/ac004_05_pozitie_fiscala.png)

## 5. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal**. Sumele din **Debit** și **Credit** sunt în lei.

În exemplu, factura de 2.000 EUR, la cursul 5,10, generează:

| Cont | Debit | Credit |
|---|---|---|
| 371000 Mărfuri | 10.200 lei | |
| 442600 TVA deductibilă | 2.142 lei | |
| 442700 TVA colectată | | 2.142 lei |
| 401100 Furnizori | | 10.200 lei |

Valoarea mărfii în stoc rămâne 10.200 lei.

![Elementele de jurnal ale facturii în EUR, cu sumele în lei](images/ac004_06_note_contabile.png)

## 6. Diferențele de curs la plată

Când plătiți factura la alt curs, Odoo generează o notă de diferență de curs. Nota apare când reconciliați plata cu factura în extrasul bancar.

- Dacă la plată cursul este mai mare decât la factură: **665** debit, **401** credit.
- Dacă este mai mic: **401** debit, **765** credit.

În exemplu, plata la 5,12 lei dă o pierdere de 40 lei. Factura neplătită la sfârșitul lunii se reevaluează de contabil. El folosește cursul BNR din ultima zi bancară a lunii. În Odoo, acest curs poate avea data primei zile din luna următoare.

![Nota de diferență de curs, cu pierderea pe contul 665](images/ac004_07_diferenta_de_curs.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu puteți selecta moneda. | Activați moneda în **Valute**. |
| Cursul de pe factură nu se potrivește. | Verificați **Valute** și cereți contabilului să confirme cursul. |
| Cursurile de la recepție și factură diferă, fără bifa de aviz. | Odoo aduce marfa la cursul facturii. Contabilul stabilește dacă diferența se corectează. |
| Recepție pe aviz, factură în EUR. | Diferența de curs merge pe 765 sau 665. |
| Marfa din UE sosește fără factură. | Anunțați contabilul. Dacă factura nu vine până pe 15 ale lunii următoare, el emite autofactură pentru TVA. |
| Furnizorul este din afara UE. | TVA-ul și taxele vamale se înregistrează după declarația vamală (DVI), la cursul din vamă. |

Dacă furnizorul stabilește prețul în EUR, dar facturează în lei, vedeți [Comandă în EUR, factură în lei](comanda-in-eur-factura-in-lei.md).

**Proces:** AC004
