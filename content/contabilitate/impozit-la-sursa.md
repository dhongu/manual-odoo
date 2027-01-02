# Impozitul reținut la sursă: D205 și D207

Când plătiți dividende, chirii sau anumite servicii, firma reține impozitul din suma datorată și îl virează la stat în numele beneficiarului. Plata se declară în cursul anului, iar după încheierea lui comunicați ANAF cât ați reținut pentru fiecare beneficiar, prin declarațiile 205 și 207.

Odoo pregătește ambele declarații din contul de impozite, apoi dumneavoastră completați datele care nu se găsesc în contabilitate. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Ce declarație folosiți

| Beneficiarul | Declarația |
|---|---|
| Persoană fizică rezidentă în România | D205 |
| Persoană fizică sau firmă nerezidentă | D207 |
| Firmă românească ce primește dividende | Niciuna dintre ele. Impozitul se declară numai în [D100](declaratia-100.md). |

Ambele declarații se depun până în ultima zi a lunii februarie a anului următor. Pentru anul 2026, 28 februarie 2027 este duminică, deci termenul este luni, 1 martie 2027.

## Înainte de a începe

- Toate notele anului sunt postate.
- Impozitul reținut este înregistrat în creditul contului 446, cu beneficiarul completat ca partener pe acea linie.
- Partenerii au țara completată. Persoanele fizice nu sunt marcate ca firmă.
- Aveți CNP-ul sau NIF-ul fiecărui rezident și codul fiscal străin al fiecărui nerezident.
- Pentru fiecare beneficiar, știți suma la care s-a aplicat cota de impozit.

:::{important}
La plata dividendelor înregistrată prin ecranul de dividende, Odoo trece impozitul într-o singură sumă, fără partener. Aceste sume nu se importă, deci adăugați beneficiarii manual, după pasul 2.
:::

## 1. Creați declarația 205 și importați beneficiarii

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 205** și apăsați **Nou(ă)**.
- Verificați **An fiscal**. Odoo propune anul încheiat.
- Apăsați **Importă din contabilitate (446x)** și confirmați.

Odoo adaugă câte un rând pentru fiecare persoană fizică rezidentă, cu impozitul total reținut în an.

![Declarația 205 după import: doi beneficiari, cu impozitul completat și baza zero](images/d205_01_import.png)

Importul șterge rândurile existente. Dacă îl repetați după ce ați făcut completări, pierdeți modificările, așa că postați întâi toate notele și importați o singură dată.

## 2. Completați datele beneficiarilor

Din contabilitate, Odoo știe numai impozitul. Baza de impozitare rămâne zero, iar tipul de venit este provizoriu „16 — Alte surse”, deci trebuie să verificați fiecare rând.

- Completați **CNP / NIF din România**.
- Alegeți **Tip venit** ①, de exemplu **08 — Dividende**.
- Completați **Bază impozabilă** ② cu suma la care s-a aplicat cota: dividendul brut, iar la chirii chiria brută minus 20%.
- La dividende, completați și sumele distribuite și cele plătite.
- Pentru un beneficiar care lipsește, apăsați **Adăugă o linie** și completați toate câmpurile.

![Declarația 205 completată pentru dividende, cu baza totală de 80.000 lei](images/d205_02_completata.png)

Verificați fiecare rând înmulțind baza cu cota. În exemplu, 50.000 lei cu 16% înseamnă 8.000 lei, exact impozitul importat. Dacă rezultatul diferă, fie baza este greșită, fie în cont există și un impozit de alt tip pentru aceeași persoană.

Dacă aceeași persoană a primit venituri de tipuri diferite, împărțiți impozitul importat pe câte un rând pentru fiecare tip de venit.

Pentru dividendele distribuite de la 1 ianuarie 2026 cota este 16%, iar pentru cele distribuite în 2025 este 10%. Dividendele distribuite și neplătite se declară pentru anul în care au fost distribuite.

La chiriile plătite de firmă unei persoane fizice în 2026, impozitul este 10% din chiria brută redusă cu 20%. Pentru o chirie brută de 1.000 lei, baza este 800 lei, iar impozitul este 80 lei. Arenda și închirierea pe termen scurt au alte reguli, pe care le stabiliți cu contabilul.

## 3. Confirmați și exportați declarația 205

- Comparați **Total bază impozabilă** ③ și **Total impozit reținut** cu situația dividendelor, a chiriilor și cu contul 446.
- Comparați impozitul total cu sumele declarate lunar în D100.
- Apăsați **Confirmă** ④, apoi **Export XML ANAF**.

Validați fișierul în DUKIntegrator, semnați-l și încărcați-l pe portalul ANAF. Butonul **Validare DUK** din Odoo nu acceptă aceste două declarații.

## 4. Pregătiți declarația 207

Pașii sunt asemănători, dar declarația include și firme, iar țara de rezidență este obligatorie.

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 207** și apăsați **Nou(ă)**.
- Apăsați **Importă din contabilitate (446x)** și confirmați.
- Verificați țara și codul fiscal străin al fiecărui beneficiar.
- Alegeți **Tip venit** ①. La import, Odoo propune „07 — Servicii prestate de nerezidenți”.
- Completați **Bază impozabilă** ② și **Bază legală**: Codul fiscal sau convenția de evitare a dublei impuneri.

![Declarația 207 completată pentru un prestator din Germania](images/d207_01_completata.png)

- Comparați totalurile ③, apoi apăsați **Confirmă** ④.
- Apăsați **Export XML ANAF** sau **Export PDF ANAF (Soft A)**. Formularul PDF se deschide și se validează în Adobe Reader.

## 5. Verificați convențiile și scutirile

O cotă redusă prin convenție nu este același lucru cu o scutire. Pentru cota redusă, alegeți codul de venit al convenției, de exemplu codul 22 pentru dividende. Codurile 12–21 sunt pentru venituri scutite: completați venitul brut la bază și lăsați impozitul zero.

Cota sau scutirea din convenție se aplică numai dacă beneficiarul v-a prezentat certificatul de rezidență fiscală la momentul plății, în original sau în copie legalizată. Certificatul trebuie să fie valabil pentru anul în care s-a obținut venitul și să fie însoțit de traducere autorizată. Fără el, rețineți impozitul la cota din Codul fiscal, iar diferența se poate restitui după ce primiți documentul.

Scutirile din Codul fiscal au și alte condiții, de exemplu participația minimă și durata ei la dividendele plătite unei firme din Uniunea Europeană. Verificați-le cu contabilul înainte de plată.

Păstrați certificatele împreună cu declarația. Dacă lipsesc la un control, impozitul nereținut cade în sarcina firmei.

## 6. Rectificați o declarație acceptată

Cele două declarații se rectifică diferit, așa că verificați ce beneficiari includeți:

- În D205 rectificativă, treceți numai beneficiarii corectați sau omiși. Pentru a elimina un beneficiar declarat din greșeală, treceți zero la sume.
- În D207 rectificativă, treceți toți beneficiarii, deoarece declarația nouă o înlocuiește pe cea inițială.

Confirmați regula cu contabilul înainte de depunere, deoarece instrucțiunile formularelor se pot schimba de la un an la altul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Importul nu găsește niciun beneficiar. | Verificați că liniile de pe 446 au partener, că notele sunt postate și că partenerii au țara corectă. |
| Lipsește o singură persoană. | Verificați dacă partenerul este marcat ca firmă. Îl puteți adăuga și manual. |
| Odoo cere țara de rezidență a unor parteneri. | Completați țara pe fișa partenerului și repetați importul. |
| Ați descoperit o greșeală înainte de depunere. | Apăsați **Resetează la ciornă**, corectați și exportați din nou. |
| ANAF a acceptat declarația, dar datele erau greșite. | Corectați datele și bifați **Declarație rectificativă**. Conținutul diferă între cele două declarații: vedeți pasul 6. |
| Chiria s-a plătit exclusiv în natură sau s-a reținut din garanție. | Întrebați contabilul. Impozitul nu se reține, dar suma se declară în D205. |

## Articole conexe

- [Declarația 100 și rectificarea ei](declaratia-100.md)
- [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md)
