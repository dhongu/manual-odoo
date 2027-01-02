# Variante și atribute

Un atribut este o caracteristică a produsului, de exemplu tapițeria sau mărimea. Valorile atributului sunt opțiunile ei. Din combinațiile valorilor, Odoo creează variante de produs, fiecare cu stocul ei.

## Înainte de a începe

- Funcția **Variante** este activată: în setările aplicației **Vânzări**, **Inventar** sau **Achiziții**.
- Aveți dreptul de a configura produse.
- Planificați atributele înainte de a importa sau de a folosi produsele.

## 1. Deschideți lista de atribute

- Deschideți **Inventar → Configurare → Produse → Atribute**.
- Apăsați **Nou(ă)**.

## 2. Definiți atributul

- Completați numele atributului.
- Selectați **Tipul de afișare**, adică modul în care apar valorile:
  - **Radio**: butoane radio, bune pentru puține valori;
  - **Pastile**: etichete care se apasă;
  - **Selectează**: listă derulantă;
  - **Culoare**: mostre de culoare;
  - **Multi-bifă**: mai multe valori deodată, numai cu **Creare variantă** pe **Niciodată**;
  - **Imagine**: o imagine pentru fiecare valoare;
  - **Da/Nu**: un atribut cu două valori fixe, dacă firma folosește această funcție.

## 3. Alegeți crearea variantelor

La **Creare variantă**, selectați:

- **Imediat**: Odoo creează toate combinațiile când adăugați atributul pe produs;
- **Dinamic**: Odoo creează varianta doar când o adăugați într-o comandă de vânzare;
- **Niciodată**: atributul nu creează variante. Valoarea se alege pe comandă și nu are stoc separat.

:::{important}
După ce atributul este folosit pe un produs, nu mai puteți schimba **Creare variantă**.
:::

## 4. Adăugați valorile

- În pagina **Valori atribute**, apăsați **Adăugă o linie** pentru fiecare valoare.
- Dacă o valoare costă în plus, completați **Preț suplimentar implicit**.
- Bifați **Text liber** dacă clientul poate scrie un text la alegerea valorii.
- Trageți liniile pentru a stabili ordinea și salvați.

![Atribut cu trei valori și preț suplimentar pe valoarea Negru](images/var_01_atribut.png)

## 5. Adăugați atributele pe produs

- Deschideți produsul și pagina **Atribute & variante**.
- Apăsați **Adăugă o linie**, selectați atributul și valorile lui.
- Salvați.

Puteți alege doar unele valori ale atributului. Odoo afișează numărul de variante pe butonul **Variante**.

:::{warning}
Dacă adăugați un atribut pe un produs deja folosit, Odoo creează variante noi. Variantele vechi se arhivează, cu stocul lor, sau se șterg dacă nu au fost folosite. Mutați sau inventariați stocul înainte.
:::

![Produs cu două atribute și șase variante](images/var_02_produs_atribute.png)

## 6. Modificați prețul suplimentar și excludeți combinații

- Pe linia atributului, apăsați **Configurare** și deschideți valoarea.
- În **Preț suplimentar**, introduceți diferența de preț pentru acest produs.
- În **Excludeți pentru**, adăugați valorile care nu se combină cu valoarea deschisă.

Odoo nu creează combinațiile excluse și scoate variantele care există deja.

![Valoarea Negru, cu preț suplimentar de 50 lei, exclude mărimea Mic a spătarului](images/var_03_exclude.png)

## 7. Gestionați variantele

- Pe produs, apăsați butonul **Variante**.

Lista arată atributele, prețul, costul și stocul fiecărei variante. Prețul variantei este prețul produsului plus prețurile suplimentare.

![Lista variantelor: cinci variante, cu preț mai mare la tapițeria Negru](images/var_04_variante.png)

- Deschideți varianta din listă.
- Completați **Referință internă**, **Cod de bare** și imaginea variantei.
- Salvați.

![Fișa unei variante, cu valorile atributelor sub nume](images/var_05_varianta.png)

:::{warning}
Un preț introdus manual pe variantă se pierde când modificați prețul produsului sau prețul suplimentar. Pentru diferențe stabile, folosiți prețul suplimentar.
:::

Pentru o variantă care nu se mai vinde, arhivați-o, nu o ștergeți. Astfel păstrați istoricul.

## Recomandări

- Folosiți nume clare și unice pentru atribute: nu și „Culoare”, și „Color”.
- Limitați la 3-4 atribute cu variante pe produs, pentru un număr rezonabil de variante.
- Folosiți coduri de bare diferite pe variante, pentru scanare la recepție și la livrare.

## Glosar

| Termen | Descriere |
|---|---|
| **Atribut** | Caracteristică a produsului cu mai multe valori, de exemplu culoarea. |
| **Valoare** | O opțiune a atributului, de exemplu Gri. |
| **Variantă** | Produsul rezultat dintr-o combinație de valori. |
| **Produs** | Fișa comună a tuturor variantelor, pe care configurați atributele. |

## Reguli și căutare

Grupurile de atribute, atributele Da/Nu, atributele obligatorii și căutarea după valori sunt descrise în [Variante și atribute: reguli și căutare](variante-si-atribute-reguli-si-cautare.md).

**Proces:** ST002
