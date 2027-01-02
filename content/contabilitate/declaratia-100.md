# Declarația 100 și rectificarea ei

Prin declarația 100 comunicați ANAF impozitele pe care firma și le calculează singură sau le reține la sursă, de exemplu impozitul pe veniturile microîntreprinderilor sau impozitul pe dividende. Odoo preia sumele din conturi și pregătește fișierul pentru depunere. Dacă descoperiți ulterior o sumă greșită, o corectați prin formularul 710, care are ecranul lui în Odoo.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Ce obligații calculează Odoo

Fiecare rând din declarație are un cod, numit creanță. Odoo completează automat numai rândurile pentru care contul arată fără echivoc despre ce impozit este vorba.

| Creanța | Obligația | Cum se completează |
|---|---|---|
| 103 | Impozit pe profit / plăți anticipate | Automat, din contul de impozit pe profit. Nu se declară pentru decembrie în sistemul trimestrial. |
| 121 | Impozit pe veniturile microîntreprinderilor | Automat, din contul de impozit pe venit. Vedeți [Impozitul pe veniturile microîntreprinderilor](impozit-micro.md). |
| 102 | Plăți anticipate ale instituțiilor de credit | După configurarea făcută de consultant. |
| 150 | Impozit pe dividende distribuite persoanelor juridice | După configurarea făcută de consultant. |
| 604 | Impozit pe dividende ale persoanelor fizice | După configurarea făcută de consultant. |

:::{warning}
În sistemul trimestrial, impozitul pe profit pentru trimestrul IV se declară prin D101, nu prin D100. Dacă nota lui este postată în decembrie, suma apare totuși pe rândul 103 și ajunge în fișier. Nu depuneți fișierul în această formă.
:::

La dividende, același cont de impozite poate conține și alte obligații. Din acest motiv, consultantul stabilește împreună cu contabilul ce analitice intră pe fiecare rând.

Raportul nu conține toate creanțele posibile. De exemplu, impozitul reținut pentru chirii (628) și cel pentru nerezidenți (631) nu apar în el. Pe acestea le completați în programul ANAF, împreună cu cele calculate de Odoo.

## Înainte de a începe

- Notele de impozit ale perioadei sunt postate. Raportul nu ia în calcul ciornele.
- Compania are cod fiscal, adresă, telefon și e-mail.
- Persoana care semnează declarațiile este completată în setările de contabilitate.
- Pentru microîntreprinderi, **Cota de impozit pe veniturile microîntreprinderilor** este 1% în **Contabilitate → Configurare → Setări**. Cota de 3% se folosește numai pentru perioade până la 31 decembrie 2025.

## 1. Deschideți raportul

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarație 100**.
- Selectați **luna** ① pentru care declarați.

![Declarația 100 pentru decembrie 2026, cu impozitul pe veniturile microîntreprinderilor](images/d100_01_raport.png)

Alegeți întotdeauna o lună, chiar și pentru obligațiile trimestriale. Pentru trimestrul IV, de exemplu, selectați decembrie. Dacă o creanță trimestrială are sumă într-o lună din interiorul trimestrului, Odoo oprește exportul și vă spune pentru ce luni se poate declara.

## 2. Verificați sumele

Raportul arată ce s-a înregistrat în conturi în luna aleasă, deci o notă postată la altă dată nu apare.

- Comparați **Suma datorată** ② cu nota de impozit și cu rulajul contului.
- Verificați **Suma de plată**, adică suma pe care trebuie să o virați.
- Căutați obligațiile care lipsesc, mai ales pe cele care nu se completează automat.

Dacă suma lipsește, verificați dacă nota este postată, dacă are data în luna selectată și dacă folosește contul din planul de conturi standard.

:::{important}
Dacă firma trebuie să declare o creanță și în lunile sau trimestrele cu suma zero, Odoo nu o include în fișier. Completați acea declarație în programul ANAF.
:::

## 3. Exportați și depuneți

- Pentru fișierul XML, apăsați **D100 file XML (Soft J)** ③.
- Pentru formularul PDF al ANAF, apăsați **D100 file XDP (Soft A)**. Formatul descărcat depinde de **Tip export** din setări.
- Pentru a păstra dovada depunerii în Odoo, apăsați **Creează depunere ANAF** ④ și urmați pașii din [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md).

În fișier, totalul de control este suma dintre suma datorată și suma de plată. De aceea este de regulă dublul impozitului. Nu este suma pe care o plătiți.

## Termene

| Obligația | Termenul |
|---|---|
| Impozitul pe veniturile microîntreprinderilor | 25 a lunii următoare trimestrului. Pentru trimestrul IV 2026: 25 ianuarie 2027. |
| Impozitul pe profit, sistem trimestrial, trimestrele I–III | 25 a lunii următoare trimestrului. Trimestrul IV se regularizează prin [declarația 101](declaratia-101-si-registrul-de-evidenta-fiscala.md). |
| Impozitul pe dividende | 25 a lunii următoare celei în care s-au plătit dividendele. |
| Impozitul pe dividende distribuite, dar neplătite până la sfârșitul anului | 25 ianuarie a anului următor. |

Dacă termenul cade într-o zi nelucrătoare, trece pe prima zi lucrătoare. Pentru obligațiile cu termen de 25 decembrie, respectați data de 21 decembrie. De exemplu, aceasta este situația dividendelor plătite în noiembrie. Dacă 21 decembrie este nelucrătoare, termenul este ultima zi lucrătoare dinainte.

:::{warning}
La 1 ianuarie 2027, validatorul ANAF cerea pentru trimestrul IV 2026 al microîntreprinderilor scadența 25 iunie 2027, deși legea prevede 25 ianuarie 2027. Plătiți impozitul la termenul legal. Înainte de depunere, actualizați validatorul, iar dacă eroarea persistă, întrebați contabilul cum depuneți declarația.
:::

Dividendele distribuite începând cu 1 ianuarie 2026 se impozitează cu 16%. Pentru cele distribuite în 2025 rămâne cota de 10%, chiar dacă le plătiți mai târziu. Între firme românești nu se datorează impozit dacă beneficiarul deține cel puțin 10% de minimum un an și sunt îndeplinite celelalte condiții din Codul fiscal.

## 4. Alegeți modul de corectare

Modul de corectare depinde de ce ați greșit în declarația depusă.

| Ce ați greșit | Cum corectați |
|---|---|
| Suma unei creanțe declarate | Formularul 710, după pasul 5. |
| Ați omis complet o creanță | O declarație 100 nouă pentru aceeași perioadă, numai cu acea creanță. |
| O sumă din altă declarație, de exemplu D112 | Declarația rectificativă a acelui formular, nu 710. |

Corectați întâi înregistrarea din contabilitate. Formularul 710 nu creează note contabile, iar declarația și conturile trebuie să arate aceeași sumă.

## 5. Completați formularul 710

- Deschideți **Contabilitate → Raportare → Declarații ANAF → D710 Declarație rectificativă** și apăsați **Nou(ă)**.
- Completați **Lună** ① și **An** cu perioada pe care o corectați, nu cu luna în care lucrați.
- În **Semnat de**, verificați persoana care semnează.
- Apăsați **Adăugă o linie** și completați codul obligației, codul bugetar și scadența, exact ca în declarația inițială.
- Verificați **Număr de evidență** ② cu cel din declarația inițială. Odoo îl calculează din creanță, perioadă și scadență.
- Completați suma inițială și suma corectată ③.

![Formularul 710 pentru septembrie 2026, cu suma inițială de 1.000 lei și cea corectată de 1.200 lei](images/d710_01_formular.png)

Suma corectată este suma totală corectă, nu diferența. În exemplu, s-au declarat 1.000 lei, iar impozitul corect este 1.200 lei. Se completează 1.000 și 1.200, nu 200.

Lăsați necompletate **Anulează declarația** și **Temei legal**. Ele se folosesc numai la corecțiile depuse după anularea rezervei verificării ulterioare, pe care le stabiliți cu contabilul.

:::{warning}
Pentru creanța 121, fișierul din Odoo nu conține cota de impozit, iar validatorul ANAF îl respinge. Completați rectificarea impozitului pe veniturile microîntreprinderilor în programul ANAF.
:::

## 6. Exportați rectificarea

- Apăsați **Confirmă**, apoi **Exportă XML**.
- Reîncărcați pagina și descărcați fișierul din **Fișier XML D710**.
- Validați fișierul în DUKIntegrator, semnați-l și încărcați-l pe portalul ANAF.
- Păstrați recipisa împreună cu declarația inițială.

Dacă observați o greșeală înainte de depunere, apăsați **Readu în ciornă**, corectați linia și exportați din nou.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Obligația … se raportează trimestrial…”. | Selectați ultima lună a trimestrului. Dacă suma nu aparține acelei luni, verificați data notei. |
| Raportul este gol. | Verificați luna, starea notei și contul folosit. Odoo nu exportă o declarație fără obligații. |
| Impozitul pe profit este în sistem anual cu plăți anticipate. | Plata pentru trimestrul IV are termenul 21 decembrie. Odoo trece în fișier 25 ianuarie a anului următor, deci completați această declarație în programul ANAF. |
| Firma datorează impozitul minim pe cifra de afaceri. | Odoo nu îl trece în D100. Vedeți [Impozitul pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md). |
| Lipsesc rândurile pentru dividende. | Cereți consultantului să configureze conturile pentru 150 și 604. |

## Articole conexe

- [Impozitul pe veniturile microîntreprinderilor](impozit-micro.md)
- [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md)
- [Impozitul reținut la sursă: D205 și D207](impozit-la-sursa.md)
