# Import prețuri de furnizor pe produse

Odoo păstrează prețurile negociate cu furnizorii în **Liste de prețuri furnizor**. Fiecare preț are furnizor, produs, monedă, cantitate minimă, termen de livrare și perioadă de valabilitate.

Când lista primită are multe articole, pregătiți un fișier Excel și importați toate prețurile odată. Odoo propune apoi prețurile pe cererile de ofertă.

## Înainte de a începe

- Aveți rolul **Administrator** pe **Achiziții** sau dreptul **Produse / Creează**.
- Furnizorii și produsele din fișier există în Odoo. Dacă un nume nu se potrivește, opriți importul și creați întâi fișa.
- Monedele folosite sunt active.

## 1. Deschideți ecranul de import

- Deschideți **Achiziții → Configurare → Liste de prețuri furnizor**.
- Apăsați rotița de lângă titlu și selectați **Importați înregistrări**.

![Lista prețurilor de furnizor, cu meniul de acțiuni și opțiunea Importați înregistrări](images/ac015_01_lista_si_meniu_import.png)

- Puteți descărca **Șablon de import pentru liste de prețuri ale furnizorului**. Antetele din șablon sunt în engleză.

![Ecranul de import, cu butonul Încarcă fișier de date](images/ac015_02_ecran_de_import.png)

## 2. Pregătiți fișierul Excel

Primul rând conține denumirile coloanelor. Fiecare rând următor este un preț. Dacă folosiți denumirile de mai jos, Odoo potrivește coloanele automat.

| Coloană | Obligatoriu | Ce completați |
|---|---|---|
| **Furnizor** | Da | Numele furnizorului, exact ca în Odoo. |
| **Șablon produs** | Da | Codul intern al produsului sau numele lui complet. |
| **Nume produs furnizor** | Nu | Numele articolului în catalogul furnizorului. |
| **Cod produs furnizor** | Nu | Codul articolului în catalogul furnizorului. |
| **Preț unitar** | Da | Prețul de achiziție, fără TVA. |
| **Moneda** | Nu | Codul monedei, de exemplu RON sau EUR. |
| **Cantitate** | Nu | Cantitatea minimă de la care se aplică prețul. |
| **Termen livrare** | Nu | Numărul de zile până la livrare. |
| **Dată început** și **Dată sfârșit** | Nu | Perioada de valabilitate a prețului. |

În exemplu, un aparat de aer condiționat are 1.450 lei de la 1 bucată și 1.380 lei de la 10 bucăți. Panoul fotovoltaic are preț în EUR, fără perioadă de valabilitate.

## 3. Încărcați fișierul și verificați coloanele

- Apăsați **Încarcă fișier de date** și selectați fișierul.
- Verificați că fiecare **Coloană fișier** are câmpul corect în **Câmp Odoo**.
- Dacă o coloană nu a fost recunoscută, selectați câmpul din listă.
- Lăsați bifată opțiunea **Utilizați primul rând ca antet**.

![Potrivirea coloanelor din fișier cu câmpurile Odoo](images/ac015_03_potrivire_coloane.png)

## 4. Testați importul

- Apăsați **Test**. Odoo verifică rândurile fără să salveze nimic.
- Dacă apare **Totul pare valabil.**, continuați.
- Dacă apar erori, corectați fișierul, apăsați din nou **Încarcă fișier de date** și testați iar.

![Mesajul Totul pare valabil și butoanele Test și Importă](images/ac015_04_test_reusit.png)

## 5. Importați prețurile

- Apăsați **Importă**.

Odoo afișează lista **Înregistrări importate**.

![Cele trei prețuri importate](images/ac015_05_preturi_importate.png)

Prețurile apar și în fișa fiecărui produs, în pagina **Achiziții**.

![Fișa produsului, pagina Achiziții, cu cele două prețuri ale furnizorului](images/ac015_06_pret_pe_produs.png)

## 6. Actualizați prețurile existente

Nu importați din nou aceeași listă fără identificator, deoarece prețurile se dublează. Exportați întâi prețurile existente.

- În listă, căutați furnizorul și bifați rândurile lui.
- Apăsați **Acțiuni → Export**.
- Bifați **Doresc să actualizez datele (export-compatibil cu importul)**. Fișierul primește coloana **id**.
- Adăugați coloanele pe care le modificați, de exemplu **Cantitate**, **Dată început** și **Dată sfârșit**.
- Apăsați **Export**.

![Fereastra de export, cu opțiunea de actualizare a datelor și câmpurile exportate](images/ac015_07_export_pentru_actualizare.png)

- Modificați prețurile în fișier. Nu modificați și nu ștergeți coloana **id**.
- Importați fișierul cu pașii 1, 3, 4 și 5.

Odoo actualizează rândurile cu **id**. Un rând nou, fără **id**, devine preț nou.

Antetele fișierului exportat sunt nume tehnice în engleză. Odoo le recunoaște la import.

:::{tip}
Pentru a păstra istoricul, completați **Dată sfârșit** la prețul vechi. Apoi adăugați prețul nou, cu **Dată început**.
:::

## 7. Folosiți prețurile în cererea de ofertă

- Creați o cerere de ofertă și selectați furnizorul, apoi adăugați produsul.
- Completați **Cantitate**.

Odoo completează **Preț unitar** din lista furnizorului și ține cont de:

- cantitate: aplică prețul cu cea mai mare cantitate minimă atinsă;
- data comenzii: ia în calcul numai prețurile valabile;
- moneda: convertește prețul la cursul din sistem, dacă moneda comenzii diferă.

În exemplu, 2 bucăți au prețul 1.450 lei, iar 10 bucăți au 1.380 lei. **Sosirea așteptată** se calculează din **Termen livrare**.

Cererea de ofertă tipărită arată codul și numele articolului din catalogul furnizorului.

![Cerere de ofertă cu prețuri diferite pentru 2 și 10 bucăți](images/ac015_08_preturi_pe_cererea_de_oferta.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Furnizorul nu este găsit. | Verificați numele, spațiile și punctuația, de exemplu „S.R.L.” față de „SRL”. |
| Produsul nu este găsit. | Verificați codul intern și dacă produsul nu este arhivat. |
| Moneda nu este găsită. | Activați moneda sau corectați codul. |
| Apare și mesajul că lipsește **Unitate**. | Corectați întâi produsul de pe acel rând. |
| Prețul pe cerere este 0. | Verificați în fișa produsului dacă există un preț pentru furnizor, cantitate și dată. |
| Nu vedeți opțiunea de import. | Verificați drepturile de acces. |
| La cererea de ofertă alegeți un articol nou din greșeală. | Alegeți articolul din listă, nu opțiunea **Creează**. |

**Proces:** AC015
