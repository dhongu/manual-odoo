# Transfer între depozite în doi pași

Când un **depozit central** aprovizionează alte depozite ale firmei, marfa nu ajunge instantaneu. Întâi pleacă din depozitul central, apoi este recepționată la destinație.

Odoo face mutarea în doi pași, prin locația **Tranzit inter-depozit**. Marfa aflată pe drum nu apare în stocul niciunui depozit.

Cei doi pași sunt documente separate, legate între ele:

- ieșirea din depozitul central: stocul central → **Tranzit inter-depozit**;
- recepția la destinație: **Tranzit inter-depozit** → stocul depozitului care primește.

Lucrați în aplicația **Inventar**. În exemplu, depozitul central este **Depozit Cluj-Napoca**, iar destinația este **Depozit București**.

## Cadru legal, pe scurt

- Mutarea mărfii între gestiunile din România ale aceleiași firme nu este o vânzare: nu emiteți factură și nu aplicați TVA. Pentru un depozit din altă țară, întrebați contabilul.
- Între depozite aflate la adrese diferite, întocmiți avizul de însoțire a mărfii (cod 14-3-6A), cu mențiunea „Fără factură”.
- Bonul de predare, transfer, restituire (cod 14-3-3A) se folosește între gestiuni din aceeași incintă (OMFP 2634/2015).
- Transportul rutier poate necesita cod UIT în sistemul RO e-Transport. Verificați cu contabilul înainte de plecarea mărfii.
- Transferul nu produce venituri sau cheltuieli.

Cu localizarea contabilă a stocului instalată, Odoo trece valoarea mărfii printr-un cont de transfer, de regulă **482**:

| Moment | Debit | Credit |
|---|---|---|
| Ieșirea din depozitul central | 482 | 371 |
| Recepția la destinație | 371 | 482 |

Contul **482** este prevăzut pentru subunități cu contabilitate proprie. Contabilul confirmă dacă îl folosiți pentru depozitele dumneavoastră. După recepția tuturor transferurilor, contul trebuie să aibă sold zero.

## Cine operează transferul

| Rol | Ce face |
|---|---|
| **Administrator de stoc** | Face configurarea inițială, o singură dată. |
| **Responsabil aprovizionare** | Pornește reaprovizionarea din fișa produsului sau prin reguli min/max. |
| **Gestionar depozit central** | Pregătește marfa și validează ieșirea. |
| **Gestionar depozit destinatar** | Verifică marfa la sosire și validează recepția. |

## Înainte de a începe

Dacă localizarea contabilă a stocului este instalată, verificați contul de transfer împreună cu contabilul:

- Deschideți **Setări → Romania**, secțiunea **Stoc**.
- Verificați **Contul de transfer al companiei românești**.

Fără acest cont, Odoo oprește validarea ieșirii cu o eroare.

## 1. Activați locațiile și traseele

- Deschideți **Inventar → Configurare → Setări**, secțiunea **Depozit**.
- Selectați **Locații de stocare** și **Trasee în mai mulți pași**.
- Apăsați **Salvează**.

![Setările Inventar, cu Locații de stocare, Trasee în mai mulți pași și Salvează](images/tdp_01_setari_depozit.png)

## 2. Alegeți depozitul din care vă aprovizionați

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Depozite**.
- Deschideți depozitul care primește marfa.
- Verificați **Adresa**: fiecare depozit are o adresă proprie, ca un contact distinct.
- În pagina **Configurație depozit**, la **Reaprovizionare din**, selectați depozitul central.
- Salvați.

![Depozit București, cu adresa proprie și Reaprovizionare din Depozit Cluj-Napoca](images/tdp_02_depozit_reaprovizionare_din.png)

## 3. Verificați ruta creată automat

La salvare, Odoo creează ruta **Depozit București: Produs de aprovizionare de la Depozit Cluj-Napoca**.

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Rute**.
- Verificați regulile rutei:
  - stocul central → tranzit;
  - tranzit → stocul destinației.

![Ruta de aprovizionare, cu cele două reguli](images/tdp_03_ruta_reguli.png)

## 4. Creați un tip de operație separat pentru ieșire

Implicit, ieșirea folosește **Comenzi de livrare** din depozitul central, aceeași serie ca livrările către clienți. Un tip separat ține documentele de transfer deoparte.

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Tipuri operații**.
- Apăsați **Nou(ă)** și completați **Tip operație** (de exemplu **Transfer către depozite**).
- La **Tip operație**, selectați **Transfer intern**.
- La **Prefix Secvență**, introduceți un prefix scurt, de exemplu **TR**. Odoo adaugă singur codul depozitului: **DepCJ/TR/**.
- Selectați **Depozit** = depozitul central.
- Completați **Locația sursă** cu stocul central.
- Completați **Locația destinație** cu **Tranzit inter-depozit**.

![Tipul de operație Transfer către depozite, cu prefixul TR și locațiile](images/tdp_04_tip_operatie.png)

## 5. Puneți tipul nou pe regula de ieșire

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Reguli**.
- Deschideți regula stoc central → **Tranzit inter-depozit**.
- La **Tip operație**, selectați **Transfer către depozite** și salvați.

![Regula de ieșire, cu tipul de operație Transfer către depozite](images/tdp_05_regula_tip_operatie.png)

Dacă apar două reguli cu aceleași locații, alegeți-o pe cea fără mențiunea **MTO**.

Faceți acest pas pe fiecare rută de aprovizionare. O rută omisă creează în continuare ieșiri pe seria livrărilor către clienți.

## Continuare

Configurarea este gata. Fluxul de lucru, verificările și mesajele de eroare sunt în articolul [Transfer între depozite în doi pași: fluxul de lucru](transfer-intre-depozite-in-doi-pasi-flux.md).
