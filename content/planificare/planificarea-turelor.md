# Planificarea turelor

Planificați turele angajaților în calendar. Apoi publicați turele, ca angajații să primească programul.

## Înainte de a începe

- Rolurile sunt definite (vedeți [Definirea rolurilor](definirea-rolurilor.md)).
- Fiecare angajat care primește programul are completat **Email serviciu**.

## 1. Deschideți calendarul și creați o tură

- Deschideți **Planificare → Programare → Prin Resursă**.
- Apăsați **Nou(ă)**.

![Calendarul de programare pe resurse, cu butonul Nou(ă) încadrat](images/tur_01_programare.png)

## 2. Completați tura

- La **Resursă**, selectați angajatul sau materialul. Dacă lăsați câmpul gol, tura rămâne deschisă (**Tură deschisă**).
- La **Rol**, selectați rolul pe care îl îndeplinește resursa.
- La **Dată**, alegeți data, ora de început și ora de sfârșit.
- Verificați **Timp Alocat**. Odoo îl calculează din dată și din programul de lucru al angajatului.
- Apăsați **Salvează** pentru ciornă.

![Fereastra turei noi, cu resursa, rolul, data, timpul alocat și butonul Salvează încadrate](images/tur_02_tura_noua.png)

În exemplu, tura de la 9 la 17 are 7 ore alocate, deoarece programul angajatului include o pauză.

## 3. Publicați tura

:::{important}
La **Publicare & Trimitere**, Odoo trimite angajatului programul prin e-mail. E-mailul nu se poate retrage.
:::

- Pentru o singură tură, apăsați pe tură, apoi **Editați** și **Publicare & Trimitere**.

Starea turei devine **Publicat**.

- Pentru mai multe ture, apăsați **Publică** deasupra calendarului.

![Calendarul cu tura în ciornă și butonul Publică încadrate](images/tur_03_tura_in_calendar.png)

- Verificați **Perioadă** și **Angajați**, apoi apăsați **Publicare & Trimitere**.

![Fereastra de publicare, cu perioada și butonul Publicare & Trimitere încadrate](images/tur_04_publicare_mai_multe_ture.png)

## 4. Folosiți șabloane de ture (opțional)

- Deschideți **Planificare → Configurare → Șabloane Schimb / Tură**.
- Apăsați **Nou(ă)**.
- La **Ore început & sfârșit**, introduceți orele. La **Durată**, introduceți numărul de zile lucrătoare.
- Selectați opțional **Rol**, apoi salvați.

![Formularul unui șablon de tură cu orele, durata și rolul încadrate](images/tur_05_sablon_tura.png)

Puteți crea un șablon și din fereastra turei, cu butonul **Salvare șablon**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La publicare apare o fereastră care cere **Email serviciu**. | Completați adresa angajatului și apăsați **Salvează**. |
| Angajatul nu poate lua tura. | În **Configurare → Setări**, la **Indisponibilități angajat**, permiteți schimbul sau dezatribuirea turelor. |
| Aveți nevoie de o tură care se repetă. | Apăsați pictograma de repetare de lângă **Dată** și completați intervalul. |

**Proces:** Plan0002
