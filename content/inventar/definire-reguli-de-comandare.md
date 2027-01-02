# Definire reguli de comandare

O regulă de reaprovizionare spune pentru un produs stocul minim și stocul maxim. Când stocul prognozat scade sub minim, Odoo propune sau creează o comandă până la maxim.

## Înainte de a începe

- Produsul este urmărit în stoc.
- Pentru cumpărare, produsul are cel puțin un furnizor în pagina **Achiziții**.
- Pentru producție, produsul are o listă de materiale.
- Meniul **Reaprovizionare** apare numai la un administrator de stoc.

În exemplu, hârtia de copiator are stoc 8, minim 10 și maxim 30.

## 1. Deschideți regulile produsului

- Deschideți **Inventar → Produse → Produse** și deschideți produsul.
- Apăsați butonul cu **Min** și **Max** din partea de sus. Dacă produsul nu are o singură regulă, butonul arată numărul de reguli.

![Produsul cu butonul Min 0,00 și Max 0,00 în partea de sus](images/rc_01_buton_reguli_produs.png)

Dacă firma folosește crearea automată a regulilor, produsul are deja o regulă cu **Min** 0 și **Maxim** 0. Completați regula existentă.

## 2. Completați regula

- Dacă produsul nu are regulă, apăsați **Nou(ă)**.
- Verificați **Locație**, adică locul în care urmăriți stocul.
- În **Min**, introduceți cantitatea minimă.
- În **Maxim**, introduceți cantitatea până la care comandați.
- Apăsați în afara rândului, ca să salvați.

![Regula cu Min 10, Maxim 30 și cantitatea de comandat 22](images/rc_02_regula_min_max.png)

Coloana **Estimare** arată stocul prognozat: stocul actual, plus recepțiile așteptate, minus livrările planificate. Coloana **A comanda** arată cantitatea propusă.

## 3. Alegeți declanșarea

În coloana **Declansati** aveți două variante:

- **Auto**: Odoo creează singur comanda, când confirmați o mișcare de stoc sau la rularea zilnică a planificatorului.
- **Manual**: Odoo numai propune cantitatea, iar dumneavoastră apăsați **Comandă**.

Un rând nou pornește cu **Auto**.

![Rândul unei reguli noi, cu declanșarea Auto](images/rc_03_regula_noua.png)

## 4. Alegeți ruta și furnizorul

Coloana **Rută** arată de unde vine marfa:

- **Cumpără** creează o cerere de ofertă;
- **Producție** creează o comandă de producție.

Ca să vedeți furnizorii, apăsați pictograma de informații din rând și deschideți pagina **Furnizori**.

- Apăsați **Setează ca furnizor**, dacă vreți alt furnizor decât cel implicit.

![Fereastra de informații, cu pagina Furnizori](images/rc_04_furnizori.png)

Aceeași fereastră arată termenul de livrare și o sugestie pentru **Min** și **Maxim**.

## 5. Comandați din ecranul Reaprovizionare

- Deschideți **Inventar → Operații → Aprovizionare → Reaprovizionare**.
- Căutați produsul și verificați coloana **A comanda**.
- Apăsați **Comandă**.

![Ecranul Reaprovizionare, cu butonul Comandă pe rândul produsului](images/rc_05_reaprovizionare.png)

Odoo afișează numărul comenzii generate. Dacă există deja o cerere de ofertă în ciornă pentru același furnizor, Odoo poate adăuga linia în ea.

## 6. Verificați cererea de ofertă

- Deschideți cererea de ofertă din aplicația **Achiziții**.
- Verificați produsele, cantitățile și prețurile.
- Apăsați **Trimiteți CdO** sau **Confirmă comanda**.

![Cererea de ofertă creată din regulile de reaprovizionare](images/rc_06_cerere_de_oferta.png)

:::{important}
Și regula **Auto** creează doar o cerere de ofertă. Cineva o verifică și o confirmă.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul **Nu a fost găsită nicio regulă care să se reumple** produsul în locație. | Verificați furnizorul sau lista de materiale a produsului. |
| Regula nu apare în ecranul **Reaprovizionare**. | Scoateți filtrul **Pentru a recoamda** din bara de căutare. |
| Cantitatea propusă include vânzări îndepărtate. | Verificați **Orizont**, în stânga ecranului. Implicit are 365 de zile. |
| Nu vreți comandă acum. | Apăsați **Amână** pe rând. |

Pentru reguli create automat, explicația cantității și limite simple de stoc, vedeți [Instrumente de reaprovizionare](instrumente-de-reaprovizionare.md).

**Proces:** ST003
