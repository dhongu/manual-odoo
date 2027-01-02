# Subvenții și fonduri nerambursabile

O finanțare nerambursabilă (de exemplu PNRR sau fonduri structurale) se urmărește pe un contract de finanțare. Pe contract țineți bugetul, tranșele, cererile de rambursare și trecerea subvenției în venituri.

## Înainte de a începe

- Ecranele apar numai dacă funcția pentru granturi este instalată la dumneavoastră.
- Creați finanțatorul în **Contacte**, ca societate.
- Creați contul analitic al proiectului în **Contabilitate → Configurare → Contabilitate analitică**.
- Verificați tipul conturilor 475110 și 475120. Tipul corect este **Datorii Curente**, respectiv **Pasivele Imobilizate**, nu **Alte venituri**.

:::{important}
Cu tipul **Alte venituri**, subvenția amânată apare în rezultat. Cereți contabilului să corecteze tipul înainte de prima tranșă.
:::

## 1. Creați contractul de finanțare

- Deschideți **Contabilitate → Raportare → Granturi → Contracte finanțare** și apăsați **Nou(ă)**.
- Completați **Număr contract finanțare**, **Finanțator** și **Program finanțare**.
- La **Tip subvenție**, selectați ce finanțează contractul: active, cheltuieli, dobânzi sau mixtă.
- Completați **Data start proiect**, **Data finalizare proiect**, **Valoare nerambursabilă totală** și **Valoare totală proiect**.
- Selectați **Cont venituri amânate**, **Cont venituri recunoscute**, **Cont bancă (tranșe)** și **Cont analitic proiect**.

Odoo nu completează singur conturile. Pentru active, folosiți 475 și 758400. Pentru cheltuieli și dobânzi, folosiți 472 și contul 741 potrivit, nu 131 sau 132.

Contul 475110 este pentru partea care devine venit în cel mult un an, iar 475120 pentru rest. Contractul are un singur cont, deci contabilul face împărțirea prin notă, cel târziu la sfârșitul anului.

![Contractul AE 001 cu finanțatorul, valoarea nerambursabilă și conturile completate](images/sub_01_contract.png)

Exemplu: 50.000 lei nerambursabil dintr-un proiect de 100.000 lei. **Procent nerambursabil (%)** devine 50.

## 2. Definiți bugetul și excluderile

- În pagina **Buget pe categorii**, apăsați **Adăugă o linie** pentru fiecare categorie aprobată.
- Completați categoria, bugetul, conturile eligibile și pragul de alertă (implicit 90).
- La **Conturi excluse explicit**, adăugați 442600, dacă TVA este deductibilă.
- La **Furnizori afiliați excluși**, adăugați firmele care nu intră în cererea de rambursare.

O categorie fără conturi eligibile nu apare în cererile de rambursare.

## 3. Aprobați și activați contractul

- După semnare, apăsați **Aprobă**. Starea devine **Contractat**.
- La începerea proiectului, apăsați **Activează**. Starea devine **În derulare**.

![Contractul în ciornă, cu butonul Aprobă și contul 442600 exclus](images/sub_02_buget_excluderi.png)

## 4. Înregistrați tranșa primită

:::{warning}
**Contabilizează** postează direct nota de încasare în bancă. Folosiți butonul numai după ce banii au intrat.
:::

- În pagina **Tranșe primite**, apăsați **Adăugă o linie**.
- Completați **Denumire tranșă**, **Data primirii** și **Sumă primită**, apoi salvați.
- Pe linie, apăsați **Contabilizează**.

![Tranșa 1 în ciornă, cu butonul Contabilizează](images/sub_03_transa.png)

Nota din exemplu:

| Cont | Debit | Credit |
|---|---:|---:|
| 512100 Conturi la bănci în lei | 20.000,00 | |
| 475110 Subvenții pentru investiții | | 20.000,00 |

Dacă încasarea apare și în extrasul bancar, nu o înregistrați a doua oară. Cereți contabilului cum se reconciliază linia de extras cu nota tranșei.

Odoo 20 nu înregistrează creanța pentru o sumă cuvenită, dar neîncasată. Contabilul o înregistrează manual (445100 = 475110 sau 475120).

:::{warning}
Dacă există această notă, **Contabilizează** pe tranșă dublează contul 475. Stabiliți înainte cum se închide creanța.
:::

## 5. Înregistrați cheltuielile și actualizați eligibilitatea

- Înregistrați facturile în **Contabilitate → Furnizori → Facturi**.
- Pe liniile proiectului, completați la **Analitic** contul analitic al proiectului, apoi confirmați.
- Pe contract, apăsați **Actualizează eligibilitate**.
- Verificați **Realizat (RON)** în pagina **Buget pe categorii**.

![Bugetul cu sumele realizate de 30.000 și 18.500 lei](images/sub_04_eligibilitate.png)

Facturile fără analitic nu se numără. La atingerea pragului de alertă, contractul primește o activitate de avertizare.

## 6. Recunoașteți venitul din subvenție

Subvenția devine venit treptat: la active, odată cu amortizarea; la cheltuieli, odată cu cheltuielile acoperite.

- În pagina **Recunoașteri venituri**, apăsați **Adăugă o linie**.
- Completați **Descriere**, **Data** (ultima zi a lunii) și **Sumă recunoscută**, apoi salvați.
- Apăsați **Contabilizează**. Nota se postează direct.

![Recunoașterea de 673,61 lei în ciornă, cu butonul Contabilizează](images/sub_05_recunoastere.png)

Exemplu: active de 48.500 lei amortizate în 36 de luni dau 1.347,22 lei pe lună. La 50%, venitul lunar este 673,61 lei.

Suma urmează amortizarea, chiar dacă ați încasat doar o tranșă. În exemplu, din 24.250 lei cuveniți s-au încasat 20.000 lei. Diferența de 4.250 lei trebuie încasată sau înregistrată drept creanță.

| Cont | Debit | Credit |
|---|---:|---:|
| 475110 Subvenții pentru investiții | 673,61 | |
| 758400 Venituri din subvenții pentru investiții | | 673,61 |

:::{important}
Odoo nu verifică dacă suma depășește venitul rămas amânat. Comparați suma cu **Rămas amânat (475/131)**. Câmpul arată numai tranșele contabilizate din contract, nu și creanța înregistrată manual.
:::

Există și o acțiune programată de recunoaștere lunară pentru subvențiile de active, dezactivată implicit. Ea calculează după durata proiectului, nu după amortizare. Activați-o numai cu acordul contabilului.

Continuarea, cu pașii 7–9, este în [Cererea de rambursare și finalizarea](subventii-cereri-de-rambursare.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați contabilizat o tranșă greșită. | Contractul nu are buton de anulare pentru tranșă. Cereți contabilului corecția notei. |
| Realizat rămâne zero. | Verificați contul analitic de pe facturi și conturile eligibile ale categoriei. |

**Proces:** CB036
