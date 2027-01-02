# Agentul AI în chatul live

Un agent AI poate răspunde vizitatorilor în fereastra de chat a site-ului, inclusiv în afara programului. Vizitatorul poate cere oricând să vorbească cu un om.

## Înainte de a începe

- Creați și testați agentul, așa cum este descris în [Agenți AI proprii](agenti-ai.md).
- Verificați că site-ul are un canal de chat live și că butonul de chat apare pe pagini.
- Stabiliți cine preia conversațiile, pentru ca vizitatorii să poată fi transferați unui coleg.

## 1. Alegeți agentul pe canal

- Deschideți **Chat live → Canale**, apoi deschideți canalul folosit pe site.
- În fila **Reguli**, apăsați **Adăugă o linie**, pentru a stabili când și cum apare chatul.
- La **Buton pentru chat live**, alegeți dacă butonul este numai afișat, afișat cu notificare sau deschide automat conversația.
- În câmpul **Agent AI**, selectați agentul care răspunde vizitatorilor.
- La **Activează chatbotul**, alegeți când răspunde agentul: întotdeauna sau în funcție de prezența unui operator.

![Regula canalului, cu ① modul de afișare a butonului, ② agentul AI și ③ butonul de salvare](images/chat_01_regula.png)

- Apăsați **Salvează & Închide**, apoi salvați canalul.

Dacă regula are completat și câmpul **Bot cu scenariu**, conversația este preluată de agentul AI.

Opțiunea **Numai când nu este disponibil niciun operator** este potrivită dacă vreți ca echipa să răspundă prima în timpul programului.

## 2. Adăugați operatorii

- În fila **Agenți** a canalului, adăugați colegii care pot prelua conversațiile.
- Fiecare coleg apasă **Aderă la canal** și rămâne conectat la Odoo, pentru a fi considerat disponibil.

Fila **Agenți** conține persoane, nu agenți AI. Un coleg inactiv mai mult de 30 de minute este considerat deconectat.

## 3. Verificați conversația pe site

- Deschideți site-ul într-o fereastră privată a browserului, pentru a vedea pagina ca un vizitator.
- Apăsați butonul de chat și puneți o întrebare obișnuită a clienților.

![Conversația de pe site, cu răspunsurile agentului și butonul Solicită ajutorul unui operator](images/chat_02_conversatie.png)

- Apăsați **Solicită ajutorul unui operator**, pentru a verifica transferul către un coleg disponibil.

După transfer, colegul apare în conversație și vede mesajele schimbate cu agentul. Dacă niciun operator nu este conectat, vizitatorul primește un mesaj și poate continua conversația cu agentul.

## 4. Urmăriți conversațiile

- Deschideți meniul **Sesiuni** și citiți conversațiile purtate de agent, mai ales în primele zile.
- Dacă nu vedeți conversațiile de astăzi, scoateți filtrul de dată, care cuprinde numai ultimele 30 de zile încheiate.
- Pentru a vedea numai conversațiile agentului, aplicați filtrul **Gestionat de AI**.
- Notați întrebările la care agentul nu a răspuns bine, apoi completați sursele sau instrucțiunile lui.

Agentul implicit **Live Chat AI Agent** are și aptitudinea **Create Lead (Livechat)**, cu care poate crea piste din conversații. O puteți adăuga și la agentul dumneavoastră, în fila **Aptitudini**.

:::{important}
Vizitatorii pot scrie date personale în chat, iar textul ajunge la serviciul Odoo AI. Menționați acest lucru în politica de confidențialitate a site-ului.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Vizitatorul vede un mesaj că AI-ul este inaccesibil | Verificați soldul serviciului, așa cum este descris în [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md). |
| Agentul trebuie să apară numai pe anumite pagini | Completați **Expresie regulată pentru URL** pe regulă, de exemplu „/contact”, pentru pagina de contact. |
| Butonul de chat nu apare pe site | Verificați că regula nu are selectat **Ascunde** și că site-ul folosește canalul pe care l-ați configurat. |

## Articole conexe

- [Agenți AI proprii](agenti-ai.md)
- [AI în tichetele de asistență](ai-in-helpdesk.md)

**Proces:** AI006
