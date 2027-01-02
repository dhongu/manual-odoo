# Impozitul pe profit: calcul, D101 și registrul de evidență fiscală

Odoo calculează impozitul pe profit din contabilitate, pe trimestru sau pe an. Din calculul anual rezultă D101 și registrul de evidență fiscală.

În sistemul trimestrial, impozitul pentru trimestrele I–III se declară prin D100 și se plătește până la 25 a lunii următoare. Pentru trimestrul IV nu se depune D100; impozitul se definitivează prin D101. Dacă firma folosește plăți anticipate, verificați separat sumele și termenele lor.

Ecranele apar numai dacă funcțiile de impozit pe profit și D101 sunt instalate.

## Înainte de a începe

- Firma plătește impozit pe profit, nu impozit pe veniturile microîntreprinderilor.
- Aveți conturile 691 și 4411 și un jurnal de operațiuni diverse.
- Ați postat documentele perioadei.
- Conturile 475 și 478 nu au tip de venit în **Plan de Conturi**.

:::{important}
Verificați în **Plan de Conturi** tipul conturilor 475 și 478. Planul standard le creează ca **Alte venituri**. Tipul corect este **Datorii Curente** sau **Pasivele Imobilizate**, după termen. Altfel, soldurile lor intră în veniturile impozabile.
:::

## 1. Configurați ajustările fiscale

Faceți acest pas o singură dată.

- Deschideți **Contabilitate → Configurare → Configurare Impozit Profit → Ajustări fiscale profit**.
- Apăsați **Nou(ă)** și selectați **Cont contabil**.
- Selectați **Tip ajustare** și completați **Temei legal**.
- Lăsați **Procent (%)** neschimbat pentru o ajustare integrală, chiar dacă ecranul arată 10000.
- Salvați și verificați în listă că **Procent (%)** este 100,00.

:::{warning}
Dacă scrieți 100 în ecranul regulii, Odoo salvează 1%, iar impozitul iese mai mic. Pentru o ajustare de 50%, scrieți 5000.
:::

![Lista ajustărilor fiscale, cu contul, tipul ajustării și procentul](images/imp_01_ajustari.png)

| Tip ajustare | Efect |
|---|---|
| **Cheltuială nedeductibilă** | Se adaugă la baza impozabilă. |
| **Venit neimpozabil** | Se scade din baza impozabilă. |
| **Deducere suplimentară** | Se scade ca deducere. |

Nu puneți reguli pe protocol (6231), pe 691 sau pe sponsorizări, deoarece calculul le tratează singur.

Regula se aplică pe tot contul. Dacă pe 6581 aveți și penalități contractuale către parteneri, separați-le pe alt analitic.

## 2. Introduceți pierderile reportate

- Deschideți **Configurare Impozit Profit → Pierderi fiscale reportate**.
- Adăugați pentru fiecare an cu pierdere **An fiscal pierdere** și **Pierdere fiscală inițială**.

Odoo aplică limita de 70% din profitul impozabil și termenul de recuperare: 5 ani pentru pierderile din 2024 încoace, 7 ani pentru cele de până în 2023.

:::{warning}
Introduceți pierderea din 2019 înainte de sfârșitul lui 2026. În 2027, Odoo o consideră expirată, deși este valabilă pentru calculul anului 2026.
:::

![Lista pierderilor fiscale, cu anul, pierderea inițială și suma rămasă](images/imp_02_pierderi.png)

Pierderea anului curent nu se adaugă singură. Adăugați-o după depunerea declarației.

## 3. Calculați din contabilitate

- Deschideți **Contabilitate → Contabilitate → Impozit pe Profit** și apăsați **Nou(ă)**.
- Completați **An fiscal**, **Perioadă** (**Anual** sau T1–T3) și **Jurnal**.
- Dacă ați vândut sau casat active, debifați **Sumă la ieșire modificată manual**.
- Apăsați **Calculează din contabilitate**.

![Calculul în ciornă, cu anul, perioada, jurnalul și butonul Calculează din contabilitate](images/imp_03_calcul_ciorna.png)

:::{warning}
La un calcul nou, bifa **Sumă la ieșire modificată manual** este pornită. Cât timp rămâne, Odoo nu completează suma nedeductibilă de la ieșirea activelor.
:::

Calculul citește rulajele anului. Notele de închidere pe 121 sunt excluse, deci închiderea lunară nu golește calculul.

## 4. Verificați rezultatul și pierderea

- Comparați **Profit/pierdere contabilă** cu balanța.
- Verificați **Cheltuieli nedeductibile** și protocolul.
- Dacă aveți pierderi reportate, apăsați **Sugerează deducere pierdere**.
- Dacă aveți rezervă legală deductibilă, adăugați suma în **(−) Deduceri suplimentare**.

Rezerva legală nu are câmp propriu. Adăugați deducerea separat și verificați rândul ei din D101. **Calculează din contabilitate** șterge suma adăugată manual.

![Rezultatul contabil, ajustările fiscale și butonul de deducere a pierderii](images/imp_04_rezultat_ajustari.png)

:::{warning}
Fără acest buton, pierderea dedusă rămâne 0 și impozitul iese mai mare.
:::

![Pierderea reportată, pierderea dedusă și baza impozabilă](images/imp_05_pierdere_baza.png)

:::{important}
La T2, T3 și anual, butonul propune numai pierderea rămasă. El nu include pierderea dedusă în trimestrele anterioare.
:::

- Scrieți în **Pierdere dedusă efectiv** totalul cumulat de la 1 ianuarie.
- După postare, comparați coloana **Rămasă** din lista pierderilor cu evidența proprie.

Odoo scade din listă și suma trimestrială, și totalul cumulat. De exemplu, la o pierdere de 10.000 lei deduceți 2.000 lei la T1 și 5.000 lei cumulat la anual. Lista arată 3.000 lei rămași, în loc de 5.000 lei.

Utilizările nu se pot modifica din ecran. Țineți o evidență proprie a pierderii rămase și folosiți-o la calculele din anii următori. Stabiliți corectarea listei cu consultantul.

![Impozitul calculat și suma de plată](images/imp_06_impozit_de_plata.png)

:::{warning}
La calculul pentru T2, T3 și anual, completați **Impozit datorat pentru trimestrele anterioare (cumulat)** cu impozitul declarat prin D100 pentru același an. Odoo nu îl preia singur. Altfel, nota înregistrează impozitul a doua oară.
:::

Faceți un singur calcul anual. Odoo permite și al doilea calcul pentru același an și înregistrează din nou impozitul.

În exemplu, profitul contabil este 15.609 lei. Se adaugă amenda de 500 lei și se scade pierderea de 2.000 lei. Baza este 14.109 lei, iar impozitul de plată este 2.257 lei.

## 5. Postați calculul

:::{warning}
Butonul creează nota contabilă și blochează calculul.
:::

- Apăsați **Postează nota Dr 691 = Cr 441**.

![Calculul postat, cu nota contabilă și butoanele de export D101](images/imp_07_postata_export.png)

- Apăsați **Vezi nota contabilă**.

![Nota de impozit pe profit, cu conturile 691 și 441](images/imp_08_nota_impozit.png)

Nota este 691000 = 441110, cu suma rotunjită la leu. Dacă data notei este în viitor, ea rămâne **Ciornă**. Odoo o postează la data contabilă.

Contul 691 se închide pe 121 la închiderea P&L. Dacă închiderea lunii este deja făcută, resetați-o și validați-o din nou.

Pentru export și registru, vedeți [Declarația 101 și registrul de evidență fiscală](declaratia-101-si-registrul-de-evidenta-fiscala.md).

## Impozitul minim pe cifra de afaceri

Verificați regula dacă cifra de afaceri din anul precedent a depășit 50 de milioane de euro. Cifra de afaceri se calculează după Codul fiscal, nu se ia din bilanț. Unele firme sunt exceptate, de exemplu băncile și unele firme din energie, petrol și gaze.

Pentru 2026, cota este 0,5% și se aplică la veniturile totale, după scăderile prevăzute de lege. Regula se aplică până la 31 decembrie 2026.

Odoo nu calculează acest impozit. Faceți comparația la fiecare trimestru I–III și la sfârșitul anului, cu sume cumulate de la începutul anului. Dacă firma plătește impozitul anual, face plăți anticipate sau are alt an fiscal, verificați regula cu contabilul.

- Calculați impozitul minim împreună cu contabilul.
- Comparați-l cu **Impozit după credite** din calculul Odoo. Nu folosiți suma de plată a perioadei.
- Dacă impozitul minim nu este mai mare, continuați cu pasul 5.

Dacă impozitul minim este mai mare:

- Verificați că aveți conturile 697 și 4417. Dacă lipsesc, creați 697 cu tipul **Cheltuieli** și 4417 cu tipul **Datorii Curente**.
- Nu postați calculul. Lăsați-l în **Ciornă**. Dacă l-ați postat deja, apăsați **Anulează**, apoi **Resetează la ciornă**.
- Înregistrați și postați manual nota 697 = 4417, cu data ultimei zile a perioadei. Suma este impozitul minim cumulat, minus impozitul datorat pentru trimestrele anterioare.
- Pe calcul, apăsați din nou **Calculează din contabilitate**. Completați din nou ajustările introduse manual. Baza impozabilă trebuie să rămână aceeași.
- Generați registrul din acest calcul. Odoo trece impozitul minim în rezultatul contabil și la cheltuielile nedeductibile. Nu modificați sumele.
- Închideți 697 pe 121.
- Completați manual declarația: D100 pentru trimestrele I–III, D101 la sfârșitul anului.

:::{warning}
Nu apăsați **Postează nota Dr 691 = Cr 441**. Odoo ar înregistra și impozitul pe profit.
:::

:::{important}
Odoo nu trece impozitul minim în D100 și nu generează D101 dintr-un calcul în ciornă. Dacă generați D100 pentru alte obligații, adăugați impozitul minim înainte de depunere.
:::

Rândurile finale ale registrului pornesc de la impozitul de 16%, nu de la impozitul minim. Nu folosiți suma de plată sau de recuperat din registru. Notați separat impozitul minim datorat.

Dacă ați dedus o pierdere, scădeți-o din evidența proprie. Odoo o scade din listă numai la postare, deci anul următor propune din nou aceeași sumă. Corectați suma manual.

La perioada următoare, treceți în **Impozit datorat pentru trimestrele anterioare (cumulat)** tot impozitul datorat, inclusiv impozitul minim.

Contabilul stabilește scăderile din impozitul minim, tratamentul unei diferențe negative și mutarea sumelor din trimestrele anterioare între 691 și 697.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Impozit zero sau pierdere fiscală. | Calculul se postează fără notă. Dacă apare un mesaj despre limita de 70%, puneți 0 în **Pierdere dedusă efectiv**. |
| Calcul anual cu impozit de recuperat. | Odoo face o notă în roșu, cu suma negativă. |
| Ați postat note după calcul. | Anulați calculul, readuceți-l în ciornă, calculați din nou și verificați pierderea dedusă. |
| Nu vedeți calculul în listă. | Ștergeți filtrul **Postată**. |
| Apare un mesaj despre donații (6582). | Adăugați regula de ajustare indicată sau mutați suma pe contul de sponsorizare. |
| Cifra de afaceri din anul precedent a depășit 50 de milioane de euro. | Vedeți [Impozitul minim pe cifra de afaceri](#impozitul-minim-pe-cifra-de-afaceri). |
| Închideți exercițiul din checklist. | Postați nota de impozit, apoi închideți 691 sau 697 pe 121, apoi validați luna decembrie. |

**Proces:** CB042
