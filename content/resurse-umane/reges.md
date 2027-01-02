# Raportarea salariaților în REGES-Online

Registrul general de evidență a salariaților, REGES-ONLINE, este administrat de Inspecția Muncii. Din Odoo transmiteți salariații și contractele, apoi urmăriți confirmările.

Salariatul și contractul se transmit cel târziu în ziua anterioară începerii activității. Trimiteți salariatul cu cel puțin două zile înainte: contractul așteaptă confirmarea lui.

Angajatorul desemnează prin decizie scrisă persoana care transmite datele.

Acest articol arată configurarea și înregistrarea salariatului. Contractele sunt în [Contracte în REGES-Online](reges-contracte.md).

## Înainte de a începe

- Trimiterea din Odoo cere un utilizator care este **Administrator REGES** și administrator al sistemului.
- Firma folosește planul de conturi românesc.
- În datele firmei, completați județul. Fără județ, Odoo trimite București ca loc de muncă.
- Pentru salariați deja înregistrați în portal, nu apăsați **Trimite la REGES**. Odoo nu preia datele existente din registru.

## 1. Obțineți datele de acces

Reprezentantul legal sau împuternicitul lui obține datele în portalul REGES, separat pentru fiecare CUI.

- Intrați în **Registrul pentru angajatori** și selectați firma.
- Dacă registrul este blocat, deblocați-l pentru scriere.
- Deschideți **Setări → Angajator → Utile** și, la **Acces sistem extern**, apăsați **Obține credențialele**.
- Salvați imediat utilizatorul (ID angajator) și parola.

:::{warning}
Fiecare apăsare pe **Obține credențialele** schimbă parola. Parola veche nu mai funcționează.
:::

## 2. Configurați accesul în Odoo

- Deschideți **Setări → Angajați**, secțiunea **Integrare REGES-Online**.
- Pentru probe, lăsați bifat **Mediu de test (dev)**. Pentru raportarea reală, debifați opțiunea.
- Completați **Utilizator (ID angajator)** și **Parolă**, apoi apăsați **Salvează**.
- Apăsați **Testează conexiunea**.

![Secțiunea Integrare REGES-Online, cu mediul, utilizatorul, parola și testul conexiunii încadrate](images/reg_01_setari.png)

La succes apare mesajul **Conexiune REGES reușită! Angajator:** urmat de numele firmei.

## 3. Sincronizați nomenclatorul de ocupații

- Deschideți **Angajați → REGES → Nomenclator COR**.
- Apăsați **Sincronizează COR din REGES**.

![Nomenclatorul COR, cu butonul de sincronizare încadrat](images/reg_02_cor.png)

Lista se completează cu codurile de ocupații și denumirile lor.

## 4. Completați datele salariatului

Scrieți numele angajatului în ordinea prenume, apoi nume de familie. Odoo trimite ultimul cuvânt ca nume de familie.

- Deschideți fișa angajatului și pagina **Personal**.
- Completați **Data nașterii**, **Naționalitate (Țara)** și **Tip act identitate**.
- La **Adresă privată**, completați strada și localitatea.

![Pagina Personal, cu data nașterii, naționalitatea, tipul actului și adresa încadrate](images/reg_02_personal.png)

Adresa este obligatorie la trimitere. Seria, numărul și emitentul actului nu se trimit la REGES.

## 5. Trimiteți salariatul

- Deschideți pagina **REGES** și completați **CNP**.
- Selectați **Nivel studii**.
- Verificați datele, apoi apăsați **Trimite la REGES**.

![Pagina REGES a angajatului, cu CNP, nivelul studiilor și butonul de trimitere încadrate](images/reg_03_angajat.png)

Fără nivel de studii, Odoo trimite studii medii generale. Completați-l întotdeauna: datele eronate se amendează.

Butonul trimite date reale dacă **Mediu de test (dev)** este debifat. După trimitere, starea devine **În așteptare confirmare REGES**.

## 6. Citiți confirmarea

- Deschideți **Angajați → REGES → Transmisii**.
- Apăsați **Actualizează din REGES**.

![Lista transmisiilor, cu butonul de actualizare încadrat](images/reg_07_transmisii.png)

Lista se deschide cu filtrul **În așteptare**. Scoateți filtrul pentru a vedea toate mesajele.

La confirmare, salariatul trece în **Înregistrat în REGES** și primește un ID. La respingere, starea devine **Eroare transmitere**, cu motivul. Recipisa primită la trimitere nu înseamnă înregistrare.

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Modificați numele, CNP-ul, studiile, tipul actului, data nașterii sau naționalitatea | La un salariat înregistrat, Odoo trimite singur modificarea, la salvare. Verificați lista de transmisii. |
| Modificați adresa sau seria actului | Odoo nu trimite modificarea. Actualizați datele în portal. |
| **Angajatul … nu are CNP completat.** | Completați CNP-ul. |
| **Completați adresa privată (domiciliul) angajatului …** | Completați strada și localitatea. |
| **Credentialele REGES nu sunt configurate pentru compania …** | Completați datele de acces în **Setări**. |
| Corectați un mesaj respins | La adăugarea unui salariat sau contract, corectați datele și apăsați **Retrimitere**. La o modificare, suspendare sau încetare, corectați în portal. |
| Radiați un salariat | Butonul **Radiere REGES** apare la salariatul înregistrat. Verificați rezultatul în portal. |
| Aveți nevoie de extrase sau adeverințe din registru | Le descărcați din portalul REGES. Odoo nu le descarcă. |
