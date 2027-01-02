# Agentul AI în live chat

Un agent AI poate răspunde vizitatorilor în fereastra de chat a site-ului, inclusiv în afara programului. Vizitatorul poate cere oricând să vorbească cu un om.

## Înainte de a începe

- Creați și testați agentul, așa cum este descris în [Agenți AI proprii](agenti-ai.md).
- Verificați că site-ul are un canal de live chat și că butonul de chat apare pe pagini.
- Stabiliți cine preia conversațiile, pentru ca vizitatorii să poată fi transferați unui coleg.

## 1. Alegeți agentul pe canal

- Deschideți **Live Chat → Canale**, apoi deschideți canalul folosit pe site.
- În fila **Reguli**, apăsați **Adăugă o linie**, pentru a stabili când și cum apare chatul.
- La **Live Chat Button**, alegeți dacă butonul este numai afișat, afișat cu notificare sau deschide automat conversația.
- În câmpul **Agent AI**, selectați agentul care răspunde vizitatorilor.
- La **Activează chatbotul**, alegeți când răspunde agentul: întotdeauna sau în funcție de prezența unui operator.

![Regula canalului, cu ① modul de afișare a butonului, ② agentul AI și ③ butonul de salvare](images/chat_01_regula.png)

- Apăsați **Salvează & Închide**, apoi salvați canalul.

Dacă regula are completat și câmpul **Bot Scriptat**, conversația este preluată de agentul AI.

Opțiunea **Numai când nu este disponibil niciun operator** este potrivită dacă vreți ca echipa să răspundă prima în timpul programului.

## 2. Adăugați operatorii

- În fila **Agenți** a canalului, adăugați colegii care pot prelua conversațiile.
- Fiecare coleg apasă **Aderă la canal** și rămâne conectat la Odoo, pentru a fi considerat disponibil.

Fila **Agenți** conține persoane, nu agenți AI. Un coleg inactiv mai mult de 30 de minute este considerat deconectat.

## 3. Verificați conversația pe site

- Deschideți site-ul într-o fereastră privată a browserului, pentru a vedea pagina ca un vizitator.
- Apăsați butonul de chat și puneți o întrebare obișnuită a clienților.

![Conversația de pe site, cu răspunsul agentului și ① butonul Întreabă un Om](images/chat_02_conversatie.png)

- Apăsați **Întreabă un Om**, pentru a verifica transferul către un coleg disponibil.

Dacă niciun operator nu este conectat, vizitatorul primește un mesaj și poate continua conversația cu agentul.

## 4. Urmăriți conversațiile

- Deschideți meniul **Sesiuni** și citiți conversațiile purtate de agent, mai ales în primele zile.
- Notați întrebările la care agentul nu a răspuns bine, apoi completați sursele sau promptul lui.

Agentul implicit **Livechat AI Agent** poate crea și piste din conversații. Le deschideți cu butonul **Piste** de pe formularul agentului.

:::{important}
Vizitatorii pot scrie date personale în chat, iar textul ajunge la furnizorul AI. Menționați acest lucru în politica de confidențialitate a site-ului.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Vizitatorul vede un mesaj că AI-ul este inaccesibil | Verificați cheia API și limita de consum din contul furnizorului. |
| Agentul trebuie să apară numai pe anumite pagini | Completați **URL Regex** pe regulă, de exemplu „/contact”, pentru pagina de contact. |
| Butonul de chat nu apare pe site | Verificați că regula nu are selectat **Ascunde** și că site-ul folosește canalul pe care l-ați configurat. |

## Articole conexe

- [Agenți AI proprii](agenti-ai.md)
- [AI în tichetele de asistență](ai-in-helpdesk.md)

**Proces:** AI006
