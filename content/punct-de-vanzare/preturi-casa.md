# Prețuri, reduceri și promoții la casă

La casă, prețul vine de pe fișa produsului, dintr-o listă de prețuri sau dintr-o promoție aplicată automat. Casierul poate da și o reducere pe linie, dar numai dacă îi permiteți în setări.

## Înainte de a începe

- Produsele sunt pregătite pentru casă (vedeți [Pregătirea produselor pentru casă](pregatire-produse.md)).
- Ați stabilit cine poate da reduceri și cât de mari, deoarece setările se fac pe baza acestei decizii.

## 1. Stabiliți ce se permite la casă

- Deschideți **Punct de vânzare → Configurare → Setări** și alegeți punctul de vânzare pe care îl configurați.
- În secțiunea **Prețuri**, bifați **Liste de prețuri flexibile** ① dacă folosiți mai multe liste la aceeași casă.
- La **Disponibil** ②, adăugați listele pe care le poate alege casierul, iar la **Implicit**, lista folosită în mod obișnuit.
- Bifați **Reduceri de linie** ③ dacă permiteți reduceri date de casier.
- Bifați **Control preț** ④ dacă vreți ca numai responsabilii să poată schimba prețul.
- Apăsați **Salvează** pentru a păstra setările.

![Secțiunea Prețuri cu listele disponibile, reducerile de linie și controlul prețului](images/pr_01_setari.png)

Când **Control preț** este activ, butonul **Preț** apare blocat pentru casieri. Dacă bifați și **Inclusiv managerii**, nici responsabilii nu mai pot schimba prețul.

:::{warning}
Odoo nu limitează procentul reducerii de linie. Dacă aveți o limită, comunicați-o casierilor și verificați zilnic reducerile. Angajații cu rolul **Restricționat** nu pot da reduceri.
:::

## 2. Creați o listă de prețuri

O listă de prețuri păstrează condițiile unui grup de clienți, de exemplu reducerea pentru clienții fideli.

- Deschideți **Punct de vânzare → Produse → Liste de prețuri** și apăsați **Nou(ă)**.
- Completați denumirea ① așa cum vreți să o vadă casierul.
- Adăugați o regulă ②, de exemplu 10% reducere la toate produsele.

![Lista de prețuri Clienți fideli cu o reducere de 10% la toate produsele](images/pr_05_lista.png)

Tipurile de reguli sunt explicate în [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md).

## 3. Creați o promoție

O promoție se aplică singură atunci când comanda îndeplinește condiția, deci casierul nu trebuie să o țină minte.

- Deschideți **Punct de vânzare → Produse → Reducere și loialitate** și apăsați **Nou(ă)**.
- Completați denumirea ① și alegeți tipul programului ②.
- Adăugați condiția ③, de exemplu o valoare minimă de 100 de lei, și recompensa ④, de exemplu 5% reducere la comandă.
- Deschideți fila **Setări** ⑤ și verificați că este bifat **Punct de vânzare**, altfel promoția nu ajunge la casă.

![Programul Reducere 5% peste 100 lei cu condiția și recompensa](images/pr_06_program.png)

Completați perioada la **Date de disponibilitate**, ca promoția să se oprească singură. Cardurile cadou se creează din **Punct de vânzare → Produse → Carduri cadou și portofel electronic**.

:::{important}
Dacă vindeți ambalaje SGR, nu folosiți reduceri la toate produsele sau la toată comanda. Alegeți categorii fără articolul SGR, deoarece garanția nu se reduce.
:::

## 4. Schimbați lista de prețuri pe o comandă

- La casă, apăsați **⋮**, apoi butonul care poartă numele listei curente.
- Alegeți lista potrivită clientului ①, iar Odoo recalculează prețurile de pe comandă.

![Fereastra Selectați lista de prețuri, cu lista Clienți fideli](images/pr_02_lista.png)

Dacă lista este trecută pe fișa clientului, nu mai trebuie să o alegeți: ea se aplică odată cu alegerea clientului.

## 5. Dați o reducere pe linie

- Selectați produsul de pe comandă la care dați reducerea.
- Pe tastatura care apare sub comandă, apăsați **%** ① și introduceți procentul.
- Verificați reducerea afișată pe linie ② și totalul, înainte de a trece la plată.

![Comanda cu o reducere de 5% pe linia agendei](images/pr_03_reducere.png)

Pentru o reducere la toată comanda, administratorul bifează **Reduceri globale** în setările punctului de vânzare. Nu o folosiți pe comenzile cu garanție SGR.

## 6. Verificați promoția

Probați promoția la casă înainte de a o anunța clienților.

- Adăugați produse până când comanda ajunge la valoarea cerută de promoție.
- Verificați că Odoo a adăugat singur linia de reducere ①.

![Comanda peste 100 de lei, cu linia de reducere de 5% adăugată automat](images/pr_04_promotie.png)

Dacă promoția cere un cod, apăsați **⋮**, apoi **Introduceți codul**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Promoția nu apare la casă | Verificați în program bifa **Punct de vânzare**, perioada și condiția, apoi apăsați **☰** și **Reîncarcă datele** la casă. |
| Comanda are și garanție SGR | Garanția trebuie să rămână întreagă, dar Odoo nu o protejează. Creați promoțiile și regulile de preț fără articolul SGR și nu dați reducere pe linia lui (vedeți [Garanția SGR](../contabilitate/sgr.md)). |
| Clientul returnează un produs cu reducere | Faceți returul din comanda inițială, pentru ca Odoo să restituie prețul plătit, nu cel de pe fișă. |
| Reducerea trebuie anulată | Selectați linia, apăsați **%** și introduceți 0. |

## Articole conexe

- [Configurare liste de preț](../vanzari/configurare-liste-de-pret.md)
- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Rapoartele punctului de vânzare](rapoarte-pos.md)

**Proces:** PS011
