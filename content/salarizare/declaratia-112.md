# Declarația 112: generare și verificare

Declarația 112 raportează contribuțiile, impozitul pe salarii și fiecare persoană asigurată. Odoo o completează din fluturașii lunii. Dumneavoastră o verificați, generați fișierul și o depuneți la ANAF.

După verificare, continuați cu [Depunerea și plata declarației 112](declaratia-112-depunere.md).

## Înainte de a începe

- Fluturașii lunii sunt în starea **Validat** sau **Plătit**. Vedeți [Calculul salariilor](calcul-salarii.md).
- Aveți dreptul de **Administrator** la **Contabilitate**.
- Firma are CUI, adresă completă și județ.
- Fiecare angajat are CNP pe fișa lui.

CNP-ul se completează pe fișă, la pagina **REGES**, câmpul **CNP**, sau la pagina **Personal**, câmpul **Nr de identificare**. Pe pagina **Personal** este și câmpul **Casa de asigurări de sănătate**. Completați casa la care este înscris angajatul. Dacă lăsați câmpul gol, Odoo declară casa din județul firmei.

Dacă un angajat are concediu medical, completați **Cod diagnostic (D_23)** pe certificat înainte de calculul fluturașului.

## 1. Completați datele pentru ANAF

Faceți acest pas o singură dată.

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Declarații ANAF România**.
- Completați **Cod CAEN**, cu 4 cifre.
- La **Întocmit de**, selectați persoana care întocmește declarația, apoi salvați.
- Pe contactul acelei persoane, completați funcția, adresa de e-mail și telefonul.

![Setările Declarații ANAF România, cu câmpurile Cod CAEN și Întocmit de încadrate](images/d112_06_setari.png)

## 2. Creați declarația lunii

- Deschideți **Contabilitate → Raportare → Declarații ANAF → Declarația D112**.
- Apăsați **Nou** și verificați **Luna** și **Anul**. Odoo propune luna curentă.
- La **Tip**, lăsați **Declarație inițială**.
- Apăsați **Calculează**.

![Declarația nouă, cu Luna, Tip și butonul Calculează încadrate](images/d112_01_declaratie_noua.png)

Odoo preia fluturașii lunii și trece declarația în starea **Calculat**. **Termen depunere** și **Termen plată** apar sub **Regim depunere**.

În regim lunar, termenul este 25 a lunii următoare. Termenul de 25 decembrie devine 21 decembrie sau ultima zi lucrătoare dinainte.

În regim trimestrial, depuneți câte o declarație pentru fiecare lună, până la 25 a lunii de după trimestru.

Dacă un angajat are concediu medical, depuneți declarația acelei luni până la 25 a lunii următoare. Același termen se aplică atunci când un angajat pierde calitatea de asigurat. Dacă încetarea este în luna a doua, depuneți atunci și declarația primei luni.

## 3. Verificați totalurile și angajații

- La **Totaluri**, comparați numărul de angajați și sumele cu statul de plată.
- Pe pagina **Angajați**, comparați pe fiecare linie zilele, venitul brut, contribuțiile și impozitul cu fluturașul.

**Total Venit Brut** nu cuprinde indemnizația din FNUASS.

![Declarația calculată, cu totalurile și lista angajaților încadrate](images/d112_02_calculata.png)

În exemplu, declarația din decembrie 2026 are 3 angajați.

:::{warning}
Un nou calcul nu actualizează liniile existente. Dacă modificați un fluturaș, apăsați **Resetează** și ștergeți linia angajatului. Apoi apăsați **Calculează**.
:::

## 4. Căutați erorile fiscale

- Apăsați **Verifică**.
- Citiți numărul constatărilor în istoricul din dreapta.

![Butonul Verifică și mesajul cu 0 constatări, încadrate](images/d112_03_verificare.png)

Dacă există constatări, ele apar pe pagina **Verificare**. Corectați linia și apăsați din nou **Verifică**. Verificarea nu blochează exportul.

## 5. Comparați declarația cu contabilitatea

Înainte de acest pas, postați notele contabile ale salariilor. Vedeți [Contabilizarea salariilor](contabilizare-salarii.md).

- Apăsați **Reconciliază contabil**.
- Deschideți pagina **Reconciliere contabilă**.
- Verificați coloana cu diferența pentru fiecare obligație.

![Pagina Reconciliere contabilă, cu butonul, pagina și lista obligațiilor încadrate](images/d112_04_reconciliere.png)

Liniile în limita toleranței sunt verzi, iar celelalte sunt roșii. Toleranța implicită este 1 leu și se modifică în setările ANAF. Diferența de câțiva bani la contribuția pentru muncă vine din rotunjirea la leu. Acolo puteți bloca exportul când există diferențe.

## 6. Validați declarația

- Apăsați **Validează**.

Odoo verifică datele angajaților și trece declarația în starea **Validat**. Dacă lipsește ceva, afișează lista problemelor.

![Fereastra cu mesajul că trei angajați nu au CNP](images/d112_05_eroare_cnp.png)

Completați CNP-ul pe linia din pagina **Angajați** și pe fișa angajatului. Apoi validați din nou.

## Cazuri speciale

| Mesaj sau situație | Ce faceți |
|---|---|
| Angajatul '…' nu are CNP completat. | Completați CNP-ul pe linie și pe fișa angajatului. |
| Există deja o declarație D112 pentru această companie, perioadă și tip. | Deschideți declarația existentă din listă. |
| Un angajat lipsește din listă | Verificați starea și luna fluturașului. Apoi resetați și calculați din nou. |
| Ștergeți un fluturaș după calcul | Ștergeți și linia lui din declarație. |
