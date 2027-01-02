# Consum de materiale pe proiect

Când materialele ies din stoc pentru o lucrare, bonul de consum poate fi legat de proiect. Astfel, costul materialelor apare în rentabilitatea proiectului, alături de celelalte venituri și cheltuieli.

Articolul completează [Bonul de consum](bon-de-consum.md) cu legătura către proiect și cu returul materialelor nefolosite.

## Înainte de a începe

- Aplicația **Proiect** este instalată, iar proiectul are un cont analitic.
- Contabilitatea analitică este activată în **Contabilitate → Configurare → Setări**.
- Tipul de operație **Consume** are opțiunea **Costuri analitice** activată. Echipa de implementare o verifică înainte de prima folosire.
- Categoria materialului are contul de stoc și contul de cheltuieli verificate de contabil.

## 1. Creați bonul

- Deschideți **Inventar → Operații → Transferuri → Intern** și apăsați **Nou(ă)**.
- În **Tip operație** ①, selectați **Consume**, astfel încât materialele să iasă din stoc pe cheltuieli.
- Verificați **Locația destinație** ②, care trebuie să fie locația de consum.
- Adăugați fiecare material folosit și introduceți cantitatea în **Necesar** ③.

![Bonul de consum pentru 12 profile, cu tipul de operație și locația de consum](images/cpr_01_bon.png)

Numele tipului de operație poate fi diferit în baza dumneavoastră, de exemplu **Consum**.

## 2. Alegeți proiectul

- Deschideți pagina **Informații suplimentare**, unde se află datele despre proiect.
- În **Proiect** ①, selectați proiectul pentru care se folosesc materialele.

![Pagina Informații suplimentare, cu proiectul selectat](images/cpr_02_proiect.png)

:::{important}
Selectați proiectul înainte de validare, deoarece Odoo înregistrează costul proiectului în momentul validării.
:::

## 3. Validați consumul

- Dacă bonul este în ciornă, apăsați **Marchează de efectuat**.
- Verificați materialele și cantitățile de pe bon, apoi apăsați **Validează**.

Materialele ies din stoc, iar valoarea lor trece pe cheltuieli. În exemplu, 12 profile la 45 de lei înseamnă 540 de lei, în contul 6028.

![Nota contabilă a consumului, 6028 = 3028](images/cpr_03_nota.png)

În același timp, Odoo înregistrează 540 de lei pe contul analitic al proiectului.

## 4. Returnați materialele nefolosite

La sfârșitul lucrării, materialele rămase se întorc în stoc. Returul se face din bonul inițial, astfel încât costul proiectului scade cu aceeași valoare.

- Deschideți bonul de consum cu care au ieșit materialele și apăsați **Retur**.
- Introduceți cantitatea care se întoarce în depozit ①, apoi apăsați **Retur** ②.

![Fereastra de retur, cu 2 profile din cele 12 consumate](images/cpr_04_retur.png)

- Pe transferul nou, verificați că proiectul este completat, apoi apăsați **Validează**.

Odoo stornează consumul pentru cantitatea returnată, iar în exemplu cele două profile reduc costul cu 90 de lei.

## 5. Verificați costurile proiectului

- Deschideți aplicația **Proiect** pentru a verifica valoarea materialelor consumate.
- Apăsați meniul cu trei puncte de pe cardul proiectului, apoi **Tablou de bord**.

![Tabloul de bord al proiectului, cu 450 de lei costuri cu materialele](images/cpr_06_tablou.png)

Secțiunea **Rentabilitatea** arată materialele la valoarea rămasă după retur: 540 de lei consumați minus 90 de lei returnați. Apăsați **Materiale** pentru a vedea documentele.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Câmpul **Proiect** nu apare pe bon. | Verificați dacă aplicația **Proiect** este instalată. |
| Bonul este validat, dar proiectul nu are costuri. | Verificați contul analitic al proiectului și opțiunea **Costuri analitice** a tipului de operație. Pentru bonul deja validat, faceți retur și reluați consumul. |
| Secțiunea **Rentabilitatea** nu apare. | Proiectul nu este facturabil, deci activați opțiunea **Facturabil** în setările lui. |
| Materialele se folosesc pe mai multe proiecte. | Creați câte un bon pentru fiecare proiect, pentru că un bon are un singur proiect. |
| Returul se face cu un transfer separat. | Folosiți butonul **Retur** de pe bonul inițial, astfel încât returul să păstreze proiectul și valoarea consumului. |

## Articole conexe

- [Bon de consum](bon-de-consum.md)

**Procese:** ST015, ST016
