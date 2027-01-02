# Comandă de vânzare - livrare cu restanță

Acest articol descrie o vânzare în care stocul ajunge doar pentru o parte din comandă. Clientul primește acum produsele din stoc și primește restul mai târziu. Cantitatea rămasă de livrat se numește restanță.

În exemplu, clientul comandă 10 birouri, iar în stoc sunt 6.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**. Pașii comuni sunt detaliați în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

- Produsul are tipul **Bunuri** și opțiunea **Urmărește stocul** bifată.
- Stocul produsului este mai mic decât cantitatea comandată.
- Produsul are **Politică de facturare** setată pe **Cantități livrate**. Astfel, facturați doar ce ați livrat.

## 1. Creați oferta și verificați stocul

- În aplicația **Vânzări**, apăsați **Nou(ă)**.
- Selectați clientul în câmpul **Client**.
- Apăsați **Adaugă linie**, selectați produsul și completați coloana **Cantitate**.

Dacă stocul nu ajunge, pictograma de grafic de lângă cantitate este roșie.

- Apăsați pictograma. Odoo afișează fereastra **Disponibilitate**, cu **Stoc prognozat** și **Disponibil**.

![Oferta cu 10 birouri și fereastra Disponibilitate, care arată 6 bucăți disponibile](images/vz002_02_disponibilitate_stoc.png)

Pentru detalii despre intrările și ieșirile planificate, apăsați **Vezi prognoza**.

Stocul insuficient nu blochează oferta. Puteți să o trimiteți clientului cu **Trimite**.

## 2. Confirmați comanda

- Apăsați **Confirmă**.

Oferta trece în starea **Comandă de vânzare**. Odoo creează livrarea pentru toată cantitatea comandată și rezervă stocul existent.

## 3. Deschideți livrarea

- Apăsați butonul **Livrare** din partea de sus a comenzii.
- Comparați coloana **Necesar** cu coloana **Cantitate**.

**Necesar** este cantitatea comandată. **Cantitate** este cantitatea rezervată din stoc.

![Livrarea în starea Pregătit, cu Necesar 10, Cantitate 6 și mesajul Nu e disponibil](images/vz002_04_accesare_livrare_produse.png)

Livrarea este în starea **Pregătit**, deoarece o parte din produse se poate livra. Mesajul **Nu e disponibil** arată că restul lipsește.

## 4. Validați livrarea și creați restanța

- Dacă livrați mai puțin decât cantitatea rezervată, modificați coloana **Cantitate**.
- Apăsați **Validează**.

Odoo deschide fereastra **Creați restanță?**, deoarece cantitatea este mai mică decât cea comandată.

![Fereastra Creați restanță, cu butoanele Creați restanță, Fără restanță și Abandonează](images/vz002_05_validare_livrare_cu_restanta.png)

- Apăsați **Creați restanță**.

Celelalte butoane au alt efect:

- **Fără restanță**: Odoo livrează cantitatea introdusă și nu creează a doua livrare. Restul nu se mai livrează.
- **Abandonează**: închide fereastra, iar livrarea rămâne nevalidată.

Comanda are acum două livrări:

- prima, în starea **Efectuat**, cu produsele livrate;
- a doua, în starea **În așteptare**, cu produsele rămase.

Pentru a le vedea, reveniți la comandă și apăsați butonul **Livrare**.

![Lista cu cele două livrări ale comenzii: una Efectuat și una În așteptare](images/vz002_05_doua_livrari.png)

## 5. Facturați cantitatea livrată

- În comandă, apăsați **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

Factura conține doar cantitatea livrată: 6 bucăți din 10.

![Prima factură, în starea Postat, pentru 6 bucăți](images/vz002_06_creare_si_confirmare_factura.png)

## 6. Livrați restanța

Când recepționați produsele lipsă, Odoo le rezervă pentru restanță. Livrarea trece din **În așteptare** în **Pregătit**.

- Deschideți comanda și apăsați butonul **Livrare**.
- Deschideți livrarea din starea **Pregătit**.

Câmpul **Restanță la** arată prima livrare, iar câmpul **Produs disponibil** arată **Disponibil**.

![A doua livrare, în starea Pregătit, cu 4 bucăți și câmpul Restanță la](images/vz002_07_livrare_produse_restante.png)

- Apăsați **Validează**.

Livrarea trece în starea **Efectuat**.

:::{tip}
Restanțele tuturor clienților se văd în aplicația **Inventar**. Pe cardul **Comenzi de livrare**, apăsați **Restanță**.
:::

## 7. Facturați restanța

- În comandă, apăsați din nou **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

A doua factură conține doar cantitatea din restanță: 4 bucăți.

![A doua factură, în starea Postat, pentru cele 4 bucăți rămase](images/vz002_08_creare_si_confirmare_factura.png)

## 8. Verificați nota contabilă

- În fiecare factură, deschideți pagina **Elemente jurnal**.

![Pagina Elemente jurnal a facturii, cu liniile notei contabile](images/vz002_09_verificare_note_contabile.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Stocul este zero la confirmarea comenzii. | Livrarea rămâne **În așteptare**. Recepționați întâi produsele. |
| Produsele sunt în stoc, dar restanța este tot **În așteptare**. | Deschideți livrarea și apăsați **Rezervă**. |
| Clientul renunță la rest înainte de prima livrare. | La validare, apăsați **Fără restanță**. |
| Clientul renunță la rest după ce ați creat restanța. | Deschideți a doua livrare și apăsați **Anulează**. |
| Butonul **Crează factura** nu este evidențiat. | Produsul se facturează pe **Cantități livrate**. Validați întâi livrarea. |
| Produsul se facturează pe **Cantități comandate**. | Puteți factura toată comanda de la confirmare, chiar dacă livrarea este parțială. |
| La validare nu apare fereastra **Creați restanță?**. | Verificați setarea **Creați restanță** din tipul de operație al livrărilor. Valoarea **Întreabă** afișează fereastra. |

**Proces:** VZ002
