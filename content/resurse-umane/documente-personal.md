# Documente de personal

Odoo întocmește documentele de personal din fișa angajatului: contractul, actul adițional, deciziile, cererea de demisie și adeverința de vechime. Fiecare document primește număr și PDF.

:::{important}
Modelul de contract nu cuprinde toate elementele obligatorii din Ordinul 2.171/2022. Completați-l și cereți verificarea consilierului juridic înainte de folosire.
:::

Acest articol arată contractul individual de muncă. Celelalte documente sunt în [Acte adiționale, decizii și adeverințe](documente-personal-decizii.md).

## Înainte de a începe

- Aveți nevoie de dreptul **Ofițer: Gestionează toți angajații** sau **Administrator** în aplicația **Angajați**.
- Completați denumirea și adresa firmei, plus CUI și numărul de la Registrul Comerțului.
- În fișa angajatului, completați adresa privată și datele actului de identitate, în pagina **Personal**.
- Completați CNP-ul în pagina **REGES** a fișei angajatului.
- În pagina **Stat de plată**, completați perioada contractului, **Număr contract**, funcția și salariul.

Odoo preia codul COR din versiunea de contract. Cum completați codul COR: [Contracte în REGES-Online](reges-contracte.md).

## 1. Deschideți lista de documente

- Deschideți **Angajați → Documente HR (RO)**.
- Apăsați **Nou(ă)**.

![Lista documentelor de personal, cu butonul Nou încadrat](images/doc_01_lista.png)

## 2. Completați contractul

- În câmpul **Angajat**, selectați angajatul.
- Lăsați în **Tipul documentului** valoarea **Contract individual de muncă**.
- Completați **Perioadă de probă (zile calendaristice)**, de exemplu 30, dacă există.
- Completați **Primul semnatar** cu numele persoanei care semnează pentru firmă.

![Formularul contractului, cu angajatul, tipul, perioada de probă și primul semnatar încadrate](images/doc_02_contract.png)

Odoo completează singur **Data producerii efectelor** și **Versiune contract**. Versiunea implicită este prima, cu condițiile de la angajare. Al doilea semnatar este salariatul.

Verificați și aceste câmpuri:

- **Funcție de conducere**: bifați-l dacă funcția este de conducere;
- **Preaviz (zile lucrătoare)** și **Concediu de odihnă (zile lucrătoare)**;
- **Atribuții**: textul despre atribuțiile postului.

Regulile verificate de Odoo:

- La durată nedeterminată, proba este de cel mult 90 de zile calendaristice la execuție și 120 la conducere.
- Preavizul la demisie, scris în contract, este de cel mult 20 de zile lucrătoare la execuție și 45 la conducere.

La durată determinată, proba este între 5 și 45 de zile lucrătoare (art. 85). La persoanele cu handicap, cel mult 30 de zile calendaristice. Odoo nu verifică aceste două limite.

Concediul de odihnă este de cel puțin 20 de zile lucrătoare. Odoo nu verifică această limită.

## 3. Verificați textul și emiteți documentul

- În pagina **Text**, verificați numele, funcția, salariul și datele contractului. Corectați textul direct, dacă este cazul.
- Adăugați manual clauzele pe care modelul nu le are, de exemplu programul de lucru, orele suplimentare, data plății salariului și sporurile.
- La timp parțial, treceți repartizarea programului și interdicția orelor suplimentare.
- Pentru un cetățean străin, încheiați contractul și într-o limbă pe care o înțelege.
- Apăsați **Emite**.

![Contractul în ciornă, cu butonul Emite încadrat](images/doc_03_emite.png)

Atenție: dacă modificați o dată sau o valoare care intră în text, după ce ați corectat textul, Odoo reface textul. Corectați textul la sfârșit.

## 4. Tipăriți documentul

După emitere, documentul primește un număr de forma **HR/2026/00001** și starea **Emis**. Odoo atașează PDF-ul la fișa angajatului.

- Apăsați **Tipărește** pentru a obține documentul.
- Deschideți fișierul din câmpul **PDF** pentru a vedea varianta arhivată.

![Documentul emis, cu butonul Tipărește și fișierul PDF încadrate](images/doc_04_emis.png)

Tipăriți două exemplare ale contractului și semnați-le. Dați salariatului exemplarul lui înainte de începerea activității.

![Contractul tipărit, cu antetul firmei, numărul, clauzele și locurile de semnătură](images/doc_05_pdf.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| **Angajatul nu are CNP: e necesar în document.** | Completați CNP-ul în pagina **REGES** a fișei. Documentul se poate emite și fără el, dar textul nu îl conține. |
| **Contractul trebuie încheiat în scris cel târziu în ziua anterioară începerii activității (art. 16).** | Verificați **Data documentului** și **Data producerii efectelor**. |
| Avertismentul despre CNP este afișat | Celelalte avertismente nu apar până nu completați CNP-ul. Verificați singuri datele. |
| Ștergeți un document emis | Odoo refuză: **Un document emis nu poate fi șters; anulați-l.** |
| Corectați un document emis | Numai pentru un document nesemnat: **Anulează**, apoi **Setează ca ciornă**. Un contract semnat se modifică prin act adițional. La reemitere, documentul păstrează numărul, iar PDF-ul se înlocuiește. |

După semnare, raportați contractul, cel târziu în ziua anterioară începerii activității: [Raportarea salariaților în REGES-Online](reges.md).
