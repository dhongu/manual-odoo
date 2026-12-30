# Calculul salariilor și sporurilor

Calculați salariile unei luni cu un lot de plată. Odoo adaugă sporurile, calculează contribuțiile și impozitul, apoi pregătește fluturașul fiecărui angajat.

## Înainte de a începe

- Aveți acces la aplicația **Stat de plată**.
- Fiecare angajat are un contract cu structura **România: Plată obișnuită** și un salariu.
- Concediile aprobate, pontajul și certificatele medicale ale lunii sunt introduse înainte de calcul.

## 1. Verificați sporurile firmei

- Deschideți **Stat de plată → Configurare → Sporuri salariale**.
- Verificați procentele pentru ore suplimentare, muncă de noapte și sărbători legale.
- Creați cu **Nou(ă)** sporurile permanente ale firmei, de exemplu sporul de vechime.

Sporurile pentru ore suplimentare (75%), noapte (25%) și sărbători legale (100%) au minime legale. Odoo nu permite un procent mai mic.

- Sporul de ore suplimentare se plătește dacă orele nu se compensează cu timp liber în 90 de zile.
- Sporul de noapte se acordă pentru cel puțin 3 ore de noapte din timpul normal de lucru.
- Sporul de sărbătoare se plătește dacă nu se acordă timp liber în următoarele 30 de zile.

![Lista Sporuri salariale, cu sporul de vechime de 10% încadrat](images/calc_01_sporuri_nomenclator.png)

## 2. Completați datele de salarizare ale angajatului

- Deschideți **Stat de plată → Angajați → Angajați**, apoi fișa angajatului și pagina **Stat de plată**.
- Verificați bifa **Funcție de bază**. Dacă angajatul primește tichete, selectați **Tichete de masă**.
- În **Sporuri permanente (RO)**, apăsați **Adaugă o linie** și selectați sporul, procentul sau suma și data de început.
- În **Persoane în întreținere (RO)**, adăugați persoanele, cu perioada fiecăreia.

Deducerea personală de bază se acordă doar pe funcția de bază și scade când venitul crește. Peste 6.325 lei brut, nu se mai acordă.

Pentru un copil la școală, sub 18 ani, deducerea este 100 lei pe lună, la orice venit. Cereți dovada înscrierii și declarația părintelui. Completați și CNP-ul copilului.

![Secțiunea Salarizare România din fișa Anei Marin, cu sporul de vechime și lista persoanelor în întreținere](images/calc_02_angajat_salarizare.png)

## 3. Creați lotul de plată

- Deschideți **Stat de plată → Fluturași de salariu → Loturi de plată** și apăsați **Nou(ă)**.
- Verificați **Structură salarială** și **Perioadă**, apoi apăsați **Continuați**.

![Fereastra Lot nou de plată, cu structura România și perioada 1–31 decembrie](images/calc_04_lot_nou.png)

- Selectați angajații din listă și apăsați **Selectează**.

![Lista de angajați, cu trei angajați selectați](images/calc_05_selectare_angajati.png)

Odoo creează câte un fluturaș pentru fiecare angajat și îl calculează.

## 4. Adăugați intrările lunii

Orele de noapte, primele și alte sume speciale se introduc pe fluturaș. De exemplu, pentru 16 ore de noapte:

- Deschideți fluturașul angajatului și apăsați **Adaugă intrări**.
- La **Regula salarială**, selectați **Ore de noapte**, apoi completați **Valoare** cu 16.
- Apăsați **Salvează & Închide**, apoi salvați fluturașul.

Odoo recalculează fluturașul. Odoo calculează sporul de noapte: ore × tarif orar × procentul sporului. Tariful orar include sporurile permanente marcate în baza orelor suplimentare.

![Fereastra de intrare, cu regula Ore de noapte și valoarea 16](images/calc_07_intrare_ore_noapte.png)

Orele suplimentare vin din pontaj și apar la zilele lucrate. Nu le introduceți ca intrare.

## 5. Verificați fluturașul

- Deschideți fluturașul și pagina **Calcul Salariu**.
- Verificați sporurile, **Salariu brut**, **Tichete de masă** și **Salariu net**.
- Citiți avertizările din partea de sus a fluturașului.

Pentru Ana Marin, sporul de vechime de 800 lei ridică brutul de la 8.000 la 8.800 lei. CAS este 2.200, CASS 975, impozitul 657, iar netul 4.968 lei. Tichetele de 945 lei nu intră în net.

![Fluturașul Anei Marin, cu sporul de vechime, brutul, tichetele și netul încadrate](images/calc_08_fluturas_spor.png)

Avertizarea **CNP lipsă: salariatul nu poate fi declarat în D112.** se corectează pe fișa angajatului. După o corectură, deschideți meniul ⋮ al fluturașului și apăsați **Calculează**.

CAS este 25% din brut. CASS este 10% din brut plus tichete. Impozitul este 10% din brut plus tichete, minus CAS, CASS și deduceri.

Contribuția asiguratorie pentru muncă este 2,25% și o plătește angajatorul. Valoarea implicită a unui tichet este 45 lei, maximul legal până în martie 2027. Firma poate acorda o valoare mai mică.

## 6. Validați lotul

- Deschideți lotul de plată și apăsați **Validează**.
- În fereastra de confirmare, apăsați **Ok**.

![Lotul decembrie 2026, cu butonul Validează încadrat](images/calc_06_lot_fluturasi.png)

Fluturașii trec în starea **Validat**, iar Odoo creează nota contabilă în ciornă. Continuați cu [Contabilizarea salariilor](contabilizare-salarii.md).

## 7. Simulați un salariu

Simulatorul calculează netul fără să creeze un fluturaș.

- Deschideți **Stat de plată → Raportare → Simulator brut / net (RO)**.
- Selectați **Brut → net** sau **Net → brut** și completați suma.
- Apăsați **Simulează**. Pentru un document, apăsați **Tipărește**.

![Simulatorul cu brut 6.000 lei și net 3.523 lei](images/calc_10_simulator.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Secțiunea **Sporuri permanente (RO)** lipsește | Verificați dreptul de salarizare și țara firmei (România). |
| Tichetele nu apar pe fluturaș | Bifați **Tichete de masă** pe contract, apoi apăsați **Calculează**. |
| Firma dă tichetele pentru luna anterioară | În **Stat de plată → Configurare → Setări**, la **Tichete de masă pentru (România)**, selectați **Luna anterioară**. |
| Fluturașul este deja validat | Verificați cu contabilul corecția, mai ales dacă D112 este depusă. |
