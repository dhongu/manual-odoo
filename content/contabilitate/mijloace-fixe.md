# Mijloace Fixe

Un mijloc fix este un bun pe care firma îl folosește mai mult de un an și care are cel puțin valoarea prevăzută de lege. Pentru bunurile intrate din anul fiscal 2026, pragul fiscal este de 5.000 lei. În Odoo, factura de furnizor creează mijlocul fix, iar Odoo calculează apoi amortizarea. Odoo nu verifică pragul. Stabiliți cu contabilul încadrarea bunului și durata de amortizare.

## Înainte de a începe

- Funcțiile din **Informații RO** apar numai dacă localizarea pentru mijloace fixe este instalată la dumneavoastră.
- Aveți un furnizor, un produs și, de preferat, un jurnal separat pentru amortizare.
- Administratorul contabil a încărcat modelele românești de amortizare. Calea este **Contabilitate → Configurare → Contabilitate → Modele de amortizare**, butonul **Încarcă modelele RO**.
- Pe modelele folosite, alegeți jurnalul de amortizare. Fără această alegere, notele pot ajunge într-un jurnal nepotrivit.

## 1. Verificați contul de imobilizări

- Deschideți contul din **Contabilitate → Configurare → Plan de conturi**, de exemplu 213100.
- La **Tip**, contul are **Mijloace Fixe**.
- În grupul **Depreciere**, verificați modelul, contul de amortizare acumulată și contul de cheltuieli.

![Contul 213100 cu tipul Mijloace Fixe și grupul Depreciere completat](images/mfx_01_cont_depreciere.png)

Butonul **Încarcă modelele RO** completează aceste câmpuri doar unde sunt goale. Orice factură de furnizor pe un cont de tip **Mijloace Fixe** creează automat mijlocul fix, în ciornă. Nu creați manual mijlocul fix din listă.

## 2. Setați contul furnizorului

- Deschideți fișa furnizorului și pagina **Contabilitate**.
- La **Cont datorii**, selectați **404100 Furnizori de imobilizări**.

![Fișa furnizorului cu contul de datorii 404100](images/mfx_02_cont_datorii_furnizor.png)

Dacă lăsați contul implicit, factura ajunge pe furnizorii obișnuiți (401).

## 3. Cumpărați și facturați bunul

- Creați comanda de achiziție și confirmați-o.
- Validați recepția, dacă produsul are recepție.
- Creați factura furnizorului, completați data și confirmați-o.

Nota facturii din exemplu, pentru un utilaj de 12.000 lei cu TVA 21%:

| Cont | Debit | Credit |
|---|---:|---:|
| 213100 Echipamente tehnologice | 12.000,00 | |
| 442600 TVA deductibilă | 2.520,00 | |
| 404100 Furnizori de imobilizări | | 14.520,00 |

Pe factură apare butonul **Activ(e)**. Apăsați-l și deschideți mijlocul fix.

![Factura cu butonul Activ(e) și linia de credit pe contul 404100](images/mfx_03_nota_factura.png)

Imobilizările necorporale (software, licențe) nu se creează din factură. Le creați din **Contabilitate → Contabilitate → Active și pasive → Active → Nou(ă)**, cu modelul potrivit.

## 4. Completați informațiile mijlocului fix

Lista mijloacelor fixe este în **Contabilitate → Contabilitate → Active și pasive → Active**. Mijlocul fix din factură este în starea **Ciornă**.

În pagina **Active**:

- Verificați **Model de amortizare**, **Durată (luni)**, **Cont de Devalorizare** și **Cont de cheltuieli**.
- Apăsați **Generează nr. inventar** sau completați **Nr. inventar** manual.

În pagina **Informații RO**:

- Completați **Data PIF** (data punerii în funcțiune).
- Completați **Locație** și **Responsabil custodie**.
- Verificați **DNU catalog HG 2139/2004 (ani)** și **Cod de clasificare (HG 2139/2004)**. Valorile vin din modelul de amortizare.
- Verificați grupul **Amortizare fiscală (Cod fiscal art. 28)**.
- Pentru un autoturism din categoria M1, bifați **Autoturism M1**. Fiscal, amortizarea se deduce în limita a 1.500 lei pe lună pentru fiecare autoturism, cu excepțiile din lege. În contabilitate, amortizarea se înregistrează integral.

![Pagina Informații RO cu data punerii în funcțiune, locația, responsabilul și butonul Confirmă](images/mfx_04_informatii_ro.png)

Grupul **Recepție (OMFP 2634/2015, 14-2-5)** cuprinde:

- **Document de recepție**: PV de recepție (14-2-5), recepție provizorie (14-2-5/a) sau punere în funcțiune (14-2-5/b);
- **Comisia de recepție**;
- **Constatări și concluzii**.

Odoo completează **Nr. PV de recepție** la confirmare.

Dacă doriți ca amortizarea contabilă să urmeze planul fiscal, alegeți pe modelul de amortizare metoda **Conform planului fiscal (RO)**. Faceți acest lucru numai dacă firma are aceeași politică în contabilitate și în fiscal.

## 5. Confirmați mijlocul fix

- Apăsați **Confirmă**.

Odoo trece mijlocul fix în starea **În execuție** și calculează planul de amortizare. Amortizarea începe din luna următoare punerii în funcțiune.

:::{warning}
Notele pentru lunile deja trecute se postează imediat. Verificați datele și conturile înainte de **Confirmă**.
:::

- Deschideți pagina **Panou Devalorizare**.

![Mijlocul fix în execuție, cu planul de amortizare de 125 lei pe lună](images/mfx_05_plan_amortizare.png)

În exemplu, punerea în funcțiune este pe 20 iunie, iar prima notă este la 31 iulie. Fiecare lună are nota:

| Cont | Debit | Credit |
|---|---:|---:|
| 681100 Cheltuieli cu amortizarea | 125,00 | |
| 281300 Amortizarea instalațiilor și mijloacelor de transport | | 125,00 |

Notele lunilor următoare rămân în ciornă și se postează la data lor.

Casarea, vânzarea, reevaluarea, punerea în funcțiune din 231, închiderea lunii și registrul sunt în articolul [Mijloace Fixe: operațiuni și rapoarte](mijloace-fixe-operatiuni.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura nu a creat mijlocul fix. | Verificați dacă linia este pe un cont de tip **Mijloace Fixe**. Conturile de imobilizări necorporale nu creează activul. |
| Durata firmei diferă de cea din catalog. | Modificați **Durată (luni)** înainte de confirmare și documentați politica. |
| Bunul se recepționează fără factură. | Nu creați un al doilea activ când sosește factura. Stabiliți fluxul cu contabilul. |
| Ați confirmat cu date greșite. | Nu ștergeți notele postate. Cereți contabilului corecția. |

**Proces:** CB028
