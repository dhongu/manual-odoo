# Comenzi de producție

O comandă de producție consumă componentele din stoc și introduce în stoc produsul finit. Odoo creează mișcările de stoc și, pentru categoriile cu evaluare automată, notele contabile.

## Înainte de a începe

- Aplicația **Producție** este instalată.
- Produsul finit are o listă de materiale (vedeți [Gestionare liste de materiale](gestionare-liste-de-materiale.md)).
- Componentele au stoc.
- Categoriile au **Evaluare stocuri** = **Perpetuă (la facturare)** și conturile corecte: materii prime 301 și 601, produse finite 345 și 711.

În exemplu, „Masă de birou Demo” are un blat și 4 picioare metalice.

## 1. Deschideți comenzile de producție

- Deschideți **Producție → Operații → Comenzi de producție**.
- Apăsați **Nou(ă)**.

![Lista comenzilor de producție, cu butonul Nou(ă) încadrat](images/cpr_01_comenzi.png)

## 2. Completați și confirmați comanda

- Selectați **Produs**. Odoo completează **Listă de materiale**.
- Introduceți **Cantitate**, de exemplu 5.
- Apăsați **Confirmă**.

![Comandă de producție în ciornă, cu produsul, cantitatea 5 și butonul Confirmă încadrate](images/cpr_02_comanda.png)

## 3. Verificați componentele

După confirmare, Odoo rezervă automat componentele din stoc.

- Verificați **Stare componente**. Pe fiecare linie apare **Disponibil** sau **Nu e disponibil**.
- Dacă o componentă lipsește, achiziționați-o. Dacă există fizic, corectați stocul printr-o inventariere.
- Pentru a relua rezervarea, selectați comanda în listă și apăsați **Rezervă**.

## 4. Introduceți cantitatea produsă

- La **Cantitate**, introduceți cantitatea fabricată. Odoo recalculează coloana **Consumat**.

  :::{warning}
  **Produce** mișcă stocul și înregistrează notele contabile. Verificați cantitățile înainte.
  :::
- Apăsați **Produce**.

![Comandă confirmată, cu starea componentelor, cantitatea produsă și butonul Produce încadrate](images/cpr_03_confirmata.png)

Dacă fabricați mai puțin decât cantitatea comenzii, Odoo vă întreabă ce faceți cu restul:

- **Creați restanță** păstrează restul într-o comandă nouă;
- **Închide producția** renunță la rest.

![Fereastra pentru producție parțială, cu butoanele Creați restanță și Închide producția încadrate](images/cpr_07_restanta.png)

## 5. Verificați mișcările și costul

Comanda trece în starea **Efectuat**.

![Comanda efectuată, cu butoanele Mișcări produs și Prezentare generală încadrate](images/cpr_04_efectuat.png)

- Apăsați **Mișcări produs**. Componentele pleacă din stoc, iar produsul finit intră în stoc.

![Mișcările de stoc ale comenzii: produsul finit intră în stoc, componentele ies](images/cpr_05_miscari.png)

- Reveniți la comandă și apăsați **Prezentare generală**.

Raportul arată **Costul unității** și **Cost CP** (costul comenzii de producție) pentru produs, componente și operații. La final apar totalurile pentru componente și operații.

![Prezentarea generală a comenzii, cu rândul produsului finit și rândul Operații încadrate](images/cpr_06_prezentare.png)

## Notele contabile

În exemplu, componentele costă 800,00 lei, iar operațiile 215,00 lei (3h 35m la 60 lei pe oră).

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Consum blat | 601 Cheltuieli cu materiile prime | 301 Materii prime | 500,00 lei |
| Consum picioare | 601 Cheltuieli cu materiile prime | 301 Materii prime | 300,00 lei |
| Obținere produs finit | 345 Produse finite | 711 Venituri aferente costurilor stocurilor de produse | 1.015,00 lei |

Valoarea produsului finit include costul operațiilor, calculat cu tariful pe oră al centrului de lucru. Odoo nu face notă separată pentru manoperă. Salariile și celelalte cheltuieli se înregistrează separat, în contabilitate.

:::{warning}
La sfârșitul lunii, comenzile neterminate nu au note contabile. Trimiteți contabilului lista lor, cu materialele consumate și orele lucrate, pentru producția în curs (331).
:::

Notele se văd în **Facturare → Contabilitate → Tranzacții → Note contabile**. Stabiliți conturile cu contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu ați pornit operațiile înainte de **Produce**. | Odoo folosește durata estimată a operațiilor la calculul costului. Verificați durata: ea intră în costul produsului. |
| Ați lucrat operațiile la centrele de lucru. | Vedeți [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md). |
| Vreți să redeschideți o comandă efectuată cu **Setează în curs**. | Butonul afectează notele contabile. Cereți întâi acordul contabilului. |
| Vreți să desfaceți produsul fabricat. | Vedeți [Gestionare comenzi de dezmembrare](gestionare-comenzi-de-dezmembrare.md). |

**Proces:** PD004
