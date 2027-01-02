# Ambalaje returnabile: pornirea evidenței

Cărucioarele, lăzile și tăvile pleacă odată cu marfa și trebuie să se întoarcă. Acest articol descrie cum pregătiți produsele și cum introduceți situația de la data pornirii.

Odoo ține evidența în două feluri:

- **Cărucioarele** se urmăresc bucată cu bucată, după numărul de serie. Știți la ce adresă este fiecare.
- **Lăzile și tăvile** se numără. Fiecare client are un sold, același pentru toate adresele lui.

## Înainte de a începe

- Aveți drepturi de administrator în aplicația **Inventar**. Pașii 5 și 6 îi poate face și o persoană cu rolul **Birou distribuție**. Pentru pasul 7 aveți nevoie și de drepturi de administrator Odoo.
- Știți ce cărucioare și câte lăzi are fiecare client la data pornirii.
- Pentru cărucioare, **Loturi & Numere seriale** este bifat în **Inventar → Configurare → Setări**.

## 1. Pregătiți lăzile și tăvile

- Deschideți **Inventar → Produse → Produse** și apăsați **Nou(ă)**.
- Completați numele și păstrați tipul **Bunuri**.
- La **Trasabilitate**, selectați **După cantitate**. Dacă nu folosiți numere de serie, activați **Urmărește stocul**.
- Bifați **Ambalaj returnabil**.

![Produsul Ladă plastic 60x40, cu opțiunea Ambalaj returnabil încadrată](images/base_19_ambalaj_returnabil.png)

Creați câte un produs pentru fiecare fel de ladă sau tavă.

## 2. Pregătiți cărucioarele

- Creați produsul ca la pasul 1 și bifați **Ambalaj returnabil**.
- La **Trasabilitate**, selectați **Prin număr serial unic**.
- Introduceți în stoc cărucioarele aflate în depozit, fiecare cu numărul lui de serie.

:::{tip}
Scrieți același număr și pe cărucior, pe o etichetă pe care șoferul o poate citi.
:::

## 3. Alegeți cum porniți soldurile

Pentru fiecare client și ambalaj folosiți o singură cale:

- **Transferurile anterioare**, dacă livrările vechi din Odoo au deja linii cu lăzi și tăvi;
- **Soldul inițial**, dacă țineați evidența în altă parte.

Nu le combinați pentru același sold. Odoo lasă deoparte soldurile care au deja o corecție, ca nimic să nu se numere de două ori.

## 4. Adăugați transferurile anterioare

- Deschideți **Inventar → Operații → Planificare curse → Istoric ambalaje**.
- Apăsați **Adaugă transferurile anterioare**.
- În **Transferuri din data**, completați prima zi care contează. Fără dată, intră toate transferurile.
- Comparați **Sold acum** cu **Sold după**, apoi apăsați **Adaugă la solduri**.

![Fereastra cu transferurile anterioare, cu data și butonul Adaugă la solduri încadrate](images/amb_08_transferuri_anterioare.png)

Rândurile gri au o corecție și nu intră în calcul. Un transfer se adaugă o singură dată, deci puteți deschide fereastra din nou fără risc.

Stocul nu se modifică și nu se facturează nimic.

## 5. Introduceți soldurile inițiale

- În **Istoric ambalaje**, apăsați **Nou(ă)**.
- Completați clientul, ambalajul, cantitatea și **Motiv**, de exemplu „Sold inițial”.
- Salvați și repetați pentru fiecare client și ambalaj.

![Corecție cu soldul inițial: client, ambalaj, cantitate și motiv încadrate](images/amb_07_corectie_sold.png)

Dacă aveți multe solduri, importați-le dintr-un fișier. Nu puneți în fișier coloana **Tip**.

:::{important}
O linie salvată nu se mai modifică și nu se șterge. Dacă ați greșit, adăugați o linie nouă, cu diferența.
:::

## 6. Introduceți cărucioarele aflate la clienți

- Creați numerele de serie ale cărucioarelor care nu sunt în depozit.
- Deschideți **Inventar → Operații → Planificare curse → Corecții cărucioare** și apăsați **Nou(ă)**.
- Completați căruciorul, adresa la care se află și motivul.

![Corecțiile de cărucioare, cu numărul de serie, adresa și motivul](images/amb_09_corectii_carucioare.png)

Corecția spune doar unde este căruciorul. Stocul nu se modifică.

## 7. Stabiliți dacă soldul expiră

Implicit, soldul nu expiră. Activați expirarea doar dacă firma a stabilit cu clienții un termen de returnare.

- Deschideți **Inventar → Configurare → Setări**, secțiunea **Operații**.
- Bifați **Soldul de ambalaje expiră** și completați numărul de luni întregi.
- Apăsați **Salvează**.

![Setarea Soldul de ambalaje expiră, bifată, cu 3 luni întregi](images/amb_01_setare_expirare.png)

Cu 3 luni, ambalajele livrate în ianuarie se pot returna până la sfârșitul lunii aprilie. Ce expiră iese din sold, dar Odoo nu facturează nimic.

Regula de calcul este descrisă în articolul [Soldul de ambalaje și cărucioarele la clienți](soldul-de-ambalaje.md).

## Rezultat

Deschideți **Solduri de ambalaje** și **Cărucioare la clienți**, din același meniu. Comparați câțiva clienți cu evidența veche înainte de prima cursă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Adaugă transferurile anterioare** nu apare | Cereți unui administrator de inventar să facă pasul 4. |
| Bifa **Ambalaj returnabil** nu apare | Setați tipul produsului pe **Bunuri**. |
| „Nu există transferuri anterioare de adăugat.” | Toate sunt deja în istoric sau au o corecție. Nu mai aveți nimic de făcut. |
| „Manual se pot adăuga doar corecții.” | Scoateți coloana **Tip** din fișierul de import. |
| „Scrieți motivul corecției.” | Completați **Motiv**. |
| „… nu este un ambalaj returnabil care se numără.” | Produsul nu are bifa sau este cărucior. Pentru cărucioare folosiți **Corecții cărucioare**. |
| „… nu este un cărucior.” | Alegeți un număr de serie al unui ambalaj returnabil. |

**Proces:** DS003
