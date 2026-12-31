# Crearea unui proiect

Un proiect grupează sarcinile unei lucrări. Sarcinile trec prin etape pe o tablă Kanban, astfel încât vedeți în ce fază este fiecare.

## Înainte de a începe

- Aplicația **Proiect** este instalată.
- Aveți dreptul de a crea proiecte.

În exemplu creați proiectul „Amenajare sediu Demo” pentru clientul „Client Demo SRL”.

## 1. Deschideți lista proiectelor

- Deschideți **Proiect → Proiecte**.
- Apăsați **Nou(ă)**.

![Lista proiectelor, cu butonul Nou(ă) încadrat](images/prj_01_lista_proiecte.png)

## 2. Creați proiectul

- Completați **Nume**.
- Dacă proiectul este pentru un client, completați **Client**.
- Apăsați **Creați proiect**.

![Fereastra Creează proiect, cu numele completat și butonul Creați proiect](images/prj_02_dialog_proiect.png)

În aceeași fereastră puteți completa **Dată planificată** și **Emailul proiectului**.

Odoo deschide tabla proiectului, care nu are încă etape. Creați etapele după articolul [Crearea și editarea etapelor sarcinii](crearea-si-editarea-etapelor-sarcinii.md).

![Tabla goală a proiectului nou, cu câmpul pentru prima etapă](images/prj_03_proiect_nou.png)

## 3. Deschideți setările proiectului

- Reveniți la **Proiect → Proiecte**.
- Pe cardul proiectului, apăsați meniul **⋮**. Butonul apare când treceți cu mouse-ul peste card.

Meniul are trei zone:

- **Vizualizează**: **Sarcini** și **Fișe de pontaj**;
- **Raportare**: **Actualizări**, **Analiza Sarcinilor**, **Grafic de ardere** și **Timp pe etape**;
- culorile cardului, **Partajează proiectul** și **Setări**.

Zonele și opțiunile depind de aplicațiile instalate. O culoare aleasă apare ca o linie pe marginea cardului.

![Meniul cardului de proiect, cu Sarcini și Setări încadrate](images/prj_04_meniu_card.png)

- Apăsați **Setări**.

## 4. Completați fișa proiectului

- Verificați **Client**.
- Selectați **Etichete** pentru filtrare.
- Selectați **Managerul de proiect**.
- Completați **Dată planificată**.
- Deschideți pagina **Setări**.

Pe pagina **Descriere** scrieți descrierea proiectului. Numele proiectului îl modificați direct în titlu.

![Fișa proiectului, cu clientul, etichetele, managerul, datele planificate și pagina Setări](images/prj_05_fisa_proiect.png)

## 5. Stabiliți cine vede proiectul și ce funcții are

- La **Numele sarcinilor**, modificați denumirea dacă folosiți alt termen decât „Sarcini”.
- La **Vizibilitate**, selectați cine are acces la proiect.
- La **Management sarcină**, bifați funcțiile de care aveți nevoie: **Sarcini recurente**, **Dependențe sarcini** sau **Etape importante**.
- Salvați.

![Pagina Setări a proiectului, cu vizibilitatea și funcțiile de management al sarcinilor](images/prj_06_setari_proiect.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Proiectul primește sarcini prin e-mail | Completați **Emailul proiectului**. Este necesar un server de e-mail configurat. |
| Lucrați pe teren | În această versiune, intervențiile pe teren se planifică în aplicația **Planificare**, dacă funcția de intervenții pe teren este instalată. Proiectul nu mai are o bifă pentru muncă de teren. |

Documentația Odoo: [Proiect](https://www.odoo.com/documentation/20.0/ro/applications/services/project.html).

**Proces:** PT001
