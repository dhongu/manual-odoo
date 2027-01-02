# Contracte în REGES-Online

După ce salariatul este confirmat, transmiteți contractul. Mai târziu, transmiteți modificările, suspendarea și încetarea. Configurarea este în [Raportarea salariaților în REGES-Online](reges.md).

Contractul se transmite cel târziu în ziua anterioară începerii activității.

## Înainte de a începe

- Salariatul are starea **Înregistrat în REGES**. Nu trimiteți contractul înainte de confirmare.
- În fișa angajatului, completați perioada contractului, **Număr contract** și salariul.
- Sincronizați nomenclatorul COR.
- Pagina de clasificare a contractului se deschide doar în modul de dezvoltare. Cereți ajutorul administratorului.

Pentru modul de dezvoltare, deschideți **Setări → Configurări generale**. La **Instrumente de dezvoltare**, apăsați **Activează modul de dezvoltare**.

## 1. Deschideți versiunea de contract

- Deschideți fișa angajatului și apăsați **Istoric**.

![Fișa angajatului, cu butonul Istoric încadrat](images/reg_04_istoric.png)

- Pe rândul versiunii dorite, apăsați **Afișare**.

![Versiunile contractului, cu butonul Afișare încadrat](images/reg_05_versiuni.png)

## 2. Completați clasificarea și trimiteți contractul

- Deschideți pagina **REGES** și completați **Cod COR**.
- Selectați **Tip durată**, **Tip normă** și **Tip loc de muncă**.
- Completați **Ore/zi (REGES)**.
- Verificați datele, apoi apăsați **Trimite la REGES**.

![Pagina REGES a contractului, cu clasificarea și butonul de trimitere încadrate](images/reg_06_contract.png)

Starea devine **În procesare REGES**. Apăsați **Actualizează din REGES** în **Transmisii**. La confirmare, starea devine **Activ în REGES**.

## 3. Transmiteți modificările

La un contract **Activ în REGES**, Odoo trimite singur modificarea, imediat la salvare. Aceasta se întâmplă și pentru o versiune cu dată viitoare.

Câmpurile care declanșează trimiterea:

- salariul și postul, din câmpul **Loc de munca**;
- codul COR, tipul de durată și tipul de normă;
- tipul locului de muncă;
- numărul contractului.

Textul din **Funcție**, orele pe zi și data de sfârșit a contractului nu declanșează trimiterea. Transmiteți aceste modificări din portal, în termen.

După orice modificare, verificați lista **Transmisii**. Dacă o modificare este respinsă, corectați în portal.

## 4. Transmiteți suspendarea

- Deschideți versiunea activă, pagina **REGES**.
- La **Suspendare**, completați **Temei legal suspendare**, de exemplu Art54.
- Completați **Suspendare de la** și, dacă o cunoașteți, **Suspendare până la**.
- Apăsați **Suspendare REGES**.

Completați întotdeauna temeiul real: dacă îl lăsați gol, Odoo trimite Art54. La confirmare, starea devine **Suspendat în REGES**. Reluarea activității nu se transmite din Odoo, deci o faceți în portal, cel târziu în ziua anterioară reluării.

## 5. Transmiteți încetarea

- În fișa angajatului, completați data de sfârșit a contractului.
- Deschideți ultima versiune de contract, pagina **REGES**.
- La **Încetare**, selectați **Temei legal încetare** și verificați **Data încetării**.
- Apăsați **Încetare REGES**.

Câmpul **Data încetării** se calculează din datele contractului. La confirmare, starea devine **Încetat în REGES**.

## Termene de transmitere

| Ce transmiteți | Termen |
|---|---|
| Funcția, tipul și durata contractului, locul de muncă, timpul de muncă | cel târziu în ziua anterioară modificării |
| Salariul de bază, sporurile, indemnizațiile | 20 de zile lucrătoare de la modificare |
| Datele salariatului | 3 zile lucrătoare de la înregistrarea documentului |
| Suspendarea și încetarea suspendării | cel târziu în ziua anterioară |
| Suspendarea pentru concediu medical | 3 zile lucrătoare de la înregistrarea certificatului |
| Absențe nemotivate, forță majoră | 3 zile lucrătoare de la suspendare |
| Încetarea contractului | cel târziu la data încetării sau a luării la cunoștință |
| Modificare prin hotărâre judecătorească (nu la datele salariatului) | 10 zile lucrătoare de la luarea la cunoștință |

## 6. Trimiterea automată

Odoo are trei acțiuni planificate, inactive după instalare. Administratorul le activează din **Setări → Tehnic → Automatizare → Acțiuni planificate**.

- **REGES: Polling coadă rezultate** citește confirmările la 30 de minute.
- **REGES: Sincronizare nomenclator COR** actualizează ocupațiile săptămânal.
- **REGES: Trimitere contracte înainte de termen** trimite zilnic contractele netrimise cu început până mâine.

:::{warning}
A treia acțiune trimite și contractele vechi care în Odoo au starea **Netransmis**. Nu o activați dacă există contracte deja raportate în portal.
:::

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Salariatul nu este încă înregistrat | Trimiteți întâi salariatul și așteptați confirmarea. Apoi trimiteți contractul. |
| **Angajatul … este în așteptare confirmare REGES…** | Actualizați transmisiile, apoi trimiteți contractul. |
| **Completați temeiul legal de încetare înainte de a trimite la REGES.** | Selectați temeiul. |
| Contractul are starea **Eroare** | La prima trimitere, corectați datele și apăsați **Trimite la REGES**. La o modificare, suspendare sau încetare respinsă, corectați în portal. |
| Ați trimis un contract din greșeală | Odoo nu are buton de radiere a contractului. Faceți radierea în portal. |
