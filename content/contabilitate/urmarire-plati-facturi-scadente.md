# Urmărire plăți facturi scadente

Aici vedeți ce facturi sunt neîncasate, trimiteți mementouri clienților și le transmiteți extrasul de cont.

## Înainte de a începe

- Aveți drepturi de facturare. Pentru niveluri, aveți drepturi de administrator de contabilitate.
- Pentru trimitere, clientul are adresă de e-mail și firma are un server de e-mail configurat.
- Facturile sunt validate, iar plățile sunt reconciliate. Vedeți [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md).

## 1. Vedeți restanțele

- Deschideți **Contabilitate → Raportare → Rapoarte partener → Restanțe încasări**.
- Apăsați **Parteneri** pentru a filtra un client.

![Restanțele unui client, pe intervale de zile](images/urm_10_restante.png)

Coloana **La zi** arată sumele nescadente. Celelalte coloane arată vechimea restanței.

## 2. Deschideți pozițiile clientului

Dacă firma folosește urmărirea după sumele rămase, aveți butoanele și coloanele de mai jos. Altfel, butonul **Urmărire** se numește **Scadent**, iar coloanele diferă.

- Deschideți clientul din **Contabilitate → Clienți → Clienți**.
- Apăsați **Urmărire**.

![Butoanele de sume de pe fișa clientului](images/urm_05_butoane_partener.png)

![Raportul de urmărire: valoare inițială, sumă stinsă și rest](images/urm_08_pozitii.png)

- **Valoare inițială** este suma documentului.
- **Stins / aplicat** cuprinde plățile și notele de credit aplicate.
- **Rest** este suma neîncasată.

Pozițiile apar în grupele **Depășit** și **Nescadent**.

Pentru o factură contestată, activați **Fără urmărire**. La următoarea deschidere, factura nu mai apare în raport și nici în suma de pe butonul **Urmărire**. Creanța rămâne în **Restanțe încasări**.

Ca să reluați urmărirea facturii, dezactivați **Fără urmărire** din extrasul de client (pasul 8).

## 3. Trimiteți situația din raport

- În raportul de urmărire, apăsați **Trimite**.
- Verificați **Destinatari**, **Subiect**, textul și fișierul atașat.
- Apăsați **Printează și trimite**. Pentru renunțare, apăsați **Anulează**.

![Fereastra de trimitere a raportului de urmărire](images/urm_09_trimite.png)

Pentru PDF fără trimitere, apăsați **PDF**.

## 4. Trimiteți un memento de pe client

- Deschideți clientul, pagina **Contabilitate**, secțiunea **Urmăriri facturi**.
- La **Memento-uri**, apăsați **Trimite**.

![Secțiunea Urmăriri facturi, cu starea, linkul Trimite și opțiunea Manual](images/urm_04_partener.png)

- Bifați **Email**, **SMS** sau **Tipăriți**. SMS-ul și scrisoarea prin poștă se trimit contra cost.
- Selectați **Șablon conținut** și citiți tot textul.
- Verificați **Atașează facturi**, apoi apăsați **Trimite**.

![Fereastra mementoului, cu destinatarul, textul și butonul Trimite](images/urm_07_memento.png)

Suma din mesaj este tot restul scadent al clientului.

:::{important}
Șablonul standard cere plata în 8 zile. Dacă ați convenit alt termen, corectați textul înainte de trimitere.
:::

## 5. Configurați nivelurile

- Deschideți **Contabilitate → Configurare → Facturare → Niveluri de urmărire**.
- Deschideți un nivel sau apăsați **Nou(ă)**.

![Lista nivelurilor de urmărire, cu coloana Automat](images/urm_02_niveluri.png)

- La **Amintește**, completați numărul de zile după scadență.
- În pagina **Notificare**, selectați **Email** sau **SMS** și selectați șablonul.
- Bifați **Automat** doar dacă Odoo trebuie să trimită singur mementoul.
- În pagina **Activitate**, puteți programa o sarcină pentru un coleg.

![Formularul unui nivel, cu opțiunile Automat și Atașează facturi](images/urm_03_nivel.png)

Nivelurile la 15 și 30 de zile există deja și nu sunt automate.

:::{important}
Pentru un nivel **Automat**, Odoo trimite zilnic mementourile, fără să vă mai întrebe. Verificați întâi șabloanele și restanțele.
:::

Odoo începe cu cel mai mic nivel, și pentru facturile deja restante.

## 6. Activați reamintirea înainte de scadență

Opțiunea apare doar dacă funcția este instalată la firma dumneavoastră.

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Facturi clienți**.
- Selectați **Reamintire înainte de scadență** și apăsați **Salvează**.

![Setarea Reamintire înainte de scadență și linkul către niveluri](images/urm_01_setari.png)

Odoo creează un nivel cu -1 zile, cu e-mail și SMS. Nivelul este deja **Automat**.

:::{warning}
Un client cu restanțe vechi poate primi întâi textul „înainte de scadență”. Trimiteți manual mementourile vechi înainte să activați opțiunea.
:::

## 7. Procesați mai mulți clienți odată

- În **Contabilitate → Clienți → Clienți**, treceți la vizualizarea listă.
- Aplicați filtrul **Necesită urmărire** și selectați clienții.
- Apăsați **Acțiuni → Procesează urmăririle**.

![Lista clienților, cu acțiunea Procesează urmăririle](images/urm_06_lista_clienti.png)

:::{warning}
Trimiterea pornește imediat, fără previzualizare. Se aplică și nivelurilor care nu sunt automate și clienților setați pe **Manual**.
:::

Pe client, în secțiunea **Urmăriri facturi**:

- La **Memento-uri**, selectați **Manual** pentru a opri trimiterea automată.
- Completați **Următoarea reamintire** pentru a amâna mementoul până la acea dată.
- Selectați **Responsabil** pentru activități.

## 8. Trimiteți extrasul de client

Extrasul arată mișcările dintr-o perioadă, nu doar facturile neîncasate.

- În lista de clienți, selectați clientul.
- Apăsați **Acțiuni → Deschideți extrasele de client**.
- Apăsați perioada din bara de sus și selectați luna, trimestrul sau anul. Odoo propune anul curent.

![Extrasul de client pe un an](images/urm_11_extras.png)

- Apăsați **Trimite**, verificați fereastra, apoi **Printează și trimite**.

![Fereastra de trimitere a extrasului](images/urm_12_trimite_extras.png)

Extrasul trimis nu înlocuiește confirmarea soldului. Pentru inventariere, cereți clientului un răspuns scris.

## Rezultat

Știți ce sume sunt restante. Clientul primește mementoul sau extrasul, cu documentul atașat.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Urmărire** arată mai mult decât restanța | Suma include și facturile nescadente. |
| Clientul nu are e-mail | Completați adresa pe client, apoi reluați trimiterea. |
| Vreți toți clienții cu facturi scadente | În lista de clienți, folosiți filtrul **Facturi restante ale clienților**. |
| Clientul are restanțe, dar nu apare la **Necesită urmărire** | Verificați **Următoarea reamintire** și **Fără urmărire**. Scadența poate fi depășită cu mai puține zile decât cere primul nivel. |
| Extrasul arată prea puține rânduri | Selectați o perioadă mai lungă. |

**Proces:** CB009
