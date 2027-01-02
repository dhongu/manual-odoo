# Agenți AI proprii

Un agent AI este un asistent cu rol, instrucțiuni și documente proprii. Puteți crea, de exemplu, un agent care răspunde la întrebări despre garanție numai pe baza documentelor companiei.

## Înainte de a începe

- Verificați că aveți drepturi de administrator. Ceilalți utilizatori pot discuta cu agenții, dar nu îi pot modifica.
- Conectați contul AI cerut de modelul agentului, așa cum este descris în [Conectarea conturilor AI](configurarea-cheilor-ai.md).
- Pregătiți documentele din care agentul trebuie să răspundă și verificați că informațiile din ele sunt actuale.

## 1. Creați agentul

- Deschideți **AI → Agenți → Agenți** și apăsați **Nou(ă)**, pentru a deschide un formular gol.
- Completați numele agentului, pe care îl văd utilizatorii și, în live chat, vizitatorii site-ului.
- La **Stil Răspuns**, selectați **Analitic** pentru răspunsuri precise, **Creativ** pentru texte libere sau **Echilibrat** pentru o variantă intermediară.
- Bifați **Restricționează la Surse**, dacă agentul trebuie să răspundă numai din documentele pe care i le dați.
- În **Prompt de Sistem**, scrieți rolul agentului, subiectele permise, tonul și ce trebuie să facă atunci când nu știe răspunsul.

![Formularul agentului, cu ① numele, ② stilul de răspuns, ③ restricționarea la surse și ④ promptul de sistem](images/agt_01_agent.png)

Câmpul **Model LLM** stabilește modelul folosit, iar banda albastră arată modelul cu care lucrează agentul în acest moment.

Câmpul **Subiecte** îi dă agentului instrucțiuni și acțiuni suplimentare, de exemplu crearea de piste din conversațiile cu vizitatorii. Lăsați-l necompletat, dacă agentul trebuie numai să răspundă la întrebări.

## 2. Adăugați sursele

- În fila **Surse**, apăsați **Adaugă o sursă** și alegeți de unde provine informația.

![Fereastra de adăugare a surselor, cu fișiere, linkuri, documente și articole](images/agt_02_surse.png)

| Opțiunea | Când o folosiți |
|---|---|
| **Încarcă un Fișier** | documentul este pe calculator, de exemplu în format PDF, Word, Excel sau text |
| **Adaugă un Link** | informația se află pe o pagină web |
| **Adaugă din Documente** | fișierul există deja în aplicația **Documente** |
| **Adaugă din Cunoștințe** | informația este scrisă într-un articol din **Cunoștințe** |

- Așteptați până când **Status** trece din **Se Procesează** în **Indexat**, deoarece agentul nu folosește sursa mai devreme.

:::{warning}
Oricine discută cu agentul poate afla informații din surse. Nu adăugați documente confidențiale la un agent folosit pe site.
:::

## 3. Testați agentul

- Apăsați **Test** și puneți câteva întrebări al căror răspuns îl cunoașteți.

![Sursa procesată, cu ① starea Indexat și ② butonul Test](images/agt_03_indexat.png)

- Întrebați și ceva ce nu se găsește în surse, pentru a verifica dacă agentul recunoaște că nu știe.
- Dacă răspunsurile nu sunt potrivite, completați promptul sau documentele și repetați testul.

![Conversația de test, cu un răspuns luat din documentul despre garanție](images/agt_04_test.png)

## 4. Folosiți agentul

- Apăsați **Ctrl+K** (**Cmd+K** pe Mac), tastați „@” și selectați agentul, pentru a începe o conversație din orice aplicație.

Puteți pune același agent și pe site, așa cum este descris în [Agentul AI în live chat](ai-live-chat.md).

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Sursa rămâne în starea **Se Procesează** sau trece în **Eșuat** | Verificați că fișierul conține text, nu numai imagini scanate, apoi adăugați-l din nou. |
| Agentul dă informații vechi | Înlocuiți documentul din fila **Surse** cu varianta actuală și repetați testul. |
| Agentul răspunde din cunoștințe generale | Bifați **Restricționează la Surse** și precizați în prompt că nu are voie să răspundă din alte informații. |

## Articole conexe

- [Agentul AI în live chat](ai-live-chat.md)
- [Întrebări adresate asistentului AI](intreaba-ai.md)

**Proces:** AI005
