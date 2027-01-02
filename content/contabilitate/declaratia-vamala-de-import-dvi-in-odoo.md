# Declarația vamală de import (DVI) în Odoo

La importul din afara Uniunii Europene, vama stabilește prin DVI taxa vamală și TVA-ul. Aceste sume nu apar pe factura furnizorului extern. Odoo le înregistrează printr-un cost adițional legat de recepție. Taxa vamală intră în costul mărfii. TVA-ul la import devine TVA deductibilă și nu schimbă costul, dacă firma are drept de deducere integral.

## Înainte de a începe

- Butonul **DVI** apare numai dacă funcția pentru declarația vamală de import este instalată.
- Completați **țara** în fișa furnizorului extern.
- Folosiți produse stocabile și treceți marfa prin recepție. Livrarea directă de la furnizor la client (dropship) nu permite DVI.
- Verificați categoria produselor în **Inventar → Configurare → Categorii**, din grupul **Produse**:
  - **Metodă de cost** ①: **Costul mediu (AVCO)** sau **Primul intrat primul ieșit (FIFO)**;
  - **Evaluarea stocurilor** ②: **Perpetuă (la facturare)**;
  - **Cont stoc** ③: contul mărfii, de exemplu 371000.

:::{warning}
Cu **Periodic (la închidere)**, DVI-ul se salvează, dar nu apare nicio notă contabilă. Costul nu crește și Odoo nu afișează niciun mesaj.
:::

![Categoria de produse cu cost mediu ponderat și evaluare perpetuă](images/dvi_01_categorie.png)

## 1. Creați comanda de achiziție

- Deschideți **Achiziții → Comenzi → Comenzi de achiziție** și apăsați **Nou(ă)**.
- Alegeți furnizorul extern ①, adăugați produsele, cantitățile și prețurile.
- Verificați coloana **Taxe** ②: pentru marfă din afara UE folosiți **0% EX G**.
- Confirmați comanda.

Dacă apare o taxă de 21%, verificați **Poziție fiscală** în pagina **Alte informații**.

![Comanda către furnizorul extern, cu taxa 0% EX G și butonul Recepție](images/dvi_02_comanda.png)

## 2. Validați recepția

- Din comandă, apăsați **Recepție** (③ în imaginea de mai sus) sau **Primire**.
- Verificați cantitățile și apăsați **Validează**.

Acum stocul are numai prețul furnizorului, fără taxa vamală.

## 3. Înregistrați factura furnizorului extern

- Deschideți **Achiziții → Comenzi → Comenzi de achiziție** și bifați comanda în listă.
- Apăsați **Creați facturi**.
- Completați **Data facturii** și **Referință factură**, apoi confirmați.

Butonul **DVI** apare ② numai pe facturile furnizor în starea **Postat** ①.

![Factura furnizorului extern, confirmată, cu butonul DVI](images/dvi_03_factura.png)

## 4. Completați DVI-ul

- Pe factură, apăsați **DVI**.
- Transcrieți sumele din declarație. Nu le calculați din factură.

| Câmp | Ce completați | Unde găsiți în declarație |
|---|---|---|
| **Număr DVI** ① | codul MRN, nu LRN | antet |
| **Data DVI** ② | data acceptării | antet |
| **Regim vamal** ③ | 4000 pentru TVA datorat la import | codul de regim, primele 4 cifre |
| **TVA la import** ④ | cota și regimul de plată | cota: poziția B00; regimul: documentul de plată sau certificatul de amânare |
| **Bază de impozitare** ⑤ | baza pe care vama a calculat TVA-ul | poziția B00 |
| **Valoare TVA la import** ⑥ | TVA-ul datorat | poziția B00 |
| **Taxă vamală** ⑦ | taxa vamală datorată | poziția A00 |

- Apăsați **Aplică** ⑧.

:::{warning}
Baza propusă este netul facturii, nu baza din declarație. Valoarea TVA nu se recalculează când schimbați baza sau cota. Corectați ambele sume.
:::

Dacă **Taxă vamală** rămâne 0, costul mărfii nu crește.

![Fereastra DVI completată cu datele din declarație](images/dvi_04_wizard.png)

Alegeți **TVA la import** după modul de plată:

- TVA plătit în vamă: taxa obișnuită, de exemplu **21% G**;
- TVA neplătit în vamă, de exemplu cu certificat de amânare valabil la data importului: **21% IMP AM** sau **11% IMP AM**.

## 5. Validați costul adițional

Odoo deschide un cost adițional în ciornă, cu numărul DVI ①, recepția în **Transferuri** ② și o linie **Taxă vamală**.

- Apăsați **Calculează** ③, sub total.
- În pagina **Cont evaluare stoc**, verificați repartizarea pe produse.
- Apăsați **Validează** ④.

**Aplică** doar creează costul adițional. Nota contabilă apare la **Validează**.

![Costul adițional DVI cu numărul declarației, recepția și butoanele Calculează și Validează](images/dvi_05_cost_aditional.png)

Pagina **Cont evaluare stoc** ① arată suma repartizată pe fiecare produs ②.

![Pagina Cont evaluare stoc, cu taxa vamală repartizată pe produs](images/dvi_09_evaluare.png)

## 6. Verificați nota contabilă și costul

Pe costul adițional, deschideți nota din **Notă contabilă**. **Referință** ① este numărul DVI, iar **Tip document** ② este **Import (DVI)**.

| Cont | Debit | Credit |
|---|---:|---:|
| 371000 Mărfuri | 500,00 | |
| 446200 Alte impozite, taxe și vărsăminte asimilate | | 500,00 |
| 442600 TVA deductibilă | 2.205,00 | |
| 446200 | | 2.205,00 |
| 473000 (baza TVA la import) | 10.500,00 | 10.500,00 |

Contul 473 se închide pe aceeași notă. El duce baza importului în decontul de TVA: rândul 24 pentru cota de 21% plătită în vamă.

Cu **21% IMP AM**, linia de TVA este 4426 = 4427. Nu apare datorie la buget pentru TVA, dar taxa vamală rămâne de plată. În decont, TVA apare pe rândurile 7 și 22.

![Nota contabilă cu numărul DVI ca referință și liniile de taxă vamală și TVA](images/dvi_06_nota.png)

În exemplu, costul unitar crește de la 100 la 105 lei (100 de bucăți, taxă vamală 500 lei). La plata către vamă, reconciliați pe contul 446200, după numărul DVI.

### Marfă vândută înainte de DVI

Dacă o parte din marfă a ieșit din stoc înainte de DVI, Odoo trece pe cheltuială partea ei din taxa vamală.

În exemplu, din 100 de bucăți s-au livrat 40, iar taxa vamală este de 500 lei:

| Operațiune | Debit | Credit | Sumă (lei) |
|---|---|---|---:|
| Taxa vamală, toată marfa | 371000 | 446200 | 500,00 |
| Partea mărfii livrate (40 de bucăți) | 607000 | 371000 | 200,00 |

Costul celor 60 de bucăți rămase crește la 105 lei.

Contul 607 din exemplu este contul de cheltuieli al produsului. La materii prime, de exemplu, este 601.

:::{note}
Nota are data DVI-ului. Dacă marfa s-a vândut în altă lună, stabiliți prin politica contabilă luna cheltuielii.
:::

Pentru deducere, păstrați DVI-ul pe numele firmei. Dacă TVA s-a plătit în vamă, păstrați și dovada plății.

Continuarea, cu pașii 7–8, este în [Onorariul comisionarului și urmărirea declarațiilor](dvi-comisionar-vamal-si-urmarire.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu apare butonul **DVI**. | Confirmați factura. Verificați că funcția este instalată. |
| Nu apare nicio notă contabilă. | Verificați **Evaluarea stocurilor** pe categoria produsului. |
| Taxa vamală ajunge pe alt cont decât 371. | Corectați **Cont stoc** pe categorie înainte de următorul DVI. |
| Odoo refuză validarea, deoarece contul de stoc nu poate primi taxe vamale. | Mesajul apare când marfa a ieșit din stoc înainte de DVI. Corectați **Cont stoc** pe categorie: 301, 302, 303, 371 sau 381. |
| Factura este în valută. | Transcrieți din DVI sumele în lei. Vama folosește cursul vamal, iar factura se înregistrează la cursul BNR. Nu corectați diferența dintre ele. |
| Ați greșit sumele și ați validat. | Costul validat nu se anulează. Stabiliți prin politica contabilă nota de corecție. |
| Importul este scutit, urmat de livrare în alt stat UE. | La **Regim vamal**, alegeți 4200. Verificați întâi condițiile de scutire. |

**Proces:** CB027
