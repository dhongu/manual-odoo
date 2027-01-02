# Urmărire plăți facturi scadente

Aici vedeți ce facturi sunt neîncasate, trimiteți mementouri clienților și le transmiteți extrasul de cont.

## Înainte de a începe

- Aveți drepturi de facturare. Pentru niveluri, aveți drepturi de administrator de contabilitate.
- Pentru trimitere, clientul are adresă de e-mail și firma are un server de e-mail configurat.
- Facturile sunt validate, iar plățile sunt reconciliate. Vedeți [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md).

## 1. Vedeți restanțele

- Deschideți **Facturare → Raportare → Rapoarte partener → Restanțe încasări**.
- Apăsați **Parteneri** pentru a filtra un client.

![Restanțele unui client, pe intervale de zile](images/urm_10_restante.png)

Coloana **La zi** arată sumele nescadente. Celelalte coloane arată vechimea restanței.

## 2. Deschideți pozițiile clientului

Dacă firma folosește urmărirea după sumele rămase, aveți butoanele și coloanele de mai jos. Altfel, butonul se numește **Poziții deschise**.

- Deschideți clientul din **Facturare → Clienți → Clienți**.
- Apăsați **Urmărire**.

![Butoanele de sume de pe fișa clientului](images/urm_05_butoane_partener.png)

![Pozițiile deschise: valoare inițială, sumă stinsă și rest](images/urm_08_pozitii.png)

- **Valoare inițială** este suma documentului.
- **Stins / aplicat** cuprinde plățile și notele de credit aplicate.
- **Rest** este suma neîncasată.

Pozițiile apar în grupele **Depășit** și **Datorat** (încă nescadent).

Pentru o factură contestată, activați **Fără memento**. Suma iese din butonul **Urmărire**, dar rămâne pe ecran.

## 3. Trimiteți situația din raport

- În raportul de poziții deschise, apăsați **Trimite**.
- Verificați **Destinatari**, **Subiect**, textul și fișierul atașat.
- Apăsați **Printează și trimite**. Pentru renunțare, apăsați **Abandonează**.

![Fereastra de trimitere a mementoului](images/urm_09_trimite.png)

Pentru PDF fără trimitere, apăsați **Tipăriți**.

## 4. Trimiteți memento din lista de facturi

- Deschideți **Facturare → Clienți → Facturi** și selectați facturile restante.
- Apăsați **Trimiteți memento**.

![Facturi restante selectate în listă](images/urm_06_lista_facturi.png)

- Selectați **Șablon Email** și citiți previzualizarea.
- Apăsați **Trimite**.

![Previzualizarea mementoului](images/urm_07_memento.png)

Suma din mesaj este tot restul scadent al clientului, nu doar al facturilor bifate.

:::{important}
Citiți tot textul înainte de trimitere. Numele firmei poate lipsi din șablonul standard. Cereți administratorului să corecteze șablonul.
:::

## 5. Activați mementourile automate

- Deschideți **Facturare → Configurare → Setări**.
- Selectați **Mementouri automate pentru facturi**.
- Dacă opțiunea există, puteți selecta și **Reamintire înainte de scadență**.
- Apăsați **Salvează**.

![Setările pentru mementouri](images/urm_01_setari.png)

:::{warning}
După salvare, Odoo trimite zilnic mementouri clienților, fără să vă mai întrebe. Verificați întâi nivelurile și șabloanele.
:::

## 6. Configurați nivelurile

- Deschideți **Facturare → Configurare → Contabilitate → Mementouri pentru facturi**.
- Deschideți un nivel sau apăsați **Nou(ă)**.

![Lista nivelurilor de memento](images/urm_02_niveluri.png)

- La **Amintește**, completați numărul de zile și selectați **zile înainte** sau **zile după**.
- În pagina **Notificare**, selectați **Email** sau **SMS** și selectați șablonul.
- În pagina **Activitate**, puteți programa o sarcină pentru un coleg.

![Formularul unui nivel](images/urm_03_nivel.png)

Nivelurile la 7, 15 și 30 de zile există deja. Opțiunea **Reamintire înainte de scadență** creează un nivel cu o zi **înainte**, cu e-mail și SMS. SMS-ul se trimite contra cost.

:::{warning}
Odoo începe cu cel mai mic nivel, și pentru facturile deja restante. Un client cu restanțe vechi poate primi întâi textul „înainte de scadență”.
:::

## 7. Setați comportamentul pentru un client

- Deschideți clientul, pagina **Facturare**, secțiunea **Urmăriri facturi**.
- La **Memento-uri**, selectați **Manual** pentru a opri mementourile automate.
- Completați **Următorul memento** pentru a amâna trimiterea automată până la acea dată.
- Selectați **Responsabil** pentru activități.

![Secțiunea de urmărire de pe client](images/urm_04_partener.png)

Secțiunea apare doar cu mementourile automate activate.

## 8. Trimiteți extrasul de client

Extrasul arată mișcările dintr-o perioadă, nu doar facturile neîncasate.

- În **Facturare → Clienți → Clienți**, selectați clientul în listă.
- Apăsați **Acțiuni → Deschideți extrasele de client**.
- Apăsați perioada din bara de sus și selectați luna, trimestrul sau anul.

:::{note}
Perioada propusă este luna trecută.
:::

Extrasul trimis nu înlocuiește confirmarea soldului. Pentru inventariere, cereți clientului un răspuns scris.

![Extrasul de client pe un an](images/urm_11_extras.png)

- Apăsați **Trimite**, verificați fereastra, apoi **Printează și trimite**.

![Fereastra de trimitere a extrasului](images/urm_12_trimite_extras.png)

## Rezultat

Știți ce sume sunt restante. Clientul primește mementoul sau extrasul, cu documentul atașat.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Urmărire** arată mai mult decât restanța | Suma include și facturile nescadente. |
| Clientul nu are e-mail | Completați adresa pe client, apoi reluați trimiterea. |
| Vreți doar clienții cu facturi scadente | În lista de clienți, folosiți filtrul **Facturi scadente**. |
| Vreți să trimiteți acum mementourile automate | Selectați clienții, apoi **Acțiuni → Procesează mementourile automate**. Trimiterea pornește imediat. |
| Extrasul arată prea puține rânduri | Selectați o perioadă mai lungă. |

**Proces:** CB009
