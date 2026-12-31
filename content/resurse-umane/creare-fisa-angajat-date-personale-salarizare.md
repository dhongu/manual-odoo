# Creare fișă angajat: date personale și salarizare

Completați datele private ale angajatului și datele din care Odoo calculează salariul.

## Înainte de a începe

- Fișa angajatului este salvată. Vedeți articolul [Creare fișă angajat](creare-fisa-angajat.md).
- Pagina **Personal** cere dreptul **Ofițer: Gestionează toți angajații** în **Angajați**.
- Pagina **Stat de plată** cere cel puțin dreptul **Funcționar: Gestionează toate contractele** în **Stat de plată**.

## 1. Completați pagina Personal

Niciun câmp din această pagină nu este necesar pentru salvarea fișei. Salarizarea folosește unele dintre ele.

- La **Contact Privat**, completați e-mailul, telefonul și conturile bancare.
- La **Informații Personale**, completați data și locul nașterii, **Sex** și limba fluturașului de salariu.
- La **Naționalitate**, completați țara.
- Scrieți codul numeric personal (CNP) în **Nr de identificare** și în **CNP**. Sunt două câmpuri diferite.
- Completați viza, permisul de muncă, contactul de urgență și adresa privată, dacă este cazul.
- Mai jos în pagină, completați familia, studiile și copiile documentelor.

![Pagina Personal, cu grupurile de date private ale angajatului](images/ang_12_personal.png)

Salarizarea citește CNP-ul din **Nr de identificare**. Declarația D112 generată din fluturași îl citește din câmpul **CNP**.

## 2. Completați contractul

- Deschideți pagina **Stat de plată**.
- Selectați **Tip Angajat**.
- La **Contract**, completați data de început. Data de sfârșit rămâne goală pentru un contract fără termen.
- Selectați **Tip Salariu**. Completați **Salariu** cu salariul de bază brut din contract, fără sporuri.
- Verificați **Categorie de plată** și **Program de lucru**.

![Prezentarea contractului, cu data de început și salariul](images/ang_13_contract.png)

![Grupul Programare din pagina Stat de plată, cu câmpul Program de lucru](images/ang_16_program.png)

Fără **Categorie de plată**, angajatul nu intră în calculul salariilor. Cu **Încarcă un șablon** preluați valorile dintr-un model de contract.

## 3. Completați datele pentru România

La **Salarizare România**, verificați următoarele câmpuri:

- **Funcție de bază**: bifați dacă firma este locul funcției de bază; deducerea personală se acordă numai acolo.
- **Persoane în întreținere**: copiii minori se consideră întreținuți, dacă nu sunt încadrați în muncă. Pentru ceilalți, verificați condițiile din Codul fiscal, inclusiv limita de venit. Odoo nu le verifică.
- **Deducere sub 26 de ani**: bifați pentru un angajat sub 26 de ani. Odoo acordă deducerea numai la funcția de bază și până la plafonul de venit.
- **Pensionar**: bifați dacă angajatul primește pensie.
- **Exceptare de la baza minimă CAS/CASS**: selectați motivul prevăzut de lege și păstrați dovada. Odoo calculează CAS și CASS la venitul real, chiar sub salariul minim.
- **Tichete de masă**: bifați dacă angajatul primește tichete.
- **Scutire de impozit pe venit**: selectați motivul numai cu documente doveditoare, pentru handicap grav sau accentuat ori pentru cercetare. Odoo nu mai calculează impozit pe tot salariul. Pentru cercetare cu alte venituri în aceeași lună, întrebați consultantul.
- **Tip salariu minim**: **S1 — salariu minim general** sau **S2 — salariu minim construcții**. Câmpul servește la comparația cu salariul minim; verificați nivelul potrivit cu consultantul.

La **Programare**, câmpul **Valoare bon de masă** ține valoarea unui tichet. Completați-l numai dacă diferă de valoarea firmei.

## 4. Adăugați persoanele în întreținere

- La **Persoane în întreținere (RO)**, apăsați **Adăugă o linie**.
- Selectați **Relația** și completați **Nume**, **Prenume** și **Din data**.
- Completați **CNP** sau **Data nașterii**.
- Bifați **Școală** pentru un copil sub 18 ani, înscris în învățământ. Bifa acordă suplimentul de 100 lei.
- Suplimentul îl primește un singur părinte, cu dovada înscrierii și declarație. Copilul minor rămâne în lista ambilor părinți.
- Salvați fișa.

![Datele de salarizare pentru România și o persoană în întreținere](images/ang_14_salarizare_ro.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Lista **Persoane în întreținere (RO)** are linii | Odoo folosește lista și ignoră numărul din câmpul **Persoane în întreținere**. |
| Data nașterii diferă de cea din CNP | Odoo afișează un avertisment și folosește câmpul **Data nașterii**. |
| Rețineri sau sporuri repetate | Folosiți pagina **Ajustări salariale**. |

**Proces:** RU002
