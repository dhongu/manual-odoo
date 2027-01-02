# AI în tichetele de asistență

În aplicația **Serviciu de asistență tehnică**, asistentul AI găsește tichete similare, propune soluții și răspunsuri și poate completa automat câmpuri, cum este prioritatea. Echipa verifică textul și îl trimite clientului.

## Înainte de a începe

- Administratorul a alimentat soldul serviciului, așa cum este descris în [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md).
- Verificați că există cel puțin o echipă, cu etapele ei, așa cum este descris în [Crearea echipelor](../helpdesk/creare-echipe-helpdesk.md).
- Pentru răspunsuri bazate pe documentația proprie, creați un agent, așa cum este descris în [Agenți AI proprii](agenti-ai.md).
- Pentru automatizarea de la pasul 4 aveți nevoie de drepturi de administrator.

## 1. Activați căutarea tichetelor similare

- Deschideți **Configurare → Echipe HelpDesk**, apoi echipa dorită.
- În secțiunea **IA**, din partea de jos, bifați **Caută tichete similare** ①.
- La **Include tichete din** ②, alegeți cât de vechi pot fi tichetele comparate.
- La **Agent AI** ③, alegeți agentul care răspunde la întrebările despre tichetele echipei.
- Păstrați la început valoarea propusă la **Pragul de similaritate** ④.

![Setările echipei, cu ① căutarea tichetelor similare, ② perioada, ③ agentul AI și ④ pragul de similaritate](images/hd_06_similare.png)

Pragul are valori între 0 și 1. O valoare mai mare păstrează numai tichetele foarte asemănătoare, iar una mai mică adaugă și tichete cu o legătură mai slabă.

După salvare, Odoo prelucrează tichetele în fundal. Prelucrarea consumă din soldul serviciului.

## 2. Căutați soluția în tichetele rezolvate

- Deschideți tichetul. Butonul **Similare** ① arată câte tichete asemănătoare există și câte sunt închise.
- Apăsați butonul, pentru a citi tichetele găsite, sau pictograma AI ②, pentru a discuta cu agentul echipei.

![Tichetul deschis, cu ① butonul Similare și ② pictograma AI](images/hd_07_tichet.png)

- În conversație, apăsați **Find a solution based on similar tickets**.

Agentul caută rezolvarea în tichetele similare și vă poate întreba cum să continue.

![Conversația despre tichet, cu răspunsul propus după un tichet rezolvat](images/hd_08_solutie.png)

Agentul găsește soluția numai dacă a fost scrisă în tichetul rezolvat. Cereți colegilor să noteze pe tichet ce a rezolvat problema.

## 3. Pregătiți răspunsul către client

- Cereți întâi un rezumat, dacă tichetul are multe mesaje, apoi cereți un răspuns pentru client.
- Apăsați **Trimite ca Mesaj** sub răspunsul potrivit, pentru a-l deschide în fereastra de redactare.
- Corectați textul și trimiteți-l, după ce ați verificat că soluția se potrivește produsului clientului.

Pentru informații destinate numai colegilor, folosiți **Înregistrează ca Notă**, pe care clientul nu o vede.

:::{warning}
Tichetele similare pot conține date despre alți clienți. Ștergeți din răspuns orice nume, adresă sau comandă care nu aparține clientului căruia îi scrieți.
:::

## 4. Completați automat prioritatea

Cu o regulă de automatizare, asistentul poate citi descrierea fiecărui tichet nou și îi poate stabili prioritatea.

- Deschideți tichetele echipei, apăsați rotița de pe o coloană și selectați **Automatizări**.

![Meniul coloanei din lista tichetelor, cu ① opțiunea Automatizări](images/hd_03_meniu.png)

- Apăsați **Nou(ă)**, dați un nume regulii și selectați **La creare** în câmpul **Declanșați**.
- Apăsați **Adăuga o acțiune** și selectați tipul **Actualizare înregistrare**.
- Alegeți câmpul **Prioritate**, apoi schimbați modul de completare în **Actualizează cu AI**.
- Scrieți criteriile, tastați „/” și inserați câmpul **Descriere**, pentru ca asistentul să citească solicitarea clientului.

![Acțiunea regulii, cu ① tipul, ② câmpul actualizat, ③ Actualizează cu AI, ④ criteriile și ⑤ salvarea](images/hd_04_actiune.png)

- Apăsați **Salvează & Închide**, apoi salvați regula.

## 5. Verificați regula

- Creați un tichet de probă cu o descriere clară, apoi verificați numărul de stele de la **Prioritate**.

![Tichetul de probă, cu ① prioritatea stabilită automat](images/hd_05_prioritate.png)

- Comparați câteva tichete reale cu prioritatea pe care ați fi ales-o manual și completați criteriile, dacă diferă.

:::{note}
O regulă cu **La creare** se aplică tuturor tichetelor noi. Pentru o singură echipă, apăsați **Adaugă condiție** pe regulă și filtrați după echipă.
:::

## 6. Răspundeți înainte de apariția tichetului

Un agent AI pus în chatul live poate rezolva întrebările simple fără tichet. Configurarea este descrisă în [Agentul AI în chatul live](ai-live-chat.md), deoarece agentul pentru vizitatori se alege pe canalul de chat.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Pe tichet apare **Se caută...** | Odoo prelucrează încă tichetul. Apăsați butonul după câteva minute, pentru a reîmprospăta pagina. |
| Butonul **Similare** nu apare | Nu există tichete destul de asemănătoare. Micșorați pragul de similaritate sau alegeți o perioadă mai lungă. |
| Prioritatea nu se completează | Verificați că regula este activă și că tichetul are descriere, apoi verificați soldul serviciului. |
| Aveți nevoie de o clasificare proprie | Adăugați pe tichet un [câmp AI](campuri-ai.md) cu instrucțiunile dumneavoastră. |
| Răspunsul propus nu este în limba clientului | Precizați limba în cerere, de exemplu „răspunde în engleză”. |

## Articole conexe

- [Câmpuri completate de AI](campuri-ai.md)
- [Lucrul cu tichetele primite](../helpdesk/operare-tichete-receptionate.md)

**Proces:** AI009
