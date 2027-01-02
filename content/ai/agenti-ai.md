# Agenți AI proprii

Un agent AI este un asistent cu rol, instrucțiuni și documente proprii. Puteți crea, de exemplu, un agent care răspunde la întrebări despre garanție numai pe baza documentelor companiei.

## Înainte de a începe

- Verificați că aveți drepturi de administrator. Ceilalți utilizatori pot discuta cu agenții, dar nu îi pot modifica.
- Alimentați soldul serviciului, așa cum este descris în [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md).
- Pregătiți documentele din care agentul trebuie să răspundă și verificați că informațiile din ele sunt actuale.

## 1. Creați agentul

- Deschideți **AI → Agenți** și apăsați **Nou(ă)**.

Odoo creează agentul și deschide o pagină cu trei zone: conversațiile în stânga, discuția cu agentul în mijloc și setările lui în dreapta. Setările se salvează pe măsură ce le completați.

- În panoul din dreapta, înlocuiți **Agentul meu** cu numele dorit ①. Numele este văzut de utilizatori și, în chatul live, de vizitatorii site-ului.
- În fila **Instrucțiuni** ②, scrieți rolul agentului, subiectele permise, tonul și ce trebuie să facă atunci când nu știe răspunsul ③.

![Pagina agentului, cu ① numele, ② filele de setări și ③ instrucțiunile](images/agt_01_agent.png)

## 2. Adăugați sursele

- În fila **Cunoștințe**, apăsați **Adaugă** și alegeți de unde provine informația.

![Fereastra de adăugare a surselor, cu fișiere, linkuri, documente și articole](images/agt_02_surse.png)

| Opțiunea | Când o folosiți |
|---|---|
| **Încarcă un Fișier** | documentul este pe calculator, de exemplu în format PDF, Word, Excel sau text |
| **Adaugă un Link** | informația se află pe o pagină web |
| **Adaugă din aplicația Documente** | fișierul există deja în aplicația **Documente** |
| **Adaugă din Cunoștințe** | informația este scrisă într-un articol din **Cunoștințe** |

- Activați **Limitează răspunsurile la surse** ①, dacă agentul trebuie să răspundă numai din documentele pe care i le dați.
- Așteptați până când starea sursei trece din „processing” în „indexed” ②, deoarece agentul nu folosește sursa mai devreme.

![Sursa procesată, cu ① limitarea răspunsurilor la surse și ② starea indexed](images/agt_03_indexat.png)

:::{warning}
Oricine discută cu agentul poate afla informații din surse. Nu adăugați documente confidențiale la un agent folosit pe site.
:::

## 3. Alegeți ce poate face agentul

- În fila **Aptitudini**, la **Unelte**, dezactivați acțiunile de care agentul nu are nevoie. Numele uneltelor sunt afișate în engleză.

| Unealta | Ce permite |
|---|---|
| **Generate Image** | crearea de imagini |
| **Web Search** | căutarea pe internet |
| **Self Update** | modificarea propriilor setări, la cererea din conversație |

- La **Aptitudini**, apăsați **Adaugă** numai dacă agentul trebuie să lucreze cu datele din Odoo.

De exemplu, **Search Database** îi permite să caute în baza de date, iar **Update Records** îi permite să modifice înregistrări.

:::{important}
Un agent care răspunde la întrebări din documente nu are nevoie de aptitudini suplimentare. Nu adăugați **Update Records** sau **Create Records** la un agent folosit pe site.
:::

## 4. Testați agentul

- În zona din mijloc, puneți câteva întrebări al căror răspuns îl cunoașteți.
- Întrebați și ceva ce nu se găsește în surse, pentru a verifica dacă agentul recunoaște că nu știe.
- Dacă răspunsurile nu sunt potrivite, completați instrucțiunile sau documentele, apăsați **Conversație** și repetați testul.

![Conversația de test, cu un răspuns luat din documentul despre garanție](images/agt_04_test.png)

Fila **Usage** arată costul conversației deschise.

## 5. Folosiți agentul

- Apăsați **Ctrl+K** (**Cmd+K** pe Mac), tastați „@” și selectați agentul, pentru a începe o conversație din orice aplicație.

Puteți pune același agent și pe site, așa cum este descris în [Agentul AI în chatul live](ai-live-chat.md).

Agentul poate porni și singur. În fila **Declanșatoare**, alegeți momentul: după un program, la o dată din înregistrare, după creare sau după actualizare.

:::{important}
Un declanșator consumă din sold la fiecare rulare. Testați întâi agentul manual, apoi adăugați declanșatorul.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Sursa rămâne în „processing” sau trece în „failed” | Verificați că fișierul conține text, nu numai imagini scanate, apoi reluați prelucrarea din meniul sursei. |
| Agentul dă informații vechi | Înlocuiți documentul din fila **Cunoștințe** cu varianta actuală și repetați testul. |
| Agentul răspunde din cunoștințe generale | Activați **Limitează răspunsurile la surse** și precizați în instrucțiuni că nu are voie să răspundă din alte informații. |
| Nu mai aveți nevoie de agent | Deschideți meniul din dreapta numelui și alegeți **Arhivează**. |

## Articole conexe

- [Agentul AI în chatul live](ai-live-chat.md)
- [Întrebări adresate asistentului AI](intreaba-ai.md)

**Proces:** AI005
