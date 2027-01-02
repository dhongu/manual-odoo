# Configurare liste de preț

O listă de prețuri conține reguli care schimbă prețul de vânzare. Regulile depind de produs, categorie, cantitate sau perioadă. Atribuiți lista unui client, iar Odoo calculează prețul pe ofertele lui.

Prețul calculat este o propunere. Îl puteți modifica pe linia ofertei.

## Înainte de a începe

- Aveți nevoie de drepturi de administrator în **Vânzări**.
- Produsele au completat câmpul **Preț vânzare**.
- Pentru o listă în altă monedă, moneda este activă și are un curs.

## 1. Activați listele de prețuri

- Deschideți **Vânzări → Configurare → Setări**.
- În secțiunea **Prețuri**, bifați **Liste de prețuri**.
- Apăsați **Salvează**.

![Setările aplicației Vânzări, cu opțiunea Liste de prețuri bifată](images/vz006_00_activare_liste_de_preturi.png)

Apare meniul **Liste de prețuri**. Odoo creează lista **Implicit**, în moneda companiei.

:::{warning}
Dacă debifați opțiunea, Odoo arhivează toate listele de prețuri active.
:::

## 2. Deschideți listele de prețuri

- Deschideți **Vânzări → Produse → Liste de prețuri**.

![Meniul Produse din aplicația Vânzări, cu opțiunea Liste de prețuri](images/vz006_02_accesare_meniu_produse.png)

![Lista de liste de prețuri, cu lista Implicit în RON](images/vz006_03_selectare_liste_de_preturi.png)

## 3. Creați lista

- Apăsați **Nou(ă)**.
- Completați numele listei, de exemplu „Listă En-gros”.
- Verificați câmpul **Moneda** și selectați altă monedă, dacă este cazul.

Câmpul **Moneda** apare când folosiți mai multe monede.

![Lista nouă Listă En-gros, cu moneda RON și pagina Reguli goală](images/vz006_05_denumire_lista_si_alegere_moneda.png)

Opțional, completați **Groupuri țări**. Lista se aplică atunci clienților din acele țări, care nu au altă listă atribuită.

## 4. Adăugați o regulă

- În pagina **Reguli**, apăsați **Adăugă o linie**.

![Fereastra de creare a regulii, cu cele trei tipuri de preț](images/vz006_06_creare_reguli_lista_de_pret.png)

## 5. Alegeți produsele și calculul prețului

- Pentru un singur produs, selectați-l în câmpul **Produs**.
- Pentru o categorie de produse, selectați-o în câmpul **Categorie**.
- Dacă lăsați ambele câmpuri goale, regula se aplică tuturor produselor.

Dacă produsul are mai multe variante, puteți selecta și varianta.

Selectați apoi tipul prețului, în câmpul **Aplică**:

| Tip | Ce completați |
|---|---|
| **Reducere** | Procentul din câmpul **Reducere**. Odoo îl scade din prețul de vânzare sau din altă listă, aleasă după **% din**. |
| **Majorare** | Procentul adăugat și baza lui: **Preț vânzare**, **Cost** sau **Altă listă de preț**. |
| **Preț fixat** | Suma din câmpul **Preț fixat**, în moneda listei. |

La **Reducere** și **Majorare** aveți și două câmpuri opționale:

- **Rotunjește la**: Odoo rotunjește prețul la un multiplu al acestei valori.
- **Adaugă**: o sumă fixă, adăugată după rotunjire. O valoare negativă se scade.

:::{tip}
Pentru prețuri terminate în 9,99, completați **Rotunjește la** cu 10 și **Adaugă** cu -0,01.
:::

Jos în fereastră, Odoo arată un exemplu de calcul pentru un preț de 100 de lei.

## 6. Limitați regula la o cantitate și o perioadă

- Completați **Cantitate minimă**, dacă prețul se aplică doar de la o anumită cantitate.
- Apăsați câmpul **Dată validare**, dacă regula are perioadă.
- În calendar, apăsați **Limita** pentru a trece de la o singură dată la un interval. Selectați data de început și data de sfârșit.
- Apăsați **Aplică**.

:::{warning}
Datele au și oră. Pentru a include ultima zi, puneți ora de sfârșit 23:59.
:::

![Regula completă: reducere de 10% pentru fotoliu, de la 10 bucăți, cu perioadă de valabilitate](images/vz006_10_introducere_cantitate_minima.png)

## 7. Salvați regula și lista

- În fereastra regulii, apăsați **Salvează & Închide**, apoi salvați lista.

Regula apare în pagina **Reguli**, cu produsul, cantitatea, perioada și calculul prețului.

![Lista salvată, cu regula de 10% reducere pe preț vânzare](images/vz006_11_salvare_lista_de_pret.png)

Butonul **Tipăriți** pregătește un raport cu prețurile listei. Butonul **Cursuri zilnice** arată într-un calendar regulile care au perioadă.

## 8. Atribuiți lista clientului

- Deschideți fișa clientului.
- În pagina **Vânzări & Achiziții**, selectați lista în câmpul **Listă de prețuri**.
- Salvați.

![Fișa clientului, cu lista Listă En-gros în câmpul Listă de prețuri](images/vz006_12_lista_de_pret_pe_client.png)

## 9. Verificați prețul pe ofertă

- În **Vânzări**, apăsați **Nou(ă)** și selectați clientul.
- Verificați câmpul **Listă de prețuri**. Odoo îl completează din fișa clientului.
- Apăsați **Adaugă linie**, apoi adăugați produsul și cantitatea.

În exemplu, fotoliul costă 1.000 de lei. La 10 bucăți, **Preț unitar** devine 900 de lei.

![Oferta cu lista Listă En-gros și prețul unitar de 900 de lei](images/vz006_13_pret_aplicat_pe_oferta.png)

Dacă opțiunea **Reduceri** este activă în setări, Odoo arată separat reducerea unei reguli simple de tip **Reducere**. În exemplu, **Preț unitar** rămâne 1.000 de lei, iar **Disc.%** devine 10. O regulă cu **Rotunjește la** sau **Adaugă** arată direct prețul redus.

Puteți selecta altă listă direct pe ofertă. Odoo recalculează atunci prețurile liniilor și reducerile.

:::{warning}
La schimbarea listei, prețurile și reducerile introduse manual se pot pierde. După confirmarea comenzii, lista nu se mai poate schimba.
:::

## 10. Adăugați sau modificați mai multe reguli deodată

Această funcție există doar cu modulul Terrabit pentru reguli de preț în masă.

### Adăugați reguli pentru mai multe produse

- Deschideți lista de prețuri și apăsați **Adaugă reguli**.

![Lista de prețuri, cu butoanele Adaugă reguli și Aplică formula](images/lp_10_butoane_reguli.png)

- În câmpul **Aplică pe**, selectați **Produse**, **Variante produs** sau **Categorii de produse**.
- Adăugați în listă produsele, variantele sau categoriile.
- Pentru toate produsele unei categorii, selectați-o în **Adaugă produsele categoriilor**.
- Completați **Cant. min.**, **Perioadă de valabilitate** și câmpul **Tip preț**.
- În **Dacă regula există**, selectați ce face Odoo cu regulile existente.
- Apăsați **Adaugă reguli**.

![Fereastra Adaugă reguli în lista de prețuri, completată](images/lp_11_fereastra_adauga_reguli.png)

În **Tip preț**, majorarea se numește **Adaos**, iar opțiunile pentru regulile existente sunt:

- **Păstrează regula existentă**, propusă implicit;
- **Actualizează regula existentă**;
- **Adaugă o regulă nouă**.

O regulă există dacă are același produs, aceeași cantitate minimă și aceeași perioadă. Odoo afișează câte reguli a adăugat, actualizat și păstrat.

Puteți porni și din lista de produse. Bifați produsele și alegeți **Acțiuni → Adaugă în lista de prețuri**.

![Lista de produse, cu acțiunea Adaugă în lista de prețuri](images/lp_12_actiune_produse.png)

### Aplicați aceeași formulă pe mai multe reguli

- Deschideți lista de prețuri și apăsați **Aplică formula**.
- Scoateți din fereastră regulile pe care nu le schimbați.
- Bifați **Schimbă calculul prețului**, **Schimbă cantitatea minimă** sau **Schimbă perioada de valabilitate**.
- Completați valorile noi și apăsați **Aplică**.

![Fereastra Aplică formula](images/lp_13_fereastra_aplica_formula.png)

Butonul **Aplică formula** apare doar dacă lista are reguli. Câmpurile nebifate rămân neschimbate pe fiecare regulă.

:::{warning}
Un calcul nou îl înlocuiește pe cel vechi. De exemplu, prețul fix vechi se pierde.
:::

## 11. Căutați regulile într-o listă separată

Această funcție există doar cu modulul Terrabit pentru liniile listei de prețuri. Este utilă la liste cu multe reguli.

- Deschideți lista de prețuri.
- Apăsați butonul **Linii Listă de Prețuri**.
- Scrieți în bara de căutare numele sau codul produsului.

![Regulile listei de prețuri, căutate după produs](images/lp_14_linii_lista.png)

Odoo afișează doar regulile listei din care ați pornit. Coloana **Preț** descrie calculul, nu prețul final. Faceți clic pe un rând pentru a deschide regula.

Modulul adaugă și grupul **Permite editarea listei de prețuri**. Membrii lui pot crea, modifica și șterge liste și reguli. La instalare, administratorul primește grupul.

![Grupul Permite editarea listei de prețuri](images/lp_15_grup_editare.png)

## 12. Păstrați prețurile de vânzare în altă monedă

Această funcție există doar cu modulul Terrabit pentru moneda prețurilor. De exemplu, țineți contabilitatea în lei și prețurile în euro.

- Deschideți **Setări → Utilizatori & Companii → Companii** și alegeți compania.
- Selectați moneda în câmpul **Price List Currency**, apoi salvați.

![Compania, cu moneda RON și câmpul Price List Currency pe EUR](images/lp_16_companie_moneda_preturi.png)

**Preț vânzare** se citește apoi în această monedă, iar **Cost** rămâne în moneda companiei.

Pe o ofertă în lei, Odoo convertește prețul la cursul din data ofertei. Cursul facturii poate fi altul. O regulă cu **Preț fixat** rămâne în moneda listei, fără conversie.

![Oferta în lei: prețul de 300 de euro apare convertit la 1.500 de lei](images/lp_17_oferta_pret_convertit.png)

:::{warning}
Schimbarea monedei nu convertește prețurile existente. De exemplu, 600 de lei devin 600 de euro. Actualizați prețurile produselor după schimbare.
:::

La instalare, fiecare companie primește moneda ei. Pe o bază cu o versiune mai veche a modulului, verificați dacă a rămas euro.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Meniul **Liste de prețuri** nu apare. | Activați opțiunea de la pasul 1. |
| Oferta păstrează prețul de vânzare. | Verificați lista de pe ofertă, cantitatea minimă și perioada regulii față de data ofertei. |
| Mai multe reguli se potrivesc. | Odoo preferă regula pe variantă, apoi pe produs, pe categorie și pe toate produsele. La același nivel, preferă cantitatea minimă mai mare. |
| Clientul nu are o listă atribuită. | Odoo alege lista după țara clientului sau o listă generală. |
| Nu puteți modifica regulile. | Cereți drepturi de administrator în **Vânzări** sau grupul de la pasul 11. |
| Prețul în lei este egal cu cel în euro. | Verificați cursul valutei și moneda listei de pe ofertă. |

**Proces:** VZ006
