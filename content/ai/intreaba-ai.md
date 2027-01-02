# Întrebări adresate asistentului AI

Asistentul AI răspunde la întrebări scrise în limbaj obișnuit, deschide liste, rezumă înregistrarea de pe ecran și o poate modifica, după ce confirmați. Îl puteți folosi din orice aplicație, fără să căutați meniul potrivit.

## Înainte de a începe

- Administratorul a alimentat soldul serviciului, așa cum este descris în [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md).
- Verificați cu administratorul ce date puteți trimite, deoarece textul conversației ajunge la serviciul Odoo AI.

## 1. Deschideți asistentul

Puteți deschide asistentul în două moduri, în funcție de locul în care lucrați:

- Apăsați pictograma AI din bara de sus, într-o listă sau pe ecranul principal.
- Apăsați **Ctrl+K** (**Cmd+K** pe Mac), tastați „/” urmat de întrebare, apoi selectați **Întreabă AI**.

![Fereastra de căutare, cu întrebarea scrisă după „/” și opțiunea Întreabă AI](images/ask_01_cautare.png)

Dacă tastați „@” în aceeași fereastră, Odoo afișează agenții AI disponibili și puteți începe conversația direct cu unul dintre ei.

## 2. Cereți o listă sau un raport

- Scrieți ce vreți să vedeți, cu perioada și condițiile importante, apoi apăsați **Enter**.

De exemplu, „arată ofertele pentru Mobila Nord” deschide lista ofertelor, filtrată după client.

![Lista ofertelor deschisă de asistent, cu răspunsul lui în fereastra de conversație](images/ask_02_lista.png)

- Verificați filtrele din bara de căutare înainte de a folosi cifrele, deoarece asistentul poate interpreta altfel cererea.
- Dacă lista nu este cea dorită, scrieți în aceeași conversație ce trebuie schimbat.

Asistentul poate păstra și filtrele implicite ale meniului, de exemplu cel care afișează numai ofertele dumneavoastră.

## 3. Întrebați despre înregistrarea deschisă

- Deschideți înregistrarea, de exemplu o ofertă, și apăsați pictograma AI din bara de sus.
- Scrieți cererea în câmpul din partea de jos a conversației, apoi apăsați **Enter**.

![Oferta deschisă, cu ① pictograma AI din bara de sus și ② câmpul pentru întrebare](images/ask_03_inregistrare.png)

Conversația poartă numele înregistrării, iar asistentul folosește în răspuns datele și mesajele ei. Odoo propune și câteva cereri gata scrise, afișate în engleză, cum este „Summarize the chatter conversation” pentru rezumatul mesajelor.

## 4. Folosiți răspunsul

Sub răspunsul despre o înregistrare, Odoo afișează trei acțiuni:

- **Trimite ca Mesaj** pregătește un mesaj către client și către ceilalți urmăritori ai înregistrării.
- **Înregistrează ca Notă** pregătește o notă internă, pe care o văd numai colegii.
- Pictograma de copiere pune textul în memorie, pentru a-l lipi în alt loc.

![Răspunsul asistentului, cu ① Trimite ca Mesaj, ② Înregistrează ca Notă și ③ copierea textului](images/ask_04_actiuni.png)

Primele două acțiuni deschid fereastra de redactare, astfel încât puteți corecta textul înainte de a-l trimite sau de a-l salva.

![Nota internă pregătită din răspunsul asistentului, înainte de salvare](images/ask_05_nota.png)

:::{important}
Asistentul poate greși sume, date și nume. Comparați răspunsul cu înregistrarea înainte de a-l trimite unui client sau de a lua o decizie pe baza lui.
:::

## 5. Cereți o modificare

Asistentul poate crea sau modifica înregistrări, în limita drepturilor dumneavoastră. Înainte de modificare, el arată valoarea veche, valoarea nouă și cere confirmarea.

- Scrieți ce trebuie schimbat, de exemplu „schimbă data de expirare în 15.01.2027”.
- Comparați valorile propuse, apoi apăsați **Da, fă-o** ①. Pentru a renunța, apăsați **Nu, vreau altceva**.

![Modificarea propusă de asistent, cu valorile comparate și ① butonul Da, fă-o](images/ask_06_confirmare.png)

După confirmare, conversația arată înregistrarea actualizată, cu un link către ea.

:::{warning}
Opțiunea **Da, aprobă întotdeauna în această conversație** aplică următoarele modificări fără să vă mai întrebe. Folosiți-o numai pentru operații pe care le puteți verifica ușor.
:::

## 6. Ajustați conversația

- Apăsați semnul plus din stânga câmpului pentru mesaj, apoi schimbați opțiunile de la **Setări chat AI**.

| Opțiunea | Ce face |
|---|---|
| **Aprobă automat acțiunile** | asistentul modifică datele fără confirmare |
| **Căutare web** | asistentul poate căuta informații pe internet |
| **Afișează pașii** | conversația arată ce a făcut asistentul pentru fiecare răspuns |
| **Gândește mai mult** | asistentul analizează mai mult cererile complicate |

- Pentru a șterge conversația, apăsați numele ei din partea de sus și selectați **Șterge conversația AI**.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Asistentul răspunde că nu găsește datele | Verificați că aveți acces la aplicația respectivă și scrieți cererea cu numele exact al clientului sau al documentului. |
| Răspunsul este prea lung sau în altă limbă | Cereți în aceeași conversație forma dorită, de exemplu „răspunde în română, în trei rânduri”. |
| Ați confirmat o modificare greșită | Corectați valoarea în formular sau cereți asistentului, în aceeași conversație, să pună valoarea anterioară. |
| Apare mesajul „Insufficient balance to use Odoo AI.” | Anunțați administratorul, deoarece soldul serviciului s-a terminat. |

## Articole conexe

- [Scrierea textelor cu AI](scriere-texte-cu-ai.md)
- [Agenți AI proprii](agenti-ai.md)
- [Lucrul în Odoo dintr-un asistent AI](acces-mcp.md)

**Proces:** AI002
