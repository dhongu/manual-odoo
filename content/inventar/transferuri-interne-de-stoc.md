# Transferuri interne de stoc

Un transfer intern mută produse dintr-o locație de stoc în alta, în aceeași firmă. Folosiți-l ca Odoo să știe unde se află marfa și să păstreze istoricul mutărilor.

## Înainte de a începe

- În **Inventar → Configurare → Setări**, opțiunea **Locații de stocare** este selectată.
- Cele două locații există. Le găsiți la **Inventar → Configurare → Locații**.
- Produsele au stoc în locația sursă.

În exemplu, mutați 10 organizatoare de cabluri și 5 suporturi de monitor de pe **Raft A** pe **Raft B**.

## 1. Deschideți transferurile interne

- Deschideți aplicația **Inventar**.
- Deschideți **Operații → Transferuri → Intern**.

![Meniul Operații al aplicației Inventar, cu opțiunea Intern în grupul Transferuri](images/ti_01_meniu_intern.png)

Odoo afișează lista **Transferuri interne**.

## 2. Completați transferul

- Apăsați **Nou(ă)**.
- În **Locația sursă**, selectați locația din care pleacă marfa.
- În **Locația destinație**, selectați locația în care ajunge marfa.
- În pagina **Operații**, apăsați **Adaugă un produs**.
- Selectați produsul și completați cantitatea în coloana **Necesar**.
- Repetați pentru fiecare produs, apoi salvați.

![Transfer în starea Ciornă, de pe Raft A pe Raft B, cu două produse disponibile](images/ti_02_transfer_ciorna.png)

Transferul este în starea **Ciornă** și primește un număr, de exemplu WH/INT/00001.

## 3. Marcați transferul ca de făcut

- Apăsați **Marchează ca de făcut**.

Odoo rezervă marfa din locația sursă. Dacă marfa este disponibilă, transferul trece în starea **Pregătit** și afișează coloana **Cantitate**.

![Transfer în starea Pregătit, cu butoanele Validează și Tipărește](images/ti_03_transfer_pregatit.png)

Dacă în locația sursă nu este nimic disponibil, transferul rămâne în starea **În așteptare**. După ce aduceți marfa, apăsați **Rezervă**.

## 4. Validați transferul

- Mutați fizic marfa.
- Verificați coloana **Cantitate**.
- Apăsați **Validează**.

![Transfer în starea Efectuat, cu data efectivă și butonul Retur](images/ti_04_transfer_efectuat.png)

Transferul trece în starea **Efectuat**. Stocul din locația sursă scade, iar stocul din locația destinație crește cu aceeași cantitate.

Un transfer între două locații ale aceleiași gestiuni schimbă numai locul mărfii, nu și valoarea stocului. Dacă firma ține stocul pe gestiuni cu conturi diferite, Odoo poate crea o notă contabilă la validare. La fel se întâmplă la magazinele cu evidență la preț de vânzare. Întrebați contabilul înainte de primul transfer între gestiuni.

Între gestiuni aflate la adrese diferite, marfa circulă cu aviz de însoțire, cu mențiunea „Fără factură”.

## 5. Tipăriți documentul

- Pe transferul validat, apăsați **Tipărește**.

![Documentul tipărit Mișcare internă, cu produsele, cantitățile comandate și cantitățile livrate](images/ti_05_document_tiparit.png)

Documentul standard se numește **Mișcare internă**. El arată produsele și cantitățile, fără prețuri.

Pe un transfer în starea **Pregătit**, butonul **Tipărește** generează lista de operații pentru cel care ia marfa din raft.

Dacă firma folosește rapoartele românești de gestiune, butonul **Tipărește** generează documentul românesc de transfer intern. Acest document are și coloane de preț.

## Cazuri speciale

### Nu aveți toată cantitatea

Dacă este disponibilă doar o parte din cantitate, transferul apare **Pregătit**, cu butonul **Rezervă**. La validare, Odoo afișează fereastra **Creați restanță?**.

- Apăsați **Creați restanță** dacă mutați restul mai târziu.
- Apăsați **Fără restanță** dacă renunțați la rest.
- Apăsați **Abandonează** dacă vreți să verificați întâi cantitatea.

![Fereastra Creați restanță, cu cele trei butoane](images/ti_06_restanta.png)

### Alte situații

| Situație | Ce faceți |
|---|---|
| Apare mesajul **Alertă de probleme de transfer! Validarea unui transfer de cantitate zero?** | Nicio cantitate nu este rezervată sau completată. Verificați stocul din locația sursă. |
| Nu vedeți câmpurile **Locația sursă** și **Locația destinație**. | Selectați opțiunea **Locații de stocare** în setările de inventar. |
| Trebuie să mutați marfa înapoi. | Pe transferul validat, apăsați **Retur**. |

**Proces:** ST004
