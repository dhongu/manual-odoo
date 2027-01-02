# Declararea transporturilor în RO e-Transport

RO e-Transport este sistemul ANAF în care se declară anumite transporturi de bunuri, înainte ca marfa să plece. Pentru fiecare transport declarat, ANAF emite un cod UIT, pe care transportatorul îl are în timpul drumului.

În Odoo, declarația se trimite din recepție sau din livrare. Articolul urmărește o achiziție intracomunitară, în care firma dumneavoastră declară transportul.

## Înainte de a începe

- Echipa de implementare a conectat firma la ANAF, cu același acces folosit pentru [RO e-Factura](e-factura-si-spv.md).
- Ați stabilit cu contabilul ce transporturi declară firma dumneavoastră, după regulile de mai jos.
- Furnizorul și transportatorul au pe fișa lor adresa completă și codul fiscal.
- Transportatorul v-a comunicat numărul vehiculului și punctul de trecere a frontierei.

## Ce transporturi se declară

- **Transporturile internaționale:** la achiziții și livrări intracomunitare, import și export se declară orice fel de bunuri.
- **Transporturile din România:** se declară numai bunurile cu risc fiscal ridicat.

Regula se aplică vehiculelor cu masa maximă autorizată de cel puțin 2,5 tone. Partida de bunuri trebuie să depășească 500 kg sau 10.000 de lei fără TVA. Există și excepții, pe care le confirmați cu contabilul.

:::{important}
Odoo nu verifică aceste condiții. Blochează recepția numai pentru produsele pe care le-ați marcat cu risc fiscal ridicat, deci celelalte transporturi trebuie urmărite de dumneavoastră.
:::

## 1. Completați datele produsului

Declarația preia greutatea și codul tarifar de pe produs, deci completați-le înainte de prima recepție.

- Deschideți produsul, apoi completați **Masă** ① și **Cod SH** ② în pagina **Inventar**.

![Pagina Inventar a produsului, cu masa și codul SH](images/etr_01_produs.png)

Pentru bunurile cu risc fiscal ridicat, deschideți pagina **Contabilitate** și bifați **Risc fiscal ridicat (e-Transport obligatoriu)**. Odoo blochează apoi validarea transferului până când ANAF confirmă UIT-ul.

Dacă doriți ca valoarea bunurilor să se preia din comandă, activați **UIT: preia valoarea din comandă** în **Inventar → Configurare → Setări**, secțiunea **UIT**.

## 2. Marcați recepția pentru e-Transport

- Confirmați comanda de achiziție și deschideți recepția ei.
- Verificați **Dată planificată**, deoarece Odoo o trimite ca dată a transportului. Pentru o achiziție intracomunitară, este data intrării în România.
- În pagina **Informații suplimentare**, bifați **eTransport necesar** ① pentru a deschide pagina **e-Transport**.
- Selectați firma care transportă marfa în **Transportator eTransport** ②.

![Recepția cu opțiunea eTransport necesar și transportatorul selectat](images/etr_02_informatii.png)

Bifa nu trimite nimic la ANAF, ci doar vă permite să completați datele transportului.

## 3. Completați datele transportului

- În pagina **e-Transport**, selectați **Tip operațiune** ①, de exemplu **Achiziție intracomunitară**.
- Selectați scopul transportului în **Domeniul de aplicare** ②, de exemplu **Comercializare**.
- Completați **Numărul vehiculului** ③ și, dacă există, numerele remorcilor.
- Selectați **Tipul locației de start** ④. Pentru o achiziție intracomunitară, alegeți **Punct de trecere a frontierei** și apoi punctul prin care intră marfa.
- Verificați **Tip locație** la **Locația finală**. Pentru o recepție, alegeți **Locație**, adică depozitul dumneavoastră.
- Apăsați **Preia documentele implicite** ⑤ sau adăugați documentele care însoțesc marfa.

![Pagina e-Transport completată pentru o achiziție intracomunitară](images/etr_03_pagina.png)

Dacă aveți greutățile cântărite, bifați **Greutăți de transport măsurate** și introduceți-le, altfel Odoo le calculează din masa produselor.

## 4. Trimiteți declarația

Declarația se trimite cu cel mult 3 zile calendaristice înainte de data transportului.

- Apăsați **Trimiteți eTransport** ⑥ după ce ați verificat toate datele.

Dacă datele sunt complete, starea devine **Trimis**. ANAF procesează declarația separat, deci rezultatul nu apare imediat.

- După câteva momente, apăsați **Preluare stare** pentru a citi răspunsul ANAF.

Când declarația este acceptată, starea devine **Validat**, iar codul UIT apare în pagina **Documente eTransport** ⑤.

![Recepția cu declarația validată, codul UIT și butoanele de corectare](images/etr_04_validat.png)

- Transmiteți transportatorului codul UIT înainte de plecare și cel târziu la intrarea mărfii în țară.

De la data transportului, codul este valabil 15 zile la achizițiile intracomunitare și, de regulă, 5 zile la celelalte transporturi.

Dacă starea este **Eroare**, citiți mesajul din pagina **Documente eTransport**, corectați datele și trimiteți din nou.

## 5. Modificați sau confirmați UIT-ul

Folosiți butoanele de pe recepție atunci când se schimbă ceva după validare:

- **Modificați eTransport** ① corectează datele declarației și păstrează același cod UIT. Folosiți-l înainte ca vehiculul să plece sau să intre în țară.
- **Șterge UIT** ② anulează declarația, iar bunurile nu mai pot circula cu acest cod.
- **Confirmă UIT** ③ comunică rezultatul la destinație: **Confirmat**, **Confirmat parțial** sau **Refuzat**.
- **Schimbă vehiculul** ④ declară un alt vehicul pentru același transport. Stabiliți cu transportatorul cine face actualizarea, înainte ca marfa să plece mai departe.

Ultimele trei deschid o fereastră, iar cererea pleacă la ANAF numai după ce apăsați **Trimite la ANAF**.

Dacă marfa nu a sosit sau a sosit parțial, comunicați rezultatul înainte să expire codul UIT. Altfel, ANAF consideră transportul confirmat.

## 6. Validați recepția

- La sosirea mărfii, comparați cantitățile primite cu cele din recepție și apăsați **Validează**.

Declarația e-Transport nu schimbă stocul și nu creează note contabile, pe care le înregistrează recepția și factura.

## 7. Înregistrați UIT-ul primit de la un furnizor din România

La achizițiile interne, declarația este de regulă obligația furnizorului. Dumneavoastră păstrați doar codul primit de la el.

- Bifați **eTransport necesar** în pagina **Informații suplimentare** a recepției.
- În pagina **e-Transport**, completați **UIT furnizor** ②.

![Recepția internă, cu mesajul despre declarația furnizorului și câmpul UIT furnizor](images/etr_05_uit_furnizor.png)

Mesajul ① și câmpul apar dacă recepția conține produse cu risc fiscal ridicat. În acest caz, recepția nu este blocată și nu trebuie să apăsați **Trimiteți eTransport**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Starea devine **Eroare**, cu mesajul „Tokenul de acces românesc nu a fost găsit”. | Conexiunea cu ANAF lipsește sau a expirat. Anunțați persoana care o administrează. |
| Validarea este blocată de mesajul **e-Transport obligatoriu — risc fiscal ridicat**. | Trimiteți declarația și așteptați starea **Validat**. |
| Sistemul ANAF nu a funcționat la momentul transportului. | Bifați **Declarație post-avarie** și trimiteți declarația până la sfârșitul zilei lucrătoare următoare repunerii în funcțiune. Bifa nu se folosește pentru o problemă a internetului sau a conexiunii firmei. |
| Marfa vine din afara Uniunii Europene. | Selectați operațiunea **Importă** și biroul vamal. Vedeți și [Declarația vamală de import](declaratia-vamala-de-import-dvi-in-odoo.md). |
| Transportul este o livrare către client. | Completați aceleași pagini pe livrare și selectați operațiunea potrivită. |
| Mutați bunuri cu risc fiscal ridicat între gestiunile firmei. | Declarația este obligația firmei dumneavoastră. Bifați **eTransport necesar** pe transfer și completați pagina **e-Transport**. |
| Returnați marfa după recepție. | Returul are nevoie de un cod UIT nou, dacă transportul se declară. Codul vechi nu se refolosește. |
| Nu știți dacă transportul trebuie declarat. | Întrebați contabilul înainte de plecarea mărfii. Lipsa codului UIT se sancționează. |

## Articole conexe

- [Declarația Intrastat](generare-raport-intrastat.md)
- [Declarația vamală de import (DVI)](declaratia-vamala-de-import-dvi-in-odoo.md)

**Proces:** AC014
