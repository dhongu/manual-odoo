# Gestionare produse

În Odoo, bunurile și serviciile se definesc ca produse. Câmpurile produsului decid cum vindeți, cumpărați, urmăriți și facturați produsul.

## Înainte de a începe

- Aplicația **Inventar** este instalată. Paginile **Vânzări** și **Achiziții** depind de aplicațiile respective.
- Categoriile de produse sunt create.
- Aveți dreptul de a crea produse.
- Unele câmpuri apar doar cu anumite configurări sau funcții ale firmei.

## 1. Deschideți lista de produse

- Deschideți **Inventar → Produse → Produse**.
- Apăsați **Nou(ă)**.

![Lista de produse din aplicația Inventar](images/prod_01_lista.png)

## 2. Completați datele generale

- Completați numele produsului.
- Bifați **Vânzări** dacă vindeți produsul. Bifați **Achiziții** dacă îl cumpărați.
- Dacă doriți, apăsați pe pictograma camerei și adăugați o imagine.

## 3. Completați pagina Informații generale

La **Tip produs**, selectați una dintre opțiuni:

- **Bunuri**: un obiect material;
- **Serviciu**: o prestare de servicii;
- **Combo**: un pachet din care clientul alege produse.

La **Politică de facturare**, selectați momentul facturării:

- **Cantități comandate**: facturați după confirmarea comenzii;
- **Cantități livrate**: facturați după livrare.

Dacă firma folosește proiecte și pontaj, produsele de tip **Serviciu** au mai multe opțiuni de facturare.

Pentru bunuri, stabiliți cum urmăriți stocul. Bifați **Urmărește stocul**, ca Odoo să țină stocul produsului. Dacă firma folosește loturi sau serii, alegeți lângă bifă:

- **După cantitate**: Odoo ține doar cantitatea;
- **Prin loturi**: urmăriți loturi, de exemplu la medicamente sau alimente;
- **Prin număr serial unic**: fiecare bucată are numărul ei, de exemplu la echipamente.

Fără bifa **Urmărește stocul**, Odoo nu ține stoc pentru produs.

:::{tip}
Întrebați contabilul înainte să lăsați stocul neurmărit la rechizite sau materiale de ambalare.
:::

![Produs nou, cu pagina Informații generale completată](images/prod_02_nou.png)

## 4. Completați prețul, taxele și categoria

- În **Preț vânzare**, introduceți prețul. Unitatea de măsură apare lângă preț, dacă firma folosește unități.
- **Cost** arată costul produsului. La metoda **Preț standard** îl completați manual; la celelalte metode îl actualizează Odoo.
- Verificați **Taxe pe vânzări** și **Taxe de achiziție**. Odoo completează taxele implicite ale firmei.
- Selectați **Categorie**.

Metoda de cost se stabilește pe categorie. Pentru un produs de tip **Serviciu**, selectați taxele cu litera **S**, de exemplu **21% S**. Pentru bunuri, folosiți litera **G**. Cota o stabilește contabilul. Odoo propune implicit taxa pentru bunuri, deci la servicii o schimbați manual.

## 5. Completați codurile

- **Referință** este codul intern al produsului. **Cod de bare** este codul de bare.

Dacă firma folosește codificarea automată, lăsați ambele câmpuri goale. Odoo le completează la salvare din setările categoriei.

- Salvați produsul.

![Produsul salvat, cu referința și codul de bare generate automat](images/prod_03_salvat.png)

Două produse active din aceeași firmă nu pot avea aceeași referință. Odoo afișează un mesaj care începe cu „Referința internă”.

## 6. Completați pagina Prețuri

Pagina **Prețuri** apare dacă firma folosește liste de prețuri.

- Apăsați **Adăugare preț**.
- În fereastra deschisă, selectați **Listă de prețuri**.
- Completați **Cantitate minimă** și **Preț fixat**.
- Apăsați **Salvează & Închide**.

![Fereastra de preț, cu lista de prețuri, cantitatea minimă și prețul fixat](images/prod_07_preturi.png)

Listele de prețuri sunt descrise în capitolul **Vânzări**.

## 7. Completați pagina Achiziții

- Apăsați **Adăugă o linie** și selectați furnizorul.
- În **Cantitate**, introduceți cantitatea minimă pentru acel preț.
- Completați **Preț unitar** și **Termen livrare** (zile de la confirmarea comenzii).
- La **Politică control**, selectați **Pe cantitățile comandate** sau **Pe cantitățile primite**.
- În **Descriere achiziție**, scrieți nota pentru cererile de ofertă.

![Pagina Achiziții, cu un furnizor, politica de control și descrierea](images/prod_04_achizitii.png)

## 8. Completați pagina Inventar

- În **Masă**, introduceți greutatea în kg.
- În **Termen livrare client**, introduceți numărul de zile promis clientului.
- Completați descrierile pentru recepții, transferuri interne și livrări, dacă este cazul.
- Dacă firma folosește Intrastat, completați **Cod SH** și **Originea mărfurilor**. Codul este folosit și la e-Transport.

Dacă firma folosește dimensiunile produsului, completați **Dimensiune** (lungime, lățime, înălțime, în cm). Odoo calculează **Volum** în metri cubi.

:::{important}
Un produs nou pornește cu dimensiunile 1 × 1 × 1 cm. Dacă o dimensiune este 0, Odoo nu recalculează volumul.
:::

![Pagina Inventar, cu masa, dimensiunile și volumul calculat](images/prod_05_inventar.png)

## 9. Completați pagina Contabilitate

- Lăsați **Cont de venituri** și **Cont de cheltuieli** goale. Produsul folosește conturile categoriei. Pentru servicii, alegeți o categorie cu conturi de servicii. Altfel, Odoo poate folosi conturile de mărfuri.

![Pagina Contabilitate a produsului](images/prod_06_contabilitate.png)

## Funcții suplimentare

Codificarea automată, producătorul, listele de produse și protecția istoricului sunt descrise în articolul [Gestionare produse: funcții suplimentare](gestionare-produse-functii-suplimentare.md).

**Proces:** ST001
