# Înregistrarea unui Test Acceptanța Utilizatorului (UAT)

Testul de acceptanță arată că un proces funcționează așa cum aveți nevoie. Parcurgeți pașii procesului și notați rezultatul fiecăruia în aplicația **Proces afaceri**.

Aplicația apare numai dacă funcția de procese de implementare este instalată.

:::{important}
Porniți testul și notați rezultatele în baza de lucru. Executați operațiunile descrise de pași numai în **baza de test**.
:::

## Înainte de a începe

- Aveți un drept de acces la **Proces afaceri**, cel puțin **Utilizator final**.
- Procesul are pașii definiți.
- Implementatorul și-a încheiat testul: **Stadiu test implementator** este **Efectuat**.

## 1. Alegeți procesul

- Deschideți **Proces afaceri → Proces afaceri → Proces afaceri**.
- În stânga, selectați o arie dacă doriți doar un domeniu.
- Verificați coloana **Stadiu test implementator**.
- Apăsați pe procesul de testat.

Dacă nu vedeți coloana, activați-o din pictograma coloanelor din dreapta tabelului.

![Lista proceselor, cu stadiul testului implementatorului și procesul VZ01](images/uat1_lista.png)

## 2. Citiți documentația procesului

- Apăsați butonul **Documente**.
- Deschideți linkul sau fișierul atașat.

## 3. Porniți testul

- Reveniți la proces și apăsați butonul **Pornire test** din dreapta sus.

![Formularul procesului, cu butoanele Documente și Pornire test](images/uat2_proces.png)

:::{warning}
Apăsați butonul o singură dată. Fiecare apăsare creează un test nou, cu pașii procesului.
:::

Un proces aflat în **Proiectare** are și un buton **Pornire test** în stânga. Acela trece procesul în starea **Test** și nu creează un test.

## 4. Începeți testarea

- Pe testul nou, verificați că **Scop** este **Acceptanță utilizator**.
- Apăsați **Pornire**.

![Testul nou, cu butonul Pornire](images/uat3_test_nou.png)

Testul trece în starea **Pornire**. Dacă **Tester** era gol, Odoo vă trece pe dumneavoastră.

## 5. Parcurgeți pașii și notați rezultatele

Pentru fiecare pas:

- Executați pasul în baza de test.
- Completați **Date utilizate** și **Date rezultate**.
- La **Rezultat**, selectați **Trecut** sau **Eșuat**.

![Pașii testului, cu două rânduri verzi, unul roșu și progresul de testare](images/uat4_rezultate.png)

Rândurile trecute apar cu verde, iar cele eșuate cu roșu. **Progres testare** arată procentul de pași trecuți.

Dacă aveți nevoie de lămuriri, folosiți **Trimiteți un mesaj**, din partea de mesaje a testului. Mesajul ajunge la persoanele care urmăresc testul.

## 6. Deschideți o problemă pe pasul eșuat

- Pe rândul eșuat, apăsați pictograma triunghi.

![Butonul cu triunghi de pe rândul pasului eșuat](images/uat5_pas_esuat.png)

- Apăsați **Nou(ă)**.
- Completați titlul problemei.
- Descrieți problema în câmpul **Descriere**.
- Apăsați **Trimite**.

:::{important}
La salvarea unei probleme noi, Odoo trimite un e-mail, dacă serverul de e-mail este configurat.
:::

![Problema nouă, cu descrierea completată și butonul Trimite](images/uat6_problema.png)

Problema trece în starea **Deschis**, iar pasul rămâne **Eșuat**. Echipa internă o rezolvă. Când problema este închisă și pasul nu mai are alte probleme deschise, Odoo îl trece pe **Trecut**.

## 7. Închideți testul

- Verificați că toți pașii sunt **Trecut** și că **Progres testare** este 100 %.
- Apăsați **Efectuat**.

![Testul cu toți pașii trecuți, progres 100 % și butonul Efectuat](images/uat7_efectuat.png)

:::{important}
La 100 % testul nu se închide singur. Trebuie apăsat **Efectuat**.
:::

:::{warning}
**Efectuat** închide testul și când există pași eșuați. Pașii neevaluați devin **Trecut**, iar procesul poate trece în **Gata**. Închideți testul numai după rezolvarea problemelor.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Așteptați date pentru test. | Apăsați **Așteaptă**. Din starea de așteptare, reluați testul cu **Reia**. |
| Ați creat din greșeală mai multe teste. | Lucrați într-unul singur și anunțați administratorul de procese. |
| Vreți să redeschideți un test închis. | Apăsați **Ciornă** pe test. |
