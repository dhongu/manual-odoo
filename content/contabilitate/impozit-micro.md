# Impozitul pe veniturile microîntreprinderilor

O microîntreprindere plătește impozit pe venituri, nu pe profit. Odoo adună veniturile trimestrului din contabilitate, scade veniturile care nu se impozitează, aplică cota și înregistrează nota contabilă. Suma ajunge apoi automat în [declarația 100](declaratia-100.md).

Calculul acoperă situațiile obișnuite. Legea prevede și elemente pe care Odoo nu le poate deduce din conturi, iar pe acestea le verificați dumneavoastră la pasul 3. Ecranele apar numai dacă funcția este instalată în baza dumneavoastră.

## Condițiile regimului

- Cota este 1% din 1 ianuarie 2026.
- Cifra de afaceri nu depășește 100.000 EUR, împreună cu cea a întreprinderilor legate.
- Firma are cel puțin un salariat, în condițiile Codului fiscal.

Pentru încadrarea în anul 2027, plafonul se verifică la cursul de la 31 decembrie 2026. În cursul anului se folosește același curs, de la închiderea anului precedent. Celelalte condiții de încadrare le stabiliți cu contabilul.

## Înainte de a începe

- Facturile și celelalte venituri ale trimestrului sunt înregistrate și postate.
- Aveți drept de contabil.
- Contabilul a stabilit ce conturi de venituri nu intră în baza de impozitare.

## 1. Configurați regimul fiscal

- Deschideți **Contabilitate → Configurare → Setări**, la secțiunea **Regim Fiscal Micro-Întreprindere (RO)**.
- La **Regim fiscal** ①, alegeți impozitul pentru microîntreprinderi.
- Verificați **Prag micro (EUR)** ②.
- La **Conturi excluse din baza micro** ③, adăugați conturile stabilite cu contabilul, apoi apăsați **Salvează**.

![Setările regimului fiscal, cu plafonul și conturile excluse](images/mic_00_setari.png)

Dacă lista rămâne goală, Odoo aplică impozitul pe toate veniturile. Tabelul de mai jos este un punct de plecare pentru discuția cu contabilul:

| Conturi | Recomandare |
|---|---|
| 711, 712, 721, 722 | Se exclud: variația stocurilor, servicii în curs, producția de imobilizări. |
| 741, 7584 | Se exclud: subvenții. |
| 765 | Se exclude: diferențe favorabile de curs. Vedeți pasul 3 pentru trimestrul IV. |
| 761 | Se exclud numai dividendele care îndeplinesc condițiile legii. |
| 768, 758, 781, 786 | Numai unele venituri se exclud. Folosiți conturi analitice separate. |
| 709 | Nu îl adăugați. Odoo scade deja reducerile comerciale acordate din totalul veniturilor. |

## 2. Calculați trimestrul

- Deschideți **Contabilitate → Contabilitate → Impozit Micro-Întreprindere** și apăsați **Nou(ă)**.
- Completați **An fiscal** și **Trimestru** ①, apoi alegeți jurnalul de operații diverse ②.
- Apăsați **Calculează venituri** ③.

![Calculul nou pentru trimestrul IV 2026, cu trimestrul, jurnalul și butonul Calculează venituri](images/mic_01_calcul_nou.png)

Fiecare trimestru se calculează separat, numai din veniturile lui. Impozitul trimestrelor anterioare nu se scade.

## 3. Verificați baza de impozitare

- Comparați **Venituri totale din exploatare** ① cu rulajul conturilor de venituri din balanță.
- Verificați **(-) Venituri excluse din baza micro** ②.
- Verificați impozitul datorat ③. Câmpul poate apărea cu eticheta în engleză, **= Due This Quarter**.

![Calculul completat: 105.000 lei venituri, 5.000 lei excluși și 1.000 lei impozit](images/mic_02_calculat.png)

În exemplu, din venituri de 105.000 lei se exclude o subvenție de 5.000 lei. Rămâne o bază de 100.000 lei, iar impozitul de 1% este 1.000 lei.

Legea cere să adăugați la bază și elemente pe care Odoo nu le calculează:

- reducerile comerciale primite după facturare, din contul 609;
- în trimestrul IV, diferența favorabilă dintre veniturile și cheltuielile din diferențe de curs, cumulată de la începutul anului;
- rezervele deduse anterior și folosite sau anulate în trimestru.

Dacă aveți astfel de sume, corectați veniturile direct pe calcul, cât timp este în **Ciornă**, și notați motivul în mesajele din dreapta. Nu mai apăsați apoi **Calculează venituri**, deoarece Odoo înlocuiește sumele modificate.

:::{warning}
Verificați separat conturile excluse care au sold debitor pe trimestru, de exemplu 711 atunci când stocurile scad. În acest caz, Odoo nu le elimină din calcul, iar impozitul iese prea mic. Pentru vânzări de 100.000 lei și un sold debitor de 30.000 lei pe 711, baza corectă este 100.000 lei, nu 70.000 lei.
:::

Pentru a corecta calculul, cât timp este în **Ciornă**:

- adăugați soldul debitor înapoi la **Venituri totale din exploatare**: 70.000 + 30.000 = 100.000 lei;
- la **(-) Venituri excluse din baza micro**, treceți numai suma conturilor excluse care au sold creditor.

Dacă aveți în plus o subvenție de 10.000 lei, totalul devine 110.000 lei, excluderile 10.000 lei, iar baza rămâne 100.000 lei.

## 4. Postați nota contabilă

- Apăsați **Postează nota** ④. Odoo înregistrează impozitul la sfârșitul trimestrului, în debitul contului 698 și în creditul contului 4418.
- Apăsați **Vezi nota contabilă** pentru a verifica înregistrarea.

![Nota contabilă a impozitului: 698 în debit și 441180 în credit, 1.000 lei](images/mic_03_nota.png)

În planul de conturi din Odoo, contul 4418 are analiticul 441180. Declarația 100 citește acest analitic, deci nu creați un cont 4418 separat: suma ar ajunge în el și ar lipsi din declarație.

## 5. Declarați și plătiți

- Deschideți [declarația 100](declaratia-100.md) pentru ultima lună a trimestrului și verificați rândul 121.
- Depuneți declarația și plătiți impozitul până la termen.

Termenul este 25 a lunii următoare trimestrului, atât pentru declarație, cât și pentru plată. Pentru trimestrul IV 2026, termenul este 25 ianuarie 2027. Termenul de 25 iunie pentru trimestrul IV a fost valabil numai pentru anii 2021–2025.

Dacă validatorul ANAF semnalează altă scadență pentru trimestrul IV, vedeți secțiunea despre termene din [Declarația 100](declaratia-100.md).

## 6. Urmăriți plafonul

Dacă depășiți plafonul în cursul anului, firma trece la impozit pe profit începând cu trimestrul în care l-a depășit. În cursul anului, la cifra de afaceri se adaugă și vânzările de mijloace fixe sau de terenuri, dacă cedați mai mult de un activ din aceeași subgrupă, respectiv mai mult de un teren.

Dacă pierdeți condiția privind salariatul și nu o îndepliniți din nou în termenul legal, trecerea se face din trimestrul următor.

Odoo are o verificare automată a plafonului, oprită implicit. Ea este orientativă: folosește toate veniturile, nu doar cifra de afaceri, cursul zilei în locul celui de la sfârșitul anului precedent și nu include întreprinderile legate. Dacă este pornită, avertizează la 80% din plafon, iar la depășire schimbă regimul companiei. De aceea, verificați plafonul manual în fiecare trimestru și discutați cu contabilul înainte de a o porni.

Când ieșiți din regim:

- schimbați **Regim fiscal** în setări și nu mai postați calculul pentru trimestrul depășirii;
- calculați [impozitul pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md) cu veniturile și cheltuielile de la începutul acelui trimestru;
- verificați cu contabilul diferența favorabilă de curs cumulată: se impozitează în primul trimestru de profit, cu excepția ieșirii în trimestrul I;
- declarați la ANAF modificarea vectorului fiscal, în termenul confirmat de contabil.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați postat calculul, apoi ați modificat veniturile. | Apăsați **Anulează** și confirmați, apoi **Resetează la ciornă** și calculați din nou. Odoo anulează nota veche. |
| Ați depus deja declarația 100 cu suma greșită. | Corectați nota, apoi depuneți formularul 710. Vedeți [Declarația 100 și rectificarea ei](declaratia-100.md). |
| Odoo anunță că impozitul este zero. | Verificați trimestrul și veniturile postate. Dacă nu aveți venituri, nota nu este necesară, dar depuneți declarația 100 cu suma zero din programul ANAF. |
| Calculele mai vechi au scăzut impozitul trimestrelor anterioare. | Recalculați trimestrul și stabiliți cu contabilul diferența de înregistrat și de declarat. |
| Impozitul nu apare în declarația 100. | Verificați că ați selectat ultima lună a trimestrului și că nota folosește contul 441180. |

## Articole conexe

- [Declarația 100 și rectificarea ei](declaratia-100.md)
- [Validarea și depunerea declarațiilor ANAF](depunere-declaratii.md)
- [Impozitul pe profit](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md)
