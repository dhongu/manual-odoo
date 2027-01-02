# Contabilitate analitică și bugete

Contabilitatea analitică arată pentru ce s-au făcut veniturile și cheltuielile: un departament, un proiect sau un centru de cost. Ea folosește aceleași documente ca evidența financiară, deci nu introduceți datele de două ori.

Articolul folosește un exemplu cu trei centre de cost: Magazin, Depozit și Administrativ.

## Înainte de a începe

- În **Contabilitate → Configurare → Setări** este activată opțiunea **Contabilitate analitică**.
- Pentru bugete, este activată și opțiunea **Managementul bugetului**.
- Ați stabilit cu conducerea ce urmăriți și cine completează informația pe documente.

## 1. Creați planul analitic

Un plan grupează conturile după un criteriu. Puteți avea mai multe planuri, de exemplu unul pentru centre de cost și altul pentru proiecte, iar o cheltuială poate apărea în fiecare dintre ele.

- Deschideți **Contabilitate → Configurare → Planuri Analitice** și apăsați **Nou(ă)**.
- Introduceți numele planului, de exemplu **Centre de cost**.
- Selectați **Aplicabilitate implicită** ①:
  - **Facultativ**, dacă utilizatorul poate lăsa câmpul gol;
  - **Obligatoriu**, dacă documentul nu se poate confirma fără el;
  - **Indisponibil**, dacă planul nu se folosește pe documente.

![Planul Centre de cost, cu aplicabilitatea implicită și conturile analitice](images/anl_01_plan.png)

În pagina **Aplicabilitate** puteți stabili reguli mai precise, pe tip de document sau pe prefix de cont. De exemplu, planul poate fi obligatoriu numai pe facturile de furnizor.

## 2. Creați conturile analitice

- În plan, apăsați **Conturi analitice** ②, apoi **Nou(ă)**.
- Introduceți numele contului și o referință scurtă, pe care utilizatorii o pot căuta ușor pe documente.

![Lista conturilor analitice din planul Centre de cost, cu soldurile lor](images/anl_02_conturi.png)

Nu folosiți conturile analitice în locul conturilor contabile. Salariile sau energia se văd deja din planul de conturi, iar analiticul spune doar cărei activități îi aparțin.

## 3. Repartizați o factură

- Pe linia facturii, apăsați în coloana **Analitic** ① pentru a deschide fereastra de repartizare.
- Selectați contul și introduceți procentul ②, apoi adăugați câte o linie pentru fiecare cont analitic.
- Verificați că totalul planului este 100%, apoi închideți fereastra și confirmați factura.

Dacă folosiți des aceeași împărțire, apăsați **Model Nou** în fereastră, pentru a crea un model, ca la pasul 4.

![Factura de curățenie, repartizată 60% pe Magazin și 40% pe Depozit](images/anl_03_linie.png)

În exemplu, factura de 1.200 de lei se împarte în 720 de lei pentru Magazin și 480 de lei pentru Depozit. Repartizarea folosește valoarea fără TVA.

Dacă nu vedeți coloana, afișați-o din pictograma de la capătul antetului. Același câmp există și pe comenzi, pe notele contabile și pe modelele de reconciliere.

## 4. Automatizați repartizarea

Pentru cheltuielile care se împart mereu la fel, creați un model, astfel încât Odoo să completeze singur analiticul.

- Deschideți **Contabilitate → Configurare → Modele de distribuție analitică** și apăsați **Nou(ă)**.
- Completați condiția după care se aplică modelul: **Prefixuri conturi** ①, **Partener** sau **Produs**.
- În **Distribuție analitică** ②, introduceți conturile analitice și procentele lor.

![Modelul care repartizează cheltuielile cu prefixul 605 pe trei centre de cost](images/anl_04_model.png)

Modelul din exemplu se aplică pe liniile cu conturi care încep cu 605. Odoo completează liniile noi, iar utilizatorul poate schimba repartizarea înainte de confirmare.

## 5. Creați un buget

Bugetul compară sumele planificate cu cele înregistrate pe conturile analitice, astfel încât vedeți cât mai puteți cheltui.

- Deschideți **Contabilitate → Contabilitate → Buget analitic** și apăsați **Nou(ă)**.
- Introduceți numele bugetului, apoi selectați **Tip buget** ① și **Perioadă** ②.
- Adăugați câte o linie pentru fiecare cont analitic și completați suma planificată în **Angajament** ③.
- Apăsați **Deschideți** pentru ca Odoo să înceapă compararea cu sumele înregistrate.

![Bugetul anului 2027, cu suma planificată, angajamentele și realizatul pe centre de cost](images/anl_05_buget.png)

Coloana **Realizat** ④ arată sumele din facturile și notele confirmate. Coloana **Angajamente** adaugă și comenzile de achiziție confirmate, astfel încât vedeți din timp o depășire.

:::{note}
Numele coloanelor seamănă. **Angajament** este suma pe care ați planificat-o, iar **Angajamente** este calculată de Odoo.
:::

- Apăsați **Raport buget** ⑤ pentru analiza pe perioade și pe conturi.

Când planul se schimbă în timpul anului, apăsați **Revizuire**. Odoo creează o versiune nouă și o păstrează pe cea veche.

## 6. Analizați rezultatele

- Deschideți **Contabilitate → Raportare → Raport analitic**, care arată sumele pe luni.
- Păstrați filtrul **Conturi de profit și pierdere** ① pentru a vedea numai veniturile și cheltuielile, și verificați filtrul de perioadă.
- Apăsați pe rândul **Total** ② și selectați planul, pentru a detalia pe centre de cost.

![Raportul analitic, cu totalurile pe Magazin și pe Depozit](images/anl_06_raport.png)

Cheltuielile apar cu minus, iar veniturile cu plus. Pentru detaliu pe fiecare document, folosiți **Contabilitate → Contabilitate → Elemente Analitice**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Totalul raportului analitic este mai mic decât cheltuielile din balanță. | Unele linii nu au analitic. Căutați-le în **Contabilitate → Examinare → Elemente de jurnal** și completați distribuția. |
| Factura confirmată are o repartizare greșită. | Schimbați distribuția pe linia facturii. Notele financiare rămân aceleași, dar verificați dacă perioada este blocată. |
| Factura nu se poate confirma din cauza distribuției analitice. | Un plan este obligatoriu. Completați 100% pe acel plan. |
| Doriți costurile unui proiect. | Legați proiectul de un cont analitic și folosiți acel cont pe documente. |
| Modelul nu completează linia. | Verificați prefixul contului, partenerul și compania din model. |

## Articole conexe

- [Rapoarte standard Odoo](rapoarte-standard-odoo.md)
- [Modele de reconciliere](modele-de-reconciliere.md)

**Proces:** CB021
