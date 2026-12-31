# Gestionare comenzi de lucru

O comandă de lucru este o operație dintr-o comandă de producție, executată la un centru de lucru. Porniți operația, înregistrați timpul lucrat și închideți-o.

## Înainte de a începe

- Deschideți **Producție → Configurare → Setări**. Bifați **Comenzi de lucru** și salvați.
- Lista de materiale are operații (vedeți [Gestionare operații producție](gestionare-operatii-productie.md) și [Definire centre de lucru](definire-centre-de-lucru.md)).
- Comanda de producție este confirmată (vedeți [Comenzi de producție](comenzi-de-productie.md)).
- Utilizatorul care lucrează are o fișă de angajat legată de contul lui.

![Setările producției, cu bifa Comenzi de lucru încadrată](images/clu_01_setari.png)

## 1. Deschideți comenzile de lucru

- Deschideți **Producție → Operații → Comenzi de lucru**.

Fiecare rând arată operația, centrul de lucru, durata estimată, durata reală și starea.

- Butonul verde de pornire începe operația.
- Butonul de pauză o oprește temporar.
- Butonul cu bifă o închide.

![Lista comenzilor de lucru, cu butonul de pornire și starea Blocat(ă) încadrate](images/clu_02_lista.png)

O operație are starea **Blocat(ă)** până se închide operația de dinaintea ei.

## 2. Deschideți o comandă de lucru

- Apăsați pe rândul operației.
- Apăsați **Deschideți atelierul**.

![Formularul comenzii de lucru, cu butoanele Deschideți atelierul și Înregistrează cantitatea încadrate](images/clu_03_formular.png)

## 3. Lucrați în atelier

- La prima utilizare, apăsați **Activați centrele de lucru**, selectați centrul și apăsați **Confirmă**.
- Verificați ca operatorul să fie selectat în lista din stânga. Alți operatori se adaugă din **Editează operatorii**.
- Pe cardul operației, apăsați **Start**. Cronometrul pornește.
- Pentru pauză, apăsați pe partea de sus a cardului. Apăsați din nou pentru a relua.
- La final, apăsați **Marchează ca Efectuat**.

![Cardul operației pornite în atelier, cu partea de sus a cardului și butonul Marchează ca Efectuat încadrate](images/clu_04_atelier.png)

Butonul cu trei puncte de pe card deschide **Opțiuni**:

| Opțiune | Ce face |
|---|---|
| **Înregistrează producția / seria** | Înregistrează cantitatea produsă, lotul sau seria. |
| **Rebut** | Trece în rebut componentele defecte. |
| **Modifică fluxul tehnologic** | Modifică operațiile comenzii. |
| **Adăugare Integrant** | Adaugă o componentă la comandă. |
| **Deschide comanda de producție** | Deschide comanda de producție. |
| **Actualizați instrucțiunile** | Propune o modificare a instrucțiunilor. |
| **Solicită întreținere** | Deschide o cerere de întreținere pentru centrul de lucru. |
| **Bloc** | Oprește lucrul la centrul de lucru până la deblocare. |

![Fereastra Opțiuni a operației din atelier](images/clu_05_optiuni.png)

## 4. Înregistrați cantitatea procesată

Acest pas apare numai dacă funcția de cantitate procesată este instalată. Folosiți-l când lucrați comanda în tranșe.

- Pe comanda de lucru, apăsați **Înregistrează cantitatea**. În atelier, alegeți opțiunea **Înregistrează cantitatea procesată**.
- Introduceți **Cantitate** și, opțional, o **Notă**.
- Apăsați **Confirmă**.

![Fereastra Înregistrează cantitatea procesată, cu câmpul Cantitate și butonul Confirmă încadrate](images/clu_06_cantitate.png)

Cantitatea este doar o evidență: nu mișcă stocul și nu face note contabile. Nu puteți înregistra mai mult decât cantitatea comenzii sau decât a procesat operația de dinainte. O cantitate negativă corectează o greșeală.

## 5. Verificați rezultatul

- Deschideți comanda de producție, pagina **Comenzi de lucru**.

Pentru fiecare operație apar **Durata reală** și **Stare**.

![Pagina Comenzi de lucru din comanda de producție, cu durata reală și starea încadrate](images/clu_07_rezultat.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul că trebuie să asociați utilizatorul unui angajat. | Legați contul utilizatorului de o fișă de angajat. |
| Cardul operației este inactiv în atelier. | Apăsați numele operatorului din stânga. |
| Aveți module de calitate. | Opțiunile lor apar în meniul operației. Nu sunt descrise aici. |

**Proces:** PD005
