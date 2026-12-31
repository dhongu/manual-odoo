# Tablou de bord proiect

Fișa proiectului adună pe butoane situația lui: sarcini, ore, stare, vânzări și costuri. De aici deschideți detaliile și scrieți actualizări despre evoluția proiectului.

În această versiune nu mai există un ecran separat numit „Tablou de bord”.

## Înainte de a începe

- Proiectul are sarcini și ore înregistrate.
- Butoanele de vânzări și costuri apar numai dacă aplicațiile respective sunt instalate și proiectul este facturabil.
- Unele butoane cer drepturi de contabilitate sau de pontaj.

## 1. Deschideți fișa proiectului

- Deschideți **Proiect → Proiecte**.
- Pe cardul proiectului, apăsați **⋮** și apoi **Setări**.

Butoanele de sus (1) arată cifrele proiectului.

![Fișa proiectului Amenajare sediu Demo, cu bara de butoane încadrată](images/tbp_01_butoane_proiect.png)

| Buton | Ce arată |
|---|---|
| **Vânzări** | Comenzile de vânzare legate de proiect și valoarea lor |
| **Costuri estimate** | Costurile prevăzute |
| **Costuri reale** | Costurile înregistrate până acum |
| **Sarcini** | Sarcinile închise din total, cu procent |
| **Stare** | Ultima stare declarată a proiectului |
| **Pontaje** | Orele consumate din orele alocate |

Proiectul din exemplu are 8 ore consumate din 80 alocate.

## 2. Vedeți celelalte butoane

- Apăsați **Mai mult**.

Lista conține **Repere**, **Grafic Burndown**, **Elemente de vânzare** și **Vizualizare client**. Butoanele diferă după aplicații și setări.

![Lista Mai mult, cu Repere, Grafic Burndown, Elemente de vânzare și Vizualizare client](images/tbp_02_mai_mult.png)

Butonul **Repere** apare dacă ați activat **Etape importante** în setările proiectului.

## 3. Scrieți o actualizare a proiectului

O actualizare este o fotografie a situației la o anumită dată.

- Apăsați butonul **Stare**.
- Apăsați **Nou(ă)**.

![Lista actualizărilor proiectului, cu butonul Nou(ă)](images/tbp_03_actualizari.png)

- Completați titlul.
- Selectați **Status** (1).
- Completați procentul de avansare în câmpul **În desfășurare** (2).
- Scrieți situația pe pagina **Descriere** (3) și salvați.

![Actualizarea proiectului, cu starea, procentul de avansare și descrierea](images/tbp_04_actualizare.png)

Stările posibile sunt **Pe traseu**, **În pericol**, **În afara traseului**, **În așteptare** și **Completat**. Ultima stare apare pe butonul **Stare** și pe cardul proiectului.

## 4. Deschideți costurile

- Pe fișa proiectului, apăsați **Costuri reale**.

Odoo deschide raportul **Marjele pentru** proiectul ales, filtrat pe ultimele 365 de zile. În exemplu, costul din pontaje este 400 lei și apare cu minus.

![Raportul de marje al proiectului, cu costul din fișele de pontaj](images/tbp_05_marje.png)

Costul din pontaje se calculează din costul orar al angajatului. Raportul pentru toate proiectele este în **Proiect → Raportare → Marje**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Lipsește **Vânzări** sau **Costuri reale** | Verificați că proiectul este facturabil și că aveți drepturile necesare. |
| Costul din pontaje este zero | Completați costul orar pe fișa angajatului. |
| Vreți o prognoză | Deschideți **Proiect → Raportare → Marje prognozate**. Raportul apare numai dacă funcția este instalată. |

Documentația Odoo: [Tablou de bord proiect](https://www.odoo.com/documentation/20.0/ro/applications/services/project/project_management/project_dashboard.html).

**Proces:** PT006
