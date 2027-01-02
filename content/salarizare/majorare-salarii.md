# Majorarea colectivă a salariilor

Modificați salariile mai multor angajați deodată. Odoo creează versiuni noi de contract de la data aleasă și pregătește actele adiționale.

## Înainte de a începe

- Aveți rolul de administrator în aplicația **Stat de plată**.
- Fiecare angajat are un contract în vigoare la data de efect, cu salariul completat.
- Verificați lunile deja calculate după data de efect, deoarece Odoo nu recalculează fluturașii.

## 1. Deschideți asistentul

- Deschideți **Stat de plată → Angajați → Majorare colectivă a salariilor (RO)**.

![Meniul Angajați din Stat de plată, cu opțiunea Majorare colectivă a salariilor încadrată](images/maj_01_meniu.png)

Puteți porni și din lista de angajați:

- În aplicația **Angajați**, selectați angajații din listă.
- Apăsați **Acțiuni → Majorare colectivă a salariilor**. Odoo completează asistentul cu angajații selectați.

Nu selectați **Majorare salarială**: este altă acțiune.

![Lista de angajați cu doi angajați selectați și meniul Acțiuni deschis, cu Majorare colectivă a salariilor încadrată](images/maj_08_din_lista_angajati.png)

## 2. Alegeți angajații și majorarea

- La **Selecție**, alegeți **Toți angajații**, **Departamente**, **Funcții** sau **Angajați aleși**.
- Dacă ați ales departamente, funcții sau angajați, completați lista care apare.
- Verificați **Data de efect**. Odoo propune prima zi a lunii următoare.
- La **Metodă**, alegeți o variantă din tabel și completați valoarea.
- Completați **Motiv**. Motivul apare în fișa angajatului.
- Lăsați bifat **Generează acte adiționale**, dacă aveți nevoie de acte.
- Apăsați **Previzualizare**.

| Metodă | Ce face |
|---|---|
| **Procent** | Mărește salariul cu procentul completat în **Majorare (%)**. |
| **Sumă fixă** | Adaugă suma completată în **Suma majorării**. |
| **Salariu nou** | Pune același salariu, completat în **Salariu nou**, tuturor angajaților selectați. |
| **Noul salariu minim** | Ridică la salariul minim doar contractele care sunt sub el. |

La **Noul salariu minim**, Odoo propune **Salariul minim** și **Salariu minim (construcții)** din parametrii de salarizare. Verificați ambele valori. Pentru construcții, Odoo propune 4.325 lei, dar minimul legal este 4.582 lei. Corectați valoarea înainte de previzualizare. La normă parțială, Odoo calculează minimul proporțional cu programul de lucru.

Angajatorul este obligat să asigure cel puțin salariul minim. La această metodă, Odoo nu bifează implicit actele adiționale. Dacă aveți nevoie de ele, bifați **Generează acte adiționale**.

Salariul minim pe țară se poate acorda cel mult 24 de luni de la încheierea contractului. După acest termen, stabiliți un salariu de bază mai mare. Odoo nu verifică termenul.

![Asistentul de majorare: departamentele Vânzări și Depozit, data de efect 1 martie 2027, metoda Procent cu 5 la sută, motivul și bifa pentru acte adiționale](images/maj_02_selectie_si_majorare.png)

## 3. Verificați previzualizarea

- Citiți pentru fiecare angajat salariul actual, salariul nou, diferența și **Avertizare**.
- Dacă un angajat nu primește majorarea, opriți comutatorul **Inclus** de pe linie.
- Dacă o valoare este greșită, modificați direct **Salariu nou**.
- După o schimbare a selecției sau a metodei, apăsați **Reîmprospătează previzualizarea**.

Odoo exclude implicit angajații al căror salariu nou nu este mai mare decât cel actual. Exclude și contractele care au deja versiuni după data de efect. Angajații fără contract la data de efect nu apar în listă.

![Previzualizarea cu trei angajați, coloanele Inclus, Salariu nou și Avertizare încadrate și butonul Aplică](images/maj_03_previzualizare.png)

## 4. Aplicați majorarea

:::{important}
La contractele active în REGES, **Aplică** trimite imediat modificarea, chiar dacă data de efect este în viitor. Obțineți acordul scris al angajaților înainte să apăsați **Aplică**. Legea permite transmiterea în 20 de zile lucrătoare de la modificarea salariului. Dacă un angajat nu semnează, corectați imediat contractul și datele din REGES.
:::

- Apăsați **Aplică**.
- În fereastra **Confirmare**, apăsați **Ok**.

![Fereastra de confirmare: se creează versiuni noi ale contractelor de la data de efect](images/maj_04_confirmare.png)

Pentru fiecare angajat inclus, Odoo:

- creează o versiune nouă a contractului de la data de efect, iar versiunea veche rămâne neschimbată;
- notează în fișa angajatului salariul vechi, salariul nou și motivul;
- creează actul adițional în ciornă, dacă ați lăsat bifa.

Coloana **REGES** arată rezultatul: **Trimis**, **Eroare** sau **Netransmis**. **Netransmis** apare la contractele inactive în REGES și la cele plătite la oră. Pentru cele din urmă, transmiteți modificarea separat.

![Rezultatul aplicării, cu coloana REGES și butoanele Tipărește actele adiționale și Deschide actele adiționale](images/maj_05_rezultat.png)

## 5. Emiteți și tipăriți actele adiționale

Încheiați actul adițional, semnat de ambele părți, înainte de data de efect. Excepție fac modificările prevăzute expres de lege sau de contractul colectiv de muncă aplicabil.

Verificați data documentului: trebuie să fie înainte de data de efect. Emiteți întâi fiecare act, apoi tipăriți actul numerotat.

- Apăsați **Deschide actele adiționale**. Mai târziu, găsiți actele în **Angajați → Documente HR (RO)**.
- Deschideți actul adițional.
- Apăsați **Emite**. Odoo dă număr actului și atașează PDF-ul la fișa angajatului.

![Actul adițional în ciornă, cu butonul Emite și starea încadrate](images/maj_07_act_aditional_ciorna.png)

Butonul **Tipărește actele adiționale** funcționează doar pentru un singur act. Pentru mai multe acte, tipăriți-le din listă:

- Selectați actele din listă.
- Apăsați **Tipăriți → Document HR**.

![Lista de documente HR cu trei acte adiționale emise, selectate, și opțiunea Document HR din butonul Tipăriți](images/maj_09_tipareste_din_lista.png)

Semnați actul cu angajatul și păstrați exemplarul semnat în dosarul de personal.

Dacă angajatul nu are CNP completat, Odoo afișează o avertizare. Completați CNP-ul în fișa angajatului înainte de emitere.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Data de efect este în trecut. Odoo afișează o avertizare. | Alegeți o dată viitoare. Dacă majorarea era obligatorie prin lege, calculați diferențele cu contabilul. |
| Avertizare „Fluturașii deja validați după data de efect nu se recalculează.” | Verificați acei fluturași și diferențele de salariu. |
| Avertizare „Salariul nou este sub salariul minim.” | Corectați **Salariu nou** sau excludeți angajatul. |
| Contractul începe chiar la data de efect. | Odoo modifică salariul în contract și nu creează act adițional. Dacă contractul este deja semnat, întocmiți manual actul, înainte de data de efect. |
| Contract plătit la oră. | Odoo majorează salariul orar. **Noul salariu minim** nu include aceste contracte. Comparați manual salariul orar cu minimul orar legal. |
| La **Noul salariu minim**, lista rămâne goală. | Niciun contract selectat nu este sub minim. Odoo nu afișează un mesaj. |
| „Introduceți un procent mai mare decât zero.” | Completați **Majorare (%)**. |
| „Introduceți o sumă mai mare decât zero.” | Completați **Suma majorării**. |
| „Introduceți salariul nou.” / „Introduceți salariul minim.” | Completați câmpul cerut. |
| „Niciun angajat nu este selectat pentru majorare.” | Porniți **Inclus** pe cel puțin o linie. |
| „Salariul nou trebuie să fie mai mare decât cel actual” | Corectați salariul nou sau excludeți angajatul. |
