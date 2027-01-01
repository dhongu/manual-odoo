# Alimentarea cardurilor de firmă

Un card de firmă cu cont separat se alimentează din contul curent, apoi se folosește pentru plăți. În Odoo, cardul are propriul jurnal și propriul extras, astfel încât vedeți oricând soldul lui.

Mutarea banilor între cele două conturi apare în două extrase. Contul de viramente interne 581 face legătura între ele, fără ca suma să fie înregistrată de două ori.

Articolul se aplică atunci când cardul are cont și extras proprii. Dacă plățile cu cardul ies direct din contul curent, nu aveți nevoie de un jurnal separat.

## Înainte de a începe

- Aveți IBAN-ul contului de card și puteți descărca extrasul lui.
- În **Contabilitate → Configurare → Setări**, opțiunea **Transfer intern** are contul 581001.
- Ați citit [Modele de reconciliere](modele-de-reconciliere.md).

## 1. Creați jurnalul cardului

- Deschideți **Contabilitate → Configurare → Jurnale** și apăsați **Nou(ă)**.
- Introduceți un nume care arată cine folosește cardul, pentru a-l recunoaște ușor în tabloul de bord.
- La **Tip** ①, selectați **Bancă**, apoi completați **Prefix Secvență** ②, de exemplu CRD01.
- Verificați **Cont bancar** ③. Odoo creează un analitic nou al contului 5121.
- Completați **Număr de cont bancar** ④ cu IBAN-ul cardului.
- La **Feed-uri bancare** ⑤, selectați importul manual sau sincronizarea online.

![Jurnalul cardului, cu prefixul, contul bancar propriu și importul manual](images/crd_01_jurnal.png)

Creați câte un jurnal pentru fiecare card cu cont propriu, pentru ca soldurile să nu se amestece.

## 2. Creați modelul pentru alimentare

Modelul este comun ambelor jurnale, deoarece contrapartida este aceeași.

- În tabloul de bord, apăsați ⋮ pe cardul băncii. În grupul **Reconciliere**, selectați **Modele**, apoi apăsați **Nou(ă)**.
- În **Jurnale** ①, selectați contul curent și cardul.
- În **Eticheta** ②, selectați **Conține** și introduceți textul folosit de bancă.
- În **Elemente corespondente** ③, adăugați contul 581001, cu **Procentaj de sold** 100.

![Modelul Alimentare card, pentru ambele jurnale, cu contul 581001](images/crd_02_model.png)

## 3. Înregistrați ieșirea din contul curent

- Importați extrasul contului curent, apoi deschideți tranzacțiile lui în **Potrivire bancă**.
- Pe linia alimentării, apăsați **Alimentare card** ① pentru a o trece pe contul 581.

![Tranzacția de alimentare din contul curent, cu butonul modelului](images/crd_03_buton.png)

Nota este 581 = 5121, pentru suma alimentată.

## 4. Înregistrați extrasul cardului

- Importați extrasul cardului în jurnalul creat la pasul 1 și deschideți tranzacțiile lui.
- Pe linia încasării din contul curent, apăsați același buton, **Alimentare card**.
- Pentru plățile la furnizori, apăsați **Setează partenerul**, apoi reconciliați plata cu factura sau folosiți **Datorat**.
- Pentru comisioanele băncii, apăsați **Setează contul** și selectați 627000.
- Pentru numerarul retras de la bancomat, apăsați **Setează contul** și selectați 542000.

![Extrasul cardului, cu alimentarea, o plată la furnizor, comisionul și retragerea](images/crd_04_card.png)

Nota alimentării pe card este 5121 = 581, pe analiticul cardului.

Numerarul retras este un avans dat angajatului și se justifică prin [decont](decont-de-cheltuieli-din-avans-de-trezorerie-542-si-diurna.md). Editați linia și completați angajatul ca partener, astfel încât să îi puteți urmări soldul.

## 5. Verificați contul 581

- Deschideți **Contabilitate → Examinare → Elemente de jurnal** și căutați contul 581001 ①.
- Comparați totalul debitor cu totalul creditor ②, care trebuie să fie egale.

![Elementele de jurnal pe 581001, cu 1.000 de lei pe debit și pe credit](images/crd_05_sold581.png)

Un sold rămas după înregistrarea ambelor extrase arată că una dintre mișcări lipsește sau a fost pusă pe alt cont.

De regulă, contul 581 nu are sold. El poate rămâne temporar numai pentru bani plecați în ultima zi și intrați pe card în luna următoare. Justificați-l cu extrasul următor, iar la sfârșitul anului întrebați contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Cardul este legat direct de contul curent. | Nu creați jurnal și nu folosiți 581. Plățile apar în extrasul contului curent. |
| Jurnalul cardului folosește deja alt cont, de exemplu 5125. | Nu îl schimbați singur. Întrebați contabilul ce cont păstrați pentru un card cu extras propriu. |
| Suma de pe card este dată angajatului ca avans de decontat. | Se urmărește pe contul 542, pe angajat. Vedeți [Decont cu card de firmă și sold 542](decont-de-cheltuieli-card-de-firma-si-sold-542.md). |
| Plata cu cardul are numai bon fiscal cu CUI. | Vedeți [Înregistrarea plății unui bon fiscal cu CUI](inregistrare-plata-bon-fiscal-cu-cui.md). |
| Alimentarea este în altă monedă decât contul curent. | Cardul în valută folosește un analitic al contului 5124, iar la schimb poate apărea diferență de curs. Verificați nota cu contabilul. |
| Nu găsiți angajatul la **Setează partenerul**. | Deschideți linia pentru editare și selectați partenerul acolo. |

## Articole conexe

- [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md)
- [Decont cu card de firmă și sold 542](decont-de-cheltuieli-card-de-firma-si-sold-542.md)

**Proces:** CB037
