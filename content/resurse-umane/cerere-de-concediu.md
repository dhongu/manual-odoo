# Cerere de concediu

Angajatul își cere concediul din aplicația **Concediu** și urmărește acolo aprobarea.

## Înainte de a începe

- Aveți nevoie de un utilizator legat de fișa dumneavoastră de angajat.
- Dacă tipul de concediu necesită alocare, aveți nevoie de zile alocate și disponibile.

## 1. Verificați soldul

- Deschideți aplicația **Concediu**. Odoo afișează **Tablou de bord**, cu un calendar pe un an.
- Citiți deasupra calendarului numărul de **zile disponibil** pentru fiecare tip.

![Tabloul de bord, cu butonul Nou(ă) și soldul de 20 de zile](images/cer_01_sold.png)

## 2. Completați și trimiteți cererea

- Apăsați **Nou(ă)**. Odoo deschide fereastra **Concediu Nou**.
- Selectați **Tip Concediu**.
- La **Date**, selectați data de început și data de sfârșit. Pentru o singură zi, selectați de două ori aceeași dată.
- Scrieți în descriere ce trebuie să știe aprobatorul.
- Dacă aveți un document justificativ, apăsați **Atașează fișiere**.
- Verificați numărul de zile și apăsați **Trimite cererea**.

:::{tip}
Puteți trage cu mouse-ul peste zilele din calendar. Odoo deschide cererea cu perioada selectată.
:::

![Fereastra Concediu Nou, cu perioada 18–20 ianuarie 2027 și 3 zile](images/cer_02_formular.png)

Odoo trimite cererea la aprobare și scade zilele din soldul disponibil.

## 3. Urmăriți cererea

- În calendar, cererea în așteptare apare hașurată. Legenda explică stările.
- Folosiți săgețile de deasupra calendarului pentru alt an.

![Calendarul anului 2027, cu cererea din ianuarie hașurată și soldul de 17 zile](images/cer_03_calendar.png)

- Pentru toate cererile, apăsați pictograma de listă din dreapta sus.

![Lista cererilor mele, cu cererea în starea De aprobat](images/cer_04_lista.png)

| Stare | Semnificație |
|---|---|
| **De aprobat** | Cererea așteaptă prima aprobare. |
| **A doua aprobare** | Prima aprobare este dată. Cererea așteaptă validarea. |
| **Aprobat(a)** | Concediul este aprobat. |
| **Respins** | Cererea a fost refuzată. |
| **Anulat** | Cererea a fost anulată. |

## 4. Retrageți o cerere

Pentru o cerere aprobată:

- Deschideți cererea și apăsați **Anulează**.
- Completați **Motiv** și confirmați cu **Anulați timpul liber**.

![Cererea aprobată, cu butonul Anulează](images/cer_05_aprobata.png)

![Fereastra Anulați timpul liber, cu câmpul Motiv și butonul de confirmare](images/cer_06_anulare.png)

Pentru o cerere în așteptare:

- Deschideți cererea.
- Apăsați pictograma roată dințată de lângă titlu și apoi **Șterge**.

:::{warning}
Ștergerea este definitivă.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Tipul de concediu nu apare în listă | Verificați soldul sau cereți o alocare responsabilului de concedii. |
| Nu aveți zile alocate | La tipurile care permit, apăsați **Cerere Alocare Nouă**, deasupra calendarului. |
| Mesaj că ați rezervat deja timp liber care se suprapune | Aveți deja o cerere pe aceleași zile. Modificați perioada. |
| Aveți nevoie de cerere tipărită | În meniul cererii (roată dințată), apăsați **Cerere de concediu (RO)**. |

Aprobarea este descrisă în articolul [Aprobare cerere de concediu](aprobare-cerere-de-concediu.md).

**Proces:** RU004
