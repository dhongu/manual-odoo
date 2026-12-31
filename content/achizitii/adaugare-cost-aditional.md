# Adăugare cost adițional

Un cost adițional este un cost legat direct de achiziție, care mărește costul mărfii:

- transport și manipulare;
- asigurare pe transport;
- taxe vamale și alte taxe nerecuperabile.

TVA-ul dedus nu intră în cost. Odoo repartizează suma pe produsele din recepție.

Fluxul folosește aplicațiile **Achiziții**, **Inventar** și **Facturare** (sau **Contabilitate**). Ecranul de costuri adiționale apare numai dacă funcția este instalată la dumneavoastră.

## Înainte de a începe

- Produsele primite au o categorie cu metoda de cost **CMP** sau **FIFO**.
- Creați un produs de tip **Serviciu** pentru fiecare cost, de exemplu „Transport marfă”.
- În fișa produsului de cost, deschideți pagina **Achiziții** și bifați **Este un cost adițional**.
- Selectați **Metodă de divizare implicită**.
- Verificați contul de cheltuială: 624 pentru transport. Pentru alte costuri, contul îl dă contabilul.

| Metoda de divizare | Cum împarte costul |
|---|---|
| **Egal** | În mod egal pe fiecare linie, indiferent de cantitate. |
| **După cantitate** | În funcție de cantitate. |
| **După cost** | În funcție de valoarea produselor. |
| **După masă** | În funcție de greutate. |
| **După volum** | În funcție de volum. |

![Fișa produsului de transport, pagina Achiziții, cu bifa de cost adițional și metoda de divizare](images/ac006_01_produs_cost_aditional.png)

## 1. Creați și confirmați comanda

- Deschideți **Achiziții → Comenzi → Cereri de ofertă** și apăsați **Nou(ă)**.
- Adăugați furnizorul, produsele și cantitățile.
- Apăsați **Confirmă comanda**.

În exemplu, comanda are 10 corpuri de iluminat (1.000 lei) și 40 de cabluri (2.000 lei).

![Cererea de ofertă cu două produse și butonul Confirmă comanda](images/ac006_02_comanda_de_achizitie.png)

## 2. Primiți produsele

- Apăsați **Primire** sau butonul inteligent **Recepție**, apoi **Validează**.

![Recepția pregătită, cu butonul Validează](images/ac006_03_receptie.png)

## 3. Adăugați costul pe factură

- Creați factura din comandă (**Încarcă factură** sau **Creați facturi**).
- Completați **Data facturii**.
- Din meniul de coloane, în dreapta antetului, afișați **Produs** și **Costuri adiționale**.
- Apăsați **Adăugă o linie**, selectați produsul de cost și completați **Preț**, în exemplu 300 lei.
- Verificați că linia costului este bifată în coloana **Costuri adiționale**.
- Apăsați **Confirmă**.

Antetul coloanei poate apărea prescurtat. Puteți adăuga produsul de cost și în comandă, ca linie separată.

![Factura în ciornă cu data, linia de transport, bifa de cost adițional și butonul Confirmă](images/ac006_04_factura_cu_transport.png)

Nota facturii din exemplu: **371** debit 3.000 lei, **624** debit 300 lei, **4426** debit 693 lei și **401** credit 3.993 lei.

## 4. Creați costul adițional

- Pe factură, apăsați **Creați costuri adiționale**.

![Factura confirmată, cu butonul Creați costuri adiționale](images/ac006_05_creati_costuri_aditionale.png)

Odoo completează **Factură furnizor**, costul, contul și **Transferuri** cu recepția comenzii. La unele instalări, **Transferuri** rămâne gol și îl completați manual.

## 5. Alegeți metoda și calculați

- Verificați **Transferuri**: conține recepția corectă.
- Verificați coloana **Metodă separare**. Puteți alege altă metodă decât cea din fișa produsului.
- Apăsați **Calculează**.

![Costul adițional cu transferul, metoda de separare și butonul Calculează](images/ac006_06_cost_aditional.png)

## 6. Verificați repartizarea și validați

- Deschideți pagina **Cont evaluare stoc**.
- Verificați coloana **Costuri adiționale** pentru fiecare produs.
- Apăsați **Validează**.

În exemplu, metoda **După cost** dă 100 lei pentru corpurile de iluminat și 200 lei pentru cabluri. Costul unitar crește de la 100 la 110 lei și de la 50 la 55 lei.

![Repartizarea costului pe produse și butonul Validează](images/ac006_07_repartizare.png)

## 7. Verificați nota contabilă

- Din costul adițional validat, deschideți **Notă contabilă**.

În exemplu, Odoo generează, pentru fiecare produs, **371** debit și **624** credit: 100 lei și 200 lei. Conturile de stoc vin din categoria produsului sau din locație.

Nota mută costul din cheltuieli în valoarea mărfii. Contabilul poate alege altă formă a notei.

![Nota costului adițional, cu 371 debit și 624 credit](images/ac006_08_nota_contabila.png)

## Factură separată numai pentru cost

Transportatorul poate trimite o factură separată.

- Deschideți **Facturare → Furnizori → Facturi**, apăsați **Nou(ă)** și adăugați produsul de cost.
- Apăsați **Confirmă**, apoi **Creați costuri adiționale**.
- Selectați manual recepțiile în **Transferuri**, apoi apăsați **Calculează** și **Validează**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Creați costuri adiționale** nu apare. | Verificați bifa de cost adițional pe linia facturii. |
| **Transferuri** este gol. | Selectați recepțiile manual. Fără ele, costul nu se poate valida. |
| Marfa este vândută parțial sau total. | Partea vândută rămâne cheltuială pe 624 și nu intră în costul mărfii vândute. Întrebați contabilul dacă se mută pe 607. |
| Recepția s-a făcut cu aviz. | Costul adițional se face la fel. |
| Aveți declarație vamală de import (DVI). | Nu folosiți pașii de aici pentru taxa vamală și TVA-ul din vamă. Cereți contabilului procedura pentru DVI. |

În exemplu, din 10 bucăți au rămas 6. Dintr-un cost de 100 lei, Odoo adaugă la stoc 60 lei, iar 40 lei rămân pe 624. Validați costul adițional înainte de a vinde marfa.

**Proces:** AC006
