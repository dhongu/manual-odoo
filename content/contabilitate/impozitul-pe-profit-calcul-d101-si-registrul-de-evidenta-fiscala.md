# Impozitul pe profit: calcul, D101 și registrul de evidență fiscală

Odoo calculează impozitul pe profit din contabilitate, pe trimestru sau pe an. Din calculul anual rezultă D101 și registrul de evidență fiscală.

În sistemul trimestrial, impozitul pentru trimestrele I–III se declară prin D100 și se plătește până la 25 a lunii următoare. Pentru trimestrul IV nu se depune D100; impozitul se definitivează prin D101. Dacă firma folosește plăți anticipate, verificați-le cu contabilul.

Ecranele apar numai dacă funcțiile de impozit pe profit și D101 sunt instalate.

## Înainte de a începe

- Firma plătește impozit pe profit, nu impozit pe veniturile microîntreprinderilor.
- Aveți conturile 691 și 4411 și un jurnal de operațiuni diverse.
- Ați postat documentele perioadei.

## 1. Configurați ajustările fiscale

Faceți acest pas o singură dată.

- Deschideți **Contabilitate → Configurare → Configurare Impozit Profit → Ajustări fiscale profit**.
- Apăsați **Nou(ă)** și selectați **Cont contabil**.
- Selectați **Tip ajustare** și completați **Procent (%)** și **Temei legal**.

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

![Lista pierderilor fiscale, cu anul, pierderea inițială și suma rămasă](images/imp_02_pierderi.png)

Pierderea anului curent nu se adaugă singură. Adăugați-o după depunerea declarației.

## 3. Calculați din contabilitate

- Deschideți **Contabilitate → Contabilitate → Impozit pe Profit** și apăsați **Nou(ă)**.
- Completați **An fiscal**, **Perioadă** (**Anual** sau T1–T3) și **Jurnal**.
- Apăsați **Calculează din contabilitate**.

![Calculul în ciornă, cu anul, perioada, jurnalul și butonul Calculează din contabilitate](images/imp_03_calcul_ciorna.png)

Calculul citește rulajele anului. Notele de închidere pe 121 sunt excluse, deci închiderea lunară nu golește calculul.

## 4. Verificați rezultatul și pierderea

- Comparați **Profit/pierdere contabilă** cu balanța.
- Verificați **Cheltuieli nedeductibile** și protocolul.
- Dacă aveți pierderi reportate, apăsați **Sugerează deducere pierdere**.

![Rezultatul contabil, ajustările fiscale și butonul de deducere a pierderii](images/imp_04_rezultat_ajustari.png)

**Atenție:** fără acest buton, pierderea dedusă rămâne 0 și impozitul iese mai mare.

![Pierderea reportată, pierderea dedusă și baza impozabilă](images/imp_05_pierdere_baza.png)

![Impozitul calculat și suma de plată](images/imp_06_impozit_de_plata.png)

**Atenție:** la calculul pentru T2, T3 și anual, completați **Impozit datorat pentru trimestrele anterioare (cumulat)** cu impozitul declarat prin D100 pentru același an. Odoo nu îl preia singur. Altfel, nota înregistrează impozitul a doua oară.

În exemplu, baza este 69.087 lei, iar impozitul de plată este 11.054 lei.

Câmpul **Cotă impozit (%)** poate afișa 1600. Calculul folosește 16%.

## 5. Postați calculul

**Atenție:** butonul creează nota contabilă și blochează calculul.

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
- Postați calculul, ca la pasul 5. Fără postare, exportul D101 nu apare.
- Dacă Odoo a creat o notă, apăsați **Vezi nota contabilă**, apoi **Stornează nota contabilă**. Folosiți data notei inițiale.
- Înregistrați manual nota 697 = 4417. Suma este impozitul minim cumulat, minus impozitul datorat pentru trimestrele anterioare.
- Verificați că toate notele sunt postate, apoi închideți 697 pe 121.
- Generați registrul din calculul postat.
- Completați manual D101.

**Atenție:** nu depuneți fișierul D101 generat de Odoo. El conține impozitul pe profit, nu impozitul minim.

**Atenție:** după stornare, nu anulați calculul. Odoo ar anula nota inițială, iar stornarea ar rămâne. Dacă trebuie să recalculați, anulați întâi stornarea și nota 697 = 4417.

La perioada următoare, treceți în **Impozit datorat pentru trimestrele anterioare (cumulat)** tot impozitul datorat, inclusiv impozitul minim.

Contabilul stabilește scăderile din impozitul minim, tratamentul unei diferențe negative și mutarea sumelor din trimestrele anterioare între 691 și 697.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Impozit zero sau pierdere fiscală. | Calculul se postează fără notă. |
| Calcul anual cu impozit de recuperat. | Odoo face o notă în roșu, cu suma negativă. |
| Ați postat note după calcul. | Anulați calculul, readuceți-l în ciornă și calculați din nou. |
| Cifra de afaceri din anul precedent a depășit 50 de milioane de euro. | Vedeți [Impozitul minim pe cifra de afaceri](#impozitul-minim-pe-cifra-de-afaceri). |
| Închideți exercițiul din checklist. | Postați nota de impozit, apoi închideți 691 pe 121, apoi validați luna decembrie. |

**Proces:** CB042
