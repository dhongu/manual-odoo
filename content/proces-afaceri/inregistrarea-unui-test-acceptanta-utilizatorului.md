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
- În stânga, selectați **Arie** dacă doriți doar un domeniu.
- Verificați coloana **Stadiu test implementator** (1).
- Apăsați pe procesul de testat (2).

Dacă nu vedeți coloana, activați-o din pictograma coloanelor din dreapta tabelului.

![Lista proceselor, cu stadiul testului implementatorului și procesul VZ01](images/uat_01_lista_procese.png)

## 2. Citiți documentația procesului

- Apăsați butonul **Documente** (1).
- Deschideți linkul sau fișierul atașat.

## 3. Porniți testul

- Reveniți la proces și apăsați butonul **Pornire test** (2) din dreapta sus.

![Formularul procesului, cu butoanele Documente și Pornire test](images/uat_02_proces.png)

:::{important}
Apăsați butonul o singură dată. Fiecare apăsare creează un test nou, cu pașii procesului. De exemplu, a doua apăsare creează **Test VZ01 #2**.
:::

Un proces aflat în **Proiectare** are și un buton **Pornire test** în stânga. Acela trece procesul în starea **Test** și nu creează un test.

## 4. Începeți testarea

- Pe testul nou, verificați că **Scop** este **Acceptanță utilizator**.
- Apăsați **Pornire** (1).

![Testul nou, cu butonul Pornire](images/uat_03_test_nou.png)

Testul trece în starea **Pornire**. Dacă **Tester** era gol, Odoo vă trece pe dumneavoastră.

## 5. Parcurgeți pașii și notați rezultatele

Pentru fiecare pas:

- Executați pasul în baza de test.
- Completați **Date utilizate** (1) și **Date rezultate** (2).
- La **Rezultat** (3), selectați **Trecut** sau **Eșuat**.

![Pașii testului, cu două rânduri verzi, unul roșu și progresul de testare](images/uat_04_rezultate.png)

Rândurile trecute apar cu verde, iar cele eșuate cu roșu. **Progres testare** arată procentul de pași trecuți.

Dacă aveți nevoie de lămuriri, folosiți **Trimiteți un mesaj**, din partea de mesaje a testului. Mesajul ajunge la persoanele care urmăresc testul.

## 6. Deschideți o problemă pe pasul eșuat

- Pe rândul eșuat, apăsați pictograma triunghi (1).

![Butonul cu triunghi de pe rândul pasului eșuat](images/uat_05_pas_esuat.png)

- Apăsați **Nou(ă)**.
- Completați titlul problemei.
- Descrieți problema în câmpul **Descriere** (1).
- Apăsați **Trimite** (2).

:::{note}
La salvarea unei probleme noi, Odoo trimite managerului de proiect un e-mail, dacă e-mailul este configurat.
:::

![Problema nouă, cu descrierea completată și butonul Trimite](images/uat_06_problema.png)

Problema trece în starea **Deschis**, iar pasul rămâne **Eșuat**. Echipa internă o rezolvă. Când problema este închisă și pasul nu mai are alte probleme deschise, Odoo îl trece pe **Trecut**.

## 7. Închideți testul

- Verificați că toți pașii sunt **Trecut** și că **Progres testare** (2) este 100 %.
- Apăsați **Efectuat** (1).

![Testul cu toți pașii trecuți, progres 100 % și butonul Efectuat](images/uat_07_efectuat.png)

:::{important}
La 100 % testul nu se închide singur. Trebuie apăsat **Efectuat**.
:::

:::{warning}
**Efectuat** închide testul și când există pași eșuați. Pașii neevaluați devin **Trecut**, iar procesul poate trece în **Gata**. Închideți testul numai după rezolvarea problemelor.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Așteptați date pentru test | Apăsați **Așteaptă**. Din starea de așteptare, reluați testul cu **Reia**. |
| Testul rămâne în **Pornire** | Rezolvați pașii eșuați, apoi apăsați **Efectuat**. |
| Ați creat din greșeală mai multe teste | Lucrați într-unul singur și anunțați administratorul de procese. |
| Vreți să redeschideți un test închis | Apăsați **Ciornă** pe test. |
