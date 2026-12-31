# Comandă de vânzare - livrare cu restanță

Acest articol descrie o vânzare în care stocul ajunge doar pentru o parte din comandă. Clientul primește acum produsele din stoc și primește restul mai târziu. Cantitatea rămasă de livrat se numește restanță.

În exemplu, clientul comandă 10 birouri, iar în stoc sunt 6.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**. Pașii comuni sunt în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

- Produsul are tipul **Bunuri** și opțiunea **Urmărește stocul** bifată.
- Stocul produsului este mai mic decât cantitatea comandată.
- Produsul are **Politică de facturare** pe **Cantități livrate**. Astfel facturați doar ce ați livrat.

## 1. Creați oferta și verificați stocul

- În aplicația **Vânzări**, apăsați **Nou(ă)** și selectați clientul în câmpul **Client**.
- Apăsați **Adăugați un produs**, selectați produsul și completați **Cantitate**.

Dacă stocul nu ajunge, pictograma de grafic de lângă cantitate este roșie.

- Apăsați pictograma. Odoo afișează fereastra **Disponibilitate**, cu **Stoc prognozat** și **Disponibil**.

![Oferta cu 10 birouri și fereastra Disponibilitate, care arată 6 bucăți disponibile](images/vz002_01_disponibil.png)

Pentru intrările și ieșirile planificate, apăsați **Vezi estimare**. Stocul insuficient nu blochează oferta.

## 2. Confirmați comanda și deschideți livrarea

- Apăsați **Confirmă**. Odoo creează livrarea pentru toată cantitatea și rezervă stocul existent.
- Apăsați butonul **Livrare** din partea de sus a comenzii.
- Comparați coloana **Necesar** cu coloana **Cantitate**.

**Necesar** este cantitatea comandată. **Cantitate** este cantitatea rezervată din stoc.

![Livrarea în starea Pregătit, cu Necesar 10, Cantitate 6 și mesajul Nu e disponibil](images/vz002_02_livrare.png)

Livrarea este **Pregătit**, deoarece o parte din produse se poate livra. **Nu e disponibil** arată că restul lipsește.

## 3. Validați livrarea și creați restanța

- Dacă livrați mai puțin decât cantitatea rezervată, modificați coloana **Cantitate**.
- Apăsați **Validează**. Odoo afișează fereastra **Creați o comandă restantă?**.
- Apăsați **Crearea comenzii restante**.

![Fereastra Creați o comandă restantă, cu butonul Crearea comenzii restante încadrat](images/vz002_03_restanta.png)

Celelalte butoane au alt efect:

- **Fără comandă restantă**: Odoo livrează cantitatea introdusă și nu creează a doua livrare. Restul nu se mai livrează.
- **Abandonează**: închide fereastra, iar livrarea rămâne nevalidată.

Comanda are acum două livrări:

- prima, în starea **Efectuat**, cu produsele livrate;
- a doua, în starea **În așteptare**, cu produsele rămase.

Pentru a le vedea, reveniți la comandă și apăsați **Livrare**.

![Lista cu cele două livrări ale comenzii: una Efectuat și una În așteptare](images/vz002_04_doua.png)

## 4. Facturați cantitatea livrată

- În comandă, apăsați **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

Factura conține doar cantitatea livrată: 6 bucăți din 10.

![Prima factură, în starea Postat, pentru 6 bucăți](images/vz002_05_factura1.png)

## 5. Livrați restanța

Când produsele lipsă intră în stoc, Odoo le rezervă pentru restanță. Livrarea trece din **În așteptare** în **Pregătit**.

- Deschideți comanda și apăsați **Livrare**.
- Deschideți livrarea din starea **Pregătit**.

Câmpul **Restanță la** arată prima livrare.

![A doua livrare, în starea Pregătit, cu câmpul Restanță la și butonul Validează încadrate](images/vz002_06_restanta_gata.png)

- Apăsați **Validează**. Livrarea trece în starea **Efectuat**.

## 6. Facturați restanța

- În comandă, apăsați din nou **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

A doua factură conține doar cantitatea din restanță: 4 bucăți.

![A doua factură, în starea Postat, pentru cele 4 bucăți rămase](images/vz002_07_factura2.png)

## 7. Verificați nota contabilă

- În fiecare factură, deschideți pagina **Elemente jurnal**.

![Pagina Elemente jurnal a celei de-a doua facturi, cu liniile notei încadrate](images/vz002_08_nota.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Stocul este zero la confirmarea comenzii. | Livrarea rămâne **În așteptare**. Recepționați întâi produsele. |
| Produsele sunt în stoc, dar restanța este tot **În așteptare**. | Deschideți livrarea și apăsați **Verifică disponibilitatea**. |
| Clientul renunță la rest înainte de prima livrare. | La validare, apăsați **Fără comandă restantă**. |
| Clientul renunță la rest după ce ați creat restanța. | Deschideți a doua livrare și apăsați **Anulează**. |
| Butonul **Crează factura** nu este evidențiat. | Produsul se facturează pe **Cantități livrate**. Validați întâi livrarea. |
| Produsul se facturează pe **Cantități comandate**. | Puteți factura toată comanda de la confirmare, chiar dacă livrarea este parțială. |
| La validare nu apare fereastra de restanță. | În **Inventar → Configurare → Tipuri operații**, verificați **Crearea comenzii restante**: **Întreabă** afișează fereastra. |

**Proces:** VZ002
