# Planificarea turelor

Planificați turele angajaților în calendar. Apoi publicați turele, ca angajații să primească programul.

## Înainte de a începe

- Rolurile sunt definite (vedeți [Definirea rolurilor](definirea-rolurilor.md)).
- Fiecare angajat care primește programul are completat **Email serviciu**.

## 1. Deschideți calendarul și creați o tură

- Deschideți **Planificare → Programare → Prin Resursă**.
- Apăsați **Nou(ă)**. Puteți și să apăsați direct pe o zi din rândul unui angajat.

![Calendarul de programare pe resurse, cu butonul Nou(ă)](images/tur_01_programare.png)

## 2. Completați tura

- La **Resurse**, selectați angajatul sau materialul. Dacă lăsați câmpul gol, tura rămâne deschisă (**Tură deschisă**).
- La **Rol**, selectați rolul pe care îl îndeplinește resursa.
- La **Dată**, alegeți data, ora de început și ora de sfârșit. Puteți apăsa și un șablon de sus, de exemplu **9 - 17**.
- Verificați **Timp Alocat**. Odoo îl calculează din dată și din programul de lucru al angajatului.
- Apăsați **Salvează** pentru ciornă.

![Fereastra turei noi, cu resursa, rolul, data, timpul alocat și butonul Publică](images/tur_02_tura_noua.png)

Dacă este instalată funcția de muncă de teren, formularul are și câmpurile **Client** și **Fișă de lucru**. Pentru o tură obișnuită, lăsați **Client** gol.

## 3. Publicați tura

:::{warning}
La publicare, Odoo trimite angajatului programul prin e-mail. E-mailul nu se poate retrage.
:::

- Pentru o singură tură, deschideți tura și apăsați **Publică**.

Starea turei devine **Programat**. În calendar, turele în ciornă apar hașurate.

- Pentru mai multe ture, apăsați **Publică** deasupra calendarului.

![Calendarul cu tura în ciornă și butonul Publică](images/tur_03_tura_in_calendar.png)

- Verificați **Perioadă** și **Angajați**, apoi apăsați **Publicare & Trimitere**.

![Fereastra Publicați și trimiteți programul](images/tur_04_publicare_mai_multe_ture.png)

## 4. Folosiți șabloane de ture (opțional)

- Deschideți **Planificare → Configurare → Șabloane Schimb / Tură**.
- Apăsați **Nou(ă)**.
- La **Ore început & sfârșit**, introduceți orele. La **Durată**, introduceți numărul de zile lucrătoare.
- Selectați opțional **Rol**, apoi salvați.

![Formularul unui șablon de tură cu orele, durata și rolul](images/tur_05_sablon_tura.png)

Șabloanele potrivite apar ca butoane în partea de sus a ferestrei turei.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La **Publică** apare o fereastră care cere **Email serviciu**. | Completați adresa angajatului și apăsați **Salvează**. |
| Angajatul nu poate lua tura. | Angajatul apasă **Cereți un înlocuitor** pe tura publicată. Verificați opțiunea din **Configurare → Setări**, la **Modificări de ture**. |
| Aveți nevoie de o tură care se repetă. | Apăsați pictograma de repetare de lângă **Dată** și completați intervalul. |

**Proces:** Plan0002
