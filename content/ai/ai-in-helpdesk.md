# AI în tichetele de asistență

În aplicația **Serviciu de asistență tehnică**, asistentul AI rezumă tichetele, propune răspunsuri și poate completa automat câmpuri, cum este prioritatea. Echipa verifică textul și îl trimite clientului.

## Înainte de a începe

- Administratorul a conectat contul ChatGPT, așa cum este descris în [Conectarea conturilor AI](configurarea-cheilor-ai.md).
- Verificați că există cel puțin o echipă, cu etapele ei, așa cum este descris în [Crearea echipelor](../helpdesk/creare-echipe-helpdesk.md).
- Pentru automatizarea de la pasul 2 aveți nevoie de drepturi de administrator.

## 1. Pregătiți răspunsul către client

- Deschideți tichetul și apăsați pictograma AI din bara de sus, pentru a începe conversația despre el.
- Cereți întâi un rezumat, dacă tichetul are multe mesaje, apoi cereți un răspuns pentru client.
- Apăsați **Trimite ca Mesaj** sub răspunsul potrivit, pentru a-l deschide în fereastra de redactare.

![Tichetul cu răspunsul propus, cu ① pictograma AI și ② acțiunea Trimite ca Mesaj](images/hd_01_tichet.png)

- Corectați textul și trimiteți-l, după ce ați verificat că soluția se potrivește produsului clientului.

Pentru informații destinate numai colegilor, folosiți **Înregistrează ca Notă**, pe care clientul nu o vede.

:::{important}
Asistentul cunoaște tichetul, nu și procedurile companiei. Pentru răspunsuri bazate pe documentația proprie, creați un [agent AI](agenti-ai.md) cu sursele potrivite și puneți-i întrebarea lui.
:::

## 2. Completați automat prioritatea

Cu o regulă de automatizare, asistentul poate citi descrierea fiecărui tichet nou și îi poate stabili prioritatea.

- Deschideți tichetele echipei, apăsați rotița de pe o coloană și selectați **Automatizări**.

![Meniul coloanei din lista tichetelor, cu ① opțiunea Automatizări](images/hd_03_meniu.png)

- Apăsați **Nou(ă)**, dați un nume regulii și selectați **La creare** în câmpul **Declanșați**.
- Apăsați **Adăuga o acțiune** și selectați tipul **Actualizare înregistrare**.
- Alegeți câmpul **Prioritate**, apoi schimbați modul de completare în **Actualizează cu AI**.
- Scrieți criteriile, tastați „/” și inserați câmpul **Descriere**, pentru ca asistentul să citească solicitarea clientului.

![Acțiunea regulii, cu ① tipul, ② câmpul actualizat, ③ Actualizează cu AI, ④ criteriile și ⑤ salvarea](images/hd_04_actiune.png)

- Apăsați **Salvează & Închide**, apoi salvați regula.

## 3. Verificați regula

- Creați un tichet de probă cu o descriere clară, apoi verificați numărul de stele de la **Prioritate**.

![Tichetul de probă, cu ① prioritatea stabilită automat](images/hd_05_prioritate.png)

- Comparați câteva tichete reale cu prioritatea pe care ați fi ales-o manual și completați criteriile, dacă diferă.

:::{note}
O regulă cu **La creare** se aplică tuturor tichetelor noi. Pentru o singură echipă, apăsați **Adaugă condiție** pe regulă și filtrați după echipă.
:::

## 4. Răspundeți înainte de apariția tichetului

Un agent AI pus în live chat poate rezolva întrebările simple fără tichet. Configurarea este descrisă în [Agentul AI în live chat](ai-live-chat.md), deoarece agentul se alege pe canalul de chat, nu pe echipa de asistență.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Prioritatea nu se completează | Verificați că regula este activă și că tichetul are descriere, apoi verificați contul ChatGPT. |
| Aveți nevoie de o clasificare proprie | Adăugați pe tichet un [câmp AI](campuri-ai.md) cu instrucțiunile dumneavoastră. |
| Răspunsul propus nu este în limba clientului | Precizați limba în cerere, de exemplu „răspunde în engleză”. |

## Articole conexe

- [Câmpuri completate de AI](campuri-ai.md)
- [Lucrul cu tichetele primite](../helpdesk/operare-tichete-receptionate.md)

**Proces:** AI009
