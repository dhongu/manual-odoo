# Utilizatori și drepturi de acces

Fiecare persoană care lucrează în Odoo are utilizatorul ei, cu drepturi potrivite cu munca pe care o face. Astfel, documentele păstrează numele celui care le-a creat, iar datele sensibile rămân vizibile doar celor care au nevoie de ele.

## Înainte de a începe

- Aveți rolul **Administrator** în Odoo.
- Cunoașteți adresa de e-mail a persoanei, deoarece ea devine numele de autentificare.
- Ați stabilit ce aplicații folosește persoana și dacă vede documentele tuturor sau doar pe ale ei.
- Serverul de e-mail este configurat, dacă vreți ca utilizatorul să primească invitația din Odoo.

## 1. Creați utilizatorul

- Deschideți **Setări → Utilizatori & Companii → Utilizatori**, unde se află toate persoanele cu acces la bază.
- Verificați în listă dacă persoana are deja un utilizator ②, apoi apăsați **Nou(ă)** ①.
- Completați numele și adresa de e-mail. Verificați adresa înainte de a salva, deoarece Odoo poate trimite invitația chiar atunci.

![Lista utilizatorilor cu butonul Nou(ă) și un utilizator cu rolul User](images/user_01_lista.png)

Numărul de utilizatori interni influențează abonamentul Odoo, deci verificați condițiile lui înainte de a adăuga persoane noi.

## 2. Alegeți drepturile de acces

Drepturile se aleg separat pentru fiecare aplicație. Un câmp cu valoarea **Nu** înseamnă că utilizatorul nu vede aplicația respectivă.

- Pe pagina **Drepturi de acces**, păstrați **Rol** pe **User**, rolul obișnuit al unui angajat. Rolul **Administrator** dă acces la setările întregii baze.
- În secțiunea **Vânzări**, alegeți **Utilizator: Numai documente proprii** dacă agentul trebuie să vadă doar ofertele și comenzile lui.
- În secțiunea **Lanț aprovizionare**, alegeți dreptul pentru **Achiziții** și pentru **Inventar**.
- În secțiunea **Contabilitate**, lăsați **Nu** pentru persoanele care nu lucrează cu facturi și plăți.
- Salvați fișa, pentru ca drepturile alese să se aplice utilizatorului.

Rolul **Light** dă numai drepturi de bază. Întrebați echipa de implementare dacă se potrivește cu abonamentul firmei și cu munca persoanei.

![Pagina Drepturi de acces a unui utilizator, cu drepturi la Produse și Vânzări](images/user_02_drepturi.png)

Dați fiecărei persoane numai drepturile necesare pentru munca ei. Puteți adăuga un drept oricând, dar accesul greșit la salarii sau la conturi bancare se observă târziu.

## 3. Trimiteți invitația sau stabiliți parola

Un utilizator nou apare cu starea **Invitat** până când se autentifică prima dată.

- Apăsați **Trimite o invitație pe email**, pentru ca persoana să primească un link și să își aleagă singură parola.
- Dacă nu puteți trimite e-mailuri, deschideți pagina **Securitate** și apăsați **Copiați linkul de resetare a parolei** ②. Persoana își alege singură parola din acest link.
- Ca altă cale, apăsați **Schimbă parola** ① și scrieți dumneavoastră o parolă temporară.
- Trimiteți linkul sau parola pe o cale sigură, numai persoanei respective.

![Pagina Securitate cu schimbarea parolei, linkul de resetare și autentificarea cu doi factori](images/user_03_securitate.png)

## 4. Întăriți securitatea conturilor

Autentificarea cu doi factori cere, pe lângă parolă, un cod de pe telefon. Ea protejează contul chiar dacă parola a fost aflată de altcineva.

- Pe pagina **Securitate**, apăsați **Invitați să utilizați 2FA**, pentru ca utilizatorul să primească instrucțiunile.
- Pentru toată firma, deschideți **Setări → Configurări generale**, secțiunea **Permisiuni**, și bifați **Aplică autentificarea cu doi factori**.
- În aceeași secțiune, păstrați bifată opțiunea **Resetare parolă**, astfel încât utilizatorii să își recupereze singuri parola.

![Secțiunea Permisiuni cu resetarea parolei și autentificarea cu doi factori](images/user_04_permisiuni.png)

## 5. Verificați ce vede utilizatorul

- Rugați persoana să se autentifice și să deschidă aplicațiile cu care va lucra.
- Verificați că vede documentele de care are nevoie și că nu vede meniuri în plus.
- Dacă lipsește ceva, schimbați dreptul pe fișa utilizatorului și cereți-i să reîncarce pagina, ca să vadă modificarea.

## 6. Dezactivați utilizatorul care pleacă

Utilizatorul care a lucrat în Odoo nu se șterge, deoarece documentele lui trebuie să își păstreze autorul.

- Deschideți fișa utilizatorului, apăsați ⋮ și alegeți **Arhivează**.
- Mutați activitățile și oportunitățile lui deschise la un coleg.

După arhivare, persoana nu se mai poate autentifica, iar istoricul documentelor rămâne neschimbat.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Nu puteți avea doi utilizatori cu aceeași autentificare!” | Adresa este folosită deja, eventual de un utilizator arhivat. Căutați-l cu filtrul **Utilizatori inactivi**. |
| Persoana nu a primit invitația | Verificați adresa și serverul de e-mail, apoi apăsați din nou **Trimite o invitație pe email**. |
| Un client are nevoie doar de facturile și comenzile lui | Dați-i acces la portal din fișa contactului, nu un utilizator intern. |
| Utilizatorul trebuie să lucreze în mai multe firme | Vedeți [Lucrul cu mai multe companii](mai-multe-companii.md). |

## Articole conexe

- [Configurarea inițială a companiei](configurare-initiala.md)
- [Creare fișă angajat](../resurse-umane/creare-fisa-angajat.md)

**Proces:** PB001
