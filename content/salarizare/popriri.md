# Popriri pe salarii

Înregistrați popririle, pensiile de întreținere și cesiunile, iar Odoo le reține pe fluturaș. Verificați separat lunile cu concediu medical sau diurnă.

## Înainte de a începe

- Aveți adresa de poprire, hotărârea sau contractul de cesiune.
- Creditorul există în contacte și are contul bancar completat.
- Angajatul are contractul completat.

Plafoanele se aplică venitului net de dinaintea reținerilor:

| Reținere | Regula salarială | Cel mult |
|---|---|---|
| Pensie de întreținere | **Pensie alimentară** | 1/2 |
| Poprire | **Poprire salarială** | 1/3 |
| Cesiune | **Alocarea salariilor** | plafonul comun |
| Toate cele trei la un loc | | 1/2 |

Odoo nu include în acest plafon celelalte rețineri de pe fluturaș. Verificați manual totalul. Pentru cesiune, Odoo poate reține până la 1/2; cereți juristului confirmarea plafonului.

:::{warning}
Odoo include în venitul net indemnizația de concediu medical și diurna impozabilă. Indemnizația pentru incapacitate de muncă se poate popri doar pentru întreținere și despăgubiri pentru vătămare sau deces. Din această indemnizație se reține cel mult jumătate. Diurna, indemnizația de maternitate și cea pentru îngrijirea copilului bolnav nu se pot popri. În aceste luni, calculați manual suma și verificați reținerea înainte de validare.
:::

Odoo reține întâi pensia, apoi poprirea, apoi cesiunea. Această ordine este a programului și nu acoperă toate cazurile din lege.

## 1. Completați salariul minim net

Acest pas este obligatoriu dacă aveți rețineri și se face de către administratorul salarizării.

- Deschideți **Stat de plată → Configurare → Salariu → Regulă Parametri**.
- Deschideți **Romania Garnishment Parameters** și adăugați o linie nouă în **Istoric**.
- Completați **De la** și valoarea, în aceeași formă ca linia existentă.

![Istoricul parametrului, cu butonul de adăugare și linia existentă cu valoarea 0](images/pop_05_salariu_minim.png)

Cu valoarea 0, Odoo nu aplică protecția cerută de lege. Dacă venitul net este sub salariul minim net, se reține doar partea care depășește jumătate din acesta. Plafoanele de 1/2 și 1/3 rămân valabile.

## 2. Creați ajustarea

- Deschideți **Stat de plată → Fluturași de salariu → Ajustări ale fluturașilor de salariu**.
- Apăsați **Nou(ă)**.
- Selectați **Angajați** și **Regula salarială**.
- Completați **Sumă fluturaș de salariu**, **Dată început** și **Repetă**.
- Completați **Descrierea fluturașului de salariu**, apoi apăsați **Creează**.

![Fereastra de creare a ajustării, completată pentru o poprire de 9.000 lei](images/pop_01_ajustare_noua.png)

Fără **Repetă**, suma este datoria totală și scade cu cât se reține. Cu **Repetă**, suma se cere pe fiecare fluturaș, cum se întâmplă de regulă la pensia de întreținere.

Exemplul folosește pensie de 800 lei, cu **Repetă**, și o datorie de 9.000 lei.

## 3. Completați dosarul și creditorul

- Deschideți ajustarea din listă.
- Completați **Nr. dosar de executare** și **Executor / creditor**.
- Selectați **Cont creditor**, apoi salvați.

![Ajustarea popririi, cu dosarul, creditorul, contul creditorului și butonul de salvare](images/pop_02_dosar_executor.png)

**Cont creditor** apare după alegerea creditorului și arată numai conturile lui. Aceste trei câmpuri sunt informative și nu schimbă calculul.

## 4. Calculați fluturașul

- Creați fluturașul sau lotul lunii și calculați-l.
- Citiți avertizarea galbenă de pe fluturaș.

Avertizarea apare când Odoo reține mai puțin decât ați cerut. Restul rămâne datorat. Cu **Repetă**, urmăriți separat restanța, deoarece Odoo nu o reportează.

![Fluturașul lui Mihai Dobre, cu avertizarea popririi și butonul de ajustări](images/pop_03_fluturas_avertizare.png)

## 5. Verificați reținerile

- Deschideți pagina **Calcul Salariu**.
- Verificați liniile de pensie și de poprire, apoi **Salariu net**.

![Calculul salariului, cu pensia de 800 lei, poprirea de 598 lei și netul de 1.398 lei](images/pop_04_calcul.png)

În exemplu, venitul net înainte de rețineri este 5.007 − 1.252 − 582 − 377 = 2.796 lei. Plafonul comun este 1.398 lei.

Pensia de 800 lei se reține întreagă. Poprirea primește restul de 598 lei, mai puțin decât o treime din venit.

## 6. Verificați nota contabilă

- Validați fluturașul.
- Apăsați **Înregistrare de jurnal** și verificați rândurile cu contul 4271.

![Nota în ciornă, cu pensia și poprirea pe contul 4271](images/pop_06_nota.png)

Nota conține sumele reținute, nu pe cele cerute. Partenerul de pe aceste rânduri este angajatul, nu creditorul.

Virați sumele din aplicația băncii:

- La poprirea executorului, consemnați suma în contul din adresă, în 5 zile de la plata salariului. Trimiteți executorului dovada plății.
- La poprirea pentru întreținere, plătiți direct creditorului, în același termen.
- La poprirea ANAF, virați suma în 3 zile lucrătoare, în contul indicat de organul fiscal.

Contabilul înregistrează plata 4271 = 5121.

## 7. Urmăriți suma rămasă

După ce fluturașul devine **Plătit**, Odoo înregistrează suma reținută pe ajustare.

- Deschideți lista ajustărilor.
- Din butonul de coloane, afișați **Sumă plătită**.

![Lista ajustărilor, cu suma plătită de 598 lei și valoarea rămasă de 8.402 lei](images/pop_07_suma_platita.png)

La poprirea fără **Repetă**, coloana **Valoare** arată ce a mai rămas de reținut. Ajustarea se închide când nu mai rămâne nimic.

Dacă marcați fluturașul ca neplătit, Odoo anulează suma înregistrată.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| **… se cer …, dar se pot reține doar …** | Nu este o eroare. Fără **Repetă**, restul se reține în lunile următoare. |
| Reținerea lipsește de pe fluturaș | Verificați data de început, starea și regula ajustării, apoi recalculați. |
| Suma rămasă nu scade | Marcați fluturașul ca plătit. |
| Popririle executorilor depășesc suma urmăribilă | Consemnați suma maximă și înștiințați toți executorii. Distribuirea o face executorul competent. |
| Există și o poprire ANAF | Anunțați în scris toți creditorii și cereți juristului ordinea de plată. |
| Salariatul pleacă din firmă | Trimiteți actele noului angajator. Dacă nu îl cunoașteți, înștiințați creditorul. |
