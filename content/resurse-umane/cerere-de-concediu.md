# Cerere de concediu

Angajatul își cere concediul din aplicația **Concediu** și urmărește acolo aprobarea.

## Înainte de a începe

- Aveți nevoie de un utilizator legat de fișa dumneavoastră de angajat și de dreptul de angajat în aplicația **Concediu**.
- Dacă tipul de concediu necesită alocare, aveți nevoie de zile alocate și disponibile.

## 1. Verificați soldul

- Deschideți aplicația **Concediu**. Odoo afișează calendarul **Concediul Meu**.
- Citiți deasupra calendarului numărul de zile **Disponibil** pentru fiecare tip.

![Calendarul Concediul Meu cu soldul de 20 de zile și butonul Cerere nouă](images/cer_sold.png)

## 2. Deschideți cererea

- Apăsați **Nou(ă) → Concediu Nou** sau butonul **Cerere nouă**.

:::{tip}
Puteți trage cu mouse-ul peste zilele din calendar. Odoo deschide cererea cu perioada selectată.
:::

## 3. Completați și trimiteți cererea

- Selectați tipul de concediu. Lista arată câte zile v-au rămas.
- Selectați data de început și data de sfârșit. Pentru o singură zi, selectați de două ori aceeași dată.
- Pentru jumătate de zi, selectați **Dimineața** sau **După amiază**.
- Scrieți în descriere ce trebuie să știe aprobatorul.
- Dacă aveți un document justificativ, apăsați **Atașează fișiere**.
- Verificați numărul de zile și apăsați **Trimite cererea**.

Butoanele de jumătate de zi apar doar la tipurile care permit jumătate de zi.

![Fereastra Concediu Nou cu perioada 18–20 ianuarie 2027 și 3 zile](images/cer_formular.png)

Odoo trimite cererea la aprobare și scade zilele din soldul disponibil.

## 4. Urmăriți cererea

- În calendar, cererea în așteptare apare hașurată. Legenda explică stările.
- Folosiți săgețile de deasupra calendarului pentru alt an.

![Calendarul anului 2027 cu cererea din ianuarie hașurată și soldul de 17 zile](images/cer_calendar.png)

- Pentru toate cererile, apăsați pictograma de listă din dreapta sus.

![Lista Concediul Meu cu cererea în starea De aprobat](images/cer_lista.png)

| Stare | Semnificație |
|---|---|
| **De aprobat** | Cererea așteaptă prima aprobare. |
| **A doua aprobare** | Prima aprobare este dată. Cererea așteaptă validarea. |
| **Aprobat(a)** | Concediul este aprobat. |
| **Respins** | Cererea a fost refuzată. |
| **Anulat** | Cererea a fost anulată. |

## 5. Retrageți o cerere

Pentru o cerere aprobată, în a doua aprobare sau refuzată, care nu a început:

- Deschideți cererea și apăsați **Anulează**.
- Completați **Motiv** și confirmați cu **Anulați timpul liber**.

![Cererea aprobată, cu butonul Anulează](images/cer_aprobata.png)

![Fereastra Anulați timpul liber, cu câmpul Motiv și butonul de confirmare](images/cer_anulare.png)

Pentru o cerere în așteptare:

- Deschideți cererea.
- Apăsați pictograma ⋮ și apoi **Șterge**.

:::{warning}
Ștergerea este definitivă. Nu puteți șterge o cerere din trecut.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Tipul de concediu nu apare în listă | Verificați soldul sau cereți o alocare responsabilului de concedii. |
| Nu aveți zile alocate | La tipurile care permit, apăsați **Nou(ă) → Cerere Alocare Nouă**. |
| Mesajul începe cu **Deja ați rezervat timp liber care se suprapune** | Aveți deja o cerere pe aceleași zile. Modificați perioada. |
| Aveți nevoie de cerere tipărită | Dacă există în meniul ⋮ al cererii, apăsați **Cerere de concediu (RO)**. |

Aprobarea este descrisă în articolul [Aprobare cerere de concediu](aprobare-cerere-de-concediu.md).

**Proces:** RU004
