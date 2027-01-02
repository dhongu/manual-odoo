# Consum de materiale pe proiect

Când materialele ies din stoc pentru o lucrare, bonul de consum poate fi legat de proiect. Astfel, costul materialelor apare în marja proiectului, alături de celelalte venituri și cheltuieli.

Articolul completează [Bonul de consum](bon-de-consum.md) cu legătura către proiect și cu returul materialelor nefolosite.

## Înainte de a începe

- Aplicația **Proiect** este instalată, iar în **Contabilitate → Configurare → Setări** este activată opțiunea **Contabilitate analitică**.
- Proiectul are un cont analitic, selectat în fișa lui, pagina **Setări**, grupul **Analitic**. La proiectele create manual, contul poate lipsi, deci verificați-l.
- Tipul de operație **Consume** are opțiunea **Costuri analitice** activată. Echipa de implementare o verifică înainte de prima folosire.
- Categoria materialului are contul de stoc și contul de cheltuieli verificate de contabil.

## 1. Creați bonul

- Deschideți **Inventar → Operații → Transferuri → Intern** și apăsați **Nou(ă)**.
- În **Tip operație**, selectați **Consume**, astfel încât materialele să iasă din stoc pe cheltuieli.
- Verificați **Locația destinație**, care trebuie să fie locația de consum.
- Adăugați fiecare material folosit și introduceți cantitatea în **Necesar**.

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

- Dacă bonul este în ciornă, apăsați **Marchează ca de făcut**.
- Verificați materialele și cantitățile de pe bon, apoi apăsați **Validează**.

Materialele ies din stoc, iar valoarea lor trece pe cheltuieli. În exemplu, 12 profile la 45 de lei înseamnă 540 de lei, în contul 6028.

![Nota contabilă a consumului, 6028 = 3028](images/cpr_03_nota.png)

În același timp, Odoo înregistrează 540 de lei pe contul analitic al proiectului.

## 4. Returnați materialele nefolosite

La sfârșitul lucrării, materialele rămase se întorc în stoc. Returul se face din bonul inițial, astfel încât costul proiectului scade cu aceeași valoare.

- Deschideți bonul de consum cu care au ieșit materialele și apăsați **Retur**.

Odoo creează direct un transfer nou, în starea **Ciornă**, pe același proiect.

- În coloana **Necesar** ①, introduceți cantitatea care se întoarce în depozit.
- Apăsați **Marchează ca de făcut** ②, apoi **Validează**.

![Transferul de retur, cu 2 profile din cele 12 consumate](images/cpr_04_retur.png)

Returnați materialele înainte de închiderea anului. Pentru un consum din anul anterior, întrebați întâi contabilul.

Odoo stornează consumul pentru cantitatea returnată, iar în exemplu cele două profile reduc costul cu 90 de lei.

## 5. Verificați costurile proiectului

- Deschideți **Proiect → Proiecte**, apăsați **⋮** pe cardul proiectului, apoi **Setări**.

Butonul **Costuri reale** arată toate costurile proiectului, fără să scadă returul. În exemplu, suma este 540 de lei.

![Fișa proiectului, cu 540 de lei pe butonul Costuri reale](images/cpr_06_proiect.png)

- Apăsați **Costuri reale** pentru a deschide raportul de marje al proiectului.

Raportul pune consumul la **Costuri** și returul la **Venit**. Returul nu este un venit contabil, ci reduce cheltuiala din contul 6028.

În exemplu, totalul este -450 de lei, adică 540 de lei consumați minus 90 returnați. Dacă proiectul are și alte venituri sau costuri, totalul este marja lui.

![Raportul de marje, cu consumul, returul și totalul de -450 de lei](images/cpr_07_costuri.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Câmpul **Proiect** nu apare pe bon. | Verificați dacă aplicația **Proiect** este instalată. |
| Bonul este validat, dar proiectul nu are costuri. | Verificați contul analitic al proiectului și opțiunea **Costuri analitice** a tipului de operație. Pentru bonul deja validat, faceți retur și reluați consumul. |
| Butonul **Costuri reale** nu apare. | Verificați că proiectul are cont analitic și că aveți drepturile necesare. |
| Materialele se folosesc pe mai multe proiecte. | Creați câte un bon pentru fiecare proiect, pentru că un bon are un singur proiect. |
| Returul se face cu un transfer separat. | Folosiți butonul **Retur** de pe bonul inițial, astfel încât returul să păstreze proiectul și valoarea consumului. |

## Articole conexe

- [Bon de consum](bon-de-consum.md)
- [Tablou de bord proiect](../proiecte/tablou-de-bord-proiect.md)

**Procese:** ST015, ST016
