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

## 4. Deschideți declarația perioadei

- Deschideți **Contabilitate → Contabilitate → Închidere → Declarații fiscale**.
- Pe cardul **Listă Vânzări EC** al lunii, apăsați **Revizuire** ①.

![Cardul Listă Vânzări EC pentru noiembrie 2026](images/d390_03_declaratii.png)

## 5. Parcurgeți verificările

- Verificați **Operațiuni intracomunitare în perioadă** ① și **Parteneri fără cod de TVA sau țară** ②.
- Atașați XML-ul semnat sau recipisa la **Atașați D390 (XML semnat / recipisă ANAF)**.
- Când totul este corect, apăsați **Validează** ③.

![Verificările declarației D390](images/d390_04_verificari.png)

## 6. Completați datele declarantului

- Verificați declarantul și funcția lui. Etichetele de nume sunt inversate în Odoo: în **Nume** scrieți numele de familie, iar în **Nume de familie** scrieți prenumele.
- Bifați **Declarație rectificativă** dacă depuneți o corectură. Rectificativa cuprinde toate operațiunile lunii, nu numai diferențele.
- Apăsați **Descarcă XML (D390)** ①.

![Fereastra cu datele declarantului](images/d390_05_declarant.png)

După depunerea declarației, Odoo bifează singur rectificativa.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Lipsește un partener. | Verificați țara și codul de TVA ale partenerului. |
| Lipsește o operațiune. | Verificați taxa de pe factură și poziția fiscală. |
| Partener din afara UE pe o taxă intracomunitară. | Corectați țara sau taxa. |
| Servicii cu un partener din Irlanda de Nord (XI). | Nu se declară în D390. Verificați taxa cu contabilul. |
| Declarant firmă în loc de persoană. | Completați **Reprezentant legal** cu o persoană fizică. |
| Servicii scutite de TVA cu parteneri din UE. | Nu se declară în D390. Verificați taxa cu contabilul. |
| Firmă cu TVA trimestrială care face o achiziție intracomunitară de bunuri. | Perioada de TVA devine lunară. Depuneți declarația de mențiuni în cel mult 5 zile lucrătoare de la sfârșitul lunii. Stabiliți cu contabilul de când se aplică. |
| Stocuri la dispoziția clientului. | Secțiunea apare numai cu funcția de consignație instalată. |

**Proces:** CB031
