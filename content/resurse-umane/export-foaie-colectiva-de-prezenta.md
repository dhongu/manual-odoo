# Export Foaie Colectivă de prezență

Exportați în Excel zilele lucrate și concediile angajaților pe care îi selectați, pentru o perioadă aleasă.

Odoo are și ecranul **Pontaj**, unde corectați zilele și tipăriți foaia de semnat. Fișierul din acest articol nu arată ora de început și de sfârșit, nici corecțiile. Pentru evidența cerută de lege, folosiți ecranul **Pontaj**. Vedeți [Foaia colectivă de prezență din Pontaj](export-foaie-colectiva-de-prezenta-din-pontaj.md).

## Înainte de a începe

- Aveți nevoie de dreptul **Ofițer: Gestionează toți angajații** în aplicația **Angajați**.
- Pe fișa fiecărui angajat, în pagina **Stat de plată**, verificați câmpul **Ore pe zi** (2, 4, 6 sau 8 ore).
- Verificați că cererile de concediu din perioadă sunt aprobate și că sărbătorile legale sunt în Odoo.

![Grupul Programare de pe fișa angajatului, cu câmpurile Ore pe zi și Valoare bon de masă](images/fcp_ore_pe_zi.png)

Pentru codul fiecărui concediu în fișier:

- Deschideți **Concediu → Configurare → Tipuri de Concediu** și deschideți tipul de concediu.
- Sub **Aprobare**, completați **Cod**, de exemplu CO.
- Salvați.

Tipurile preinstalate au codul **L**. Modificați-l la fiecare tip pe care îl folosiți.

![Câmpul Cod de sub opțiunile de aprobare, completat cu CO](images/fcp_tip_cod.png)

## 1. Selectați angajații

- Deschideți aplicația **Angajați** și treceți la vizualizarea listă.
- Bifați angajații sau bifați caseta din antetul listei, pentru toți.

## 2. Porniți exportul

- Apăsați **Acțiuni**.
- Selectați **Exportă zile lucrate**.

![Lista angajaților selectați, cu meniul Acțiuni deschis la opțiunea Exportă zile lucrate](images/fcp_actiuni.png)

## 3. Alegeți perioada

- La **Perioadă**, completați data de început și data de sfârșit.
- Apăsați **Aplică**.

Puteți alege orice interval. Titlul fișierului arată doar luna datei de început, deci pentru foaia unei luni alegeți prima și ultima zi.

![Fereastra Exportă zile lucrate, cu perioada 1–31 decembrie](images/fcp_perioada.png)

## 4. Descărcați și verificați fișierul

- Apăsați pe numele fișierului, **work_day_report.xlsx**.
- Deschideți fișierul și verificați zilele fiecărui angajat.
- Apăsați **Închide**.

![Fereastra Export finalizat, cu legătura către fișierul Excel](images/fcp_export_gata.png)

Fișierul are câte un rând pentru fiecare angajat:

| În celulă | Ce înseamnă |
|---|---|
| 8 (sau 2, 4, 6) | zi din program fără concediu sau sărbătoare, cu orele din **Ore pe zi** |
| SL | sărbătoare legală într-o zi din program |
| CO sau alt cod | concediu aprobat, cu codul tipului de concediu |
| 4/CO | concediu pe o parte din zi: orele lucrate, apoi codul |
| celulă goală | zi în afara programului, de exemplu weekend |
| - | zi în afara contractului |

La capătul rândului găsiți:

- numărul de zile pe fiecare cod;
- **Număr total de ore**;
- **Bonuri de masă**: zilele din program fără concediu pe toată ziua. Verificați dreptul la tichete pentru fiecare angajat.

![Conținutul fișierului: luna, zilele fiecărui angajat, codurile de concediu, orele și bonurile de masă](images/fcp_fisier.png)

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Un concediu apare cu **L** | Tipul de concediu are codul implicit. Modificați **Cod** și repetați exportul. |
| Un concediu apare cu **ABS** | Tipul de concediu nu are cod. Completați **Cod** și repetați exportul. |
| Un concediu nu apare | Cererea nu este aprobată. Aprobați cererea și repetați exportul. |
| Nu vedeți **Exportă zile lucrate** | Verificați dreptul din aplicația **Angajați** și faptul că sunteți în listă, cu angajați bifați. |
| „Vă rugăm să vă asigurați că a doua dată este după prima” | Corectați perioada. |

Din același meniu **Acțiuni** puteți exporta și fișierul cu bonuri de masă pentru bancă.
