# D390 — Declarație recapitulativă UE

Declarația 390 (VIES) raportează la ANAF operațiunile cu parteneri din alte state membre UE. Temeiul este art. 325 din Codul fiscal.

O depun persoanele înregistrate în scopuri de TVA, normal (art. 316) sau special (art. 317), numai pentru lunile cu operațiuni. Declarația este lunară și la firmele cu TVA trimestrială.

Termenul este 25 inclusiv a lunii următoare. Dacă 25 este zi nelucrătoare, termenul este prima zi lucrătoare de după.

**Excepție:** pentru declarația pe noiembrie, calendarul ANAF pe 2026 indică 21 decembrie. Depuneți declarația până la această dată. Dacă 21 decembrie este zi nelucrătoare, depuneți în ultima zi lucrătoare dinainte.

## Înainte de a începe

- Partenerii din UE au țara și codul de TVA cu prefixul țării.
- Verificați codurile în VIES. Odoo nu le verifică în acest flux.
- Facturile au taxele intracomunitare, de exemplu pentru livrare de bunuri, servicii sau achiziții cu taxare inversă.
- În **Setări → Contabilitate → Declarații ANAF România**, completați **Întocmit de** sau **Reprezentant legal**.

## 1. Deschideți raportul

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 390**.
- Selectați luna ①.
- Verificați codul operațiunii ② și suma ③.

![Raportul D390 cu patru operațiuni pe noiembrie 2026](images/d390_01_raport.png)

| Cod | Operațiunea |
|---|---|
| **L** | livrare intracomunitară de bunuri |
| **T** | livrare în operațiune triunghiulară |
| **P** | prestare intracomunitară de servicii |
| **A** | achiziție intracomunitară de bunuri |
| **S** | achiziție intracomunitară de servicii |

Codul **R**, pentru livrările agricultorilor cu regim special, nu se completează din Odoo.

Achizițiile (**A**, **S**) apar cu minus în raport, iar în fișier se declară pozitiv. Totalul raportului este net.

## 2. Comparați cu D300

- Comparați fiecare sumă cu rândurile din D300 și cu jurnalele de TVA.

| Cod | Sumă în exemplu | Rând D300 |
|---|---|---|
| L | 5.000 lei | 1 |
| P | 1.500 lei | 3 și 3.1 |
| A | 3.000 lei | 5 și 20 |
| S | 800 lei | 7 și 22 |

Aceste operațiuni nu intră în D394.

## 3. Generați fișierul

- Apăsați **D390 file XML (Soft J)** ① sau **D390 file XDP (Soft A)** ②.

![Butoanele de export D390](images/d390_02_export.png)

Fișierul are sumele în lei întregi. Exportul se oprește dacă lipsesc adresa sau codul de TVA al firmei. Se oprește și dacă un partener cu L, T sau P nu are cod de TVA.

- Validați XML-ul în DUKIntegrator, semnați și depuneți în portalul ANAF. Odoo nu trimite declarația.

## 4. Creați lista de verificări

Pasul este opțional și ajută la urmărirea internă. D390 nu apare între declarațiile fiscale.

- Deschideți **Contabilitate → Examinare → Audit** și apăsați **Nou(ă)**.
- La **Tip declarație**, alegeți **D390 — EC Sales List (Recapitulative Statement)** ①.
- Verificați perioada ② și apăsați **Generează declarație** ③.

![Fereastra Începe un audit, cu tipul D390 selectat](images/d390_03_audit.png)

## 5. Parcurgeți verificările

O parte din texte sunt în engleză.

- La **Attach D390 (Signed XML / ANAF Receipt)**, apăsați **Încarcă fișier** ① și atașați XML-ul semnat sau recipisa.
- Verificați operațiunile din perioadă, la **Intra-Community operations in the period** ②.
- Verificați partenerii fără cod de TVA sau țară, la **Partners without VAT number or country** ③.
- După fiecare verificare, apăsați pe starea ei și alegeți **Revizuit**.
- Când totul este corect, apăsați **Validează** ④. Odoo marchează declarația ca finalizată.

![Verificările declarației D390](images/d390_04_verificari.png)

Ca să reveniți, apăsați meniul **⋮** și **Resetare**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Lipsește un partener. | Verificați țara și codul de TVA ale partenerului. |
| Lipsește o operațiune. | Verificați taxa de pe factură și poziția fiscală. |
| Partener din afara UE pe o taxă intracomunitară. | Corectați țara sau taxa. |
| Servicii cu un partener din Irlanda de Nord (XI). | Nu se declară în D390. Verificați taxa cu contabilul. |
| Depuneți o declarație rectificativă. | Generați **D390 file XDP (Soft A)** și deschideți-l în formularul PDF ANAF. Bifați **Declarație rectificativă**, validați, semnați și depuneți. Nu folosiți XML-ul: Odoo îl generează ca declarație inițială. Rectificativa cuprinde toate operațiunile lunii, nu numai diferențele. |
| Declarant firmă în loc de persoană. | Completați **Reprezentant legal** cu o persoană fizică. |
| Servicii scutite de TVA cu parteneri din UE. | Nu se declară în D390. Verificați taxa cu contabilul. |
| Firmă cu TVA trimestrială care face o achiziție intracomunitară de bunuri. | Perioada de TVA devine lunară. Depuneți declarația de mențiuni în cel mult 5 zile lucrătoare de la sfârșitul lunii. Stabiliți cu contabilul de când se aplică. |
| Stocuri la dispoziția clientului. | Secțiunea apare numai cu funcția de consignație instalată. |

**Proces:** CB031
