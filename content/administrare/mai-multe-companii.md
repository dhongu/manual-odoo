# Lucrul cu mai multe companii

O singură bază Odoo poate ține mai multe firme, fiecare cu contabilitatea, jurnalele și depozitele ei. Utilizatorii trec dintr-o firmă în alta fără să se autentifice din nou, iar clienții și produsele pot fi comune.

## Înainte de a începe

- Aveți rolul **Administrator** și acces la toate companiile pe care le configurați.
- Fiecare firmă are propriul cod fiscal. Un punct de lucru fără contabilitate separată se ține ca depozit, nu ca o companie nouă.
- Ați hotărât cu contabilul ce jurnale și ce serii de facturi folosește fiecare firmă.

## 1. Creați compania nouă

- Deschideți **Setări → Utilizatori & Companii → Companii**.
- Apăsați **Nou(ă)** ① și completați datele firmei, ca în [Configurarea inițială a companiei](configurare-initiala.md).
- Salvați și verificați că noua firmă apare în listă ②.

![Lista companiilor cu butonul Nou(ă) și firma adăugată](images/mc_01_companii.png)

## 2. Dați acces utilizatorilor

Un utilizator vede numai documentele firmelor la care are acces, de aceea adăugați firma nouă mai întâi pe fișa dumneavoastră.

- Deschideți **Setări → Utilizatori & Companii → Utilizatori** și alegeți utilizatorul.
- La **Companii** ①, adăugați toate firmele în care lucrează persoana.
- La **Companie implicită** ②, alegeți firma cu care începe lucrul după autentificare.

![Fișa utilizatorului cu firmele permise și compania implicită](images/mc_02_utilizator.png)

## 3. Alegeți firma în care lucrați

- Apăsați pe numele firmei ① din bara de sus, pentru a deschide lista firmelor.
- Apăsați pe numele altei firme ca să lucrați doar în ea.
- Bifați căsuța din stânga unei firme dacă vreți să vedeți împreună documentele mai multor firme.

![Selectorul de companii din bara de sus, cu cele două firme](images/mc_03_selector.png)

:::{important}
Documentele noi se creează în firma al cărei nume apare în bara de sus. Verificați numele înainte de a emite o factură.
:::

## 4. Pregătiți contabilitatea firmei noi

Planul de conturi, jurnalele și taxele sunt separate pe fiecare firmă, deci se configurează și pentru firma nouă.

- Treceți în firma nouă și deschideți **Contabilitate → Configurare → Setări**.
- La **Localizare Fiscală**, verificați că apare **România**. Odoo o alege singur când țara din adresa firmei este România.
- Verificați moneda și taxele implicite, ca la prima firmă.
- Deschideți **Contabilitate → Configurare → Contabilitate → Jurnale** și stabiliți seriile de facturi ale firmei.

Firmele pot folosi același prefix de jurnal, deoarece fiecare își numerotează separat documentele. Un prefix diferit ajută însă la recunoașterea facturilor.

## 5. Creați depozitul firmei noi

Odoo nu creează singur un depozit pentru o firmă adăugată ulterior. Fără depozit, firma nu poate face recepții și livrări.

- Rămâneți în firma nouă și deschideți **Inventar → Configurare → Gestiunea depozitului → Depozite**.
- Apăsați **Nou(ă)**, completați denumirea și un cod scurt, apoi salvați.

Dacă meniul **Depozite** lipsește, aveți nevoie de dreptul **Administrator** în aplicația **Inventar**, pe fișa dumneavoastră de utilizator.

## 6. Hotărâți ce folosiți în comun

Câmpul **Companie** stabilește cine vede un produs sau un contact. Când câmpul este gol, înregistrarea este vizibilă în toate firmele.

- Lăsați **Companie** necompletat la clienții, furnizorii și produsele folosite de mai multe firme.
- Completați firma la înregistrările care trebuie să rămână doar ale ei.
- Verificați în fiecare firmă conturile de pe categoriile de produse, deoarece ele se păstrează separat.

## 7. Verificați separarea datelor

- Autentificați-vă cu un utilizator care are acces la o singură firmă și verificați că nu vede facturile, comenzile și jurnalele celeilalte.
- Creați câte o factură în ciornă în fiecare firmă și verificați antetul, seria și conturile, apoi ștergeți ciornele.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare un mesaj despre companii incompatibile la salvarea unui document | Clientul, produsul sau jurnalul aparține altei firme. Alegeți o înregistrare a firmei curente sau una comună. |
| Un raport contabil are sume din ambele firme | Ați bifat mai multe firme în bara de sus. Lăsați selectată doar firma dorită. |
| Firmele își vând marfă una alteia | Emiteți documente în ambele firme, ca între doi parteneri obișnuiți. Automatizarea lor se stabilește cu echipa de implementare. |
| Selectorul de firme nu apare | Utilizatorul are acces la o singură firmă. Adăugați-o și pe a doua la **Companii**. |

## Articole conexe

- [Utilizatori și drepturi de acces](utilizatori.md)
- [Configurarea jurnalelor](../contabilitate/jurnale-contabile.md)

**Proces:** PB016
