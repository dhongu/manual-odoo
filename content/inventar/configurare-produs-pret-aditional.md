# Configurare produs preț adițional

Un cost adițional este o cheltuială legată direct de achiziție, care intră în valoarea mărfii. Exemple: transportul, asigurarea pe transport sau taxele vamale. TVA-ul dedus nu intră în cost. Odoo repartizează această cheltuială pe produsele recepționate.

Dacă un cost apare des, creați pentru el un produs de cost adițional. Apoi îl adăugați ca linie în cererea de ofertă sau în factura furnizor.

## Înainte de a începe

- Aplicațiile **Inventar**, **Achiziții** și **Contabilitate** sunt instalate.
- În **Inventar → Configurare → Setări**, secțiunea **Evaluare**, opțiunea **Costuri adiționale** este selectată.
- Categoria mărfurilor are **Metodă de cost** setată pe **Cost mediu ponderat (CMP)** sau pe **Primul intrat primul ieșit (FIFO)**, altfel costul nu modifică valoarea produselor.
- Configurarea produsului o face un utilizator cu drept de administrare a produselor.

![Setările aplicației Inventar, cu opțiunea Costuri adiționale selectată](images/st011_01_setare_costuri_aditionale.png)

## 1. Deschideți lista de produse

- Deschideți aplicația **Inventar**.
- Deschideți meniul **Produse → Produse**.
- Apăsați **Nou(ă)**.

![Lista de produse, cu butonul Nou(ă) încadrat](images/st011_02_lista_produse.png)

## 2. Completați datele produsului

- Completați denumirea, de exemplu **Transport marfă (cost adițional)**.
- La **Tip produs**, selectați **Service**.
- Verificați **Politică de facturare**, care contează dacă revindeți serviciul clientului.
- Selectați **Categorie**, care stabilește contul de cheltuială al costului.

![Produs nou cu denumirea, tipul Service, politica de facturare și categoria încadrate](images/st011_03_tip_produs.png)

În exemplu, categoria **Transport** are contul de cheltuială **624**. Stabiliți contul fiecărui cost cu contabilul.

## 3. Marcați produsul ca cost adițional

- Deschideți pagina **Achiziții**.
- În zona **Facturi Furnizor**, selectați **Este un cost adițional**.
- Selectați **Metodă de divizare implicită**.

![Pagina Achiziții, cu bifa Este un cost adițional și lista metodelor de divizare](images/st011_04_cost_aditional_metoda.png)

| Metodă | Cum se repartizează costul |
|---|---|
| **Egal** | În părți egale pe liniile recepției, indiferent de cantitate. |
| **După cantitate** | Proporțional cu cantitatea fiecărei linii. |
| **După cost** | Proporțional cu valoarea fiecărei linii din recepție. |
| **După masă** | Proporțional cu greutatea produselor. |
| **După volum** | Proporțional cu volumul produselor. |

Pentru **După masă** și **După volum**, completați greutatea sau volumul în fișele mărfurilor. Dacă toate sunt zero, Odoo împarte costul în părți egale.

Câmpul **Aplică pe** este opțional. Lăsați-l gol, ca să repartizați costul pe toate produsele din recepție. Completați-l, ca să limitați costul la anumite produse.

## 4. Salvați produsul

- Apăsați pictograma de salvare, sus, lângă numele produsului.

![Produsul completat, cu pictograma de salvare încadrată](images/st011_05_salvare.png)

## 5. Verificați produsul pe o factură

- Comandați marfa și transportul, apoi recepționați marfa.
- Creați factura furnizor, cu linia de transport, și apăsați **Confirmă**.
- Apăsați **Creați costuri adiționale**.

![Factura furnizor cu linia de transport și butonul Creați costuri adiționale](images/st011_06_factura_buton.png)

Odoo creează un document de cost adițional, cu recepția comenzii și costul din factură.

- Apăsați **Calculează** și deschideți pagina **Cont evaluare stoc**.
- Verificați repartizarea, apoi apăsați **Validează**.

![Documentul de cost adițional, cu repartizarea pe produse și butonul Validează](images/st011_07_repartizare.png)

În exemplu, 300 lei de transport se împart după cantitate: 100 lei pentru 10 monitoare și 200 lei pentru 20 de tastaturi. Costul unui monitor crește de la 500 la 510 lei.

Dacă categoria are **Evaluare stocuri** setată pe **Perpetuă (la facturare)**, Odoo generează nota contabilă: **371 Mărfuri** pe debit și contul costului pe credit, în exemplu **624**. Nota mută costul din cheltuieli în valoarea mărfii. Contabilul poate alege altă formă a notei.

![Nota contabilă a costului adițional: debit 371, credit 624](images/st011_08_nota_cost.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Creați costuri adiționale** nu apare. | Verificați bifa **Este un cost adițional** în fișa produsului. Verificați drepturile de administrator de stoc și de facturare. |
| Factura nu vine dintr-o comandă de achiziție. | Completați manual câmpul **Transferuri** pe documentul de cost adițional. |
| **Evaluare stocuri** este **Periodic (la închidere)**. | Odoo nu generează nota contabilă la validare. Stabiliți cu contabilul înregistrarea de închidere. |
| Ați greșit un cost deja validat. | Documentul validat nu se anulează. Creați un cost adițional cu valoare negativă. Dacă marfa a fost vândută între timp, întrebați întâi contabilul. |
| Marfa este vândută parțial sau total. | Partea vândută rămâne cheltuială pe **624**. Întrebați contabilul dacă se mută pe **607**. Validați costul înainte de vânzare. |
| Aveți declarație vamală de import (DVI). | Nu folosiți pașii de aici pentru taxa vamală și TVA-ul din vamă. Cereți contabilului procedura. |
| Aveți nevoie de fluxul complet al costului. | Vedeți articolul [Adăugare cost adițional](../achizitii/adaugare-cost-aditional.md), din capitolul Achiziții. |

**Proces:** ST011
