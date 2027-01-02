# Creare To-Do

Aplicația **De făcut** ține sarcinile personale. Fiecare utilizator vede activitățile alocate lui și le așază în propriile etape.

Documentația standard Odoo: <https://www.odoo.com/documentation/19.0/ro/applications/productivity/to_do.html>

## Înainte de a începe

- Aplicația **De făcut** este instalată.

## 1. Creați o activitate

- Deschideți aplicația **De făcut**.
- Apăsați **Nou(ă)** sau **+** de lângă numele unei etape.

![Aplicația De făcut cu etapele Căsuță poștală, Astăzi, Săpt. curentă și următoarele](images/todo1_kanban.png)

- Completați **Titlul activității** și, dacă doriți, **Termen limita**.
- Apăsați **Adaugă**, sau **Editare** pentru formularul complet.

![Caseta de creare rapidă, cu titlul completat](images/todo2_nou.png)

În formular completați **Alocați**, **Etichete**, **Termen limita** și descrierea. Dacă alocați alt utilizator, activitatea apare și la el. În descriere, scrieți **/** pentru comenzile de formatare.

![Formularul unei activități de făcut](images/todo3_formular.png)

:::{tip}
Apăsați **Ctrl+K** (pe Mac, **⌘+K**) din orice ecran și alegeți comanda de adăugare a unui lucru de făcut.
:::

## 2. Transformați activitatea în sarcină de proiect

Aveți nevoie de aplicația **Proiect**.

- Deschideți activitatea.
- Apăsați pictograma cu roată și selectați **Convertește în sarcină**.

![Meniul activității, cu opțiunea Convertește în sarcină](images/todo4_meniu.png)

- Selectați **Proiect** și, dacă doriți, persoanele și etichetele.
- Apăsați **Convertește în sarcină**.

![Fereastra de conversie, cu proiectul selectat](images/todo5_conversie.png)

## 3. Organizați etapele

- Trageți o activitate dintr-o etapă în alta.
- Pentru o etapă nouă, folosiți coloana de adăugare din dreapta ultimei etape.
- Apăsați rotița de lângă numele etapei pentru **Pliază**, **Editare** sau **Șterge**.

![Meniul unei etape, cu Pliază, Editare, Automatizări și Șterge](images/todo6_etapa.png)

## 4. Planificați un memento

- Apăsați pictograma ceas de pe card și alegeți planificarea unei activități.
- Selectați tipul, de exemplu **Apeluri**, și completați **Data scadenței**.
- Completați **Atribuit lui** și o notă. Apăsați **Salvează**.

![Fereastra Planifică activitate, cu tipurile și data](images/todo7_activitate.png)

:::{note}
Tipul de activitate **De făcut** nu creează o sarcină în aplicația **De făcut**. El este un memento pe înregistrarea respectivă.
:::

## 5. Vedeți activitățile în Proiect

- Deschideți **Proiect → Sarcini → Sarcinile mele**.

Activitățile fără proiect au un lacăt și sunt private: le văd doar persoanele alocate.

![Sarcinile mele din Proiect: activitățile private au lacăt](images/todo8_proiect.png)

**Proces:** ES002
