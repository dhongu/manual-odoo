# Creare departamente

Departamentele grupează angajații firmei. În fiecare fișă de angajat puteți selecta departamentul din care face parte angajatul.

## Înainte de a începe

- Aveți nevoie de dreptul **Ofițer: Gestionează toți angajații** sau **Administrator** în aplicația **Angajați**.
- Dacă departamentul are un manager, creați mai întâi fișa de angajat a managerului.

## 1. Deschideți lista de departamente

- Deschideți **Angajați → Departamente**.
- Apăsați **Nou(ă)**.

![Departamentele existente, fiecare cu butonul care arată numărul de angajați](images/dep_lista.png)

## 2. Completați formularul

- Completați numele departamentului în primul câmp, de exemplu **Marketing**.
- În câmpul **Manager**, selectați angajatul care conduce departamentul.
- Dacă departamentul face parte din alt departament, selectați-l în câmpul **Departament Superior**.
- La **Culoare**, selectați o culoare.
- Salvați cu pictograma de nor de lângă titlu.

![Formularul departamentului Marketing, cu manager, departament superior și paleta de culori](images/dep_formular.png)

După salvare, Odoo afișează schema **Organizarea departamentului** dacă departamentul are un departament superior sau subordonate. Butonul **Angajați** din partea de sus deschide angajații departamentului.

![Departamentul salvat, cu schema de organizare și butoanele Angajați și Planuri](images/dep_salvat.png)

Departamentul nou apare în lista de departamente, cu managerul și culoarea lui.

![Lista de departamente, cu departamentul Marketing marcat cu culoarea aleasă](images/dep_lista_finala.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Schimbați managerul unui departament | Odoo pune noul manager la angajații departamentului care aveau ca manager pe cel vechi. |
| Departamentul nu avea manager și adăugați unul | Angajații departamentului fără manager primesc noul manager. |
| Nu mai folosiți departamentul | În listă, apăsați **⋮** pe cardul departamentului, apoi **Arhivează**. |
| Baza de date are mai multe companii | Formularul are și câmpul **Companie**. |

Pentru angajații noului departament, vedeți articolul [Creare fișă angajat](creare-fisa-angajat.md).

Documentația Odoo: [Departamente](https://www.odoo.com/documentation/19.0/ro/applications/hr/employees/departments.html).

**Proces:** RU001
