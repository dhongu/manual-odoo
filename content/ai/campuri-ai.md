# Câmpuri completate de AI

Un câmp AI este un câmp adăugat cu **Studio**, a cărui valoare este generată de asistent după instrucțiunile dumneavoastră. Îl puteți folosi, de exemplu, pentru descrierea comercială a unui produs sau pentru clasificarea unei solicitări.

## Înainte de a începe

- Verificați că aplicația **Studio** este instalată și că aveți drepturi de administrator.
- Conectați contul ChatGPT, așa cum este descris în [Conectarea conturilor AI](configurarea-cheilor-ai.md).
- Stabiliți din ce câmpuri existente poate deduce asistentul valoarea și completați-le pe câteva înregistrări.

## 1. Adăugați câmpul în formular

- Deschideți o înregistrare de tipul dorit, de exemplu un produs, apoi apăsați pictograma **Studio** din bara de sus.
- Din secțiunea **Câmpuri noi**, trageți elementul **Domeniul AI** în locul din formular în care vreți câmpul.

![Studio deschis pe formularul produsului, cu ① elementul Domeniul AI](images/cmp_01_studio.png)

## 2. Scrieți instrucțiunile

- La **Tip Câmp**, selectați forma valorii, de exemplu **Text pe mai multe linii** pentru o descriere.
- La **Prompt**, scrieți ce trebuie să genereze asistentul, cu lungimea și tonul dorite.
- Tastați „/” în locul în care vreți o valoare din înregistrare, selectați câmpul, apoi apăsați **Inserează**.

![Câmpul AI nou, cu ① tipul, ② instrucțiunile care conțin câmpul Nume și ③ butonul Adăugați câmp](images/cmp_02_prompt.png)

- Apăsați **Adăugați câmp**, apoi schimbați **Eticheta** în panoul din stânga, pentru ca utilizatorii să recunoască rolul câmpului.
- Apăsați **Închide**, pentru a ieși din **Studio**.

Asistentul folosește câmpurile inserate în prompt, deci introduceți toate datele de care depinde răspunsul.

## 3. Generați valoarea

- Deschideți înregistrarea și apăsați pictograma AI de lângă câmp, pentru a calcula valoarea.

![Produsul cu descrierea generată, cu ① pictograma AI și ② textul completat](images/cmp_03_valoare.png)

- Citiți textul, corectați-l dacă este nevoie, apoi salvați înregistrarea.

Pentru câmpurile de tip text, text pe mai multe linii și HTML, Odoo completează și automat valoarea, în fundal. Completarea automată cuprinde înregistrările noi și aproximativ ultimele 50 de înregistrări existente.

La celelalte tipuri de câmpuri și la înregistrările mai vechi, valoarea se calculează numai când apăsați pictograma.

:::{important}
Fiecare valoare generată este o cerere plătită din contul AI. Pe liste cu multe înregistrări noi, urmăriți consumul în contul furnizorului.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Textul generat este prea general | Inserați în prompt mai multe câmpuri, de exemplu categoria și descrierea produsului. |
| S-au schimbat datele din care a fost generat textul | Apăsați din nou pictograma AI, pentru a recalcula valoarea. |
| Vreți să modificați instrucțiunile | Redeschideți **Studio**, selectați câmpul și schimbați textul de la **Prompt**. |

## Articole conexe

- [AI în tichetele de asistență](ai-in-helpdesk.md)
- [Scrierea textelor cu AI](scriere-texte-cu-ai.md)

**Proces:** AI008
