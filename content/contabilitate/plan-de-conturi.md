# Administrarea planului de conturi

Planul de conturi românesc se încarcă odată cu localizarea fiscală a companiei. Contabilul îl completează cu analiticele firmei și stabilește regulile care împiedică înregistrările pe conturi greșite.

## Înainte de a începe

- Localizarea fiscală a companiei este **România** (vedeți [Configurarea inițială a companiei](../administrare/configurare-initiala.md)).
- Aveți dreptul **Administrator** în aplicația **Contabilitate**.
- Aveți lista conturilor analitice folosite de firmă.

## 1. Deschideți planul de conturi

- Deschideți **Contabilitate → Configurare → Contabilitate → Plan de Conturi**, unde se află toate conturile companiei.
- Apăsați pe o clasă din stânga, de exemplu **4**, pentru a vedea numai conturile ei.
- Căutați codul sau denumirea contului înainte de a crea unul nou, ca să nu îl dublați.

![Planul de conturi cu clasele în stânga și lista conturilor](images/plan_01_lista.png)

## 2. Creați un cont analitic

Un analitic separă sumele unui cont, de exemplu pe bănci sau pe feluri de cheltuieli.

- Apăsați **Nou(ă)** și deschideți contul pentru a-i vedea toate câmpurile.
- Completați denumirea și codul ①, pornind de la codul contului sintetic.
- La **Tip** ②, alegeți același tip ca la conturile din aceeași grupă. Tipul decide unde apare contul în rapoarte.
- Bifați **Permite reconciliere** ③ la conturile pe care urmăriți ce s-a închis și ce a rămas deschis.
- Salvați contul, apoi verificați că apare în lista clasei lui.

![Fișa unui cont cu codul, tipul, reconcilierea și bifa Cont sintetic](images/plan_02_cont.png)

:::{warning}
Nu schimbați codul sau tipul unui cont folosit. Modificarea se vede și în rapoartele lunilor închise.
:::

## 3. Marcați conturile sintetice

Dacă un cont are analitice, înregistrările se fac pe analitice. Marcajul spune aplicației care conturi nu primesc înregistrări directe.

- Deschideți contul și bifați **Cont sintetic** ④.
- Bifați **Analitic obligatoriu** la conturile pentru care cereți distribuția analitică, de exemplu pe proiect sau pe departament.

Marcajele nu au efect până când nu activați regulile de la pasul următor.

## 4. Activați regulile de verificare

- Deschideți **Contabilitate → Configurare → Setări** și găsiți secțiunea **Plan de conturi România**.
- Bifați **Blochează postare pe conturi sintetice** dacă vreți ca înregistrările să fie refuzate pe conturile marcate.
- Bifați **Analitic obligatoriu pe conturi marcate** dacă distribuția analitică trebuie completată înainte de confirmare.
- Apăsați **Salvează**, pentru ca regulile să se aplice la documentele confirmate de acum înainte.

![Secțiunea Plan de conturi România cu cele două reguli](images/plan_03_setari.png)

Regula pentru conturile sintetice nu se aplică la conturile de clienți și de furnizori care permit reconcilierea. Astfel, facturile se confirmă ca înainte.

## 5. Dezactivați conturile nefolosite

- Deschideți contul și opriți comutatorul **Activ**, pentru ca acesta să nu mai apară la alegerea conturilor.

Un cont care are înregistrări nu se poate dezactiva, deoarece istoricul lui trebuie să rămână vizibil.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Contul … este sintetic. Postarea directă este blocată. Folosiți un cont analitic derivat.” | Alegeți un analitic al contului pe linia respectivă, apoi confirmați din nou. |
| Apare mesajul „Contul … are înregistrări contabile și nu poate fi inactivat.” | Păstrați contul activ. Îi puteți schimba denumirea, de exemplu cu textul „nu se folosește”. |
| Secțiunea **Plan de conturi România** lipsește din setări | Funcția nu este instalată. Discutați cu echipa de implementare. |
| Firma are mai multe companii | Verificați conturile în fiecare companie, după ce o alegeți în bara de sus. |

## Articole conexe

- [Preluarea soldurilor inițiale](solduri-initiale.md)
- [Configurarea jurnalelor](jurnale-contabile.md)
- [Fișa de cont](fisa-de-cont.md)

**Proces:** CB010
