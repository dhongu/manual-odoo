# Gestionare liste de materiale

Lista de materiale (LdM) este rețeta de fabricație a unui produs. Ea arată componentele, cantitățile și, opțional, operațiile. Comenzile de producție și necesarul de materiale pornesc de la această listă.

## Înainte de a începe

- Aplicația **Producție** este instalată.
- Produsul finit și componentele există ca produse, de preferat cu costul completat.

În exemplu, „Masă de lucru Demo” folosește 1 blat, 4 picioare metalice și 1 set de șuruburi.

## 1. Deschideți listele de materiale

- Deschideți **Producție → Produse → Liste de materiale**.

## 2. Creați lista de materiale

- Apăsați **Nou(ă)**.

![Lista de liste de materiale, cu butonul Nou(ă)](images/lma_01_lista.png)

## 3. Selectați produsul finit

- La **Produs**, selectați produsul care se fabrică.
- La **Cantitate**, introduceți câte unități rezultă din rețetă.
- La **Tip LdM**, selectați **Fabrică acest produs**. Pentru un produs livrat neasamblat, selectați **Set** (vedeți [Produs de tip set](produs-de-tip-set.md)).

![Formularul listei de materiale cu produsul, cantitatea și tipul încadrate](images/lma_02_produs.png)

Dacă rețeta este numai pentru o variantă, completați **Variantă produs**. Dacă vedeți câmpul **Tip bază**, lăsați valoarea **Normal**.

## 4. Adăugați componentele

- Deschideți pagina **Componente**.
- Apăsați **Adăugă o linie** și selectați componenta în coloana **Integrant**.
- Completați **Cantitate** pentru cantitatea de referință a listei.

![Pagina Componente cu cele trei componente și cantitățile lor](images/lma_03_componente.png)

Butonul **Catalog** permite adăugarea mai multor produse dintr-un catalog.

## 5. Afișați coloanele opționale

- Apăsați pictograma din dreapta antetului listei.
- Bifați coloanele de care aveți nevoie.

![Meniul cu coloanele Aplicați pe variante și Consumat în operația](images/lma_04_coloane.png)

- **Aplicați pe variante** restricționează o componentă la anumite variante. Dacă o lăsați goală, componenta intră în toate variantele. Coloana apare numai cu **Variante** activate.
- **Consumat în operația** leagă componenta de o operație (vedeți [Gestionare operații producție](gestionare-operatii-productie.md)).

## 6. Salvați lista

- Salvați. Lista poate fi folosită în [Comenzi de producție](comenzi-de-productie.md).
- Pentru costul rețetei, apăsați **Prezentare generală LdM**.

![Lista de materiale salvată, cu butonul Prezentare generală LdM](images/lma_05_salvata.png)

![Prezentarea generală a listei, cu costul fiecărei componente, al operațiilor și costul total](images/lma_06_prezentare.png)

## Cazuri speciale

Funcțiile de mai jos apar numai dacă sunt instalate la dumneavoastră.

| Situație | Ce faceți |
|---|---|
| Aveți o rețetă comună pentru toate variantele. | Alegeți **Tip bază** → **Baza**. Odoo generează lista fiecărei variante din comanda de producție. |
| O componentă are înlocuitori acceptați. | Apăsați pictograma cu două săgeți de pe linia componentei. Alegeți **Substituție** și adăugați alternativele. |
| Cantitatea depinde de atributele variantei. | Scrieți o formulă în coloana **Formulă de cantitate**. |
| Produsul se obține prin diluare sau concentrare. | Completați **Concentrație**, **Concentrație primară** și **Tip ingredient**. |

**Proces:** PD001
