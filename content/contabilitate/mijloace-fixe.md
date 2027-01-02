# Mijloace fixe

Un mijloc fix este un bun pe care firma îl folosește mai mult de un an și care are cel puțin valoarea prevăzută de lege. Pentru bunurile intrate din anul fiscal 2026, pragul fiscal este de 5.000 lei. Factura de furnizor creează mijlocul fix, iar Odoo calculează apoi amortizarea.

:::{warning}
Odoo nu verifică pragul de valoare. Stabiliți prin politica contabilă încadrarea bunului și durata de amortizare.
:::

## Înainte de a începe

- Funcțiile din pagina **Informații RO** apar numai dacă localizarea pentru mijloace fixe este instalată.
- Aveți un furnizor, un produs și un jurnal separat pentru amortizare, de tip **Diverse**.
- Aveți drept de contabil.

## 1. Pregătiți modelele de amortizare

- Deschideți **Contabilitate → Configurare → Contabilitate → Modele active**.
- Apăsați **Încarcă modelele RO**. Odoo creează modelele românești, cu durata și conturile fiecărui grup de bunuri.
- Deschideți modelul pe care îl folosiți.
- Verificați **Cont de Devalorizare** ① (amortizarea cumulată) și **Cont de cheltuieli** ②.
- La **Jurnal** ③, selectați jurnalul de amortizare al firmei.

![Modelul de amortizare cu cele două conturi și jurnalul](images/mfa_01_model.png)

:::{important}
Modelele încărcate pot primi un jurnal nepotrivit, de exemplu cel al declarațiilor fiscale. Verificați jurnalul pe fiecare model folosit.
:::

## 2. Verificați contul de imobilizări

- Deschideți contul din **Contabilitate → Configurare → Contabilitate → Plan de Conturi**, de exemplu 213100.
- Deschideți pagina **Automatizare** ①.
- La **Automatizează activul** ②, selectați **Creează în stadiu de proiect**.
- La **Model activ** ③, selectați modelul de amortizare.

![Contul 213100, pagina Automatizare, cu modelul de amortizare](images/mfa_02_cont.png)

Cu aceste setări, orice factură de furnizor pe acest cont creează mijlocul fix, în ciornă.

O linie cu cantitatea 2 creează un singur mijloc fix, cu valoarea totală. Pentru câte un mijloc fix pe bucată, bifați **Gestionează elemente** pe cont.

## 3. Setați contul furnizorului

- Deschideți fișa furnizorului și pagina **Contabilitate** ①.
- La **Cont datorii** ②, selectați **404100 Furnizori de imobilizări**.

![Fișa furnizorului cu contul de datorii 404100](images/mfa_03_furnizor.png)

Dacă lăsați contul implicit, factura ajunge pe furnizorii obișnuiți (401).

## 4. Cumpărați și facturați bunul

- Creați comanda de achiziție și confirmați-o.
- Validați recepția, dacă produsul are recepție.
- Creați factura furnizorului. Pe linie, verificați contul de imobilizări.
- Completați data facturii și confirmați factura.

Nota facturii din exemplu, pentru un utilaj de 12.000 lei cu TVA 21%:

| Cont | Debit | Credit |
|---|---:|---:|
| 213100 Echipamente tehnologice | 12.000,00 | |
| 442600 TVA deductibilă | 2.520,00 | |
| 404100 Furnizori de imobilizări | | 14.520,00 |

- Apăsați butonul **Activ(e)** ① și deschideți mijlocul fix.
- În pagina **Elemente jurnal**, verificați contul 404100 ②.

![Factura cu butonul Activ(e) și linia de credit pe contul 404100](images/mfa_04_factura.png)

## 5. Completați informațiile mijlocului fix

Lista mijloacelor fixe este în **Contabilitate → Contabilitate → Active și pasive → Active**. Mijlocul fix din factură este în starea **Ciornă**.

În pagina **Active**:

- Verificați **Model activ**, **Metodă**, **Durată**, **Cont de Devalorizare**, **Cont de cheltuieli** și **Jurnal**.
- Apăsați **Generează nr. inventar** sau completați **Nr. inventar** manual.

:::{important}
Verificați modelul la fiecare bun. Contul 213300 poate propune modelul pentru autoturisme, iar 213200 pe cel pentru aparate de măsură. Pentru o utilitară sau un calculator, schimbați modelul.
:::

În pagina **Informații RO** ①:

- Completați **Data PIF** ②, adică data punerii în funcțiune.
- Completați **Locație** ③ și **Responsabil custodie** ④.
- Verificați **DNU catalog HG 2139/2004 (ani)** și **Cod de clasificare (HG 2139/2004)**. Valorile vin din model.
- Verificați grupul **Amortizare fiscală**.

![Pagina Informații RO cu data punerii în funcțiune, locația, responsabilul și butonul Confirmă](images/mfa_05_informatii.png)

Pentru un autoturism din categoria M1, bifați **Autoturism M1**. Fiscal, amortizarea se deduce în limita a 1.500 lei pe lună pentru fiecare autoturism, cu excepțiile din lege. În contabilitate, amortizarea se înregistrează integral.

Grupul **Recepție** cuprinde documentul, comisia și constatările. Odoo completează **Nr. PV de recepție** la confirmare.

### Metoda de amortizare

| Metodă | Când o folosiți |
|---|---|
| **Linie dreaptă** | Aceeași sumă în fiecare lună. Este metoda modelelor românești. |
| **Conform planului fiscal (RO)** | Amortizarea contabilă urmează planul fiscal, de exemplu cel accelerat. |

Alegeți **Conform planului fiscal (RO)** numai dacă firma are aceeași politică în contabilitate și în fiscal.

## 6. Confirmați mijlocul fix

:::{important}
Notele pentru lunile deja trecute se postează imediat. Verificați datele și conturile înainte de confirmare.
:::

- Apăsați **Confirmă** ⑤.

Odoo trece mijlocul fix în starea **În execuție** ① și calculează planul de amortizare. Amortizarea începe din luna următoare punerii în funcțiune.

- Deschideți pagina **Panou Devalorizare** ②.
- Verificați prima lună ③ și suma lunară.

![Mijlocul fix în execuție, cu planul de amortizare de 125 lei pe lună](images/mfa_06_plan.png)

În exemplu, punerea în funcțiune este pe 20 iunie, iar prima notă este la 31 iulie. Fiecare lună are nota:

| Cont | Debit | Credit |
|---|---:|---:|
| 681100 Cheltuieli cu amortizarea | 125,00 | |
| 281300 Amortizarea instalațiilor și mijloacelor de transport | | 125,00 |

Notele lunilor următoare rămân în ciornă și se postează la data lor.

### Amortizarea cumulată în anul următor

:::{warning}
La 1 ianuarie, **Balanța de verificare** nu reportează soldul conturilor 28x. Suma apare în **Rezultat reportat**, deși nu este rezultat.
:::

În exemplu, contul 281300 are sold creditor 1.114,58 lei la 31.12.2026. În balanța pe ianuarie 2027, contul nu mai apare.

- Verificați amortizarea cumulată în **Registrul imobilizărilor (RO)**, nu în balanța anului nou.
- Pentru soldul corect în balanță, alegeți o perioadă care începe înainte de prima amortizare.
- Nu faceți notă contabilă pentru această diferență. Soldul din contabilitate este corect; numai afișarea este greșită.

Casarea, vânzarea, reevaluarea, punerea în funcțiune din 231, închiderea lunii și registrul sunt în articolul [Mijloace fixe: operațiuni și rapoarte](mijloace-fixe-operatiuni.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura nu a creat mijlocul fix. | Verificați contul liniei. În pagina **Automatizare** a contului, **Automatizează activul** nu trebuie să fie pe **Nu**. |
| Bunul este un teren sau o investiție în curs. | Conturile 211 și 231 nu creează mijloc fix din factură. Pentru 231, folosiți punerea în funcțiune. |
| Data PIF este înaintea datei de achiziție. | Odoo refuză data. Corectați **Data PIF** sau **Dată achiziție**. |
| Data PIF lipsește. | Amortizarea pornește din luna următoare achiziției. Completați data înainte de confirmare. |
| Durata firmei diferă de cea din catalog. | Modificați **Durată** înainte de confirmare și documentați politica. |
| Bunul se recepționează fără factură. | Nu creați un al doilea activ când sosește factura. Stabiliți fluxul prin politica contabilă. |
| Ați confirmat cu date greșite. | Nu ștergeți notele postate. Stabiliți corecția prin politica contabilă. |

**Proces:** CB028
