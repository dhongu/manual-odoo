# Configurare tipuri de concediu

Tipul de concediu stabilește cum cere angajatul zilele libere și cine le aprobă.

## Înainte de a începe

- Aveți nevoie de dreptul de **Administrator** în aplicația **Concediu**.
- Verificați lista înainte să creați un tip nou. Odoo are deja tipurile uzuale.

## 1. Deschideți lista de tipuri

- Deschideți **Concediu → Configurare → Tipuri de Concediu**.
- Pentru un tip existent, deschideți-l din listă. Pentru unul nou, apăsați **Nou(ă)**.

![Lista tipurilor de concediu, cu butonul Nou(ă) și tipul Concediu Plătit](images/tip_01_lista.png)

## 2. Completați datele generale

- Completați numele, de exemplu „Concediu pentru studii”.
- La **Tip durată**, selectați **Zi**, **Jumătate de zi** sau **Ore**.
- La **Contorizează ca**, lăsați **Absență** pentru un concediu.
- Completați **Cod**, de exemplu „STD”. Este simbolul din raportul de prezență.

## 3. Stabiliți aprobarea și alocarea

La **Aprobare**, în secțiunea **Cereri Concediu**, selectați cine aprobă cererea:

| Opțiune | Cine aprobă |
|---|---|
| **Niciunul necesar** | Nimeni. Odoo aprobă cererea automat. |
| **De ofițer de concediu** | Un responsabil de concedii. |
| **De către aprobatorul angajatului** | Aprobatorul din fișa angajatului. |
| **De către aprobatorul și ofițerul responsabil cu timpul liber al angajatului** | Ambii, în două etape. |

În secțiunea **Cereri de Alocare**:

- Bifați **Necesare alocare** dacă angajatul primește un număr de zile. Un tip nou are bifa activă.
- Fără bifă, angajatul cere concediul fără limită.
- Dacă angajatul poate cere zile suplimentare, bifați **Permite cererile angajaților**.
- Apoi selectați la **Aprobare** cine aprobă cererea de alocare.

![Formularul unui tip de concediu nou, cu durata în zile, aprobarea și codul](images/tip_02_formular.png)

## 4. Completați opțiunile și salvați

| Opțiune | Efect |
|---|---|
| **Ignoră sărbătorile legale** | Sărbătorile legale intră în durata concediului. |
| **Ascunde pe tabloul de bord** | Soldul nu apare în tabloul de bord al angajatului. |
| **Solicită un document justificativ** | Angajatul vede că are de atașat un document. |
| **Permite limita negativă** | Soldul poate coborî sub zero, până la limita pe care o completați. |

:::{important}
Pentru concediul de odihnă, nu bifați **Ignoră sărbătorile legale**.
:::

Salvați cu pictograma de nor de lângă titlu.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Angajatul nu vede tipul în cerere | Dacă tipul cere alocare, verificați alocarea angajatului. |
| Cine este responsabilul de Resurse Umane al unui angajat | Fișa angajatului, pagina **Setări**, câmpul **Responsabil HR**. |
| La ce folosește câmpul **Cod** | Vedeți articolul [Export Foaie Colectivă de prezență](export-foaie-colectiva-de-prezenta.md). |

Vedeți și articolele [Cerere de concediu](cerere-de-concediu.md) și [Configurare plan de acumulare](configurare-plan-de-acumulare.md).

**Proces:** RU003
