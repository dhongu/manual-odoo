# Comenzi de producție

O comandă de producție consumă componentele din stoc și introduce în stoc produsul finit. Odoo creează mișcările de stoc și, pentru categoriile cu evaluare perpetuă, notele contabile.

## Înainte de a începe

- Aplicația **Producție** este instalată.
- Produsul finit are o listă de materiale (vedeți [Gestionare liste de materiale](gestionare-liste-de-materiale.md)).
- Componentele au stoc.
- Categoriile au **Evaluare stocuri** = **Perpetuă (la facturare)** și conturile corecte: materii prime 301 și 601, produse finite 345 și 711.

În exemplu, „Masă de lucru Demo” are un blat, 4 picioare metalice și un set de șuruburi.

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
- Pentru a relua rezervarea, apăsați **Verifică disponibilitatea**.

## 4. Introduceți cantitatea produsă

- La **Cantitate**, introduceți cantitatea fabricată, de exemplu 3. Odoo recalculează coloana **Consumat**.

  :::{warning}
  **Produce** mișcă stocul și înregistrează notele contabile. Verificați cantitățile înainte.
  :::
- Apăsați **Produce**.

Dacă fabricați toată cantitatea comenzii fără să o modificați, butonul se numește **Produce tot**.

![Comandă în desfășurare, cu starea componentelor, cantitatea produsă și butonul Produce încadrate](images/cpr_03_confirmata.png)

Dacă fabricați mai puțin decât cantitatea comenzii, Odoo vă întreabă ce faceți cu restul:

- **Creați o comandă de producție restantă** păstrează restul într-o comandă nouă;
- **Fără comandă de producție restantă** renunță la rest.

![Fereastra pentru producție parțială, cu cele două butoane încadrate](images/cpr_07_restanta.png)

## 5. Verificați mișcările și costul

Comanda trece în starea **Efectuat**. La producția parțială, comanda primește sufixul **-001**, iar restanța sufixul **-002**.

![Comanda efectuată, cu butoanele Mișcări produs și Prezentare generală încadrate](images/cpr_04_efectuat.png)

- Apăsați **Mișcări produs**. Componentele pleacă din stoc, iar produsul finit intră în stoc.

![Mișcările de stoc ale comenzii: produsul finit intră în stoc, componentele ies](images/cpr_05_miscari.png)

- Reveniți la comandă și apăsați **Prezentare generală**.

Raportul arată **Costul unității** și **Cost real** pentru produs, componente și operații. La final apar totalurile pentru componente și operații.

![Prezentarea generală a comenzii, cu rândul produsului finit și rândul Operații încadrate](images/cpr_06_prezentare.png)

## Notele contabile

În exemplu, la 3 mese, componentele costă 510,00 lei, iar operațiile 96,67 lei. Operațiile nu au fost pornite, deci Odoo a folosit durata estimată.

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Consum blat | 601 Cheltuieli cu materiile prime | 301 Materii prime | 300,00 lei |
| Consum picioare | 601 Cheltuieli cu materiile prime | 301 Materii prime | 180,00 lei |
| Consum șuruburi | 601 Cheltuieli cu materiile prime | 301 Materii prime | 30,00 lei |
| Obținere produs finit | 345 Produse finite | 711 Venituri aferente costurilor stocurilor de produse | 606,67 lei |

Valoarea produsului finit include costul operațiilor, calculat cu costul pe oră al centrului de lucru. Stabiliți costul pe oră cu contabilul, pe baza cheltuielilor reale.

În exemplu, Odoo nu face notă separată pentru operații. Dacă locația de producție are un cont de evaluare, Odoo poate genera și o astfel de notă. Salariile se înregistrează din statul de plată.

:::{important}
Odoo nu înregistrează automat producția în curs (331). La sfârșitul lunii, trimiteți contabilului lista comenzilor neterminate, cu materialele consumate, orele lucrate și stadiul lor. Contabilul înregistrează 331 = 711 și reia suma la începutul lunii următoare.
:::

Notele se văd în **Facturare → Contabilitate → Tranzacții → Note contabile**. Stabiliți conturile cu contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu ați pornit operațiile înainte de **Produce**. | Odoo folosește durata estimată a operațiilor la calculul costului. Verificați durata: ea intră în costul produsului. |
| Ați lucrat operațiile la centrele de lucru. | Vedeți [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md). |
| Vreți să desfaceți produsul fabricat. | Vedeți [Gestionare comenzi de dezmembrare](gestionare-comenzi-de-dezmembrare.md). |

**Proces:** PD004
