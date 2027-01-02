# Achiziție integrală produse stocabile

Acest articol descrie o achiziție completă: cerere de ofertă, comandă de achiziție, recepția mărfii și factura furnizorului.

Fluxul folosește aplicațiile **Achiziții**, **Inventar** și **Contabilitate** (sau **Facturare**).

## Înainte de a începe

- Furnizorul există în **Contacte**.
- Produsul are bifa **Achiziții**, sub nume, și este urmărit în stoc.
- În pagina **Achiziții** a produsului puteți completa furnizorul, prețul și termenul de livrare. Odoo le preia în comandă.
- În aceeași pagină, câmpul **Politică control** stabilește ce cantitate se facturează: **Pe cantitățile primite** sau **Pe cantitățile comandate**.

![Fișa produsului, pagina Achiziții, cu furnizorul, prețul și politica de control](images/ac001_01_produs_achizitii.png)

## 1. Creați cererea de ofertă

- Deschideți **Achiziții → Comenzi → Cereri de ofertă** și apăsați **Nou(ă)**.
- Selectați furnizorul în câmpul **Furnizor**.
- Verificați câmpul **Moneda**. Pentru un furnizor din străinătate, selectați moneda lui.
- Apăsați **Adăugați un produs**, apoi selectați produsul și completați **Cantitate**.
- Verificați **Preț unitar** și **Taxe**, apoi salvați.

![Cerere de ofertă în starea CdO, cu două produse](images/ac001_02_cerere_de_oferta.png)

## 2. Trimiteți cererea furnizorului

- Apăsați **Trimiteți CdO**.
- Verificați mesajul și apăsați **Trimite**.

Cererea trece în starea **CdO Trimisă**. Pasul este opțional: puteți confirma comanda și fără trimitere.

## 3. Confirmați comanda de achiziție

- Apăsați **Confirmă comanda**, după ce furnizorul acceptă.

Cererea devine **Comandă de achiziție**. Odoo creează recepția și afișează butonul inteligent **Recepție**.

![Comanda de achiziție confirmată, cu butoanele Primire și Încarcă factură](images/ac001_03_comanda_confirmata.png)

## 4. Recepționați marfa

- Apăsați **Primire** sau butonul inteligent **Recepție**.
- Comparați coloana **Cantitate** cu marfa primită. Corectați cantitatea dacă diferă.
- Apăsați **Validează**.

![Recepția în starea Pregătit, cu cantitățile completate](images/ac001_04_receptie.png)

Recepția trece în starea **Efectuat** și marfa intră în stoc. La recepția obișnuită, Odoo nu generează notă contabilă. Nota apare la factură.

:::{important}
Dacă factura nu sosește până la sfârșitul lunii, marfa trebuie înregistrată pe contul **408**. Dacă știți dinainte că factura întârzie, folosiți recepția pe aviz.
:::

![Recepția validată, în starea Efectuat](images/ac001_06_receptie_efectuata.png)

**Numere de serie.** Dacă produsul se urmărește pe numere de serie, completați-le înainte de validare.

- Apăsați **Detalii** pe linia produsului.
- Scrieți numerele în coloana **Număr de lot/serie**.
- Pentru mai multe numere, folosiți **Generați Serii/Loturi** sau **Importați Seriile/Loturile**.
- Apăsați **Salvează**.

![Fereastra Operații detaliate, cu butoanele pentru numerele de serie](images/ac001_05_numere_de_serie.png)

## 5. Creați factura furnizorului

Pe comandă nu există buton pentru factură fără fișier. Folosiți una dintre cele trei variante.

**Cu fișierul primit de la furnizor.** Apăsați **Încarcă factură** pe comandă și alegeți fișierul. Odoo creează factura din liniile comenzii și atașează fișierul.

**Din lista comenzilor.** Deschideți **Achiziții → Comenzi → Comenzi de achiziție**. Selectați comanda și apăsați **Creați facturi**.

![Lista comenzilor de achiziție, cu o comandă selectată și butonul Creați facturi](images/ac001_07_creati_facturi.png)

**Dintr-o factură nouă.** Deschideți o factură furnizor nouă și selectați furnizorul. În câmpul **Completare automată**, selectați comanda.

![Factură nouă completată automat din comanda de achiziție](images/ac001_08_completare_automata.png)

## 6. Confirmați factura

- Completați **Data facturii** și **Referință factură** (numărul facturii furnizorului).
- Comparați liniile, cantitățile, prețurile și totalul cu factura primită.
- Apăsați **Confirmă**.

Factura trece în starea **Postat**.

![Factura furnizorului în starea Postat](images/ac001_09_factura_postata.png)

## 7. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din factură.
- Verificați conturile și sumele împreună cu contabilul.

În exemplu, marfa intră pe contul de stoc din categoria produsului. TVA-ul intră pe **TVA deductibilă**, iar totalul pe **Furnizori**.

![Pagina Elemente jurnal a facturii furnizor](images/ac001_10_note_contabile.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați primit doar o parte din marfă. | Corectați **Cantitate** pe recepție și validați. Dacă așteptați restul, apăsați **Crearea comenzii restante**. Altfel, apăsați **Fără comandă restantă**. |
| Factura creată cu **Pe cantitățile primite** are cantitatea 0. | Ștergeți ciorna, validați recepția și creați din nou factura. |
| Factura a venit deja prin e-Factura. | Nu creați o a doua factură din comandă. Lucrați pe factura primită. |
| Ați primit marfa doar cu aviz. | Vedeți articolul [Achiziție produse stocabile cu recepție pe bază de aviz](achizitie-produse-stocabile-cu-receptie-pe-baza-de-aviz.md). |
| Factura nu a sosit până la sfârșitul lunii. | Trimiteți contabilului lista recepțiilor nefacturate. El înregistrează marfa pe 408 și corectează nota la sosirea facturii. |
| Furnizorul este din altă țară. | Cereți contabilului taxa potrivită înainte de confirmarea facturii. |
| Furnizorul aplică TVA la încasare. | TVA-ul se deduce la plată. Cereți contabilului taxa potrivită. |

**Proces:** AC001
