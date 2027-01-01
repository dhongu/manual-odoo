# Pregătirea produselor pentru casă

Un produs apare la casă numai dacă este marcat pentru punctul de vânzare. Prețul, taxa și codul de bare de pe fișa lui ajung direct pe bon, de aceea merită verificate înainte de prima vânzare.

## Înainte de a începe

- Produsele există în Odoo și aveți dreptul de a le modifica.
- Ați hotărât ce cod de bare folosiți: cel tipărit de producător pe ambalaj sau unul intern, pentru produsele fără cod.

## 1. Marcați produsul și verificați prețul

- Deschideți **Punct de vânzare → Produse → Produse** și alegeți produsul pe care vreți să îl vindeți la casă.
- Bifați **Punct de vânzare** ①, apoi verificați **Preț vânzare** ② și **Taxe pe vânzări** ③.
- Completați **Referință** ④ cu codul intern și **Cod de bare** ⑤ cu numărul citit de scaner.

![Fișa produsului cu bifa Punct de vânzare, prețul, taxa, referința și codul de bare](images/prod_01_general.png)

În magazin, prețul de raft include TVA. Alegeți o taxă cu TVA inclus, astfel încât prețul de pe fișă să fie exact cel plătit de client.

Dacă produsul are variante, de exemplu mărimi sau culori, completați codul de bare pe fiecare variantă în parte.

## 2. Alegeți categoria de la casă

Categoriile apar la casă ca butoane colorate, cu care casierul filtrează produsele. Ele sunt separate de categoriile folosite în contabilitate și în stoc.

- Creați categoriile în **Punct de vânzare → Configurare → Categorii de produse POS**, de exemplu câte una pentru fiecare raion.
- Pe fișa produsului, deschideți fila **Punct de vânzare** și alegeți **Categorie** ①.

![Fila Punct de vânzare a produsului cu categoria Casă și birou](images/prod_02_categorie.png)

Pentru produsele vândute la kilogram, bifați și **De cântărit**, dacă aveți un cântar la casă.

## 3. Tipăriți etichetele

- În lista de produse, selectați produsele ① pentru care vreți etichete.
- Apăsați **Acțiuni** ②, apoi **Tipărire Etichete** ③.

![Lista de produse cu două produse selectate și acțiunea Tipărire Etichete](images/prod_03_actiuni.png)

- Completați numărul de copii pentru fiecare produs ① și alegeți formatul potrivit hârtiei din imprimantă ②.
- Dacă eticheta trebuie să arate alt preț decât cel de pe fișă, alegeți o listă la **Listă de prețuri** ③.
- Apăsați **Tipăriți** pentru a obține etichetele.

![Fereastra Tipărire Etichete cu numărul de copii, formatul și lista de prețuri](images/prod_04_etichete.png)

## 4. Verificați produsul la casă

Înainte de a pune produsele pe raft, probați câteva dintre ele cu scanerul de la casă.

- Deschideți punctul de vânzare și scanați codul de bare. Dacă nu aveți scaner, scrieți codul în câmpul de căutare ①.
- Verificați că apare produsul potrivit ② și că prețul este cel de pe etichetă.

![Ecranul de vânzare cu produsul găsit după codul de bare](images/prod_05_test.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul nou nu apare la casă | Verificați bifa **Punct de vânzare** de pe fișă, apoi apăsați **☰** și **Reîncarcă datele** la casă. |
| Scanarea nu găsește produsul | Comparați codul tipărit pe etichetă cu cel de pe fișa produsului și corectați-l unde diferă. |
| Prețul de la casă diferă de etichetă | Verificați taxa și lista de prețuri folosită la casă, apoi retipăriți eticheta. |
| Produsul are ambalaj cu garanție | Adăugați și linia de garanție, ca în [Garanția SGR](../contabilitate/sgr.md). |

## Articole conexe

- [Prețuri, reduceri și promoții la casă](preturi-casa.md)
- [Bon fiscal din punctul de vânzare](bon-pos.md)

**Proces:** PS004
