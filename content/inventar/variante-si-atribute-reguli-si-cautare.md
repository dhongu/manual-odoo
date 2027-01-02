# Variante și atribute: reguli și căutare

Acest articol completează articolul [Variante și atribute](variante-si-atribute.md). Fiecare secțiune apare doar dacă firma folosește funcția respectivă. Funcția **Variante** trebuie să fie activată.

## 1. Grupați atributele și limitați valorile

- Deschideți **Vânzări → Configurare → Produse → Grupuri de atribute** și apăsați **Nou(ă)**.
- Completați **Nume** și selectați **Tip**: **Una singură** sau **Mai multe**.
- La **Mai multe**, completați **Minim** și **Maxim**. Valoarea 0 înseamnă fără limită.
- Salvați.
- Pe fiecare atribut, completați câmpul **Grup**.

![Grup de atribute cu minim 1 și maxim 2 valori](images/var_06_grup.png)

Limitele se aplică fiecărui atribut din grup, pe fiecare produs. Odoo refuză salvarea unui produs care nu le respectă, și la import.

## 2. Creați un atribut Da/Nu

- Creați un atribut și selectați **Tipul de afișare** **Da/Nu**.
- Salvați.

Odoo creează singur valorile **Da** și **Nu**. Atributul nu acceptă alte valori, dar le puteți redenumi.

![Atribut Da/Nu cu valorile create automat](images/var_07_da_nu.png)

Pe ofertă, în numele variantei apare doar numele atributului, și doar la valoarea **Da**.

![Ofertă cu două variante: una cu numele atributului, una fără](images/var_13_nume_da_nu.png)

## 3. Cereți atribute pe categorie

- Deschideți **Inventar → Configurare → Produse → Categorii** și deschideți categoria.
- În **Atribute obligatorii**, selectați atributele cerute.
- Salvați.

Subcategoriile moștenesc atributele cerute.

![Categorie cu un atribut obligatoriu și butonul Atribute lipsă](images/var_08_categorie.png)

Administratorul alege în **Vânzări → Configurare → Setări**, la **Atribute obligatorii lipsă**:

- **Avertizare** (implicit): produsul se salvează și arată ce îi lipsește;
- **Blocare**: un produs fără atributele cerute nu se salvează.

![Produs cu avertizarea „Categoria cere atributele”](images/var_09_atribute_lipsa.png)

:::{tip}
Începeți cu **Avertizare**. Treceți pe **Blocare** după ce completați catalogul, altfel importurile de produse sunt refuzate.
:::

Pentru produsele incomplete, deschideți categoria și apăsați **Atribute lipsă**.

![Lista produselor fără atributele obligatorii](images/var_10_lista_lipsa.png)

## 4. Căutați variante după valori

- Pe atribut, bifa **Căutabil** este activă implicit.
- Pe o linie de cerere de ofertă, tastați valorile, de exemplu `gri mare`.

![Atribut cu bifa Căutabil activă](images/var_11_cautabil.png)

![Căutarea „gri mare” pe o cerere de ofertă găsește variantele potrivite](images/var_12_cautare.png)

Fiecare cuvânt trebuie să se regăsească în numele produsului, în referință sau într-o valoare. Un text de peste cinci cuvinte se caută ca în Odoo standard.

Dacă un atribut are valori foarte scurte, de exemplu `I` sau `2`, debifați **Căutabil**.

Pe comanda de vânzare, coloana **Produs** găsește produsul, iar varianta o alegeți apoi în configurator.

## 5. Formați referința variantei din atribute

- Pe atribut, bifați **Folosește în referința variantei** și completați **Cod de referință** pe fiecare valoare.
- Pe produs, în **Atribute & variante**, completați **Rădăcina referinței** sau apăsați **Generează rădăcina**.
- Salvați.

Variantele noi primesc rădăcina urmată de coduri, de exemplu `TL100-RO-M`.

Referințele existente nu se schimbă singure. Apăsați **Recalculează referințele variantelor**, verificați lista și apoi **Aplică la cele bifate**.

:::{important}
Înainte de recalculare verificați importurile și conectorii care caută produsul după referința veche.
:::
