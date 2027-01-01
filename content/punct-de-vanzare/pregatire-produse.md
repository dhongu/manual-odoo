# Pregătirea produselor pentru casă

Un produs se vinde la casă dacă este marcat pentru punctul de vânzare și are preț, taxă și cod de bare.

## Înainte de a începe

- Produsele există în Odoo.
- Aveți dreptul de a modifica produse.
- Ați hotărât ce cod de bare folosiți: cel al producătorului sau unul intern.

## 1. Marcați produsul și verificați prețul

- Deschideți **Punct de vânzare → Produse → Produse** și alegeți produsul.
- Bifați **Punct de vânzare** ①.
- Verificați **Preț vânzare** ② și **Taxe pe vânzări** ③.
- Completați **Referință** ④ și **Cod de bare** ⑤.

![Fișa produsului cu bifa Punct de vânzare, prețul, taxa, referința și codul de bare](images/prod_01_general.png)

La casă, prețul de raft include TVA. Alegeți o taxă cu TVA inclus, ca prețul de pe fișă să fie chiar cel plătit de client.

Dacă produsul are variante, codul de bare se completează pe fiecare variantă.

## 2. Alegeți categoria de la casă

- Creați categoriile în **Punct de vânzare → Configurare → Categorii de produse POS**.
- Pe produs, deschideți fila **Punct de vânzare** și alegeți **Categorie** ①.

![Fila Punct de vânzare a produsului cu categoria Casă și birou](images/prod_02_categorie.png)

Casierul vede categoriile ca butoane colorate și filtrează produsele după ele. Aceste categorii sunt separate de categoriile din contabilitate și stoc.

Bifați **De cântărit** la produsele vândute la kilogram, dacă aveți cântar.

## 3. Tipăriți etichetele

- În lista de produse, selectați produsele ①.
- Apăsați **Acțiuni** ②, apoi **Tipărire Etichete** ③.

![Lista de produse cu două produse selectate și acțiunea Tipărire Etichete](images/prod_03_actiuni.png)

- Completați numărul de copii ① și alegeți formatul ②.
- Alegeți **Listă de prețuri** ③ dacă eticheta arată alt preț decât cel de pe fișă.
- Apăsați **Tipăriți**.

![Fereastra Tipărire Etichete cu numărul de copii, formatul și lista de prețuri](images/prod_04_etichete.png)

## 4. Verificați produsul la casă

- Deschideți punctul de vânzare.
- Scanați codul de bare sau scrieți-l în câmpul de căutare ①.
- Verificați că apare produsul potrivit ② și prețul corect.

![Ecranul de vânzare cu produsul găsit după codul de bare](images/prod_05_test.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul nou nu apare la casă | Apăsați **☰**, apoi **Reîncarcă datele**. Verificați și bifa **Punct de vânzare**. |
| Scanarea nu găsește produsul | Comparați codul de pe etichetă cu cel de pe fișa produsului. |
| Prețul de la casă diferă de etichetă | Verificați taxa, lista de prețuri și retipăriți eticheta. |
| Produsul are ambalaj cu garanție | Vedeți [Garanția SGR](../contabilitate/sgr.md). |

## Articole conexe

- [Prețuri, reduceri și promoții la casă](preturi-casa.md)
- [Bon fiscal din punctul de vânzare](bon-pos.md)

**Proces:** PS004
