# Bunuri oferite ca protocol

Cadourile pentru clienți, cafeaua pentru întâlniri sau alte bunuri oferite gratuit în scop de protocol ies din stoc fără factură. Valoarea lor se înregistrează pe contul 6231 „Cheltuieli de protocol”.

Articolul folosește un transfer intern separat, astfel încât protocolul să nu se amestece cu [bonurile de consum](../inventar/bon-de-consum.md). Nota contabilă apare dacă în baza dumneavoastră este instalată contabilitatea de stoc românească.

## Înainte de a începe

- În **Inventar → Configurare → Setări** este selectată opțiunea **Locații de stocare**.
- Ați cumpărat bunurile și ați confirmat recepția și factura furnizorului.
- Contabilul a stabilit conturile și modul în care urmăriți plafoanele fiscale.

## 1. Creați categoria bunurilor de protocol

Contul de cheltuieli vine din categoria produsului. O categorie separată trimite automat bunurile pe 6231, fără să schimbați conturile celorlalte produse.

- Deschideți **Contabilitate → Configurare → Categorii de produse** și apăsați **Nou(ă)**.
- La **Evaluarea stocurilor** ①, selectați **Perpetuă (la facturare)**, pentru ca fiecare ieșire să creeze nota contabilă.
- În **Cont de cheltuieli** ②, selectați 623100.
- În **Cont stoc** ③, selectați contul bunurilor, de exemplu 302800.

![Categoria Bunuri pentru protocol, cu evaluarea perpetuă și conturile 623100 și 302800](images/prt_01_categorie.png)

- Salvați, apoi selectați această categorie pe fișa fiecărui produs cumpărat pentru protocol.

## 2. Creați locația și tipul de operație

Faceți această configurare o singură dată, astfel încât utilizatorii să aleagă apoi numai operația și produsele.

- În **Inventar → Configurare → Gestiunea depozitului → Locații**, creați locația **Protocol**, cu **Tip Locație** **Consum**.
- În **Inventar → Configurare → Gestiunea depozitului → Tipuri operații**, creați operația **Protocol**.
- La **Tip operație** ①, selectați **Transfer intern**, deoarece bunurile nu pleacă prin vânzare.
- La **Locația sursă** ②, selectați gestiunea din care ies bunurile, iar la **Locația destinație** ③, selectați **Protocol**.

![Tipul de operație Protocol, cu locația sursă și locația destinație](images/prt_02_tip_operatie.png)

## 3. Scoateți bunurile din stoc

- Deschideți **Inventar → Operații → Transferuri → Intern** și apăsați **Nou(ă)**.
- La **Tip operație** ①, selectați **Protocol** și verificați **Locația destinație** ②.
- Adăugați produsele oferite și cantitățile lor ③.
- În pagina **Notă**, scrieți scopul și persoanele sau firmele care au primit bunurile.
- Apăsați **Marchează de efectuat** pentru a rezerva stocul, apoi **Validează**.

![Transferul de protocol efectuat, cu produsul și butonul Elemente jurnal](images/prt_03_transfer.png)

Starea devine **Efectuat**, iar stocul scade. Păstrați documentul semnat împreună cu justificarea scopului.

## 4. Verificați nota contabilă

- Pe transferul efectuat, apăsați **Elemente jurnal** ④ pentru a vedea conturile folosite.

![Nota contabilă a protocolului, cu debit 623100 și credit 302800](images/prt_04_nota.png)

În exemplu, 5 clienți au primit câte un pachet cu costul de 80 de lei, iar nota este 6231 = 3028, cu 400 de lei. Contul creditat este cel din **Cont stoc**, pe care îl alege contabilul.

Nota nu conține TVA, care de regulă a fost dedusă la cumpărare, pe factura furnizorului. La băuturi alcoolice și produse din tutun, întrebați contabilul, deoarece TVA de regulă nu se deduce.

## 5. Urmăriți plafoanele fiscale

Cheltuielile de protocol au plafoane, pe care Odoo nu le verifică atunci când validați transferul. Contabilul le calculează la sfârșitul perioadei.

- **Impozitul pe profit:** protocolul este deductibil în limita a 2% din profitul contabil, la care se adaugă impozitul pe profit și cheltuielile de protocol. Partea care depășește limita este nedeductibilă.
- **TVA:** un cadou de cel mult 100 de lei, fără TVA, nu este livrare taxabilă. Limita se aplică pe fiecare cadou, chiar dacă el cuprinde mai multe bunuri. Pentru un cadou mai scump se colectează TVA pe partea care depășește 100 de lei, dacă TVA a fost dedusă la cumpărare.

Pentru a vedea totalul, deschideți [fișa contului](fisa-de-cont.md) 623100 pe anul curent.

Pentru cadourile peste limită, contabilul întocmește autofactura și înregistrează TVA colectată, 635 = 4427, în decontul perioadei în care le-ați oferit. Această TVA intră și ea în calculul limitei de 2%.

Pentru impozitul pe profit, vedeți [Calculul impozitului pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nota contabilă are alt cont de cheltuieli decât 6231. | Produsul are altă categorie. Schimbați categoria înainte de transfer și cereți contabilului corectarea notei existente. |
| Oferiți ca protocol o marfă care se și vinde. | Categoria mărfii are contul 607. Întrebați contabilul cum se trece valoarea pe 6231. |
| Protocolul este o masă la restaurant sau alt serviciu. | Nu există stoc. Înregistrați factura furnizorului direct pe 623100. |
| Firma plătește impozit pe veniturile microîntreprinderilor. | Plafonul de la impozitul pe profit nu se aplică. Limita de 100 de lei pentru TVA rămâne de verificat. |
| Cadourile sunt pentru angajați. | Nu sunt protocol și au alte reguli fiscale. Întrebați contabilul. |
| Transferul a fost validat din greșeală. | Folosiți **Retur** pe transferul efectuat, apoi verificați nota inversă. |

## Articole conexe

- [Bon de consum](../inventar/bon-de-consum.md)
- [Calculul impozitului pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md)

**Proces:** CB017
