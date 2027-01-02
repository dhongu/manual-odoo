# Loturi, termene de expirare și trasabilitate

Lotul grupează bunurile care au aceeași proveniență și același termen de expirare. Dacă urmăriți produsele pe loturi, Odoo arată de la cine a venit marfa și la ce clienți a ajuns.

Articolul folosește un exemplu cu vopsea, primită în două loturi cu termene diferite.

## Înainte de a începe

- În **Inventar → Configurare → Setări**, secțiunea **Trasabilitate**, sunt activate opțiunile **Loturi și numere de serie** ① și **Data expirării** ②.
- Ați stabilit ce produse se urmăresc pe loturi. Schimbarea este mai grea după ce produsul are mișcări de stoc.

![Opțiunile de trasabilitate din setările aplicației Inventar](images/lot_01_setari.png)

## 1. Activați urmărirea pe produs

- Deschideți fișa produsului, pagina **Informații generale**.
- La **Urmărește stocul** ①, selectați **Prin loturi**.

![Produsul urmărit prin loturi](images/lot_02_produs.png)

Pentru bunurile care se urmăresc bucată cu bucată, cum sunt echipamentele, selectați urmărirea prin numere de serie unice.

- În pagina **Inventar**, bifați **Data expirării**.
- Completați la **Date** numărul de zile pentru expirare, eliminare și alertă.

![Pagina Inventar a produsului, cu termenele de expirare, eliminare și alertă](images/lot_02b_termene.png)

Data expirării se calculează de la primire. Celelalte date se calculează înapoi de la expirare: în exemplu, lotul se scoate de la vânzare cu 30 de zile înainte.

## 2. Alegeți ordinea de ieșire din stoc

Pentru marfa cu termen, lotul care expiră primul trebuie să plece primul. Regula se stabilește pe categoria produsului, deci se aplică tuturor produselor din ea.

- Deschideți **Inventar → Configurare → Categorii** și selectați categoria.
- La **Strategie îndepărtare forță** ①, selectați **Primul expirat, primul ieșit (FEFO)**.

![Categoria de produse cu strategia Primul expirat, primul ieșit](images/lot_03_categorie.png)

Odoo folosește **Data eliminării** pentru a alege lotul. Ordinea de ieșire nu schimbă metoda de calcul al costului, care are un câmp separat.

## 3. Înregistrați loturile la recepție

- Deschideți recepția și apăsați **Detalii** pe linia produsului.
- Adăugați câte o linie pentru fiecare lot, cu numărul, data expirării și cantitatea lui.
- Salvați fereastra, apoi apăsați **Validează**.

![Recepția a 40 de bucăți, împărțite în două loturi cu termene diferite](images/lot_04_receptie.png)

Copiați numărul lotului și data de pe ambalaj, deoarece după ele veți căuta marfa în cazul unei probleme.

## 4. Livrați din loturi

La confirmarea comenzii, Odoo rezervă loturile după strategia categoriei. În exemplu, clientul cere 18 bucăți, iar Odoo propune întâi lotul care expiră mai devreme.

- Deschideți livrarea și apăsați **Detalii** pe linia produsului.
- Comparați loturile ① și ② cu marfa pregătită.
- Dacă ați luat marfă din alt lot, corectați lotul și cantitatea, apoi apăsați **Salvează**.

![Livrarea a 18 bucăți din două loturi, corectată la 10 și 8 bucăți](images/lot_05_livrare.png)

- Apăsați **Validează**.

:::{important}
Lotul din Odoo trebuie să fie cel livrat. Altfel, raportul de trasabilitate arată alt client decât cel care a primit marfa.
:::

## 5. Urmăriți traseul unui lot

Dacă furnizorul anunță un lot cu probleme, aflați din fișa lotului unde se află marfa.

- Deschideți **Inventar → Produse → Loturi și numere de serie** și selectați lotul.

![Fișa lotului, cu datele lui și cu butoanele spre vânzări, achiziții și transferuri](images/lot_06_fisa.png)

Butoanele **Vânzări**, **Achiziții** și **Transferuri** deschid documentele în care apare lotul. Câmpul **Cantitate în stoc** arată ce a rămas în depozit.

- Apăsați **Trasabilitate** pentru raportul complet, cu data, sursa și destinația fiecărei mișcări.
- Apăsați **Tipăriți** dacă aveți nevoie de raport pe hârtie.

![Raportul de trasabilitate, cu recepția de la furnizor și livrarea către client](images/lot_07_trasab.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Transferul nu se validează, deoarece lipsește numărul de lot. | Apăsați **Detalii** pe linie și completați lotul pentru toată cantitatea. |
| Ați activat loturile pe un produs care are deja stoc. | Stocul vechi nu are lot. Atribuiți un lot printr-o ajustare de inventar. |
| Lotul a trecut de data eliminării. | Separați fizic marfa și înregistrați scoaterea ei din stoc. Odoo nu o scoate singur. |
| Doriți lotul pe avizul tipărit. | În secțiunea **Trasabilitate** din setări, activați **Afișați loturile și numerele de serie pe borderourile de livrare**. |
| Data de expirare a fost introdusă greșit. | Corectați data în fișa lotului. Verificați și data eliminării. |

## Articole conexe

- [Inventariere fizică](inventariere-fizica.md)
- [Comandă de vânzare – livrare integrală](../vanzari/comanda-de-vanzare-livrare-integrala.md)

**Procese:** ST008, ST010
