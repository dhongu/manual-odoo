# Decontul de TVA (D300) – generare, verificare și depunere

Decontul de TVA (formularul 300) se depune pentru fiecare lună sau trimestru, după perioada de TVA a firmei. Odoo calculează rândurile din taxele de pe facturi și note.

Termenul este 25 inclusiv a lunii următoare perioadei. **Excepție:** decontul pe noiembrie se depune până la 21 decembrie. Dacă 21 decembrie este zi nelucrătoare, termenul este ultima zi lucrătoare dinainte.

## Înainte de a începe

- Confirmați toate facturile și notele cu TVA ale perioadei.
- Verificați jurnalele de TVA.
- În **Setări → Contabilitate → Declarații ANAF România**, completați **Cod CAEN** și **Întocmit de**. Dacă semnează altă persoană, completați și **Reprezentant legal**.
- Pe companie completați CUI-ul, județul și adresa.

## 1. Deschideți raportul

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 300**.
- Apăsați butonul cu data ① și selectați perioada.
- Verificați totalurile ② și ③.

![Declarația 300 pe noiembrie 2026, cu totalurile de TVA colectată și dedusă](images/d300_01_raport.png)

Raportul are coloanele **Bază** și **TVA**. TVA de plată este diferența dintre rd. 19 și rd. 35. În exemplu: 3.433,00 − 2.168,00 = 1.265,00 lei. Aceasta este taxa perioadei. Soldul final cuprinde și soldurile din decontul precedent: rd. 38 (TVA de plată neachitată) și rd. 41 (sumă negativă nerambursată). Verificați-le în fișierul generat.

## 2. Verificați taxa colectată

- Apăsați pe grupele din secțiunea I, ca să vedeți rândurile.
- Verificați rândurile pe cote, de exemplu rd. 9 ① și rd. 10 ②.

![Secțiunea TVA colectată, cu rândurile 9 și 10 încadrate](images/d300_02_colectata.png)

Livrările intracomunitare sunt la rd. 1, serviciile intracomunitare la rd. 3 și 3.1. Vânzările cu taxare inversă sunt la rd. 13.

## 3. Verificați taxa deductibilă

- Deschideți grupele din secțiunea II.
- Verificați rândurile achizițiilor, de exemplu rd. 25 ①, apoi rd. 35 ②.

![Secțiunea TVA deductibilă, cu rândurile 25 și 35 încadrate](images/d300_03_deductibila.png)

La achizițiile cu taxare inversă, aceeași sumă apare la colectată și la deductibilă: rd. 5 și 20, rd. 7 și 22, rd. 12 și 26.

Comparați cu jurnalele de TVA. Dacă un rând diferă, verificați documentul înainte de export.

## 4. Generați fișierul ANAF

- Pentru fișierul de validare, apăsați **D300 file XML (Soft J)** ①.
- Pentru formularul PDF ANAF, apăsați **D300 file XDP (Soft A)** ②.

![Butoanele de export XML și XDP](images/d300_04_export.png)

- Validați fișierul în programul ANAF DUKIntegrator. Corectați erorile în Odoo și generați din nou.
- Semnați și depuneți declarația în portalul ANAF. Odoo nu o trimite singur.

## 5. Deschideți declarația perioadei

- Deschideți **Contabilitate → Contabilitate → Închidere → Declarații fiscale**.
- Apăsați pe numele declarației **D300** a lunii ①.

![Lista declarațiilor fiscale, cu declarația D300 pe noiembrie 2026](images/d300_05_declaratii.png)

:::{important}
Odoo afișează termenul 25 decembrie. Pentru noiembrie respectați 21 decembrie.
:::

Dacă lista este goală, cereți administratorului să completeze data soldurilor inițiale ale firmei.

## 6. Parcurgeți verificările

- La **Atașează D300 (XML semnat)**, apăsați **Încarcă fișier** ① și atașați fișierul depus.
- Verificați **Facturi și bonuri fără taxe** ②. Documentele fără taxă nu intră în decont. Pentru operațiuni scutite, neimpozabile sau cu furnizori neplătitori, folosiți taxa 0% potrivită.
- Din **Generează D300 (TVA)** ③ deschideți raportul perioadei.
- După fiecare verificare, apăsați pe starea ei și alegeți **Revizuit**.

![Verificările declarației D300](images/d300_06_verificari.png)

O parte din textele verificărilor sunt în engleză. Cardul **Opțiuni decont D300** servește pentru cererea de rambursare. Completați-l înainte de generare.

## 7. Închideți TVA

Butonul **Validează** apare numai după ce nicio verificare nu mai este **De revizuit** sau **Anomalie**. Declarațiile D300 anterioare trebuie să fie deja validate.

:::{warning}
**Validează** postează direct nota de închidere a TVA și blochează perioada pentru taxe. Apăsați numai după ce ați verificat rândurile.
:::

- Apăsați **Validează** ①.

![Declarația D300 cu butonul Validează](images/d300_07_valideaza.png)

Odoo afișează suma de plată ① și atașează raportul PDF la declarație.

![Declarația D300 validată, cu suma de 1.265,00 lei și butonul Trimite](images/d300_08_dupa_validare.png)

Nota din exemplu este în jurnalul **Declarații fiscale**, cu data 30.11.2026:

| Cont | Debit | Credit |
|---|---|---|
| 442700 TVA colectată | 3.433,00 | |
| 442600 TVA deductibilă | | 2.168,00 |
| 442310 TVA de plată (analitic al contului 4423) | | 1.265,00 |

- Apăsați **Trimite** ② numai după depunerea la ANAF. Odoo nu trimite nimic la ANAF: notează data depunerii și deschide fereastra **Plată**.
- Apăsați **Marchează ca plătit** numai după ce ați plătit TVA. Altfel, închideți fereastra.

Dacă ați greșit și decontul **nu este depus la ANAF**, contabilul cu drepturi de administrator poate reveni:

- Deschideți **Contabilitate → Contabilitate → Închidere → Blochează datele…**.
- La **Blochează declarația fiscală**, puneți sfârșitul lunii anterioare.
- La **Excepție**, alegeți cât timp aveți nevoie. Implicit este **pentru mine**, **pentru 5 minute**. Apoi apăsați **Salvează**.
- Cât timp excepția este valabilă, deschideți declarația, apăsați meniul **⋮** și **Resetare**.

Blocarea firmei rămâne pentru ceilalți utilizatori și revine și pentru dumneavoastră după expirarea excepției. Corectați documentele în acest timp. Cele 5 minute ajung rar, deci alegeți o durată mai mare.

După corecții, verificați raportul, generați din nou fișierul, reluați verificările și apăsați **Validează**. Odoo postează o notă nouă și anulează excepția.

Odoo șterge nota de închidere și fișierele atașate la declarație. Păstrați o copie a lor. După depunere, nu resetați fără acordul contabilului.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factură de furnizor primită la timp, dar omisă dintr-un decont depus. | Folosiți **21% REG D** sau **11% REG D** (rd. 33). |
| Factură de furnizor primită după perioada ei. | TVA se deduce în perioada primirii sau într-un decont ulterior. Stabiliți cu contabilul rândul: rd. 33 (taxele **REG D**) sau rd. 24 / 25 (taxa normală). |
| Factură emisă omisă dintr-o perioadă declarată. | Folosiți **21% REG C** sau **11% REG C** (rd. 16). Un storno curent la aceste cote rămâne la rd. 9 sau 10. |
| Cheltuială cu vehicul, deductibilă 50%. | Folosiți taxa **21% ND 50%**. TVA integrală apare la rd. 24, iar partea dedusă la rd. 31. La cumpărarea vehiculului, stabiliți înregistrarea cu contabilul. |
| Cheltuială fără drept de deducere. | Folosiți **21% ND 100%** sau **11% ND 100%**. |
| TVA la încasare. | TVA intră în decont la încasare sau la plată. Rândurile A, A1, B și B1 arată TVA rămasă neexigibilă sau nededusă și se completează în fișierul ANAF. B și B1 cuprind și facturile primite de la furnizori cu TVA la încasare. |
| Sold negativ de TVA. | Soldul se reportează în decontul următor. Rambursarea se poate cere numai peste 5.000 lei, din **Opțiuni decont D300**, înainte de generare. |
| Apare mesajul că există declarații anterioare care așteaptă să fie postate. | Validați întâi declarațiile D300 ale lunilor anterioare. |
| Apare mesajul că operațiunea ar afecta o declarație fiscală deja emisă. | Dacă decontul nu este depus, creați excepția de la pasul 7. Dacă este depus, nu deblocați perioada: corecția intră într-un decont ulterior, la regularizări. |
| Perioada este blocată și trebuie corectat un document. | Stabiliți corecția cu contabilul. Pentru un decont depus nu se face decont rectificativ. Corecția intră în decontul unei perioade următoare, la rândurile de regularizări. |

Dacă exportul se oprește din cauza codului CAEN, completați un cod real de 4 cifre.

Mai departe: [D390 — Declarație recapitulativă UE](d390-declaratie-recapitulativa-ue.md).

**Procese:** CB014, CB044
