# Avansul chenzinal

Plătiți o parte din salariu în cursul lunii. La salariul lunii, Odoo scade avansul din suma de plată.

## Înainte de a începe

- Aveți rolul de administrator în aplicația **Stat de plată**.
- Fiecare angajat are un contract în vigoare în luna avansului.
- Data plății se stabilește în contractul individual, în contractul colectiv sau în regulamentul intern.
- Codul muncii nu fixează mărimea avansului. Stabiliți-o în aceleași documente.
- Aveți un jurnal de bancă sau de numerar cu cont implicit.
- În **Setări → Stat de plată**, opțiunea **Anonimizează notele contabile** este dezactivată, altfel Odoo nu reconciliază avansul automat.

## 1. Configurați procentul și jurnalul

- Deschideți **Setări → Stat de plată → Avans de salarii**.
- Completați procentul implicit din salariul de bază și apăsați **Salvează**.

![Setarea Avans de salarii, cu procentul de 40 la sută încadrat](images/av_01_setari_procent.png)

Pentru un jurnal de bancă, completați și contul de plăți în curs:

- Deschideți **Contabilitate → Configurare → Jurnale** și jurnalul de bancă.
- Deschideți pagina **Plăți Efectuate**.
- Pe metoda **Plată manuală**, completați **Conturi de plăți restante**, de exemplu cu contul 512103.
- Salvați jurnalul.

![Jurnalul de bancă, pagina Plăți Efectuate, cu contul 512103 pe metoda de plată manuală](images/av_05_jurnal_cont_plati.png)

Păstrați **Plată manuală** prima în listă. Metoda ISO20022 cere un cont bancar validat pentru angajat.

## 2. Pregătiți avansul

- Deschideți **Stat de plată → Fluturași de salariu → Avansuri de salarii**.
- Apăsați **Nou(ă)**.

![Meniul Fluturași de salariu, cu opțiunea Avansuri de salarii încadrată](images/av_02_meniu.png)

- Completați **An**, **Luna**, **Data plății** și **Jurnal de plată**.
- La **Tipul sumei**, lăsați **Procent din salariul de bază** sau alegeți **Sumă fixă**.
- Apăsați **Generează salariații**.
- Ștergeți liniile angajaților care nu primesc avans și modificați, unde este nevoie, suma din coloana **Avans**.
- Salvați avansul.

Odoo adaugă angajații cu contract în luna aleasă, câte o linie fiecare. Dacă o sumă depășește **Net estimat**, Odoo marchează linia cu roșu și afișează o avertizare.

**Net estimat** este o aproximare: fără fluturaș calculat, Odoo nu ține cont de deducerile personale sau de sporuri.

Butonul **Recalculează sumele** reface toate sumele și șterge modificările manuale.

![Avansul din februarie 2027: luna, data, jurnalul, procentul, butonul Generează salariații și o sumă peste netul estimat](images/av_03_lot_ciorna.png)

Ștergeți și liniile angajaților cu contract suspendat toată luna. Dacă angajatul are popriri, limitați avansul la suma care rămâne după reținere. Odoo scade întâi popririle, apoi avansul.

Nu folosiți avansul pentru prime sau stimulente. La acestea, impozitul se reține la fiecare plată.

## 3. Confirmați plata

- Apăsați **Confirmă plata**.

![Butonul Confirmă plata încadrat](images/av_06_confirma.png)

La un jurnal de bancă, Odoo creează câte o plată pentru fiecare angajat. La un jurnal de numerar, Odoo creează direct o notă contabilă. Starea devine **Plătit**.

:::{important}
**Confirmă plata** înregistrează plata în Odoo, dar nu trimite banii la bancă. Modulul nu generează fișier bancar pentru avans.
:::

Dacă lipsește contul de plăți în curs, Odoo afișează mesajul de mai jos și avansul rămâne în ciornă. Completați contul la pasul 1.

![Eroarea: setați contul de plăți în curs pe metoda de plată de ieșire a jurnalului Bancă](images/av_04_eroare_cont_plati.png)

- Verificați starea **Plătit**.
- Apăsați **Plăți / Notă** pentru a vedea plățile.

![Avansul plătit, cu starea, butonul Plăți / Notă, Tipărește statul și Exportă XLSX încadrate](images/av_07_lot_platit.png)

La plata prin bancă, Odoo debitează contul 425 și creditează contul de plăți în curs. La numerar, creditează contul de casă. Fiecare linie are angajatul ca partener.

![Nota plății unui avans: contul 512103 la credit și contul 425 la debit, pe angajat](images/av_08_nota_plata.png)

La importul extrasului, reconciliați linia de extras cu plata. Nu o înregistrați separat, pentru că banca s-ar credita de două ori.

## 4. Tipăriți statul de avansuri

- Apăsați **Tipărește statul** pentru un PDF cu loc de semnătură.
- Apăsați **Exportă XLSX** pentru foaia de calcul.

La plata în numerar, cereți semnătura fiecărui angajat pe stat și păstrați documentul.

![Statul de avansuri cu salariu de bază, avans, total și coloana de semnătură](images/av_09_stat_avansuri.png)

## 5. Calculați salariul lunii

Calculați fluturașii ca de obicei. Pe fluturaș apare linia **Lichidare avans**, cu minus, după salariul net.

- Verificați avertizările de pe fluturaș.
- Verificați linia **Lichidare avans**.
- Apăsați **Validează**.

Avansul nu schimbă brutul, contribuțiile, impozitul sau netul. Schimbă doar suma rămasă de plată.

![Fluturașul cu avertizarea de avans peste net, linia Lichidare avans și butonul Validează](images/av_10_fluturas_lichidare.png)

Fluturașul tipărit arată **Rest de plată**, iar suma de plătit în cont este restul, nu netul.

![Fluturașul tipărit: Salariu net, Lichidare avans, Rest de plată și suma de plătit](images/av_11_fluturas_rest_de_plata.png)

- Postați nota contabilă a fluturașului.

La validarea fluturașului, Odoo pregătește nota de lichidare: debit 421, credit 425. După postarea notei, Odoo reconciliază automat contul 425.

![Nota fluturașului, cu liniile de lichidare pe conturile 425 și 421 încadrate](images/av_12_nota_lichidare.png)

## 6. Verificați ce a rămas

- Redeschideți avansul din **Avansuri de salarii**.
- Verificați coloanele **Sumă lichidată**, **Rest pe 425** și **Starea lichidării**.

![Avansul după salariu: un angajat Lichidat și unul Parțial lichidat, cu rest pe 425](images/av_13_lot_lichidat.png)

Dacă avansul depășește netul, Odoo scade doar netul, iar restul de plată este zero. Diferența rămâne pe contul 425. Odoo nu o reține automat în luna următoare. Reținerile dintr-o lună, inclusiv popririle, nu pot depăși împreună jumătate din salariul net. Stabiliți recuperarea cu contabilul și juristul.

## Anulați un avans

Anulați avansul doar dacă banii nu au ajuns la angajat.

- Deschideți avansul și apăsați **Anulează**. Confirmați.

Odoo anulează plățile sau nota de numerar. Coloana **Rest pe 425** a unui avans anulat arată în continuare suma. Verificați soldul real în fișa contului 425.

Dacă un fluturaș validat a lichidat avansul, urmați pașii în ordine:

- Pe fluturaș, apăsați **Anulează**.
- Apoi apăsați **Setează ca ciornă**, pe formularul fluturașului.
- Recalculați sau ștergeți fluturașul în ciornă, apoi anulați avansul.

Nu folosiți **Setează ca ciornă** din lista de fluturași: Odoo blochează acțiunea la fluturașii cu avans.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „Adăugați cel puțin un salariat în avans.” | Apăsați **Generează salariații** sau adăugați o linie. |
| „Fiecare linie trebuie să aibă o sumă mai mare decât 0” | Completați suma sau ștergeți linia. |
| „Un avans plătit nu se poate șterge: anulați-l mai întâi.” | Anulați avansul, apoi ștergeți-l. |
| „Avansul … este deja lichidat pe un fluturaș validat” | Anulați fluturașul, apoi avansul. |
| „Fluturașii în ciornă deduc deja avansul” | Recalculați sau ștergeți fluturașii în ciornă, apoi anulați avansul. |
| „… este deja reconciliată cu un extras de cont” | Desfaceți reconcilierea bancară, apoi anulați. |
| „… nu are contact de muncă” | Completați contactul de muncă al angajatului. |
| Fluturașul a fost validat înaintea avansului. | Anulați fluturașul, puneți-l în ciornă și recalculați-l. |
| Al doilea fluturaș al aceleiași luni. | Odoo nu scade din nou avansul deja lichidat. |
