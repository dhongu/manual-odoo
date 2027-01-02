# Configurare tipuri de concediu

Tipul de concediu stabilește cum cere angajatul zilele libere și cine le aprobă. În Odoo 20, tipurile de concediu se numesc **Tipuri de timp**.

## Înainte de a începe

- Aveți nevoie de dreptul de **Administrator** în aplicația **Concediu**.
- Verificați lista înainte să creați un tip nou. Odoo are deja tipurile uzuale.

## 1. Deschideți lista de tipuri

- Deschideți **Concediu → Configurare → Tipuri de timp**.

Lista conține și tipuri care nu sunt concedii, de exemplu **Loc de muncă** sau orele suplimentare.

### Alegeți tipul pentru România

Unele tipuri apar de două ori: cu **Țară** România și fără țară. La cererea de concediu, o companie din România vede numai tipurile cu **Țară** România.

- Apăsați pictograma de coloane din dreapta sus a listei.
- Bifați **Țară**.
- Modificați tipul care are **România** în coloana **Țară**.

![Lista de tipuri de timp cu coloana Țară, cu același tip o dată fără țară și o dată cu România](images/tip_lista.png)

## 2. Creați un tip nou

- Apăsați **Nou(ă)**.
- Completați numele, de exemplu „Concediu pentru studii”.
- Completați **Cod**, de exemplu „STD”. Codul este obligatoriu și unic pentru o țară.
- Lăsați **Țară** pe **România**. Fără țară, tipul nu apare în cererile unei companii din România.
- La **Considerat drept**, selectați **Absență** pentru un concediu.
- La **Unitate**, selectați **Zile**. Un tip nou are implicit **Ore**.
- La **Tip durată**, selectați **Zi întreagă**, **Jumătate de zi** sau **Ore Personalizate**.
- La **Disponibilitate**, lăsați bifat **Concediu**.

![Antetul unui tip de concediu nou, cu unitatea Zile și țara România](images/tip_antet.png)

## 3. Stabiliți aprobarea și alocarea

Lucrați în pagina **Concediu** a formularului.

La **Aprobare**, în secțiunea **Cereri Concediu**, selectați cine aprobă cererea:

| Opțiune | Cine aprobă |
|---|---|
| **Fără** | Nimeni. Odoo aprobă cererea automat. |
| **De către responsabilul de Resurse Umane** | Un responsabil de concedii. |
| **De către aprobatorul concediilor** | Aprobatorul din fișa angajatului. |
| **De către responsabilul HR și aprobatorul concediilor** | Ambii, în două etape. |

În secțiunea **Alocare**:

- Bifați **Necesită alocare** dacă angajatul primește un număr de zile. Fără bifă, angajatul cere concediul fără limită.
- Dacă angajatul poate cere zile suplimentare, bifați **Permite cererile angajaților**.
- Apoi selectați la **Aprobare** cine aprobă cererea de alocare.

![Pagina Concediu a tipului de timp, cu aprobarea, alocarea și opțiunile de configurare](images/tip_concediu.png)

## 4. Completați opțiunile și salvați

| Opțiune | Efect |
|---|---|
| **Contorizează zilele ca** | **Zile lucrătoare** sau **Zile calendaristice**. |
| **Ignoră sărbătorile legale** | Sărbătorile legale intră în durata concediului. |
| **Ascunde pe tabloul de bord** | Soldul nu apare în tabloul angajatului. |
| **Se solicită document justificativ** | Angajatul vede că are de atașat un document. |
| **Permite valori negative** | Soldul poate coborî sub zero, până la limita pe care o completați. |

:::{important}
Pentru concediul de odihnă, lăsați **Zile lucrătoare** și nu bifați **Ignoră sărbătorile legale**.
:::

Opțiunea **Permite valori negative** apare doar dacă tipul necesită alocare.

Apoi salvați formularul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Angajatul nu vede tipul în cerere | Verificați **Țară**, bifa **Concediu** și, dacă tipul o cere, alocarea angajatului. |
| Vedeți în formular și un câmp **Cod** cu valoarea **L** | Este simbolul din raportul de prezență. Vedeți articolul [Export Foaie Colectivă de prezență](export-foaie-colectiva-de-prezenta.md). |
| Cine este responsabilul de Resurse Umane | Fișa angajatului, pagina **Setări**, câmpul **Responsabil HR**. |

Vedeți și articolele [Cerere de concediu](cerere-de-concediu.md) și [Configurare plan de acumulare](configurare-plan-de-acumulare.md).

**Proces:** RU003
