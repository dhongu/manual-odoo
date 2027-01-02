# Configurare liste de preț

O listă de prețuri conține reguli care schimbă prețul de vânzare. Regulile depind de produs, categorie, cantitate sau perioadă.

Atribuiți lista unui client, iar Odoo calculează prețul pe ofertele lui. Prețul calculat este o propunere: îl puteți modifica pe linie.

## Înainte de a începe

- Aveți drepturi de administrator în **Vânzări**.
- Produsele au completat câmpul **Preț vânzare**.

## 1. Activați listele de prețuri

- Deschideți **Vânzări → Configurare → Setări**.
- În secțiunea **Prețuri**, bifați **Liste de prețuri** și apăsați **Salvează**.

![Setările de vânzări, cu opțiunea Liste de prețuri încadrată](images/vz006_01_setari.png)

:::{important}
Dacă debifați opțiunea, Odoo arhivează listele de prețuri active.
:::

## 2. Creați lista

- Deschideți **Vânzări → Produse → Liste de prețuri**.
- Apăsați **Nou(ă)**.

![Lista listelor de prețuri, cu butonul Nou(ă) încadrat](images/vz006_02_liste.png)

- Completați numele, de exemplu „Listă En-gros”.
- Verificați **Moneda**. Opțional, completați **Groupuri țări**.
- În pagina **Prețuri de vânzare**, apăsați **Adăugă o linie**.

![Lista de prețuri, cu numele și linkul Adăugă o linie încadrate](images/vz006_03_lista.png)

## 3. Definiți regula

- La **Aplică la**, selectați **Produs** sau **Categorie**. Un câmp gol înseamnă toate produsele.
- Selectați **Tip preț**. Completați câmpurile lui.
- Apăsați **Salvează & Închide**, apoi salvați lista.

![Fereastra regulii, cu Tip preț, Preț de bază și butonul Salvează & Închide încadrate](images/vz006_05_formula.png)

| Tip preț | Ce completați |
|---|---|
| **Reducere** | Procentul scăzut din preț. O valoare negativă este o majorare. |
| **Formulă** | **Preț de bază** (preț de vânzare, cost sau altă listă), **Reducere**, **Rotunjește la** și **Taxă suplimentară**. |
| **Preț fixat** | Suma în moneda listei. |

**Rotunjește la** aduce prețul la un multiplu al valorii. **Taxă suplimentară** este o sumă adăugată după rotunjire.

:::{tip}
Pentru prețuri terminate în 9,99, rotunjiți la 10 și puneți suplimentul -0,01.
:::

Pentru o regulă de la o anumită cantitate, completați **Cantitate minimă**. Pentru o perioadă, completați **Perioadă de valabilitate**, inclusiv ora de sfârșit.

## 4. Atribuiți lista clientului

- Deschideți fișa clientului, pagina **Vânzări & Achiziții**.
- La **Listă de prețuri**, selectați lista și salvați.

![Fișa clientului, cu câmpul Listă de prețuri încadrat](images/vz006_07_client.png)

## 5. Verificați prețul pe ofertă

- Creați o ofertă pentru client și adăugați produsul.
- Verificați **Listă de prețuri** și prețul de pe linie.

![Oferta cu Lista En-gros și linia cu reducere de 10 la sută încadrate](images/vz006_06_oferta.png)

În exemplu, 10 scaune la 500 lei primesc reducerea de 10%, deci totalul fără taxe este 4.500 lei.

Puteți selecta altă listă pe ofertă. Odoo recalculează atunci prețurile. Prețurile și reducerile introduse manual se pot pierde.

## Adăugați mai multe reguli deodată

Funcția există dacă firma are instalată opțiunea de reguli de preț în masă.

- Deschideți lista și apăsați **Adaugă reguli**.
- La **Aplică pe**, selectați **Produse**, **Variante produs** sau **Categorii de produse**. Adăugați elementele.
- Completați cantitatea, perioada și tipul de preț. La tipul de preț, reducerea se numește **Discount**.
- La **Dacă regula există**, selectați ce face Odoo, apoi apăsați **Adaugă reguli**.

![Fereastra Adaugă reguli în lista de prețuri, cu butonul Adaugă reguli încadrat](images/vz006_08_reguli_masa.png)

Variantele sunt **Păstrează regula existentă**, **Actualizează regula existentă** și **Adaugă o regulă nouă**. O regulă există dacă are același produs, aceeași cantitate minimă și aceeași perioadă.

Din lista de produse puteți porni aceeași fereastră: bifați produsele și selectați **Adaugă în lista de prețuri** din meniul de acțiuni.

## Aplicați aceeași formulă pe mai multe reguli

- Deschideți lista și apăsați **Aplică formula**.
- Bifați ce schimbați: calculul prețului, cantitatea minimă sau perioada de valabilitate.
- Completați valorile și apăsați **Aplică**.

![Fereastra Aplică formula, cu butonul Aplică încadrat](images/vz006_09_formula_masa.png)

:::{warning}
Un calcul nou îl înlocuiește pe cel vechi. Câmpurile nebifate rămân neschimbate.
:::

## Căutați regulile într-o listă separată

Funcția există dacă firma are instalată opțiunea de vizualizare a liniilor listei.

- Pe lista de prețuri, apăsați **Linii Listă de Prețuri**.

![Regulile listei En-gros, într-o listă separată](images/vz006_10_linii.png)

Puteți căuta după produs și deschide o regulă cu un clic. Grupul **Permite editarea listei de prețuri** dă dreptul de a modifica listele.

## Prețuri de vânzare în altă monedă

Funcția există dacă firma are instalată opțiunea de monedă a prețurilor. De exemplu, țineți contabilitatea în lei și prețurile în euro.

- Deschideți **Setări → Utilizatori & Companii → Companii** și alegeți compania.
- Selectați moneda în câmpul **Price List Currency** și salvați.

![Fișa companiei, cu câmpul Price List Currency încadrat](images/vz006_11_companie.png)

**Preț vânzare** se citește apoi în această monedă, iar **Cost** rămâne în moneda companiei. Odoo convertește la cursul zilei.

:::{important}
Schimbarea monedei nu convertește prețurile existente. De exemplu, 600 de lei devin 600 de euro. Actualizați prețurile după schimbare.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Meniul **Liste de prețuri** nu apare. | Activați opțiunea de la pasul 1. |
| Oferta păstrează prețul de vânzare. | Verificați lista de pe ofertă, cantitatea minimă și perioada regulii. |
| Mai multe reguli se potrivesc. | Odoo preferă regula pe variantă, apoi pe produs, pe categorie și pe toate produsele. |

**Proces:** VZ006
